"""Heuristic source analysis used by maintainability-audit."""
from __future__ import annotations

import re
from pathlib import Path
from typing import Sequence

from audit_core import (
    AuditResult,
    FileMetric,
    Finding,
    FunctionMetric,
    GENERIC_NAMES,
    SEVERITY_RANK,
    SUPPORTED_EXTENSIONS,
    Thresholds,
    exempt_reason,
    relative_path,
)

CONTROL_WORDS = {"if", "for", "while", "switch", "catch", "with", "when"}
PY_FUNCTION = re.compile(r"^(\s*)(?:async\s+)?def\s+([A-Za-z_]\w*)\s*\(")
BRACE_FUNCTION_PATTERNS = [
    re.compile(r"\bfunction\s+([A-Za-z_$][\w$]*)\s*\("),
    re.compile(r"\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=.*=>"),
    re.compile(r"^\s*(?:public\s+|private\s+|protected\s+|static\s+|async\s+)*([A-Za-z_$][\w$]*)\s*\([^;]*\)\s*(?:\{|=>)"),
    re.compile(r"^\s*(?:func|fn)\s+([A-Za-z_]\w*)\s*\("),
]


def strip_line_for_structure(line: str) -> str:
    line = re.sub(r"(['\"]).*?(?<!\\)\1", "", line)
    return re.sub(r"//.*$|#.*$", "", line)


def code_line_count(lines: Sequence[str]) -> int:
    in_block_comment = False
    count = 0
    for raw in lines:
        stripped = raw.strip()
        if in_block_comment:
            if "*/" not in stripped:
                continue
            in_block_comment = False
            stripped = stripped.split("*/", 1)[1].strip()
        if stripped.startswith("/*"):
            if "*/" not in stripped[2:]:
                in_block_comment = True
            continue
        if stripped and not stripped.startswith(("//", "#", "*")):
            count += 1
    return count


def branch_points(text: str) -> int:
    words = len(re.findall(r"\b(if|elif|else\s+if|for|while|case|catch|except|when)\b", text))
    return words + text.count("&&") + text.count("||")


def max_brace_nesting(lines: Sequence[str]) -> int:
    depth = maximum = 0
    for raw in lines:
        structural = strip_line_for_structure(raw)
        depth = max(0, depth - structural.count("}"))
        depth += structural.count("{")
        maximum = max(maximum, depth)
    return maximum


def max_python_nesting(lines: Sequence[str]) -> int:
    indents: list[int] = []
    maximum = 0
    for raw in lines:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" \t"))
        while indents and indent <= indents[-1]:
            indents.pop()
        if raw.rstrip().endswith(":"):
            indents.append(indent)
            maximum = max(maximum, len(indents))
    return maximum


def _python_function_end(lines: Sequence[str], start: int, indent: int) -> int:
    end = start + 1
    while end < len(lines):
        candidate = lines[end]
        if candidate.strip():
            candidate_indent = len(candidate) - len(candidate.lstrip(" \t"))
            if candidate_indent <= indent and not candidate.lstrip().startswith("#"):
                break
        end += 1
    return end


def _detect_python_functions(lines: Sequence[str]) -> list[FunctionMetric]:
    functions: list[FunctionMetric] = []
    index = 0
    while index < len(lines):
        match = PY_FUNCTION.match(lines[index])
        if not match:
            index += 1
            continue
        indent = len(match.group(1).replace("\t", "    "))
        end = _python_function_end(lines, index, indent)
        body = lines[index:end]
        functions.append(FunctionMetric(
            match.group(2), index + 1, len(body),
            max(0, max_python_nesting(body) - 1),
            branch_points("\n".join(body)),
        ))
        index = max(end, index + 1)
    return functions


def _brace_function_match(line: str) -> re.Match[str] | None:
    match = next((found for pattern in BRACE_FUNCTION_PATTERNS if (found := pattern.search(line))), None)
    if match and match.group(1).lower() not in CONTROL_WORDS:
        return match
    return None


