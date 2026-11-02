#!/usr/bin/env python3
"""Print the pages whose code CI has to run: those with no frozen result for their current source.

CI restores _freeze/ from its cache, then runs each page's code on its own before it renders
the book. A page is skipped when its frozen HTML result was computed from its current
source, since Quarto's `freeze: auto` reuses that result in the render anyway. This makes
the same check as Quarto: the "hash" stored in _freeze/<dir>/<page>/execute-results/html.json
must equal the MD5 of the page's source with each CRLF read as LF (freezeInputHash in Quarto
1.10.19's src/command/render/freeze.ts; a byte-order mark and lone CRs are hashed as they
are, which an experiment with such files confirmed).

usage: python3 tools/stale_chapters.py [--all] <page.qmd> [...]
  --all   select every page
Prints the pages to run, one per line, and on stderr which pages run and which are skipped.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def source_hash(page):
    """Quarto's hash of a page's source: MD5 of the file with CRLF line endings read as LF."""
    return hashlib.md5(page.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def frozen_hash(page):
    """The source hash stored with the page's frozen HTML result, or None if it has none."""
    frozen_dir = ROOT / "_freeze" / page.relative_to(ROOT).with_suffix("")
    result = frozen_dir / "execute-results" / "html.json"
    try:
        return json.loads(result.read_text(encoding="utf-8"))["hash"]
    except (OSError, ValueError, KeyError, TypeError):
        return None


def why_run(page):
    """Why the page's code has to run, or None when its frozen result is up to date."""
    frozen = frozen_hash(page)
    if frozen is None:
        return "no frozen result"
    if frozen != source_hash(page):
        return "source changed"
    return None


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="+")
    parser.add_argument("--all", action="store_true", help="select every page")
    args = parser.parse_args()

    run, skip = [], []
    for name in args.pages:
        reason = "--all" if args.all else why_run(Path(name).resolve())
        (run if reason else skip).append((name, reason))

    print(f"Running {len(run)} of {len(args.pages)} pages with code:", file=sys.stderr)
    for name, reason in run:
        print(f"  {name} ({reason})", file=sys.stderr)
    print(f"Skipping {len(skip)}, whose frozen results match their source:", file=sys.stderr)
    for name, _ in skip:
        print(f"  {name}", file=sys.stderr)
    print("\n".join(name for name, _ in run))
