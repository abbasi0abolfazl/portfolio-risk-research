#!/usr/bin/env python3
"""Validate that high-priority evidence gaps have an accountable remediation path."""
from __future__ import annotations
import sys
from pathlib import Path

HEADERS = ["ID", "Evidence gap", "Owner role", "Exit artifact", "State"]
REQUIRED_IDS = {"EVD-001", "EVD-002", "EVD-003", "EVD-004", "EVD-005"}
STATES = {"open", "blocked", "in-progress", "done"}

def cells(line: str) -> list[str]:
    return [part.strip() for part in line.strip().strip("|").split("|")]

def main(root_arg: str = ".") -> int:
    root = Path(root_arg).resolve()
    path = root / "00_System" / "Research Backlog.md"
    if not path.exists():
        print("ERROR missing Research Backlog.md")
        return 1
    lines = path.read_text(encoding="utf-8").splitlines()
    index = next((i for i, line in enumerate(lines) if cells(line) == HEADERS), None)
    if index is None:
        print("ERROR evidence-remediation table header is missing or changed")
        return 1
    errors: list[str] = []; seen: set[str] = set(); rows = 0
    for line in lines[index + 2:]:
        if not line.startswith("|"):
            break
        row = cells(line)
        if not any(row):
            continue
        rows += 1
        if len(row) != len(HEADERS):
            errors.append(f"row {rows}: expected {len(HEADERS)} columns")
            continue
        entry = dict(zip(HEADERS, row))
        missing = [key for key, value in entry.items() if not value]
        if missing:
            errors.append(f"row {rows}: missing {', '.join(missing)}")
        if entry["ID"] in seen:
            errors.append(f"row {rows}: duplicate ID {entry['ID']}")
        seen.add(entry["ID"])
        if entry["State"] not in STATES:
            errors.append(f"row {rows}: invalid State {entry['State']!r}")
    missing_ids = sorted(REQUIRED_IDS - seen)
    if missing_ids:
        errors.append(f"missing required remediation IDs: {', '.join(missing_ids)}")
    print(f"evidence_remediation_items={rows} errors={len(errors)}")
    for error in errors:
        print("ERROR", error)
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
