"""Check offline mirror provenance with a synthetic snapshot."""

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate import validate_tree


class SourceLockMetadata(unittest.TestCase):
    def test_rejects_stale_mirror_metadata_even_when_hash_matches(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "ruleset").mkdir()
            path = "ruleset/Example.yaml"
            url = "https://example.org/rules.yaml"
            data = b"payload:\n  - DOMAIN,example.org\n"
            (root / path).write_bytes(data)
            (root / "sources.json").write_text(
                json.dumps({"Example": {"path": path, "url": url}}), encoding="utf-8"
            )
            (root / "local-rulesets.json").write_text("{}", encoding="utf-8")
            record = {
                "path": path,
                "source_url": url,
                "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
            }
            lock_path = root / "sources.lock.json"

            for field, value in (
                ("path", "ruleset/Previous.yaml"),
                ("source_url", "https://example.org/previous.yaml"),
                ("bytes", len(data) + 1),
            ):
                with self.subTest(field=field):
                    stale = {**record, field: value}
                    lock_path.write_text(json.dumps({"rulesets": {"Example": stale}}), encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, f"{field} does not match"):
                        validate_tree(root)

            for records in ({}, {"Example": record, "Retired": record}):
                with self.subTest(providers=list(records)):
                    lock_path.write_text(json.dumps({"rulesets": records}), encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, "providers do not match"):
                        validate_tree(root)
