#!/usr/bin/env python3
"""Validate a media manifest and build a bounded transfer queue."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path

FIELDS = ["asset_id", "path", "expected_sha256"]
REPORT_FIELDS = ["asset_id", "path", "status", "actual_sha256", "detail"]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inspect_manifest(rows: list[dict[str, str]], limit: int) -> tuple[list[dict], dict]:
    if limit < 0:
        raise ValueError("limit must be zero or greater")

    counts: dict[str, int] = {}
    for row in rows:
        asset_id = (row.get("asset_id") or "").strip()
        if asset_id:
            counts[asset_id] = counts.get(asset_id, 0) + 1

    report: list[dict] = []
    for row in rows:
        asset_id = (row.get("asset_id") or "").strip()
        raw_path = (row.get("path") or "").strip()
        expected = (row.get("expected_sha256") or "").strip().lower()

        if not asset_id or not raw_path:
            report.append(dict(asset_id=asset_id, path=raw_path, status="INVALID",
                               actual_sha256="", detail="asset_id and path are required"))
            continue
        if counts.get(asset_id, 0) > 1:
            report.append(dict(asset_id=asset_id, path=raw_path, status="DUPLICATE_ID",
                               actual_sha256="", detail="asset_id occurs more than once"))
            continue

        file_path = Path(raw_path)
        if not file_path.is_file():
            report.append(dict(asset_id=asset_id, path=raw_path, status="MISSING",
                               actual_sha256="", detail="file does not exist"))
            continue

        actual = sha256_file(file_path)
        if expected and actual != expected:
            report.append(dict(asset_id=asset_id, path=raw_path,
                               status="CHECKSUM_MISMATCH", actual_sha256=actual,
                               detail="SHA-256 does not match manifest"))
            continue

        report.append(dict(asset_id=asset_id, path=raw_path, status="READY",
                           actual_sha256=actual, detail="validated"))

    remaining = limit
    queue: list[dict] = []
    for item in report:
        if item["status"] != "READY":
            continue
        if remaining > 0:
            queue.append(item)
            remaining -= 1
        else:
            item["status"] = "DEFERRED_LIMIT"
            item["detail"] = "valid file deferred because the run limit was reached"

    summary = {
        "total": len(report),
        "queued": len(queue),
        "deferred_limit": sum(x["status"] == "DEFERRED_LIMIT" for x in report),
        "by_status": {
            status: sum(x["status"] == status for x in report)
            for status in sorted({x["status"] for x in report})
        },
    }
    return report, {"summary": summary, "queue": queue}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--limit", required=True, type=int)
    parser.add_argument("--out", type=Path, default=Path("output"))
    args = parser.parse_args()

    with args.manifest.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        missing = set(FIELDS) - set(reader.fieldnames or [])
        if missing:
            raise SystemExit(f"Missing manifest columns: {', '.join(sorted(missing))}")
        rows = list(reader)

    report, result = inspect_manifest(rows, args.limit)
    args.out.mkdir(parents=True, exist_ok=True)

    with (args.out / "report.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=REPORT_FIELDS)
        writer.writeheader()
        writer.writerows(report)

    with (args.out / "queue.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=REPORT_FIELDS)
        writer.writeheader()
        writer.writerows(result["queue"])

    (args.out / "summary.json").write_text(
        json.dumps(result["summary"], ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(result["summary"], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
