# House style

## Readers and voice

- **Who:** new graduates through senior engineers. Many are software engineers moving into AI/ML engineering. Assume they program fluently and have seen undergraduate calculus, linear algebra and probability, but may be rusty.
- **Easy to follow, nothing skipped.** Explain every term the first time it appears. Show every step of a derivation; put long ones in a collapsed *Derivation* callout rather than cutting steps. Never write "it can be shown that" without showing it or citing where it is shown.
- **Concrete first.** Lead with an example or a picture, then state the general rule, then give the math.
- **Direct.** Second person ("you"), active voice, present tense. Short paragraphs, one idea each.
- **Plain words.** When an industry term is the right word, define it and then use it consistently.
- **No filler or hype:** no "simply", "obviously", "clearly", "it's important to note", "delve", "powerful", "seamless". Vale flags these.
- **Interview framing.** Answers sound like a strong candidate talking: state the claim, justify it, name the trade-off.

## Chapter structure

- Start from `templates/chapter-template.qmd` and keep its section order.
- Chapter heading: `# Title {#sec-<chapter-id>}`. Section IDs: `{#sec-<chapter-id>-<slug>}`. Chapter IDs never change; refer to chapters as `@sec-<chapter-id>`.
- Target length: 12–20 printed pages.

## Math

- Write every symbol in LaTeX, even in running text: `$\theta$`, `$\to$`, `$\leq$`. Unicode math symbols and emoji do not render in the PDF.
- Follow `appendices/notation.qmd`: $n$ examples, $d$ features, bold vectors and matrices ($\mathbf{x}$, $\mathbf{X}$, $\boldsymbol{\theta}$), and $\mathcal{N}(\mu, \sigma^2)$ with the variance as the second parameter.
- Say what a formula means in words before showing it, and define every symbol right after it.
- Label any equation you refer back to: `$$ … $$ {#eq-<chapter-id>-<name>}`, referenced as `@eq-…`.

## Callouts

| Purpose | Markup |
|---|---|
| Interview tip | `::: {.callout-tip title="Interview tip"}` |
| Common mistake | `::: {.callout-warning title="Mistake: <short name>"}` |
| Full derivation | `::: {.callout-note title="Derivation" collapse="true"}` |
| How it is done in practice | `::: {.callout-important title="In production"}` |
| Interview question | `::: {.callout-tip title="Q3 (medium). <question>" collapse="true"}` whose body starts with **Answer.**, then **Likely follow-up.** and optionally **Red flag.** |

## Figures

- Redraw everything. Never use screenshots or photos of slides, papers, videos or chat answers.
- Plots: matplotlib in a code cell with `#| label: fig-<chapter-id>-<name>`, `#| fig-cap:` and `#| fig-alt:`.
- Diagrams: Mermaid or Graphviz inline, or Excalidraw/draw.io with the source and the exported SVG in `figures/<chapter-id>/`.
- Every figure has a caption and alt text. When a figure's idea comes from someone else, credit it in the caption, e.g. "(after @raschka-stat451-2020)".

## Code

- Python 3.12 with NumPy, SciPy, pandas, scikit-learn, statsmodels, matplotlib and PyTorch. Add a dependency to `requirements.txt` only when a chapter needs it.
- Keep each listing to about 30 lines. It must run on a laptop CPU in seconds, with no downloads: use synthetic data or datasets bundled with scikit-learn. Set random seeds.
- Show a from-scratch version first (the interview version), then the library call.
- All code runs during the build. Check claims numerically, e.g. with `np.testing.assert_allclose` in a cell marked `#| include: false` when the check isn't worth showing.

## Citations and quotations

- Cite with `[@key]` from `references.bib`. Add an entry only after checking its authors, title, venue and year.
- Cite the original source of every named method, borrowed example, figure idea and case study.
- Quotations are rare, under 15 words, and attributed. Paraphrase everything else.

## Words

- American spelling.
- Preferred forms: dataset, minibatch, hyperparameter, backpropagation, gradient descent, logits, scikit-learn, PyTorch, NumPy, XGBoost, LightGBM, TensorFlow, Kafka, FAISS.
- Write "the model *predicts*", not "the model *thinks*".

## Interview questions

- Each chapter has 6–12 questions: roughly a third easy, half medium, the rest hard.
- An answer runs 3–8 sentences, phrased the way you would say it in the room, followed by the likely follow-up and a short answer to it.
- Turn errors from the original notes into **Common mistakes** when other people are likely to make them too.
