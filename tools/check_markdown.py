#!/usr/bin/env python3
"""Flag Markdown that Pandoc silently turns into something else.

A line or list item that starts with "[text]:" is read as a link definition: the line
disappears from the output, and any later "[text]" becomes a link to whatever followed
the colon. Chapter 27 lost four list items this way, and only epubcheck noticed, because
one of them was mentioned later. Code blocks are skipped.

usage: python3 tools/check_markdown.py chapters/<id>.qmd [more files]
"""
import re
import sys

LINK_DEFINITION = re.compile(r"^ {0,3}(?:(?:[-*+]|\d+[.)])\s+)*\[[^\]]+\]:")


def check(path):
    hits, in_code = [], False
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        if line.lstrip().startswith("```"):
            in_code = not in_code
        elif not in_code and LINK_DEFINITION.match(line):
            hits.append(f"{path}:{n}: starts with \"[...]:\", which Pandoc reads as a link "
                        f"definition and drops: {line.strip()[:70]}")
    return hits


if __name__ == "__main__":
    problems = [hit for path in sys.argv[1:] for hit in check(path)]
    print("\n".join(problems) or f"ok: {len(sys.argv) - 1} file(s)")
    sys.exit(1 if problems else 0)
