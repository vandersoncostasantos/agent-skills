from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).parents[1] / "scripts"
SCRIPT = SCRIPTS_DIR / "maintainability_audit.py"
sys.path.insert(0, str(SCRIPTS_DIR))
SPEC = importlib.util.spec_from_file_location("maintainability_audit", SCRIPT)
assert SPEC and SPEC.loader
AUDIT = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = AUDIT
SPEC.loader.exec_module(AUDIT)


class MaintainabilityAuditTests(unittest.TestCase):
    def make_file(self, root: Path, relative: str, content: str) -> Path:
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def run_audit(self, root: Path, *paths: Path, include_exempt: bool = False):
        return AUDIT.audit(root, list(paths), AUDIT.Thresholds(), include_exempt)

    def test_large_file_is_an_investigation_candidate(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = self.make_file(root, "src/orders.ts", "\n".join(f"const value{i} = {i};" for i in range(410)))
            result = self.run_audit(root, source)
            finding = next(item for item in result.findings if item.category == "large-file")
            self.assertEqual("medium", finding.severity)
            self.assertIn("never split only", finding.recommendation)

    def test_generated_and_migration_paths_are_skipped_by_default(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            generated = self.make_file(root, "src/generated/client.ts", "\n".join("const x = 1;" for _ in range(800)))
            migration = self.make_file(root, "migrations/001_big.py", "\n".join("x = 1" for _ in range(800)))
            result = self.run_audit(root, generated, migration)
            self.assertEqual(0, result.scanned_files)
            self.assertEqual(2, result.skipped_exempt_files)

    def test_long_function_nesting_and_branch_density_are_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            body = ["export function processOrder(input) {"]
            body.extend(["  if (input) {", "    if (input.a) {", "      if (input.b) {", "        if (input.c) {", "          if (input.d) {"])
            body.extend("            if (input.flag%d) doWork();" % index for index in range(30))
            body.extend(["          }", "        }", "      }", "    }", "  }"])
            body.extend("  const x%d = %d;" % (index, index) for index in range(70))
            body.append("}")
            source = self.make_file(root, "src/order.ts", "\n".join(body))
            result = self.run_audit(root, source)
            categories = {item.category for item in result.findings}
            self.assertIn("long-function", categories)
            self.assertIn("deep-nesting", categories)
            self.assertIn("branch-complexity", categories)

    def test_relative_import_cycles_are_reported_once(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            a = self.make_file(root, "src/a.ts", "import { b } from './b';\nexport const a = b;")
            b = self.make_file(root, "src/b.ts", "import { a } from './a';\nexport const b = a;")
            result = self.run_audit(root, a, b)
            cycles = [item for item in result.findings if item.category == "import-cycle"]
            self.assertEqual(1, len(cycles))
            self.assertEqual("medium", cycles[0].severity)
            self.assertIn("src/a.ts", cycles[0].evidence)
            self.assertIn("src/b.ts", cycles[0].evidence)

    def test_control_statements_are_not_detected_as_functions(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = self.make_file(root, "src/control.ts", "if (enabled) {\n  run();\n}\n")
            result = self.run_audit(root, source)
            self.assertEqual([], result.metrics[0].functions)

    def test_schema_directory_is_not_blanket_exempted(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = self.make_file(root, "src/schema/resolvers.ts", "export const resolve = () => 1;\n")
            result = self.run_audit(root, source)
            self.assertEqual(1, result.scanned_files)
            self.assertEqual(0, result.skipped_exempt_files)

    def test_include_exempt_audits_generated_source_when_requested(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = self.make_file(root, "generated/client.ts", "\n".join("const x = 1;" for _ in range(410)))
            result = self.run_audit(root, source, include_exempt=True)
            self.assertEqual(1, result.scanned_files)
            self.assertTrue(any(item.category == "large-file" for item in result.findings))

    def test_high_relative_import_fanout_is_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            imports = []
            paths = []
            for index in range(12):
                paths.append(self.make_file(root, f"src/dep{index}.ts", f"export const value{index} = {index};\n"))
                imports.append(f"import {{ value{index} }} from './dep{index}';")
            source = self.make_file(root, "src/coordinator.ts", "\n".join(imports))
            result = self.run_audit(root, source, *paths)
            finding = next(item for item in result.findings if item.category == "high-fan-out")
            self.assertEqual("medium", finding.severity)
            self.assertIn("fan-out 12", finding.evidence)

    def test_typescript_js_import_suffix_resolves_to_ts_source(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            a = self.make_file(root, "src/a.ts", "import { b } from './b.js';\nexport const a = b;")
            b = self.make_file(root, "src/b.ts", "import { a } from './a.js';\nexport const b = a;")
            result = self.run_audit(root, a, b)
            self.assertEqual(1, len([item for item in result.findings if item.category == "import-cycle"]))

    def test_large_dependency_graph_does_not_hit_recursion_limit(self):
        graph = {f"node-{index}": {f"node-{index + 1}"} for index in range(1500)}
        graph["node-1500"] = {"node-1499"}
        components = AUDIT.audit.__globals__["strongly_connected_components"](graph)
        self.assertEqual([["node-1499", "node-1500"]], components)

    def test_generic_module_and_function_names_are_low_severity(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = self.make_file(root, "src/utils.ts", "export function helper() {\n  return 1;\n}")
            result = self.run_audit(root, source)
            generic = [item for item in result.findings if item.category == "generic-name"]
            self.assertEqual(2, len(generic))
            self.assertTrue(all(item.severity == "low" for item in generic))

    def test_cli_json_and_fail_threshold(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_file(root, "huge.ts", "\n".join(f"const v{i} = {i};" for i in range(710)))
            completed = subprocess.run(
                [sys.executable, str(SCRIPT), "--root", str(root), "--format", "json", "--fail-on", "high"],
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(1, completed.returncode)
            payload = json.loads(completed.stdout)
            self.assertEqual(1, payload["scanned_files"])
            self.assertTrue(any(item["severity"] == "high" for item in payload["findings"]))

    def test_default_cli_exit_code_is_non_blocking(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_file(root, "huge.ts", "\n".join(f"const v{i} = {i};" for i in range(710)))
            completed = subprocess.run(
                [sys.executable, str(SCRIPT), "--root", str(root)],
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(0, completed.returncode)
            self.assertIn("not mandatory file splits", completed.stdout)


if __name__ == "__main__":
    unittest.main()
