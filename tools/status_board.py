#!/usr/bin/env python3
"""Rebuild planning/STATUS.md from planning/chapters.tsv, keeping each chapter's
existing Stage / Owner / Updated / Notes cells (matched by chapter id).

Usage: python3 tools/status_board.py   (from the repo root; run after editing chapters.tsv)
"""
import csv
import re
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAN = ROOT / "planning"
HEADER = [
    "# Chapter status board", "",
    "Stages: **0** transcribed → **1** gathered → **2** atomized → **3** outlined → **4** drafted → "
    "**5** verified → **6** Q&A → **7** coverage 100% → **8** ready for author review → **9** done. "
    "See PLAN.md §4.3.", "",
    "| # | Chapter | Notes pages | Stage | Owner | Updated | Notes |", "|---|---|---|---|---|---|---|"]


def main() -> None:
    chapters = list(csv.DictReader((PLAN / "chapters.tsv").open(encoding="utf-8"), delimiter="\t"))
    pages = Counter(r["chapter"] for r in csv.DictReader(
        (PLAN / "page-to-chapter.tsv").open(encoding="utf-8"), delimiter="\t"))
    old = {}
    status = PLAN / "STATUS.md"
    if status.exists():
        for line in status.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^\|[^|]*\|[^|]*\(`([\w-]+)`\)[^|]*\|[^|]*\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|$", line)
            if m:
                old[m.group(1)] = [c.strip() for c in m.groups()[1:]]
    lines = list(HEADER)
    for c in chapters:
        n = pages.get(c["chapter_id"], 0)
        stage, owner, updated, notes = old.get(c["chapter_id"], ["—" if n == 0 else "0", "", str(date.today()), ""])
        lines.append(f"| {c['order']} | {c['title']} (`{c['chapter_id']}`) | {n} | {stage} | {owner} | {updated} | {notes} |")
    status.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"STATUS.md: {len(chapters)} rows ({sum(1 for c in chapters if c['chapter_id'] in old)} kept from the old board)")


if __name__ == "__main__":
    main()
