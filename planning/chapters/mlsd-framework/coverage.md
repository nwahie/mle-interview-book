# Coverage: The ML system design interview: a framework (`mlsd-framework`)

Every item from the notes must end up resolved: ✅ included (§) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id). See CLAUDE.md, steps 2 and 7.

Section names below are the chapter's section IDs without the `sec-mlsd-framework-` prefix.

## Errata to resolve

- [x] **E792** `s028` 🕳️ The heading says "ML *Data* Pipeline" but stages 4–8 are the model lifecycle (the data pipeline proper is stages 1–3). The list also leaves out what interviewers expect in an end-to-end pipeline: data/feature versioning, experiment tracking + model registry, CI/CD with continuous-training triggers, and training/serving feature consistency.
  - 🛠 **Fixed.** `monitoring` ("The pipeline behind the framework") splits the eight stages into the data pipeline (1–3) and the model's lifecycle (4–8), and adds the platform under them: data and feature versioning, experiment tracking, model registry, CI/CD and retraining triggers, one feature definition for training and serving (@fig-mlsd-framework-ring, citing Sculley et al. 2015 and Breck et al. 2017). Training–serving consistency is also covered in `features` ("Training–serving skew") and Q11. One Common mistake in the author's first person covers both halves: "calling the whole lifecycle a data pipeline, without the platform under it".
- [x] **E962** `s105` 🕳️ The prompts have no answers yet. Standard ones: cyclical time → $\sin(2\pi t/T)$, $\cos(2\pi t/T)$ (hour-of-day, day-of-week); high-cardinality categoricals → learned embeddings, hashing (s086), or target encoding with leakage control; numerical → scaling / log / bucketizing; heavy-tailed watch time → log or quantile transforms, duration debiasing (s099); text → tokenization + pretrained embeddings. For recommender framing, also add the ranking formulations (pointwise / pairwise / listwise) and the multi-stage candidate-generation → ranking → re-ranking design, beyond "regression vs classification".
  - 🛠 **Fixed.** `features` ("Awkward features, and what to do with them") answers all five prompts: sine/cosine for cyclical time; embeddings, the hashing trick or cross-fitted target encoding for high-cardinality IDs (→ @sec-features-high-cardinality); scaling, logs and buckets for numbers; log/quantile transforms and the fraction watched for watch time (duration debiasing → @sec-recsys-advanced); pretrained embeddings for post text and smoothed windowed rates for like counts. `framing` adds ranking (pointwise, pairwise, listwise → @sec-recsys-ranking) and multi-stage retrieval, ranking and re-ranking (→ @sec-recsys-retrieval). Two Common mistakes: "naming feature types without saying what you'd do with them" and "treating regression or classification as the whole framing".

## Atoms from the notes

