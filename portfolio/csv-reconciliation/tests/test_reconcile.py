import unittest

import pandas as pd

from reconcile import reconcile


class ReconcileTests(unittest.TestCase):
    def test_classifies_added_removed_and_changed(self):
        source = pd.DataFrame([
            {"id": "A", "name": "Alpha", "amount": "10"},
            {"id": "B", "name": "Beta", "amount": "20"},
        ])
        target = pd.DataFrame([
            {"id": "A", "name": "Alpha", "amount": "11"},
            {"id": "C", "name": "Gamma", "amount": "30"},
        ])

        differences, summary = reconcile(source, target, "id")

        self.assertEqual(summary["added_rows"], 1)
        self.assertEqual(summary["removed_rows"], 1)
        self.assertEqual(summary["changed_fields"], 1)
        self.assertEqual(set(differences["difference_type"]),
                         {"ADDED", "REMOVED", "CHANGED"})

    def test_rejects_duplicate_keys(self):
        source = pd.DataFrame([{"id": "A"}, {"id": "A"}])
        target = pd.DataFrame([{"id": "A"}])
        with self.assertRaisesRegex(ValueError, "Duplicate keys"):
            reconcile(source, target, "id")

    def test_rejects_empty_keys(self):
        source = pd.DataFrame([{"id": ""}])
        target = pd.DataFrame([{"id": "A"}])
        with self.assertRaisesRegex(ValueError, "Empty key"):
            reconcile(source, target, "id")

    def test_rejects_missing_key_column(self):
        source = pd.DataFrame([{"code": "A"}])
        target = pd.DataFrame([{"id": "A"}])
        with self.assertRaisesRegex(ValueError, "missing"):
            reconcile(source, target, "id")


if __name__ == "__main__":
    unittest.main()
