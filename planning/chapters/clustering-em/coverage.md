# Coverage: Clustering & mixture models: k-means, GMMs & EM (`clustering-em`)

Every item from the notes must end up resolved: ✅ included (§) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id). See CLAUDE.md, steps 2 and 7.

## Errata to resolve

- [x] **E225** (fixed: kmeans (eq-clustering-em-assign compares x^(i) with every center), mistakes) `c114` ⚠️ [medium] Assignment step written as $\arg\min_j\|\mu^{(j)}-c^{(i)}\|_2^2$. The second term (looks like $c^{(i)}$) must be the data point: $c^{(i)}=\arg\min_j\|x^{(i)}-\mu^{(j)}\|_2^2$.
- [x] **E226** (fixed: intuition, em (expectation–maximization); mistakes (names)) `c114` ⚠️ [medium] "Expected-Maximization" → **Expectation–Maximization** (EM).
- [x] **E227** (moved: distribution shift is monitoring content (→ monitoring-mlops); the correction travels with atoms A01–A04) `c114` 🕳️ Distribution shift: name the types — covariate shift ($p(x)$ changes), label/prior shift ($p(y)$), concept drift ($p(y\mid x)$). Common drift tests are chi-square for categorical features; KS, PSI and KL/JS divergence for continuous ones. Retraining *mitigates* shift; it doesn't "prevent" it.
- [x] **E228** (fixed: kmeanspp (eq-clustering-em-kmeanspp, D² sampling, table comparing D and D²), mistakes) `c115` ⚠️ [high] k-means++ samples the next centre with probability $\dfrac{D(x)^2}{\sum_x D(x)^2}$ ("$D^2$ weighting", Arthur & Vassilvitskii 2007), not $D(x)/\sum D(x)$.
- [x] **E229** (fixed: kmeans (eq-clustering-em-distortion with mu_{c(i)}; Omega_j = {i : c(i) = j}), mistakes) `c115` ⚠️ [medium] Distortion index: $J(c,\mu)=\sum_{i=1}^{n}\|x^{(i)}-\mu^{(c^{(i)})}\|^2$. Each point is measured to *its own* centroid $\mu^{(c^{(i)})}$, not a generic $\mu^{(j)}$. Also $\Omega_j=\{i : c^{(i)}=j\}$.
- [x] **E230** (fixed: kmeans-convergence (always stops, at a local optimum; rectangle example; NP-hard), mistakes, Q5) `c115` ⚠️ [medium] "doesn't guarantee to converge to local minima" likely means *global*. k-means is coordinate descent on $J$, so it is guaranteed to terminate at a local optimum / fixed point; the global optimum (NP-hard in general) is not guaranteed. Hence multiple restarts (`n_init`).
- [x] **E231** (fixed: kmeanspp (spreads the centers; first center uniform, the rest by D²), mistakes) `c115` ⚠️ [medium] "k-means++ pushes initial centroids towards the end of the data" → it **spreads** the initial centroids apart, seeding points far from existing centres with high probability. Only the first centre is chosen uniformly at random ("if have two, choose 2" is wrong: centres 2…k all come from $D^2$ sampling).
- [x] **E232** (fixed: kmeanspp (random, not farthest; farthest-first and outliers; 93% example), mistakes) `c116` ⚠️ [medium] "the pt which is farthest … would be the new cl" → k-means++ picks the next centre *at random* with probability $\propto D(x)^2$. Far points are only more likely. Deterministic farthest-point seeding is a different scheme ("maximin"), and its sensitivity to outliers is why k-means++ randomizes.
- [x] **E233** (fixed: choosing-k (elbow, silhouette, gap statistic, BIC, the use case; figure), code (BIC), Q2) `c116` 🕳️ Choosing $k$: interviewers expect the elbow method (inertia vs $k$), silhouette score, gap statistic, and BIC/AIC or held-out likelihood for GMMs, not just "domain knowledge".
- [x] **E234** (fixed: gmm (Gaussian mixture with latent labels and mixing weights), mistakes (names)) `c117` ❓ "formally known as 'Unknown Mixtures'" is not standard terminology. Say "a (Gaussian) mixture model with latent component labels", with mixing weights $\phi_j=P(z=j)$.
- [x] **E235** (fixed: gmm ("If we knew the labels": weights too; it's GDA with one covariance per class)) `c117` 🕳️ With labels known you would also estimate the mixing proportions $\phi_j=\frac1n\sum_i 1\{z^{(i)}=j\}$, not just $\mu_j,\sigma_j$. This is exactly GDA, the supervised analogue, and is what lets clusters have unequal sizes.
- [x] **E236** (fixed: gmm (sum over j = 1..K of phi_j = 1), mistakes (index)) `c118` ⚠️ [medium] $\sum_{k=1}^{j}\phi_k=1$ clashes indices: $k$ is the number of clusters. Write $\sum_{j=1}^{k}\phi_j=1$ (with $\phi_j\ge 0$).
- [x] **E237** (fixed: gmm (categorical; CS229's multinomial with one draw), mistakes (names)) `c118` ❓ "Multinomial($\phi$)" follows the CS229 notes. For a single draw it is precisely a **categorical** distribution (multinomial with one trial), as the next bullet on the page says.
- [x] **E238** (fixed: gmm (labels 1..K; "best" means maximum likelihood; label switching and K! maxima)) `c119` ❓ Labels drift between $\{0,1\}$, $\{1,2\}$, $j$ and $k$ on these pages. Use one convention, e.g. $z\in\{1,\dots,k\}$, $P(z=j)=\phi_j$. "Optimal value" here means the **maximum-likelihood** estimate of $(\phi,\mu,\sigma)$ under the marginal $p(x)=\sum_j\phi_j\,\mathcal N(x;\mu_j,\sigma_j^2)$. The solution is identifiable only up to permuting the cluster labels.
- [x] **E239** (fixed: gmm (eq-clustering-em-gaussian with the minus sign; 1-D form with mu_j, sigma_j, x^(i)), mistakes) `c120` ⚠️ [high] Gaussian density is missing the minus sign in the exponent: $\mathcal N(x^{(i)};\mu_j,\sigma_j^2)=\frac{1}{\sqrt{2\pi\sigma_j^2}}\exp\!\left(-\frac{(x^{(i)}-\mu_j)^2}{2\sigma_j^2}\right)$. Indices should be the cluster $j$ for $\mu,\sigma$ and the example $(i)$ for $x$, not $\mu_i, x_i, \sigma^i$.
- [x] **E240** (fixed: estep (numerator p(x, z = j); denominator summed over l), mistakes (index)) `c120` ❓ The numerator in the second line should be $P(z^{(i)}=j,\,x^{(i)};\phi,\mu,\sigma)$ (the specific value $j$). In the boxed formula, the summation index $k$ clashes with $k$ = number of clusters; use $l=1\dots k$.
- [x] **E241** (fixed: estep (a posterior distribution, soft guesses), hard-em (hard EM is k-means), mistakes, Q10 red flag) `c120` ❓ "Guess latent values $z_i$" → the E-step computes the **posterior distribution** over $z^{(i)}$ (soft responsibilities), not a point guess. A hard guess gives "hard EM", which for spherical equal-variance Gaussians is k-means.
- [x] **E242** (fixed: mstep (eq-clustering-em-mstep), em-gmm (derivation)) `c121` 🕳️ "estimate observed parameters" → the M-step re-estimates the **model** parameters $(\phi,\mu,\sigma)$ by maximizing the expected complete-data log-likelihood. The closed forms are missing here: $\phi_j=\frac1n\sum_i w_j^{(i)}$, $\mu_j=\frac{\sum_i w_j^{(i)}x^{(i)}}{\sum_i w_j^{(i)}}$, $\sigma_j^2=\frac{\sum_i w_j^{(i)}(x^{(i)}-\mu_j)^2}{\sum_i w_j^{(i)}}$.
- [x] **E243** (fixed: jensen (epigraph named and defined)) `c121` ❓ $G_f=\{(x,y):y\ge f(x)\}$ is the **epigraph** of $f$. The (implied) definition is "$f$ is convex iff its epigraph is a convex set". Name the term in the book.
- [x] **E244** (fixed: jensen (strictly vs strongly convex; e^x and x^4), mistakes) `c122` ⚠️ [high] "$f''(x)>0\ \forall x$ ⇒ **strongly** convex" is wrong terminology. $f''>0$ everywhere gives **strictly** convex; the CS229 notes say "strictly". Strong convexity needs $f''(x)\ge m>0$ for some constant $m$ (e.g. $e^x$ has $f''>0$ but is not strongly convex on ℝ). The converse also fails: $x^4$ is strictly convex with $f''(0)=0$. The distinction matters in EM: Jensen holds with equality iff $x$ is a.s. constant **when $f$ is strictly convex**.
- [x] **E245** (fixed: jensen (the epigraph must be convex, not the graph), mistakes) `c122` ⚠️ [medium] "convex if its **graph** is convex" → convex iff its **epigraph** $\{(x,y):y\ge f(x)\}$ is convex (c121 defines it as $G_f$). The graph itself, a curve, is convex only for affine $f$.
- [x] **E246** (fixed: jensen (finite distributions by induction, then limits; conditions)) `c122` ❓ "holds for general distributions": yes, for any distribution with finite $\mathbb E[x]$ and $\mathbb E[f(x)]$. The two-point case extends by induction to finite mixtures, then by limits. It needs $f$ convex on the support of $x$.
- [x] **E247** (fixed: em (eq-clustering-em-latent-loglik)) `c123` ⚠️ [medium] Latent-variable likelihood is mis-written. It should be $\log P(x^{(i)};\theta)=\log\sum_{z^{(i)}}P(x^{(i)},z^{(i)};\theta)$ (for a GMM, $\sum_{j=1}^{k}$ over cluster values), so $\ell(\theta)=\sum_{i=1}^n\log\sum_{z^{(i)}}P(x^{(i)},z^{(i)};\theta)$. As written, the LHS lacks the log, uses "," for ";", and the sum's upper limit is "$z$".
- [x] **E248** (fixed: em (the bound should be concave or easy to maximize), mistakes) `c123` ⚠️ [medium] "Pick $L_t$ to be a **convex** … fn" / "good convex fn" → for a maximization the surrogate should be **concave** (or otherwise easy to maximize), as the arcs in the figure are. For GMMs the M-step has a closed form. This contradicts the page's own first line.
- [x] **E249** (fixed: em (log L is maximized; the loss is -log L), mistakes) `c123` ⚠️ [medium] "$\ell(\theta)$ — loss fn" → $\ell$ is the log-likelihood (an objective to maximize); the loss would be $-\ell(\theta)$.
- [x] **E250** (fixed: em (eq-clustering-em-monotone; stationary point, not the global maximum)) `c123` 🕳️ State the payoff of the two conditions: $\ell(\theta^{(t+1)})\ge L_t(\theta^{(t+1)})\ge L_t(\theta^{(t)})=\ell(\theta^{(t)})$, so EM increases the likelihood monotonically. It converges to a stationary point, not necessarily the global max.
- [x] **E251** (fixed: em (concave arches in fig-clustering-em-bounds), mistakes) `c124` ⚠️ [medium] "surrogate **convex** fn" / "these are good **convex** curves" → the arcs drawn (and needed for maximization) are **concave** lower bounds. Same slip as c123.
- [x] **E252** (fixed: em (log L is easy to evaluate; it's hard to maximize)) `c124` ❓ "we don't know $\ell(\theta)$" → $\ell(\theta)$ can be evaluated. What makes it hard is maximizing it: the log of a sum over $z$ couples the parameters, and $\ell$ is non-concave and multimodal.
- [x] **E253** (fixed: em (a Q_i per observation; Q > 0 where p > 0)) `c124` ❓ Written for one example. The full objective is $\ell(\theta)=\sum_{i=1}^n\log\sum_{z^{(i)}}P(x^{(i)},z^{(i)};\theta)$, with a separate $Q_i$ per example (the author notes this on c126). Also $Q(z)>0$ is needed wherever $P(x^{(i)},z;\theta)>0$, so the ratio is defined.
- [x] **E254** (fixed: em (the ratio itself is constant in z; the log version is equivalent after relabeling)) `c125` ❓ The boxed condition puts the constant on the log, $\log\frac{P}{Q}=c$, while the text sets the ratio itself $=c$. These are equivalent only after relabelling the constant ($\log c$). State it as $\frac{P(x^{(i)},z;\theta)}{Q(z)}=c$ for all $z$. That implies $Q(z)\propto P(x^{(i)},z;\theta)$, so $Q(z)=P(z\mid x^{(i)};\theta)$ (derived on c126).
- [x] **E255** (fixed: jensen (the concave version is the same theorem applied to -f), mistakes) `c125` ❓ "opp. of Jensen inequality" → it is Jensen's inequality itself, applied to a **concave** $f$ ($f(\mathbb E X)\ge\mathbb E f(X)$). Equality holds when the argument is constant with probability 1, which needs $\log$ to be *strictly* concave (see c122).
- [x] **E256** (fixed: em (evidence lower bound), mistakes (names)) `c126` ⚠️ [medium] "Evidence **Based** Lower Bound" → the standard name is **Evidence Lower BOund**: a lower bound on the log evidence $\log p(x;\theta)$.
- [x] **E257** (fixed: em (tight iff ratio constant, so Q ∝ p; normalizing gives the posterior and c = p(x))) `c126` ⚠️ [medium] The reasoning "Q should nullify the effect of P(x,z)" is muddled; the clean argument is: Jensen is tight iff $p(x,z;\theta)/Q(z) = c$ is constant in $z$ ⇒ $Q(z) \propto p(x,z;\theta)$; the constraint $\sum_z Q(z) = 1$ then forces $Q(z) = p(x,z;\theta)/\sum_{z'}p(x,z';\theta) = p(z\mid x;\theta)$ and $c = p(x;\theta)$.
- [x] **E258** (fixed: em (posterior at theta^(t); KL derivation box: the gap away from theta^(t))) `c126` ⚠️ [medium] The equality $\ell(\theta^{(t)}) = \sum_i \mathrm{ELBO}(x^{(i)},Q^{(i)};\theta^{(t)})$ needs $Q^{(i)}(z) = p(z\mid x^{(i)};\theta^{(t)})$ — the posterior at the *same* iterate. The page writes the posterior with a bare $\theta$, which hides why the bound touches $\ell$ only at $\theta^{(t)}$ (elsewhere the gap is $\sum_i \mathrm{KL}\big(Q^{(i)}\,\|\,p(z\mid x^{(i)};\theta)\big) \ge 0$).
- [x] **E259** (fixed: em (eq-clustering-em-estep uses theta^(t); Q held fixed in the M-step), mistakes) `c127` ⚠️ [medium] E-step should use the current iterate: $Q^{(i)}(z^{(i)}) = p(z^{(i)}\mid x^{(i)};\theta^{(t)})$, and $L_t(\theta) = \sum_i \mathrm{ELBO}(x^{(i)},Q^{(i)};\theta)$ keeps those $Q^{(i)}$ fixed while maximizing over $\theta$. With a bare $\theta$ the E-step reads as if it depended on the variable being optimized.
- [x] **E260** (fixed: estep, em-gmm (sum over l = 1..K), mistakes (index)) `c127` ⚠️ [medium] Index clash in the denominator: $\sum_{z=1}^{j}P(x^{(i)}\mid z^{(i)}=j)P(z^{(i)}=j)$ uses $j$ as both the target cluster and the summation variable/upper limit. Correct: $w_j^{(i)} = \dfrac{\phi_j\,\mathcal N(x^{(i)};\mu_j,\Sigma_j)}{\sum_{l=1}^{k}\phi_l\,\mathcal N(x^{(i)};\mu_l,\Sigma_l)}$ ($k$ = number of components); the numerator also needs $z^{(i)}=j$.
- [x] **E261** (fixed: em ("Does EM converge, and to what?": values converge, stationary point, tolerance, unbounded GMM likelihood), mistakes, Q12) `c127` ⚠️ [medium] "Why does it terminate? Yes" → monotonicity plus a bounded likelihood gives *convergence of the likelihood values*, not finite termination; in practice EM stops when the improvement drops below a tolerance. It converges to a stationary point (usually a local max, possibly a saddle) — hence the "drawback"/restarts. For GMMs the likelihood is even unbounded if a component collapses onto a single point ($\sigma_j\to 0$), so variance floors/regularization are used.
- [x] **E262** (fixed: gmm (eq-clustering-em-gaussian), em-gmm (bound with (2 pi)^{d/2}), mistakes) `c128` ⚠️ [medium] Gaussian normalizer $\frac{1}{2\pi|\Sigma_j|^{1/2}}$ is right only for $d=2$; in general it is $\frac{1}{(2\pi)^{d/2}|\Sigma_j|^{1/2}}$ ($\frac{1}{\sqrt{2\pi}\,\sigma_j}$ in 1-D). It is a constant, so the $\mu_j,\phi_j$ updates are unaffected.
- [x] **E263** (fixed: em-gmm (sums over j = 1..K), mistakes (index)) `c128` ⚠️ [medium] Same index clash as c127: inner sum written $\sum_{z=1}^{j}$; should be $\sum_{j=1}^{k}$ over components.
- [x] **E264** (fixed: em-gmm (derivation box: Sigma_j update; why beta = -n), mstep) `c128` 🕳️ The $\Sigma_j$ update is missing: $\Sigma_j = \dfrac{\sum_i w_j^{(i)}(x^{(i)}-\mu_j)(x^{(i)}-\mu_j)^T}{\sum_i w_j^{(i)}}$. Also worth stating the final $\phi_j = \frac1n\sum_i w_j^{(i)}$ and why $-\lambda = n$ (sum the stationarity condition over $j$, using $\sum_j\phi_j = 1$ and $\sum_j w_j^{(i)} = 1$).

## Outline (step 3)

The notes run: (applied-ML aside on distribution shift) → k-means (setup, steps, distortion, convergence, initialization, k-means++, choosing k) → mixture of Gaussians (photon example, soft assignment, 1-D picture, latent labels, generative model, the 0.7/0.3 example) → EM for GMMs (E-step by Bayes' rule, M-step by MLE) → detour on convexity and Jensen's inequality → general EM (lower bounds, $Q$, ELBO, tightness, monotonicity) → EM for GMMs derived (E-step, M-step for $\mu_j$ and $\phi_j$). The chapter keeps that order. It splits k-means into the algorithm, its convergence, k-means++ and choosing $K$; states the GMM's E- and M-steps with intuition before the general derivation (as CS229 does); and closes the loop with the full GMM M-step derivation, including the missing $\boldsymbol\Sigma_j$ update. The distribution-shift aside (c114) belongs to monitoring and moves there.

Notation: $K$ clusters (book notation; the notes and CS229 write $k$), cluster index $j$ with $l$ as the summation index, $c^{(i)}$ for hard assignments, $\boldsymbol\mu_j$ for centroids, $\phi_j$ for mixing weights, $w_j^{(i)}$ for responsibilities, $\log L(\boldsymbol\theta)$ for the log-likelihood (the notes' $\ell(\theta)$, as in `linear-models`), and $B_t(\boldsymbol\theta)$ for EM's lower bound (the notes' $L_t$, renamed because $L$ is the likelihood in this book).

| Section | Content |
|---|---|
| header | why interviewers ask, objectives, prerequisites |
| `short` | the 60-second answer |
| `intuition` | supervised vs unsupervised (stronger assumptions, weaker guarantees); T-shirt sizes as prototypes; hard vs soft assignment; star and quasar photons; figure of k-means steps |
| `how` › `kmeans` | setup ($n$ points, $K$, $c^{(i)}$, $\boldsymbol\mu_j$); the two steps; pseudocode; why the update is the mean; the distortion $J$ (inertia); Voronoi cells and straight boundaries |
| `how` › `kmeans-convergence` | coordinate descent; $J$ never increases; finite partitions, so it terminates; local optimum only (rectangle example); NP-hardness and running time (box); restarts |
| `how` › `kmeanspp` | random init and farthest-point init; $D^2$ sampling; the 6-point odds (uniform vs $D$ vs $D^2$); the $O(\log K)$ guarantee; scikit-learn's greedy version and `n_init` |
| `how` › `choosing-k` | $J$ always falls with $K$; elbow; silhouette (formula); gap statistic; BIC for GMMs; domain knowledge and over-clustering (tip); figure |
| `how` › `kmeans-limits` | spherical, similar-size clusters; scaling; outliers; non-convex shapes; hard assignments; k-medoids, k-medians, spherical k-means (box) |
| `how` › `gmm` | photon example; generative story (categorical $z$, Gaussian $\mathbf{x} \mid z$); one-hot $z$; the notes' 0.7/0.3 example (figure); mixture density; known labels = GDA; the log of a sum; label switching; unbounded likelihood |
| `how` › `estep` | responsibilities by Bayes' rule; numbers from the 0.7/0.3 example (x = 1.5, 2, boundary 1.78); responsibility curve (figure); equal variances give a sigmoid |
| `how` › `mstep` | soft counts; $\phi_j$, $\boldsymbol\mu_j$, $\boldsymbol\Sigma_j$ as weighted GDA formulas; the algorithm; k-means initialization; figure of EM iterations with ellipses and log-likelihood |
| `how` › `jensen` | convex sets; convex functions, epigraph, chords; second-derivative test; strict vs strong convexity; concave; Jensen's inequality with the two-point proof and the equality condition (figure) |
| `how` › `em` | latent-variable likelihood (log of a sum); minorize-maximize picture (figure from a real model); the two conditions and the monotonicity proof; building the bound with $Q$ and Jensen; the ELBO; tightness, $Q$ = posterior, $c = p(\mathbf{x})$; gap = KL; E-step and M-step; coordinate ascent; convergence (stationary point, tolerance, restarts); choosing the latent variable |
| `how` › `em-gmm` | the general recipe applied to GMMs; derivation box: $\boldsymbol\mu_j$, $\phi_j$ (Lagrangian, $\lambda = -n$), $\boldsymbol\Sigma_j$ |
| `how` › `hard-em` | k-means as hard EM and as the small-variance limit of a GMM |
| `how` › `other-methods` | hierarchical (agglomerative) clustering, linkages, dendrogram (figure); DBSCAN (core, border, noise; eps and min_samples); HDBSCAN in a line; moons figure |
| `how` › `evaluation` | internal (inertia, silhouette, Davies–Bouldin, Calinski–Harabasz, BIC); external (ARI, AMI, purity); label permutation; stability |
| `example` | k-means by hand on six points ($J$: 85, 23.5, 9.5, 4); one EM iteration by hand on five points; both checked in code |
| `code` | k-means from scratch with k-means++ vs `KMeans`; EM for GMMs from scratch with log-sum-exp vs `GaussianMixture`; BIC to choose $K$ |
| `practical` | scaling; complexity; mini-batch k-means; high dimensions; GMM covariance types and `reg_covar`; uses (segmentation, vector quantization, IVF indexes, `ClusterCentroids`, anomaly detection, features); In production (FAISS IVF/PQ) |
| `compare` | k-means vs GMM vs agglomerative vs DBSCAN/HDBSCAN |
| `questions` | 12 graded questions |
| `mistakes` | errors from the notes worth teaching |
| `cheatsheet`, `reading` | |

## Atoms from the notes (step 2)

Status after drafting (step 7): ✅ included (section) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id).

| # | Page | Atom | Planned section | Status |
|---|---|---|---|---|
| A01 | c114 | Distribution shift: monitor relevant features, distributions and performance metrics over time | → monitoring-mlops | 🔀 → monitoring-mlops (with E227: name covariate shift, label shift and concept drift; chi-square, KS, PSI tests) |
| A02 | c114 | Detect significant shift with statistical tests such as chi-square | → monitoring-mlops | 🔀 → monitoring-mlops (E227) |
| A03 | c114 | Adapt: periodically update the model by incremental or full retraining | → monitoring-mlops | 🔀 → monitoring-mlops (E227) |
| A04 | c114 | "Prevent": CI/CD that retrains automatically whenever shift is detected | → monitoring-mlops | 🔀 → monitoring-mlops (E227: retraining mitigates shift, it doesn't prevent it) |
| A05 | c114 | Unsupervised learning: k-means, mixture of Gaussians, "Expected-Maximization" | short, intuition | 🛠 E226 short, intuition, em (expectation–maximization); mistakes (names) |
| A06 | c114 | Unsupervised learning has to allow stronger assumptions, hence weaker guarantees | intuition | ✅ intuition ("stronger assumptions, weaker guarantees") |
| A07 | c114 | Figure: 2-D points in two circled groups, $x^{(1)}$ and $x^{(3)}$ labeled | intuition (figure) | ✅ intuition (fig-clustering-em-steps, redrawn on three groups) |
| A08 | c114 | Given $k = 2$ and $x^{(1)}, \dots, x^{(n)} \in \mathbb{R}^d$; find an assignment of points to clusters | how › kmeans | ✅ how › kmeans (setup) |
| A09 | c114 | Hard assignment $c^{(i)} = j$: point $i$ goes to cluster $j$, $i = 1..n$, $j = 1..k$ | how › kmeans | ✅ how › kmeans (hard assignment) |
| A10 | c114 | Step 1: randomly initialize the cluster points $\mu^{(1)}, \mu^{(2)}$ | how › kmeans | ✅ how › kmeans (pseudocode), kmeanspp (random points) |
| A11 | c114 | Step 2: assign each point to the closest center, $c^{(i)} = \arg\min_j \lVert\mu^{(j)} - c^{(i)}\rVert^2$ | how › kmeans | 🛠 E225 how › kmeans (eq-clustering-em-assign), mistakes |
| A12 | c115 | Step 3: new centers from the previous assignment, $\mu^{(j)} = \frac{1}{\lvert\Omega_j\rvert}\sum_{i \in \Omega_j} x^{(i)}$, $\Omega_j = \{i \in c^{(i)} = j\}$ | how › kmeans | 🛠 E229 how › kmeans (eq-clustering-em-update, Ω_j = {i : c(i) = j}) |
| A13 | c115 | $\lvert\Omega_j\rvert$ is the "L1 norm (count)" | how › kmeans | ✂️ cut, the "ℓ1 norm" wording only: n_j = \|Ω_j\| is kept as "the size of the set, which counts the points" (how › kmeans); the test reader found the norm aside a distraction |
| A14 | c115 | Hence the name k-means | how › kmeans | ✅ how › kmeans (the centers are means; MacQueen named it) |
| A15 | c115 | Repeat steps 2 and 3; iterate until no assignment changes | how › kmeans | ✅ how › kmeans (pseudocode: until no assignment changes) |
| A16 | c115 | Does it terminate? Yes: the distortion $J(c, \mu) = \sum_i \lVert x^{(i)} - \mu^{(j)}\rVert^2$ decreases monotonically | how › kmeans-convergence | 🛠 E229 how › kmeans (eq-clustering-em-distortion, own center), kmeans-convergence (the proof), mistakes |
| A17 | c115 | Global minimizer? No; "most unsupervised algorithms don't guarantee to converge to local minima" | how › kmeans-convergence | 🛠 E230 how › kmeans-convergence (local optimum; rectangle example; NP-hard), mistakes, Q5 |
| A18 | c115 | How do you initialize? Initialization is very important | how › kmeanspp | ✅ how › kmeanspp |
| A19 | c115 | k-means++ is the default in scikit-learn | how › kmeanspp | ✅ how › kmeanspp (default init; n_init="auto"; greedy variant, checked in the scikit-learn 1.9.1 source) |
| A20 | c115 | k-means++ "pushes the initial centroids towards the end of the data" | how › kmeanspp | 🛠 E231 how › kmeanspp (spreads the centers), mistakes |
| A21 | c115 | k-means++ step 1: a random data point as the first centroid ("if have two, choose 2") | how › kmeanspp | 🛠 E231 how › kmeanspp (only the first center is uniform), mistakes |
| A22 | c115 | Step 2: for each point, its distance $D(x)$ to the nearest centroid | how › kmeanspp | ✅ how › kmeanspp (step 2) |
| A23 | c115 | Step 3: next centroid chosen with probability $D(x)/\sum D(x)$ | how › kmeanspp | 🛠 E228 how › kmeanspp (eq-clustering-em-kmeanspp; D vs D² table), mistakes |
| A24 | c116 | "The point which is farthest would be the new cluster" | how › kmeanspp | 🛠 E232 how › kmeanspp (random: far points only more likely; farthest-first picks outliers), mistakes |
| A25 | c116 | Step 4: repeat 2 and 3 until $k$ centroids are chosen | how › kmeanspp | ✅ how › kmeanspp (step 4) |
| A26 | c116 | How to choose $k$? No right answer: use domain knowledge | how › choosing-k | 🛠 E233 how › choosing-k (elbow, silhouette, gap, BIC, the use case; fig-clustering-em-choose-k), code (BIC), Q2 |
| A27 | c116 | Over-clustering is better than under-clustering, since you can merge clusters later after looking at them | how › choosing-k (tip) | ✅ how › choosing-k (Interview tip, with its limits) |
| A28 | c116 | Mixture of Gaussians example: photons from celestial objects; classify each source as a star or a quasar | how › gmm | ✅ how › gmm (star and quasar photons) |
| A29 | c116 | Quasar photons are spread out; a star's are very concentrated | how › gmm | ✅ how › gmm |
| A30 | c116 | Figure: spread-out blue marks and a tight red cluster of photon hits | how › gmm (figure) | ✅ how › gmm (fig-clustering-em-star-quasar, redrawn from simulated photons) |
| A31 | c116 | Do: assign each photon to a source by soft assignment, $P(z^{(i)} = j)$ | how › gmm | ✅ how › gmm (soft assignment), estep |
| A32 | c116 | Challenges: many sources (here $k = 2$ is known); sources differ in intensity and shape | how › gmm | ✅ how › gmm (shapes and brightness differ; K = 2) |
| A33 | c116 | Assumptions: each source well modeled by a Gaussian $(\mu_j, \sigma_j)$; clusters needn't have equal numbers of points | how › gmm | ✅ how › gmm (one Gaussian per source; weights allow unequal sizes) |
| A34 | c117 | One source may produce 10% of the photons and the other 90%; shapes still Gaussian | how › gmm | ✅ how › gmm ("90% of the photons"; mixing weights) |
| A35 | c117 | "Formally known as 'Unknown Mixtures'" | how › gmm | 🛠 E234 how › gmm (mixture model with latent labels, mixing weights), mistakes (names) |
| A36 | c117 | A GMM gives the probability that each point belongs to each cluster: more information | how › gmm | ✅ how › gmm, estep (a probability for every cluster) |
| A37 | c117 | 1-D "actual model" figure: two overlapping bumps $\mu^{(1)}, \mu^{(2)}$ above the data points | how › gmm (figure) | ✅ how › gmm (fig-clustering-em-mixture-1d, left) |
| A38 | c117 | Imagine a model underneath the data that generates it | how › gmm | ✅ how › gmm (the two-step machine) |
| A39 | c117 | What we observe: only the points (figure) | how › gmm (figure) | ✅ how › gmm (fig-clustering-em-mixture-1d, middle) |
| A40 | c117 | If we knew the labels, compute $\mu^{(1)}, \mu^{(2)}, \sigma^{(1)}, \sigma^{(2)}$ and be done | how › gmm | 🛠 E235 how › gmm ("If we knew the labels": φ too; it's GDA) |
| A41 | c117 | But the labels are unknown: the information is latent | how › gmm | ✅ how › gmm (latent) |
| A42 | c118 | Given $x^{(1)}, \dots, x^{(n)} \in \mathbb{R}$ and $k$; find $P(z^{(i)} = j)$, the soft assignment | how › gmm | ✅ how › gmm (the notes' slip y^(n) for x^(n) silently fixed) |
| A43 | c118 | $z^{(i)}$ is a random variable, not the point itself | how › gmm | ✅ how › gmm (z is a random variable, not a data point) |
| A44 | c118 | GMM: $P(x^{(i)}, z^{(i)}) = P(x^{(i)} \mid z^{(i)})\,P(z^{(i)})$ | how › gmm | ✅ how › gmm (joint density) |
| A45 | c118 | $z^{(i)}$ drawn from a multinomial with parameter $\phi = (\phi_1, \dots, \phi_k)$, $\sum_{k=1}^{j}\phi_k = 1$ | how › gmm | 🛠 E236, E237 how › gmm (Σ_j φ_j = 1; categorical = multinomial with one draw) |
| A46 | c118 | $\phi_k$: probability that a random point belongs to cluster $k$; $z^{(i)}$ says which cluster $x^{(i)}$ belongs to | how › gmm | ✅ how › gmm |
| A47 | c118 | Boxed: $P(z^{(i)} = k) = \phi_k$, $\sum \phi_k = 1$ | how › gmm | 🛠 E236 how › gmm (P(z = j) = φ_j) |
| A48 | c118 | First sample $z^{(i)}$ from the categorical distribution, then $x^{(i)}$ from the matching Gaussian | how › gmm | ✅ how › gmm (two-step machine) |
| A49 | c118 | One-hot $z_i = [0, 0, 1, 0, \dots]$ means cluster 3; exactly one component is 1 | how › gmm | ✅ how › gmm (one-hot label) |
| A50 | c119 | $x^{(i)} \mid z^{(i)} = j \sim \mathcal{N}(\mu_j, \sigma_j^2)$ | how › gmm | ✅ how › gmm (N(μ_j, Σ_j); σ_j² in one dimension) |
| A51 | c119 | Parameters to estimate: $\phi, \mu_j, \sigma_j$ | how › gmm | ✅ how › gmm (θ = weights, means, covariances) |
| A52 | c119 | Assumed process: draw $z^{(i)}$ with probabilities $\phi$, then sample from the chosen Gaussian | how › gmm | ✅ how › gmm |
| A53 | c119 | Under this model, can we recover the parameters? | how › gmm | ✅ how › gmm ("Without the labels") |
| A54 | c119 | Model assumptions: clusters of varying size (hence $\phi$), Gaussian clusters | how › gmm | ✅ how › gmm (weights → sizes, covariances → shapes) |
| A55 | c119 | $z^{(i)}$ is called latent because we don't observe it | how › gmm | ✅ how › gmm |
| A56 | c119 | Example: $\phi = (0.7, 0.3)$, $\mu = (1, 2)$, $\sigma^2 = (0.33, 0.33)$, with a figure of the two bells | how › gmm (figure), estep | ✅ how › gmm (fig-clustering-em-mixture-1d; p(2) = 0.315), estep (w at 1.5 and 2; boundary 1.78; fig-clustering-em-responsibility) |
| A57 | c119 | Sampling: pick between $\{0, 1\}$ with probabilities 0.7 and 0.3, sample from the picked bell, repeat | how › gmm | 🛠 E238 how › gmm (labels 1 and 2; biased coin) |
| A58 | c119 | Infinitely many parameter settings could have generated the data; find the "optimal" values from the observed data | how › gmm | 🛠 E238 how › gmm ("best" = maximum likelihood; label switching, K! maxima) |
| A59 | c120 | EM applies whenever there's a latent variable and we decompose the probability this way | how › em | ✅ how › em (any latent-variable model; HMMs, factor analysis) |
| A60 | c120 | E-step: "guess latent values $z_i$"; M-step: update the parameters | how › estep, mstep | 🛠 E241 how › estep (a distribution, not a guess), hard-em, mistakes |
| A61 | c120 | E-step: given the data and current parameters, compute $w_j^{(i)} = P(z^{(i)} = j \mid x^{(i)}; \phi, \mu, \sigma)$ | how › estep | ✅ how › estep (eq-clustering-em-responsibility) |
| A62 | c120 | Intuition: a point close to a cluster's center gets a high probability; uses the weights, centers and variances | how › estep | ✅ how › estep (numerator: common cluster, nearby point) |
| A63 | c120 | $w_j^{(i)} = P(z^{(i)}, x^{(i)}; \phi, \mu, \sigma)/P(x^{(i)})$ | how › estep | 🛠 E240 how › estep (numerator is p(x, z = j)) |
| A64 | c120 | Boxed Bayes' rule: $w_j^{(i)} = \frac{P(x \mid z = j)P(z = j)}{\sum_{k=1}^{K} P(x \mid z = k)P(z = k)}$ | how › estep | 🛠 E240 how › estep (sum over l), mistakes (index) |
| A65 | c120 | First term is the normal density $\frac{1}{\sqrt{2\pi\sigma_i^2}}\exp\left(\frac{(\mu_i - x_i)^2}{2(\sigma^i)^2}\right)$; second term is $\phi_j$ | how › estep | 🛠 E239 how › gmm (eq-clustering-em-gaussian with the minus sign; 1-D form), mistakes |
| A66 | c121 | M-step: given $w_j^{(i)}$, "estimate observed parameters" by MLE | how › mstep | 🛠 E242 how › mstep (eq-clustering-em-mstep, closed forms), em-gmm (derivation) |
| A67 | c121 | EM is a general framework for latent-variable models | how › em | ✅ how › em |
| A68 | c121 | Choosing the latent variable is an art; it should have the "decoupling property" | how › em | ✅ how › em ("Choosing the latent variable": knowing z should split the problem) |
| A69 | c121 | Detour: convexity and Jensen's inequality | how › jensen | ✅ how › jensen |
| A70 | c121 | A set is convex if the segment between any two of its points stays inside; figure: disk (convex) vs bean (not convex) | how › jensen | ✅ how › jensen, Going deeper box (disk vs bean, in words) |
| A71 | c121 | Math form: $\lambda a + (1 - \lambda)b \in \Omega$ for all $\lambda \in [0, 1]$, $a, b \in \Omega$ | how › jensen | ✅ how › jensen, Going deeper box |
| A72 | c121 | For functions: $G_f = \{(x, y) : y \geq f(x)\}$ | how › jensen | 🛠 E243 how › jensen, Going deeper box (epigraph named and defined) |
| A73 | c121 | Figure: $x^2$ with its chord above; $x^2(x - 1)^2$ with $f(z)$ above the chord (not convex) | how › jensen (figure) | ✅ how › jensen (fig-clustering-em-jensen, left and middle) |
| A74 | c122 | A function is convex if its graph (set) is convex | how › jensen | 🛠 E245 how › jensen, Going deeper box (epigraph, not graph), mistakes |
| A75 | c122 | $\lambda(a, f(a)) + (1 - \lambda)(b, f(b)) \in \Omega$; $z = \lambda a + (1 - \lambda)b$ | how › jensen | ✅ how › jensen |
| A76 | c122 | Boxed: $\lambda f(a) + (1 - \lambda)f(b) \geq f(z)$: every chord lies above the function | how › jensen | ✅ how › jensen (eq-clustering-em-chord) |
| A77 | c122 | Twice differentiable with $f''(x) \geq 0$ for all $x$ implies convex | how › jensen | ✅ how › jensen (second-derivative test) |
| A78 | c122 | $f''(x) > 0$ for all $x$: "strongly convex" | how › jensen | 🛠 E244 how › jensen, Going deeper box (strictly vs strongly; e^x, x^4), mistakes |
| A79 | c122 | Jensen's inequality, boxed: $\mathbb{E}[f(x)] \geq f(\mathbb{E}[x])$ for convex $f$ | how › jensen | ✅ how › jensen (eq-clustering-em-jensen) |
| A80 | c122 | Why: two-point variable ($a$ with probability $\lambda$, $b$ otherwise) turns the chord inequality into Jensen | how › jensen | ✅ how › jensen (two-point proof) |
| A81 | c122 | It also holds for general distributions | how › jensen | 🛠 E246 how › jensen (induction, then limits; conditions) |
| A82 | c123 | We need concave functions, since we maximize likelihoods | how › jensen | ✅ how › jensen (concave functions are the ones to maximize) |
| A83 | c123 | Boxed: $g$ is concave if $-g$ is convex | how › jensen | ✅ how › jensen |
| A84 | c123 | General MLE: $\ell(\theta) = \sum_i \log P(x^{(i)}; \theta)$ | how › em | ✅ how › em (log L(θ); the notes' ℓ(θ), renamed as in linear-models) |
| A85 | c123 | With latent variables: $P(x^{(i)}, \theta) = \log\sum_{j=1}^{z} P(x, z; \theta)$ | how › em | 🛠 E247 how › em (eq-clustering-em-latent-loglik) |
| A86 | c123 | It's not a nice concave or convex function; EM settles for a local, iterative solution | how › em | ✅ how › em (neither concave nor convex; local solution) |
| A87 | c123 | Figure: $\ell(\theta)$ ("loss fn") with lower bounds $L_t, L_{t+1}$ touching it at $\theta^{(t)}, \theta^{(t+1)}, \dots$ | how › em (figure) | 🛠 E249 how › em (fig-clustering-em-bounds, redrawn from a real one-parameter mixture; log L isn't a loss), mistakes |
| A88 | c123 | Two conditions on $L_t$: a lower bound, and tight at $\theta^{(t)}$ | how › em | 🛠 E250 how › em (properties 1 and 2; eq-clustering-em-monotone) |
| A89 | c123 | Algorithm: initial guess; build $L_t$, "a convex / easy to optimize function"; maximize it; set $\theta^{(t+1)}$ | how › em | 🛠 E248 how › em (property 3: concave, easy to maximize), mistakes |
| A90 | c124 | Lower-bound property $L_t(\theta) \leq \ell(\theta)$ for all $\theta$; tight property $L_t(\theta^{(t)}) = \ell(\theta^{(t)})$ | how › em | ✅ how › em (as B_t; L_t renamed because L is the likelihood) |
| A91 | c124 | Hope: $L_t$ is easier to maximize than $\ell$ | how › em | ✅ how › em |
| A92 | c124 | Rough algorithm: E-step, given $\theta^{(t)}$ find $L_t$; M-step, $\theta^{(t+1)} = \arg\max_\theta L_t(\theta)$ | how › em | ✅ how › em |
| A93 | c124 | Side note: "we don't know $\ell(\theta)$", it's hard to optimize, so a surrogate "convex" function is used | how › em | 🛠 E251, E252 how › em (easy to evaluate, hard to maximize; concave arches), mistakes |
| A94 | c124 | Figure: many small arcs climbing to a peak ("achieved optimum, so we stop"; "local maxima found") | how › em (figure) | ✅ how › em (fig-clustering-em-bounds: the arches climb to a local maximum) |
| A95 | c124 | $\ell(\theta) = \log\sum_z P(x^{(i)}, z; \theta) = \log\sum_z Q(z)\frac{P(x^{(i)}, z; \theta)}{Q(z)}$ | how › em | 🛠 E253 how › em (one Q_i per observation; Q > 0 where p > 0) |
| A96 | c124 | $Q(z)$ is a probability distribution over $z$: $\sum_z Q(z) = 1$, $Q(z) \geq 0$ | how › em | ✅ how › em |
| A97 | c125 | Rewrite as $\log \mathbb{E}_{z \sim Q}\left[\frac{P(x^{(i)}, z; \theta)}{Q(z)}\right]$ | how › em | ✅ how › em |
| A98 | c125 | Jensen: $\mathbb{E}[f(x)] \geq f(\mathbb{E}[x])$; log is concave ("sorry, concave") | how › em | ✅ how › em, jensen |
| A99 | c125 | $\log\mathbb{E}_Q[P/Q] \geq \mathbb{E}_Q[\log(P/Q)]$, "opposite of Jensen's inequality" because log is concave | how › em | 🛠 E255 how › jensen (the same theorem applied to -f), mistakes |
| A100 | c125 | Notice how the log went inside | how › em | ✅ how › em ("the log has moved inside the sum") |
| A101 | c125 | A family of lower bounds, one for every valid $Q$; written $\sum_z Q(z)\log\frac{P(x^{(i)}, z; \theta)}{Q(z)}$ | how › em | ✅ how › em (eq-clustering-em-elbo; a family of bounds) |
| A102 | c125 | How do we make it tight? Pick a specific $Q$ | how › em | ✅ how › em |
| A103 | c125 | If the ratio is a constant $c$, equality holds; with $c = 2$, $\log\mathbb{E}(2) = \mathbb{E}\log 2 = \log 2$ | how › em | ✅ how › em (ratio 2), jensen (X always 2) |
| A104 | c125 | Boxed: $\log\left(\frac{P(x, z; \theta)}{Q(z)}\right) = c$ | how › em | 🛠 E254 how › em (the ratio is constant in z) |
| A105 | c126 | $Q$ "should nullify the effect of $P(x, z)$" so the ratio doesn't depend on $z$ | how › em | 🛠 E257 how › em (Q ∝ p, then normalize) |
| A106 | c126 | Boxed: $Q(z) = P(z \mid x^{(i)}; \theta)$, because $P(x, z; \theta) = P(z \mid x; \theta)\,P(x; \theta)$ | how › em | ✅ how › em (Q = posterior) |
| A107 | c126 | Boxed: $c = P(x^{(i)}; \theta)$ | how › em | ✅ how › em (c = p(x; θ); numeric check at x = 2) |
| A108 | c126 | $Q$ depends on $x^{(i)}$, so each point has its own $Q^{(i)}$ | how › em | ✅ how › em (one Q_i per observation) |
| A109 | c126 | "Evidence Based Lower Bound": $\mathrm{ELBO}(x, Q; \theta) = \sum_z Q(z)\log\frac{P(x, z; \theta)}{Q(z)}$ | how › em | 🛠 E256 how › em (evidence lower bound), mistakes (names) |
| A110 | c126 | The ELBO is one of the $L_t$ curves in the intuition figure | how › em | ✅ how › em (B_t is the sum of ELBOs: the figure's arches) |
| A111 | c126 | Boxed: $\ell(\theta) \geq \sum_i \mathrm{ELBO}(x^{(i)}, Q^{(i)}; \theta)$ for any $Q^{(i)}$ "satisfying" | how › em | ✅ how › em (conditions on Q stated) |
| A112 | c126 | Boxed: $\ell(\theta^{(t)}) = \sum_i \mathrm{ELBO}(x^{(i)}, Q^{(i)}; \theta^{(t)})$, the tight constraint | how › em | 🛠 E258 how › em (posterior at θ^(t); KL derivation box) |
| A113 | c127 | Wrap-up E-step: $Q^{i}(z) = P(z^{(i)} \mid x^{(i)}; \theta)$ for $i = 1..n$ | how › em | 🛠 E259 how › em (eq-clustering-em-estep with θ^(t)), mistakes |
| A114 | c127 | M-step: $\theta^{(t+1)} = \arg\max_\theta L_t(\theta)$ with $L_t(\theta) = \sum_i \mathrm{ELBO}(x^{(i)}, Q^{i}; \theta)$ | how › em | ✅ how › em (eq-clustering-em-mstep-general) |
| A115 | c127 | At each step a new bound $L_{t+1}$ is built | how › em | ✅ how › em |
| A116 | c127 | Why does it terminate? "Yes": $\ell(\theta^{(t+1)}) \geq \ell(\theta^{(t)})$, a monotonically increasing sequence | how › em | 🛠 E261 how › em ("Does EM converge, and to what?"), mistakes |
| A117 | c127 | "Drawback": it can't go downhill, only up | how › em | ✅ how › em (it can't go downhill, so it can't escape a local maximum) |
| A118 | c127 | Is it globally optimal? No | how › em | ✅ how › em, Q10 |
| A119 | c127 | In summary, EM was derived as MLE | how › em | ✅ how › em ("EM is maximum likelihood for models with latent variables") |
| A120 | c127 | EM for GMM: $P(x, z) = P(x \mid z)P(z)$; $z \sim$ multinomial($\phi$), $\sum\phi = 1$, $\phi \geq 0$; $x \mid z \sim \mathcal{N}(\mu_j, \sigma_j^2)$ | how › em-gmm | ✅ how › gmm, em-gmm |
| A121 | c127 | $\sigma^2$ for 1-D data, a covariance matrix otherwise | how › em-gmm | ✅ how › gmm (Σ is σ² in one dimension) |
| A122 | c127 | E-step $Q^{i}(z) = P(z^{(i)} = j \mid x^{(i)}; \theta)$ by Bayes' rule, with the sum "over all clusters" ($\sum_{z=1}^{j}$) | how › em-gmm | 🛠 E260 how › estep, em-gmm (sum over l = 1..K), mistakes (index) |
| A123 | c127 | $\theta$ = $\phi$, $\mu$, $\Sigma$ (or $\sigma$) | how › em-gmm | ✅ how › em-gmm |
| A124 | c127 | Figure: two overlapping bells and a point between them: how likely is it to be in $z = 1$ vs $z = 2$? | how › estep (figure) | ✅ how › estep (fig-clustering-em-responsibility) |
| A125 | c128 | M-step: maximize $L_t = \sum_i f_i(\theta)$ over $\mu, \phi, \Sigma$, with $f_i$ written with $\sum_{z=1}^{j}$ | how › em-gmm | 🛠 E263 how › em-gmm (sums over j = 1..K), mistakes (index) |
| A126 | c128 | $f_i(\theta) = \sum_j w_j^{(i)}\log\frac{\frac{1}{2\pi\lvert\Sigma_j\rvert^{1/2}}\exp\{\cdot\}\,\phi_j}{w_j^{(i)}}$ | how › em-gmm | 🛠 E262 how › em-gmm ((2π)^{d/2}; the bound written out), mistakes |
| A127 | c128 | Set $\nabla_{\mu_j}\sum_i f_i(\theta) = 0$: $\mu_j = \sum_i w_j^{(i)}x^{(i)}/\sum_i w_j^{(i)}$ | how › em-gmm | ✅ how › em-gmm (derivation box: means) |
| A128 | c128 | $\phi_j$ by a Lagrange multiplier: $\phi_j = -\frac{1}{\lambda}\sum_i w_j^{(i)}$, with $\lambda = -n$ | how › em-gmm | ✅ how › em-gmm (derivation box: weights; multiplier β = -n, β as in CS229 because λ is Jensen's weight here) |
| A129 | c128 | (Missing) the $\Sigma_j$ update | how › em-gmm | 🛠 E264 how › em-gmm (derivation box: covariances), mstep |

## Must add (not in the notes)

- [x] DBSCAN and hierarchical clustering (optional in the plan): added at moderate depth in how › other-methods, with two figures (dendrogram; moons), code and a comparison table.
- [x] Choosing $K$ beyond domain knowledge (E233): elbow, silhouette, gap statistic, BIC (how › choosing-k, code).
- [x] Evaluating a clustering: silhouette, Davies–Bouldin, Calinski–Harabasz, BIC; Rand index, ARI and AMI; stability (how › evaluation).
- [x] The KL form of the bound's gap (derivation box); EM as coordinate ascent (how › em); k-means as hard EM and the small-variance limit (how › hard-em).
- [x] Label switching and the unbounded GMM likelihood (how › gmm; practical; Q12).
- [x] Practical uses that other chapters point here for: `ClusterCentroids` (@sec-metrics-imbalance), IVF and product quantization (@sec-vector-search), in practical and its In production box.