| # | Page | Atom | Section | Status |
|---|---|---|---|---|
| A1 | s028 | Heading "ML Pipeline Overview", sub-heading "ML Data Pipeline": the pipeline consists of eight stages | `monitoring` (pipeline subsection, @fig-mlsd-framework-ring); `mistakes` | 🛠 E792 |
| A2 | s028 | Stage 1: data ingestion | `monitoring` (ring figure, stage 1); `data` (sources) | ✅ |
| A3 | s028 | Stage 2: data validation & pre-processing | `monitoring` (ring figure, stage 2); `data` (data engineering path) | ✅ |
| A4 | s028 | Stage 3: feature engineering | `monitoring` (ring, stage 3); `features` | ✅ |
| A5 | s028 | Stage 4: model training | `monitoring` (ring, stage 4); `models` (loss, training) | ✅ |
| A6 | s028 | Stage 5: model evaluation | `monitoring` (ring, stage 5); `offline` | ✅ |
| A7 | s028 | Stage 6: model deployment | `monitoring` (ring, stage 6); `serving` ("Deploying safely") | ✅ |
| A8 | s028 | Stage 7: inference, batch vs real time | `serving` ("Batch, online or streaming?", @fig-mlsd-framework-serving); ring stage 7 | ✅ |
| A9 | s028 | Stage 8: monitoring & feedback loop | `monitoring` ("What to watch", "Iterate"); `data` ("Feedback loops"); `code` (simulation) | ✅ |
| A10 | s104 | Framework, seven steps in order: clarifying requirements → framing the business problem as an ML task → data preparation (feature eng.) → model development → evaluation → deployment & serving → monitoring | `short`; `intuition` (@fig-mlsd-framework-map: eight steps, data and features split, with the reason); cheat sheet | ✅ |
| A11 | s104 | Clarifying requirements: what's the ultimate business goal (increase engagement, revenue, CTR, etc.) | `requirements` (functional: "The business goal") | ✅ |
| A12 | s104 | Data sources | `requirements` ("Existing data"); `data` ("Where the data comes from") | ✅ |
| A13 | s104 | Labels: implicit vs explicit | `requirements` ("Existing data"); `framing` ("Labels and proxies") | ✅ |
| A14 | s104 | Real-time vs batch features | `requirements` (the three questions); `features` ("When is each feature computed?") | ✅ |
| A15 | s104 | Real-time vs batch inference | `requirements`; `serving` ("Batch, online or streaming?"); Q3 | ✅ |
| A16 | s104 | Real-time vs batch training | `requirements`; `serving` (training paragraph); `monitoring` ("Iterate") | ✅ |
| A17 | s104 | Scale of the system: how many users, how many items | `requirements` ("Scale"); `estimation`; worked example | ✅ |
| A18 | s104 | Performance: is (user) downtime fine? (word partly unclear; read as an availability question) | `requirements` ("Availability", failing open or closed); `serving` (failure fallback); worked example ("What if the scoring service goes down?") | ✅ |
| A19 | s104 | Performance: accuracy vs latency | `requirements` ("Accuracy against latency"); `serving` ("Meeting the budget"); Q9 | ✅ |
| A20 | s105 | Framing: ML goal from business goal | `framing` ("From the business goal to an ML objective") | ✅ |
| A21 | s105 | Define inputs & outputs | `framing` ("Inputs and outputs") | ✅ |
| A22 | s105 | Multi-label vs single-label classification | `framing` (task families: multi-class vs multi-label, sigmoid vs softmax); worked example | ✅ |
| A23 | s105 | Choosing the ML strategy: unsupervised vs supervised | `framing` (task families: unsupervised and self-supervised learning) | ✅ |
| A24 | s105 | Regression vs classification problem | `framing` (task families, plus ranking and multi-stage designs); `mistakes` | 🛠 E962 |
| A25 | s105 | Data preparation flow: data sources → data engineering → feature engineering → feature store | `data` ("Data rarely arrives ready to use", → @sec-data-infra, @sec-feature-stores-serving) | ✅ |
| A26 | s105 | Feature prompt: how to handle cyclical time data | `features` (sine and cosine) | 🛠 E962 |
| A27 | s105 | Feature prompt: high-cardinality categorical features | `features` (embeddings, hashing, target encoding) | 🛠 E962 |
| A28 | s105 | Feature prompt: numerical features | `features` (scaling, logs, buckets) | 🛠 E962 |
| A29 | s105 | Feature prompt: watch-time-like features | `features` (log or quantile transform, fraction watched) | 🛠 E962 |
| A30 | s105 | Feature prompt: "post-like" features (word unclear: text of a post, or like counts; both covered) | `features` (pretrained text embeddings; windowed, smoothed rates for likes and shares) | 🛠 E962 |

**Audit: 30 of 30 atoms resolved** (22 ✅, 8 🛠), both E-ids fixed. Nothing moved or cut.

## Outline

Section IDs follow the template; the worked walkthrough is the "Worked example".

