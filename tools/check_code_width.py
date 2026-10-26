#!/usr/bin/env python3
"""Flag code lines that are too wide for the printed page.

The PDF fits about 73 characters of code per line; longer lines wrap with a
continuation arrow. Hidden cells (include: false) and figure cells
(echo: false) are skipped because readers never see their code.

    python3 tools/check_code_width.py chapters/decision-trees.qmd [--max 72]
"""
import argparse
import re
import sys

parser = argparse.ArgumentParser()
parser.add_argument("files", nargs="+")
parser.add_argument("--max", type=int, default=72)
args = parser.parse_args()

too_wide = 0
for path in args.files:
    lines = open(path, encoding="utf-8").read().splitlines()
    i = 0
    while i < len(lines):
        if not lines[i].startswith("```"):
            i += 1
            continue
        start, i = i, i + 1
        while i < len(lines) and not lines[i].startswith("```"):
            i += 1
        block = lines[start + 1:i]
        hidden = any(re.match(r"#\|\s*(include|echo):\s*false", l) for l in block)
        if not hidden:
            for k, line in enumerate(block, start=start + 2):
                if len(line) > args.max:
                    print(f"{path}:{k}: {len(line)} chars: {line.strip()[:60]}")
                    too_wide += 1
        i += 1

print(f"{too_wide} code line(s) over {args.max} characters")
sys.exit(1 if too_wide else 0)
