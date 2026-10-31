#!/usr/bin/env python3
"""Merge finished chapter branches into the current branch, one at a time.

Chapter branches all touch three shared files, so their merges conflict in the same ways:
- planning/STATUS.md: each branch changed its own chapter's row;
- the Vale word list: each branch appended words at the end;
- references.bib: branches add entries in the same topical sections, sometimes add the
  same new entry, and sometimes complete the same existing entry differently.

This script resolves those three files and nothing else. The bibliography is merged entry
by entry against the merge base: an entry only one side changed takes that side, an entry
both sides added or changed keeps every field from both (the longer value wins when they
differ, and each such choice is printed). It then checks the bibliography (braces balance,
no duplicate keys, every key from both sides present) and commits. Any other conflict
stops the run, with the merge left in progress.

usage: python3 tools/merge_chapters.py [--dry-run] [--trailer TEXT] <branch> [<branch> ...]
  --dry-run   merge in a temporary worktree and report, leaving the current branch alone
  --trailer   a line to end each merge commit message with, e.g. a Co-Authored-By line
"""
import argparse
import csv
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATUS = "planning/STATUS.md"
VALE = "styles/vale/config/vocabularies/Book/accept.txt"
BIB = "references.bib"
ENTRY = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,")
FIELD = re.compile(r"\s*,?\s*([A-Za-z][\w-]*)\s*=\s*")
SECTION = re.compile(r"% -{10,} \S")        # a section header, e.g. "% ------ deep learning"


def git(repo, *args, check=True):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if check and r.returncode != 0:
        sys.exit(f"git {' '.join(args)} failed:\n{r.stderr.strip()}")
    return r.stdout


# ------------------------------------------------------------------ STATUS.md and the word list

def merge_rows(base, ours, theirs):
    """Line-by-line three-way merge; None if both sides changed the same line."""
    b, o, t = (s.splitlines(keepends=True) for s in (base, ours, theirs))
    if not len(b) == len(o) == len(t):
        return None
    out = []
    for lb, lo, lt in zip(b, o, t):
        if lo == lt or lt == lb:
            out.append(lo)
        elif lo == lb:
            out.append(lt)
        else:
            return None
    return "".join(out)


def merge_words(base, ours, theirs):
    """Our words, then any of theirs we don't have yet."""
    have = {line.strip() for line in ours.splitlines()}
    extra = [line for line in theirs.splitlines() if line.strip() and line.strip() not in have]
    return ours.rstrip("\n") + "\n" + "".join(line + "\n" for line in extra)


# ------------------------------------------------------------------ the bibliography

def parse_bib(text):
    """Split a .bib file into ('glue', None, text) and ('entry', key, text) items."""
    items, i = [], 0
    while True:
        m = ENTRY.search(text, i)
        while m and m.start() > 0 and text[m.start() - 1] != "\n":     # entries start a line
            m = ENTRY.search(text, m.end())
        if not m:
            items.append(("glue", None, text[i:]))
            return items
        items.append(("glue", None, text[i:m.start()]))
        j, depth = text.index("{", m.start()), 0
        while True:
            if j >= len(text):
                raise ValueError(f"unbalanced braces in entry {m.group(2)}")
            depth += {"{": 1, "}": -1}.get(text[j], 0)
            if depth == 0:
                break
            j += 1
        end = j + 1 + (text[j + 1:j + 2] == "\n")
        items.append(("entry", m.group(2), text[m.start():end]))
        i = end


def entry_fields(text):
    """(type, key, [(field, value)]) for one entry; values keep their braces or quotes."""
    m = ENTRY.match(text)
    body, i, fields = text[m.end():text.rindex("}")], 0, []
    while True:
        fm = FIELD.match(body, i)
        if not fm:
            return m.group(1), m.group(2), fields
        j = fm.end()
        if body[j] == "{":
            k, depth = j, 0
            while True:
                depth += {"{": 1, "}": -1}.get(body[k], 0)
                if depth == 0:
                    break
                k += 1
            value, i = body[j:k + 1], k + 1
        elif body[j] == '"':
            k = body.index('"', j + 1)
            value, i = body[j:k + 1], k + 1
        else:
            vm = re.compile(r"[^,\s}]+").match(body, j)
            value, i = vm.group(0), vm.end()
        fields.append((fm.group(1).lower(), value))