| Section | ID | Content | Atoms |
|---|---|---|---|
| Header box | | why asked, abilities, prerequisites (@sec-model-evaluation, @sec-metrics-imbalance, @sec-features) | |
| The 60-second answer | `-short` | the framework in three paragraphs | A10 |
| Intuition | `-intuition` | two candidates answer "keep harmful content off a social network"; the framework map (figure: eight steps, each with its question, monitoring looping back to data); the notes' seven steps, split into data and features | A10 |
| The round itself | `-round` | format; four signals interviewers score; senior vs junior; time plan for 45 and 60 minutes (figure); managing the clock | |
| Step 1: requirements | `-requirements` | functional vs non-functional; business goal; scale; latency (p50/p99, Nielsen's limits); freshness (He et al. 2014); availability and fail-open/closed; cost; real-time vs batch questions; state assumptions | A11–A19 |
| Step 2: framing | `-framing` | business goal → ML objective → label → metric chain; is ML needed (Zinkevich #1); inputs and outputs; task types incl. multi-label, ranking, unsupervised; labels and proxies (explicit vs implicit); decoupled objectives | A20–A24, A13 |
| Step 3: data | `-data` | sources and the data path to a feature store; labeling (natural, human, weak, active); label delay; sampling (imbalance, audit sample); leakage; feedback loops (selective labels, hidden loops) | A12, A13, A25 |
| Step 4: features | `-features` | the notes' five prompts answered; feature groups; batch vs streaming vs request-time features; training–serving skew, point-in-time joins, logging features at serving | A14, A26–A30 |
| Step 5: models | `-models` | baseline first (rules, LR/GBDT, frozen embeddings), then upgrades justified by gaps; losses; model menu table; cascades | |
| Step 6: offline evaluation | `-offline` | metric ladder (figure; OEC, guardrails, offline, loss); metric that matches the decision (recall at precision, view-weighted recall worked example); time and group splits; slices; calibration; offline–online gap | |
| Step 7: serving | `-serving` | batch vs online vs streaming (figure); latency budget and tail amplification (Dean & Barroso; figure); meeting the budget; deployment steps; fail-open/closed | A8, A15, A19 |
| Step 8: monitoring | `-monitoring` | what to monitor; drift; online testing ladder (shadow, canary, A/B, interleaving, bandits); retraining; the pipeline view from s028 corrected, with the platform layer (figure) | A1–A9, A16 |
| Estimation | `-estimation` | rules of thumb and mental rounding; QPS, storage, bandwidth, model and cache memory, compute per prediction (2 FLOPs per parameter per token), Little's law, servers and cost; calculator in code | A17 |
| Worked example | `-example` | full harmful-content walkthrough in nine time-stamped steps (plan stated up front, a check-in, a parking lot, an interviewer pushback and a forced compression), board arithmetic and the same numbers in code, a FLOPs-based GPU estimate, architecture figure, reviewer capacity and cost, review-queue priority summed over categories, partial labels, latency budget, prevalence audit size, the cost of an online test, and a stratification box | all |
| In code | `-code` | simulation of label delay + feedback loop inflating report-based recall; audit sample with Wilson interval (by hand, then statsmodels) | |
| Practical notes | `-practical` | how candidates fail and what strong answers sound like; adapting to question families (table with chapter pointers); board-level sketches of two more answers, a video feed and a support assistant built on a large language model; whiteboard layout; when stuck | |
| How it compares | `-compare` | general system design vs ML system design vs ML breadth/depth round | |
| Interview questions | `-questions` | 11 graded questions (3 easy, 5 medium, 3 hard) | |
| Common mistakes | `-mistakes` | first-person opener; the notes' errors (E792, E962 ×2) and three common misconceptions | E792, E962 |
| Cheat sheet | `-cheatsheet` | steps and questions, formulas, five things to remember | |
| Further reading | `-reading` | Huyen 2022, Aminian & Xu 2023, Xu 2020, Kohavi et al. 2020, Sculley et al. 2015, Breck et al. 2017, Zinkevich, Dean & Barroso 2013, Halevy et al. 2022, Meta | |

## Must add (not in the notes)

- [x] the round: what interviewers assess, how a 45–60 minute session runs, managing the time → `round` (@fig-mlsd-framework-clock), `short`, Q1
- [x] requirements in depth: functional and non-functional (scale, latency, freshness, cost) → `requirements`, Q2
- [x] framing: business goal, ML objective, labels and proxies → `framing`
- [x] data: sources, labeling, sampling, leakage, feedback loops → `data`, Q6, Q7
- [x] features (pointing back to @sec-features) → `features`, Q11
- [x] models: a baseline first, then upgrades → `models`
- [x] offline evaluation tied to the business metric → `offline` (@fig-mlsd-framework-ladder, view-weighted recall), Q4
- [x] serving: batch vs online, latency budgets → `serving` (@fig-mlsd-framework-serving, @fig-mlsd-framework-tail), Q3, Q9
- [x] monitoring and iteration, online testing → `monitoring` (@fig-mlsd-framework-ring), Q10
- [x] back-of-the-envelope estimation (QPS, storage, bandwidth, model and cache memory, cost), computed in code → `estimation` (cell `mlsd-framework-estimates`), worked example, Q5
- [x] full worked walkthrough (harmful-content detection) with an architecture diagram → `example` (@fig-mlsd-framework-architecture)
- [x] common ways candidates fail, and what strong answers sound like → `practical` (and modeled in the walkthrough)
- [x] a board-level sketch of an LLM application (author's decision, 1 Jan 2027, question 2 in review.md) → `practical` ("A third example, in brief: a support assistant": the eight steps for an assistant that answers from the help center and doesn't act, with its arithmetic asserted; it takes in the earlier paragraph on LLM-application prompts and leaves the pipeline to @sec-vector-search-rag and the acting version to @sec-agentic-systems)
- [x] code: calculators and one simulation (label delay and feedback loop) → `estimation`, `example`, `code` (@fig-mlsd-framework-feedback)
- [x] forward pointers: @sec-data-infra, @sec-feature-stores-serving, @sec-monitoring-mlops, @sec-ab-testing, @sec-vector-search, @sec-recsys-retrieval, @sec-recsys-ranking, @sec-recsys-advanced, @sec-scaling-training, @sec-efficient-inference (all used), @sec-agentic-systems (added 1 Jan 2027: the question table and the support-assistant sketch); back pointers to @sec-model-evaluation, @sec-metrics-imbalance, @sec-features, @sec-ensembles, @sec-linear-models, @sec-cnn, @sec-pretrained-lms
