#!/usr/bin/env python3
"""Lightweight, dependency-free structural checks for the research vault."""
from __future__ import annotations

import re
import sys
from pathlib import Path

EXCLUDED = {".git", ".obsidian", "work", "outputs", ".agents", ".agent", ".gemini"}
NON_NOTES = {"README.md", "Research-State.md", "Research-Agent.md", "Research Backlog.md", "Knowledge Gaps.md", "Source Ledger.md", "Concept.md", "Commercial-Idea.md", "AGENTS.md", "GEMINI.md"}
VIRTUAL_TITLES = {"README", "Research State", "Research-Agent", "Research Backlog", "Knowledge Gaps", "Source Ledger", "AGENTS", "GEMINI"}
REQUIRED = {"type", "maturity", "importance", "confidence", "created", "updated"}
WIKILINK = re.compile(r"\[\[([^]|#]+)(?:#[^]|]+)?(?:\|[^]]+)?\]\]")
SOURCE_ID = re.compile(r"SRC-\d+")


def notes(root: Path):
    return [p for p in root.rglob("*.md") if not (set(p.parts) & EXCLUDED) and p.name not in NON_NOTES]


def frontmatter(text: str):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        return None
    data = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip()
    return data


def main(root_arg: str) -> int:
    root = Path(root_arg).resolve()
    files = notes(root)
    ledger_path = root / "91_Source_Ledger" / "Source Ledger.md"
    ledger_ids = set(SOURCE_ID.findall(ledger_path.read_text(encoding="utf-8"))) if ledger_path.exists() else set()
    titles = {}
    errors = []
    warnings = []
    unresolved = {}
    backlinks = {p: 0 for p in files}
    for path in files:
        title = path.stem
        titles.setdefault(title, []).append(path)
        meta = frontmatter(path.read_text(encoding="utf-8"))
        if meta is None:
            errors.append(f"missing or malformed frontmatter: {path.relative_to(root)}")
            continue
        missing = REQUIRED - meta.keys()
        if missing:
            errors.append(f"missing {sorted(missing)}: {path.relative_to(root)}")
        if meta.get("maturity") not in {"seed", "developing", "evergreen", "needs-review", "deprecated"}:
            errors.append(f"invalid maturity: {path.relative_to(root)}")
        if meta.get("verification_status") == "unverified":
            warnings.append(f"unverified: {path.relative_to(root)}")
        if meta.get("domain") != "system" and meta.get("verification_status") == "verified" and not SOURCE_ID.findall(meta.get("sources", "")):
            warnings.append(f"verified note without source IDs: {path.relative_to(root)}")
        for source_id in SOURCE_ID.findall(meta.get("sources", "")):
            if source_id not in ledger_ids:
                errors.append(f"source not in ledger: {source_id}: {path.relative_to(root)}")
        for target in WIKILINK.findall(path.read_text(encoding="utf-8")):
            matches = [p for p in files if p.stem == target or str(p.with_suffix("")) == target]
            if target in VIRTUAL_TITLES:
                matches = [path]
            if not matches:
                unresolved.setdefault(target, []).append(str(path.relative_to(root)))
            else:
                backlinks[matches[0]] += 1
    for title, paths in titles.items():
        if len(paths) > 1:
            warnings.append("duplicate title: " + title + " -> " + ", ".join(str(p.relative_to(root)) for p in paths))
    for path, count in backlinks.items():
        if count == 0 and path.stem not in {"README", "Source Ledger"}:
            warnings.append(f"orphan note: {path.relative_to(root)}")
    for target, locations in sorted(unresolved.items()):
        warnings.append(f"unresolved link {target!r} ({len(locations)} refs; first: {locations[0]})")
    print(f"notes={len(files)} errors={len(errors)} warnings={len(warnings)} unresolved_targets={len(unresolved)}")
    for item in errors:
        print("ERROR", item)
    for item in warnings:
        print("WARN", item)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
