#!/usr/bin/env python3
"""Dependency-free maintainability audit for mixed-language repositories.

The checks are intentionally heuristic. They identify inspection candidates; they do
not prove that a file must be split or that a design is wrong.
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path
from typing import Sequence

from audit_analysis import audit
from audit_core import AuditResult, SEVERITY_RANK, Thresholds, collect_files


def render_text(result: AuditResult, maximum: int) -> str:
    counts = {level: sum(f.severity == level for f in result.findings) for level in ("high", "medium", "low")}
    lines = [
        "Maintainability audit",
        f"Root: {result.root}",
        f"Scanned: {result.scanned_files} files; skipped exemptions: {result.skipped_exempt_files}",
        f"Findings: {counts['high']} high, {counts['medium']} medium, {counts['low']} low",
        "",
    ]
    for finding in result.findings[:maximum]:
        location = f"{finding.path}:{finding.line}" if finding.line else finding.path
        lines.extend([
            f"[{finding.severity.upper()}] {finding.category} — {location}",
            f"  {finding.message}",
            f"  Evidence: {finding.evidence}",
            f"  Next: {finding.recommendation}",
        ])
    if not result.findings:
        lines.append("No heuristic findings at the configured thresholds.")
    elif len(result.findings) > maximum:
        lines.append(f"... {len(result.findings) - maximum} additional findings omitted; use --max-findings to show more.")
    lines.append("\nReminder: thresholds identify investigation candidates, not mandatory file splits.")
    return "\n".join(lines)


def render_markdown(result: AuditResult, maximum: int) -> str:
    rows = ["| Severity | Category | Location | Evidence |", "|---|---|---|---|"]
    for finding in result.findings[:maximum]:
        location = f"`{finding.path}:{finding.line}`" if finding.line else f"`{finding.path}`"
        evidence = finding.evidence.replace("|", "\\|")
        rows.append(f"| {finding.severity} | {finding.category} | {location} | {evidence} |")
    if len(rows) == 2:
        rows.append("| — | — | — | No heuristic findings |")
    return "\n".join([
        "# Maintainability audit", "",
        f"- Scanned files: **{result.scanned_files}**",
        f"- Skipped exemptions: **{result.skipped_exempt_files}**", "",
        *rows, "",
        "> Thresholds identify investigation candidates. Do not split files solely to satisfy a number.",
    ])


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", default=["."], help="Files or directories relative to --root")
    parser.add_argument("--root", default=".", help="Repository root")
    parser.add_argument("--changed-only", action="store_true", help="Audit files changed from --base plus local changes")
    parser.add_argument("--base", default="origin/main", help="Git base used with --changed-only")
    parser.add_argument("--include-exempt", action="store_true", help="Include generated, migration, fixture, and snapshot paths")
    parser.add_argument("--exclude", action="append", default=[], help="Additional directory name to exclude; repeatable")
    parser.add_argument("--format", choices=("text", "markdown", "json"), default="text")
    parser.add_argument("--output", help="Write report to a file instead of stdout")
    parser.add_argument("--max-findings", type=int, default=100)
    parser.add_argument("--fail-on", choices=("none", "low", "medium", "high"), default="none")
    for name, default in asdict(Thresholds()).items():
        parser.add_argument(f"--{name.replace('_', '-')}", type=int, default=default)
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    root = Path(args.root).resolve()
    thresholds = Thresholds(**{name: getattr(args, name) for name in asdict(Thresholds())})
    files = collect_files(root, args.paths, args.changed_only, args.base, set(args.exclude))
    result = audit(root, files, thresholds, args.include_exempt)
    if args.format == "json":
        report = json.dumps(asdict(result), indent=2, sort_keys=True)
    elif args.format == "markdown":
        report = render_markdown(result, args.max_findings)
    else:
        report = render_text(result, args.max_findings)
    if args.output:
        Path(args.output).write_text(report + "\n", encoding="utf-8")
    else:
        print(report)
    if args.fail_on != "none" and any(SEVERITY_RANK[f.severity] >= SEVERITY_RANK[args.fail_on] for f in result.findings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
