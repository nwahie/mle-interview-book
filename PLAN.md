# MLE interview book — master plan (v1: your notes → a book)

*24 Oct 2026 · a living document, update it as decisions are made*

## 0. Summary

- **Where we are.** The whole CS229 folder is digitized. About 15 GB of photos and PDFs, mostly duplicates, came down to **473 unique handwritten pages**. These are now ~230k words of searchable Markdown in `source-notes/transcripts/`, including 705 display equations in LaTeX, 199 described figures and 163 code blocks. Every page is indexed and assigned to exactly one chapter.
- **The book.** It has **40 chapters in 7 parts**, plus front matter and appendices (§2). Every chapter uses the same anatomy, from a "60-second answer" to graded interview questions and a cheat sheet (§3).
- **The conversion.** Each chapter goes through a 9-step pipeline with two guarantees: a **coverage checklist**, so nothing in your notes is lost, and an **errata trail**, so every error is fixed and traceable (§4–5). Transcription flagged **636 errors (144 high-severity), 310 claims to verify and 199 gaps**, so correcting the notes is a core step, not polish.
- **Tools.** Quarto Markdown in VS Code, under Git. One source renders a web edition, a print PDF (via LaTeX) and an EPUB (§8; full research in [TOOLING.md](TOOLING.md)).
- **Timeline.** Claude writes and you review, so the pace is set by your review. At about one chapter a week (2–4 h of your time), v1 is ready in roughly **9–10 months**; at two a week, in 5–6 months (§7). The first milestone is a pilot chapter, Decision trees.
- **Decisions** are recorded in §10; three are left open. The Quarto book skeleton is set up and builds (§4.2).

## 1. What's in the notes

### 1.1 Inventory

| Notebook | Unique pages | Medium | What it covers | Underlying sources (detected) |
|---|---|---|---|---|
| Classical ML (spiral notebook) | 149 | phone photos, pen | c001–c010 probability, Bayes, sampling puzzles · c011–c061 applied statistics and a regression course taught in R · c062–c149 CS229: linear and logistic regression, GLMs, softmax, GDA, Naive Bayes, kernels, generalization and double descent, regularization, k-means, GMM/EM, factor analysis, PCA/SVD | CS229 notes (Ng & Ma); 3Blue1Brown (Bayes, eigenvectors); an R regression course (`Prestige` data); GeeksforGeeks |
| Deep learning (Rocketbook-style notebook) | 77 | phone photos | regularization, BatchNorm, initialization, optimizers, CNNs/VGG/ResNet, RNN/LSTM, autoencoders, VAEs, GANs, PyTorch code | Raschka STAT 453 (L10–L18), almost lecture by lecture; Hinton's Coursera course; "ganhacks" |
| "Classical ML – Raschka" (iPad) | 70 | photos of lecture video plus annotations (≈50–70% of each page) | decision trees; ensembles (bagging → XGBoost/LightGBM, stacking); bias–variance; evaluation (CIs, bootstrap, CV, tuning, McNemar, nested CV); metrics; feature selection; puzzles | Raschka STAT 451 (Fall 2020) L06–L13 |
| "ML Sys Design" (iPad) | 130 | ≈⅔ screenshots (talks, papers, blogs, chat-assistant answers) | databases and CAP; vector search; class imbalance; A/B testing; ML pipelines and MLOps; Kafka/Flink; Zomato and DoorDash platforms; **recommender systems (~50 pages)**; LLM training and inference systems | Zomato (Rootconf 2020), DoorDash (Data+AI Summit 2021), Hopsworks, the YouTube DNN paper, Pinterest ItemSage, Eugene Yan, Vinija's notes, a TFX talk, Umar Jamil, FlashAttention and vLLM talks, ChatGPT/o3 answers |
| "Sequence generation – Char RNN" (iPad) | 43 | slides, handwriting, code | char-RNN, seq2seq attention, BLEU, self-attention, multi-head attention, transformer, positional encodings, RoPE and context extension, GPT-1/2/3, BERT, BART, DistilBERT fine-tuning, object detection, activations | Raschka STAT 453 L19; Andrew Ng (BLEU); RoPE video; Hugging Face course |

