import unittest

from diagnose_encoding import inspect_bytes


class EncodingDiagnosticTests(unittest.TestCase):
    def test_utf8_round_trip(self):
        original = "威海・東京・日本語".encode("utf-8")
        results = inspect_bytes(original, ["utf-8"])
        self.assertTrue(results[0]["decodable"])
        self.assertTrue(results[0]["round_trip"])
        self.assertIn("日本語", results[0]["preview"])

    def test_cp932_round_trip(self):
        original = "日本語のサンプル".encode("cp932")
        results = inspect_bytes(original, ["cp932"])
        self.assertTrue(results[0]["decodable"])
        self.assertTrue(results[0]["round_trip"])

    def test_invalid_encoding_name_is_reported(self):
        results = inspect_bytes(b"sample", ["not-a-real-encoding"])
        self.assertFalse(results[0]["decodable"])
        self.assertIsNotNone(results[0]["error"])


if __name__ == "__main__":
    unittest.main()
