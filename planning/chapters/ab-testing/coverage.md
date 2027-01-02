# Coverage: Online experimentation & A/B testing (`ab-testing`)

Every item from the notes must end up resolved: ✅ included (§) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id). See CLAUDE.md, steps 2 and 7.

## Errata to resolve

- [x] **E780** (fixed: power (MDE $\propto 1/\sqrt{n}$, $n \propto 1/\text{MDE}^2$, in bold: half the effect needs four times the users), sizing (@fig-ab-testing-mde, slope $-2$ asserted), mistakes) `s025` ⚠️ [high] "Uplift ∝ 1/N²" → inverted. Required sample size scales as $N \propto 1/\text{MDE}^2$ (from $n = 2(z_{1-\alpha/2}+z_{1-\beta})^2\sigma^2/\Delta^2$), so the detectable uplift scales as $\text{MDE} \propto 1/\sqrt{N}$. The line above ("half the uplift requires 4× more users") is correct and contradicts the formula as written.
- [x] **E781** (fixed: power (error table: $\beta$ is the false-negative rate, power $= 1 - \beta$), mistakes (calling power the type II error), Q3 red flag) `s025` ⚠️ [medium] "Power (Type II error) (1−β)" → power is **not** the type II error. β = P(type II error) = P(false negative) and power = 1 − β. s026 states this correctly.
- [x] **E782** (fixed: power (inputs list: the variance comes from the baseline rate, $p(1-p)$, or from historical data), sizing (baseline 10% as an input)) `s025` 🕳️ Baseline rate and metric variance are also inputs to the sample-size calculation, alongside MDE, α and power (see the s026 formulas).
- [x] **E783** (fixed: power (definitions and table), mistakes ("$\beta$ is about failing to reject a *false* null")) `s026` ⚠️ [high] Red note "Beta… failing to accept Hₐ when **H₀ is true**" → β is failing to reject H₀ when **H₀ is false** (Hₐ true). The definition at the top of the page is right; the red note contradicts it.
- [x] **E784** (fixed: power ($z_{1-\beta} = 0.84$ for 80% power), mistakes) `s026` ⚠️ [high] "$Z_\beta$ corresponding to β = 80%" → $Z_\beta = 0.84$ corresponds to **power = 80 %**, i.e. β = 0.20 ($z_{0.80} = 0.84$).
- [x] **E785** (fixed: power (what makes a metric expensive: $\sigma^2/\Delta^2$, coefficient of variation 2 vs 3, relative MDE 5% vs 10%, all asserted), Going deeper on heavy tails (capping), cuped, mistakes) `s026` ⚠️ [medium] "Since revenue can have higher sd so we need more sample" → n depends on $\sigma^2/\Delta^2$, the variance *relative to the MDE*, not on the SD alone. Here the revenue test needs more users mainly because its relative MDE is smaller (5 % lift vs the CTR example's 10 % lift); its coefficient of variation (10/5 = 2) is actually lower than CTR's ($\sqrt{0.09}/0.1 = 3$). The practical point stands: revenue per user is heavy-tailed, so use variance reduction (CUPED, winsorizing/capping).
- [x] **E786** (fixed: example (step 4 with credit to jbstatistics: $\beta = 0.830$, power $= 0.170$, 126 observations for 80%), mistakes (shading one tail as $\alpha$); both note examples checked (14,731 and 25,088, plus 14,749 and 25,117 with exact $z$)) `s026` ❓ Checked: both worked examples are right. $2.8^2 \times (0.09 + 0.0979)/0.01^2 \approx 14{,}731$ and $2 \times 2.8^2 \times 10^2/0.25^2 = 25{,}088$ per group. In the video frame, β = Φ(0.96) − Φ(−2.96) ≈ 0.830, so power ≈ **0.170** (the "Power =" on the slide is left unfinished). The author's "α" label marks only the right rejection region: in this two-sided test α = 0.05 is split, 0.025 above 78.92 and 0.025 below 71.08 under the μ = 75 curve.
- [x] **E787** (fixed: unit (salted SHA-256 buckets, sticky, independent across experiments, ramp by buckets; code with checks), sizing (duration rounded up to whole weeks; unique users grow slowly), srm (named, chi-square, alarm at a tiny p-value such as 0.001), time (novelty and primacy)) `s026` 🕳️ Assignment and duration details interviewers probe. Hash `user_id` with an experiment-specific salt, e.g. `hash(exp_id + user_id) mod 100`, so assignment is sticky and independent across experiments. Duration = (n per group × number of groups) / daily eligible traffic, rounded up to whole weeks; watch for novelty and primacy effects. The chi-square check is the **sample ratio mismatch (SRM)** test (named on s027); a common alarm threshold is p < 0.001.
- [x] **E788** (fixed: pvalues ("at least as extreme"; six misreadings; false positive risk), mistakes, Q2) `s027` ⚠️ [medium] "p-value … as extreme as we have got" → **at least** as extreme as the observed statistic (in the direction(s) of the alternative), assuming H₀ is true. It is not the probability that H₀ is true.
- [x] **E789** (fixed: metrics (invariants: page load time is invariant only if the change can't touch it, so it's a guardrail for the ranker; safer invariants listed), mistakes) `s027` ⚠️ [medium] Page load time listed as an *invariant* metric contradicts s025, which lists it as a *guardrail*. It is invariant only if the treatment cannot affect latency; a new model or UI often does. Safer invariants: assignment counts (SRM), pre-experiment covariates, demographics, device/browser mix.
- [x] **E790** (fixed: ci (the interval and the test agree when they use the same standard error and $\alpha$; pooled vs unpooled), mistakes (and $\alpha$ fixed before the test)) `s027` ❓ "to check the α (p-value)" → compute the p-value and compare it with the α fixed *before* the test. The CI-contains-zero rule matches this only when the CI level is 1 − α and the CI uses the same test/variance assumptions.
- [x] **E791** (fixed: peeking (simulation), sequential, multiple (simulation), delta (ratio metrics, A/A simulation), time (novelty), metrics table (margin or profit for pricing), beyond (pricing: fairness and law, switchbacks or regions), interference) `s027` 🕳️ Statistical pitfalls missing from the analysis section: peeking/early stopping inflates false positives (fix the duration in advance, or use sequential tests); testing many metrics or variants needs a multiple-comparison correction (Bonferroni/BH) or a single pre-declared primary metric; per-user ratio metrics like CTR need the delta method or a user-level analysis when the randomization unit (user) differs from the analysis unit (impression); novelty effects can fade. For dynamic pricing specifically, user-level price randomization raises fairness/legal and interference issues, so switchback or geo experiments are common, and margin/profit belongs beside revenue.

## Atoms from the notes

Section names below are the chapter's section IDs without the `sec-ab-testing-` prefix.

| # | Page | Atom | Section | Status |
|---|---|---|---|---|
| A1 | s025 | A/B testing turns an offline accuracy gain into a measured effect on real users and their behavior | `short`; `why` (offline NDCG can't say whether people order more); `beyond` (offline and online metrics) | ✅ |
| A2 | s025 | The A/B testing process starts with hypothesis and experiment design | `life` (@fig-ab-testing-lifecycle); `hypothesis` | ✅ |
| A3 | s025 | A good hypothesis has a clear, quantifiable outcome that translates into business success | `hypothesis` (the five parts, written out for the ranker) | ✅ |
| A4 | s025 | Choose a primary metric from the hypothesis and business goal (e.g. CTR or revenue increase) that signifies success | `metrics` (primary metric and OEC) | ✅ |
| A5 | s025 | Choose guardrail metrics that measure unintended harm; the experiment can be stopped if they're hurt | `metrics` (guardrails); `sizing` (stop a ramp for harm); `peeking` (stopping for harm is allowed); `decision` | ✅ |
| A6 | s025 | Common guardrails: final conversion (users click recommended products but don't buy), revenue, bounce rate, page load time | `metrics` (guardrail list: business, user experience, the rest of the funnel, incl. clicks without purchases) | ✅ |
| A7 | s025 | Sample size estimation and test duration: how many users each group needs to measure the improvement with statistical significance | `power`; `sizing` | ✅ |
| A8 | s025 | Input: the minimum detectable effect (MDE) | `power` (MDE defined, @eq-ab-testing-mde); `sizing` (choosing it) | ✅ |
| A9 | s025 | Halving the uplift you want to detect needs 4 times more users | `power` (bold sentence); `sizing` (@fig-ab-testing-mde); mistakes | ✅ |
| A10 | s025 | "Uplift $\propto 1/N^2$" | `power`; mistakes | 🛠 E780 |
| A11 | s025 | Input: alpha, the type I error rate (false positives) | `power` (error table) | ✅ |
| A12 | s025 | Input: "Power (type II error) $(1 - \beta)$" (false negatives) | `power`; mistakes | 🛠 E781 |
| A13 | s026 | Alpha: probability of rejecting $H_0$ when it's true | `power` | ✅ |
| A14 | s026 | Beta: probability of not rejecting $H_0$ when it's false | `power` | ✅ |
| A15 | s026 | Power: probability of rejecting $H_0$ when it's false | `power` | ✅ |
| A16 | s026 | Video frame (jbstatistics): two-tailed power example, $H_0$: $\mu = 75$, true $\mu = 77$, $\sigma = 8$, $n = 16$; acceptance region 71.08 to 78.92; $\beta = P(-2.96 < Z < 0.96) = 0.830$; "Power =" left blank; the author's red "$\alpha$" marks only the right tail | `example` (step 4, numbers credited to jbstatistics); `power` (@fig-ab-testing-power redraws the idea for the ranker test); mistakes | 🛠 E786 |
| A17 | s026 | Red note: beta is the false negative rate, "failing to accept $H_a$ when $H_0$ is true"; alpha is the false positive rate | `power`; mistakes | 🛠 E783 |
| A18 | s026 | Sample size for proportions (CTR): $n = (Z_{\alpha/2} + Z_\beta)^2 [p_1(1-p_1) + p_2(1-p_2)] / (p_1 - p_2)^2$, with $Z_{\alpha/2} = 1.96$, $Z_\beta = 0.84$ (pasted chat-assistant answer) | `power` (@eq-ab-testing-n-prop, derived from @eq-ab-testing-power); `code` (from scratch and statsmodels). The chat-assistant answer was treated as unverified and every number recomputed | ✅ |
| A19 | s026 | Example: detecting 10% to 11% CTR needs about 14,730 users per group | `power` (the example, checked with rounded and exact $z$); Q5; `code` (statsmodels) | ✅ (E786 checked) |
| A20 | s026 | Sample size for continuous metrics (revenue): $n = 2 (Z_{\alpha/2} + Z_\beta)^2 \sigma^2 / \Delta^2$, $\sigma$ the standard deviation, $\Delta$ the MDE | `power` (@eq-ab-testing-n-mean) | ✅ |
| A21 | s026 | Example: detecting revenue 5 to 5.25 with $\sigma = 10$ needs about 25,088 users per group | `power`; `code` (statsmodels `tt_ind_solve_power`) | ✅ (E786 checked) |
| A22 | s026 | $Z_{\alpha/2}$ corresponds to $\alpha = 0.05$; "$Z_\beta$ corresponds to $\beta = 80\%$" | `power`; mistakes | 🛠 E784 |
| A23 | s026 | Revenue can have a higher standard deviation, so it needs more samples to reach significance | `power` (coefficient of variation vs relative MDE); Going deeper on heavy tails; mistakes | 🛠 E785 |
| A24 | s026 | Test duration follows from the number of users needed per group | `sizing` ("From users to days"); `example` | ✅ |
| A25 | s026 | Run for a full week (or another full cycle) to cancel out seasonality | `sizing` (run whole weeks); `example` | ✅ |
| A26 | s026 | Assign each user to group 1 or 2 at random by hashing the user ID to one of two values | `unit` (salted hashing, with code) | 🛠 E787 |
| A27 | s026 | A bug can make a planned 50/50 split uneven; a chi-square test says whether the difference is big enough to discard the test and re-run it | `srm` (@eq-ab-testing-srm, two worked cases); `example`; `code`; Q7 | ✅ (named SRM, E787) |
| A28 | s027 | Sanity checks: besides sample ratio mismatch, examine invariant metrics that the test shouldn't affect, like page load time or demographics | `metrics` (invariant metrics); mistakes | 🛠 E789 |
| A29 | s027 | Run an A/A test to check the chosen measure (sentence unfinished) | `aa` (the unfinished sentence completed: identical experiences, about 5% significant, flat p-values, offline A/A tests; @fig-ab-testing-aa) | ✅ |
| A30 | s027 | Compute a confidence interval for the difference between the two groups' CTRs | `ci` (@eq-ab-testing-ci, worked for the ranker); `example` | ✅ |
| A31 | s027 | If the confidence interval contains zero, the result isn't significant | `ci`; mistakes | 🛠 E790 |
| A32 | s027 | Run a t-test, or a chi-square or z-test for proportions, and compare the p-value with alpha | `ztest` (with the chi-square equivalence $\chi^2 = z^2$); `welch`; `pvalues` | 🛠 E790 |
| A33 | s027 | The p-value is the probability of a sample statistic as extreme as the observed one, given $H_0$ is true | `pvalues`; mistakes; Q2 | 🛠 E788 |
| A34 | s027 | Search and ranking metrics: CTR, time to first click, search success rate (no immediate back click), conversion rate if search drives conversion | `metrics` (table, search and ranking row); `interleaving` | ✅ |
| A35 | s027 | Dynamic pricing metrics: conversion rate (share of users who buy), revenue per user, average order value | `metrics` (table, pricing row, plus margin); `beyond` (pricing tests and fairness) | 🛠 E791 |
| A36 | s027 | Personalization and recommendation metrics: time spent (watch time), average session length, frequency of return visits, likes per user, consumption depth (how many recommended items a user consumes), scroll depth (list unfinished) | `metrics` (table, recommendations row; the unfinished list completed with satisfaction guardrails) | ✅ |

**Audit: 36 of 36 atoms resolved** (24 ✅, 12 🛠), all 12 E-ids fixed. Nothing moved or cut.

## Must add (not in the notes)

- [x] novelty effects → `time` (novelty and primacy simulated in @fig-ab-testing-novelty; how to diagnose them; Hohnhold et al. on user learning; long-term holdouts; the winner's curse)
- [x] CUPED → `cuped` (derivation, unbiasedness, $1 - \rho^2$, measured on synthetic revenue data, checked against OLS; CUPAC; when it doesn't help)
- [x] interleaving → `interleaving` (team draft, @fig-ab-testing-teamdraft, code; simulation: about 5 to 8 times fewer users than an A/B test on clicks per session, and 15 to 40 times fewer than one on total clicks per user, across seeds; limits; two-stage use)
- [x] a pointer to Bayesian A/B testing (author's decision, 1 Jan 2027, question 2 in review.md) → `pvalues` (the "chance that B beats A" some platforms report, read off the chapter's own revenue result and asserted; the full treatment is in `@sec-hypothesis-tests-bayes`)
- [x] the brief's other items: the life cycle (`life`, `hypothesis`, `unit`, `metrics`, `sizing`, `decision`); the statistics (`stats`, `ztest`, `welch`, `ci`, `pvalues`, `power`, `delta`), each checked against SciPy or statsmodels; trust (`aa`, `srm`, `peeking`, `sequential`, `multiple`); interference (`interference`: network effects, marketplaces, a courier simulation, cluster and switchback designs, carryover); beyond (`beyond`: offline vs online metrics, off-policy evaluation in one paragraph, bandits with a Thompson sampling simulation, when not to test, observational methods)

Required by the brief (batch 7, all absent or thin in the notes): the experiment's life cycle (hypothesis and randomization unit; primary, guardrail and OEC metrics; sample size and duration; analysis and decision); self-contained statistics (z-test for proportions, Welch's t-test, the delta method for ratio metrics, confidence intervals, p-values and what they don't mean, power and MDE), each computed and checked against SciPy or statsmodels, pointing to `@sec-hypothesis-tests` and `@sec-clt-ci`; A/A tests; sample ratio mismatch with its chi-square test; peeking, with a simulation; sequential testing in brief; multiple comparisons; CUPED derived, implemented and measured; novelty and primacy effects and long-term holdouts; interference (network effects, two-sided marketplaces, cluster and switchback designs); team-draft interleaving, simulated, with why it needs far fewer users; offline vs online metrics, bandits in brief, and when not to run an A/B test.

## Outline

The notes are three pages: the process (hypothesis, metrics, guardrails), power and sample size (with a jbstatistics power frame and a pasted chat-assistant answer giving two sample-size formulas), assignment by hashing, the chi-square check, sanity checks, the analysis, and metrics by product. Everything else is new. The chapter follows one running example, the food-delivery app of `@sec-features` and `@sec-data-infra`, testing a new restaurant-ranking model on its home screen; the marketplace (shared couriers) gives interference a natural home, and the ranked list gives interleaving one.

| Section | ID | Content | Atoms |
|---|---|---|---|
| Header box | | why asked, abilities, prerequisites, Last checked line (platforms and current practice) | |
| The 60-second answer | `short` | randomize, measure the OEC and guardrails, size for power, check trust, decide | A1 |
| Intuition | `intuition` | the new ranker: why offline NDCG and before/after comparisons can't answer "does it help?"; randomization removes bias, statistics handles noise; the life-cycle figure | A1, A2 |
| Hypothesis | `hypothesis` | a hypothesis with a number, a metric, a population and a duration | A2, A3 |
| Randomization unit and assignment | `unit` | user, session, request, cluster, time; trade-offs; salted hashing; sticky and independent | A26 |
| Metrics | `metrics` | primary metric and OEC, guardrails (organizational and trust), invariants; metrics by product (search, pricing, recommendations); sensitivity vs directionality; the Bing example | A4, A5, A6, A28, A34, A35, A36 |
| The statistics | `stats`, `ztest`, `welch`, `ci`, `pvalues`, `power`, `delta` | difference of means, standard error, CLT; z-test for proportions (pooled vs unpooled), chi-square equivalence; Welch's t-test; confidence intervals and the CI/p-value link; p-values and what they don't mean, false positive risk; alpha, beta, power, MDE, sample-size formulas (with the notes' two examples), 16 sigma^2/Delta^2; the delta method for ratio metrics | A7–A23, A30–A33 |
| Sample size and duration | `sizing` | choosing the MDE, 1/MDE^2, unequal splits, duration in whole weeks, ramp-up | A7, A9, A24, A25 |
| Trust | `aa`, `srm`, `peeking`, `sequential`, `multiple` | A/A tests (p-value histograms), SRM chi-square and its causes, peeking simulation, group sequential and always-valid tests in brief, multiple comparisons (Bonferroni, Holm, BH) | A27, A28, A29 |
| Analysis and the decision | `decision` | scorecard; statistical vs practical significance (figure after Kohavi et al.); ship / don't / iterate; guardrails | A30–A32 |
| CUPED | `cuped` | derivation, unbiasedness, 1 - rho^2, link to regression adjustment, measured on synthetic data | |
| Effects over time | `time` | novelty, primacy, diagnosing them, long-term holdouts | |
| Interference | `interference` | SUTVA; network effects; marketplaces; cluster and switchback designs; a courier-capacity simulation | |
| Interleaving | `interleaving` | team-draft algorithm (figure), credit and winner, simulation vs an A/B test, limits | A34 |
| Beyond A/B tests | `beyond` | offline vs online metrics, bandits in brief, when not to run an A/B test | A1 |
| Worked example | `example` | a fresh search test: sample size (20% to 22%), duration in weeks, SRM check, z-test and interval; the jbstatistics one-sample power example | A16, A24, A25, A27, A30–A33 |
| In code | `code` | from-scratch toolkit checked against statsmodels and SciPy | |
| Practical, compare, questions, mistakes, cheat sheet, reading | | | errata |
