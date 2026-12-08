"""Offline checks of redacted release diagnostics."""
import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import public_check


class EmailDiagnostics(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.repo = Path(scratch.name).resolve()
        self.address = "fixture+private" + "@" + "example.org"
        self.git("init", "-q")
        assets = self.repo / "assets"
        assets.mkdir()
        png_header = bytes.fromhex("89504e470d0a1a0a0000000d494844520000050000000280")
        (assets / "social-preview.png").write_bytes(png_header)
        self.git("add", "--", "assets/social-preview.png")

    def git(self, *args):
        return subprocess.run(
            ["git", *args], cwd=self.repo, check=True, capture_output=True, text=True
        ).stdout.strip()

    def scan(self, *args):
        log = io.StringIO()
        with (
            patch.object(public_check, "ROOT", self.repo),
            patch.object(public_check, "__file__", str(self.repo / "scripts/public_check.py")),
            patch.object(public_check, "REQUIRED", set()),
            patch.object(sys, "argv", ["public_check.py", *args]),
            contextlib.redirect_stdout(log),
            contextlib.redirect_stderr(log),
        ):
            return public_check.main(), log.getvalue()

    def test_public_file_diagnostic_omits_original_email(self):
        note = self.repo / "note.txt"
        note.write_text(self.address, encoding="utf-8")
        self.git("add", "--", note.name)
        status, log = self.scan()
        self.assertEqual(status, 1)
        self.assertIn("note.txt: public email address [email omitted]", log)
        self.assertNotIn(self.address, log)

    def test_release_history_diagnostic_identifies_commit_without_email(self):
        self.git("-c", "user.name=Synthetic fixture", "-c",
                 f"user.email={self.address}", "commit", "-qm", "Fixture")
        status, log = self.scan("--release")
        self.assertEqual(status, 1)
        self.assertIn("public branch commit metadata exposes email in 1 commit(s)", log)
        self.assertIn(self.git("rev-parse", "HEAD")[:12], log)
        self.assertNotIn(self.address, log)

    def test_release_history_accepts_web_flow_without_reporting_it(self):
        web_flow = "@".join(("noreply", "github.com"))
        self.git("-c", "user.name=Synthetic web merge", "-c",
                 f"user.email={web_flow}", "commit", "-qm", "Web-merge fixture")
        self.assertEqual(self.scan("--release")[0], 0)
