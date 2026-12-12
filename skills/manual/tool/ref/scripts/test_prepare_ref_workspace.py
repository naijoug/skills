"""Run with python3 -B scripts/test_prepare_ref_workspace.py. Uses disposable Git repos."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().with_name("prepare_ref_workspace.py")


class ReferenceWorkspaceTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve() / "project"
        subprocess.run(["git", "init", "-q", self.root], check=True)

    def prepare(self, *args, expected=0):
        result = subprocess.run([sys.executable, "-B", SCRIPT, *args], cwd=self.root,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stderr)
        if not expected:
            return json.loads(result.stdout)

    def ignored(self, path):
        result = subprocess.run(["git", "-c", "core.excludesFile=/dev/null",
                                 "check-ignore", "-q", "--", path], cwd=self.root)
        self.assertIn(result.returncode, (0, 1))
        return result.returncode == 0

    def test_default_rerun_preserves_memo_and_ignore_file(self):
        ignore = self.root / ".gitignore"
        ignore.write_bytes(b"# local settings\r\n*.log\r\n")
        self.assertEqual(self.prepare()["doc_status"], "created")
        self.assertTrue(self.ignored(".ref/repos/example"))
        memo = self.root / "docs/ref.md"
        self.assertIn(".ref/repos/", memo.read_text())
        memo.write_text("existing notes")
        before = ignore.read_bytes()
        self.assertTrue(before.startswith(b"# local settings\r\n*.log\r\n"))
        self.assertEqual(self.prepare()["doc_status"], "exists")
        self.assertEqual(memo.read_text(), "existing notes")
        self.assertEqual(ignore.read_bytes(), before)

    def test_custom_layout_ignores_only_the_requested_directory(self):
        result = self.prepare("--ref-dir", "./local refs/", "--docs-path", "notes/refs.md")
        self.assertTrue(self.ignored("local refs/repos/example"))
        self.assertFalse(self.ignored("other/local refs/repos/example"))
        self.assertEqual(Path(result["repos_dir"]), self.root / "local refs/repos")
        self.assertIn("local refs/repos/", (self.root / "notes/refs.md").read_text())
        self.assertFalse((self.root / "docs").exists())

    def test_ignore_pattern_characters_are_literal(self):
        (self.root / ".gitignore").write_text("#sources/")
        self.prepare("--ref-dir", "#sources")
        self.assertTrue(self.ignored("#sources/repos/example"))
        self.prepare("--ref-dir", "review/[temp]")
        self.assertTrue(self.ignored("review/[temp]/repos/example"))
        self.assertFalse(self.ignored("review/t/repos/example"))

    def test_overwrite_status_reflects_actual_change(self):
        self.assertEqual(self.prepare("--overwrite")["doc_status"], "created")
        result = self.prepare("--overwrite", "--topic", "updated")
        self.assertEqual(result["doc_status"], "overwritten")
        self.assertIn("updated", Path(result["docs_path"]).read_text())

    def test_existing_file_in_memo_parent_does_not_leave_partial_setup(self):
        (self.root / "notes").write_text("keep")
        self.prepare("--docs-path", "notes/sub/ref.md", expected=2)
        self.assertEqual((self.root / "notes").read_text(), "keep")
        self.assertFalse((self.root / ".gitignore").exists())
        self.assertFalse((self.root / ".ref").exists())

    def test_invalid_layout_leaves_project_untouched(self):
        (self.root / "outside").symlink_to(self.root.parent)
        for args in [("--ref-dir", "outside/ref"), ("--docs-path", "../memo.md"),
                     ("--ref-dir", ".git/refs"), ("--docs-path", ".git/config"),
                     ("--ref-dir", "refs\nother"), ("--docs-path", ".gitignore"),
                     ("--docs-path", ".ref"), ("--docs-path", ".ref/memo.md"),
                     ("--ref-dir", "docs/ref.md/repos")]:
            with self.subTest(args=args):
                self.prepare(*args, expected=2)
                self.assertEqual({p.name for p in self.root.iterdir()}, {".git", "outside"})


if __name__ == "__main__":
    unittest.main()