Other details:
- There are four covers or blank pages.
- `IMG_2068`, which exists only in the zip, is a second photo of page c146.
- The missing `IMG_2174` leaves no gap in the content.
- Every merged PDF and zip is a duplicate (see `source-notes/README.md`).
- Legibility was good: 427 pages scored 4–5/5 and 47 scored 3; none scored lower.

### 1.2 What this means for the book

1. **Breadth is excellent; depth is uneven.**
   - *Strongest:* classical ML theory; trees, ensembles and evaluation; recommender systems; LLM systems.
   - *Thin relative to how often interviews ask:* NN fundamentals and backprop (3 pages), the system-design framework (3 pages), A/B testing (3 pages), basic metrics (precision/recall/F1 are absent) and SVMs (kernels only).
   - *Absent:* LoRA, RLHF/DPO, end-to-end RAG, diffusion models, LLM evaluation and agents.
   - v1 adds short "bridge" sections only where a chapter would otherwise be incoherent (the "Must add" column in [CHAPTER_MAP.md](planning/CHAPTER_MAP.md)). Everything else goes to the v2 backlog (§11).
2. **Errors: normal for study notes, fatal for a book.** There are about 1.3 per page. The patterns:
   - **Formula slips.** The Gaussian density is missing its minus sign and the $(2\pi)^{d/2}$ factor. $1/n$ and $1/(n-1)$ are confused. k-means++ should weight by $D(x)^2$. Laplace smoothing of 0 heads in 3 tosses gives 1/5, not 1/4. Some softmax arithmetic is wrong.
   - **Swapped concepts.** P(farmer | E) vs P(librarian | E) (c001); power vs β; CLT vs the law of large numbers; the "pick 2 of 3" reading of CAP; ACID vs relational; generator vs discriminator gradients.
   - **Code that was never run.** PyTorch loops call `zero_grad()` after `backward()`; `.detach()` is missing; some argument orders are wrong; `torchtext` is discontinued.
   - **Errors inherited from the sources.** Slides, blog posts and pasted AI-assistant answers were wrong too.
   - **Outdated facts.** 2019-era tooling in case studies, MLflow "stages", ZooKeeper, scikit-learn's `base_estimator`.
   - **Some red-pen "corrections" introduced errors.**
   - → Correcting is step 5 of every chapter, with an auditable trail.
3. **Much of the content is other people's material.** The notes contain 348 slide, screenshot or photo blocks. The book can teach the same ideas but cannot reproduce others' slides, figures, code or prose (§6). Chapters built on Raschka slides and system-design screenshots therefore need more original writing than their page counts suggest.
4. **Notation conflicts.** CS229 uses m examples and n features; Raschka uses n examples and m features; the notes mix both. They also use Φ where CS229 uses Ψ, and Σ for both covariance and singular values. → One notation table (§3.3).
5. **Notebook order is not teaching order.** Linear algebra appears as detours inside factor analysis and PCA, Jensen's inequality inside EM, and puzzles at both ends of the notebooks. → Chapters are assembled by topic through `planning/page-map.tsv`.

## 2. Book structure

The working title is a placeholder: *The MLE Interview Handbook* (decision in §10). The page-level mapping, error counts and "must add" items per chapter are in **[planning/CHAPTER_MAP.md](planning/CHAPTER_MAP.md)**. That file is generated, so edit `planning/chapters.tsv` and `planning/page-map.tsv` instead. Numbers in brackets below are pages of notes.

**Front matter:** Preface (how this book was built from 470 pages of notes, and what I got wrong) · How to use this book (chapter anatomy; 2-, 6- and 12-week study plans) · The MLE interview loop (rounds, signals, preparation).

**Part I: Mathematical and statistical foundations**
1. Probability, Bayes' theorem & distributions [10]
2. Linear algebra & the multivariate Gaussian [10, plus detours from FA/PCA]
3. Estimation & optimization: MLE, convexity, Jensen, gradient descent, Lagrange [assembled from detours; thin]
4. Sampling distributions, the CLT & confidence intervals [9]
5. Hypothesis testing: t, χ², ANOVA, KS & multiple testing [13]
6. Regression analysis: inference, diagnostics & model building [24]

**Part II: Core ML concepts**
7. Generalization: bias–variance, double descent & regularization [11]
8. Model evaluation & selection: holdout, bootstrap, CV, tuning, comparing models [19]
9. Metrics & imbalanced data [7; add precision/recall/F1, PR curves, calibration]
10. Feature engineering & feature selection [13]

