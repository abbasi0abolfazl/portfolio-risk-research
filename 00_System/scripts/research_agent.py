#!/usr/bin/env python3
"""
Research Agent CLI and Automation Utility for Portfolio & Risk Research OS.
Automates note creation, source registration, report regeneration, and audit verification.
"""
from __future__ import annotations

import argparse
import datetime
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
SYSTEM_DIR = ROOT_DIR / "00_System"
LEDGER_PATH = ROOT_DIR / "91_Source_Ledger" / "Source Ledger.md"
MOCS_DIR = ROOT_DIR / "01_MOCs"

SOURCE_ID_RE = re.compile(r"SRC-(\d+)")


def get_next_source_id() -> str:
    """Find the next sequential SRC-XXX ID from Source Ledger."""
    if not LEDGER_PATH.exists():
        return "SRC-001"
    content = LEDGER_PATH.read_text(encoding="utf-8")
    matches = [int(m) for m in SOURCE_ID_RE.findall(content)]
    if not matches:
        return "SRC-001"
    next_num = max(matches) + 1
    return f"SRC-{next_num:03d}"


def add_source(
    title: str,
    source_type: str,
    author: str,
    year: str,
    url: str,
    topic: str,
    quality: str = "B",
    notes: str = "",
) -> str:
    """Add a new source row to Source Ledger."""
    source_id = get_next_source_id()
    today = datetime.date.today().isoformat()
    # Format table row: | ID | Title | Type | Author | Year | URL | Access Date | Topic | Quality | Notes |
    row = f"| {source_id} | {title} | {source_type} | {author} | {year} | {url} | {today} | {topic} | {quality} | {notes} |\n"

    content = LEDGER_PATH.read_text(encoding="utf-8")
    # Append before the final note or at the end of the table
    if "> این ledger عمداً کوچک است" in content:
        content = content.replace(
            "> این ledger عمداً کوچک است", f"{row}\n> این ledger عمداً کوچک است"
        )
    else:
        content += row

    LEDGER_PATH.write_text(content, encoding="utf-8")
    print(f"Added source: {source_id} - {title}")
    return source_id


def create_note(
    title: str,
    folder: str,
    note_type: str,
    domain: str,
    sources: list[str],
    related: list[str],
    aliases: list[str] | None = None,
    tags: list[str] | None = None,
    importance: str = "medium",
    confidence: str = "medium",
    maturity: str = "developing",
    verification_status: str = "verified",
    content: str = "",
    moc_title: str | None = None,
) -> Path:
    """Create a new atomic note with valid frontmatter and connect it to MOC."""
    target_dir = ROOT_DIR / folder
    target_dir.mkdir(parents=True, exist_ok=True)
    target_path = target_dir / f"{title}.md"

    if target_path.exists():
        raise FileExistsError(f"Note already exists: {target_path}")

    today = datetime.date.today().isoformat()
    aliases_str = ", ".join(aliases or [title])
    tags_str = ", ".join(tags or [domain, note_type])
    sources_str = ", ".join(sources)
    related_str = ", ".join(f"[[{r}]]" for r in related)

    frontmatter = f"""---
type: {note_type}
domain: {domain}
maturity: {maturity}
importance: {importance}
confidence: {confidence}
created: {today}
updated: {today}
aliases: [{aliases_str}]
tags: [{tags_str}]
sources: [{sources_str}]
related: [{related_str}]
verification_status: {verification_status}
---

# {title}

{content}
"""
    target_path.write_text(frontmatter, encoding="utf-8")
    print(f"Created note: {target_path.relative_to(ROOT_DIR)}")

    # Add backlink to MOC if specified
    if moc_title:
        moc_path = MOCS_DIR / f"{moc_title}.md"
        if moc_path.exists():
            moc_content = moc_path.read_text(encoding="utf-8")
            link = f"[[{title}]]"
            if link not in moc_content:
                moc_content += f"\n- {link}\n"
                moc_path.write_text(moc_content, encoding="utf-8")
                print(f"Linked {title} to {moc_title}")

    return target_path


