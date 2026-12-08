import hashlib
import tempfile
import unittest
from pathlib import Path

from media_sync import inspect_manifest


class MediaSyncTests(unittest.TestCase):
    def test_valid_files_respect_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "one.bin"
            second = Path(tmp) / "two.bin"
            first.write_bytes(b"first")
            second.write_bytes(b"second")
            rows = [
                {"asset_id": "A1", "path": str(first),
                 "expected_sha256": hashlib.sha256(b"first").hexdigest()},
                {"asset_id": "A2", "path": str(second), "expected_sha256": ""},
            ]
            report, result = inspect_manifest(rows, 1)
            self.assertEqual([x["status"] for x in report], ["READY", "DEFERRED_LIMIT"])
            self.assertEqual(len(result["queue"]), 1)

    def test_missing_and_checksum_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            existing = Path(tmp) / "file.bin"
            existing.write_bytes(b"actual")
            rows = [
                {"asset_id": "MISSING", "path": str(Path(tmp) / "absent"), "expected_sha256": ""},
                {"asset_id": "BAD", "path": str(existing), "expected_sha256": "0" * 64},
            ]
            report, _ = inspect_manifest(rows, 5)
            self.assertEqual([x["status"] for x in report],
                             ["MISSING", "CHECKSUM_MISMATCH"])

    def test_duplicate_ids_are_not_queued(self):
        rows = [
            {"asset_id": "DUP", "path": "a", "expected_sha256": ""},
            {"asset_id": "DUP", "path": "b", "expected_sha256": ""},
        ]
        report, result = inspect_manifest(rows, 10)
        self.assertTrue(all(x["status"] == "DUPLICATE_ID" for x in report))
        self.assertEqual(result["queue"], [])

    def test_negative_limit_rejected(self):
        with self.assertRaises(ValueError):
            inspect_manifest([], -1)


if __name__ == "__main__":
    unittest.main()
