"""Exercise active helpers against isolated fixtures, never live accounts."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from support import ROOT, load_checker

REF = ROOT / "skills/manual/tool/ref/scripts/prepare_ref_workspace.py"
ERROR = ROOT / "skills/manual/review/error-boundary"


class ReferenceWorkspaceTests(unittest.TestCase):
    def run_helper(self, root, *extra):
        return subprocess.run([sys.executable, str(REF), "--project-root", str(root),
                               "--topic", "Fixture", *extra], capture_output=True, text=True, timeout=10)

    def test_initialization_preserves_existing_notes_and_ignore_rules_on_rerun(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / ".gitignore").write_text("user-rule\n")
            first = self.run_helper(root)
            self.assertEqual(first.returncode, 0, first.stderr)
            result = json.loads(first.stdout)
            self.assertEqual(result["doc_status"], "created")
            self.assertTrue((root / ".ref/repos").is_dir())
            notes = root / "docs/ref.md"
            notes.write_text("User-maintained reference notes\n")
            second = self.run_helper(root)
            self.assertEqual(second.returncode, 0, second.stderr)
            self.assertEqual(notes.read_text(), "User-maintained reference notes\n")
            self.assertEqual((root / ".gitignore").read_text().splitlines().count(".ref/"), 1)
            self.assertIn("user-rule", (root / ".gitignore").read_text())

    def test_rejects_escape_before_creating_any_project_output(self):
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            for index, args in enumerate([
                ["--docs-path", "../outside.md"],
                ["--ref-dir", str(parent / "external")],
            ]):
                root = parent / str(index)
                root.mkdir()
                result = self.run_helper(root, *args)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(list(root.iterdir()), [])
            self.assertFalse((parent / "outside.md").exists())
            self.assertFalse((parent / "external").exists())

    def test_rejects_symlink_escape_without_touching_target(self):
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            root, outside = parent / "project", parent / "outside"
            root.mkdir()
            outside.mkdir()
            (root / ".ref").symlink_to(outside, target_is_directory=True)
            result = self.run_helper(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(list(outside.iterdir()), [])
            self.assertFalse((root / "docs").exists())


class ErrorBoundaryHelperTests(unittest.TestCase):
    def test_cli_writes_consistent_json_and_reports_fixture_mismatch(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "scripts").mkdir()
            (root / "references").mkdir()
            script = root / "scripts/dry_run_routing_cases.py"
            script.write_bytes((ERROR / "scripts/dry_run_routing_cases.py").read_bytes())
            cases = json.loads((ERROR / "references/routing-cases.json").read_text())
            fixture = root / "references/routing-cases.json"
            fixture.write_text(json.dumps(cases))
            output = root / "out/result.json"
            command = [sys.executable, str(script), "--output", str(output)]
            passed = subprocess.run(command, capture_output=True, text=True, timeout=10)
            self.assertEqual(passed.returncode, 0, passed.stderr)
            payload = json.loads(output.read_text())
            self.assertEqual(payload["case_count"], len(cases))
            self.assertEqual(payload["failure_count"], 0)
            cases[0]["expected_route"] = "NO_TRIGGER"
            fixture.write_text(json.dumps(cases))
            failed = subprocess.run(command, capture_output=True, text=True, timeout=10)
            self.assertEqual(failed.returncode, 1)
            self.assertEqual(json.loads(output.read_text())["failure_count"], 1)

    def test_fixture_validation_rejects_malformed_rubrics_and_duplicate_ids(self):
        path = ERROR / "scripts/validate_error_boundary_skill.py"
        spec = importlib.util.spec_from_file_location("error_boundary_validator", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        cases = json.loads((ERROR / "references/routing-cases.json").read_text())
        self.assertEqual(module.validate_fixture(cases), [])
        cases.append(dict(cases[0]))
        cases[0]["expected_route"] = []
        cases[0]["must_mention"] = "not an array"
        self.assertTrue(module.validate_fixture(cases))


class InstalledPackageTests(unittest.TestCase):
    def test_active_skills_validate_when_copied_without_the_repository(self):
        import shutil
        checker = load_checker()
        with tempfile.TemporaryDirectory() as directory:
            copied = Path(directory) / "skills"
            shutil.copytree(ROOT / "skills", copied, ignore=shutil.ignore_patterns("__pycache__"))
            self.assertEqual(checker.check_metadata(copied, None), [])


if __name__ == "__main__":
    unittest.main()