**Part III: Classical models**
11. Linear models: least squares, logistic & softmax regression, GLMs [15]
12. Generative classifiers: GDA & Naive Bayes [15]
13. Kernel methods & SVMs [9; add margin, hinge loss, dual]
14. Decision trees [10]
15. Ensembles: bagging, random forests, boosting & stacking [16]
16. Clustering & mixture models: k-means, GMMs & EM [14]
17. Dimensionality reduction: PCA, SVD & factor analysis [14]

**Part IV: Deep learning**
18. Neural network fundamentals: MLPs, activations & backpropagation [3; add backprop]
19. Optimizing deep networks: SGD, momentum, RMSProp, Adam & LR schedules [8]
20. Regularizing deep networks: augmentation, early stopping, weight decay & dropout [10]
21. Normalization & initialization: BatchNorm, LayerNorm, Xavier & He [10]
22. Convolutional networks, architectures, transfer learning & detection [14]
23. Recurrent networks & sequence modeling: RNN, LSTM, GRU, char-RNN [17]
24. Autoencoders & variational autoencoders [16]
25. Generative adversarial networks, and what came next [12]

**Part V: Transformers and LLMs**
26. Attention & the transformer: self-attention, multi-head, positional encodings, RoPE [18]
27. Pretrained language models & fine-tuning: GPT, BERT, BART [14]

