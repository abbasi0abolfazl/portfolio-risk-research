#!/usr/bin/env python3
"""Validate reproducibility metadata for research dataset manifests."""
from __future__ import annotations

import hashlib
import json
import re
import sys
import argparse
from datetime import date
from pathlib import Path

REQUIRED = {
    "verification_status", "source_id", "source_url", "source_sha256", "source_member",
    "access_date", "portfolio_definition", "period", "transformation", "columns",
    "license_status", "investability", "corporate_actions", "calendar",
    "corporate_actions_status", "calendar_status",
    "derived_prices_file", "derived_prices_sha256",
}
SHA256 = re.compile(r"^[0-9a-f]{64}$")
SOURCE_ID = re.compile(r"^SRC-\d+$")
LEDGER_ROW = re.compile(r"^\|\s*(SRC-\d+)\s*\|", re.MULTILINE)
VERIFICATION = {"verified", "unverified", "not_applicable"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main(root_arg: str = ".", require_commercial: bool = False) -> int:
    root = Path(root_arg).resolve()
    manifests = sorted((root / "22_Experiments" / "data").glob("*_metadata.json"))
    ledger_path = root / "91_Source_Ledger" / "Source Ledger.md"
    ledger_ids = set(LEDGER_ROW.findall(ledger_path.read_text(encoding="utf-8"))) if ledger_path.exists() else set()
    errors: list[str] = []
    warnings: list[str] = []
    for path in manifests:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"invalid JSON: {path.relative_to(root)}: {exc}")
            continue
        missing = REQUIRED - data.keys()
        if missing:
            errors.append(f"missing {sorted(missing)}: {path.relative_to(root)}")
            continue
        if data["verification_status"] not in {"verified", "unverified"}:
            errors.append(f"invalid verification_status: {path.relative_to(root)}")
        if not SOURCE_ID.fullmatch(str(data["source_id"])):
            errors.append(f"invalid source_id: {path.relative_to(root)}")
        elif data["source_id"] not in ledger_ids:
            errors.append(f"source_id not in Source Ledger: {path.relative_to(root)}")
        for field in ("source_sha256", "derived_prices_sha256"):
            if not SHA256.fullmatch(str(data[field])):
                errors.append(f"invalid {field}: {path.relative_to(root)}")
        try:
            start = date.fromisoformat(data["period"]["start"])
            end = date.fromisoformat(data["period"]["end"])
            observations = int(data["period"]["observations"])
            if end <= start or observations < 100:
                raise ValueError("invalid period range or observations")
        except (KeyError, TypeError, ValueError) as exc:
            errors.append(f"invalid period: {path.relative_to(root)}: {exc}")
        columns = data["columns"]
        if not isinstance(columns, list) or len(columns) < 2 or len(set(columns)) != len(columns):
            errors.append(f"invalid columns: {path.relative_to(root)}")
        if not isinstance(data["investability"], bool):
            errors.append(f"investability must be boolean: {path.relative_to(root)}")
        for field in ("corporate_actions_status", "calendar_status"):
            if data[field] not in VERIFICATION:
                errors.append(f"invalid {field}: {path.relative_to(root)}")
        derived = root / data["derived_prices_file"]
        if not derived.is_file():
            errors.append(f"missing derived_prices_file: {path.relative_to(root)}")
        elif sha256(derived) != data["derived_prices_sha256"]:
            errors.append(f"derived_prices_sha256 mismatch: {path.relative_to(root)}")
        if data["license_status"] == "not_verified_for_commercial_use":
            warnings.append(f"commercial license unverified: {path.relative_to(root)}")
        if require_commercial:
            commercial_failures = []
            if data["verification_status"] != "verified": commercial_failures.append("verification_status")
            if data["license_status"] != "verified_for_commercial_use": commercial_failures.append("license_status")
            if data["investability"] is not True: commercial_failures.append("investability")
            if data["corporate_actions_status"] != "verified": commercial_failures.append("corporate_actions_status")
            if data["calendar_status"] != "verified": commercial_failures.append("calendar_status")
            if commercial_failures:
                errors.append(f"not commercial-ready ({', '.join(commercial_failures)}): {path.relative_to(root)}")
    print(f"manifests={len(manifests)} errors={len(errors)} warnings={len(warnings)}")
    for item in errors:
        print("ERROR", item)
    for item in warnings:
        print("WARN", item)
    return 1 if errors else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--require-commercial", action="store_true", help="reject datasets not verified, licensed, investable, corporate-action and calendar verified")
    args = parser.parse_args()
    raise SystemExit(main(args.root, args.require_commercial))
