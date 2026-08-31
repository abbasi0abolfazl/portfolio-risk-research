#!/usr/bin/env python3
"""Emit a source-ledger-to-note usage map without dependencies."""
from __future__ import annotations
import re, sys
from collections import defaultdict
from pathlib import Path

SOURCE = re.compile(r"SRC-\d+")
LEDGER = re.compile(r"^\|\s*(SRC-\d+)\s*\|", re.M)
SKIP = {"README.md", "Research-State.md", "Research-Agent.md", "Research Backlog.md", "Knowledge Gaps.md", "Source Ledger.md", "Concept.md", "Commercial-Idea.md"}

def frontmatter(text: str) -> str:
    return text[:text.find("\n---", 4)] if text.startswith("---\n") else ""

def main(root_arg: str) -> int:
    root=Path(root_arg).resolve(); ledger=root/"91_Source_Ledger"/"Source Ledger.md"
    ids=LEDGER.findall(ledger.read_text(encoding="utf-8")); usage=defaultdict(list)
    for path in root.rglob("*.md"):
        if path.name in SKIP or set(path.parts)&{'.git','.obsidian','work','outputs'}: continue
        for source in SOURCE.findall(frontmatter(path.read_text(encoding="utf-8"))): usage[source].append(path.relative_to(root).as_posix())
    missing=[source for source in ids if not usage[source]]
    print("# Source Usage Report\n")
    print(f"- Ledger sources: {len(ids)}\n- Unreferenced: {len(missing)}\n")
    for source in ids:
        locations=usage[source]
        print(f"## {source}\n")
        if locations:
            for location in locations: print(f"- {location}")
        else: print("- _unreferenced_")
        print()
    return 1 if missing else 0

if __name__ == "__main__": raise SystemExit(main(sys.argv[1] if len(sys.argv)>1 else "."))
