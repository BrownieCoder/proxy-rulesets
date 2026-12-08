"""Check that a failed response does not discard a catalog verification run."""
import contextlib
import hashlib
import http.client
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import check_catalog_urls


class CatalogUrlCheck(unittest.TestCase):
    def test_short_response_still_records_results_for_every_url(self):
        good = b"public provider fixture"
        services = [
            {"path": "complete.yaml", "rawUrl": "https://example.org/complete.yaml"},
            {"path": "short.yaml", "rawUrl": "https://example.org/short.yaml"},
        ]

        def urlopen(request, timeout):
            response = io.BytesIO(good)
            response.status = 200
            if request.full_url == services[1]["rawUrl"]:
                response.read = Mock(side_effect=http.client.IncompleteRead(b"partial body", 15))
            return response

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            catalog = root / "catalog"
            catalog.mkdir()
            (catalog / "index.json").write_text(json.dumps({"services": services}))
            for service in services:
                (root / service["path"]).write_bytes(good)
            with (
                patch.object(check_catalog_urls, "ROOT", root),
                patch.object(sys, "argv", ["check_catalog_urls.py", "--record"]),
                patch.object(check_catalog_urls.urllib.request, "urlopen", side_effect=urlopen),
                contextlib.redirect_stdout(io.StringIO()),
            ):
                self.assertEqual(check_catalog_urls.main(), 1)
            complete, short = json.loads(
                (catalog / "online-verification.json").read_text()
            )["results"]
            self.assertEqual(complete["status"], 200)
            self.assertEqual(complete["sha256"], hashlib.sha256(good).hexdigest())
            self.assertTrue(complete["matchesSnapshotAtCheck"])
            self.assertEqual(short["status"], 0)
            self.assertEqual(short["error"], "IncompleteRead")
            self.assertNotIn("sha256", short)