def _brace_function_end(lines: Sequence[str], start: int) -> int | None:
    if "{" not in "".join(lines[start:min(start + 4, len(lines))]):
        return None
    depth = 0
    seen_open = False
    end = start
    while end < len(lines):
        structural = strip_line_for_structure(lines[end])
        opens, closes = structural.count("{"), structural.count("}")
        seen_open = seen_open or opens > 0
        depth += opens - closes
        end += 1
        if seen_open and depth <= 0:
            return end
    return end if seen_open else None


def _detect_brace_functions(lines: Sequence[str]) -> list[FunctionMetric]:
    functions: list[FunctionMetric] = []
    index = 0
    while index < len(lines):
        match = _brace_function_match(lines[index])
        end = _brace_function_end(lines, index) if match else None
        if not match or end is None:
            index += 1
            continue
        body = lines[index:end]
        functions.append(FunctionMetric(
            match.group(1), index + 1, len(body),
            max(0, max_brace_nesting(body) - 1),
            branch_points("\n".join(body)),
        ))
        index = max(end, index + 1)
    return functions


def detect_functions(lines: Sequence[str], extension: str) -> list[FunctionMetric]:
    return _detect_python_functions(lines) if extension == ".py" else _detect_brace_functions(lines)


def import_specs(text: str, extension: str) -> set[str]:
    specs: set[str] = set()
    if extension in {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte"}:
        patterns = [
            r"\b(?:import|export)\b[^'\"]*?\bfrom\s*['\"]([^'\"]+)['\"]",
            r"\brequire\s*\(\s*['\"]([^'\"]+)['\"]\s*\)",
            r"\bimport\s*\(\s*['\"]([^'\"]+)['\"]\s*\)",
            r"^\s*import\s*['\"]([^'\"]+)['\"]",
        ]
        for pattern in patterns:
            specs.update(re.findall(pattern, text, re.MULTILINE))
    elif extension == ".py":
        specs.update(re.findall(r"^\s*from\s+(\.+[\w.]*)\s+import\b", text, re.MULTILINE))
    return {spec for spec in specs if spec.startswith(".")}


def resolve_dependency(source: Path, spec: str, root: Path, known: set[Path]) -> Path | None:
    if source.suffix == ".py":
        dots = len(spec) - len(spec.lstrip("."))
        base = source.parent
        for _ in range(max(0, dots - 1)):
            base = base.parent
        tail = spec[dots:].replace(".", "/")
        candidates = [base / f"{tail}.py", base / tail / "__init__.py"]
    else:
        base = source.parent / spec
        candidates = [base]
        candidates.extend(Path(f"{base}{ext}") for ext in SUPPORTED_EXTENSIONS)
        candidates.extend(base / f"index{ext}" for ext in SUPPORTED_EXTENSIONS)
        if base.suffix in {".js", ".jsx", ".mjs", ".cjs"}:
            source_base = base.with_suffix("")
            candidates.extend(Path(f"{source_base}{ext}") for ext in SUPPORTED_EXTENSIONS)
    for candidate in candidates:
        try:
            resolved = candidate.resolve()
        except OSError:
            continue
        if resolved in known and resolved.is_relative_to(root.resolve()):
            return resolved
    return None


def _finish_order(graph: dict[str, set[str]], nodes: set[str]) -> list[str]:
    visited: set[str] = set()
    order: list[str] = []
    for start in sorted(nodes):
        if start in visited:
            continue
        stack: list[tuple[str, bool]] = [(start, False)]
        while stack:
            node, expanded = stack.pop()
            if expanded:
                order.append(node)
                continue
            if node in visited:
                continue
            visited.add(node)
            stack.append((node, True))
            for neighbour in sorted(graph.get(node, set()), reverse=True):
                if neighbour not in visited:
                    stack.append((neighbour, False))
    return order


def _reverse_graph(graph: dict[str, set[str]], nodes: set[str]) -> dict[str, set[str]]:
    reversed_graph: dict[str, set[str]] = {node: set() for node in nodes}
    for source, neighbours in graph.items():
        for neighbour in neighbours:
            reversed_graph[neighbour].add(source)
    return reversed_graph


def _collect_component(start: str, graph: dict[str, set[str]], assigned: set[str]) -> list[str]:
    component: list[str] = []
    stack = [start]
    assigned.add(start)
    while stack:
        node = stack.pop()
        component.append(node)
        for neighbour in graph.get(node, set()):
            if neighbour not in assigned:
                assigned.add(neighbour)
                stack.append(neighbour)
    return sorted(component)


def strongly_connected_components(graph: dict[str, set[str]]) -> list[list[str]]:
    """Return cyclic components without recursive DFS depth limits."""
    nodes = set(graph)
    nodes.update(neighbour for neighbours in graph.values() for neighbour in neighbours)
    finish_order = _finish_order(graph, nodes)
    reverse_graph = _reverse_graph(graph, nodes)
    assigned: set[str] = set()
    components: list[list[str]] = []
    for start in reversed(finish_order):
        if start in assigned:
            continue
        component = _collect_component(start, reverse_graph, assigned)
        if len(component) > 1 or start in graph.get(start, set()):
            components.append(component)
    return components


def metric_severity(value: int, medium: int, high: int) -> str | None:
    if value >= high:
        return "high"
    if value >= medium:
        return "medium"
    return None


def _file_size_findings(metric: FileMetric, thresholds: Thresholds) -> list[Finding]:
    level = metric_severity(metric.code_lines, thresholds.file_medium, thresholds.file_high)
    if not level:
        return []
    return [Finding(level, "large-file", metric.path, 1, "Large module needs responsibility review", f"{metric.code_lines} code lines (threshold {thresholds.file_medium}/{thresholds.file_high})", "Identify cohesive responsibilities and stable seams before extracting; never split only to satisfy line count.", "high")]


def _function_findings(metric: FileMetric, function: FunctionMetric, thresholds: Thresholds) -> list[Finding]:
    findings: list[Finding] = []
    level = metric_severity(function.lines, thresholds.function_medium, thresholds.function_high)
    if level:
        findings.append(Finding(level, "long-function", metric.path, function.line, f"Function `{function.name}` is difficult to reason about as one unit", f"{function.lines} lines (threshold {thresholds.function_medium}/{thresholds.function_high})", "Separate decisions from orchestration, preserve behavior with tests, and extract only named cohesive steps.", "high"))
    level = metric_severity(function.max_nesting, thresholds.nesting_medium, thresholds.nesting_high)
    if level:
        findings.append(Finding(level, "deep-nesting", metric.path, function.line, f"Function `{function.name}` has deep control flow", f"maximum nesting {function.max_nesting} (threshold {thresholds.nesting_medium}/{thresholds.nesting_high})", "Use guard clauses, explicit state transitions, or smaller decision functions where they improve the domain story.", "medium"))
    level = metric_severity(function.branch_points, thresholds.branches_medium, thresholds.branches_high)
    if level:
        findings.append(Finding(level, "branch-complexity", metric.path, function.line, f"Function `{function.name}` has high decision density", f"{function.branch_points} branch points (threshold {thresholds.branches_medium}/{thresholds.branches_high})", "Map distinct rules and failure modes; consider a table, strategy, or domain object only when multiple real variants exist.", "medium"))
    if function.name.lower() in GENERIC_NAMES:
        findings.append(Finding("low", "generic-name", metric.path, function.line, f"Function name `{function.name}` hides intent", "exact match for a generic name", "Rename around the business action or invariant after confirming the term with callers and tests.", "medium"))
    return findings


def _module_shape_findings(metric: FileMetric, thresholds: Thresholds) -> list[Finding]:
    findings: list[Finding] = []
    if Path(metric.path).stem.lower() in GENERIC_NAMES:
        findings.append(Finding("low", "generic-name", metric.path, 1, f"Filename `{Path(metric.path).name}` is too generic to aid navigation", "exact match for a generic module name", "Rename after identifying the module's single dominant responsibility; avoid cosmetic mass renames.", "medium"))
    level = metric_severity(metric.fan_out, thresholds.fanout_medium, thresholds.fanout_high)
    if level:
        findings.append(Finding(level, "high-fan-out", metric.path, 1, "Module coordinates many local dependencies", f"fan-out {metric.fan_out} (threshold {thresholds.fanout_medium}/{thresholds.fanout_high})", "Check whether orchestration, policy, and infrastructure concerns are mixed; keep a coordinator when coordination is its genuine job.", "medium"))
    long_functions = sum(function.lines >= thresholds.function_medium for function in metric.functions)
    signals = sum((
        metric.code_lines >= thresholds.file_medium,
        long_functions >= 2,
        metric.fan_out >= thresholds.fanout_medium,
        metric.max_nesting >= thresholds.nesting_medium,
    ))
    if signals >= 3:
        level = "high" if metric.code_lines >= thresholds.file_high else "medium"
        findings.append(Finding(level, "mixed-responsibility-candidate", metric.path, 1, "Several maintainability signals converge in this module", f"{signals} independent signals: size, long functions, fan-out, or nesting", "Treat as a prioritized architecture investigation; prove distinct change reasons and seams before moving code.", "medium"))
    return findings


def finding_for_metric(metric: FileMetric, thresholds: Thresholds) -> list[Finding]:
    findings = _file_size_findings(metric, thresholds)
    for function in metric.functions:
        findings.extend(_function_findings(metric, function, thresholds))
    findings.extend(_module_shape_findings(metric, thresholds))
    return findings


def _read_metrics(root: Path, files: Sequence[Path], include_exempt: bool) -> tuple[list[FileMetric], dict[Path, str], int]:
    metrics: list[FileMetric] = []
    texts: dict[Path, str] = {}
    skipped = 0
    for path in files:
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        reason = exempt_reason(Path(relative_path(path, root)), text)
        if reason and not include_exempt:
            skipped += 1
            continue
        lines = text.splitlines()
        metric = FileMetric(
            relative_path(path, root), len(lines), code_line_count(lines),
            max_python_nesting(lines) if path.suffix.lower() == ".py" else max_brace_nesting(lines),
            detect_functions(lines, path.suffix.lower()), exempt_reason=reason,
        )
        texts[path.resolve()] = text
        metrics.append(metric)
    return metrics, texts, skipped


def _build_import_graph(root: Path, metrics: list[FileMetric], texts: dict[Path, str]) -> dict[str, set[str]]:
    by_absolute = {(root / metric.path).resolve(): metric for metric in metrics}
    graph: dict[str, set[str]] = {metric.path: set() for metric in metrics}
    known = set(texts)
    for source, text in texts.items():
        metric = by_absolute[source]
        for spec in import_specs(text, source.suffix.lower()):
            dependency = resolve_dependency(source, spec, root, known)
            if dependency and dependency in by_absolute:
                graph[metric.path].add(by_absolute[dependency].path)
        metric.dependencies = sorted(graph[metric.path])
        metric.fan_out = len(metric.dependencies)
    by_path = {metric.path: metric for metric in metrics}
    for dependencies in graph.values():
        for dependency in dependencies:
            by_path[dependency].fan_in += 1
    return graph


def _cycle_findings(graph: dict[str, set[str]]) -> list[Finding]:
    findings: list[Finding] = []
    for component in strongly_connected_components(graph):
        level = "high" if len(component) >= 4 else "medium"
        findings.append(Finding(level, "import-cycle", component[0], 1, "Local import cycle couples modules in both directions", " -> ".join(component + [component[0]]), "Move shared policy toward its owner or introduce a stable one-way seam; do not add a pass-through interface solely to hide the cycle.", "high"))
    return findings


def audit(root: Path, files: Sequence[Path], thresholds: Thresholds, include_exempt: bool) -> AuditResult:
    metrics, texts, skipped = _read_metrics(root, files, include_exempt)
    graph = _build_import_graph(root, metrics, texts)
    findings = [finding for metric in metrics for finding in finding_for_metric(metric, thresholds)]
    findings.extend(_cycle_findings(graph))
    findings.sort(key=lambda item: (-SEVERITY_RANK[item.severity], item.path, item.line or 0, item.category))
    return AuditResult(str(root.resolve()), len(metrics), skipped, metrics, findings)
