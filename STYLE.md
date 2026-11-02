# House style

## Readers

New graduates through senior engineers. Many are software engineers moving into AI/ML engineering. They program every day and are smart, but the math may be rusty, and they are often reading after a day of work. **The reader should never feel the book is too hard, and should want to keep reading.**

## Voice: easy to follow, and clearly written by a person

Write the way a good senior colleague explains something at a whiteboard: patient, concrete, a little informal, never showing off. *Easy does not mean shallow.* Every technical detail stays in; it just gets more explanation.

- **Start with a question or a concrete case, then name the idea.** "Suppose you have 120 emails, 40 of them spam. Which question splits them best?" comes before the term "information gain".
- **Explain why before how.** Say what problem an idea solves before you define it.
- **One idea per sentence.** Most sentences stay under about 20 words. If a sentence needs a semicolon or two sets of parentheses, split it.
- **Walk through every formula slowly.** First say in words what it computes. Then show it, explain each symbol, and plug in small numbers. Never drop a formula and move on.
- **Use "we" when working through something together** ("Let's score this split") and "you" for advice ("You'll want to tune this with cross-validation").
- **Sound like a person.** Use contractions (it's, don't, you'll). Ask the reader a question now and then. Use signposts: "Here's the problem.", "Who's right?", "Two things are worth remembering."
- **Plain words first, jargon second.** Introduce a term when you need it, in plain words: "a node is *pure* when all its examples share one label".
- **Say important things twice.** Repeating a key idea in different words, at the start and end of a section, helps.
- **Never make the reader feel slow.** Avoid "obviously", "clearly", "simply", "trivially", "it is easy to see". Vale flags them.
- **Keep the main path clear.** Put edge cases, history and implementation trivia in a collapsed *Going deeper* callout instead of stacking caveats in the main text.
- **Interview answers sound like a strong candidate talking:** state the answer, explain why, mention the trade-off.

**Before and after:**

> *Before:* "The quality of a split is the drop in impurity from the parent to its children, with each child weighted by its share of the parent's examples."
>
> *After:* "Now we can score a split. Compare how mixed the data is before the split with how mixed it is afterwards. If the groups that come out are much purer than the group that went in, it's a good split. One subtlety: a big group should count for more than a small one, so we weight each group by its size."

## Chapter structure

- Start from `templates/chapter-template.qmd` and keep its section order.
- Chapter heading: `# Title {#sec-<chapter-id>}`. Section IDs: `{#sec-<chapter-id>-<slug>}`. Chapter IDs never change; refer to chapters as `@sec-<chapter-id>`.
- Never start a line or list item with `[text]:`. Pandoc reads it as a link definition: the line disappears, and any later `[text]` becomes a broken link. `python3 tools/check_markdown.py chapters/<id>.qmd` checks for it.
- Length follows from full depth (PLAN.md, decision 10): keep every technical detail, and never cut an explanation to save pages. Chapters so far run 40–102 printed pages. A compact edition may come later.

## Math

- Write every symbol in LaTeX, even in running text: `$\theta$`, `$\to$`, `$\leq$`. Unicode math symbols and emoji do not render in the PDF.
- Follow `appendices/notation.qmd`: $n$ examples, $d$ features, bold vectors and matrices ($\mathbf{x}$, $\mathbf{X}$, $\boldsymbol{\theta}$), and $\mathcal{N}(\mu, \sigma^2)$ with the variance as the second parameter.
- Say what a formula means in words before showing it, and define every symbol right after it.
- Label any equation you refer back to: `$$ … $$ {#eq-<chapter-id>-<name>}`, referenced as `@eq-…`.
- Don't size a slash (`\big/`, `\Big/`): in the EPUB's MathML it becomes an identifier with size attributes, which epubcheck rejects. Use a plain `/` or `\frac`.
- Don't put an inline `{python}` value inside `$...$` or `$$...$$`. Quarto escapes its decimal point as `\.`, which LaTeX reads as an accent, so the PDF prints 2.81 as 281. Put the number outside the math.

## Callouts

| Purpose | Markup |
|---|---|
| Interview tip | `::: {.callout-tip title="Interview tip"}` |
| Common mistake | `::: {.callout-warning title="Mistake: <short name>"}` |
| Full derivation | `::: {.callout-note title="Derivation" collapse="true"}` |
| Edge cases, history, implementation detail | `::: {.callout-note title="Going deeper: <topic>" collapse="true"}` (collapsed on the web, printed as a box) |
| How it is done in practice | `::: {.callout-important title="In production"}` |
| Interview question | `::: {.callout-tip title="Q3 (medium). <question>" collapse="true"}` whose body starts with **Answer.**, then **Likely follow-up.** and optionally **Red flag.** |

## Figures

- Redraw everything. Never use screenshots or photos of slides, papers, videos or chat answers.
- Plots: matplotlib in a code cell with `#| label: fig-<chapter-id>-<name>`, `#| fig-cap:` and `#| fig-alt:`.
- Diagrams: Mermaid or Graphviz inline, or Excalidraw/draw.io with the source and the exported SVG in `figures/<chapter-id>/`.
- System-design diagrams (Part VI) are drawn with matplotlib, using the "Part VI diagram helpers" cell of `chapters/data-infra.qmd` (palette, boxes, cylinders, arrows, numbered steps), so that the part's figures look alike. Copy that hidden cell unchanged, so the chapter's code still runs on its own, and add any new shapes after it. No chapter uses Mermaid or Graphviz yet, and CI hasn't been tried with them.
- Every figure has a caption and alt text. When a figure's idea comes from someone else, credit it in the caption, e.g. "(after @raschka-stat451-2020)".

## Code

- Python 3.12 with NumPy, SciPy, pandas, scikit-learn, statsmodels, matplotlib and PyTorch. Add a dependency to `requirements.txt` only when a chapter needs it.
- Keep each listing to about 30 lines. It must run on a laptop CPU in seconds, with no downloads: use synthetic data or datasets bundled with scikit-learn. Set random seeds.
- Keep visible code lines to 72 characters, comments included, so they fit the printed page without wrapping. When an inline comment would make a line too long, put it on its own line above. `python3 tools/check_code_width.py chapters/<id>.qmd` checks this. Printed output counts too: keep each printed line within 72 characters.
- Don't leave a pandas DataFrame as a cell's last value. Its HTML table carries `<style scoped>`, which breaks the EPUB's XHTML; print it as text instead.
- Show a from-scratch version first (the interview version), then the library call.
- **Comment the code for a reader who is new to ML and NumPy.**
  - Every function gets a one-line docstring: what goes in, what comes out.
  - Each block gets a comment saying what it does and why.
  - Any line that isn't obvious gets an inline comment ("equal values can't be separated").
  - Don't narrate the obvious ("increment i").
- All code runs during the build. Check claims numerically, e.g. with `np.testing.assert_allclose` in a cell marked `#| include: false` when the check isn't worth showing.
- **Numbers from fitted models must survive another machine.** Trees, forests, boosting, nearest neighbors and iterative solvers break exact ties using last-bit rounding, which differs between the author's Mac (arm64) and CI (Linux x86_64). Their scores can therefore move by a prediction or two.
  - Print such numbers in the text from the run itself, with inline code such as `` `{python} f"{acc:.3f}"` ``.
  - Assert only the claim the text makes ("more than doubles", "within a point"), with a margin that still holds after adding $10^{-9}$ noise to the inputs or changing the seed.
  - Keep exact asserts for hand calculations, closed-form results and counts. CI catches whatever slips through.

## Citations and quotations

- Cite with `[@key]` from `references.bib`. Add an entry only after checking its authors, title, venue and year. Some old DOIs contain `<` and `>`; write them percent-encoded (`%3C`, `%3E`), because epubcheck rejects them in links.
- Cite the original source of every named method, borrowed example, figure idea and case study.
- Quotations are rare, under 15 words, and attributed. Paraphrase everything else.

## Facts that date

Versions, defaults, prices, product names and claims about current practice go out of date. Check each against current official documentation or the primary source, then date it:

- A chapter that states such facts ends its opening box with one line: `**Last checked:** <Month YYYY>`, followed by what was checked and against what.
- In the text, add "as of <Month YYYY>" only to a fact that's especially likely to change, such as a default value or the latest release. Don't date every sentence.

## Words

- American spelling.
- Preferred forms: dataset, minibatch, hyperparameter, backpropagation, gradient descent, logits, scikit-learn, PyTorch, NumPy, XGBoost, LightGBM, TensorFlow, Kafka, FAISS.
- Write "the model *predicts*", not "the model *thinks*".

## Interview questions

- Each chapter has 6–12 questions: roughly a third easy, half medium, the rest hard.
- An answer runs 3–8 sentences, phrased the way you would say it in the room, followed by the likely follow-up and a short answer to it.
- Turn errors from the original notes into **Common mistakes** when other people are likely to make them too.
