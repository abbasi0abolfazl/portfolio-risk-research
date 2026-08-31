#!/usr/bin/env python3
"""Dependency-free graph-health report for the Obsidian vault."""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path

EXCLUDED = {".git", ".obsidian", "work", "outputs", ".agents", ".agent", ".gemini"}
NON_NOTES = {"README.md", "Research-State.md", "Research-Agent.md", "Research Backlog.md", "Knowledge Gaps.md", "Source Ledger.md", "Concept.md", "Commercial-Idea.md", "AGENTS.md", "GEMINI.md"}
VIRTUAL_TITLES = {"Research State", "Research-Agent", "Research Backlog", "Knowledge Gaps", "Source Ledger", "AGENTS", "GEMINI"}
LINK = re.compile(r"\[\[([^]|#]+)(?:#[^]|]+)?(?:\|[^]]+)?\]\]")


def files(root: Path):
    return [p for p in root.rglob("*.md") if not (set(p.parts) & EXCLUDED) and p.name not in NON_NOTES]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--format", choices={"json", "markdown"}, default="markdown")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    paths = files(root)
    title_map = {p.stem: p for p in paths}
    outgoing, inbound, unresolved = {}, Counter(), Counter()
    for path in paths:
        targets = LINK.findall(path.read_text(encoding="utf-8"))
        outgoing[path.stem] = targets
        for target in targets:
            if target in title_map or target in VIRTUAL_TITLES:
                inbound[target] += 1
            else:
                unresolved[target] += 1
    orphan = sorted(title for title in title_map if inbound[title] == 0)
    top = sorted(((title, len(targets), inbound[title]) for title, targets in outgoing.items()), key=lambda x: (-x[1], x[0]))[:15]
    report = {"notes": len(paths), "edges": sum(len(v) for v in outgoing.values()), "unique_targets": len(unresolved), "unresolved_references": sum(unresolved.values()), "orphan_notes": orphan, "top_nodes": [{"title": t, "outgoing": o, "incoming": i} for t, o, i in top], "top_unresolved": [{"target": t, "references": n} for t, n in unresolved.most_common(25)]}
    if args.format == "json":
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0
    print("# Graph Health Report\n")
    print(f"- Notes: {report['notes']}")
    print(f"- Edges: {report['edges']}")
    print(f"- Unresolved targets: {report['unique_targets']} ({report['unresolved_references']} references)")
    print(f"- Orphan notes: {len(orphan)}\n")
    print("## Highest-degree notes\n")
    for node in report["top_nodes"]:
        print(f"- [[{node['title']}]] — outgoing {node['outgoing']}, incoming {node['incoming']}")
    print("\n## Most frequent unresolved targets\n")
    for item in report["top_unresolved"]:
        print(f"- `{item['target']}` — {item['references']} references")
    print("\n## Interpretation\n")
    print("Unresolved targets are not automatically defects: some are planned research nodes. Promote a target to a note only when it has a clear definition, provenance and meaningful relationship.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
