# Batch summaries (one per transcription batch)

Collected from the end of each transcript file. The **Pages needing a human look** items are
the ones only the author can resolve (ambiguous handwriting); everything else was checked against the images.

## classical · c001-c025

- **Topic flow:**
  - c001–c003 — Bayes' theorem: librarian-vs-farmer example (3Blue1Brown / Kahneman–Tversky numbers), formula with total-probability denominator, prior/posterior, disease-test example (sensitivity, specificity).
  - c004 — Rejection sampling (Monte Carlo, rand7→rand10, speculative sampling for LLM decoding as "a kind of rejection sampling").
  - c004–c010 — Reservoir sampling: problem statement and use cases (stream, linked list, big file), k = 1 algorithm with telescoping 1/n proof, k-item Algorithm R code, k/n argument (c007–c008), proof by induction (c009–c010).
  - c011–c015 — Probability distributions: IID, z-score, proportion vs probability, discrete PMF with mean/SD, Bernoulli, binomial, Poisson, negative binomial, continuous PDF, normal distribution.
  - c016–c019 — Sampling theory: standard normal, sampling distribution, sampling vs non-sampling error, general inference process, assumptions (random sampling, stability over time / IID), CLT, standard error, estimation vs testing.
  - c020–c024 — Estimation of a mean: why the t-distribution (σ unknown), t-statistic and degrees of freedom, confidence interval around X̄ and its interpretation, α / confidence level, Python (NumPy/SciPy) CI code.
  - c025 — Hypothesis testing: H₀/Hₐ, reject vs fail to reject, α/β/power as a TP/FP/TN/FN table, decision-cutoff picture.
- **Boundaries:** starts cleanly (c001 is the "Bayes' Theorem" title page). Ends mid-topic: hypothesis testing continues on c026 (sample size vs Type I/II errors, "never accept H₀", p-value). Despite the "Classical ML" folder name, c001–c025 are probability/statistics groundwork plus two interview-style sampling algorithms; no ML models yet.
- **Most important errors found**
  - c001–c002: 4/24 is labelled P(farmer | description) and H is "Steve is a farmer", but 4/24 and P(H) = 1/21, P(E|H) = 0.4 are the **librarian** numbers (P(farmer | desc) = 20/24).
  - c004 / c008: reservoir sampling must keep each item with probability **k/n** (c004 says 1/n), and c008's "P(selection) = (k/i)(1/k) = 1/i" should be k/i; c008 also adds factors that should multiply.
  - c018 / c019 / c021: the law of large numbers is presented as the CLT, the exact normal result for normal X is called a "corollary of CLT", "σ known" is listed as a CLT assumption, and c021 writes $\bar X \to N(\bar X, \sigma/\sqrt n)$ (it should be centred on μ).
  - c023: "90 % chance that the interval we have got contains μ" is the classic confidence-interval misinterpretation; each tail is labelled α instead of α/2, and "μ is known" should read "unknown".
  - c013 / c015: a PMF is called a PDF, and a density is called "a probability" (f can exceed 1).
  - c025: the decision cutoff is labelled 5 while the example is H₀: μ ≤ 5 (5 is μ₀, not the critical value).
- **Pages needing a human look (low legibility, ambiguous math)**
  - c004 — blue-ink lines ("Rand 1 — Rand 3"?, "list of arr()"?).
  - c006 — scribbled-out "why this works" passage.
  - c007 — side working with looping arrows; "P(T) = k/n" label unclear.
  - c022 — partly illegible margin note ("X̄ – is t distribution … normal as well").
  - c003 — specificity digit (0.95 assumed from the 0.05 used later).
  - c023 — the insertion caret before "known" (assumed to mean "unknown").
  - c012 — "μ = 2.2" placeholder (the first digit is written over another).

## classical · c026-c050