def format_entry(etype, key, fields):
    width = max(len(name) for name, _ in fields)
    lines = [f"  {name.ljust(width)} = {value}," for name, value in fields]
    lines[-1] = lines[-1].rstrip(",")
    return f"@{etype}{{{key},\n" + "\n".join(lines) + "\n}\n"


def clip(value, n=70):
    return value if len(value) <= n else value[:n - 3] + "..."


def union_entry(ours, theirs, log):
    etype, key, f_ours = entry_fields(ours)
    _, _, f_theirs = entry_fields(theirs)
    merged, order, prev = dict(f_ours), [name for name, _ in f_ours], None
    for name, value in f_theirs:
        if name not in merged:              # a field only the branch has, kept in its place
            merged[name] = value
            order.insert(order.index(prev) + 1 if prev in order else len(order), name)
            log.append(f"  {key}: added {name} from the branch: {clip(value)}")
        elif " ".join(merged[name].split()) != " ".join(value.split()):
            mine = merged[name]
            if len(value) > len(mine):
                merged[name] = value
            took = "the branch's" if merged[name] == value else "the current"
            log.append(f"  {key}: {name} differs, took {took} (longer) value\n"
                       f"      current: {clip(mine)}\n      branch:  {clip(value)}")
        prev = name
    return format_entry(etype, key, [(name, merged[name]) for name in order])


def after_anchor(result, anchor):
    """Index just after the anchor: an entry, or a section header (whose glue is split there)."""
    kind, name = anchor or (None, None)
    for i, (k, key, text) in enumerate(result):
        if kind == "entry" and k == "entry" and key == name:
            return i + 1
        lines = text.splitlines(keepends=True)
        if kind == "header" and k == "glue" and name + "\n" in lines:
            n = lines.index(name + "\n") + 1
            result[i:i + 1] = [("glue", None, "".join(lines[:n])), ("glue", None, "".join(lines[n:]))]
            return i + 1
    return len(result)


def section_at(result, at):
    """The section header in force just before index `at`."""
    for kind, _, text in reversed(result[:at]):
        heads = [line.rstrip() for line in text.splitlines() if SECTION.match(line)]
        if kind == "glue" and heads:
            return heads[-1]
    return None


def merge_bib(base, ours, theirs, log):
    norm = lambda s: "\n".join(line.rstrip() for line in s.strip().splitlines())
    base_entries = {k: t for kind, k, t in parse_bib(base) if kind == "entry"}
    result = parse_bib(ours)
    our_comments = {line.rstrip() for kind, _, t in result if kind == "glue"
                    for line in t.splitlines() if line.startswith("%")}
    # A new entry goes after whatever precedes it on the branch: the previous entry, or a
    # section header both sides have, so that an entry opening a section stays inside it.
    # If that previous entry sits in another section here, the new entry goes to the top
    # of its own section instead. Comment lines we lack (a new block's header) go with the
    # next new entry, even when the block starts with entries we already have.
    anchor, pending, section = None, "", None
    for kind, key, text in parse_bib(theirs):
        if kind == "glue":
            new = ""
            for line in text.rstrip().splitlines():
                if SECTION.match(line):
                    section = line.rstrip()
                if SECTION.match(line) and line.rstrip() in our_comments:
                    anchor = ("header", line.rstrip())
                elif line.startswith("%") and line.rstrip() not in our_comments:
                    new += line.rstrip() + "\n"
            if new:
                if pending:
                    log.append(f"  dropped comment lines with no new entry after them: {clip(pending.strip())}")
                pending = new
            continue
        i = next((i for i, (k, kk, _) in enumerate(result) if k == "entry" and kk == key), None)
        if i is None:
            at = after_anchor(result, anchor)
            if section in our_comments and section_at(result, at) != section:
                at = after_anchor(result, ("header", section))
            glue = "\n" + (pending + "\n" if pending else "")
            result[at:at] = [("glue", None, glue), ("entry", key, text.rstrip("\n") + "\n")]
            log.append(f"  {key}: new entry from the branch")
            pending = ""
        else:
            mine, old = result[i][2], base_entries.get(key)
            if norm(text) == norm(mine) or (old is not None and norm(text) == norm(old)):
                pass
            elif old is not None and norm(mine) == norm(old):
                result[i] = ("entry", key, text.rstrip("\n") + "\n")
            else:
                result[i] = ("entry", key, union_entry(mine, text, log))
        anchor = ("entry", key)
    if pending:
        log.append(f"  dropped comment lines with no new entry after them: {clip(pending.strip())}")
    return "".join(text for _, _, text in result)


