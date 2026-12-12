#!/usr/bin/env python3
"""Check the working tree for common public-release mistakes."""

from __future__ import annotations

import hashlib
import os
import re
import stat
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "README.md",
    "README.en.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "THIRD_PARTY_NOTICES.md",
    "PUBLICATION_CHECKLIST.md",
    "config/proxy-groups.yaml",
    "research/ChinaGaming-audit.md",
    "research/ChinaGaming-audit.en.md",
}
FORBIDDEN = {
    "/Users/": "absolute local user path",
    "libradns.com": "removed private hostname",
    "gt2-rs-weissach.pro": "removed private hostname",
    "rainbose/Config": "source without confirmed redistribution license",
    "@gmail.com": "personal email address",
}
PLACEHOLDER = "YOUR_GITHUB_USERNAME"
PUBLIC_ENV_TEMPLATES = {".env.example", ".env.sample", ".env.template"}
SOCIAL_PREVIEW = Path("assets/social-preview.png")
EMAIL_PATTERN = re.compile(
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
)
SECRET_PATTERNS = {
    "GitHub token": re.compile(r"\b(?:ghp_|github_pat_)[A-Za-z0-9_]{20,}\b"),
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "Slack token": re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"),
    "OpenAI-style key": re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"),
    "private key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "signed URL": re.compile(
        r"https?://\S+[?&](?:token|sig|signature|auth|key|expires)=",
        re.IGNORECASE,
    ),
}


def git_output(*args: str) -> bytes:
    return subprocess.run(
        ["git", *args], cwd=ROOT, check=True, capture_output=True
    ).stdout


def public_files() -> dict[Path, tuple[bytes, str]]:
    """Return candidate paths, their Git modes, and their indexed object IDs."""
    files = {}
    for record in git_output("ls-files", "--stage", "-z").split(b"\0"):
        if not record:
            continue
        metadata, name = record.split(b"\t", 1)
        mode, object_id, stage = metadata.split()
        if stage != b"0":
            raise ValueError("resolve unmerged paths before checking the public candidate")
        relative = Path(os.fsdecode(name))
        if relative != Path(__file__).resolve().relative_to(ROOT):
            files[relative] = (mode, object_id.decode("ascii"))
    return files


def working_file(relative: Path) -> bytes:
    path = ROOT / relative
    # A non-regular path can point outside the candidate, including via an
    # intermediate directory. Check the entire path before opening it.
    if path.resolve() != path or not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError("expected a regular file within the working tree")
    return path.read_bytes()


def preview_problems(data: bytes) -> list[str]:
    problems = []
    if len(data) >= 24 and data.startswith(b"\x89PNG\r\n\x1a\n"):
        width, height = struct.unpack(">II", data[16:24])
        if (width, height) != (1280, 640):
            problems.append(f"social preview must be 1280x640, got {width}x{height}")
    else:
        problems.append("social preview is not a valid PNG")
    if len(data) >= 1_000_000:
        problems.append(f"social preview must be under 1 MB, got {len(data)} bytes")
    return problems


def affected_commit_ids(exposed: set[str]) -> list[str]:
    """Get location details only after the history check detects a problem."""
    metadata = subprocess.run(
        ["git", "log", "-z", "--format=%H%x00%ae%x00%ce", "HEAD"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        errors="replace",
    )
    fields = metadata.stdout.removesuffix("\0").split("\0")
    if len(fields) % 3:
        return []
    return [
        commit[:12]
        for commit, author, committer in zip(fields[::3], fields[1::3], fields[2::3])
        if re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", commit)
        and (author in exposed or committer in exposed)
    ]


def main() -> int:
    release_mode = "--release" in sys.argv[1:]
    problems: list[str] = []
    placeholders: set[str] = set()
    present: set[Path] = set()

    try:
        files = public_files()
        object_format = git_output("rev-parse", "--show-object-format").strip().decode("ascii")
    except (OSError, subprocess.CalledProcessError, ValueError):
        print("error: cannot determine the public Git candidate", file=sys.stderr)
        return 1

    for relative, (mode, object_id) in files.items():
        if mode not in {b"100644", b"100755"}:
            problems.append(f"{relative}: Git candidate must contain a regular file")
            continue
        if any(
            (part == ".env" or part.startswith(".env.")) and part not in PUBLIC_ENV_TEMPLATES
            for part in relative.parts
        ):
            problems.append(f"{relative}: private environment file cannot be published")
            continue
        try:
            live = working_file(relative)
            present.add(relative)
        except FileNotFoundError:
            live = None
        except (OSError, RuntimeError, ValueError):
            problems.append(f"{relative}: cannot read a regular worktree file")
            continue

        candidates = [live] if live is not None else []
        if live is not None:
            blob_hash = hashlib.new(object_format, f"blob {len(live)}\0".encode("ascii"))
            blob_hash.update(live)
            matches_index = blob_hash.hexdigest() == object_id
        else:
            matches_index = False
        if not matches_index:
            try:
                indexed = git_output("cat-file", "blob", object_id)
            except (OSError, subprocess.CalledProcessError):
                problems.append(f"{relative}: cannot read the indexed public file")
                continue
            if indexed != live:
                candidates.append(indexed)

        for data in candidates:
            if relative == SOCIAL_PREVIEW:
                problems.extend(preview_problems(data))
            try:
                text = data.decode("utf-8")
            except UnicodeDecodeError:
                continue
            for value, description in FORBIDDEN.items():
                if value in text:
                    problems.append(f"{relative}: {description}")
            for description, pattern in SECRET_PATTERNS.items():
                if pattern.search(text):
                    problems.append(f"{relative}: possible {description}")
            for email in EMAIL_PATTERN.findall(text):
                if not email.lower().endswith("@users.noreply.github.com"):
                    problems.append(f"{relative}: public email address {email}")
            if PLACEHOLDER in text:
                placeholders.add(str(relative))

    missing = sorted(REQUIRED - {path.as_posix() for path in present})
    if missing:
        problems.append(f"missing required public files: {', '.join(missing)}")
    if SOCIAL_PREVIEW not in present:
        problems.append("missing social preview: assets/social-preview.png")
    if release_mode and placeholders:
        problems.append(
            "repository owner placeholder remains in: "
            + ", ".join(sorted(placeholders))
        )
    if release_mode:
        metadata = subprocess.run(
            ["git", "log", "--format=%ae%n%ce", "HEAD"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
            errors="replace",
        ).stdout.splitlines()
        exposed = sorted(
            {
                email
                for email in metadata
                if email
                and email.lower() != "noreply@github.com"
                and not email.lower().endswith("@users.noreply.github.com")
            }
        )
        if exposed:
            affected = affected_commit_ids(set(exposed))
            problem = "public branch commit metadata exposes email"
            if affected:
                problem += (
                    f" in {len(affected)} commit(s); "
                    f"first affected IDs: {', '.join(affected[:5])}"
                )
            problems.append(problem)

    if problems:
        for problem in problems:
            safe_problem = EMAIL_PATTERN.sub("[email omitted]", problem)
            print(f"error: {safe_problem}", file=sys.stderr)
        return 1

    print(f"Public candidate check passed ({len(files)} Git paths).")
    if placeholders:
        print(
            "Release warning: replace YOUR_GITHUB_USERNAME before public push "
            "(enforced by --release)."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
