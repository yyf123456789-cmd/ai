#!/usr/bin/env python3
"""Read-only diagnostic for trying candidate text encodings on a byte file."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


DEFAULT_ENCODINGS = ["utf-8", "cp932", "shift_jis", "euc_jp", "iso2022_jp"]


def inspect_bytes(data: bytes, encodings: list[str], preview_chars: int = 160) -> list[dict]:
    results = []
    for encoding in encodings:
        try:
            decoded = data.decode(encoding, errors="strict")
            round_trip = decoded.encode(encoding, errors="strict") == data
            results.append({
                "encoding": encoding,
                "decodable": True,
                "round_trip": round_trip,
                "preview": decoded[:preview_chars],
                "error": None,
            })
        except (UnicodeDecodeError, UnicodeEncodeError, LookupError) as exc:
            results.append({
                "encoding": encoding,
                "decodable": False,
                "round_trip": False,
                "preview": None,
                "error": str(exc),
            })
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--encodings", nargs="+", default=DEFAULT_ENCODINGS)
    parser.add_argument("--json", type=Path, help="Optional path to write a JSON report")
    args = parser.parse_args()

    data = args.file.read_bytes()
    results = inspect_bytes(data, args.encodings)
    report = {
        "file_name": args.file.name,
        "byte_length": len(data),
        "candidates": results,
        "warning": "A successful round-trip does not uniquely identify the intended encoding.",
    }
    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    print(rendered)
    if args.json:
        args.json.write_text(rendered + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