- **Topic flow:**
  - c026–c027 — Type I/II error trade-offs → p-value definition and one-tailed test (one-sample t set-up)
  - c028 — normality checks (histogram, Q-Q, Shapiro–Wilk) → chi-square goodness-of-fit
  - c029 — GOF worked example + table of which test to use (variable types)
  - c030 — chi-square test of independence (two-way table)
  - c031–c037 — F-distribution → one-way ANOVA (intuition, SS partition, F, test template, worked table, normality via pooled residuals, Levene's test) → multiple comparisons and Tukey's HSD
  - c038–c041 — linear regression via OLS: process model, residuals, why squared errors, ANOVA within regression, overall F-test, R², r, slope t-test and CI
  - c042–c047 — regression assumptions and diagnostics: t² = F, normal iid errors, standardized residuals, residual plots, heteroskedasticity, partial-residual/added-variable plots (Prestige data), Breusch–Pagan/White, VIF
  - c048 — using the model: CI for the mean vs prediction interval
  - c049–c050 — collinearity consequences and remedies (pairwise corr., VIF, ridge/lasso, "SHAP?") → model selection (simplicity, R² caveat)
- **Boundaries:** Starts mid-topic. c025 ends with the α/β error figure and "inference from above distribution ★", which is picked up by the ★ bullets on c026. Ends mid-sentence on c050 ("…we want to also estimate"), which c051 finishes ("random noise accurately") before going on to explained/unexplained variation as k grows.
- **Most important errors found:**
  1. c034: the between-groups df in the ANOVA table is written as K (should be K−1), and the worked example's $MS_{Residual}$ = 14,000 should be 281,000/12 ≈ 23,417. The F = 3.16 and p = 0.08 shown match the corrected value.
  2. c041: $R^2 = MS_{reg}/MS_{total}$ → $SS_{reg}/SS_{total}$. c040: F written as $SS_{reg}/SS_{err}$ → $MS_{reg}/MS_{err}$.
  3. c029: the chi-square GOF example uses dollar amounts instead of counts, and the observed values sum to 115 while the expected values sum to 100.
  4. c027/c026: the p-value is read as the probability of accepting $H_0$, and "larger n reduces both Type I and Type II error" (α is fixed by choice).
  5. c045–c046: the "partial residual plot" built on these pages is actually an added-variable (partial regression) plot. The step explanations are attached to the wrong steps (the author marked "swap"), and the Y/X direction is reversed.
  6. c049–c050: collinearity "doesn't affect anything else" needs qualifying, and SHAP is listed (with a "?") as a collinearity remedy, which it is not.
- **Pages needing a human look:**
  - c029 (last observed count read as 15, possibly 16; χ² cells left blank)
  - c030 ("P-value: α ≤ accept error" line unclear)
  - c039 (summation limits written i=…k, 1; subscript of $s^2$ unclear)
  - c046 (meaning of the red "swap" annotation, and X-labels over the formula)
  - c050 (item number "(5)")
  - Legibility is otherwise good (3–5) across the batch. Faint mirror text bleeds through on most pages and was ignored.

## classical · c051-c075

- **Topic flow:**
  - c051–c052 — multiple-regression model selection (cont. from c050): limits of R², tightest fit ($s_\varepsilon$), "kiss of death", adjusted R², p-value elimination, residual checks
  - c052–c053 — correlation ≠ causation: spurious correlation, hidden factor (confounder), temporal order / Granger, reverse causation
  - c053–c055 — non-linear regression: log transform (Moore's law), polynomial regression and the test of the quadratic term
  - c055–c058 — categorical predictors: dummy variables, interpreting coefficients, choosing the base case (car type / HP / price example), model-selection table
  - c058–c061 — interaction terms: continuous × dummy (profit/hours/industry; car type × HP), interval × interval, reading the R `HP:Type.F2` coefficient
  - c062–c065 — **CS229 starts** (c062 header): least squares, the noise assumptions, Gaussian likelihood, log-likelihood ⇒ least squares
  - c066–c067 — logistic regression: sigmoid, Bernoulli likelihood, log-likelihood, gradient
  - c067–c070 — exponential family: general form, the three properties of the log-partition function, Bernoulli and Gaussian worked into the form, convexity
  - c071–c074 — GLMs: design choices / three assumptions, catalogue of response distributions with links (Gaussian, binomial, Poisson, Gamma, inverse Gaussian, negative binomial, multinomial), GLM pipeline and update rule, terminology (model / natural / canonical parameters, response vs link), logistic and linear regression as GLMs
  - c075 — multi-class softmax: one-hot targets, decision-region sketch, worked inference example
- **Boundaries:** Starts mid-sentence: c050 ends "…we want to also estimate" and c051 opens "…random noise accurately". Ends mid-topic: the softmax formula and cross-entropy training follow on c076. Internal switch of source at c061→c062 (applied regression course → CS229).
- **Most important errors found:**
  1. c056–c057: the claim that the choice of base case changes which car types are significant (and the "same-sign" rule) is wrong. Re-basing only reparametrizes the model; the two regression outputs on c056 cannot both be right (the F1 coefficient in the base-F2 fit must be −15200 with the same p-value as F2 in the base-F1 fit). Also c058: $k = 4$ implies a fifth car type missing from the c056 tables.
  2. c063–c065: the Gaussian pdf is written without the minus sign in the exponent (twice). The log-likelihood has $+\tfrac12\log(2\pi\sigma^2)$ (should be $-\tfrac n2\log$), and "max ℓ = min ½Σ" equates optimal values rather than argmax/argmin.
  3. c068 / c070: "second derivative of $A(\eta)$ gives std. deviation" (it gives the variance); "$n\pi$ is the Bernoulli mean"; the Gaussian base measure is missing the /2; and the author's red correction "concave → convex" is backwards for the log-likelihood, which is concave in $\eta$.
  4. c066 / c074: the GD step is written as "$\partial J/\partial\theta_j = \theta_j - \alpha\,\partial J/\partial\theta_j$" with $J$ never defined. "$g$ = canonical response fn (Link fn)" and "sigmoid = link fn" confuse the response function with the link ($g^{-1}$).
  5. c051: $s_\varepsilon = \sqrt{MSE}/(n-(k+1))$ → $\sqrt{SSE/(n-(k+1))} = \sqrt{MSE}$; c058: "adding a variable increases unexplained variance" (SSE never increases; $s^2$ can).
  6. c072 / c075 / c067: Gamma "$\sigma \propto \mu^2$" and inverse Gaussian "$\sigma \propto \mu^3$" are variance relations ($\sigma^2$). The softmax example has $e^{-0.1} \approx 0.1$ and wrong probabilities (should be ≈ 0.41/0.18/0.20/0.21). "A universal equation for any (discrete) pdf" overstates the exponential family.
- **Pages needing a human look:**
  - c056 (overwritten digits in both regression-output tables)
  - c058 ($s$ / $R^2$ / p-value digits in the model-selection table; one word illegible)
  - c051 (axis label of the margin figure)
  - c053 (first line "Coincidence → [Anything?]")
  - c059 (Service-line intercept subscript)
  - c060 (overwritten dummy labels in the interaction terms)
  - c064 (garbled margin reasoning; "we can/can't estimate σ")
  - c075 (first probability 0.42; cluster labels "car"/"bus")
  - Legibility is otherwise 3–4 throughout; faint mirror-image bleed-through on most pages was ignored.

## classical · c076-c100

- **Topic flow:**
  - c076: softmax regression training: one-hot target vs predicted distribution, log-likelihood = −cross-entropy (tail of the multi-class / GLM section)
  - c077–c078: generative vs discriminative models; Bayes' rule and the evidence term P(x), with a numeric example
  - c079–c082: GDA set-up (x continuous, y Bernoulli, x|y Gaussian) on c079, then a detour (bottom of c079 to top of c082) on the covariance matrix, correlation, the multivariate Gaussian pdf and isotropic Σ; back to GDA (μ0, μ1, shared Σ) at the end of c082
  - c083–c085: GDA maximum likelihood: i.i.d. likelihood, closed-form φ, μ0, μ1, Σ
  - c086–c088: GDA prediction, decision boundary, posterior is logistic, θ = Σ⁻¹(μ1 − μ0), θ0
  - c089: GDA vs logistic regression comparison table
  - c090–c093: Naive Bayes for spam (binary bag-of-words / Bernoulli event model): assumption, parameters, likelihood, MLEs, prediction and the unseen-word 0/0 problem
  - c094: Laplace smoothing (coin example, smoothed φ_{j|y=1})
  - c095–c100: kernel methods: feature maps, p blow-up (1+d+d²+d³), kernel trick (θ = Σβᵢφ(xᵢ) by induction), β update via inner products, the polynomial kernel in O(d), kernelized GD algorithm and its cost
- **Boundaries:** starts mid-topic (c076 continues the softmax / multi-class GLM material from c075). Ends mid-topic: c101 continues kernel methods (test-time prediction Σβᵢ K(xⁱ, x), valid kernels, kernel-trick summary).
- **Most important errors found**
  - c080 ⚠️ high: correlation range written 0 ≤ corr ≤ 1 → −1 ≤ ρ ≤ 1.
  - c080–c081 ⚠️ high: covariance-matrix recipe sums outer products with no 1/(n−1) (or 1/n); worked mean "(1+2+3)/3 = 2.25" (it's the column mean, 2.25 = (1+2+2+4)/4) mixes up sample and feature indices; ⊙ used for the outer product; one sample's outer product called "the covariance matrix of x₁".
  - c085 ⚠️ high: GDA shared-Σ "MLE" uses 1/(n−1) → 1/n (the unbiased pooled version would be 1/(n−2)).
  - c094 ⚠️ high: Laplace-smoothed coin estimate (0 heads in 3) given as 1/4 → (0+1)/(3+2) = 1/5.
  - c079/c077 ⚠️ medium: GDA written as x|y ~ N(μ, Σ) with one mean, and named "Gaussian *Discriminative* Analysis" (should be Discriminant; it's generative). c077 also defines discriminative models as exponential-family GLMs yet lists SVMs and neural nets as examples.
  - c087 ⚠️ medium: sigmoid written 1/(1+exp(−θᵀx + θ0)) (sign of θ0) and μ1, μ2 instead of μ0, μ1.
  - Also medium: c090 says the naive assumption is "in many cases true" and mis-states the NB-vs-GDA independence contrast; c092 drops the log in the NB log-likelihood; c089 over-generalizes "GDA is more expensive"; c096 calls a 5-element list ℝ⁶ (the constant 1 is missing) and calls the feature map a "kernel"; c095 says linear regression "won't work" for the cubic data.
- **Pages needing a human look (low legibility, ambiguous math)**
  - c079: tiny covariance sketches; the minus signs in example (2)'s coordinates are faint.
  - c081: overwritten outer-product matrix and the Var/cov annotations.
  - c089: small handwriting in the comparison table.
  - c093: dense overlapping red arrows (which term each "can be zero" note points to).
  - c096: overwritten superscript in "xⁱ ∈ ℝ^?" (n vs 4).
  - c076: prediction bar-chart tick ("0.56"?) and axis label.
  - c100: partly scribbled red note ("using kernel tricks of course").

## classical · c101-c125

- **Topic flow:**
  - c101–c103: kernel methods. Kernelized prediction $\sum_i\beta_iK(x^{(i)},x)$, kernel trick, polynomial and Gaussian kernels, validity (PSD kernel matrix), why kernels are used less.
  - c104–c105: neural nets intro. Non-linear models, MSE, GD → SGD → mini-batch SGD loop, a single ReLU neuron.
  - c106–c108: generalization. Test loss vs training loss, generalization gap, over/underfitting, bias–variance decomposition and trade-off curve, practical diagnostics (model selection, tuning, CV, learning curves).
  - c109–c110 (top): limits of bias–variance. Model-wise and sample-wise double descent, explanations, regularization and implicit regularization.
  - c110–c113: regularization ("L-11"). Complexity measures, $J+\lambda R$, L2/L0/L1, lasso vs ridge, implicit regularization of GD (min-norm interpolant, $n\ll d$), why the test set can't be reused, train/val/test split.
  - c114 (top): Applied ML advice, distribution shift (monitor/detect/adapt/CI-CD).
  - c114–c116: unsupervised learning. k-means (assign/update, distortion, termination, local optima), k-means++ initialization, choosing $k$.
  - c116–c120: mixture of Gaussians. Quasar/star photon example, soft assignment, 1-D picture, generative model ($z\sim$ Multinomial($\phi$), $x\mid z\sim\mathcal N$), E-step responsibilities via Bayes.
  - c121: M-step (MLE, no formulas); start of general EM; convexity detour.
  - c121–c123: convex sets and functions, chord condition, $f''\ge0$, Jensen's inequality, concavity.
  - c123–c125: general EM derivation. Lower-bound/tightness picture, $Q(z)$ trick, Jensen with concave log gives a family of lower bounds (ELBO), tightness when $P(x,z;\theta)/Q(z)$ is constant.
- **Boundaries:** the batch starts mid-topic: c101 continues the kernelized GD/β-update from c100. It ends mid-derivation: c125 stops at "ratio = constant". c126 solves $c=P(x^{(i)};\theta)$, $Q(z)=P(z\mid x^{(i)};\theta)$ and names the ELBO.
- **Most important errors found:**
  1. c115–c116: k-means++ written as sampling with probability $D(x)/\sum D(x)$, "the farthest point becomes the new centre". Correct is random sampling $\propto D(x)^2$. Also "pushes centroids towards the end of the data", and the k-means objective uses $\mu^{(j)}$ instead of $\mu^{(c^{(i)})}$.
  2. c120: the Gaussian likelihood in the E-step lacks the minus sign in the exponent ($\exp(+(\mu-x)^2/2\sigma^2)$) and mixes indices $i$/$j$.
  3. c106–c107: $L(\theta)=\text{Bias}^2+\text{Variance}$ drops the irreducible noise $\sigma^2$. $\bar f$ is defined as the average "over all samples" instead of over training sets.
  4. c122: "$f''>0$ ⇒ strongly convex" should be *strictly* convex. "Convex iff graph is convex" should say *epigraph*.
  5. c112 / c109: ridge written with an unsquared $\|\theta\|_2$. The "norm" $\|w\|=\sum_{i=1}^n w_i^2$ is the squared norm, summed over $n$ instead of $d$. The double-descent peak explanation conflates the $n\approx d$ and $d>n$ regimes.
  6. c123–c124: the EM surrogate $L_t$ is called "convex" (it must be a concave lower bound for maximization). The latent log-likelihood $\log\sum_z P(x,z;\theta)$ is garbled.
  - Also: c111 calls ℓ1 a "differentiable" surrogate. c113 says deep nets don't memorize noise. c114 has the assignment step $\arg\min_j\|\mu^{(j)}-c^{(i)}\|$ instead of $x^{(i)}$. c105 says "smaller batch = better results". c102–c103 treat the kernel map as "linear transformation", state only the necessary PSD condition, and muddle the kernel cost argument.
- **Pages needing a human look:**
  - c104: subscripts in the made-up non-linear example $h_\theta(x)$.
  - c123: dense EM lower-bound figure, the garbled latent-likelihood line, and the initial-guess superscript ((t) vs (0)).
  - c103: the $p=2$ feature-map vector entries and the mark after it ("e.g."?).
  - c114: the cluster-point label $x^{(3)}$ (minor).
  - c118: $y^{(n)}$ written for $x^{(n)}$ (slip).
  - Otherwise legibility is good throughout (blue/red pen, little bleed-through).

## classical · c126-c149

- **Topic flow:**
  - c126–c128: end of the general EM derivation and EM for GMMs. Tightness gives $Q^{(i)}(z) = p(z\mid x^{(i)};\theta)$ and $c = p(x^{(i)};\theta)$; the ELBO is named. Recap covers the E/M steps, monotone likelihood and local optima. GMM E-step responsibilities via Bayes; M-step $\mu_j$ and $\phi_j$ (Lagrange multiplier, $\lambda = -n$). No $\Sigma_j$ update.
  - c129–c131 (top): factor-analysis motivation. With $n \ll d$ the single-Gaussian MLE covariance is singular. Covers matrix rank with a row-reduction example, rank ≤ $n-1$ after centring, inverse via adjugate, det = 0, and the determinant as an area-scaling factor.
  - c131 (bottom)–c134: linear-algebra detour in the style of 3Blue1Brown's *Essence of Linear Algebra*. Change of basis $A^{-1}MA$; eigenvectors as invariant spans; $A\vec v = \lambda\vec v$; $\det(A-\lambda I) = 0$; examples $\begin{bmatrix}3&1\\0&2\end{bmatrix}$ and $\begin{bmatrix}2&2\\1&3\end{bmatrix}$; eigenbasis and diagonalization.
  - c135–c139: back to factor analysis. Det = product of eigenvalues; Gaussian MLE objective; restricted covariances $\sigma^2 I$ and diagonal, with their MLEs; the FA model $x = \mu + \Lambda z + \varepsilon$; a generative example; marginal and conditional Gaussians; the joint $(z,x)$ covariance $\begin{bmatrix}I&\Lambda^T\\\Lambda&\Lambda\Lambda^T+\Phi\end{bmatrix}$. EM for FA is only outlined.
  - c140–c147: PCA.
    - c140–c141: taxonomy table (GMM / k-means / FA / PCA), centring and scaling, projection coefficients $\alpha = u^Tx$.
    - c142–c144: two equivalent objectives (maximize projected variance, minimize residual); spectral theorem; $\max_{\|x\|=1}x^TAx = \lambda_1$; the top eigenvector of the covariance.
    - c145–c147: choosing $k$ by explained variance; "PCA by Andrew Ng" (perpendicular distances vs spread); Lagrangian ⇒ $\Sigma u = \lambda u$; top-$k$ projection $y = U_k^Tx$ and reconstruction; "PCA in nutshell".
  - c148–c149: PCA as an eigen-problem and the projection step, with a kernel-PCA aside. SVD: $A = U\Sigma V^T$ vs eigendecomposition; $V$ and $U$ as eigenvectors of $A^TA$ and $AA^T$; $\lambda = s^2$. Ends with NumPy PCA via `np.linalg.svd`.
- **Boundaries:**
  - The batch starts mid-derivation: c126 solves the tightness condition left open at the end of c125.
  - It ends on the last page of the notebook (c149, PCA-via-SVD snippet), so no thread carries past it.
  - Threads left unfinished inside the batch: the GMM $\Sigma_j$ update (c128), the FA E/M-step formulas (c139), and evaluating $P^{-1}AP$ (c134).
- **Where x001 (IMG_2068) fits:** it is not a separate page. It is a **second photo of c146** (same strokes, strike-outs and red notes), so it sits between c145 and c147. The faint "(1×d)(d×1)" visible above the covariance bracket in both c146 and x001 is mirror-image bleed-through of c147's red dimension note. c147 is the back of the same sheet: c146 has the spiral on the left and c147 on the right, and the positions match when mirrored. It is not a note on that page.
- **Most important errors found:**
  1. **Multivariate Gaussian density.** c130 and c131 drop the $-\tfrac12$ in the exponent, and every occurrence (c128, c130, c131, c135, c136) uses $\frac{1}{2\pi|\Sigma|^{1/2}}$ instead of $\frac{1}{(2\pi)^{d/2}|\Sigma|^{1/2}}$.
  2. **Eigenvalue vs eigenvector (c135).** It says "det = product of eigen*vectors*", "roots of the characteristic polynomial are eigen*vectors*" and "a singular matrix has a zero eigen*vector*". All three should say eigen*values*.
  3. **Eigen-equation algebra (c133).** $(A-\lambda I)\vec v = 0$ is written $\vec v\cdot(A-\lambda I) = 0$ and called a "dot product". The $\begin{bmatrix}2&2\\1&3\end{bmatrix}$ example gives only λ = 1; λ = 4 is missing.
  4. **PCA covariance step (c146, and x001).** It writes $u^T\big(\frac1m\sum_i x^{(i)T}u\big)u$ (a scalar) where it should be $u^T\big(\frac1m\sum_i x^{(i)}x^{(i)T}\big)u$. The data must also be centred.
  5. **SVD/PCA (c148–c149).**
     - "Singular **Vector** Decomposition" should be Singular **Value** Decomposition.
     - Singular values are used as eigenvalues; correct is $\lambda = s^2/n$.
     - "Kernel trick instead of the covariance": that is kernel PCA, a different method.
     - The code comment says "columns of Vt / rows of V". The principal components are the *rows* of `Vt`; the code itself is right.
     - $V(\Sigma\Sigma^T)V^T$ should be $V(\Sigma^T\Sigma)V^T$.
  6. **Factor analysis model (c137/c139).** $x \sim \mathcal N(\mu+\Lambda z, \Phi)$ is presented as the model, but that is $x\mid z$. The marginal $x \sim \mathcal N(\mu, \Lambda\Lambda^T+\Psi)$, the full-rank covariance that is the whole point for $n \ll d$, is never stated. The E/M steps are not derived, and Φ is used for CS229's Ψ.
  - Also:
    - c127–c128: the E-step uses θ instead of $\theta^{(t)}$; index clash $\sum_{z=1}^{j}$; "Why does it terminate? Yes" should be "converges".
    - c126: "Evidence **Based** Lower Bound" should be Evidence Lower Bound.
    - c130: "Σ = n×d" should be d×d; "rank **is** min(rows, cols)" should be "at most"; cofactor sign $(-1)^{m\cdot n}$ should be $(-1)^{m+n}$.
    - c129: the row-reduction result $[I_4\,|\,0]$ cannot be reached by row operations.
    - c136: the factor $n$ is dropped on $d\log\sigma^2$, and the derivative is written $-z^{2}C$.
    - c141: $\|x\|$ should be $\|x\|^2$, and $\delta_{ij} = 0$ is written for all $i,j$.
    - c142: "symmetric ⇒ *diagonal* elements mirror" should say off-diagonal.
    - c143: "direction of largest eigen*value*" should be eigen*vector*.
    - c145: projections that are spread apart have *less* overlap, not "higher overlap".
- **Pages needing a human look:**
  - c129: entry (4,4) of the rank example reads 3, possibly −3. With 3 the rank is 4, as the page claims; with −3 it is 3.
  - c144 (legibility 3): cramped red dimension notes on the reconstruction line, and the switch from $d$ to $D$ mid-page.
  - c148 (legibility 3): one margin word after "SVD on $X^T$" ([unclear: simply]); the threshold digits "0.9" are uncertain; the struck-through text in the Σ line.
  - c135: whether the first Gaussian exponent carries a minus sign (a tiny ½ is squeezed in).
  - c137: subscript of the last diagonal entry of Σ (n vs d).
  - c139: "[unclear: prior was] $P(z)$" after the E-step.
  - c126: the margin notes refer to the "intuition curves" figure on c124; check that the cross-reference reads correctly in the book.
  - Otherwise legibility is good (4/5): blue/red pen, with bleed-through on most pages that is easy to ignore.

## deep · d001-d026

- **Topic flow:**
  - d001–d002: regularization & overfitting, and an overview of the ways to improve generalization (data, architecture, normalization, training loop, regularization)
  - d003–d004: more data via learning curves; data augmentation with torchvision transforms (train vs. test transforms)
  - d004–d005: early stopping (train/val/test roles; "double descent" remark)
  - d005–d006: L2 regularization / weight decay (penalty, geometry, Frobenius norm, update rule, PyTorch code)
  - d006–d010: dropout (Bernoulli masks, test-time scaling, co-adaptation and ensemble views, geometric mean, inverted dropout, `nn.Dropout`, `train()`/`eval()`, when to use it)
  - d011: input normalization (z-score), which motivates BatchNorm
  - d012–d014: BatchNorm (normalize + scale/shift, `bias=False`, `BatchNorm1d`, running statistics, why it works, pre- vs. post-activation, small-batch instability)
  - d015: aside on why batch sizes are powers of 2
  - d015–d020: weight initialization (vanishing sigmoid gradients, older schemes, Xavier/Glorot, He, what not to do, normal vs. uniform variants, custom init in PyTorch, BN vs. init)
  - d021–d023: optimization: mini-batch SGD noise, learning-rate size, learning-rate decay (exponential / step / inverse), LR schedulers in PyTorch
  - d024: saving and loading model / optimizer / scheduler state
  - d025: SGD with momentum
  - d026: adaptive learning rates via per-weight local gains
- **Boundaries:** the batch starts at the notebook's first page (title "Deep Learning"), at the beginning of a topic. It ends mid-topic: the adaptive-learning-rate section on d026 continues on d027 with RMSProp and then Adam. The pages follow the order of Sebastian Raschka's STAT 453 (SS 2021) lectures L10–L12 almost exactly, but no page names the course.
- **Most important errors found**
  - Initialization variances (d017, d019, d020): "sample $W\sim N(0,0.01)$, then multiply by $\sqrt{1/\text{fan\_in}}$" makes the variance 100× too small; the draw must have unit variance. The Glorot-normal variant is missing its factor of 2, $\sqrt{2/(\text{fan\_in}+\text{fan\_out})}$. `normal_(0, 0.01)` takes a std, while d017 treats 0.01 as the variance.
  - BatchNorm running average (d014): the formula, which weights the old value, is paired with PyTorch's `momentum = 0.1`, which weights the new batch. Read literally, the running mean is ≈ the last batch.
  - Dropout (d009): "$2^h$ models, $h$ = number of hidden layers" → $h$ = number of droppable units. d008 also says the *weights* are larger at test time; it is the expected input to the next layer.
  - Code bugs: d003 builds the test set with `train=True`. d006: `name == "weight"` never matches, the factor 2 is in the loss, and `loss_fn(y, ŷ)` has its arguments swapped. `optimizer.step()` is missing on d006 and d023. d023: `ExponentialLR(gamma=0.1)` stepped every epoch collapses the LR, and `torch.exp` is called on a Python float.
  - Dated or overstated practice claims: L2 / weight decay "not that common" and dropout "most common now" (d001, d006); early stopping dropped "because of double descent" (d005); "256/512 mini-batches work better" (d021, which also contradicts d014's 32/64); "GPU core counts are powers of 2" (d015); SGD momentum "0.9–0.999" (d025).
  - Conceptual slips: BN normalizes the current layer's net inputs, not the "previous layer's activations" (d012), and it normalizes activations, not "the weights" (d020). "decay the weight" should be "decay the learning rate" (d022). The model's and the optimizer's `state_dict` contents are merged (d024). "increase the gradients" should be "increase the gain" (d026).
- **Pages needing a human look** (legibility is 4–5 throughout; these are single words or marks)
  - d003: two words in the learning-curve notes ("[simpler] model tends to overfit", "decreased with [samples]")
  - d007: the tiny 0/1 mask marks above the Bernoulli example
  - d011: two small red notes ("[fewer] epochs", "[two] extra parameters")
  - d016: "(which is [generally] not used)"
  - d018: the multiplier in the large-weights example, `np.random.randn(shape)` "202" (maybe ×20)
  - d021: "[trap/drop] in local minima"

## deep · d027-d052

- **Topic flow:**
  - d027–d028: optimizers. RMSProp (moving average of squared gradients), Adam (momentum rewritten as an EMA plus the RMSProp term), PyTorch `SGD(momentum=0.9)` / `Adam` setup, schedulers, the tip "SGD generalizes better than Adam".
  - d029–d039: CNNs.
    - d029: Siamese networks, sparse connectivity, parameter sharing, kernels and feature maps.
    - d030: output-size formula, parameter count, (non-)invariance, pooling.
    - d031: cross-correlation vs convolution; backprop with shared weights.
    - d032: list of architectures, RGB convolution, multi-label sigmoid head, self-supervised Siamese faces.
    - d033: padding, valid vs same convolution, spatial dropout.
    - d034–d035: BatchNorm2d, VGG-16 (sizes, blocks, PyTorch skeleton, `AdaptiveAvgPool2d`).
    - d035–d036: ResNet and skip connections (identity argument, add before ReLU, projection shortcut).
    - d037–d038: strided conv instead of max-pool, global average pooling, conv layer as an FC head.
    - d038–d039: transfer learning and fine-tuning torchvision VGG16.
  - d040–d049: RNNs.
    - d040–d041: unrolled RNN and the taxonomy of sequence tasks.
    - d041–d042: BPTT equations; vanishing/exploding gradients and fixes (clipping, TBPTT, LSTM).
    - d043: LSTM cell (gates, dimensions).
    - d044: GRU (one line).
    - d044–d045: many-to-one text pipeline: vocab, `<unk>`/`<pad>`, indices, padding, one-hot, embedding lookup.
    - d046–d049: IMDB sentiment LSTM in PyTorch (torchtext data, `collate_fn`, DataLoader, model, loss/optimizer, training and evaluation loops).
  - d050–d052: autoencoders. Dimensionality reduction, AE vs PCA, fully connected "hourglass" AE (d050); reconstruction loss, why AE over PCA, applications (d051); MNIST FC autoencoder, then convolutional AEs and transposed convolutions (d052).
- **Boundaries:** the batch starts mid-topic: d027 continues d026's adaptive-learning-rate (local gain) section with RMSProp and Adam. It ends mid-topic: d052 introduces transposed convolutions, and d053 continues with their mechanics and output-size formula. Inside the batch, each new topic (CNN d029, RNN d040, AE d050) starts at the top of a page. As in d001–d026, the order and wording track Sebastian Raschka's STAT 453 (SS 2021) lectures L12–L16, plus PyTorch tutorial code, but no page names a source.
- **Most important errors found**
  - Spatial dropout (d033): the rationale is inverted. Neighbouring activations are correlated, so dropping single pixels is *ineffective*; it does not "destroy the pattern" (Tompson et al. 2015). It also says dropout removes "weights"; dropout removes activations.
  - CNN backprop (d031): $w := w + \frac1n\sum\partial l/\partial w$ is gradient *ascent* with no η. The gradient of a shared weight is the *sum* over positions; it is not an average over "strides".
  - Model sizes (d034–d035): VGG-16 has ≈138M parameters (not ~125M), ResNet-34 ≈21.8M (not ~35M), and VGG blocks have 2-2-3-3-3 convs, not 3 each.
  - Fine-tuning (d039): `model.classifier[0].requires_grad = True` does not unfreeze anything. It needs `.requires_grad_(True)` or a flag on each parameter.
  - The PyTorch sentiment pipeline (d046–d049) would crash, or silently train wrong. Crashes: `=` vs `==`, int + list, the undefined `collate_batch`, `nn.LSTM(input=…, num_layer=…)`, `loss = loss(...)` shadowing the criterion, undefined accumulators. Silent errors: `pad_sequence` is time-first while the LSTM expects batch-first; padding uses id 0 = `<unk>`; `hidden[-1]` is read after the pad tokens (no packing); the training loader has `shuffle=False`; `vocab['unk']` lacks its angle brackets.
  - RNN theory (d041–d043): the BPTT formula on d041 is garbled (its correct form is on d042). Truncated BPTT is presented as a cure for vanishing gradients. The weight dimensions in the LSTM list are inconsistent ($W_{ix}$ vs $W_{fx}$).
  - Smaller conceptual slips: invariance vs equivariance (d030); the output-size formula lacks a floor (d030, d033); ResNet motivated by vanishing gradients rather than the degradation problem (d035); $\sigma(a^l)=a^l$ holds only for ReLU (d036); GAP said to average "weights" (d037); a conv-as-FC head said to have fewer parameters (d038); AE vs PCA framed around orthogonality, and a VAE listed as an "application" (d050–d051); 784/32 = 24.5×, not 30× (d052); "deconvolution" is a misnomer (d052).
- **Pages needing a human look** (legibility 3–5; mostly single digits or words)
  - d028: Adam `lr` (0.0001, or possibly 0.001) and the second beta (reads 0.99; 0.999 if a digit is hidden in the bracket).
  - d031: the input-matrix lettering (it seems to skip "d") and which matrix is labelled W and which X.
  - d041: the BPTT formula (indices and the missing ∂), and the crossed-out time superscripts on the weights.
  - d044: the index written for "up" (1 or 7), while the one-hot table uses 8.
  - d048: the Adam `lr` digit is overwritten (0.01 or 0.001).
  - Small red annotations: d030 ("Note height & width [are] same"; the struck "[two] parameters"), d039 ("[& by] default requires_grad is True"), d042 ("[w.r.t.]"), d049 ("Loop this [thru] for n-epochs (or …)"), d052 ("for/or more CNN layers").

## deep · d053-d077

- **Topic flow:**
  - d053: transposed ("fractionally strided" / "de-") convolutions and their output-size formula
  - d054–d055: convolutional autoencoder in PyTorch (model, custom `Reshape`/`Trim` layers, MSE training loop)
  - d056–d057: autoencoder variants: dropout, denoising, sparse (L1 penalty and KL-to-target-sparsity penalty)
  - d058–d062: VAE theory: loss = reconstruction + KL, ELBO/Jensen (d058); why plain AEs can't be sampled (d059); multivariate Gaussian, diagonal covariance and $z=\mu+\sigma\epsilon$ (d060); log-var trick (d061); MSE vs BCE reconstruction and the closed-form KL (d062)
  - d063–d064: VAE in PyTorch (two linear heads, `reparameterize`, training loop with summed KL and pixel losses, sampling new images from the prior)
  - d065: latent-space arithmetic ("smile vector")
  - d066–d073: GANs: overview and generator/discriminator roles (d066); training outline (d067); minimax objective and D update (d068); G update and Goodfellow et al.'s Algorithm 1 (d069); Nash equilibrium and the failure modes (oscillation, mode collapse, too-strong D) (d070); saturating vs non-saturating generator loss and label flipping (d071–d073)
  - d074–d076: an MLP GAN in PyTorch (model, Adam optimizers, BCE-with-logits training step)
  - d077: GAN tips & tricks (Soumith Chintala's "ganhacks" list)
- **Boundaries:** The batch starts mid-topic: d052 introduced convolutional autoencoders and transposed convs, and d053 continues that thread. It ends with the notebook: d077 is the last page, a self-contained tips list. The GAN code stops after `optim_gen.step()`, with no logging, sampling from `fixed_noise`, or evaluation. d065 and d073 are half blank.
- **Most important errors found:**
  1. d054: PyTorch positional args are in the wrong order. `nn.Conv2d(32, 64, (2,2), (3,3), 1)` means kernel 2×2, stride 3, not stride 2, kernel 3. This affects every layer after the first, encoder and decoder.
  2. d058: "the ELBO is perfectly concave as log is concave" (wrong: log's concavity gives Jensen's lower bound, and the ELBO is non-concave in network weights). Also "this [reconstruction] term is the ELBO" (the ELBO is the whole objective; the loss is −ELBO).
  3. d060: The d-dim Gaussian normalizer is missing $(2\pi)^d$. The covariance off-diagonal is written $\sigma_1\sigma_2$ with no correlation coefficient (singular Σ). "Force σ² = 1 ∴ covariance = 0" is a non sequitur, and the reparameterization trick is presented as the generation procedure.
  4. d062: The "BCE" used drops the $(1-p)\log(1-\hat p)$ term, so the asymmetry argument for preferring MSE (0.28 vs 0.084) is mostly an artifact. Full BCE gives 0.526 vs 0.545.
  5. d057: The average activation $\hat\rho$ is computed across the units of one example (from |h|) instead of per unit across examples. The KL penalty also needs sigmoid activations in (0, 1).
  6. d071–d072: The generator objectives are labelled $\nabla W_D$. The range of $\log D(G(z))$ is given as $[0,\infty)$. "Maximize $-\log(1-\hat y)$ ⇒ want $\hat y=0$" is backwards. "Use log D **and** flip labels" treats one change as two.
  7. Code that would crash as written: d076 (no `.detach()` on fakes in the D step → "backward through the graph a second time"; (N,1) vs (N,) BCE shape mismatch); d064 (`F.MSE()` / missing `reduction='none'` before `.view(batch,-1)`); d063 (`self.logVar` vs `self.z_logVar`, `get_device()` is −1 on CPU); d074–d076 (`color_channel` not stored, `forward_generator` vs `generator_forward`); d055 (`loss` shadowing / `loss_`); d053 (`in-channel` keyword names).
- **Pages needing a human look:**
  - d062: the BCE result digit is overwritten (0.65 or 0.45?), "p = 0.?" looks like 0.7 but the computation uses 0.8, and a smudged red line at the bottom.
  - d057: the last line is cut off by the bottom edge of the photo.
  - d054: the Trim shape reads like "1×23×25"; the arithmetic confirms 1×29×29.
  - d069: a partly crossed-out red note under the generator-loss cases.
  - d070, d072: scribbled-out red margin notes (probably intentionally deleted).
  - d058: margin phrase "Evidence Bound / Lower Bound" (presumably "Evidence Lower Bound").
- **Other observations:** The code pages (d054–d055, d063–d064, d074–d076) reproduce Sebastian Raschka's STAT 453 notebooks (L16 autoencoder, L17 VAE, L18 GAN) almost line for line, apparently from memory. The architecture is right, but small API slips accumulate, so the book should rebuild and run the code rather than copy it. d077 is the 2016 ganhacks list nearly verbatim; nothing in this notebook covers WGAN/spectral norm, FID, or diffusion models. Each photo's right edge shows a sliver of the *next* page's margin (e.g. d060 shows d061's "How VAE works in practice"), and mirrored code or diagrams from the reverse side bleed through (strongly on d053, d065 and d073); both were ignored.

## raschka · r001-r024

- **Topic flow:**
  - r001 notebook cover.
  - **L06 Decision Trees (r002–r011):**
    - intro, interpretability, recursive pseudocode (r002)
    - training complexity $O(m\,n\log n)$ (r003)
    - ID3 / C4.5 / CART and self-information (r004)
    - entropy and cross-entropy (r005)
    - information gain worked example, Gini (r006)
    - misclassification error vs entropy/Gini, concavity argument (r007–r008)
    - gain ratio and axis-parallel staircase shortcoming (r008)
    - overfitting, pre-/post-pruning (r009)
    - regression trees (variance reduction / MSE) and pros/cons summary (r010)
    - ML-category taxonomy and scikit-learn Iris code with graphviz tree (r011)
  - **L07 Ensemble Methods (r012–r024):**
    - outline and hard majority voting with binomial ensemble-error argument (r012–r013)
    - soft voting and mlxtend code (r013)
    - bagging and bootstrap / OOB 63.2% (r014)
    - bias–variance picture, why bagging helps high-variance trees (r015)
    - BaggingClassifier code, boosting intro (r016)
    - general boosting (r017)
    - AdaBoost and SAMME (r018), AdaBoost code (r019)
    - gradient boosting: concept and worked regression example (r020–r021), algorithm and its discussion (r021–r022)
    - XGBoost / LightGBM systems and histogram splits (r023)
    - sklearn GB / XGBoost / LightGBM code (r024)
- **Boundaries:** starts cleanly at the cover and the start of L06. Ends at the end of the gradient-boosting part of L07. L07 continues on r025 with Random Forests (7.6), then presumably Stacking (7.7). No mid-derivation break.
- **Most important errors found:**
  1. r007: misclassification error called "not a concave fn". It is concave but piecewise linear (not *strictly* concave), which is why its gain is exactly 0 for that split.
  2. r008: "same entropy as parent, still IG > 0", with a 50 → 25/25 example that actually gives IG = 0. Strict concavity gives IG > 0 only when the child class proportions differ.
  3. r015: "Loss = Bias + Variance + Noise". For squared error it is Bias² + Variance + Noise.
  4. r003: the derivation of $O(m\,n\log n)$ is muddled. The log n comes from tree depth, with each level costing $O(mn)$; it is not "sort once instead of n times".
  5. r022 / r020: GB leaf value $\hat y_{j,t}$ = average of the *pseudo-residuals* (squared loss), not of the labels; "residual … can be MSE" confuses the residual with the loss. Also the "sum in case an example falls in multiple nodes" misreading.
  6. r018: $\varepsilon = 0.01 \Rightarrow \alpha = \log_2 99$; the slide formula gives $\tfrac12 \ln 99 \approx 2.30$. Sample weights $w$ counted as model parameters.
  - Others:
    - r004 self-information "prob 1/p"
    - r006 "Gini entropy"
    - r009 cost-complexity filed under pre-pruning, sklearn has no χ² stopping
    - r011 "nonparametric = no parameters"
    - r013 weights ≠ soft voting (mlxtend default is hard)
    - r016 / r019 outdated `base_estimator` / `SAMME.R`
    - r023 XGBoost parallelism is within a tree, not across trees
- **Pages needing a human look:**
  - r003: the lecturer's 0/1 label rows on the petal-length axis are faint.
  - r006: Rain-branch weight 2/5 vs 3/5 is ambiguous in the handwriting.
  - r007: one operator in "IG(x₁) > IG(x₂) ≥ IG(x₃)" is unclear.
  - r015: scribbled-out numbers in the "Clarifications 2" tree example (prediction "= 35").
  - r017: a small handwritten condition "if $h_j(x) = 1$" may be "= i".
  - r023: "get_threshold" annotation; "50%" vs "60%" in the colsample note.
  - Otherwise legibility is good (4–5/5). Slide photos have moiré but are readable.

## raschka · r025-r048

- **Topic flow:**
  - **r025** — Random forest: random feature subset per node, soft voting, leaf class proportions (end of L07 Ensemble Methods).
  - **r026–r027** — Stacking: Algorithm 19.7 (naive) → overfitting problem → Algorithm 19.8 (K-fold CV stacking, refit base models); mlxtend vs. sklearn `StackingClassifier` code.
  - **r028–r030** — L08 Model Evaluation 1: generalization/i.i.d., bias & variance definitions, bias–variance derivation for squared error, error-vs-capacity curves, bias–variance for 0-1 loss (mode as main prediction).
  - **r031–r033** — L09 Model Evaluation 2: holdout method (optimistic train / pessimistic test error, retrain on all data, class-proportion shift), 3-way holdout for model selection, normal-approximation CI for accuracy + code.
  - **r034–r035** — Learning curves, pessimistic bias vs. test-set size, variance of the estimate vs. test-set size, repeated holdout (model stability).
  - **r036–r037** — Bootstrap: empirical CI, bootstrap SE, out-of-bag / LOOB, 0.632 and 0.632+ bootstrap.
  - **r038–r043** — L10 Model Evaluation 3: method-recommendation chart; k-fold CV (properties, k=2 / holdout / repeated-holdout cases, Hawkins et al. argument); `KFold`, `StratifiedKFold`, `cross_val_score`; CV for model selection; grid vs. randomized search (Bergstra & Bengio), `GridSearchCV`, pipelines, `ParameterSampler`, `RandomizedSearchCV`; 1-standard-error rule / parsimony.
  - **r044–r048** — L11 Model Evaluation 4: model vs. algorithm comparison; McNemar's test (conditions, worked before/after example, χ² vs. McNemar, A/B/C/D layout, 11:1 vs 25:15 example); multiple comparisons (Cochran's Q, Bonferroni); Dietterich (1998) test summary (5x2cv); nested cross-validation for algorithm selection.
- **Boundaries:** starts mid-lecture (r024 is boosting code from the same L07 ensembles lecture; r025 opens Random Forest). Ends mid-topic: r048 introduces nested CV and r049 continues with its code implementation. Lecture breaks inside the batch: r028 (L08), r031 (L09), r038 (L10), r044 (L11).
- **Most important errors found:**
  1. r034 [high] — "Test accuracy is continuously decreasing with more training data": the plot's y-axis is misclassification **error**, so accuracy *increases*. The conclusion "tuning might not help, need more data" is also overstated.
  2. r028 [high] — "Loss = Bias + Variance + noise": bias must be **squared** (r029 derives Bias² correctly).
  3. r037 [high] — The slide's .632+ relative-overfitting-rate formula is wrong: its denominator uses $ACC_h$ instead of the resubstitution accuracy $ACC_r$, and it mixes a no-information *accuracy* $\gamma$ into an error-based formula. Correct (Efron & Tibshirani 1997): $R = (\text{Err}_{oob} - \text{err}_{resub})/(\gamma_{err} - \text{err}_{resub})$.
  4. r038 [medium] — Says k-fold CV needs no test set even when it's used for tuning (the best CV score is optimistically biased → need a test set or nested CV), and calls k-fold CV "2-way holdout".
  5. r039 [medium] — Repeated holdout labelled "bootstrapping" (it's sampling *without* replacement); "shuffling gives balanced data" (the printed folds show it doesn't — use `StratifiedKFold`); "not unbiased" attributed to the wrong cause.
  6. r046 [medium] — McNemar continuity correction misplaced, $((B-C)^2 - 1)/(B+C)$; the quoted $p = 0.1138$ is the *uncorrected* value. Family-wise error rate written as $r\cdot\alpha$ instead of $1-(1-\alpha)^r$ (Bonferroni bound).
  7. r033 [medium] — The normal-approximation CI printed by the slide code has an upper bound of 1.037 (> 1) without comment, and the code references an undefined `acc`. Use Wilson/Clopper–Pearson/bootstrap intervals.
  8. r029 / r026 / r031 [medium] — Cross-term-vanishes step written as $E[XY] = E[X]E[Y]$ (valid only because one factor is constant); naive-stacking overfitting explained as "if one base model overfits" rather than in-sample-prediction leakage; "bias cancels out in relative ranking" overstated.
- **Pages needing a human look:**
  - **r043** — heavily over-drawn 1-SE slide; the red "high" over "~~low~~ complexity" sits at the small-γ end (backwards if meant literally); unclear green "10⁻¹ / 1.5" and red "↑k" labels.
  - **r027** — dense multi-colour annotations on the CV-stacking algorithm (fold-band grid); one unclear word ("our").
  - **r041** — dense margin notes; the `param_grid` was captured mid-edit (syntax errors in the screenshot).
  - **r028** — the sketch label reads "θ̂ = avg. across datasets" (hat vs. tilde unclear).
  - **r030** — accents in the author's "P(ȳ ≠ ŷ)" annotation are unclear.
  - **r025** — row labels/weights in the small grid drawn on the soft-voting slide ($C_n$ prefixed "$w_3$").
  - **r033** — a purple word hidden behind the top edge of the screenshot ("boot…").
- **Note on slide text:** longer slide prose and paper quotations are paraphrased and marked *(paraphrased)*/*(summarised)*; titles, labels, formulas, pseudocode structure, code and citations are kept exact. The author's handwriting is verbatim.

## raschka · r049-r071

- **Topic flow:**
  - r049: nested CV code for algorithm selection (end of the L11 model-evaluation material).
  - r050–r053: performance metrics (L12). Balanced / average per-class accuracy (r050), ROC/AUC (r051), ROC code and multiclass micro/macro averaging (r052), weighted precision (r053).
  - r054–r066: feature selection (L13).
    - r054–r055: overview and categories (filter, embedded, wrapper).
    - r056: filter methods, variance threshold.
    - r057–r059: embedded methods (L1 logistic regression; DT/RF impurity importance; OOB permutation importance).
    - r060–r061: wrappers, RFE and its pros/cons.
    - r062–r063: permutation importance (+ drop-column variant, code).
    - r064–r066: sequential feature selection (SBS/SFS/floating, forward vs backward, sklearn code).
  - r067–r068: probability and statistics, not Raschka. Beta distribution, Bernoulli/binomial/multinomial and the multinomial pmf, then multiple testing (FWER, Bonferroni).
  - r069–r071: rejection sampling (video screenshots), then the rand7→rand10 family of interview puzzles.
- **Boundaries:**
  - Starts mid-topic: r049 is the code half of the nested-CV discussion begun on r048.
  - Ends abruptly: r071 is the last page of the notebook and stops after three lines (RAND2→RAND7).
  - Topic breaks inside the batch: r050 (new lecture L12), r054 (L13), r067 (leaves Raschka for probability), r069 (sampling).
- **Most important errors found**
  - r068: $1 - 0.95^{40} = 0.87$, not 0.4 (0.4 is for 10 tests).
  - r069: $C = 11$ is attached to the uniform proposal. It needs $C \ge 24.9$; the video's code uses 25 for the uniform and 11 for the Gaussian proposal. Steps 3–4 compare the wrong quantity to $f(x)$.
  - r051: TPR and FPR are written with wrong denominators ($TP+FP$, $TN+FN$).
  - r067: "multinomial is a special case of binomial" is backwards.
  - r050/r052: average per-class accuracy (one-vs-rest mean) is taken to be sklearn's balanced accuracy, which is macro recall. APC is just a rescaling of plain accuracy, so it does not help with imbalance.
  - r058: impurity-decrease arithmetic (0.49, not 0.53); the high-cardinality bias is mis-explained as a one-hot effect.
  - Further medium items: r060 says RFE "checks accuracy"; r063 says no validation set is needed for permutation importance; r070–r071 RAND formulas (random multiplier, ≤ 41 off-by-one, RAND8 ≠ RAND7); r053 averaging use-cases; r055 counts L2 as a selector; r052 "use better complex model".
- **Pages needing a human look**
  - r050/r051: small slide text; the lecturer's in-video pen marks are hard to tell from the author's.
  - r065: the lecturer's pink "backward, …" value on the "When To Use" slide is unreadable.
  - r053: the screenshot's source is unknown (not Raschka; it looks like a web/chatbot answer).
  - r067/r069–r070: screenshots from unidentified videos (Beta-distribution whiteboard; rejection-sampling video), to attribute before reuse.
  - r060: the last code output (full-feature KNN score ≈ 0.963) is cut off at the page edge.
  - The author's handwritten "9" looks like a "3" (r053, r058, r068). Readings were checked against arithmetic.

## mlsd · s001-s027

- **Topic flow:**
  - s001: notebook cover (blank).
  - s002–s005, database fundamentals: DB types, DB vs DBMS, ACID (s002–s003), disadvantages of ACID, BASE, eventual consistency, CAP with a PACELC screenshot (s004), SQL vs NoSQL use cases (s005).
  - s006–s009, modern databases: MongoDB (s006), Cassandra partition/clustering keys, hash ring, gossip, LSM/SSTables (s006–s008), Redis and Memcached (s008–s009), relational vs NoSQL vs vector comparison table (s009).
  - s010–s021, vector databases and retrieval: why ANN (s010); LSH intro + TF-IDF code (s011–s012); BM25 (s012–s013); FAISS hands-on with sentence embeddings, MPNet / all-mpnet-base-v2 (s013–s015); IndexFlatL2 (s015); IVF (s016); PQ (s017); random-hyperplane LSH (s018); HNSW via skip lists + NSW (s019–s020); LSH and IVF-PQ parameter tables (s021).
  - s022–s024, class imbalance: undersampling (random, Cluster Centroids, ENN, NearMiss); oversampling (random, SMOTE, Borderline-SMOTE, SMOTE-Tomek, ADASYN, GANs); cost-sensitive learning (scale_pos_weight, weighted CE); balanced ensembles.
  - s025–s027, A/B testing: hypothesis, primary and guardrail metrics; sample size (MDE, α, power); power worked example and sample-size formulas; duration; hashing-based assignment and SRM; sanity checks (invariants, A/A); CI / t-test / p-value; metrics by domain.
- **Boundaries:** the batch starts cleanly at the cover. It ends mid-list: s027's A/B metrics list stops at "scroll depth," and s028 opens a new section ("ML Pipeline Overview"), so the list is unfinished rather than continued.
- **Most important errors found**
  1. A/B statistics (s025–s026). "Uplift ∝ 1/N²" is inverted; it should be N ∝ 1/MDE², so MDE ∝ 1/√N. β is defined as failing to accept Hₐ "when H₀ is true". "Z_β ↔ β = 80 %" should be power = 80 % (β = 0.2). "Power (Type II error)" conflates power with the type II error.
  2. CAP (s004). "Partition intolerance", plus the "pick any 2 of 3" framing. During a partition you choose C or A; CA is not an option for a distributed DB. The PACELC screenshot is never named.
  3. BM25 (s013). The IDF formula written has +1 inside the log, so it can never go negative, contradicting the "becomes negative when N ≈ N(q)" note. FAISS is "Facebook AI *Similarity* Search", not "Semantic Search". q⁽ⁱ⁾ is a query term, not a document word.
  4. ANN internals (s016–s017). k-NN is written where k-means is meant for IVF training and PQ codebooks. "PQ code dim = chunk size" is wrong: the code length is the number of chunks.
  5. Redis (s008, from a video slide plus the author's note). Redis has no write-ahead log and no rollback: persistence is RDB/AOF, and MULTI/EXEC does not roll back. Redis Cluster uses 16,384 hash slots, not "partitions via gossip". On s007 a video slide says Cassandra partitions "via the clustering key"; it is the partition key, and the chat example's keys are swapped.
  6. Code and facts. The TF-IDF code (s011–s012) would crash: `doc.split()` on lists and `append` with two arguments, and TF is divided by len(docs). MongoDB's chunk size is 128 MB, not 110 MB (s006). S3 is offered as an object-oriented DB (s002). `is_unbalance` is attributed to XGBoost; it is LightGBM-only (s024).
- **Pages needing a human look (low legibility, ambiguous math):** s007 (small, glare-affected video frames; slide text paraphrased; source channel inferred); s008 (Redis queue line ends "[unclear: id / ids]"); s014 (dense moiré screenshots of the MPNet paper/write-up; the example is internally inconsistent as printed); s017 (red tag "idx" on the PQ diagram); s018 ("Cosine LSH (based on [unclear] hyperplane)"); s020 (author's V1/V5/V3 sketch: lines ambiguous); s027 (unfinished sentence "Run A/A test to check the measure chosen is same for." and the trailing metrics list).

## mlsd · s028-s053

- **Topic flow:**
  - s028: ML pipeline overview (an 8-stage list).
  - s029–s039: case study, Zomato real-time kitchen-preparation-time (KPT) inference platform: requirements and architecture (s029), then two detours.
    - Stream processing with Apache Flink (s030–s031).
    - Kafka fundamentals (s031–s035): tight coupling → events, producers, topics, consumers, Kafka Streams, partitions, consumer groups, brokers, ZooKeeper / KRaft.
    - Back to Zomato (s036–s039): why Flink, real-time feature store (ElastiCache Redis), static feature store (Cassandra), model manager (MLflow), survey of serving platforms, feature enricher / ML gateway in Go.
  - s040–s051: the end-to-end ML pipeline, stage by stage.
    - Ingestion (s040).
    - Data validation (s040–s043): TFX / TFDV schema and model-driven validation, skew detection (PSI, JS, drift classifier), tools.
    - Preprocessing and feature engineering (s043–s044); training, evaluation and deployment (s044); registry and inference (s045).
    - Monitoring (s045–s050): functional vs operational, drift tests (KS worked example, KL intuition), drift response, outlier detection (z, IQR, Isolation Forest, autoencoders), concept drift and types of shift, handling concept drift, config / artifact tracking, production-challenges table, tools.
    - Pipeline variations (s051): MLOps maturity levels, experiment tracking, deployment strategies.
  - s052–s053: personalized recommender systems with retrieval and ranking (Hopsworks talk, H&M dataset, batch vs real-time recsys, two-stage funnel).
- **Boundaries:** the batch starts cleanly at a new section (s027 ends the A/B-testing metrics list). It ends mid-topic: the recsys notes continue on s054 (ANN retrieval with Faiss / ScaNN / Annoy, Bloom-filter filtering, ranking).
- **Most important errors found**
  - s042: the PSI formula has a sign error. $(E-A)\log(A/E)\le 0$ per bin; it should be $\sum (A-E)\ln(A/E)$.
  - s051: Google's MLOps maturity levels are mis-stated. Level 1 is *pipeline automation / continuous training* ("online training" is wrong); Level 2 is *CI/CD of the pipeline*.
  - s035: Kafka retention "1–2 days mostly" → the default is 7 days, configurable per topic. ZooKeeper / KRaft is out of date: ZooKeeper was removed in Kafka 4.0, and KRaft was production-ready from 3.3, not 3.0.
  - s041: the author's annotation reverses the TFDV example. The schema says INT and the data had a float (0.64). Also, log(0) / log(−1) give −inf / NaN silently in TF rather than raising.
  - s029 / s036: "static features = offline store" conflates two ideas. Both feature types are served from *online* stores (Redis + Cassandra); the offline store is for training data.
  - s053: U2I ≈ collaborative / I2I ≈ content-based is wrong (I2I is usually collaborative co-occurrence). The note that YouTube updates features only daily contradicts the author's own line and the 2016 paper; the real distinction is TikTok's (Monolith) online training.
  - Also: s050 retraining only on worst-performing samples; s047 coin-toss KL derivation that skips the limit $N\to\infty$; s049 `contamination` described as a count (it's a fraction); s048 Isolation Forest scoring and the IQR lower fence; s038 "multi-modal" → multi-model, and TorchServe now archived; s031 processing time vs ingestion time.
- **Pages needing a human look (low legibility, ambiguous math)**
  - s029: the latency requirement's digits ("<50 ms" vs "<10 ms", p99).
  - s041: small slide text behind the presenter.
  - s048: tiny green annotations ("if it is [unclear: rarity]").
  - s050: glare on the dark article screenshots; table row 11 is cut off.
  - s037: handwriting written over slide text ("expensive", "Amazon NoSQL").
  - s046: the copied worked-example table (one D value, 0.084, is mis-copied).

## mlsd · s054-s079

- **Topic flow:**
  - s054–s055: per-use-case retrieval / filtering / ranking examples (music playlist with ANN + Bloom filter + BPM-aware re-ranking; social feed via graph random walks; e-commerce co-purchase + expected-revenue ranking).
  - s056–s059: retrieval & ranking architecture (Eugene Yan's online/offline × retrieval/ranking 2×2; Hopsworks reference stack: feature store, KServe, OpenSearch ANN, vector DB; training data from interactions; two-tower model; ranking job; feature groups/views; online request flow; feature logging).
  - s060–s064: Hopsworks H&M implementation walkthrough (feature engineering with cyclic month encoding, retrieval feature view, TF two-tower user/item towers, PyTorch in-batch softmax loss, ranking dataset with 1 : 10 random negatives, CatBoost ranker).
  - s065–s071: "Deep Neural Networks for YouTube Recommendations" (freshness features and sampling, bandits detour on s066: ε-greedy and Thompson sampling; funnel; extreme-classification candidate generation with sampled softmax and ANN serving; future-watch labelling; depth vs MAP; ranking features; embeddings; weighted logistic regression for expected watch time).
  - s072–s073: Vinija's rec-sys notes (2×2 vs NVIDIA Merlin 4-stage pipeline; dense vs sparse features; DLRM-style diagram; uni/multivalent features with average vs self-attention pooling; delayed feedback).
  - s074–s075: ranking metrics (P@K, R@K, MRR, MAP@K, DCG/NDCG).
  - s076–s079: learning to rank (pointwise / pairwise / listwise; RankNet / LambdaRank / LambdaMART; lambda computation; ListNet; GBT pros and cons).
- **Boundaries:** starts mid-topic (s054 continues the "Online Rec. Systems" use-case slides from s053). Ends at a clean break: s079 closes the LTR/GBDT thread, and s080 starts neural ranking architectures (Wide & Deep).
- **Most important errors found:**
  - s066: exploit-only regret is 604, not 330, and fixed-ε greedy is not zero-regret.
  - s071: weighted LR is motivated as class imbalance, but it is really how YouTube predicts expected watch time (odds ≈ E[T], served as $e^{Wx+b}$); positives are clicks.
  - s075: DCG numerator written $(CG)^i$; it should be $rel_i$.
  - s077: "sklearn has a built-in GBM ranker" is false (use LightGBM / XGBoost / CatBoost rankers).
  - s078: the Keras ListNet ends in a Dense softmax that mixes documents, so it is not ListNet and is order-dependent.
  - s063: the second in-batch loss has no temperature on cosine logits.
  - s076: LambdaRank is mapped to GBM; it is a neural method.
  - s057: purchases are called explicit feedback, and impression-based hard negatives are recommended for *retrieval*.
- **Pages needing a human look:**
  - s058: "Tier 1/Tier 2", probably "Tower".
  - s066: whiteboard photos are partly occluded; the ε-greedy total (2907) is cut off.
  - s070: last line "…using that index & vx" unclear.
  - s055: ghost text from a previous slide overlays the photo.
  - s060/s061: notebook screenshots are dense; customer IDs and some values are truncated on screen.

## mlsd · s080-s105

- **Topic flow:**
  - s080–s084 — neural ranking / CTR architectures: Wide & Deep (s080–s081), DCN (s081–s082), DCN-V2: full-rank and low-rank cross layers, stacked vs parallel, mixture of low-rank experts, log loss (s082–s084).
  - s085–s086 — post-ranking filtering with per-user Bloom filters (s085–s086 top); hashing trick / hash embeddings for high-cardinality features (s086).
  - s087–s089 — transformers in RecSys; PyTorch next-movie prediction on MovieLens-1M (data prep, vocab, sliding windows, split, DataLoader, model, training loop).
  - s090–s091 — YouTube Music transformer ranking (Google Research blog, 2024).
  - s092–s097 — Pinterest shopping case study: objectives and attribution (s092), challenges and purchase-optimization architecture (s093), ItemSage item embeddings — architecture, training, negatives, features (s094–s096), conversion model $P(\text{checkout}\mid\text{click})$, calibration, multi-head ranker utility (s096–s097).
  - s098–s101 — biases in RecSys: position and popularity (s098), selection and duration / quantile watch-time (s099), single-interest and cold start incl. hashing (s100–s101).
  - s102–s103 — LSH with MinHash (shingles → signatures → banding → candidate pairs; datasketch).
  - s104–s105 — generic ML-system-design interview framework: clarifying requirements, framing as an ML task, data preparation / feature-engineering prompts.
- **Boundaries:** The batch starts at a section heading (s080) that continues the RecSys ranking-model thread from s079 (GBT pros/cons). It ends inside the framework template: s105 stops at unanswered feature-engineering prompts, and s106 (next batch) is an unrelated RAG sketch, so the framework's model / evaluation / serving steps never get pages.
- **Most important errors found**
  - s086 [high]: the Bloom-filter lookup uses "any bit set" — it must require **all** $k$ bits (the calculator screenshot on the same page says so).
  - s082 [high]: the DCN-V2 example with $W = I$ yields $[\text{User}^2, \text{Query}^2]$, not User×Query crosses (an off-diagonal $W$ is needed); "cross product" should be the element-wise (Hadamard) product.
  - s089 [high]: the transformer next-item code has no causal mask (the target is visible → label leakage) and likely a `batch_first` layout bug; "L2 norm 0.5" is gradient clipping, not L2 regularization.
  - s088 [high]: the random split of overlapping sliding windows leaks across train/test; `Counter(unique ids)` + torchtext `vocab()` does **not** give frequency-ordered ids.
  - s095/s094 [high/medium]: ItemSage negatives are in-batch + random catalog products, not impression negatives; ItemSage learns only item embeddings against frozen PinSage/SearchSage query embeddings, and it is multi-task, not purchase-only.
  - s085/s096/s098/s099/s100 [medium]: Bloom sizing ("millions/billions of bits" per user; inconsistent bit example); hash embeddings ≠ Bloom filter; IPW weights inverted if read as 1/position; the two popularity formulas are not equal; the D2Q watch-time quantile is the label, not an input; ID-hash collisions do not find "similar users" for cold start.
- **Pages needing a human look (low legibility, ambiguous math)**
  - s085 — exact digit counts in the bit strings.
  - s083 — annotation words "[add]" and "[o/p vs i/p]".
  - s101 — screenshot-only, small text with glare, last caveat cut off.
  - s088/s089 — code cut off at the right edge; the `pad_sequence(..., bat…)` argument decides the layout bug.
  - s099 — one table cell hidden by a scroll button.
  - s100 / s104 / s105 — single words ("[db]", "[user] downtime", "[text/post] like features").

## mlsd · s106-s131

- **Topic flow:**
  - s106 — RAG offline-indexing sketch (Document → Chunk → Vector DB), "online" half left blank; standalone and unfinished.
  - s107–s112 — **Scaling LLM training**: why GPUs / CUDA / cuDNN (s107); matmul parallelism, Llama 3.1 memory, data parallelism (s108); NVLink, NCCL and its collectives AllReduce / AllGather / ReduceScatter (s109); limits of DP, pipeline parallelism, bubbles, micro-batching (s110); tensor (column/row) parallelism, FSDP intro, GPU memory components, DDP (s111); FSDP units, FlatParameter sharding, all-gather / reduce-scatter (s112).
  - s113–s123 — **Other optimization techniques**: FP32 / FP16 / BF16 / FP8 formats (s113); quantization: int8, quantize→dequantize error, asymmetric vs symmetric, range selection (min-max, percentile, MSE, cross-entropy), PTQ with PyTorch observers and calibration (s114–s118); mixed-precision training / AMP / loss scaling (s119); FlashAttention: HBM vs SRAM, tiling, recomputation (s120–s121); PagedAttention / vLLM KV-cache blocks (s122–s123).
  - s124–s126 — **LLM inference**: speculative decoding (s124); summary of inference optimizations: quantization, reduced precision, pruning, distillation, KV / prefix caching, prefill–decode disaggregation, speculative decoding, PP / TP, continuous batching, custom kernels (s124–s126); inference engines and ONNX / ONNX Runtime execution providers (s126).
  - s127–s131 — **DoorDash ML-platform case study**: platform pillars and feature platform (s127); training & management, prediction service, data flywheel, MLflow (s128); scaling online predictions, Phase I horizontal scaling to ~15k QPS (s129); per-model latencies, model isolation to 130k+ predictions/s (s130); feature-store shard limit and an empty "Optimization (Phase 3)" heading (s131).
- **Boundaries:** The batch opens with an isolated, unfinished RAG sketch (s106) unrelated to s105's "Framing as ML task" template. It ends mid-topic: s131 is the last page of the notebook and the DoorDash "Optimization (Phase 3)" heading has nothing under it.
- **Most important errors found**
  - s108: "Llama 3.1 – 450B, 810 GB VRAM (quantized)" → 405B, and 810 GB is the *unquantized* BF16 weight size (FP8 ≈ 405 GB, INT4 ≈ 203 GB); training needs ≈16 B/param on top.
  - s117: PTQ calibration "needs labeled data" → unlabeled representative data (the pasted slide says so).
  - s120: "Reduce Gather is called to transfer the matrices to DRAM" → no collective involved (kernels read/write HBM); also SRAM is called expensive, but HBM traffic is the bottleneck and SRAM is the fast memory.
  - s111: "DeepSpeed = Microsoft's version of FSDP" → reversed history (ZeRO came first; FSDP is Meta's ZeRO-3 implementation).
  - s118: "model now has weight matrices converted to int" right after calibration → the `convert()` step is missing; calibrating on the test set leaks test data.
  - Smaller but certain: s112 "Unit 3" → FSDP Unit2; s115 α/β min/max swapped; s113 PagedAttention filed under FlashAttention and FP8 "±240" (format-dependent); s119 mixed precision framed as overflow prevention (the main FP16 problem is gradient underflow → loss scaling); s124 speculative-decoding rejection rule (residual distribution) and `prune.ln_structured` missing the required `n`; s125 "TensorRT (Triton)" conflates engine and server.
- **Pages needing a human look (low legibility, ambiguous content)**
  - s121: first line garbled ("…so there are writes back to HBM where reduction operations take place").
  - s114: several matrix cells hidden by the presenter inset; the values were reconstructed or checked arithmetically.
  - s106: "&" vs arrowhead in the Vector DB annotation.
  - s127: the handwritten "Cassandra" is not on the slide.
  - s130: "P95" is not on the slide; the slide's own "130k+?".
  - s131: confirm Phase 3 really was never written up.
  - s111: small slide digits (checked arithmetically).

## charrnn · n001-n023

- **Topic flow:**
  - n001 — notebook cover.
  - n002–n004 — sequence-modeling task types (many-to-one, one-to-many, direct/delayed many-to-many); word- vs character-level RNNs; char-RNN training with ground-truth inputs vs sampling at inference; char- vs word-level trade-offs; the PyTorch `nn.LSTM` API (`output` vs `h_n`, shapes, stacked LSTM, BiLSTM).
  - n005–n008 — `nn.LSTMCell`; the author's PyTorch char-RNN (Raschka's LSTMCell notebook adapted to `covid-qa.txt`): data sampling, `char_to_tensor`, model class, training loop, priming, temperature sampling.
  - n009–n010 — seq2seq bottleneck as the motivation for attention, then a detour into BLEU (clipped/modified precision, bigram example, $p_n$, geometric mean, brevity penalty).
  - n011 — Bahdanau RNN attention (bidirectional encoder, context vectors, alignment scores, softmax weights).
  - n012–n015 — self-attention: parameter-free dot-product version → learnable $W^q, W^k, W^v$ → dimension bookkeeping and parallelism → scaled dot-product attention $\text{softmax}(QK^\top/\sqrt{d_k})V$.
  - n016–n018 — multi-head attention, output projection $W_o$, residual connections (Raschka slides plus a "Transformers and Self-Attention (DL 19)" whiteboard video), matrix recap of steps 1–5.
  - n019 — full Transformer encoder–decoder (6×6 layers, cross-attention, causal mask, shifted-right outputs).
  - n020–n023 — positional encodings: sinusoidal, absolute vs relative, RoPE derivation ($q_m^\top k_n$ depends on $m-n$), 2-D blocks and per-block frequencies, high vs low frequencies, RoPE base N.
- **Boundaries:** the batch starts cleanly at the cover. It ends **mid-topic**: n023 (RoPE frequencies, Llama base) continues on n024, which covers inputs longer than the training length (rotation scaling / position interpolation, NTK-aware RoPE). The set's scope is wider than its title: after char-RNNs it runs through attention, Transformers and RoPE.
- **Most important errors found:**
  1. n007 — `loss.backward()` → `optimizer.zero_grad()` → `optimizer.step()`: gradients are wiped before the step, so the model never trains (also n007: `RNN(...)` constructed with 3 of its 4 arguments).
  2. n010 — brevity penalty written $\exp((1-r)/c)$ instead of $\exp(1 - r/c)$; $r$ described as the average reference length instead of the effective (closest-match) reference length.
  3. n013 — hand-derived attention weights $\frac{q_1\cdot k_j}{\sum_j q_j\cdot k_j}$: the exp is missing and the denominator uses $q_j$ instead of the fixed $q_1$ (the result is also labelled $A(q_2,\dots)$).
  4. n018 — ✱ "$d_o = d_e = d_k = d_q = d_v$": only true with one head (original: 512 vs 64); this contradicts the author's own n016–n017.
  5. n005 — `torch.stack` of LSTMCell outputs annotated (2, 3, 10) instead of (2, 3, 20).
  6. n019 — causal mask described as setting *softmax values* to −∞ (it is the pre-softmax scores) and decoder training described as word-by-word (it runs all positions in parallel under the mask).
  7. Also notable: n011 context vector $c_t$ tied to input word $x_t$ and the softmax summed over the wrong index; n008 temperature "∈ [0, 1]", and the code would overflow at the note's own $T=10^{-5}$; n020 odd-dimension sinusoid frequency; n022 RoPE $i$ treated as a dimension rather than a block index; n023 "Llama uses N = 500,000" (Llama 3 only); n004 `output` vs `h_n` "might be same".
- **Pages needing a human look (low legibility, ambiguous math):**
  - n005 — "two tensors of shape ?/↑" annotation.
  - n007 — "from ( 1 ) ↳ (1, batch_size)" annotation.
  - n006/n007 — code identifiers as handwritten (`tensors`, `random_portion`, `self.hidden`, `cellstate`, `EMBEDDING_SIZE`): confirm these are slips rather than intended code.
  - n009 — the "Count_clipped (… max)" wording; the candidate has six "the" written but 7/7 and 2/7 imply seven.
  - n011 — whether the last symbol in "c2 … c_T will be calculated for x1 … x_T" is $x_T$ or $y_T$.
  - n012 — "$A_i$ = 2" and the "Σ = 1" subscript.
  - n017/n018 — small whiteboard and slide text (legibility 3).
  - n021 — second-row absolute positions (5 4 1 2 3 6), and "day" written like "dog".

## charrnn · n024-n045

- **Topic flow:**
  - n024–n025 RoPE, continued from n023: context extension by Position Interpolation and NTK-aware per-dimension scaling; rotation-matrix vs element-wise cos/sin implementation.
  - n026 back to the Transformer block: sinusoidal PE vs RoPE, Add & Norm, BatchNorm vs LayerNorm.
  - n027–n036 transformer model-family survey (Raschka STAT 453 L19-style slides plus paper figures):
    - GPT-1 (n027);
    - BERT (n028–n032): inputs, WordPiece, MLM, NSP, fine-tuning vs feature-based, special tokens, Base vs Large;
    - GPT-2 (n033);
    - GPT-3 + Sparse Transformer attention (n034–n035);
    - BART (n036).
  - n037–n040 handwritten PyTorch/Hugging Face code for fine-tuning DistilBERT on IMDb sentiment: data split, tokenizer, Dataset, DataLoader, training loop, evaluation.
  - n041–n043 object detection, unrelated to the rest: localization head, COCO, IoU, YOLO output grid.
  - n044 activation-function comparison table.
  - n045 blank page.
- **Boundaries:** the batch starts mid-topic (n024 continues n023's RoPE frequency discussion). It ends on standalone pages and a blank ruled page; there is no back cover and nothing is cut off.
- **Most important errors found**
  - n039/n040 training code would not train or run:
    - `optim.zero_grad()` is called *after* `loss.backward()`, and `optim.step` has no `()`;
    - `labels` is passed positionally, so it lands in `head_mask`;
    - `compute_accuracy` has int unpacking (`= 0`), wrong key and variable names, `batch.size(0)` on a dict, and no `.to(DEVICE)`.
  - n026 normalization:
    - the BatchNorm mean is written as $\frac1d\sum_{i=1}^d a_i$ (that is the LayerNorm axis), and the LayerNorm mean is missing $\frac1d$;
    - the slide's $PE_{(pos,2i+1)}$ uses exponent $(2i+1)/d$ instead of $2i/d$;
    - "normalize across heads" is the wrong picture.
  - n034: "$S_7 = [1,4,7]$ → this is learned" — Sparse Transformer / GPT-3 patterns are fixed (this one is a stride-3 strided head). The slide's GPT-3 "12.8k" embedding size should be 12,288, and the blog diagram indexes embedding dims instead of positions.
  - n030: "NSP for each token" — NSP is a single binary prediction from the [CLS] output $C$.
  - n038: the screenshot's `input_ids` for "Hello, world!" are wrong (bert-base-uncased gives `[101, 7592, 1010, 2088, 999, 102]`), and `padding=True` pads to the longest sequence in the call, not "to 512".
  - n033/n028/n041: borrowed numbers are mislabeled:
    - GPT-1's vocab/params given as 30k/110M, which are BERT's numbers (GPT-1: 40k BPE, 117M);
    - BERT corpus sizes given in "tokens" instead of words;
    - "Fast R-CNN ~42 %" is really Faster R-CNN+FPN, and the figure is COCO AP, not accuracy.
  - Also: n031 overgeneralizes "fine-tuning ≈ feature-based"; n042 uses a 0.6 IoU threshold; n043 confuses grid size with stride and calls confidence "the IoU score"; n040 says AdamW = L2.
- **Pages needing a human look (low legibility, ambiguous math)**
  - n029: the Hugging Face course page photographed off a laptop screen is small and blurry, so it is paraphrased.
  - n037: "300x04 params" is unreadable.
  - n041: "COCO → 1 …" (gap after it) and the "codetr" reading; the source of the 67 % / 42 % figures.
  - n024: the second line under "NTK-RoPE".
  - n032: overlapping screenshots hide some token IDs.
  - n026: dense page; check the LayerNorm γ/β sketch reading and the exact BatchNorm/LayerNorm formulas.
