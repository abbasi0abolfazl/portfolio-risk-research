#!/usr/bin/env python3
"""Validate non-sensitive commercial discovery evidence entries."""
from __future__ import annotations
import re
import sys
from pathlib import Path

HEADERS = ["ID", "Date", "Idea", "Segment/role", "Problem paraphrase", "Current workaround", "Evidence artifact", "Consent", "Signal", "Decision impact", "Next action"]
SIGNALS = {"confirmed", "contradicted", "ambiguous"}
CONSENT = {"documented", "not-required", "declined"}
ID = re.compile(r"^(INT|PILOT|PRICE)-\d{3,}$")
IDEA = re.compile(r"^\[\[[^\]]+\]\]$")

def cells(line: str) -> list[str]:
    return [part.strip() for part in line.strip().strip("|").split("|")]

def main(root_arg: str) -> int:
    path = Path(root_arg).resolve() / "20_Commercial_Ideas" / "Commercial Evidence Log.md"
    if not path.exists():
        print("ERROR missing Commercial Evidence Log.md")
        return 1
    lines = path.read_text(encoding="utf-8").splitlines()
    header_index = next((i for i, line in enumerate(lines) if cells(line) == HEADERS), None)
    if header_index is None:
        print("ERROR evidence-log table header is missing or changed")
        return 1
    errors: list[str] = []; count = 0; ids: set[str] = set()
    for line in lines[header_index + 2:]:
        if not line.startswith("|"):
            continue
        row = cells(line)
        if not any(row):
            continue
        count += 1
        if len(row) != len(HEADERS):
            errors.append(f"row {count}: expected {len(HEADERS)} columns")
            continue
        entry = dict(zip(HEADERS, row))
        required = [key for key, value in entry.items() if not value]
        if required: errors.append(f"row {count}: missing {', '.join(required)}")
        if entry["ID"] in ids: errors.append(f"row {count}: duplicate ID {entry['ID']}")
        ids.add(entry["ID"])
        if not ID.fullmatch(entry["ID"]): errors.append(f"row {count}: invalid ID")
        if not IDEA.fullmatch(entry["Idea"]): errors.append(f"row {count}: Idea must be one wiki-link")
        if entry["Consent"] not in CONSENT: errors.append(f"row {count}: invalid Consent")
        if entry["Signal"] not in SIGNALS: errors.append(f"row {count}: invalid Signal")
    print(f"commercial_evidence_entries={count} errors={len(errors)}")
    for error in errors: print("ERROR", error)
    return 1 if errors else 0

if __name__ == "__main__": raise SystemExit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
