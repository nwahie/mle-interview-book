# Working on the MLE interview book

This repository is a Quarto book built from the author's handwritten interview-prep notes, which are transcribed in `source-notes/`. Read `PLAN.md` for the full plan and `STYLE.md` for the house style.

## Decisions (24 Oct 2026)

- One book. Readers range from new grads to senior engineers, including software engineers moving into AI/ML engineering. The language is easy to follow and skips no technical details.
- **Claude writes the chapters; the author reviews them and asks for edits.** At publishing time, Amazon KDP requires disclosing AI-generated text, so keep that in mind.
- Notation is defined in `appendices/notation.qmd`: $n$ examples, $d$ features, bold vectors.
- Code: Python 3.12 with NumPy, SciPy, pandas, scikit-learn, statsmodels, matplotlib and PyTorch.
- **Full depth first (26 Oct 2026):** chapters keep every technical detail, however long that makes them. A compact edition may come later.
- **Voice (26 Oct 2026):** the author found the first pilot draft hard to follow. Write so the reader never feels the book is too hard and stays interested: concrete case first, short sentences, every formula walked through, side topics in collapsed *Going deeper* boxes, a human tone, and commented code. Follow the "Readers" and "Voice" sections of `STYLE.md`.
- **Agentic systems (16 Nov 2026):** chapter 39, `agentic-systems`, was added at the author's request. It isn't in the notes; its sources are the fact-checked research in `planning/chapters/agentic-systems/research/` (see PLAN.md, decision 12).
- Still open: publishing route, web edition, the author's weekly time budget.

## Where things are

| Path | What |
|---|---|
| `_quarto.yml` | book config. The chapter list is generated: edit `planning/chapters.tsv`, then run `tools/sync_book.py` |
| `index.qmd`, `front/`, `chapters/<id>.qmd`, `appendices/` | the book |
| `planning/chapters.tsv`, `planning/page-map.tsv` | chapter list, and which note pages feed each chapter |
| `planning/CHAPTER_MAP.md`, `planning/STATUS.md` | generated map; chapter board (update it when a chapter changes stage) |
| `planning/chapters/<id>/` | per-chapter working files: `sources.md`, `coverage.md`, `review.md` |
| `source-notes/transcripts/` | page-by-page transcripts of the notes. **Never edit them**; they are the record of what the notes say |
| `source-notes/ERRATA.md` | generated list of errors/claims/gaps found in the notes (E-ids) |
| `references.bib` | bibliography; add only verified entries |
| `templates/chapter-template.qmd` | the skeleton every chapter follows |

## Commands

```bash
source .venv/bin/activate                     # Python env for code cells (_environment.local points Quarto at it)
quarto preview                                # live HTML preview while writing
quarto render                                 # HTML + PDF + EPUB into _book/
quarto render chapters/<id>.qmd --to html     # one chapter, fast
python3 tools/gather_chapter.py <id>          # step 1: build planning/chapters/<id>/sources.md + coverage.md
python3 tools/sync_book.py                    # after editing planning/chapters.tsv
python3 tools/build_index.py && python3 tools/chapter_map.py   # after editing transcripts or page-map
vale chapters/<id>.qmd                        # prose lint
python3 tools/check_code_width.py chapters/<id>.qmd   # visible code fits the printed page (72 chars)
python3 tools/check_markdown.py chapters/<id>.qmd     # no line that Pandoc would read as a link definition
# A full render can sit for many minutes after writing index.tex, with no LaTeX running: Quarto is post-processing
# the 5 MB file, slower with several renders at once. To skip the wait, compile it directly, twice:
# ~/Library/TinyTeX/bin/universal-darwin/lualatex -interaction=batchmode -output-directory=<dir> index.tex
# A render for one format (--to pdf, --to epub) empties _book/ first.
swift tools/chapter_pdf.swift _book/The-MLE-Interview-Handbook.pdf "<title start>" out.pdf   # one chapter's PDF pages, for review
swift tools/book_pages.swift _book/The-MLE-Interview-Handbook.pdf   # every part's and chapter's page count
python3 tools/merge_chapters.py --dry-run <branch>...   # merge approved chapter branches; drop --dry-run to merge
gh workflow run build.yml -f run-all-chapters=true      # CI run of every chapter's code; pushes run only changed chapters
```

## Converting a chapter

Run these in order, one chapter per session.

1. **Gather.** `python3 tools/gather_chapter.py <id>` writes `sources.md` (every note page for the chapter) and a `coverage.md` skeleton listing the errata to resolve.
2. **Atomize.** Read `sources.md` and add to `coverage.md` every distinct item the notes contain: definitions, formulas, derivation steps, examples, figures, claims, code, tips. Each item gets its page id.
3. **Outline.** Plan the sections following the template and assign every atom to a section. List what must be added that the notes lack (the "Must add" column in `CHAPTER_MAP.md`).
4. **Draft.** Replace the stub `chapters/<id>.qmd` with the full chapter, following `STYLE.md` and the book notation. Use the notes' examples where they are good.
5. **Verify.** Re-derive every equation. Check numerically in code cells what can be checked. Cross-check against two references from `PLAN.md` §5. Resolve every E-id in `coverage.md` as fixed or not applicable. For tools and systems, check that versions and APIs are current. Numbers that come from fitted models must survive another machine: print them inline and assert only the claims (see `STYLE.md`, Code).
6. **Interview layer.** Write 6–12 graded questions with answers and follow-ups, and a *Common mistakes* section drawn from the errata.
7. **Coverage audit.** Mark every atom as ✅ included (§), 🔀 moved (→ chapter), ✂️ cut (reason) or 🛠 corrected (E-id). 100% before handing over.
8. **Self-review, then hand over.** Render the chapter (HTML and PDF), run `vale`, `tools/check_code_width.py` and `tools/check_markdown.py`, and look at the PDF pages. Ask two fresh subagents to read the chapter *without* the notes: a technical reviewer who checks every claim, and a test reader who plays a software engineer new to ML and reports where they got lost or bored. Fix what they find. Then give the author a short summary: what is covered, what was corrected, what was added, open questions.
9. **After the author approves**, update `planning/STATUS.md`.

## Rules

- Never copy screenshots, slide text, third-party prose or third-party code. Redraw figures, write in your own words, and cite. The Hopsworks tutorial code in the notes is AGPL-3.0: don't adapt it.
- Treat AI-assistant answers pasted into the notes as unverified.
- Nothing from the notes may disappear silently: every atom ends up resolved in `coverage.md`.
- Chapter code must run on a CPU in seconds, set seeds, and download nothing.
- No emoji or Unicode math symbols in book files. Use LaTeX, which renders in all three formats.
- Keep chapter IDs stable; cross-reference with `@sec-<id>`.
- Commit only when the author asks.