**Part VI: ML system design**
28. The ML system design interview: a framework [3; add a full worked walkthrough]
29. Data infrastructure: databases, CAP, caching & streaming [14]
30. Production ML: feature stores, pipelines & serving at scale (Zomato, DoorDash) [10]
31. Data validation, monitoring & MLOps [12]
32. Online experimentation & A/B testing [3; expand]
33. Embeddings, vector search & retrieval, including RAG [15]
34. Recommender systems I: funnel architecture, retrieval & two-tower models [19]
35. Recommender systems II: ranking, CTR models & learning to rank [14]
36. Recommender systems III: sequence models, filtering, biases & case studies [17]
37. Training LLMs at scale: parallelism, DDP/FSDP & mixed precision [7]
38. Serving LLMs efficiently: quantization, KV cache, FlashAttention, PagedAttention & speculative decoding [13]
39. Agentic systems: tool calling, agent loops, memory, evaluation & safety [0; added on 16 Nov 2026 at the author's request, and sourced from fact-checked research instead of the notes (decision 12)]

**Part VII: Interview toolkit**
40. Probability & sampling puzzles for coding rounds (reservoir sampling, rand7 → rand10, rejection sampling) [10]

**Appendices:** A Notation · B Question bank (compiled automatically from every chapter, by topic and difficulty) · C Cheat sheets (one per part) · D Glossary · E References · Index.

**Why this order**
- Concepts that apply to every model (generalization, evaluation, metrics, features) come before the model zoo. Each model chapter can then just point back to them.
- Transformer and LLM *modeling* gets its own part (V). Training and serving LLMs at scale sit at the end of system design (VI), because that is the round where they are asked. If v2 adds more LLM system design (end-to-end RAG, agents, LLM evaluation), that block can become its own part.
- System design is self-contained, so someone preparing only for an ML system-design round can start at Part VI.
- Readers see the foundations first, but **we write them last.** They are partly assembled from detours in later chapters, so writing them last avoids duplication.

**Size.** The first estimate was 500–600 printed pages at 7×10 in. Full depth (decision 10) makes chapters much longer. All 40 chapters run 40–134 printed pages, 78 on average, and on 1 Jan 2027 the book PDF reached 3,334 pages, 180 of them references. (The first projection, 1,600–2,000, assumed about 4 printed pages per page of notes, but chapters with few pages of notes still run full length.) A KDP paperback at 7×10 in tops out at 828 pages (black ink, white paper). So the print edition will need either the compact edition or a split into four or more volumes along part boundaries. Decide this together with the publishing route.

## 3. Chapter anatomy and house style

### 3.1 Anatomy ([templates/chapter-template.qmd](templates/chapter-template.qmd))

| Section | Purpose | Typical length |
|---|---|---|
| Header box | why interviewers ask, objectives, prerequisites, how often it's asked | 5 lines |
| **The 60-second answer** | what you would say out loud | 1 paragraph |
| Intuition | plain language plus one figure, reusing your notes' examples (librarian vs farmer…) | ½–1 page |
| How it works | definitions, algorithm, key equations; derivations in a callout (collapsed on the web) | 2–4 pages |
| Worked example | a tiny numeric example by hand, then checked in code | ½–1 page |
| In code | a from-scratch implementation (interview style) plus the library call | 1 page |
| Practical notes | complexity, hyperparameters, assumptions, failure modes | ½–1 page |
| How it compares | table against the alternatives | ⅓ page |
| **Interview questions** | 6–12 questions graded 🟢🟡🔴, each with a model answer and the likely follow-up | 2–3 pages |
| Common mistakes | including the errors from your own notes | ½ page |
| Cheat sheet | printable half page | ½ page |
| Further reading | cited sources | short |

There are three reading depths:
- **Skim:** the 60-second answer and the cheat sheet.
- **Study:** add the intuition, how it works and the questions.
- **Master:** add the derivations, the code and the practical notes.

### 3.2 House style

- Write in the second person, directly and concisely, with one idea per paragraph and examples before abstractions.
- Introduce each formula in words first, and define every symbol at first use.
- Use four callouts: *Interview tip*, *Common mistake*, *Derivation*, *In production*.
- Redraw every figure (Excalidraw, draw.io, Mermaid or matplotlib) as SVG with alt text and one consistent palette. Keep the source files in `figures/`.
- Code uses Python 3.12, NumPy, scikit-learn and PyTorch. Each listing is at most ~30 lines and runs on a CPU in seconds.
- Cite author–year with `[@key]`, and credit every borrowed example or figure idea.

### 3.3 Notation (proposed)

| Symbol | Meaning | Differences in the notes |
|---|---|---|
| $n$ | number of training examples | CS229 writes $m$ |
| $d$ | number of features | CS229 writes $n$; Raschka writes $m$ |
| $x^{(i)} \in \mathbb{R}^d,\ y^{(i)}$ | the $i$-th example and its label | |
| $X \in \mathbb{R}^{n\times d},\ \mathbf{y}$ | design matrix and labels | |
| $\theta$ (or $w, b$) | parameters | |
| $\hat y,\ \ell(\hat y, y),\ J(\theta)$ | prediction, per-example loss, average loss | |
| $\eta$ | learning rate | CS229 writes $\alpha$ |
| $\lambda$ | regularization strength | |
| $K$ | number of classes (or clusters) | |
| $\mu,\ \Sigma$ | mean and covariance | |
| $\Psi$ | factor-analysis noise covariance | the notes use $\Phi$ |
| $X = U S V^\top$ | SVD | $S$, not $\Sigma$, to avoid the clash |
| $\sigma(\cdot)$ | sigmoid | |
| $P(\cdot)$ vs $p(\cdot)$ | probability vs density | |

The transcripts keep your original symbols; conversion happens at drafting time (step 4).

## 4. From notes to chapters: the pipeline

### 4.1 Stage 0: digitize ✅ (done this session)

| File | What it is |
|---|---|
| `source-notes/transcripts/<notebook>/*.md` | page-by-page transcripts: LaTeX math, figure descriptions, code, source cues, an **Issues** block per page |
| `source-notes/page-index.tsv` | one row per page: title, topics, continuity, legibility, issue count |
| `source-notes/ERRATA.md` | all 1,145 flags with page references and proposed corrections (E001…) |
| `source-notes/BATCH_SUMMARIES.md` | topic flow, top errors and *pages needing your eyes* for each of the 19 batches |
| `planning/chapters.tsv`, `planning/page-map.tsv` | the structure as data: chapters, and page ranges → chapter |
| `planning/CHAPTER_MAP.md`, `planning/page-to-chapter.tsv` | generated views, validated so every page has exactly one home |
| `tools/` | `prep_pages.swift` (images), `build_index.py` (index + errata), `chapter_map.py` (map + checks) |

### 4.2 Stage 1: set up the book (weeks 1–2)

Done 24 Oct 2026, except the remote repository:

- [x] `git init` and a first local commit (page images stay git-ignored).
- [ ] A private GitHub repo. Waiting on which account to use.
- [x] A Quarto book skeleton. `_quarto.yml` and the 39 chapter stubs are generated from `planning/chapters.tsv` by `tools/sync_book.py`, and the whole book builds as HTML, PDF (7×10 in) and EPUB.
- [x] CI: `.github/workflows/build.yml` builds every format on each push and uploads them as an artifact. It deploys nothing until the web-edition decision is made.
- [x] A pinned Python environment (`requirements.txt`, Python 3.12 in `.venv`).
- [x] `appendices/notation.qmd`, `STYLE.md`, and Vale with house rules (`.vale.ini`, `styles/vale/`).
- [x] `references.bib`, seeded with 117 sources detected in the notes plus the verification references.
- [x] `CLAUDE.md` with the conventions and the chapter loop, plus `tools/gather_chapter.py` for step 1.
- [x] `planning/STATUS.md`, the chapter board.

### 4.3 Stage 2: the per-chapter loop (×40)

Each chapter `<id>` gets a working folder, `planning/chapters/<id>/`.

| # | Step | Output | Who | Your time |
|---|---|---|---|---|
| 1 | **Gather**: pull the chapter's primary and shared pages from the transcripts, in teaching order | `sources.md` | Claude (scripted from `page-map.tsv`) | — |
| 2 | **Atomize**: list every distinct item (definition, formula, derivation step, example, figure, claim, code, tip) with its page reference and errata IDs | `coverage.md` (a checklist) | Claude | 15 min skim: does anything you remember not appear in the notes? |
| 3 | **Outline**: objectives and a section plan following the template; assign every atom to a section; list what must be added | outline in `coverage.md` | Claude (summarized in the hand-off) | — |
| 4 | **Draft**: write `chapters/NN-<id>.qmd` in book notation | chapter draft | Claude (or you; see §9) | 1–2 h review |
| 5 | **Verify**: re-derive the math, check numerically in code, cross-check two references, resolve every errata item, check that tool versions are current | verified draft; resolutions in `coverage.md` | Claude, with you on judgment calls | ~1 h |
| 6 | **Interview layer**: 6–12 graded questions with model answers and follow-ups; "common mistakes" drawn from the errata | Q&A section | Claude drafts, you add real interview experience | ~1 h |
| 7 | **Coverage audit**: every atom is ✅ included (§), 🔀 moved (→ chapter), ✂️ cut (with the reason) or 🛠 corrected (E-id). It must reach 100%. | completed `coverage.md` | Claude (script-assisted) | 10 min |
| 8 | **Edit & review**: your voice pass (read it aloud); Vale, spelling and build checks; a fresh-eyes technical review by a separate Claude session that sees only the chapter | `review.md` → fixes | you + Claude | 1–2 h |
| 9 | **Publish**: merge; CI renders every format; update STATUS | chapter done | Claude | — |

Claude writes, so your time per chapter is mostly the review in step 8: roughly **2–4 hours**, including one round of edits.

### 4.4 Definition of done (per chapter)

- [ ] `coverage.md` is 100% resolved: no note content silently dropped.
- [ ] Every errata item on its pages is resolved and its E-id recorded.
- [ ] Book notation is used throughout and every symbol is defined.
- [ ] Every code cell runs in CI and its outputs are frozen.
- [ ] Every derivation is re-checked, with numerical checks where possible.
- [ ] Figures are redrawn (no screenshots), with alt text and source files.
- [ ] There are 6–12 graded interview questions with model answers.
- [ ] The cheat sheet fits on half a page.
- [ ] Sources are cited, and nothing is copied beyond short, attributed quotes.
- [ ] Vale and spelling checks are clean, and the fresh-eyes review is addressed.
- [ ] You have read it end to end and it sounds like you.

### 4.5 Stage 3: integration (after all chapters)

- Front matter (preface, how to use, the interview-loop chapter) and the final notation appendix.
- The question bank, compiled automatically from the Q&A callouts.
- One cheat sheet per part, and the glossary.
- Passes for index entries (`\index{}`), cross-references, and a consistency sweep (notation, terminology, figure style).

### 4.6 Stage 4: review and production

- External technical reviewers (2–3 MLE peers, each covering a cluster of parts), plus feedback from beta readers.
- A copyedit (a professional copyeditor is optional) and a proofread of the PDF.
- KDP print layout (7×10 in, embedded fonts, wrapped code) and EPUB validation with `epubcheck`.
- Cover, ISBNs, metadata and pricing.

### 4.7 Order of work

1. **Pilot: Ch. 14, Decision trees.** It exercises everything: math (entropy, information gain), an algorithm, complexity, code, figures, very common interview questions, and known errors to fix. It is also slide-heavy, so it tests "own words over slides".
2. Parts II–III (core ML, 10 chapters): the highest interview weight and the most notes.
3. Part IV (deep learning, 8 chapters).
4. Part V (transformers and LLMs, 2 chapters).
5. Part VI (system design, 12 chapters, including the three LLM-systems chapters).
6. Part I (foundations, 6 chapters) and Part VII (1 chapter), last, so they contain exactly what the rest needs.
7. Front matter and appendices.

## 5. Correctness: how errors get caught and fixed

1. **Known errors first.** `ERRATA.md` carries 1,145 flags with proposed corrections. Each chapter's `coverage.md` lists its E-ids, and a chapter is not done until all of them are resolved.
2. **Re-derive, then compute.** Every derivation is redone. Anything checkable is checked numerically: finite-difference gradient checks, Monte Carlo runs for probability claims (e.g. reservoir sampling's $k/n$, rand7 → rand10 uniformity), and from-scratch implementations compared against scikit-learn or PyTorch.
3. **Two references per chapter**, from this mostly free, authoritative list:
   - CS229 lecture notes (Ma & Ng, 2026 ed.)
   - *Elements of Statistical Learning*; *ISLP*
   - Bishop, *PRML*; Murphy, *Probabilistic ML* 1 & 2
   - Goodfellow et al., *Deep Learning*; *Dive into Deep Learning*; Prince, *Understanding Deep Learning*
   - Raschka's STAT 451/453 notes; Kohavi et al., *Trustworthy Online Controlled Experiments*
   - Kleppmann & Riccomini, *DDIA* 2nd ed. (2026); Huyen, *Designing ML Systems* and *AI Engineering*
   - the original paper for each named method (Attention Is All You Need, RoFormer, BERT, GPT-2/3, FlashAttention, PagedAttention, ZeRO, speculative decoding, Wide & Deep, DCN-V2, YouTube DNN, ItemSage …)
   - official docs (PyTorch, scikit-learn, FAISS, Kafka)
4. **Executable code.** Every listing runs during the build (`freeze: auto` caches the results), and CI fails on any error. The environment is pinned.
5. **Freshness pass** for systems and LLM chapters. Stamp each with a "last verified" date, and check versions against current docs. Examples: Kafka 4.x removed ZooKeeper; MLflow aliases replaced stages; `torchtext` is discontinued; scikit-learn's `estimator=` replaced `base_estimator`. Chapters 7 to 28, written before the house rule of 31 Oct 2026, were re-checked on 1 Jan 2027 and got the line (*Last checked*) wherever they state facts that date, which turned out to be every one of them.
6. **Fresh-eyes review.** A separate Claude session reviews each finished chapter *without* the notes, so it can't be anchored by them. Human reviewers read before v1.
7. **After launch:** a public errata page and versioned releases (v1.0.x).

## 6. Copyright and sources (general guidance, not legal advice)

Ideas, facts and math aren't protected, but specific expression is: slide text, figures, code and prose. Being freely available online doesn't make something free to republish. The rules for the book:

1. **No screenshots or photos** of slides, papers, videos or chat answers, ever.
2. **Redraw every figure** in your own design. Credit the idea ("after Raschka, 2020") when a figure's concept is distinctive.
3. **Use your own words.** Quotes are short, rare and attributed.
4. **Re-implement code from scratch.** Don't adapt course notebooks or tutorials without checking their licence. For example, the Hopsworks tutorial code in your notes is **AGPL-3.0**, which would impose obligations on the book's code.
5. **Case studies** (Zomato, DoorDash, Pinterest, YouTube): cite the public talk or paper, summarize it briefly, and add your own analysis and interview framing.
6. **Pasted AI-assistant answers** are unverified leads, never sources.

If a publisher signs the book, its permissions team will review this. If you self-publish, a short consultation about the case-study chapters is cheap insurance.

## 7. Timeline

Assumptions:
- Claude writes and verifies each chapter (decision 4). Your time goes on review, roughly **2–4 h per chapter** including one round of edits.
- The calendar is therefore set by how many chapters you can review each week.
- Below is the baseline at about one chapter a week, with a buffer week roughly every six weeks.

| Month | Phase | Chapters | Milestone |
|---|---|---|---|
| M1 (Nov 2026) | **A** Setup, decisions, pilot | Ch 14 | Template and time estimate calibrated |
| M2–M3 (Dec–Jan) | **B** Core ML | Ch 7–13, 15–17 (10) | **Beta 1** (11 chapters) on the web and Leanpub |
| M4–M5 (Feb–Mar) | **C** Deep learning | Ch 18–25 (8) | |
| M5 (Mar) | **D** Transformers and LLMs | Ch 26–27 (2) | **Beta 2** (21 chapters) |
| M6–M7 (Apr–May) | **E** ML system design, incl. LLM systems | Ch 28–39 (12) | **Beta 3** (33 chapters) |
| M8 (Jun) | **F** Foundations and toolkit | Ch 1–6, 40 (7) | All 40 chapters drafted and verified |
| M9 (Jul 2027) | **G** Integration, review, production | front matter, appendices, index | **v1.0**: web, PDF/EPUB and paperback |

| Chapters you review per week | Your time per week | v1 ready around |
|---|---|---|
| 0.5 | 1–2 h | 18+ months |
| **1 (baseline)** | 2–4 h | **9–10 months (Jul–Aug 2027)** |
| 2 | 4–8 h | 5–6 months (Mar–Apr 2027) |

**Sprint rhythm (two weeks).**
1. Day 1: pick the next chapters. Claude runs steps 1–7 for each and hands over a draft with a summary.
2. During the sprint: you review and ask for edits; Claude revises and runs the fresh-eyes review.
3. Last day: mark the approved chapters done in STATUS and hold a 15-minute retro.

## 8. Tooling (summary)

- **Writing and editing:** Quarto 1.10 in VS Code or Positron, in Git/GitHub.
- **Builds:** LaTeX (TinyTeX) for the print PDF and Typst for quick drafts; Python 3.12 code cells.
- **Figures:** Mermaid, Excalidraw, draw.io and matplotlib.
- **References and prose checks:** Zotero with BibTeX, and Vale.
- **Publishing:** GitHub Actions and Pages; Leanpub or Gumroad and Amazon KDP for distribution.
- **Why, and what else was considered** (Jupyter Book 2, LaTeX/Overleaf, Typst, mdBook, MkDocs/Zensical, Obsidian, Zettlr, Word/Docs, Scrivener, Leanpub Markua, AsciiDoc): see [TOOLING.md](TOOLING.md).

## 9. Working with Claude, and disclosing AI use

**How sessions work**
- Every session starts from `CLAUDE.md`, this plan and the chapter's folder.
- All outputs are files in the repo, so work carries over between sessions.
- Each chapter gets a fresh session, which keeps the context small.
- A reusable "convert chapter `<id>`" prompt runs steps 1–3 and stops for your approval. It can later become a project skill.

**Who does what**
- **Claude:** gathering, atomizing, outlining, drafting, code, verification, question drafts, coverage audits, consistency sweeps, build fixes.
- **You:** reviewing drafts and asking for edits, scope decisions, real interview stories and judgment, signing off "done".

**Disclosure rules affect which authorship model you pick**
- Amazon KDP requires you to disclose **AI-generated** content: text, images or translations created by an AI tool, *even if you substantially edited it afterwards*. **AI-assisted** work (editing, refining, error-checking, brainstorming text you wrote yourself) does not need disclosure.
- Leanpub does not permit "AI slop".

The options considered:
- **A, fastest:** Claude drafts and you edit heavily. You disclose AI-generated text on KDP.
- **B, slower and more "you":** you write the prose from Claude's outline and coverage list. Claude verifies, edits, writes the code and does the checks. This counts as AI-assisted, so no disclosure is needed.

**Decided (24 Oct): A.** Claude writes; you review and ask for edits. What follows from that:
- When publishing on KDP, declare the text as AI-generated.
- Your review is what makes the book trustworthy and yours. Add your real interview experience wherever a chapter's tips or mistakes can use it, and ask for rewrites anywhere the voice doesn't sound like you.

## 10. Decisions

| # | Decision | Status (24 Oct 2026) |
|---|---|---|
| 1 | One book or two print volumes | **Decided: one book.** |
| 2 | Audience level | **Decided:** new grads to senior engineers, including software engineers moving into AI engineering roles. The language must be easy to follow without dropping technical details. |
| 3 | Notation | **Decided:** $n$ examples, $d$ features, bold vectors and matrices; see `appendices/notation.qmd`. |
| 4 | Authorship model | **Decided: Claude writes the chapters; the author reviews them and asks for edits** (§9). |
| 5 | Publishing route | Open, decide later. A publisher would want to be involved early, so revisit by Beta 1. |
| 6 | Web edition | Open, decide later. CI builds every format but publishes nothing. |
| 7 | Code stack | **Decided:** Python 3.12, NumPy, SciPy, pandas, scikit-learn, statsmodels, matplotlib, PyTorch. |
| 8 | Weekly time budget | Open ("we'll see"). The pace adjusts to how quickly drafts get reviewed (§7). |
| 9 | Pilot chapter | **Decided: Decision trees.** Drafted on 26 Oct 2026, then rewritten in the voice of decision 11. Approved on 1 Jan 2027. |
| 10 | Depth | **Decided (26 Oct 2026): full depth in v1.** Chapters keep every technical detail, even when that makes them long. A compact edition can come later. Reconfirmed on 27 Oct 2026, after chapters 7 and 8 came in at 54 and 65 pages. |
| 11 | Voice | **Decided (26 Oct 2026):** easy to follow and clearly written by a person. Concrete examples come before terms, sentences are short, every formula is walked through with numbers, side topics go in collapsed *Going deeper* boxes, and all code is commented. The rules are in `STYLE.md` ("Readers" and "Voice"). |
| 12 | A chapter on agentic systems | **Decided (16 Nov 2026):** the author asked for a Part VI chapter on building agentic workflows, with a worked example, because so many companies now build agents. It is chapter 39, `agentic-systems`, after Serving LLMs; the puzzles chapter becomes 40. Agents are absent from the notes, so the chapter's sources are a research dossier in `planning/chapters/agentic-systems/research/`: 29 topic files checked against primary sources on 16 Nov 2026, an outline, a draft bibliography and a must-know checklist. |

## 11. After v1: backlog

- LLM adaptation and post-training: instruction tuning, RLHF/DPO, LoRA/QLoRA; LLM evaluation; end-to-end RAG system design; agents and tool use; LLM system-design walkthroughs.
- Diffusion models.
- ML-coding-round drills: timed, from-scratch implementations of k-means, logistic regression, attention, beam search and a training loop.
- More system-design walkthroughs: search ranking, ad CTR, fraud, ETA prediction, harmful content, notification ranking.
- Behavioral and project deep-dive interviews for MLEs; a SQL/pandas round.

## 12. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Scope creep | v1 = the notes plus the bridge sections only; everything else goes to §11 |
| Errors reach print | errata IDs, executable code, fresh-eyes and human review |
| Copyright | the own-words, own-figures rules in §6 |
| Momentum fades over nine months | two-week sprints, the STATUS board, public betas for accountability |
| LLM and systems content goes stale | "last verified" stamps, volatile specifics kept in callouts, v1.x updates |
| Prose sounds generic or AI-written | your voice pass, Vale rules against filler, real interview anecdotes |
| Tool lock-in | plain Markdown source; Quarto exports DOCX/LaTeX if a publisher needs them |

## 13. Next steps

1. ~~Decide the items in §10.~~ Done 24 Oct, apart from items 5, 6 and 8, which are left for later.
2. ~~Setup (Stage 1).~~ Done 24 Oct, apart from the GitHub remote.
3. ~~**Pilot:** take Decision trees through all nine steps, then adjust the template and this timeline based on your review.~~ Approved 1 Jan 2027.
4. When you have an hour, skim `source-notes/BATCH_SUMMARIES.md` and resolve its **"pages needing a human look"** items. These are spots only you can read with certainty: a digit, a symbol, an overwritten word.
