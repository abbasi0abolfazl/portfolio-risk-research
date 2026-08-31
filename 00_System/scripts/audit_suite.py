#!/usr/bin/env python3
"""Run the vault's structural, provenance, research and commercial-audit gates."""
from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

BASE = [
    "validate_vault.py",
    "graph_report.py",
    "evidence_report.py",
    "source_usage_report.py",
    "taxonomy_coverage.py",
    "validate_dataset_manifests.py",
    "validate_commercial_evidence.py",
    "validate_commercial_ideas.py",
    "validate_research_questions.py",
    "validate_research_backlog.py",
    "scope_inventory.py",
]

def main(root_arg: str, commercial: bool) -> int:
    root = Path(root_arg).resolve(); scripts = root / "00_System" / "scripts"
    failures: list[str] = []
    commands = [(name, [sys.executable, str(scripts / name), str(root)]) for name in BASE]
    if commercial:
        commands.append(("validate_dataset_manifests.py --require-commercial", [sys.executable, str(scripts / "validate_dataset_manifests.py"), str(root), "--require-commercial"]))
    for label, command in commands:
        print(f"\n## {label}")
        result = subprocess.run(command, text=True)
        if result.returncode: failures.append(label)
    print(f"\naudit_mode={'commercial' if commercial else 'research'} failures={len(failures)}")
    for item in failures: print("FAILED", item)
    return 1 if failures else 0

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--commercial", action="store_true", help="require commercial-ready datasets in addition to research gates")
    args = parser.parse_args()
    raise SystemExit(main(args.root, args.commercial))
