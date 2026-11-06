# Coverage: Sampling distributions, the CLT & confidence intervals (`clt-ci`)

Every item from the notes must end up resolved: ✅ included (§) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id). See CLAUDE.md, steps 2 and 7.

## Errata to resolve

- [x] **E029** (fixed: sampling-dist (the book writes $\mathcal{N}(\mu, \sigma^2)$; NumPy and SciPy take the SD; $Z = (X - \mu)/\sigma$ in @eq-clt-ci-standardize), mistakes (the CLT as a limit)) `c016` ⚠️ [medium] "If X ~ N(μ, σ) then Z ~ N(0,1)" omits the definition $Z=(X-\mu)/\sigma$. Also N(μ, σ) is ambiguous: the usual convention is N(μ, σ²) (variance), while e.g. scipy/numpy take the SD — say which.
- [x] **E030** (fixed: sampling-dist (a sampling distribution is the distribution of a statistic over repeated samples; its SD is the SE, @eq-clt-ci-se-mean)) `c016` ⚠️ [medium] "Sampling distribution is like probability distributions" → a sampling distribution is the distribution of a **statistic** (e.g. the sample mean $\bar x$) over repeated samples of size n; e.g. $\bar X\sim N(\mu,\sigma^2/n)$ approximately (CLT), SD = standard error $\sigma/\sqrt n$. That is what makes inference possible.
- [x] **E031** (fixed: sampling (sampling error defined; five kinds of non-sampling error; more data doesn't reduce it), mistakes) `c016` ⚠️ [medium] Non-sampling error is broader than non-random selection: it also covers measurement error, non-response, coverage/frame errors and data-processing mistakes, and more data does not reduce it. Sampling error (the chance gap between a statistic and the parameter from observing only a sample, which shrinks as ~1/√n) is named but never defined.
- [x] **E032** (fixed: sampling (Going deeper box: a sample is not a sample space)) `c017` ⚠️ [medium] "a subset of it (Sample space?)" → the subset is the **sample**; the *sample space* is the set of all possible outcomes of a random experiment — a different concept.
- [x] **E033** (fixed: sampling (probability measures sampling error; only more data or a better design reduces it), mistakes) `c017` ⚠️ [medium] "We use probability distributions to help reduce these errors" → probability distributions let us **quantify** sampling error (standard errors, confidence intervals); only a larger sample (or a better design, e.g. stratification) reduces it.
- [x] **E034** (fixed: lln (the LLN stated and proved from Chebyshev), clt (the rescaled statement; why the distribution of the mean itself collapses), mistakes (two), Q3) `c018` ⚠️ [medium] "$\lim_{n\to\infty}\bar X_n=\mu$" is the **law of large numbers** (convergence in probability / almost surely), not the CLT. The CLT describes the *fluctuations*: $\sqrt n(\bar X_n-\mu)/\sigma \xrightarrow{d} N(0,1)$, so for large n, $\bar X\approx N(\mu,\sigma^2/n)$ (SD $\sigma/\sqrt n$, in the author's N(mean, SD) notation). Writing "$\bar X\sim N(\mu,\sigma/\sqrt n)$ as $n\to\infty$" literally describes a distribution collapsing to a point.
- [x] **E035** (fixed: clt (conditions: IID and a finite variance; neither normal data nor a known sigma), mistakes) `c018` ⚠️ [medium] "X (μ, σ) known" → the CLT needs only IID draws with **finite variance**; σ does not have to be known (that matters for z-based inference — c020 switches to the t-distribution), and X need not be normal.
- [x] **E036** (fixed: clt-fails (coverage table over six populations and four sample sizes; Cochran's $n > 25\gamma^2$; Hesterberg's $n \geq 5{,}000$ for one-sided accuracy; the one-sided upper bound missing about 16% of the time), mistakes, Q7) `c018` ❓ "30 is enough mostly" → n ≥ 30 is a heuristic; strongly skewed or heavy-tailed populations need far more, and it's irrelevant when X is already normal (c019).
- [x] **E037** (fixed: clt (exact for normal data because sums of independent normals are normal), mistakes) `c019` ⚠️ [medium] "Corollary of CLT" → this follows from the normal family being closed under sums of independent variables, so it is **exact** for every n ≥ 1; it is not a consequence of the CLT (which is an approximation as n grows).
- [x] **E038** (fixed: sampling (Texas vs Minnesota is a two-sample question), duality) `c019` ⚠️ [medium] The testing example (Texas vs Minnesota) compares **two** parameters (a two-sample test of $\mu_1-\mu_2$); "parameter compared to a value" describes a one-sample test.
- [x] **E039** (fixed: t (t appears because sigma is estimated; exact for normal data; the z-or-t guide: z for proportions and known sigma), mistakes, Q4) `c020` ⚠️ [medium] Muddled reasoning: the t-distribution is used **because σ is unknown** and is estimated by s (with the population normal, or n large), not as an alternative to the CLT's normality. $(\bar X-\mu)/(s/\sqrt n)\sim t_{n-1}$ exactly for normal data; for large n, t ≈ normal anyway. "We never do that" overstates it — z-procedures are standard for proportions and large samples.
- [x] **E040** (fixed: clt (sigma needn't be known), t, mistakes) `c020` ⚠️ [medium] "the assumption that σ is known" is not an assumption of the CLT itself (see c018); it is an assumption of the z-interval/z-test built on it.
- [x] **E041** (fixed: clt (the bell is centered on mu, never on the sample mean), mistakes) `c021` ⚠️ [high] "$\bar X \to N(\bar X, \sigma/\sqrt n)$" → the sampling distribution is centred on the **population mean**: $\bar X \approx N(\mu, \sigma/\sqrt n)$ (author's mean–SD notation). It cannot be centred on the statistic itself.
- [x] **E042** (fixed: t (mean exists for $\nu > 1$, variance $\nu/(\nu - 2)$ for $\nu > 2$, Cauchy at $\nu = 1$, the limit is as $\nu \to \infty$), mistakes) `c021` ⚠️ [medium] "Mean, median, mode = 0, sd > 1" holds only with enough degrees of freedom: $\nu=n-1$, mean = 0 needs ν > 1, and the variance $\nu/(\nu-2)$ exists only for ν > 2 (infinite for 1 < ν ≤ 2; ν = 1 is the Cauchy). The limit is as the **degrees of freedom** ν → ∞.
- [x] **E043** (fixed: intervals (a 90% interval leaves 5% in each tail), @fig-clt-ci-pivot) `c022` ⚠️ [medium] Figure: "10%" is written on one tail → a central 90 % interval leaves **5 % in each tail** (10 % in total), as c023 draws.
- [x] **E044** (fixed: intervals (the random interval $\mu \pm t^* s/\sqrt{n}$ with $t^* = t_{1-\alpha/2,\,n-1}$, then the flip to $\bar{x}$), @fig-clt-ci-pivot) `c022` ❓ "$\bar X$ will be inside this interval 90 % of the time" is right for the random interval $\mu \pm t_{0.95,\,n-1}\, s/\sqrt n$ (s also varies between samples); c023 then flips it around $\bar X$. Spell out that the critical value is $t_{1-\alpha/2,\,n-1}$.
- [x] **E045** (fixed: intervals (we center on the sample mean because $\mu$ is unknown), mistakes (mixing up the two pictures)) `c023` ⚠️ [medium] "Since μ is known" → μ is **unknown** — that's why the interval is centred on $\bar X$ (the caret suggests "unknown" was meant).
- [x] **E046** (fixed: meaning (the 95% is the procedure's success rate; @fig-clt-ci-coverage; credible intervals box; the Hoekstra et al. survey), mistakes, Q1, interview tip) `c023` ⚠️ [high] "There is a 90 % chance that the interval we have got will contain μ" → the classic CI misinterpretation. 90 % is a property of the **procedure**: over repeated samples, 90 % of intervals built this way contain μ. A computed interval either contains μ or not (μ is fixed, not random); the page's own interval sketch shows exactly the repeated-sampling idea. A "90 % probability that μ lies in this interval" statement needs a Bayesian credible interval.
- [x] **E047** (fixed: intervals (alpha is the total error rate, alpha/2 per tail; confidence level vs confidence interval), @fig-clt-ci-pivot, mistakes) `c023` ⚠️ [medium] Each tail labelled α = 0.05 with "CI = 1 − α" → each tail holds **α/2**; here α = 0.10 and the confidence **level** is 1 − α = 0.90. (Labelling each tail α would give a 95 % interval.) "Confidence interval = (1 − α)" should read "confidence level = 1 − α"; the interval itself is $\bar X \pm t_{1-\alpha/2,\,n-1}\, s/\sqrt n$.

## Atoms from the notes

Section names below are the chapter's section IDs without the `sec-clt-ci-` prefix. Status is filled in at the coverage audit (step 7).

| # | Page | Atom | Section | Status |
|---|---|---|---|---|
| A1 | c016 | Parameter notation $X \sim N(\mu, \sigma)$ (mean and SD) | `sampling-dist` (book convention $\mathcal{N}(\mu, \sigma^2)$, SciPy's `scale` is the SD) || 🛠 E029 |
| A2 | c016 | Standardizing: if $X \sim N(\mu, \sigma)$ then $Z \sim N(0, 1)$, "the Z distribution" | `sampling-dist` ($Z = (X - \mu)/\sigma$ written out) || 🛠 E029 |
| A3 | c016 | With $\mu = 0$, $\sigma = 1$ it's called the standard normal distribution | `sampling-dist` || ✅ |
| A4 | c016 | "Sampling distribution is like probability distributions, using which we make inferences about the population" | `sampling-dist` || 🛠 E030 |
| A5 | c016 | Figure: process → (sampling) → sample → (inference) → back to the process | `sampling` (figure redrawn with parameters and statistics) || ✅ |
| A6 | c016 | Sampling error vs non-sampling error | `sampling` || ✅ |
| A7 | c016 | Non-sampling error: sample collection isn't random and introduces a bias | `sampling` || 🛠 E031 |
| A8 | c016 | Sample so that every possible sample is equally likely (simple random sampling) | `sampling` || ✅ |
| A9 | c017 | Sampling error can't be removed completely, unlike non-sampling error | `sampling` || ✅ |
| A10 | c017 | Sampling error comes from using a subset of the population ("Sample space?") | `sampling` || 🛠 E032 |
| A11 | c017 | "We use probability distributions to help reduce these errors" | `sampling` || 🛠 E033 |
| A12 | c017 | Definition: a sampling distribution is a probability distribution for a sample statistic | `sampling-dist` || ✅ |
| A13 | c017 | It shows the probabilities of getting the different values of the statistic | `sampling-dist` || ✅ |
| A14 | c017 | It shows how the process generates values of the statistic | `sampling-dist` || ✅ |
| A15 | c017 | Like the process, the sampling distribution is unknown | `sampling-dist` || ✅ |
| A16 | c017 | General inference process: (1) make assumptions, (2) identify a suitable sampling distribution, (3) validate the assumptions, (4) use the sampling distribution to infer the process | `sampling` (the four steps, used through the chapter) || ✅ |
| A17 | c018 | Assumption 1, random sampling, to get rid of non-sampling errors and bias | `sampling` || ✅ |
| A18 | c018 | Assumption 2, stability over time, or IID | `sampling` || ✅ |
| A19 | c018 | "Central limit theorem: for large numbers, $\lim_{n \to \infty} \bar X_n = \mu$" | `lln` || 🛠 E034 |
| A20 | c018 | $\bar X$ heads toward $\mu$; the CLT shows how good $\bar X$ is as a point estimate of $\mu$ | `lln`, `clt` || ✅ |
| A21 | c018 | CLT assumptions: random sampling, stability over time, "$X$ ($\mu$, $\sigma$) known" | `clt` || 🛠 E035 |
| A22 | c018 | $\bar X \sim N(\mu, \sigma/\sqrt{n})$ as $n \to \infty$ | `clt` || 🛠 E034 |
| A23 | c018 | Rule of thumb: we don't need very large samples, 30 is mostly enough | `clt-fails` || 🛠 E036 |
| A24 | c019 | "Corollary of CLT": if $X \sim N(\mu, \sigma)$, then $\bar X \sim N(\mu, \sigma/\sqrt{n})$ for any $n$, no 30 needed | `clt` || 🛠 E037 |
| A25 | c019 | Standard error: $\sigma/\sqrt{n}$ is the SD of the sampling distribution of $\bar X$ | `sampling-dist` || ✅ |
| A26 | c019 | It's called the standard error because it measures the sampling error; without sampling error, $\bar X$ would be the same every time | `sampling-dist` || ✅ |
| A27 | c019 | Two main inference questions: estimation, estimating a parameter of the process | `sampling` || ✅ |
| A28 | c019 | Estimation example: the defect rate of products from supplier A | `sampling`; `proportions` || ✅ |
| A29 | c019 | Testing: how a parameter compares with a value | `sampling`; `duality` || ✅ |
| A30 | c019 | Testing example: are sales in Texas better than in Minnesota? | `sampling` || 🛠 E038 |
| A31 | c020 | Estimation figure: process ($\mu$?) → sample ($\bar X$, $s$) → inference | `sampling` (same figure as A5) || ✅ |
| A32 | c020 | Inference procedure: assumptions (random sampling), identify a sampling distribution, check the assumptions, infer | `sampling` (same as A16) || ✅ |
| A33 | c020 | The CLT motivates assuming a normal sampling distribution as $n$ gets large | `clt`; `t` || ✅ |
| A34 | c020 | "But in real scenarios we never do that; we use the t-distribution" | `t` (z vs t) || 🛠 E039 |
| A35 | c020 | Another problem with the CLT: it assumes the process SD $\sigma$ is known, which it never is | `t` || 🛠 E040 |
| A36 | c021 | $\bar X \to N(\bar X, \sigma/\sqrt{n})$ | `clt` || 🛠 E041 |
| A37 | c021 | $\sigma$ is unknown, so in practice we can't use the normal distribution the CLT suggests | `t` || ✅ |
| A38 | c021 | We estimate $\sigma$ by the sample SD $s$; that adds uncertainty, which the t-distribution accounts for | `t` || ✅ |
| A39 | c021 | Figure: standard normal (taller, narrower) and the t-distribution (flatter, heavier tails), both centered at 0 | `t` (figure redrawn for several degrees of freedom) || ✅ |
| A40 | c021 | t: mean = median = mode = 0, sd > 1 | `t` || 🛠 E042 |
| A41 | c021 | As $n \to \infty$, $t \to N$ | `t` || 🛠 E042 |
| A42 | c022 | Estimation procedure: the parameter is $\mu$, the process mean | `intervals` || ✅ |
| A43 | c022 | Assumptions: random sampling, stability over time (IID) | `intervals` || ✅ |
| A44 | c022 | $X \sim N$ if $n < 30$ | `intervals`; `clt-fails` || ✅ (with the nuance that the boundary depends on skewness, not 30) |
| A45 | c022 | Red correction: "$X$ comes from a normal distribution" means the population the observations come from is normal | `intervals` || ✅ |
| A46 | c022 | Margin note (partly illegible; read from the page image): the t-distribution of $\bar X$ assumes normality as well | `t`; `intervals` || ✅ |
| A47 | c022 | $t_{n-1} = (\bar X - \mu)/(s/\sqrt{n})$ | `t` || ✅ |
| A48 | c022 | $\bar X = \mu + t_{n-1}\, s/\sqrt{n}$ | `intervals` || ✅ |
| A49 | c022 | $n - 1$ degrees of freedom: one is used to calculate $\bar X$; once $\bar X$ is fixed, the $n$th observation is fixed | `t` || ✅ |
| A50 | c022 | Since it's a PDF, 90% means an interval covering 90% of the area under the curve | `intervals` || ✅ |
| A51 | c022 | Figure: $t_{n-1}$ curve with a central 90% region and "10%" written on one tail | `intervals` || 🛠 E043 |
| A52 | c022 | "$\bar X$ will be inside this interval 90% of the time" | `intervals` || ✅ (E044 checked) |
| A53 | c023 | "Since $\mu$ is known", draw the t-distribution around $\bar X$ instead of around $\mu$ | `intervals` || 🛠 E045 |
| A54 | c023 | Figure: two intervals of the same width around different $\bar X$s; one contains $\mu$, the other misses it | `meaning` (redrawn as 100 repeated intervals) || ✅ |
| A55 | c023 | Drawing the interval around $\bar X$ changes its interpretation | `meaning` || ✅ |
| A56 | c023 | "There is a 90% chance that the interval we have got will contain the process mean $\mu$" | `meaning` || 🛠 E046 |
| A57 | c023 | Figure: central 0.9, each tail 0.05 and labeled $\alpha$ | `intervals` || 🛠 E047 |
| A58 | c023 | $\alpha$ is the error rate | `intervals` || ✅ |
| A59 | c023 | "Confidence interval = $(1 - \alpha)$" | `intervals` || 🛠 E047 |
| A60 | c024 | Estimation steps in code: `n = len(sample)`, `df = n - 1`, `alpha = 0.05` for a 95% interval | `intervals`; `code` || ✅ |
| A61 | c024 | Sample mean with `np.mean`, sample SD with `np.std(..., ddof=1)` | `intervals`; `code` || ✅ |
| A62 | c024 | `t_critical = t.ppf(1 - alpha/2, df)` | `intervals`; `code` || ✅ |
| A63 | c024 | Margin of error `error = t_critical * sample_sd / sqrt(n)` | `intervals`; `code`; `sample-size` || ✅ |
| A64 | c024 | `interval = [mean - error, mean + error]` | `intervals`; `code` || ✅ |

## Must add (not in the notes)

Required by the brief (batch 9):

- [x] the law of large numbers and the CLT, with simulations of when the normal approximation works and when it fails (skewed data, small samples, heavy tails), and the Berry–Esseen idea in brief → `lln`, `clt`, `clt-fails`, `berry-esseen`
- [x] standard errors of a mean, a proportion and a difference, and the delta method (link `@sec-ab-testing-delta`) → `se`, `delta`
- [x] the t-distribution: why it appears, degrees of freedom, z vs t → `t`
- [x] confidence intervals: the z and t intervals → `intervals`; proportions (Wald vs Wilson vs Clopper–Pearson) with simulated coverage → `proportions`; what "95%" means and the misreading → `meaning`; the duality with tests (link `@sec-hypothesis-tests`) → `duality`
- [x] the bootstrap (percentile, BCa in brief) for statistics with no formula; why it works; link `@sec-model-evaluation` → `bootstrap`
- [x] sample size from a target margin of error → `sample-size`
- [x] interview staples: what a 95% interval means, why the square root of $n$, intervals for an AUC or a ratio → `metrics`, questions
- [x] code: CLT under different distributions, Wald vs Wilson coverage, bootstrap from scratch checked against `scipy.stats.bootstrap` → `clt-fails`, `proportions`, `bootstrap`, `code`

## Outline

The notes are nine pages from the classical notebook: sampling vs non-sampling error, the sampling distribution, the general inference process, the CLT (mixed up with the law of large numbers), the standard error, why the t-distribution appears, the t interval and its interpretation, and the interval in NumPy and SciPy. They stop where hypothesis testing starts (c025, `@sec-hypothesis-tests`).

Running examples, all from the food-delivery app of `@sec-features`, `@sec-ab-testing` and `@sec-monitoring-mlops`: delivery times in a newly launched city (16 deliveries with mean 30 minutes and SD 8, so SE 2: the t interval by hand), a label audit for a lateness classifier (3 wrong labels out of 40: Wald goes negative, Wilson and Clopper–Pearson don't), the 90th percentile of delivery time (the bootstrap), and the app's order values (a strongly skewed population for the CLT).

| Section | ID | Content | Atoms |
|---|---|---|---|
| Header box | | why asked, abilities, prerequisites, Last checked (SciPy and statsmodels defaults) | |
| The 60-second answer | `short` | SE, LLN, CLT, z and t intervals, Wilson, what 95% means, bootstrap, $1/\sqrt{n}$ | |
| Intuition | `intuition` | sixteen deliveries in a new city; how much would the average move with another sixteen? Figure: population, three samples, the sampling distribution | |
| Populations, samples and the two kinds of error | `sampling` | process/population and sample, parameter vs statistic; the process figure; sampling vs non-sampling error; random sampling and IID; the four-step inference process; estimation vs testing | A5–A11, A16–A18, A27–A32 |
| Sampling distributions and the standard error | `sampling-dist` | definition, the standard normal and standardizing, $\operatorname{E}[\bar X]$ and $\operatorname{Var}(\bar X)$, why $\sqrt{n}$, $s$ and Bessel's correction | A1–A4, A12–A15, A25, A26 |
| The law of large numbers | `lln` | weak LLN via Chebyshev, what it doesn't say (gambler's fallacy), Cauchy | A19, A20 |
| The central limit theorem | `clt` | statement, assumptions, what it gives, the exact result for normal data, why it's true (derivation box) | A20–A22, A24, A33, A36 |
| When the normal approximation fails | `clt-fails` | simulations: skew, rare events, heavy tails, dependence; coverage table of the t interval; $n \geq 30$ | A23, A44 |
| How fast: Berry–Esseen | `berry-esseen` | the bound, its constant, what it says about skew and rare events | |
| Standard errors you'll need | `se` | mean, proportion, difference of independent groups, paired difference, sums | |
| The delta method | `delta` | Taylor idea, one-variable and two-variable forms, log of a mean, ratio of means, when it breaks | |
| The t-distribution | `t` | why $s$ inflates the tails, $t_\nu$ as $Z/\sqrt{V/\nu}$, degrees of freedom, shape and moments, table of critical values, z vs t | A34, A35, A37–A41, A46, A47, A49 |
| z and t intervals | `intervals` | the pivot, the notes' two pictures (around $\mu$, then around $\bar X$), $\alpha/2$ per tail, margin of error, the notes' code | A42–A45, A48, A50–A53, A57–A64 |
| What "95%" means | `meaning` | repeated-sampling meaning; 100-interval figure; the misreadings; credible and prediction intervals | A54–A56 |
| Intervals for a proportion | `proportions` | Wald, Wilson, Agresti–Coull, Clopper–Pearson, Jeffreys; exact and simulated coverage; zero events and the rule of three | A28 |
| Intervals and tests | `duality` | inverting a test; one-sided bounds; overlap of two intervals | A29 |
| The bootstrap | `bootstrap` | plug-in principle, why it works, percentile and BCa, from scratch vs SciPy, coverage, when it fails | |
| Intervals for ML metrics | `metrics` | AUC (DeLong, Hanley–McNeil, stratified bootstrap), ratios (delta method or bootstrap over users), clustered data | |
| Sample size from a margin of error | `sample-size` | mean and proportion formulas, worst case, relative precision, finite population | A63 |
| Worked example | `example` | the 16 deliveries (t vs z), the label audit (three intervals), sizing the next audit | A60–A64 |
| In code | `code` | from-scratch toolkit checked against SciPy and statsmodels | A60–A64 |
| Practical, compare, questions, mistakes, cheat sheet, reading | | | errata |
