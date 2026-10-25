# The MLE Interview Handbook (working title)

A Quarto book that turns ~470 pages of handwritten interview-prep notes into a book on ML, deep learning, LLMs and ML system design.

| Start here | |
|---|---|
| [PLAN.md](PLAN.md) | The master plan: what's in the notes, book structure, the chapter pipeline, correctness and copyright rules, timeline, decisions |
| [CLAUDE.md](CLAUDE.md) | How chapters get written: the 9-step loop, commands, rules |
| [STYLE.md](STYLE.md) | House style: voice, math, figures, code, citations |
| [planning/CHAPTER_MAP.md](planning/CHAPTER_MAP.md) | 39 chapters: which note pages feed each one, error counts, what must be added |
| [planning/STATUS.md](planning/STATUS.md) | Chapter board |
| [TOOLING.md](TOOLING.md) | Why Quarto, and what else was considered |

## Build the book

```bash
source .venv/bin/activate      # first time: uv venv --python 3.12 .venv && uv pip install --python .venv/bin/python -r requirements.txt
quarto preview                 # live HTML preview while writing
quarto render                  # HTML + PDF (7x10 in) + EPUB into _book/
```

You need Quarto ≥ 1.10, TinyTeX (`quarto install tinytex`) and, for linting, Vale (`brew install vale`). See TOOLING.md.

## Layout

```text
_quarto.yml                # book config (chapter list generated from planning/chapters.tsv)
index.qmd  front/  chapters/<chapter-id>.qmd  appendices/      # the book
references.bib  styles/  figures/  code/  requirements.txt
templates/chapter-template.qmd
planning/
  chapters.tsv  page-map.tsv          # edit these: chapter list; note pages → chapter
  CHAPTER_MAP.md  page-to-chapter.tsv # generated
  STATUS.md                           # chapter board
  chapters/<id>/                      # per-chapter working files (sources, coverage, review)
source-notes/
  README.md  TRANSCRIPTION_GUIDE.md
  transcripts/<notebook>/*.md (+ .index.tsv)   # the notes, page by page (never edited)
  page-index.tsv  ERRATA.md  BATCH_SUMMARIES.md # generated
  pages/                                        # page images (git-ignored)
tools/
  prep_pages.swift   build_index.py   chapter_map.py   sync_book.py   gather_chapter.py
.github/workflows/build.yml          # CI: renders every format, validates EPUB, lints prose
```

## Regenerate generated files

```bash
python3 tools/build_index.py && python3 tools/chapter_map.py   # after editing transcripts or page-map.tsv
python3 tools/sync_book.py                                     # after editing chapters.tsv
```
