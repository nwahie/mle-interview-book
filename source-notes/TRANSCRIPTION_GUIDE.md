# Transcription guide — Phase 0 (digitize the handwritten notes)

**Goal:** a faithful, complete, searchable Markdown transcript of every handwritten page, plus a
per-page index, so chapters can later be written from text instead of photos.
This is the raw-material layer. Do **not** write book prose here.

## Inputs

- Page images: `source-notes/pages/<set>/<page_id>.jpg` (≈1600 px long edge, already upright).
- iPad notebooks (`raschka`, `mlsd`, `charrnn`) also have `<page_id>.ocr.txt` — Apple's machine OCR
  of the handwriting. Use it only as a hint for hard-to-read words; **the image is the authority**.
- If a region is too small to read, crop/zoom it from the original
  (see `source-notes/README.md` for the original file of each set) — e.g.
  `sips -c <h> <w> --cropOffset <y> <x> in.jpg --out /tmp/zoom.jpg` on a copy, then Read it.
  Gotcha: `--cropOffset 0 0` silently centres the crop — use offsets ≥ 1 for the top-left corner.

## Output files (one pair per batch)

1. `source-notes/transcripts/<set>/<first>-<last>.md` — the transcript
2. `source-notes/transcripts/<set>/<first>-<last>.index.tsv` — one row per page

Write the `.md` **incrementally** (append after every 2–4 pages) so no work is lost.

## Per-page format (in the .md)

```markdown
### <page_id> · <original file or PDF page> · <title as written, or [short descriptive title]>

**Topics:** fine-grained concepts, comma-separated (e.g. Bayes' theorem, base-rate fallacy)
**Continuity:** standalone | continues from <page_id> | continues on <page_id>
**Source cues:** course / book / paper / video visible or clearly implied (slide screenshot,
citation, "Andrew Ng", "StatQuest", figure credit…), or `none`

<transcript>

**Issues**
- ⚠️ [high|medium] what the note says → what is correct (one-line reason)
- ❓ claim to verify before it goes in the book
- 🕳️ important gap an interviewer would expect (use sparingly)
```

Omit the **Issues** block if there are none.

### Transcript rules

- Keep the author's structure: headings, bullets, numbering, arrows (→, ⇒), emphasis.
  Boxed/starred items → `> **Boxed:** …` or keep the ★.
- Math in LaTeX: inline `$…$`, display `$$…$$`. Keep the author's symbols
  ($\theta$, $m$, $n$, $x^{(i)}$, $\Sigma$…). Transcribe every step of a derivation.
- Fix spelling silently (handwriting misspellings are not content). Do not "improve" wording.
- Diagrams, plots, tables, trees, architecture sketches: describe them so someone could redraw them:
  `> **[Figure]** axes, labels, curves, arrows, what it demonstrates`. Simple tables → Markdown tables.
- Screenshots of slides/papers pasted into a page: transcribe the slide text inside
  `> **[Slide screenshot — <source if visible>]** …`, and keep the handwritten annotations separate.
- Unreadable → `[illegible]`; uncertain → `[unclear: best guess]`. **Never invent content.**
- Ignore faint mirror-image text bleeding through from the back of the page.
- Crossed-out text: omit unless it matters (then `~~strike~~`).

### Checking correctness (important)

Read every claim and derivation critically as an ML expert. Flag wrong formulas, sign/index errors,
swapped terms (e.g. P(A|B) written where P(B|A) is meant), wrong complexities, outdated claims,
and muddled reasoning even when the final answer is right. Give the correction. Use `high` only
when you are certain.

## Index TSV (tab-separated, header row exactly)

```
page_id	source	title	topics	continuity	legibility_1to5	issue_count	notes
```

## Batch summary (end of the .md)

```markdown
## Batch summary
- **Topic flow:** ordered topics with page ranges
- **Boundaries:** does the batch start/end mid-topic?
- **Most important errors found**
- **Pages needing a human look** (low legibility, ambiguous math)
```
