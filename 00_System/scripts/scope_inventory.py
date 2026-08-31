#!/usr/bin/env python3
"""Report structural coverage of the user-requested research OS scope."""
from __future__ import annotations
import re
import sys
from pathlib import Path

FOLDERS = [
    "00_System", "01_MOCs", "02_Concepts", "03_Portfolio_Management", "04_Risk_Management",
    "05_Asset_Pricing", "06_Asset_Allocation", "07_Optimization", "08_Quant_Methods", "09_Economics",
    "10_Behavioral_Finance", "11_Asset_Classes", "12_Derivatives", "13_Factor_Investing",
    "14_Market_Microstructure", "15_Performance", "16_Risk_Models", "17_Machine_Learning",
    "18_Companies", "19_Products", "20_Commercial_Ideas", "21_Research_Questions", "22_Experiments",
    "23_Datasets", "24_Papers", "25_Books", "26_Reports", "27_Tools", "28_Open_Source", "29_People",
    "30_Case_Studies", "31_Debates", "32_Observations", "33_Emerging_Trends", "90_Templates",
    "91_Source_Ledger", "92_Inbox", "99_Archive",
]
CORE_MOCS = [
    "Portfolio Management MOC", "Risk Management MOC", "Portfolio Optimization MOC", "Asset Allocation MOC",
    "Quantitative Finance MOC", "Factor Investing MOC", "Risk Models MOC", "Commercial Opportunities MOC",
    "Books MOC", "Research Questions MOC", "Iran Financial Markets MOC",
]

def count_notes(path: Path) -> int:
    return len(list(path.glob("*.md"))) if path.exists() else 0

def main(root_arg: str = ".") -> int:
    root = Path(root_arg).resolve()
    missing_folders = [name for name in FOLDERS if not (root / name).is_dir()]
    moc_titles = {p.stem for p in (root / "01_MOCs").glob("*.md")}
    missing_mocs = [name for name in CORE_MOCS if name not in moc_titles]
    initial = root / "21_Research_Questions" / "Initial Research Questions.md"
    seed_questions = len(re.findall(r"^\d+\.\s", initial.read_text(encoding="utf-8"), flags=re.M)) if initial.exists() else 0
    atomic_questions = len(list((root / "21_Research_Questions").glob("Question *.md")))
    print(f"required_folders={len(FOLDERS)} present_folders={len(FOLDERS)-len(missing_folders)}")
    print(f"core_mocs={len(CORE_MOCS)} present_mocs={len(CORE_MOCS)-len(missing_mocs)}")
    print(f"seed_questions={seed_questions} atomic_questions={atomic_questions}")
    print(f"companies={count_notes(root / '18_Companies')} products={count_notes(root / '19_Products')} books={count_notes(root / '25_Books')}")
    for name in missing_folders:
        print("ERROR missing folder", name)
    for name in missing_mocs:
        print("ERROR missing core MOC", name)
    if seed_questions < 30:
        print("ERROR fewer than 30 seed questions")
    return 1 if missing_folders or missing_mocs or seed_questions < 30 else 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
