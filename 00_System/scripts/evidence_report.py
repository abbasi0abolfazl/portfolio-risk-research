#!/usr/bin/env python3
"""Report provenance debt without treating missing citations as verified knowledge."""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path

EXCLUDED = {".git", ".obsidian", "work", "outputs", ".agents", ".agent", ".gemini"}
NON_NOTES = {"README.md", "Research-State.md", "Research-Agent.md", "Research Backlog.md", "Knowledge Gaps.md", "Source Ledger.md", "Concept.md", "Commercial-Idea.md", "AGENTS.md", "GEMINI.md"}
SRC = re.compile(r"SRC-\d+")
LEDGER_ROW = re.compile(r"^\|\s*(SRC-\d+)\s*\|", re.MULTILINE)


def parse(text: str) -> dict[str, str] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        return None
    result = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            result[key.strip()] = value.strip()
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--format", choices={"markdown", "json"}, default="markdown")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    rows = []
    for path in root.rglob("*.md"):
        if set(path.parts) & EXCLUDED or path.name in NON_NOTES:
            continue
        meta = parse(path.read_text(encoding="utf-8"))
        if meta:
            rows.append((path, meta))
    unverified = [(p, m) for p, m in rows if m.get("verification_status") == "unverified"]
    evidence_rows = [(p, m) for p, m in rows if m.get("domain") != "system"]
    eligible_rows = [(p, m) for p, m in evidence_rows if m.get("evidence_required") != "false"]
    no_sources = [(p, m) for p, m in eligible_rows if not SRC.findall(m.get("sources", ""))]
    verified_without_sources = [(p, m) for p, m in eligible_rows if m.get("verification_status") == "verified" and not SRC.findall(m.get("sources", ""))]
    priority_debt = [(p, m) for p, m in no_sources if m.get("importance") == "high"]
    ledger_path = root / "91_Source_Ledger" / "Source Ledger.md"
    ledger_ids = set(LEDGER_ROW.findall(ledger_path.read_text(encoding="utf-8"))) if ledger_path.exists() else set()
    used_ids = {source_id for _, meta in rows for source_id in SRC.findall(meta.get("sources", ""))}
    unknown_ids = sorted(used_ids - ledger_ids)
    unused_ids = sorted(ledger_ids - used_ids)
    report = {
        "notes": len(evidence_rows),
        "evidence_eligible_notes": len(eligible_rows),
        "unverified": len(unverified),
        "without_source_ids": len(no_sources),
        "verified_without_source_ids": len(verified_without_sources),
        "high_importance_without_source_ids": len(priority_debt),
        "ledger_source_ids": len(ledger_ids),
        "referenced_source_ids": len(used_ids),
        "unknown_source_ids": unknown_ids,
        "unreferenced_ledger_source_ids": unused_ids,
        "types": Counter(m.get("type", "missing") for _, m in rows),
        "priority_debt": [str(p.relative_to(root)) for p, _ in priority_debt[:30]],
    }
    if args.format == "json":
        report["types"] = dict(report["types"])
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0
    print("# Evidence Debt Report\n")
    for key in ("notes", "evidence_eligible_notes", "unverified", "without_source_ids", "verified_without_source_ids", "high_importance_without_source_ids", "ledger_source_ids", "referenced_source_ids"):
        print(f"- {key}: {report[key]}")
    if unknown_ids:
        print("- unknown_source_ids: " + ", ".join(unknown_ids))
    if unused_ids:
        print("- unreferenced_ledger_source_ids: " + ", ".join(unused_ids))
    print("\n## High-priority notes without source IDs\n")
    for item in report["priority_debt"]:
        print(f"- {item}")
    print("\n## Interpretation\n")
    print("A source ID records provenance, not truth. Notes marked evidence_required: false are navigation, template, log, or question scaffolding and are reported outside source debt; they must not be used as evidence. A verified eligible note without a source ID is metadata debt and should be sourced or downgraded before being relied upon.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
