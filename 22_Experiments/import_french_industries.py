#!/usr/bin/env python3
"""Create an auditable price-index fixture from a Kenneth French daily-return ZIP.

The output is research-only: cumulative indexes of value-weighted industry
portfolio returns, not investable security prices or product-ready data.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import zipfile
from datetime import date, datetime
from pathlib import Path

MISSING = {-99.99, -999.0}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def read_value_weighted_rows(source: Path) -> tuple[str, list[str], list[list[str]]]:
    with zipfile.ZipFile(source) as archive:
        members = archive.namelist()
        if len(members) != 1 or not members[0].endswith(".csv"):
            raise ValueError("expected one CSV member in source ZIP")
        lines = archive.read(members[0]).decode("utf-8-sig").splitlines()
    heading = next((i for i, line in enumerate(lines) if line.startswith(",") and "," in line[1:]), None)
    if heading is None:
        raise ValueError("could not locate value-weighted daily-return table")
    names = [item.strip() for item in next(csv.reader([lines[heading]]))[1:]]
    if len(names) < 2:
        raise ValueError("daily-return table needs at least two portfolios")
    rows: list[list[str]] = []
    for line in lines[heading + 1 :]:
        if not line.strip():
            break
        parsed = next(csv.reader([line]))
        if len(parsed) != len(names) + 1 or not parsed[0].strip().isdigit():
            raise ValueError("unexpected row in daily-return table")
        rows.append([item.strip() for item in parsed])
    return members[0], names, rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("source_zip", type=Path)
    parser.add_argument("--prices", type=Path, required=True)
    parser.add_argument("--metadata", type=Path, required=True)
    parser.add_argument("--source-url", required=True)
    parser.add_argument("--start", default="2016-01-01")
    parser.add_argument("--end", default="2025-12-31")
    args = parser.parse_args()
    start, end = date.fromisoformat(args.start), date.fromisoformat(args.end)
    if end <= start:
        raise ValueError("end must be after start")
    member, names, rows = read_value_weighted_rows(args.source_zip)
    selected = []
    for row in rows:
        observed = datetime.strptime(row[0], "%Y%m%d").date()
        values = [float(item) for item in row[1:]]
        if start <= observed <= end:
            if any(value in MISSING for value in values):
                raise ValueError(f"missing value on {observed.isoformat()}")
            selected.append((observed, values))
    if len(selected) < 100:
        raise ValueError("selected period has insufficient observations")
    indexes = [100.0] * len(names)
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["date", *names])
    for observed, returns_pct in selected:
        indexes = [level * (1.0 + ret / 100.0) for level, ret in zip(indexes, returns_pct)]
        writer.writerow([observed.isoformat(), *(f"{level:.10f}" for level in indexes)])
    args.prices.parent.mkdir(parents=True, exist_ok=True)
    args.prices.write_text(output.getvalue(), encoding="utf-8")
    metadata = {
        "verification_status": "unverified",
        "source_id": "SRC-011",
        "source_url": args.source_url,
        "source_sha256": sha256(args.source_zip),
        "source_member": member,
        "access_date": "2026-08-23",
        "portfolio_definition": f"Kenneth French {len(names)} Industry Portfolios, average value-weighted daily returns",
        "period": {"start": start.isoformat(), "end": end.isoformat(), "observations": len(selected)},
        "transformation": "Each index starts at 100 and compounds the source daily return percentage. Output is a research proxy, not adjusted security prices or investable performance.",
        "columns": names,
        "license_status": "not_verified_for_commercial_use",
        "investability": False,
        "corporate_actions": "Provider portfolio-return methodology; no independent corporate-action reconciliation was performed.",
        "calendar": "Provider US trading-day series; no independent exchange-calendar reconciliation was performed.",
        "derived_prices_file": str(args.prices),
        "derived_prices_sha256": sha256(args.prices),
    }
    args.metadata.parent.mkdir(parents=True, exist_ok=True)
    args.metadata.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(metadata, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
