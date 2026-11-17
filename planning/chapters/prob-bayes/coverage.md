# Coverage: Probability, Bayes' theorem & distributions (`prob-bayes`)

Every item from the notes must end up resolved: ✅ included (§) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id). See CLAUDE.md, steps 2 and 7.

## Errata to resolve

- [x] **E001** (fixed: intuition (4 of the 24 who fit are librarians, so P(librarian | description) = 1/6 and P(farmer | description) = 5/6), bayes, mistakes (the wrong hypothesis on top)) `c001` ⚠️ [high] "Probability of farmer given the description = 4/24" → 4/24 = 1/6 ≈ 0.17 is P(**librarian** | description); P(farmer | description) = 20/24 ≈ 0.83 (4 of the 24 people who fit the description are librarians).
- [x] **E002** (fixed: bayes (H is "Steve is a librarian" because the numbers are the librarians'), mistakes) `c001` ⚠️ [medium] Hypothesis captioned "Steve is a farmer" → the numbers used (here and on c002) are for H = "Steve is a librarian"; the label is swapped, consistently with the error above.
- [x] **E003** (fixed: intuition ("New evidence doesn't decide what you believe on its own, in a vacuum. It updates what you believed before."), mistakes (letting the evidence decide by itself)) `c001` ⚠️ [medium] "New belief should not completely determine your beliefs" → "New **evidence** should not completely determine your beliefs in a vacuum; it should **update** your prior beliefs."
- [x] **E004** (fixed: intuition (base-rate neglect named; the description is 4 times as typical of librarians, farmers 20 times as common, so farmers 5 times as likely), bayes (odds form: 1/20 x 4 = 1/5), base-rates) `c001` 🕳️ The takeaway is never stated: base-rate neglect — the description is 4× more likely for a librarian (40 % vs 10 %), but farmers are 20× more common, so "farmer" is still 5× more likely.
- [x] **E005** (fixed: bayes (eq-prob-bayes-bayes-two with the librarian numbers gives 0.4/(0.4 + 2) = 1/6; the farmer's posterior is 5/6)) `c002` ⚠️ [high] "H → Steve is a farmer" but $P(H)=1/21$ and $P(E|H)=4/10$ are the **librarian** numbers → H must be "Steve is a librarian"; then $P(H|E)=\frac{(1/21)(0.4)}{(1/21)(0.4)+(20/21)(0.1)}=\frac{0.4}{2.4}=\frac16$ (= 4/24 on c001). For H = farmer: $P(H)=20/21$, $P(E|H)=0.1$, posterior $5/6$.
- [x] **E006** (fixed: bayes ("among the cases where the evidence is true, how often is the hypothesis true"; the numerator counts H and E both true), mistakes) `c002` ⚠️ [medium] "proportion of how many times H is true given evidence over how many times evidence is true" → the numerator is the number of times H **and** E are both true ($P(H\cap E)/P(E)$); the second phrasing ("among cases when E is true, how often H was true") is the correct one.
- [x] **E007** (fixed: bayes (table of prior, likelihood, evidence or marginal likelihood, posterior, with Steve's values; the posterior evaluated), base-rates) `c002` 🕳️ Posterior never evaluated numerically; $P(E|H)$ = likelihood and $P(E)$ = evidence / marginal likelihood are not named (interviewers expect all four terms).
- [x] **E008** (fixed: base-rates (0.0099/0.0594 = 1/6; the 10,000-person tree; PPV against prevalence; specificity and the false positive rate named), intuition, Q1, mistakes) `c003` 🕳️ Result not evaluated: $= 0.0099/(0.0099+0.0495) = 0.0099/0.0594 \approx 0.167$ — only ~1 in 6 positives is actually sick despite 99 % sensitivity; that base-rate effect is the point of the example. $1-\text{specificity}$ is the false-positive rate (FPR).
- [x] **E018** (fixed: variance (a z-score says where one value sits; standardizing; the sample form), mistakes) `c011` ⚠️ [medium] Z-score "how many std. deviation from mean the data is spread" → z says how many standard deviations a **single observation** $x_i$ lies from the mean (sign gives the direction); it is not a measure of the data's spread. Population form: $(x-\mu)/\sigma$.
- [x] **E019** (fixed: rv (a valid PMF, 0.4, 0.3, 0.2, 0.1, that adds up to 1; @fig-prob-bayes-pmf-cdf), mistakes) `c011` ⚠️ [medium] The sketched PMF heights (≈ 0.4, 0.6, 0.5, 0.8) sum to 2.3 — the probabilities of a discrete distribution must sum to 1.
- [x] **E020** (fixed: expectation (mean 2.0 from the valid PMF), variance (variance 1.0 both ways, SD 1), mistakes) `c012` ⚠️ [medium] The worked numbers don't match the c011 sketch and aren't self-consistent: the mean uses P(x = 2) = 0.5 (plot ≈ 0.6), and the SD plugs in μ = 2.2, which can't be derived from that PMF (whose heights sum to 2.3). Treat as placeholders. (Sum index starts at i = 0 for the mean, i = 1 for the SD.)
- [x] **E021** (fixed: discrete › binomial (a trial is one item, label or impression; the count is over all n), mistakes) `c012` ⚠️ [medium] "trial consists of number of defective items in 100 items" → each **trial** is one item (defective or not, probability p); X = number of defectives among n = 100 independent trials ~ Binomial(100, p).
- [x] **E022** (fixed: rv (PMF for discrete, PDF for continuous), discrete › binomial (two parameters, n and p), mistakes) `c013` ⚠️ [medium] "all the probabilities will sum to 1 since it's a PDF" → a discrete distribution has a **PMF** (probability mass function); "PDF" is for continuous variables (c015). Also "p – parameter": the binomial has two parameters, n and p.
- [x] **E023** (fixed: discrete › Poisson (the story: independent events at a constant rate; the binomial limit, derived in a box and shown in @fig-prob-bayes-poisson-limit with total variation distances)) `c013` 🕳️ "count/interval data" → Poisson models counts of events in a fixed interval (time/area/volume) when events occur independently at a constant average rate λ; it is the limit of Binomial(n, p) as n → ∞ with np = λ fixed.
- [x] **E024** (fixed: discrete › negative binomial (variance above the mean only; the Poisson-gamma mixture through the law of total variance, mu + mu^2/r; underdispersion needs something else; dispersion index), Q4, mistakes) `c014` ⚠️ [medium] "used when mean ≠ variance" → specifically when the variance **exceeds** the mean (overdispersion). In the count-data form (X = failures before the r-th success, the form used in NB regression) mean $\mu=r(1-p)/p$ and variance $=\mu+\mu^2/r>\mu$. For underdispersed counts (variance < mean) NB does not help (use e.g. binomial or generalized Poisson).
- [x] **E025** (fixed: discrete › Going deeper: why "negative"? (the negative binomial series, (-1)^k binom(-r, k)), mistakes) `c014` ⚠️ [medium] Name explanation → "negative" comes from the negative-exponent binomial series $(1-q)^{-r}$ whose terms give the PMF (equivalently $\binom{x-1}{r-1}=(-1)^{x-r}\binom{-r}{x-r}$), not from "trials instead of successes".
- [x] **E026** (fixed: discrete › negative binomial (the r-th success comes on trial x; the trials and failures conventions; SciPy and NumPy count failures), connections (the parameterization traps), mistakes) `c014` ❓ "P(X = x): r successes occur in x trials" → more precisely: the r-th success occurs **on** trial x (so the last trial is a success, hence $\binom{x-1}{r-1}$). Mean r/p and variance r(1−p)/p² are for this trials parameterization; the failures-count version (scipy `nbinom`) has mean r(1−p)/p, same variance.
- [x] **E027** (fixed: rv (a density is not a probability; N(0, 0.1^2) peaks at 3.99; non-negative so no range gets a negative probability), mistakes) `c015` ⚠️ [medium] "f(x) ≥ 0 since it's a probability" → a density is **not** a probability: f(x) can exceed 1 (e.g. N(0, 0.1²) peaks at ≈ 3.99); only areas under f are probabilities. f ≥ 0 is required so that every interval gets non-negative probability.
- [x] **E028** (fixed: rv (a single point is a range of zero width, area f(a) times epsilon goes to 0; not 1/infinity), mistakes) `c015` ⚠️ [medium] "P(X = a) = 1/∞ = 0" → the right intuition is $P(X=a)=\lim_{\varepsilon\to 0}\int_{a-\varepsilon}^{a+\varepsilon} f(x)\,dx = 0$ (an interval of zero width has zero area), not "one outcome out of infinitely many".
- [x] **E690** (fixed: discrete › categorical and multinomial (the square: binomial = multinomial with K = 2, categorical = multinomial with n = 1), connections (@fig-prob-bayes-map), mistakes) `r067` ⚠️ [high] "multinomial … is just a special case of binomial distribution" has it backwards. The **binomial is the special case of the multinomial** with $K = 2$ categories. Likewise Bernoulli is the categorical with $K = 2$, and the categorical is the multinomial with $n = 1$. The note's own hierarchy (binomial → multinomial "if have more than two outcomes") shows the multinomial is the generalisation.
- [x] **E691** (fixed: continuous › beta (the "+ 1" is the uniform prior), updating (eq-prob-bayes-beta-update for any Beta prior; @fig-prob-bayes-days redraws the notes' Beta(3, 2), Beta(4, 8), Beta(36, 66)), mistakes) `r067` ❓ "α = no. of success + 1, β = no. of failure + 1" is the Bayesian posterior under a uniform Beta(1, 1) prior. In general the posterior is $\text{Beta}(\alpha_0 + s,\ \beta_0 + f)$, because the Beta is conjugate to the Bernoulli/binomial. The posterior mean $(s+1)/(n+2)$ is Laplace's rule of succession; it only approaches $\hat p = s/n$ as $n$ grows, which is what the whiteboard's "→ $\hat P_R$" means. (The whiteboard numbers check out: $\sqrt{(2/3)(1/3)/3} = 0.27$; $\alpha+\beta+1 = n+3$.)
- [x] **E692** (fixed: continuous › Dirichlet (the beta for K categories; Dirichlet(1, 1, 1) plus counts is Laplace smoothing; LDA), beta › In ML (Bayesian A/B, Thompson sampling), code (BetaRate.sample), practical (In production), connections (conjugate links)) `r067` 🕳️ Link the two halves of the page: the **Dirichlet** is the multivariate Beta and the conjugate prior of the categorical/multinomial (as in LDA and Naive Bayes smoothing). Beta posteriors are what Thompson sampling and Bayesian A/B tests use.
- [x] **E693** (moved: resolved in @sec-hypothesis-tests (multiple: 2 tests 9.8%, 10 tests 40.1%, 40 tests 87.1%; mistakes), whose coverage lists r068 as a shared page) `r068` ⚠️ [high] $1 - 0.95^{40} = 1 - 0.129 = 0.87$, not 0.4. 0.40 is the value for **10** tests ($1 - 0.95^{10} = 0.401$). With 40 independent tests at α = 0.05 there is an ≈ 87 % chance of at least one false positive ("will fail" should read "is significant by chance"). The two-test value is $1 - 0.9025 = 0.0975 \approx 0.10$ (written as 0.09). The formula assumes independent tests; in general only the union bound $\le m\alpha$ holds.
- [x] **E694** (fixed: discrete › multinomial (eq-prob-bayes-multinomial with subscripts, x_1 + ... + x_K = n and the p_k adding up to 1); also in @sec-hypothesis-tests › chi2) `r068` ❓ The pmf's notation drifts from subscripts ($x_1$) to superscripts ($x^1!$, $x^{(i)}$). Cleanly: $\frac{n!}{x_1!\cdots x_k!}\prod_{i=1}^{k} p_i^{x_i}$, with $n = \sum_i x_i$ and $\sum_i p_i = 1$.
- [x] **E695** (moved: resolved in @sec-hypothesis-tests (fwer: Bonferroni conservative, Holm; fdr: Benjamini-Hochberg)) `r068` 🕳️ Bonferroni controls the FWER but is conservative; it loses power with many or correlated tests. Holm's step-down also controls FWER and is uniformly more powerful. Benjamini–Hochberg controls the false discovery rate and is the usual choice for many tests (feature screening, many A/B metrics).

## Atoms from the notes

Section names below are the chapter's section IDs without the `sec-prob-bayes-` prefix. Status is filled in at the coverage audit (step 7).

| # | Page | Atom | Section | Status |
|---|---|---|---|---|
| A1 | c001 | Bayes' theorem: the "meek and tidy" description; the librarian-vs-farmer problem | `intuition` | ✅ `intuition` |
| A2 | c001 | Look for the proportion: 1 librarian to 20 farmers | `intuition` | ✅ `intuition` |
| A3 | c001 | Scale the ratio to counts: 10 librarians to 200 farmers | `intuition` | ✅ `intuition` |
| A4 | c001 | 40% of librarians fit the description, 10% of farmers | `intuition` | ✅ `intuition` |
| A5 | c001 | So 4 librarians and 20 farmers fit the description | `intuition` | ✅ `intuition` |
| A6 | c001 | "Probability of farmer given the description = 4/24" | `intuition`, `bayes`, mistakes | 🛠 E001 `intuition`, `bayes`, mistakes |
| A7 | c001 | Basis of Bayes: new evidence shouldn't determine beliefs in a vacuum, it updates prior beliefs | `intuition` | ✅ `intuition` · 🛠 E003 |
| A8 | c001 | When to use Bayes: a hypothesis H ("Steve is a farmer"), evidence E ("shy and clean"), and you want P(H given E); flow figure | `bayes` | ✅ `bayes` (when to use it: a hypothesis, evidence, and P(H given E); the flow sketch became the sentence and the four-names table) · 🛠 E002 |
| A9 | c001 | (gap) base-rate neglect is never stated | `intuition`, `base-rates` | 🛠 E004 `intuition`, `base-rates` |
| A10 | c002 | Area figure: 210 people, a column of 10 librarians and a block of 200 farmers; 4 and 20 fit the description | `intuition` (figure redrawn) | ✅ `intuition` (@fig-prob-bayes-steve, redrawn, after Sanderson) |
| A11 | c002 | H: Steve is a farmer; E: he is shy and clean | `bayes` | 🛠 E002, E005 `bayes` |
| A12 | c002 | Bayes' formula with the total-probability denominator $P(H)P(E \mid H) + P(\neg H)P(E \mid \neg H)$ | `bayes`, `total` | ✅ `bayes` (eq-prob-bayes-bayes-two), `total` |
| A13 | c002 | $P(H) = 1/21$, $P(\neg H) = 20/21$ | `bayes` | ✅ `bayes` |
| A14 | c002 | $P(E \mid H) = 4/10$, $P(E \mid \neg H) = 20/200$ | `bayes` | ✅ `bayes` |
| A15 | c002 | Also $P(H \mid E) = P(H)P(E \mid H)/P(E)$, so $P(E)$ is the sum over both hypotheses | `bayes`, `total` | ✅ `bayes` (eq-prob-bayes-bayes), `total` (eq-prob-bayes-total) |
| A16 | c002 | $P(H)$ is the prior, $P(H \mid E)$ the posterior | `bayes` | ✅ `bayes` (all four names) |
| A17 | c002 | Bayes as a proportion: "how many times H is true given evidence over how many times evidence is true"; "among cases when E is true, how often H was true" | `bayes`, mistakes | 🛠 E006 `bayes`, mistakes |
| A18 | c002 | (gap) posterior never evaluated; likelihood and evidence not named | `bayes` | 🛠 E007 `bayes` |
| A19 | c003 | A disease affects 1% of the population; a test can detect it | `base-rates` | ✅ `base-rates`, `intuition` |
| A20 | c003 | Sensitivity (TP rate) $P(\text{pos} \mid \text{disease}) = 0.99$ | `base-rates` | ✅ `base-rates` |
| A21 | c003 | Specificity (TN rate) $P(\text{neg} \mid \text{no disease}) = 0.95$ | `base-rates` | ✅ `base-rates` |
| A22 | c003 | Question: a random person tests positive; what's $P(\text{disease} \mid \text{positive})$? | `base-rates` | ✅ `base-rates` |
| A23 | c003 | Bayes' formula with the two-term denominator | `base-rates` | ✅ `base-rates` |
| A24 | c003 | $P(\text{pos} \mid \text{no disease}) = 1 - \text{TN rate} = 0.05$ | `base-rates` | ✅ `base-rates` (named the false positive rate) |
| A25 | c003 | Numbers plugged in, $0.01 \times 0.99 / (0.01 \times 0.99 + 0.99 \times 0.05)$, never evaluated | `base-rates` | 🛠 E008 `base-rates` (evaluated: 1/6), @fig-prob-bayes-tree |
| A26 | c011 | Heading "Parametric inferencing" | | ✂️ a course heading only; inference from samples is the subject of `@sec-clt-ci` |
| A27 | c011 | IID: independent and identically distributed | `independence` | ✅ `independence` (IID) |
| A28 | c011 | z-score $Z = (x_i - \bar{x})/s$, "how many SDs from the mean the data is spread" | `variance` | 🛠 E018 `variance` |
| A29 | c011 | Proportion vs probability; figure: process (probability) to sample (proportion) by sampling, back by inference | `events` | ✅ `events` (a probability as a long-run share; a sample proportion estimates it) · 🔀 the sampling and inference sketch is redrawn as `@fig-clt-ci-process` |
| A30 | c011 | Probability distributions branch into discrete and continuous | `rv` | ✅ `rv` |
| A31 | c011 | Discrete distribution: PMF stem plot with heights about 0.4, 0.6, 0.5, 0.8 at x = 1 to 4 | `rv` (figure redrawn with a valid PMF) | 🛠 E019 `rv`, @fig-prob-bayes-pmf-cdf (a valid PMF) |
| A32 | c012 | Process mean from the PMF, $\mu = \sum P_i x_i = 0.4 \times 1 + 0.5 \times 2 + \cdots$ | `expectation` | 🛠 E020 `expectation` |
| A33 | c012 | SD $= \sqrt{\sum (x_i - \mu)^2 P_i} = \sqrt{(1 - 2.2)^2 \times 0.4 + \cdots}$ | `variance` | 🛠 E020 `variance` |
| A34 | c012 | Bernoulli: X is success or failure {0, 1}, P(success) = p, P(failure) = 1 - p = q | `discrete` | ✅ `discrete` › Bernoulli |
| A35 | c012 | Bernoulli mean p, SD $\sqrt{pq}$ | `discrete` | ✅ `discrete` › Bernoulli (mean p, SD sqrt(pq)) |
| A36 | c012 | Binomial: n trials, success probability p, $P(X = x) = {}^nC_x\, p^x (1 - p)^{n - x}$ | `discrete` | ✅ `discrete` › binomial (eq-prob-bayes-binomial) |
| A37 | c012 | Example: number of defective items in 100 items produced; x = 10 means 10 defective | `discrete`, mistakes | 🛠 E021 `discrete` › binomial, mistakes |
| A38 | c013 | Binomial mean np, SD $\sqrt{npq}$; "p - parameter" | `discrete` | ✅ `discrete` › binomial (np, sqrt(npq), derived from indicators) · 🛠 E022 (two parameters) |
| A39 | c013 | Figure: binomial PMF stems over 0 to 3 successes | `discrete` (figure redrawn) | ✅ @fig-prob-bayes-discrete (the binomial panel, redrawn for the courier) |
| A40 | c013 | "All the probabilities will sum to 1 since it's a PDF" | `discrete`, `rv`, mistakes | 🛠 E022 `rv`, mistakes |
| A41 | c013 | Poisson: used for count or interval data | `discrete` | 🛠 E023 `discrete` › Poisson |
| A42 | c013 | X = number of successes in an interval, e.g. defective products in 1 hour | `discrete` | ✅ `discrete` › Poisson (orders per minute; defective products per hour named in the story) |
| A43 | c013 | Parameter $\lambda$; PMF $e^{-\lambda}\lambda^x / x!$, $x = 0, 1, 2, \dots$ | `discrete` | ✅ `discrete` › Poisson (eq-prob-bayes-poisson) |
| A44 | c013 | Poisson mean $\lambda$, SD $\sqrt{\lambda}$ | `discrete` | ✅ `discrete` › Poisson (mean = variance = lambda, SD sqrt(lambda)) |
| A45 | c014 | Negative binomial: like the Poisson, used for count or interval data | `discrete` | ✅ `discrete` › negative binomial, story 2 |
| A46 | c014 | Used when mean and variance aren't equal, as they are for the Poisson | `discrete`, mistakes | 🛠 E024 |
| A47 | c014 | Name: "negative" because it counts the trials needed for r successes instead of successes in n trials | `discrete`, mistakes | 🛠 E025 (Going deeper: why "negative"?) |
| A48 | c014 | Parameters p and r | `discrete` | ✅ `discrete` › negative binomial |
| A49 | c014 | P(X = x): the probability that r successes occur in x trials | `discrete` | 🛠 E026 |
| A50 | c014 | PMF ${}^{x-1}C_{r-1}\, p^r (1 - p)^{x - r}$ | `discrete` | ✅ eq-prob-bayes-negbin (checked against SciPy's failures form) |
| A51 | c014 | Mean r/p | `discrete` | ✅ (sum of r geometric waits) |
| A52 | c014 | SD $\sqrt{r(1 - p)/p^2}$ | `discrete` | ✅ (variance r(1 - p)/p^2) |
| A53 | c015 | Continuous distribution: probability density function (PDF) | `rv` | ✅ `rv` |
| A54 | c015 | $f(x) \geq 0$ "since it's a probability" | `rv`, mistakes | 🛠 E027 `rv`, mistakes |
| A55 | c015 | $\int f(x)\,dx = 1$ | `rv` | ✅ `rv` |
| A56 | c015 | $P(a \leq X \leq b) = \int_a^b f(x)\,dx$ | `rv` | ✅ `rv` (eq-prob-bayes-pdf) |
| A57 | c015 | Mean $= \int x f(x)\,dx$ | `expectation` | ✅ `expectation` (eq-prob-bayes-expectation) |
| A58 | c015 | SD $= \sqrt{\int (x - \mu)^2 f(x)\,dx}$ | `variance` | ✅ `variance` (eq-prob-bayes-variance, continuous form) |
| A59 | c015 | $P(X = a) = 1/\infty = 0$ | `rv`, mistakes | 🛠 E028 `rv`, mistakes |
| A60 | c015 | Normal: mean = median = mode | `continuous` | ✅ `continuous` › normal |
| A61 | c015 | Figure: bell curve labeled PDF | `continuous` (figure redrawn) | ✅ @fig-prob-bayes-normal (redrawn, with the 68-95-99.7 bands) |
| A62 | c015 | Continuous, symmetric and mound-shaped | `continuous` | ✅ `continuous` › normal |
| A63 | c015 | Normal PDF $\frac{1}{\sigma\sqrt{2\pi}} e^{-\frac{1}{2}((x - \mu)/\sigma)^2}$, $-\infty < x < \infty$ | `continuous` | ✅ `continuous` › normal (eq-prob-bayes-normal, read term by term) |
| A64 | r067 | Beta: "the distribution of probability" | `continuous` | ✅ `continuous` › beta |
| A65 | r067 | Estimating an event's probability from 3 days of data: the successes and failures give a distribution for the probability of success | `continuous`, `updating` | ✅ `continuous` › beta, `updating` |
| A66 | r067 | Whiteboard: choices on Mon, Tue, Wed are R, R, B, so $\hat{P}_R = 2/3$ | `updating` (recast as a user's notification opens) | ✅ `continuous` › beta (recast as a new user's notification opens: open, open, ignore) |
| A67 | r067 | "Error" $\sigma(\hat{P}_R) = \sqrt{\hat{P}_R(1 - \hat{P}_R)/n} = 0.27$ | `updating` | ✅ `continuous` › beta (0.27, and why plus or minus two SEs leaves [0, 1]) |
| A68 | r067 | Want a full distribution for the probability of a probability: support [0, 1], mean near $\hat{P}_R$, SD near $\sigma(\hat{P}_R)$ | `continuous`, `updating` | ✅ `continuous` › beta |
| A69 | r067 | Figure: Beta(3, 2) on day 3, Beta(4, 8) on day 10, Beta(36, 66) on day 100 | `updating` (figure redrawn) | ✅ @fig-prob-bayes-days (redrawn: Beta(1, 1), Beta(3, 2), Beta(4, 8), Beta(36, 66)) |
| A70 | r067 | Beta mean $\alpha/(\alpha + \beta) = (R + 1)/(R + 1 + B + 1)$, which tends to $\hat{P}_R$ | `continuous`, `updating` | ✅ `continuous` › beta (eq-prob-bayes-beta-moments), `updating` ((k + 1)/(n + 2) tends to the observed share) |
| A71 | r067 | Beta variance $\alpha\beta/((\alpha + \beta)^2(\alpha + \beta + 1))$, written as $\frac{R + 1}{R + B + 2} \cdot \frac{B + 1}{R + B + 2} \cdot \frac{1}{n + 3}$, which tends to $\hat{P}_R(1 - \hat{P}_R)/n$ | `continuous`, `updating` | ✅ `continuous` › beta (m(1 - m)/(alpha + beta + 1)), `updating` (the day-100 SD matches the SE) |
| A72 | r067 | $\alpha$ = successes + 1, $\beta$ = failures + 1 | `updating` | 🛠 E691 `updating`, mistakes |
| A73 | r067 | Bernoulli (single trial) and categorical (single trial, more than 2 categories) | `discrete` | ✅ `discrete` › categorical |
| A74 | r067 | Binomial = n-trial Bernoulli; multinomial if there are more than two outcomes (hierarchy sketch) | `discrete` (hierarchy redrawn in the connections figure) | ✅ `discrete` (the square), @fig-prob-bayes-map |
| A75 | r067 | "Multinomial is just a special case of the binomial" | `discrete`, mistakes | 🛠 E690 |
| A76 | r067 | (gap) Dirichlet; Beta posteriors in Thompson sampling and Bayesian A/B tests | `continuous`, `updating`, `practical` | 🛠 E692 |
| A77 | r068 | Modeling $P(X_1 = x_1, \dots, X_k = x_k)$; $x_i$ = samples in category $i$, $p_i$ = probability of category $i$ | `discrete` | ✅ `discrete` › multinomial |
| A78 | r068 | Multinomial PMF $\frac{n!}{x^1! \cdots x^k!}\prod_i p_i^{x^{(i)}}$ | `discrete` | 🛠 E694 (eq-prob-bayes-multinomial) |
| A79 | r068 | One test at $\alpha = 0.05$; two tests, $1 - 0.95^2 = $ "0.09" | → `@sec-hypothesis-tests` | 🔀 → `@sec-hypothesis-tests` (multiple) · 🛠 E693 there |
| A80 | r068 | 40 tests, $1 - 0.95^{40} = $ "0.4" | → `@sec-hypothesis-tests` | 🔀 → `@sec-hypothesis-tests` · 🛠 E693 there |
| A81 | r068 | "A 40% chance that at least one result will fail", so use adjustments | → `@sec-hypothesis-tests` | 🔀 → `@sec-hypothesis-tests` · 🛠 E693 there |
| A82 | r068 | Bonferroni adjustment $\alpha/m$ | → `@sec-hypothesis-tests` | 🔀 → `@sec-hypothesis-tests` (fwer) · E695 there |

## Must add (not in the notes)

Required by the brief (batch 10):

- [x] foundations: sample spaces and events → `events`; conditional probability → `conditional`; independence → `independence`; the law of total probability → `total`; Bayes' theorem worked through the notes' examples, with base-rate neglect computed → `intuition`, `bayes`, `base-rates`
- [x] random variables: PMFs, PDFs and CDFs → `rv`; expectation, linearity, LOTUS → `expectation`; the variance and covariance rules → `variance`; the laws of total expectation and total variance, each checked numerically → `total-expectation`
- [x] the distributions, each with its story, mean and variance, and how they connect: Bernoulli, binomial, geometric; Poisson as a limit of the binomial; uniform and normal; exponential with memorylessness; beta, categorical, multinomial, Dirichlet in brief → `discrete`, `continuous`, `connections`
- [x] Bayesian updating: prior, likelihood, posterior; conjugate priors with the beta-binomial worked through; credible vs confidence intervals (chapters 4 and 5 point here) → `updating`, `credible`
- [x] a preview of MAP vs MLE, pointing to `@sec-estimation-optim` → `map-mle`
- [x] interview staples: base rates in medical tests and fraud alerts → `base-rates`; probability vs likelihood → `updating`
- [x] code: simulations that check the Bayes computations and the distribution facts against `scipy.stats`; conjugate updating with plots of the posterior; every simulation seeded and its claims asserted with margins → throughout, `code`

## Outline

The notes are ten pages from two notebooks: Bayes' theorem through 3Blue1Brown's version of Kahneman and Tversky's librarian-or-farmer story (c001–c002), a medical-test example left unfinished (c003), an applied-statistics course's distribution unit (c011–c015: PMFs and PDFs, Bernoulli, binomial, Poisson, negative binomial, normal) and a page on the beta and multinomial distributions from a whiteboard video (r067–r068, whose second half, multiple testing, belongs to `@sec-hypothesis-tests`).

Running examples: Steve (librarian or farmer?) and the disease test, both of which come out at exactly 1 in 6; fraud alerts on a payments model; the food-delivery app of `@sec-clt-ci`, `@sec-ab-testing` and `@sec-monitoring-mlops` for random variables and distributions (dishes per order, late deliveries, orders per minute, gaps between orders, orders per restaurant, cuisines); a new user's notification opens for the beta (the notes' three days, ten days and a hundred days); a promoted restaurant's click-through rate for conjugate updating and shrinkage; the label audit of `@sec-clt-ci-proportions` (3 wrong in 40) for credible vs confidence intervals.

| Section | ID | Content | Atoms |
|---|---|---|---|
| Header box | | why asked, abilities, prerequisites, Last checked (SciPy and NumPy parameterizations) | |
| The 60-second answer | `short` | conditional probability, Bayes and base rates, random variables and the rules, the distribution families, updating, credible intervals, MLE vs MAP | |
| Intuition | `intuition` | Steve: the area picture, 4 of 24; evidence updates beliefs; the disease test gives 1 in 6 too | A1–A7, A9, A10 |
| Sample spaces, events, the axioms | `events` | experiment, outcome, sample space, events, axioms, complement and addition rules, counting, what a probability means (long-run proportion vs degree of belief) | A29 |
| Conditional probability | `conditional` | definition as restricting the universe, the multiplication and chain rules, P(A given B) vs P(B given A) | |
| Independence | `independence` | definition, vs disjoint, pairwise vs mutual, conditional independence, IID | A27 |
| The law of total probability | `total` | partitions, trees, Simpson's paradox (box) | A12, A15 |
| Bayes' theorem | `bayes` | derivation, the four names, Steve by formula, many hypotheses, odds form, sequential updating | A8, A11–A18 |
| Base rates | `base-rates` | the disease test by formula and natural frequencies, PPV vs prevalence, two tests, fraud alerts, the prosecutor's fallacy, links to metrics, A/B and p-values | A9, A19–A25 |
| Random variables | `rv` | definition, discrete vs continuous, PMF (a valid version of the notes' sketch), CDF, PDF, densities aren't probabilities, P(X = a) = 0, quantiles, joint/marginal/conditional | A30, A31, A40, A53–A56, A59 |
| Expectation | `expectation` | definition, LOTUS, linearity with indicators, products under independence, Jensen preview | A32, A57 |
| Variance and covariance | `variance` | variance, scaling, covariance and correlation, sums, zero covariance isn't independence, z-scores | A28, A33, A58 |
| Total expectation and variance | `total-expectation` | conditional expectation, the two laws, random sums, each checked by simulation | |
| Discrete distributions | `discrete` | Bernoulli, binomial, geometric, negative binomial, Poisson, categorical, multinomial, discrete uniform | A34–A52, A73–A75, A77, A78 |
| Continuous distributions | `continuous` | uniform, normal, exponential (memorylessness), gamma (brief), beta, Dirichlet (brief) | A60–A65, A68, A70, A71, A76 |
| How they connect | `connections` | the map, the summary table, SciPy and NumPy parameterizations, simulated means and variances | A74 |
| Bayesian updating | `updating` | prior, likelihood, posterior; probability vs likelihood; grid posterior; beta-binomial (pseudo-counts, shrinkage, sequential); predictive; other conjugate pairs | A65–A72, A76 |
| Credible vs confidence intervals | `credible` | central and HPD intervals, the label audit four ways, coverage in both senses | |
| MAP vs MLE | `map-mle` | the coin three ways, MAP = MLE + log prior, ridge and lasso as MAP, pointers | |
| Worked example | `example` | two positive tests; ranking ratings with few reviews | |
| In code | `code` | from scratch (Bayes over many hypotheses, grid posterior, inverse-CDF sampling), the library calls | |
| Practical, compare, questions, mistakes, cheat sheet, reading | | | errata, A79–A82 → hypothesis-tests |
