"""Run with python3 -B scripts/test_artifacts.py. All data lives in disposable repos."""
import contextlib
import io
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock

import artifacts as app


class CloseoutTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.workspace = Path(tmp.name).resolve()
        self.repo = self.workspace / "example"
        subprocess.run(["git", "init", "-q", self.repo], check=True)
        app.WORKSPACE = self.workspace

    def cli(self, *args):
        with contextlib.redirect_stdout(io.StringIO()):
            return app.main(["--workspace", str(self.workspace), *args])

    def run_log(self, exit_code=0):
        self.cli("run", "example", "--output", "test.log", "--", sys.executable, "-c",
                 "import os,pathlib; pathlib.Path(os.environ['ARTIFACT_DIR'],'test.log').write_text('ok');"
                 f"raise SystemExit({exit_code})")
        return next((self.repo / app.MANAGED / "runs").iterdir())

    def test_read_only_and_stable_cache(self):
        before = set(self.repo.iterdir())
        self.cli()
        self.assertEqual(before, set(self.repo.iterdir()))
        for _ in range(2):
            probe = "import os; assert os.environ['GOCACHE'] == " + repr(str(self.repo / app.MANAGED / "cache/go-build"))
            self.assertEqual(self.cli("run", "example", "--", sys.executable, "-c", probe), 0)
        self.assertEqual(list((self.repo / app.MANAGED / "runs").iterdir()), [])

    def test_retention_and_scoped_apply(self):
        run = self.run_log()
        legacy = self.repo / ".qa/originals"
        legacy.mkdir(parents=True)
        image = legacy / "input.png"
        image.write_bytes(b"protected")
        with self.assertRaises(ValueError):
            self.cli("finish", "example", run.name, "--apply")
        with mock.patch.object(time, "time", return_value=time.time() + 8 * 86400):
            self.cli("finish", "example", run.name)
            self.assertTrue((run / "test.log").exists())
            with mock.patch.object(app, "ensure_idle", side_effect=ValueError("busy")):
                with self.assertRaises(ValueError):
                    self.cli("finish", "example", run.name, "--apply")
            with mock.patch.object(app, "ensure_idle"):
                self.cli("finish", "example", run.name, "--apply")
        self.assertFalse(run.exists())
        self.assertEqual(image.read_bytes(), b"protected")

    def test_failed_run_and_protected_files(self):
        run = self.run_log(1)
        with mock.patch.object(time, "time", return_value=time.time() + 31 * 86400):
            with self.assertRaises(ValueError):
                self.cli("finish", "example", run.name, "--apply")
            for name in ("KEEP", "backup.sql", "original.png", "migration.log"):
                (run / name).write_text("keep")
                with self.assertRaises(ValueError):
                    self.cli("finish", "example", run.name, "--resolved", "--apply")
                (run / name).unlink()
            log = run / "test.log"
            log.write_text("changed")
            with self.assertRaises(ValueError):
                app.review(run, True)
            log.unlink()
            log.symlink_to(self.workspace)
            with self.assertRaises(ValueError):
                app.review(run, True)

    def test_boundaries(self):
        (self.workspace / "alias").symlink_to(self.repo)
        for name in ("../escape", "alias", str(self.repo)):
            with self.assertRaises(ValueError):
                self.cli("run", name, "--", "true")
        with self.assertRaises(ValueError):
            self.cli("finish", "example", "../..", "--apply")
        (self.repo / ".tmp").symlink_to(self.workspace)
        with self.assertRaises(ValueError):
            self.cli("run", "example", "--", "true")


if __name__ == "__main__":
    unittest.main()
