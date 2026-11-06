# Coverage: Probability & sampling puzzles for coding rounds (`puzzles-sampling`)

Every item from the notes must end up resolved: ✅ included (§) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id). See CLAUDE.md, steps 2 and 7.

## Errata to resolve

- [x] **E009** (fixed: how › reservoir-k (k/n), mistakes) `c004` ⚠️ [high] "output k elements such that probability of picking each … is 1/n" → each element must end up in the sample with probability **k/n**; 1/n holds only for k = 1 (c007 does reach k/n).
- [x] **E010** (fixed: how › shuffle (its own section; the inside-out link)) `c004` ⚠️ [medium] "Randomize an array … all permutations equally likely" is the Fisher–Yates (Knuth) shuffle — a related but different problem from reservoir sampling; keep them separate in the book.
- [x] **E011** (fixed: how › rejection (proposal, envelope, accept test, Z/M), how › rand10) `c004` 🕳️ Rejection-sampling mechanism missing: to sample a target $p(x)$ that can be evaluated (even unnormalized, $\tilde p$) but not sampled directly, draw $x\sim q$ (proposal) and $u\sim U(0,1)$, accept if $u \le \tilde p(x)/(M q(x))$ where $M q(x)\ge \tilde p(x)$ everywhere; acceptance rate $= Z_p/M$. rand7→rand10: $(\text{rand7}-1)\cdot 7+\text{rand7}$ is uniform on 1…49; reject > 40, return $1+(v-1)\bmod 10$.
- [x] **E012** (fixed: how › rejection (Going deeper: speculative sampling; Chinchilla 70B with a 4B draft, per Chen et al. 2023, Table 2)) `c004` ❓ Speculative sampling (Chen et al. 2023, DeepMind; Leviathan et al. 2023 "speculative decoding"): the draft model proposes several tokens, the target model scores them in one parallel pass, each token is accepted with prob $\min(1, p(x)/q(x))$, otherwise resampled from $\text{norm}(\max(0,p-q))$, so outputs follow the target distribution exactly. Chen et al. used Chinchilla-70B with a 4B draft model — "70B & 1B" is illustrative; check before citing sizes.
- [x] **E013** (fixed: how › reservoir-one (bounds), mistakes) `c005` ⚠️ [medium] `randint(i) == i` with `i` starting at 0 is right only if `randint(i)` is uniform on {0,…,i} **inclusive** (probability 1/(i+1) for the (i+1)-th item), i.e. Python `random.randint(0, i)`; a NumPy-style `randint(i)` excludes i and would never fire. Also the variable is `randomNum` at init but `randNum` in the loop.
- [x] **E014** (fixed: how › reservoir-one (telescoping), reservoir-k (enumerate)) `c006` 🕳️ The telescoping step is skipped ($\frac1i\cdot\frac{i}{i+1}\cdots\frac{n-1}{n}=\frac1n$), and this formula is 1-indexed while the c005 code is 0-indexed. The k-item code uses `len(stream)`/`stream[i]`, i.e. a known-length array; for a true stream (n unknown) the same rule works with `for i, x in enumerate(stream)`.
- [x] **E015** (fixed: how › reservoir-k, mistakes) `c008` ⚠️ [high] "P(selection) = (k/i)(1/k) = 1/i" → the probability that item i enters the reservoir is **k/i** (1-based; k/(i+1) 0-based, as on c007). The extra 1/k is the chance of landing in one *specific* slot; carried through, the product gives 1/n (per slot), not the required k/n. Correct: $\frac{k}{i}\cdot\frac{i}{i+1}\cdot\frac{i+1}{i+2}\cdots\frac{n-1}{n}=\frac{k}{n}$.
- [x] **E016** (fixed: mistakes) `c008` ⚠️ [medium] "$\frac1i\times\frac{i}{i+1} + \frac{i+1}{i+2}\cdots$" → the factors multiply ("×", not "+"), and this last line folds P(selection) into "P(surviving)". The page also silently switches from c007's 0-based to 1-based indexing.
- [x] **E017** (fixed: how › reservoir-k (base case at max(i, k)), mistakes) `c009` ⚠️ [medium] Base case "at t = k, $\Pr(x_i\in R_k)=1$" covers only the first k items. For an item arriving at i > k the base case is t = i: $\Pr(x_i\in R_i)=k/i$ (its acceptance probability). The claim should read "for all t ≥ max(i, k)".
- [x] **E696** (fixed: how › rejection (M >= 24.9; too-low envelope tested), mistakes) `r069` ⚠️ [high] "$x \sim U(-3,3)$ → scaling to $C = 11$" is wrong for the uniform proposal. The envelope must satisfy $C\,g(x) \ge f(x)$ everywhere. With $g = 1/6$ that needs $C \ge 6 \max f \approx 6 \times 4.15 \approx 24.9$, and the video's code on r070 uses `sampler(False, 25)`. $C = 11$ is the constant for the **Gaussian** proposal (`sampler(True, 11)`; $\sup f/\varphi = \sqrt{2\pi}\cdot\max[\dots] \approx 10.94$). With $C = 11$ and a uniform $g$, $C g = 1.83 < 4.15$, so the box would cut off the peaks and the samples would follow $\min(f, 1.83)$, not $f$.
- [x] **E697** (fixed: how › rejection, mistakes) `r069` ⚠️ [medium] Steps 3–4 are muddled. You never compare the proposal's pdf value $C g(x)$ with $f(x)$: that value is always ≥ $f(x)$ by construction, so nothing would ever be rejected. Instead, draw $u \sim U(0, C g(x))$ and accept $x$ if $u \le f(x)$, or equivalently $u \sim U(0,1)$ and accept if $u \le f(x)/(C g(x))$ (r070). The purple aside has the right idea.
- [x] **E698** (fixed: how › rejection, mistakes) `r069` ⚠️ [medium] "$f(x)$ → undefined": rejection sampling needs $f$ to be **evaluable** at any $x$, possibly only up to a normalising constant (here $\int f \approx 5.9$). It is hard to *sample* from, not undefined.
- [x] **E699** (fixed: how › rejection (eq-puzzles-sampling-target)) `r069` ❓ The slide's printed $\sin^2(6 + x)$ doesn't match its own plot. The curve is symmetric with peaks of 4.15 at ±0.31, which fits Robert & Casella's $e^{-x^2/2}(\sin^2(6x) + 3\cos^2 x\,\sin^2(4x) + 1)$ (`casella_fn`). The $\sin^2(6+x)$ version is asymmetric and peaks at only 3.70. This is probably a typo in the source.
- [x] **E700** (fixed: how › rand10, randmn, mistakes) `r070` ⚠️ [medium] In "(RAND7 − 1) * RAND7 + RAND7" the multiplier must be the **constant** 7, i.e. the base-7 digit expansion $7\,(r_1 - 1) + r_2$, which is uniform on 1…49. Multiplying two random draws, as written, gives a non-uniform distribution. Likewise $3\,(r_1-1) + r_2$ is uniform on 1…9; accepting ≤ 7 gives RAND7 (that line is right once the constant is used). r071 does use constants (×4, ×2).
- [x] **E701** (fixed: how › rand10, randmn (keep 42 for rand14), mistakes) `r070` ⚠️ [medium] The ranges mix conventions, giving an off-by-one. The standard problem is rand7() ∈ {1…7} → rand10() ∈ {1…10}, not "0–7"/"0–10"; $7(r_1-1)+r_2$ spans 1…49, not "0–49". With that indexing, RAND10 accepts idx ≤ 40 and returns $(\text{idx}-1) \bmod 10 + 1$, which is right. RAND14 must accept idx ≤ **42** ($3 \times 14$) and return $(\text{idx}-1) \bmod 14 + 1$. "≤ 41" keeps 41 outcomes, so some residues are more likely than others.
- [x] **E702** (fixed: how › rand10 (2.45 calls; 2.19 recycling; the 1.18 floor), rejection (Z/M, 23.5% and 53.8%, high dimensions)) `r070` 🕳️ Cost is what interviewers ask next. Each RAND10 attempt uses 2 calls and succeeds with probability 40/49, so the expected cost is $2 \times 49/40 = 2.45$ calls; rejected values can be recycled to save calls. In general the acceptance rate is $\int f / C$ (normalised $g$). For the code above that is ≈ 24 % for the uniform proposal ($C = 25$) and ≈ 54 % for the Gaussian ($C = 11$), which is why a proposal shaped like $f$ is preferred. In high dimensions the acceptance rate collapses, so MCMC or importance sampling is used instead.
- [x] **E703** (fixed: how › randmn (rand8; reject one; 24/7), mistakes) `r071` ⚠️ [medium] With RAND2 ∈ {0, 1}, $4b_2 + 2b_1 + b_0$ is uniform on 0…7. That is 8 outcomes, i.e. RAND8, not RAND7. One outcome must be rejected and redrawn: drop 7 to get 0…6, or drop 0 to get 1…7. The expected cost is $3 \times 8/7 \approx 3.4$ calls. Note also that this RAND2 is 0-based while RAND7 on r070 is 1-based.

