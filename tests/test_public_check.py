"""Regression tests for release-only commit metadata checks."""

import io
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import public_check


class CommitEmailTests(unittest.TestCase):
    def run_check(self, *emails, release=True):
        argv = ["public_check.py"]
        if release:
            argv.append("--release")
        errors = io.StringIO()
        with (
            patch.object(public_check.sys, "argv", argv),
            patch.object(public_check, "public_files", return_value=[]),
            patch.object(
                public_check.subprocess,
                "run",
                return_value=SimpleNamespace(stdout="\n".join(emails)),
            ) as git_log,
            redirect_stdout(io.StringIO()),
            redirect_stderr(errors),
        ):
            status = public_check.main()
        return status, errors.getvalue(), git_log.called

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
