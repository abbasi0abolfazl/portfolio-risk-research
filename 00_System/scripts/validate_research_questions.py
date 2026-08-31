#!/usr/bin/env python3
"""Ensure atomic research questions have a falsifiable, decision-ready structure."""
from __future__ import annotations
import sys
from pathlib import Path

REQUIRED = {"## Hypothesis", "## Data and method", "## Output and decision", "## Falsifier and limitations"}

def main(root_arg: str = ".") -> int:
    root = Path(root_arg).resolve()
    errors: list[str] = []; checked = 0
    for path in sorted((root / "21_Research_Questions").glob("Question *.md")):
        checked += 1
        headings = {line.strip() for line in path.read_text(encoding="utf-8").splitlines()}
        missing = sorted(REQUIRED - headings)
        if missing: errors.append(f"{path.relative_to(root)}: missing {', '.join(missing)}")
    print(f"research_questions={checked} errors={len(errors)}")
    for error in errors: print("ERROR", error)
    return 1 if errors else 0

if __name__ == "__main__": raise SystemExit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
