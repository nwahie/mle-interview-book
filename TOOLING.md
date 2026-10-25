# Tooling: what to write the book in

*Researched 24 Oct 2026. Versions and limits change, so re-check before you rely on a number.*

## Recommendation

**Write in Quarto Markdown (`.qmd`, one file per chapter) inside a Git repository, edit in VS Code
(or Positron), and render one source into a web edition, a print PDF, and an EPUB.**

| Need | Pick | Why |
|---|---|---|
| Source format | **Quarto Markdown** (`.qmd`) | Plain text: diffable, Git-friendly, easy for you and Claude to edit. LaTeX math, code, callouts, cross-refs, citations. |
| Build system | **Quarto 1.10** (latest stable 1.10.19, Oct 2026; MIT licence, free) | `project: type: book` → HTML site + PDF + EPUB + DOCX from the same files. Built on Pandoc. |
| Editor | **VS Code** + Quarto extension (free), or **Positron** (Posit's data-science IDE, VS Code-based) | Live preview, Python and Jupyter support, spell and grammar extensions, Git built in. |
| Print PDF engine | **LaTeX via TinyTeX** (`quarto install tinytex`), KOMA `scrbook` class | The most mature route for a math-heavy print book. Supports a real index (`\index{}` + `imakeidx`). Gives the fine control KDP needs. |
| Fast draft PDFs | **Typst** (`format: typst`, book support since Quarto 1.9) | Compiles in seconds. Lists of figures and tables were still "coming soon", and print use is less proven, so keep LaTeX for the final print build. |
| Code and plots | Executable **Python** cells (Jupyter kernel) with `execute: freeze: auto` | Every plot and number is generated from code, so it stays correct and reproducible. Outputs are cached. |
| Diagrams | **Mermaid / Graphviz** (built into Quarto) for flows and system-design boxes. **Excalidraw** or **draw.io** (free) for hand-drawn figures, exported to SVG. **matplotlib** for plots. | Every figure has an editable source in the repo. Never paste screenshots of other people's slides. |
| Citations | **Zotero** + Better BibTeX → `references.bib` | `[@ng-cs229]` style citations; the bibliography is generated for you. |
| Prose quality | **Vale** (style linter) plus a grammar checker (LTeX/LanguageTool or Harper in VS Code) | Enforces house style and catches typos across 400+ pages. |
| Builds and preview | **GitHub Actions** → **GitHub Pages** (or Quarto Pub) | Each push re-renders every format. The web edition doubles as a preview and as marketing. |
| Selling | **Leanpub** (upload mode) and/or Gumroad for PDF+EPUB; **Amazon KDP** for paperback | Leanpub pays 80% on sales of $7.99 and up and lets you release early "beta" versions. KDP handles print on demand. |

## Side-by-side comparison

Criteria: free; strong math; code; diagrams; **one source → web + PDF + EPUB + print**; plain text
(Git- and AI-friendly); used for real published books; easy to hand to a publisher.

| Tool | Free | Math | Runs code | Print PDF | EPUB | Web | Verdict |
|---|---|---|---|---|---|---|---|
| **Quarto** | ✅ MIT | ✅ LaTeX syntax | ✅ Python/R/Julia | ✅ LaTeX or Typst | ✅ | ✅ | **Best fit.** Used for O'Reilly titles such as *Python for Data Analysis 3e*, *R for Data Science 2e* and *R Packages*, and for CRC Press titles. |
| Jupyter Book 2 (MyST) | ✅ | ✅ | ✅ notebooks | ✅ Typst/LaTeX templates | ⚠️ not among listed exports (PDF, Word, JATS) | ✅ excellent | Strong if every chapter is a notebook. v2 (Nov 2025) was a ground-up rewrite with breaking changes. |
| LaTeX (TeX Live + VS Code/TeXstudio) | ✅ | ✅ best | ❌ | ✅ best | ⚠️ painful | ⚠️ painful | The gold standard for typesetting, but slow to write, and the web/EPUB outputs suffer. Use it *under* Quarto instead. |
| Overleaf | ⚠️ limited free tier | ✅ | ❌ | ✅ | ❌ | ❌ | Free plan allows 1 collaborator per project, and the compile timeout was cut to about 10 s in 2025. A whole book won't compile on the free tier. |
| Typst (standalone) | ✅ compiler is open source; web app free up to 200 MB | ✅ | ❌ | ✅ fast | ❌ | ⚠️ experimental HTML (0.15) | Modern and pleasant, but the ecosystem is young. Best used through Quarto as a PDF engine. |
| Plain Pandoc + Markdown | ✅ | ✅ | ❌ | ✅ via LaTeX | ✅ | ✅ | Works, but you script by hand what Quarto already packages. |
| mdBook | ✅ | ⚠️ MathJax only | ❌ | ❌ browser print | ⚠️ third-party | ✅ | Good for web docs (like the Rust book); not for a print math book. |
| Material for MkDocs / Zensical | ✅ | ⚠️ | ❌ | ❌ | ❌ | ✅ | Docs sites. Material entered maintenance mode in Nov 2025 (fixes promised until about Nov 2026). |
| Obsidian | ✅ free for all use since Feb 2025 | ✅ preview | ❌ | ⚠️ via plugins | ⚠️ via plugins | 💲 Publish is paid | Excellent for drafting and linking ideas (Longform plugin), but it isn't a book build system. It can open the repo folder as a vault. |
| Zettlr | ✅ open source | ✅ | ❌ | ✅ via Pandoc + LaTeX | ✅ | — | Nice academic Markdown editor with Zotero, but weak at multi-chapter builds. |
| Google Docs / Word / LibreOffice | ✅ / 💲 / ✅ | ⚠️ | ❌ | ⚠️ | ⚠️ | ❌ | Math and code formatting, version control and consistency all break down at 400+ pages. |
| Scrivener / Vellum / Ulysses / Atticus | 💲 | ❌ | ❌ | ✅ for prose | ✅ | ❌ | Built for novels, and paid. |
| Leanpub Markua | ✅ free tier | ⚠️ | ❌ | Leanpub renders it | ✅ | Leanpub reader | Locks you into Leanpub's renderer. Leanpub's upload mode with Quarto output is better. |
| AsciiDoc / Asciidoctor | ✅ | ⚠️ STEM extension | ❌ | ✅ asciidoctor-pdf | ✅ | ✅ | O'Reilly's Atlas platform uses AsciiDoc. Only worth it if O'Reilly signs the book, and Pandoc can convert then. |

**Publisher escape hatches.** If a publisher picks the book up, Quarto can render `--to docx` (Manning has
required Word or DocBook) and `--to latex` (CRC/Chapman & Hall and Springer accept LaTeX), and Pandoc can
convert Markdown to AsciiDoc (O'Reilly). Starting in Markdown keeps every route open.

## Concrete setup (macOS), as installed on 24 Oct 2026

- **Quarto 1.10.19.** The Homebrew cask (`brew install --cask quarto`) runs a `.pkg` installer and needs an admin password. Without admin rights, unpack the official tarball into your home folder:

  ```bash
  V=1.10.19
  curl -LO https://github.com/quarto-dev/quarto-cli/releases/download/v$V/quarto-$V-macos.tar.gz
  mkdir -p ~/.local/share/quarto-$V && tar -xzf quarto-$V-macos.tar.gz -C ~/.local/share/quarto-$V
  ln -sf ~/.local/share/quarto-$V/bin/quarto ~/.local/bin/quarto
  ```

- **LaTeX** for print PDFs: `quarto install tinytex`. Missing LaTeX packages are installed on first use.
- **Python 3.12** for code cells: `uv venv --python 3.12 .venv && uv pip install --python .venv/bin/python -r requirements.txt`. `_environment.local` points Quarto at this interpreter.
- **Vale** prose linter: `brew install vale`.
- **Optional:** `brew install --cask visual-studio-code zotero`. Validate EPUBs with `epubcheck` (needs Java; CI runs it).

VS Code extensions: *Quarto*, *Python*, *Jupyter*, a grammar checker (*LTeX+* or *Harper*), *Code Spell Checker*.

### Repository layout

```text
mle-interview-book/
├── _quarto.yml              # book config: chapters, parts, formats
├── index.qmd                # preface / how to use this book
├── chapters/                # 01-probability.qmd, 02-…  (one file per chapter)
├── appendices/
├── figures/                 # *.excalidraw / *.drawio sources + exported *.svg
├── code/                    # shared Python helpers used by chapters
├── references.bib
├── styles/                  # preamble.tex, custom.scss, vale/ rules
├── source-notes/            # transcripts + page index (not part of the build)
└── .github/workflows/build.yml
```

### `_quarto.yml` starting point

```yaml
project:
  type: book
  output-dir: _book

book:
  title: "The MLE Interview Handbook"   # working title
  author: "Your Name"
  chapters:
    - index.qmd
    - part: "Foundations"
      chapters: [chapters/01-probability.qmd, chapters/02-linear-algebra.qmd]
  appendices: [appendices/notation.qmd]
  downloads: [pdf, epub]
  search: true

bibliography: references.bib
execute:
  freeze: auto            # cache code output; re-run only when a chapter's code changes

format:
  html:
    theme: cosmo
    html-math-method: katex
  pdf:
    documentclass: scrbook
    classoption: ["paper=7in:10in", "headinclude=on", "footinclude=on", "11pt"]
    include-in-header: styles/preamble.tex     # imakeidx, fvextra line-wrapping for code
    fig-pos: "H"
  epub:
    cover-image: figures/cover.png
```

### House elements (Quarto callouts)

```markdown
::: {.callout-tip title="Interview tip"}
Interviewers usually follow up with "what if the features are correlated?"
:::

::: {.callout-warning title="Common mistake"}
P(farmer | description) is not the same as P(description | farmer).
:::

::: {.callout-note title="Derivation" collapse="true"}
…full derivation, collapsed by default on the web…
:::
```

## Print and ebook checklist (from KDP docs and authors who shipped Quarto books)

- **Trim size.** 6×9 in is the common US size. 7×10 in gives math and code more room. KDP treats widths over 6.12 in as "large trim", which changes print cost.
- **KDP interior PDF.** All fonts embedded, images ≥ 300 DPI, single pages (no spreads), no crop marks or annotations. Bleed (0.125 in) only if images run to the page edge.
- **Code overflow.** Wrap long code lines with `fvextra`. KDP rejects PDFs with text running into the margins.
- **Floats.** `fig-pos: "H"` keeps figures next to their text (LaTeX floats drift otherwise).
- **EPUB.** It must pass `epubcheck` for Leanpub. Check math rendering on a Kindle/Kobo app, since EPUB math is fragile; keep display equations simple.
- **ISBNs.** KDP's free ISBN only covers its own imprint. Buy your own (Bowker, in the US) if you want one ISBN per format across stores.
- **Index.** Add `\index{term}` entries in the final editing pass (they are ignored in HTML/EPUB).

## Sources

- Quarto 1.9 release (Typst books, PDF accessibility): https://quarto.org/docs/blog/posts/2026-03-24-1.9-release
- Typst books in Quarto: https://opensource.posit.co/blog/2026-03-31_typst-books-and-more/
- Quarto book output formats: https://quarto.org/docs/books/book-output · book structure (index): https://quarto.org/docs/books/book-structure.html
- Quarto download page: https://quarto.org/docs/download/ · latest stable release (v1.10.19, 6 Oct 2026): https://github.com/quarto-dev/quarto-cli/releases · licence: https://github.com/quarto-dev/quarto-cli
- Quarto gallery (O'Reilly/CRC books built with Quarto): https://quarto.org/docs/gallery/
- Jupyter Book 2 release: https://discourse.jupyter.org/t/announcement-weve-released-jupyter-book-2/38081 · exports: https://jupyterbook.org/stable/build-and-publish/export
- Typst 0.15 release: https://github.com/typst/typst/releases/tag/v0.15.0 · pricing: https://typst.app/pricing
- Overleaf free compile-timeout change: https://www.overleaf.com/blog/changes-to-free-compile-timeout · plans: https://www.overleaf.com/user/subscription/plans
- Obsidian licence (free for commercial use, Feb 2025): https://obsidian.md/license
- Material for MkDocs maintenance mode: https://github.com/squidfunk/mkdocs-material/issues/8523
- Zettlr releases: https://portableapps.com/node/82182
- Leanpub royalties: https://help.leanpub.com/en/articles/5468013-what-is-leanpub-s-royalty-rate · upload mode: https://help.leanpub.com/en/articles/109306-can-i-upload-an-ebook-file-i-have-made-myself-and-sell-it-on-leanpub
- KDP trim size and print file rules: https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6
- Self-publishing with Quarto on Leanpub + Amazon (KDP LaTeX settings, fvextra, epubcheck): https://www.r-bloggers.com/2023/06/how-to-self-publish-a-technical-book-on-leanpub-and-amazon-using-quarto/
- Notes on self-publishing a tech book with Quarto: https://andrewpwheeler.com/2024/07/02/some-notes-on-self-publishing-a-tech-book/
- O'Reilly Atlas (AsciiDoc): https://docs.atlas.oreilly.com/writing_in_asciidoc.html · Manning (Word/DocBook) templates note: https://github.com/aidanhs/asciidoc-manning-templates
- Positron release notes: https://positron.posit.co/release-notes