## Outline (step 3)

The notes cover two puzzle families. c004–c010 (classical notebook): rejection sampling named as a Monte Carlo method, rand7 → rand10, speculative sampling as "a kind of rejection sampling", then reservoir sampling at length: the unknown-length stream, three use cases, the single-item code, the 1/n telescoping proof, the k-item code, the k/n proof, and a proof by induction on the reservoir $R_t$. r069–r071 (Raschka iPad notebook, from an unattributed video): continuous rejection sampling with a uniform and a Gaussian proposal on Robert & Casella's multimodal target, the $u \le f(x)/(C g(x))$ test, a vectorized sampler, then RAND10 from RAND7, RAND14 from RAND7, RAND7 from RAND3 and RAND7 from RAND2.

The chapter keeps the template's sections and IDs, and turns "How it works" into a sequence of puzzle families. Each puzzle runs: the problem, the idea, the proof, the code, its cost, then the likely follow-up. The order goes from discrete to continuous and from building blocks to classics: rejection with dice (rand7 → rand10, randM → randN), coins, continuous rejection sampling, reservoir sampling (uniform and weighted), shuffling, sampling from a discrete distribution, points in a circle, Monte Carlo estimation, then the five classic puzzles. A short section on how to check a sampler (enumeration, simulation with error bars, the chi-square test) comes right after the first puzzle, because every later puzzle uses it.

