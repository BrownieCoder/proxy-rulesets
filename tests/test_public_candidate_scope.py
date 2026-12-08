"""Offline regression checks for the public candidate file boundary."""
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


class CandidateScope(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.base = Path(scratch.name).resolve()
        self.repo = self.base / "repo"
        self.repo.mkdir()
        self.git("init", "-q")
        self.preview = Path("preview.png")
        png_header = bytes.fromhex("89504e470d0a1a0a0000000d494844520000050000000280")
        (self.repo / self.preview).write_bytes(png_header)
        self.git("add", "--", str(self.preview))

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.repo, check=True, capture_output=True)

    def scan(self):
        output = io.StringIO()
        with (
            patch.object(public_check, "ROOT", self.repo),
            patch.object(public_check, "__file__", str(self.repo / "scripts/public_check.py")),
            patch.object(public_check, "REQUIRED", set()),
            patch.object(public_check, "SOCIAL_PREVIEW", self.preview),
            patch.object(public_check, "FORBIDDEN", {"review only marker": "review marker"}),
            patch.object(sys, "argv", ["public_check.py"]),
            contextlib.redirect_stderr(output),
            contextlib.redirect_stdout(output),
        ):
            return public_check.main(), output.getvalue()

    def test_untracked_and_ignored_files_are_not_candidate_inputs(self):
        (self.repo / "ignored").write_text("review only marker", encoding="utf-8")
        (self.repo / "untracked").write_text("review only marker", encoding="utf-8")
        (self.repo / ".gitignore").write_text("ignored\n", encoding="utf-8")
        self.assertEqual(self.scan()[0], 0)

    def test_each_distinct_version_of_a_candidate_file_is_validated(self):
        path = self.repo / "public.txt"
        for staged, working in (
            ("review only marker", "public contents"),
            ("public contents", "review only marker"),
        ):
            with self.subTest(staged=staged, working=working):
                path.write_text(staged, encoding="utf-8")
                self.git("add", "--", path.name)
                path.write_text(working, encoding="utf-8")
                code, log = self.scan()
                self.assertEqual(code, 1)
                self.assertIn("public.txt: review marker", log)

    def test_nested_candidate_path_must_be_a_regular_file_within_checkout(self):
        public_directory = self.repo / "data"
        public_directory.mkdir()
        (public_directory / "example.txt").write_text("public contents", encoding="utf-8")
        self.git("add", "--", "data/example.txt")
        parked = self.repo / "saved"
        public_directory.rename(parked)
        unrelated = self.base / "unrelated"
        unrelated.mkdir()
        (unrelated / "example.txt").write_text("regular fixture", encoding="utf-8")
        try:
            public_directory.symlink_to(unrelated, target_is_directory=True)
        except OSError:
            self.skipTest("fixture cannot create directory symlinks")
        code, log = self.scan()
        self.assertEqual(code, 1)
        self.assertIn("data/example.txt: cannot read a regular worktree file", log)
