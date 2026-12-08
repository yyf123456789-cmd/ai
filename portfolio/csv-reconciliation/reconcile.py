#!/usr/bin/env python3
"""Compare two CSV files by a business key and export row-level differences."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd


def read_csv(path: Path) -> pd.DataFrame:
    # utf-8-sig transparently handles files with or without a UTF-8 BOM.
    return pd.read_csv(path, dtype=str, encoding="utf-8-sig").fillna("")


def reconcile(source: pd.DataFrame, target: pd.DataFrame, key: str) -> tuple[pd.DataFrame, dict]:
    for label, frame in (("source", source), ("target", target)):
        if key not in frame.columns:
            raise ValueError(f"Key column '{key}' is missing from {label}.")
        if frame[key].eq("").any():
            raise ValueError(f"Empty key values found in {label}.")
        if frame[key].duplicated().any():
            duplicates = frame.loc[frame[key].duplicated(keep=False), key].unique()[:5]
            raise ValueError(f"Duplicate keys in {label}: {', '.join(duplicates)}")

    source_cols = set(source.columns) - {key}
    target_cols = set(target.columns) - {key}
    common_cols = sorted(source_cols & target_cols)
    source_only_cols = sorted(source_cols - target_cols)
    target_only_cols = sorted(target_cols - source_cols)

    left = source.set_index(key, drop=False)
    right = target.set_index(key, drop=False)
    left_keys, right_keys = set(left.index), set(right.index)

    rows: list[dict] = []
    for record_key in sorted(right_keys - left_keys):
        rows.append({key: record_key, "difference_type": "ADDED",
                     "field": "", "source_value": "", "target_value": ""})
    for record_key in sorted(left_keys - right_keys):
        rows.append({key: record_key, "difference_type": "REMOVED",
                     "field": "", "source_value": "", "target_value": ""})

    changed_count = 0
    for record_key in sorted(left_keys & right_keys):
        for column in common_cols:
            old, new = left.at[record_key, column], right.at[record_key, column]
            if old != new:
                rows.append({key: record_key, "difference_type": "CHANGED",
                             "field": column, "source_value": old, "target_value": new})
                changed_count += 1

    differences = pd.DataFrame(
        rows, columns=[key, "difference_type", "field", "source_value", "target_value"]
    )
    summary = {
        "source_rows": int(len(source)),
        "target_rows": int(len(target)),
        "added_rows": int(len(right_keys - left_keys)),
        "removed_rows": int(len(left_keys - right_keys)),
        "changed_fields": changed_count,
        "unchanged_rows": int(len(left_keys & right_keys) -
                              differences.loc[differences["difference_type"] == "CHANGED", key].nunique()),
        "common_columns_compared": common_cols,
        "source_only_columns": source_only_cols,
        "target_only_columns": target_only_cols,
    }
    return differences, summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Reconcile two CSV files by a key column.")
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--target", required=True, type=Path)
    parser.add_argument("--key", required=True)
    parser.add_argument("--out", default=Path("output"), type=Path)
    args = parser.parse_args()

    source = read_csv(args.source)
    target = read_csv(args.target)
    differences, summary = reconcile(source, target, args.key)

    args.out.mkdir(parents=True, exist_ok=True)
    differences.to_csv(args.out / "differences.csv", index=False, encoding="utf-8-sig")
    (args.out / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