| Section | Content |
|---|---|
| header | why interviewers ask, objectives, prerequisites (@sec-prob-bayes for the basics; @sec-clt-ci for standard errors), reading time |
| `short` | the 60-second answer: three ideas (reject the excess, survive every later step, transform a uniform), a toolkit for expectations, test by simulation |
| `intuition` | what the round tests and the shape of a good answer; one random source, many targets; the 7 x 7 grid (fig-puzzles-sampling-grid) |
| `how` › `rand10` | rand7 → rand10: base-7 digits, keep 40 of 49, proof, the geometric number of attempts, 2.45 calls, the tail, why no bounded method exists, recycling the rejects, the entropy bound |
| `how` › `testing` | checking a sampler: exact enumeration, simulation with seeds, the standard error of a frequency, the chi-square test (link @sec-hypothesis-tests), power |
| `how` › `randmn` | randM → randN for N < M and N > M, expected calls, rand2 → rand7, rand3 → rand7, rand7 → rand14, from a uniform float, modulo bias, how Python and NumPy do it |
| `how` › `coins` | von Neumann's fair coin from a biased one, 1/(p(1-p)) flips; a biased coin from a fair one by comparing binary expansions, 2 flips on average; Peres in a box |
| `how` › `rejection` | continuous rejection sampling: envelope, acceptance test, proof, acceptance rate Z/M, the notes' target with uniform (M = 24.9) and Gaussian (M = 10.94) proposals (fig-puzzles-sampling-rejection), an envelope that's too low, estimating Z, the curse of dimension; speculative sampling box → @sec-efficient-inference |
| `how` › `reservoir` | the stream problem, known n vs unknown n, k = 1 (keep the i-th with 1/i; telescoping proof), Algorithm R, proof by induction and by the direct product, every k-subset equally likely, use cases, cost; skipping (Algorithm L) and merging reservoirs in boxes |
| `how` › `weighted` | A-Res: keys u^(1/w), keep the k largest with a min-heap; proof for k = 1 via exponential races; for k > 1 it's successive sampling, not inclusion proportional to weight; Gumbel-top-k box |
| `how` › `shuffle` | Fisher–Yates (Durstenfeld, Knuth's Algorithm P), proof by counting and by induction; the naive swap's n^n paths and why it can't be uniform (fig-puzzles-sampling-shuffle); Sattolo's off-by-one; sort by random keys; inside-out shuffle; partial shuffle for sampling without replacement |
| `how` › `changing` | added after the test read: a set with O(1) insert, delete and random pick (array plus dictionary), and a lazy Fisher–Yates for draws without repeats from a huge range; the blacklist variant |
| `how` › `discrete` | inverse CDF with prefix sums and binary search; the alias method (Walker, Vose) with O(1) sampling (fig-puzzles-sampling-alias); continuous inverse CDF; changing weights with a Fenwick (sum) tree; ML uses |
| `how` › `circle` | rejection from the square vs polar with r = R sqrt(u) (fig-puzzles-sampling-circle), the radius CDF, max of two uniforms, balls and spheres in d dimensions, acceptance collapse |
| `how` › `monte-carlo` | estimating pi and an integral with error bars (fig-puzzles-sampling-mc), 1/sqrt(n), dimension-free error, variance reduction (antithetic, control variates → CUPED, importance sampling) |
| `how` › `hh-ht` | expected flips until HH (6) and HT (4) by first-step analysis; overlap; the general formula; the HH vs HT race is 50/50; Penney's game |
| `how` › `coupons` | coupon collector: n H_n, the geometric phases, n = 6 and n = 50, the spread |
| `how` › `birthday` | birthday problem: 23 people, the exp approximation, sqrt(N) for hash collisions, expected colliding pairs |
| `how` › `secretary` | secretary problem: the cutoff rule, success probability, 1/e (fig-puzzles-sampling-secretary), exact n = 100 |
| `how` › `monty` | Monty Hall: 2/3 by enumeration and Bayes, the assumptions, the ignorant host (1/2), n doors |
| `example` | a whiteboard walk-through: one random node of a linked list, then k nodes, traced by hand for n = 4 and checked by exact enumeration with fractions |
| `code` | the toolkit with tests: a chi-square helper; every sampler in plain Python and NumPy; vectorized checks; the library calls (random, NumPy Generator) |
| `practical` | RNG hygiene (Generator, seeds, SeedSequence, secrets), inclusive vs exclusive bounds, float granularity, how to test randomness, where sampling shows up in ML systems, In production box |
| `compare` | sampler comparison tables: picking k of n; weighted picks; shuffles |
| `questions` | 12 graded questions |
| `mistakes` | errors from the notes worth teaching, plus three classic ones |
| `cheatsheet`, `reading` | |

## Atoms from the notes (step 2)

Status after drafting (step 7): ✅ included (section) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id).

