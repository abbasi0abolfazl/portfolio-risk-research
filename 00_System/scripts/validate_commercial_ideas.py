#!/usr/bin/env python3
"""Validate commercial-idea metadata and evidence-gated maturity states."""
from __future__ import annotations
import sys
import re
from pathlib import Path

REQUIRED = {"type", "status", "problem", "customer", "buyer", "user", "market", "solution", "existing_competitors", "differentiation", "data_requirements", "technical_complexity", "regulatory_complexity", "monetization", "business_model", "distribution", "moat", "risks", "mvp", "validation_method", "research_questions", "verification_status"}
EVIDENCE_HEADERS = ["ID", "Date", "Idea", "Segment/role", "Problem paraphrase", "Current workaround", "Evidence artifact", "Consent", "Signal", "Decision impact", "Next action"]
VALID_SIGNAL = {"confirmed", "contradicted", "ambiguous"}
ENTRY_ID = re.compile(r"^(INT|PILOT|PRICE)-\d{3,}$")
REQUIRED_HEADINGS = {"## Problem", "## Customer and buyer", "## Current solution", "## Proposed solution", "## Why now", "## Technology and data", "## Business model", "## MVP", "## Validation", "## Risks and unknowns", "## Research questions", "## Sources"}

def frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"): return {}
    end = text.find("\n---", 4)
    if end < 0: return {}
    return {k.strip(): v.strip() for line in text[4:end].splitlines() if ":" in line and not line.startswith(" ") for k, v in [line.split(":", 1)]}

def table_cells(line: str) -> list[str]:
    return [part.strip() for part in line.strip().strip("|").split("|")]

def evidence_by_idea(root: Path) -> tuple[dict[str, list[dict[str, str]]], list[str]]:
    path = root / "20_Commercial_Ideas" / "Commercial Evidence Log.md"
    if not path.exists(): return {}, ["Commercial Evidence Log.md is missing"]
    lines = path.read_text(encoding="utf-8").splitlines()
    header_index = next((i for i, line in enumerate(lines) if table_cells(line) == EVIDENCE_HEADERS), None)
    if header_index is None: return {}, ["Commercial Evidence Log.md has no valid header"]
    grouped: dict[str, list[dict[str, str]]] = {}
    errors: list[str] = []
    for n, line in enumerate(lines[header_index + 2:], start=header_index + 3):
        if not line.startswith("|"): continue
        row = table_cells(line)
        if not any(row): continue
        if len(row) != len(EVIDENCE_HEADERS):
            errors.append(f"Commercial Evidence Log.md:{n}: invalid column count")
            continue
        entry = dict(zip(EVIDENCE_HEADERS, row))
        if not ENTRY_ID.fullmatch(entry["ID"]) or entry["Signal"] not in VALID_SIGNAL:
            errors.append(f"Commercial Evidence Log.md:{n}: invalid ID or Signal")
            continue
        grouped.setdefault(entry["Idea"], []).append(entry)
    return grouped, errors

def main(root_arg: str) -> int:
    root = Path(root_arg).resolve(); errors=[]; checked=0
    evidence, log_errors = evidence_by_idea(root)
    errors.extend(log_errors)
    for path in (root / "20_Commercial_Ideas").glob("*.md"):
        text = path.read_text(encoding="utf-8"); meta=frontmatter(text)
        if meta.get("type") != "commercial-idea": continue
        checked += 1
        missing=sorted(k for k in REQUIRED if not meta.get(k))
        if missing: errors.append(f"{path.relative_to(root)}: missing {', '.join(missing)}")
        if meta.get("status") not in {"observation", "hypothesis", "validated", "deprecated"}: errors.append(f"{path.relative_to(root)}: invalid status")
        if meta.get("verification_status") not in {"verified", "unverified"}: errors.append(f"{path.relative_to(root)}: invalid verification_status")
        missing_headings = sorted(REQUIRED_HEADINGS - {line.strip() for line in text.splitlines()})
        if missing_headings:
            errors.append(f"{path.relative_to(root)}: missing headings {', '.join(missing_headings)}")
        idea_link = f"[[{path.stem}]]"
        entries = evidence.get(idea_link, [])
        if meta.get("status") == "hypothesis" and not entries:
            errors.append(f"{path.relative_to(root)}: hypothesis requires an evidence-log entry")
        if meta.get("status") == "validated":
            confirmed = sum(entry["Signal"] == "confirmed" for entry in entries)
            pilot = any(entry["ID"].startswith("PILOT-") and entry["Signal"] == "confirmed" for entry in entries)
            if confirmed < 5 or not pilot:
                errors.append(f"{path.relative_to(root)}: validated requires 5 confirmed signals and 1 confirmed pilot")
    print(f"commercial_ideas={checked} errors={len(errors)}")
    for error in errors: print("ERROR", error)
    return 1 if errors else 0

if __name__ == "__main__": raise SystemExit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
