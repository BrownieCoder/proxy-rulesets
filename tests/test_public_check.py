"""Regression tests for release-only commit metadata checks."""

import io
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import public_check


class CommitEmailTests(unittest.TestCase):
    def run_check(self, *emails, release=True):
        argv = ["public_check.py"]
        if release:
            argv.append("--release")
        errors = io.StringIO()
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory).resolve()

            def git(*args, env=None):
                subprocess.run(
                    ["git", *args], cwd=repo, env=env, check=True, capture_output=True
                )

            git("init", "--quiet")
            preview = repo / "assets" / "social-preview.png"
            preview.parent.mkdir()
            preview.write_bytes(bytes.fromhex(
                "89504e470d0a1a0a0000000d494844520000050000000280"
            ))
            git("add", "--", "assets/social-preview.png")
            for email in emails:
                env = {
                    **os.environ,
                    "GIT_AUTHOR_NAME": "Synthetic fixture",
                    "GIT_AUTHOR_EMAIL": email,
                    "GIT_COMMITTER_NAME": "Synthetic fixture",
                    "GIT_COMMITTER_EMAIL": email,
                }
                git("-c", "commit.gpgsign=false", "commit", "--allow-empty",
                    "--quiet", "-m", "Fixture", env=env)
            with (
                patch.object(public_check, "ROOT", repo),
                patch.object(public_check, "__file__", str(repo / "scripts/public_check.py")),
                patch.object(public_check, "REQUIRED", set()),
                patch.object(public_check.sys, "argv", argv),
                patch.object(public_check.subprocess, "run", wraps=subprocess.run) as git_calls,
                redirect_stdout(io.StringIO()),
                redirect_stderr(errors),
            ):
                status = public_check.main()
            history_read = any(call.args[0][:2] == ["git", "log"] for call in git_calls.call_args_list)
        return status, errors.getvalue(), history_read

    def test_release_accepts_github_web_flow_and_user_noreply_addresses(self):
        web_flow = "@".join(("noreply", "github.com"))
        user_noreply = "@".join(("example-user", "users.noreply.github.com"))
        self.assertEqual(self.run_check(web_flow, user_noreply), (0, "", True))

    def test_release_rejects_other_addresses(self):
        for local, domain in (("person", "example.test"), ("person", "github.com")):
            with self.subTest(domain=domain):
                status, errors, _ = self.run_check("@".join((local, domain)))
                self.assertEqual(status, 1)
                self.assertIn("commit metadata exposes email", errors)

    def test_default_check_ignores_commit_metadata(self):
        personal = "@".join(("person", "example.test"))
        self.assertEqual(self.run_check(personal, release=False), (0, "", False))