| # | Page | Atom | Planned section | Status |
|---|---|---|---|---|
| A01 | c004 | Rejection sampling is a Monte Carlo algorithm to sample data from a known distribution | how › rejection, rand10 || 🛠 E011 how › rejection (what it needs: a density you can evaluate, not sample), how › rand10 |
| A02 | c004 | It relies on randomness to solve a problem | how › monte-carlo, rejection || ✅ how › rejection, monte-carlo |
| A03 | c004 | Example: rand7 → rand10 | how › rand10 || ✅ how › rand10 (fig-puzzles-sampling-grid) |
| A04 | c004 | Second example, unclear on the page ("Rad1 – Rand3", read as rand1 → rand3) | how › randmn || ✅ how › randmn (unclear on the page; covered by the general recipe and the uniform-float case) |
| A05 | c004 | Speculative sampling is a kind of rejection sampling | how › rejection (box) → efficient-inference || 🔀 efficient-inference; 🛠 E012 how › rejection (Going deeper: speculative sampling, accept min(1, p/q), leftover distribution, exactness) |
| A06 | c004 | It uses a 70B model and a 1B model | how › rejection (box) || 🛠 E012 how › rejection (box: Chen et al. paired 70B Chinchilla with a 4B draft, not 1B) |
| A07 | c004 | "Read paper on it" | how › rejection (box), reading || ✅ how › rejection (box cites Chen et al. 2023 and Leviathan et al. 2023) |
| A08 | c004 | Reservoir sampling: given a very large list, randomly sample k elements | how › reservoir || ✅ how › reservoir |
| A09 | c004 | Randomize an array of size n so that all permutations are equally likely (G4G) | how › shuffle || 🛠 E010 how › shuffle (Fisher–Yates in its own section; the link to reservoir sampling via the inside-out shuffle) |
| A10 | c004 | Stream of n elements; output k elements so each is picked with probability 1/n | how › reservoir || 🛠 E009 how › reservoir-k (k/n), mistakes |
| A11 | c004 | Since we don't know n, it becomes tricky. Why? | how › reservoir || ✅ how › reservoir (why it's hard) |
| A12 | c005 | If n is known, draw a random index between 1 and n and return that element | how › reservoir || ✅ how › reservoir (known n) |
| A13 | c005 | But what if n is unknown? | how › reservoir || ✅ how › reservoir |
| A14 | c005 | Use cases: a stream of numbers; a random node of a linked list in one traversal given only the head; a random number from a very big file | how › reservoir, example || ✅ how › reservoir (the three versions), example (linked list), Q1 |
| A15 | c005 | First implementation (one item): keep `num` when `randint(i) == i`, i from 0 | how › reservoir, code || 🛠 E013 how › reservoir-one (randbelow(t) == 0; bounds warning), mistakes |
| A16 | c005 | P(a_i) = P(chosen at step i) × P(not replaced at steps i+1, ..., n) | how › reservoir || ✅ how › reservoir-one |
| A17 | c006 | P(a_i) = (1/i)(1 - 1/(i+1)) ... (1 - 1/n) = 1/n | how › reservoir || 🛠 E014 how › reservoir-one (eq-puzzles-sampling-one, telescoping shown, 1-based throughout) |
| A18 | c006 | Implementation 2: `randint == 0` works as well as `randint == i`; the favorable outcome is one value either way | how › reservoir || ✅ how › reservoir-one (any one value works) |
| A19 | c006 | Question: given an array, choose k random elements | how › reservoir || ✅ how › reservoir-k |
| A20 | c006 | k-item code: fill the reservoir with the first k items; for i from k on, j = randint(0, i), replace slot j if j < k | how › reservoir, code || 🛠 E014 how › reservoir-k (a true stream via enumerate, t counted from 1) |
| A21 | c006 | A scribbled-out passage ("Why this work? ... choose first element ... not choosing this again") | — || ✂️ illegible and struck out; its point (why it works) is the proof in how › reservoir-k |
| A22 | c007 | P(a_i) = P(selection) × P(not replaced in later steps) | how › reservoir || ✅ how › reservoir-k (two things have to happen) |
| A23 | c007 | P(selection) = k/(i+1) (0-based; a first k/(k+1) is struck out) | how › reservoir || ✅ how › reservoir-k (k/t, 1-based) |
| A24 | c007 | P(not replaced) = product of (1 - (k/(j+1))(1/k)) over later j, up to N-1, = (i+1)/N | how › reservoir || ✅ how › reservoir-k (survival factors) |
| A25 | c007 | P(a_i) = k/N | how › reservoir || ✅ how › reservoir-k (eq-puzzles-sampling-k) |
| A26 | c007 | Side working: 1 - (k/(i+1))(1/k) = i/(i+1); consecutive factors cancel (telescope) | how › reservoir || ✅ how › reservoir-k (1 - (k/t)(1/k) = (t - 1)/t) |
| A27 | c007 | Step 1, the first k positions: P(selected) = 1, P(surviving) = (1 - 1/(k+1)) ... ((n-1)/n) = k/n | how › reservoir || ✅ how › reservoir-k (items i <= k) |
| A28 | c008 | Step 2, i >= k: P(selection) = (k/i)(1/k) = 1/i | how › reservoir || 🛠 E015 how › reservoir-k (keep the two probabilities apart), mistakes |
| A29 | c008 | P(surviving) = product of (1 - (k/(i+1))(1/k)) ...; written "(1/i)(i/(i+1)) + (i+1)/(i+2) ..." | how › reservoir || 🛠 E016 mistakes (multiply, never add) |
| A30 | c008 | Proof by induction: prove the base case P(0); prove that P(k) implies P(k+1); conclude P(n) for all natural numbers | how › reservoir || ✅ how › reservoir-k (the same proof, by induction) |
| A31 | c009 | Claim: for all t >= i, Pr(x_i in R_t) = k/t, where R_t is the reservoir at time t | how › reservoir || 🛠 E017 how › reservoir-k (claim for t >= max(i, k)) |
| A32 | c009 | Base case at t = k: Pr(x_i in R_k) = 1 = k/k | how › reservoir || 🛠 E017 how › reservoir-k (base case per item), mistakes |
| A33 | c009 | Hypothesis at t; induction step from t to t + 1 | how › reservoir || ✅ how › reservoir-k |
| A34 | c009 | Pr(x_i in R_{t+1}) = Pr(x_i in R_t) × Pr(x_i not replaced at t + 1) | how › reservoir || ✅ how › reservoir-k |
| A35 | c009 | Pr(not replaced at t + 1) = 1 - Pr(replaced at t + 1) | how › reservoir || ✅ how › reservoir-k |
| A36 | c009 | Pr(x_i replaced at t+1 by x_{t+1}) = Pr(x_{t+1} in R_{t+1}) × Pr(x_{t+1} replaces x_i) | how › reservoir || ✅ how › reservoir-k |
| A37 | c010 | = (k/(t+1))(1/k) = 1/(t+1) | how › reservoir || ✅ how › reservoir-k |
| A38 | c010 | Pr(not replaced at t + 1) = t/(t+1) | how › reservoir || ✅ how › reservoir-k |
| A39 | c010 | Pr(x_i in R_{t+1}) = (k/t)(t/(t+1)) = k/(t+1) | how › reservoir || ✅ how › reservoir-k |
| A40 | c010 | Hence the algorithm is correct for all t >= i | how › reservoir || ✅ how › reservoir-k |
| A41 | r069 | Rejection sampling samples from a complex, hard-to-sample distribution using a simple known one | how › rejection || ✅ how › rejection |
| A42 | r069 | f(x) "undefined"; g(x) is a proxy for f(x) | how › rejection || 🛠 E698 how › rejection (evaluable up to a constant), mistakes |
| A43 | r069 | Monte Carlo based: it uses random numbers to solve the problem | how › rejection, monte-carlo || ✅ how › rejection |
| A44 | r069 | The video's target, printed as e^{-x^2/2}(sin^2(6 + x) + 3 cos^2(x) sin^2(4x) + 1) | how › rejection || 🛠 E699 how › rejection (eq-puzzles-sampling-target with sin^2(6x), which matches the plot; the printed sin^2(6 + x) peaks at 3.70, checked in a hidden cell) |
| A45 | r069 | Figure: the target (two peaks near 4.15 at about ±0.3) and a flat uniform proposal g(x) = 1/(b - a) on (-3, 3) | how › rejection (fig-puzzles-sampling-rejection, redrawn) || ✅ fig-puzzles-sampling-rejection (redrawn) |
| A46 | r069 | The author's marks: a box up to the peak height; the area above the curve is the rejection region; "scale it with max f(x)" | how › rejection || ✅ how › rejection (rejection region), fig-puzzles-sampling-rejection |
| A47 | r069 | f is hard to sample from; choose a simple distribution that can enclose the target, uniform here | how › rejection || ✅ how › rejection |
| A48 | r069 | Step 1: choose a distribution and scale it: x ~ U(-3, 3), scaled by C = 11 | how › rejection || 🛠 E696 how › rejection (M >= 24.9 for the uniform; 11 suits the normal; the too-low envelope tested), mistakes |
| A49 | r069 | Step 2: choose a random number in (-3, 3), e.g. -1 | how › rejection || ✅ how › rejection (step 1) |
| A50 | r069 | Figure: u ~ U(0, C g(x)); a sampled x near -0.9; u below f(x), so accepted | how › rejection (fig-puzzles-sampling-rejection) || ✅ how › rejection (the picture), fig-puzzles-sampling-rejection |
| A51 | r069 | Step 3: compute the proposal's pdf at -1 times C; a uniform gives values between 0 and C g(x) with equal probability | how › rejection || 🛠 E697 how › rejection (steps 2 and 3), mistakes |
| A52 | r069 | Step 4: check whether the computed value is below f(x) | how › rejection || 🛠 E697 how › rejection, mistakes |
| A53 | r070 | Or draw u ~ U(0, 1) and accept if u <= f(x)/(C g(x)) | how › rejection || ✅ how › rejection (step 3) |
| A54 | r070 | Vectorized sampler with a uniform or a Gaussian proposal, printing the acceptance fraction; C = 25 (uniform) and C = 11 (Gaussian) | how › rejection, code || ✅ how › rejection (own vectorized sampler, both proposals); 🛠 E702 (acceptance 23.5% and 53.8%) |
| A55 | r070 | Use case: RAND10 from RAND7 | how › rand10 || ✅ how › rand10 |
| A56 | r070 | Problem: an API gives uniform numbers "0–7"; make uniform numbers "0–10" | how › rand10 || 🛠 E701 how › rand10 (1 to 7 into 1 to 10), mistakes |
| A57 | r070 | Recipe: generate a range divisible by the target, group it into buckets, reject the rest | how › rand10, randmn || ✅ how › randmn (the three-step recipe) |
| A58 | r070 | (RAND7 - 1) * RAND7 + RAND7 = "0–49", then reject (% 10, <= 40) | how › rand10 || 🛠 E700, E701 how › rand10, mistakes |
| A59 | r070 | RAND7 → RAND14: (RAND7 - 1) * RAND7 + RAND7 <= 41, then % 14 | how › randmn || 🛠 E700, E701 how › randmn (keep 42), mistakes |
| A60 | r070 | RAND3 → RAND7: (RAND3 - 1) * RAND3 + RAND3 <= 7 | how › randmn || 🛠 E700 how › randmn (3(a - 1) + b, keep 7 of 9), mistakes |
| A61 | r071 | RAND2 → RAND7: 2^3 = 8 choices; RAND2 * 4 + RAND2 * 2 + RAND2 gives (0, 7) | how › randmn || 🛠 E703 how › randmn (that's rand8; reject one; 24/7 calls), mistakes |

## Must add (not in the notes)

From the hand-over brief, all with verified citations. All added (step 7):

- reservoir sampling: Algorithm R with its proof by induction, a simulated uniformity check, k items in one pass, weighted reservoir sampling (A-Res) [@vitter1985reservoir; Knuth TAOCP 2 §3.4.2; Efraimidis & Spirakis 2006];
- rejection sampling: rand7 → rand10 and rand2 → rand7 with the expected number of calls derived; randM → randN; continuous rejection sampling, the envelope and the acceptance rate [von Neumann 1951; Devroye 1986; Robert & Casella 2004];
- shuffling: Fisher–Yates with its proof; why the naive swap is biased, counting the permutations [Fisher & Yates 1938; Durstenfeld 1964; Knuth];
- sampling from a discrete distribution: the inverse CDF, and the alias method with O(1) sampling [Walker 1974, 1977; Vose 1991];
- fair coins: von Neumann's trick; a biased coin from a fair one [von Neumann 1951; Knuth & Yao 1976];
- the classic puzzles, each derived and checked by simulation: HH vs HT; the coupon collector and the birthday problem; a uniform point in a circle without rejection; the secretary problem and its 1/e rule; Monty Hall;
- Monte Carlo estimation (pi, integrals) with error bars, linking @sec-clt-ci.