def check_bib(text, must_have):
    items = parse_bib(text)                         # raises on unbalanced braces
    keys = [k for kind, k, _ in items if kind == "entry"]
    dups = sorted({k for k in keys if keys.count(k) > 1})
    missing = sorted(set(must_have) - set(keys))
    if dups or missing:
        sys.exit(f"bibliography check failed: duplicates {dups}, missing {missing}")
    return len(keys)


# ------------------------------------------------------------------ driver

def chapter_line(branch):
    """'Chapter 18: <title>' for a branch named ch18-<chapter id>, or None."""
    rows = csv.DictReader((ROOT / "planning/chapters.tsv").open(encoding="utf-8"), delimiter="\t")
    for row in rows:
        if branch.split("-", 1)[-1] == row["chapter_id"]:
            return f"Chapter {row['order']}: {row['title']}"
    return None


def merge_branch(repo, branch, trailer):
    base_rev = git(repo, "merge-base", "HEAD", branch).strip()
    base, ours, theirs = (git(repo, "show", f"{rev}:{BIB}") for rev in (base_rev, "HEAD", branch))
    must_have = [k for t in (ours, theirs) for kind, k, _ in parse_bib(t) if kind == "entry"]
    merge = subprocess.run(["git", "-C", str(repo), "merge", "--no-ff", "--no-commit", branch],
                           capture_output=True, text=True)
    if not git(repo, "rev-parse", "-q", "--verify", "MERGE_HEAD", check=False).strip():
        # Conflicts are expected, but anything else (a held index lock, an untracked file
        # in the way, a branch already merged) means there is no merge to finish.
        sys.exit(f"{branch}: git didn't start the merge:\n{(merge.stdout + merge.stderr).strip()}")
    conflicted = git(repo, "diff", "--name-only", "--diff-filter=U").split()
    other = set(conflicted) - {STATUS, VALE, BIB}
    if other:
        sys.exit(f"{branch}: conflicts outside the shared files: {sorted(other)}; merge left in progress")
    for path, merge in [(STATUS, merge_rows), (VALE, merge_words)]:
        if path in conflicted:
            b, o, t = (git(repo, "show", f":{n}:{path}") for n in (1, 2, 3))
            merged = merge(b, o, t)
            if merged is None:
                sys.exit(f"{branch}: {path} needs a manual merge; merge left in progress")
            (repo / path).write_text(merged, encoding="utf-8")
            git(repo, "add", path)
    log = []                        # git's own bib merge can duplicate keys, so always redo it
    merged_bib = merge_bib(base, ours, theirs, log)
    n = check_bib(merged_bib, must_have)
    (repo / BIB).write_text(merged_bib, encoding="utf-8")
    git(repo, "add", BIB)
    paragraphs = [f"Merge {branch}", chapter_line(branch), trailer]
    git(repo, "commit", "-q", *[arg for p in paragraphs if p for arg in ("-m", p)])
    if not git(repo, "rev-parse", "-q", "--verify", "HEAD^2", check=False).strip():
        sys.exit(f"{branch}: the commit isn't a merge; check `git log -1` before going on")
    print(f"merged {branch} ({chapter_line(branch) or 'no chapter row'}): "
          f"resolved {', '.join(conflicted) or 'no conflicts'}; bibliography has {n} entries, all checked")
    for line in log:
        if "new entry" not in line:
            print(line)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--trailer")
    ap.add_argument("branches", nargs="+")
    args = ap.parse_args()
    if git(ROOT, "status", "--porcelain", "--untracked-files=no").strip():
        sys.exit("the working tree has uncommitted changes to tracked files; commit or stash them first")
    if not args.dry_run:
        for branch in args.branches:
            merge_branch(ROOT, branch, args.trailer)
        return
    with tempfile.TemporaryDirectory() as tmp:
        tree = Path(tmp) / "merge-preview"
        git(ROOT, "worktree", "add", "-q", "--detach", str(tree), "HEAD")
        try:
            for branch in args.branches:
                merge_branch(tree, branch, args.trailer)
            print("dry run: every merge went through; the current branch is unchanged")
        finally:
            git(ROOT, "worktree", "remove", "--force", str(tree))


if __name__ == "__main__":
    main()