def run_audit(root: Path) -> int:
    """Run audit suite."""
    script = SYSTEM_DIR / "scripts" / "audit_suite.py"
    res = subprocess.run([sys.executable, str(script), str(root)])
    return res.returncode


def refresh_reports(root: Path) -> None:
    """Refresh Graph Health and Evidence Debt reports."""
    graph_script = SYSTEM_DIR / "scripts" / "graph_report.py"
    evidence_script = SYSTEM_DIR / "scripts" / "evidence_report.py"

    subprocess.run([sys.executable, str(graph_script), str(root), "--format", "markdown"])
    subprocess.run([sys.executable, str(evidence_script), str(root), "--format", "markdown"])
    print("Reports updated successfully.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Portfolio Research Agent CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # audit command
    subparsers.add_parser("audit", help="Run full audit suite")

    # refresh-reports command
    subparsers.add_parser("refresh-reports", help="Regenerate Graph Health and Evidence Debt reports")

    # add-source command
    p_src = subparsers.add_parser("add-source", help="Add a source to Source Ledger")
    p_src.add_argument("--title", required=True, help="Source title")
    p_src.add_argument("--type", required=True, dest="source_type", help="Source type (paper, book, doc, etc.)")
    p_src.add_argument("--author", required=True, help="Author / Organization")
    p_src.add_argument("--year", required=True, help="Publication year")
    p_src.add_argument("--url", required=True, help="Source URL / DOI")
    p_src.add_argument("--topic", required=True, help="Core topic")
    p_src.add_argument("--quality", default="B", choices=["A", "B", "C", "D"], help="Source quality rating")
    p_src.add_argument("--notes", default="", help="Methodological / provenance notes")

    # new-note command
    p_note = subparsers.add_parser("new-note", help="Create a new atomic note")
    p_note.add_argument("--title", required=True, help="Note title")
    p_note.add_argument("--folder", required=True, help="Subdirectory (e.g. 02_Concepts)")
    p_note.add_argument("--type", required=True, dest="note_type", help="Note type")
    p_note.add_argument("--domain", required=True, help="Domain")
    p_note.add_argument("--sources", nargs="*", default=[], help="Source IDs")
    p_note.add_argument("--related", nargs="*", default=[], help="Related note titles")
    p_note.add_argument("--aliases", nargs="*", default=[], help="Aliases")
    p_note.add_argument("--tags", nargs="*", default=[], help="Tags")
    p_note.add_argument("--importance", default="medium", choices=["low", "medium", "high"])
    p_note.add_argument("--confidence", default="medium", choices=["low", "medium", "high"])
    p_note.add_argument("--maturity", default="developing", choices=["seed", "developing", "evergreen", "needs-review", "deprecated"])
    p_note.add_argument("--verification", default="verified", choices=["verified", "unverified"], dest="verification_status")
    p_note.add_argument("--moc", default=None, dest="moc_title", help="Target MOC title to add link")

    args = parser.parse_args()

    if args.command == "audit":
        return run_audit(ROOT_DIR)
    elif args.command == "refresh-reports":
        refresh_reports(ROOT_DIR)
        return 0
    elif args.command == "add-source":
        add_source(
            title=args.title,
            source_type=args.source_type,
            author=args.author,
            year=args.year,
            url=args.url,
            topic=args.topic,
            quality=args.quality,
            notes=args.notes,
        )
        return 0
    elif args.command == "new-note":
        create_note(
            title=args.title,
            folder=args.folder,
            note_type=args.note_type,
            domain=args.domain,
            sources=args.sources,
            related=args.related,
            aliases=args.aliases,
            tags=args.tags,
            importance=args.importance,
            confidence=args.confidence,
            maturity=args.maturity,
            verification_status=args.verification_status,
            moc_title=args.moc_title,
        )
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
