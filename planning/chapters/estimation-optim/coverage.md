# Coverage: Estimation & optimization: MLE, convexity, Jensen, gradient descent, Lagrange (`estimation-optim`)

Every item from the notes must end up resolved: ✅ included (§) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id). See CLAUDE.md, steps 2 and 7.

## Errata to resolve

- [x] **E123** (fixed: mle-examples (the Gaussian density with its minus sign, called essential), mistakes) `c063` ⚠️ [high] Normal pdf is missing the minus sign → $p(z;\mu,\sigma) = \frac{1}{\sigma\sqrt{2\pi}}\exp\!\left(-\frac{(z-\mu)^2}{2\sigma^2}\right)$ (without it the "density" blows up and does not integrate).
- [x] **E124** (fixed: mle-regression ($y \mid \mathbf{x};\, \boldsymbol\theta \sim \mathcal{N}(\boldsymbol\theta^\top\mathbf{x}, \sigma^2)$, the line of means), mistakes ($\mathcal{N}(\mu, \sigma^2)$ convention)) `c063` ⚠️ [medium] $\mathcal{N}(0,\sigma)$ / $\mathcal{N}(\theta^Tx,\sigma)$ → standard (and CS229) notation is $\mathcal{N}(\mu, \sigma^2)$ (variance), and it is $y_i \mid x_i;\theta \sim \mathcal{N}(\theta^Tx_i,\sigma^2)$ — the random variable, not "$P(y\mid x)$", is what is distributed.
- [x] **E125** (fixed: mistakes (ticks at $\mu$, $\mu + \sigma$, $\mu + 2\sigma$); the bell itself is drawn and explained in `@sec-linear-models-mle`) `c063` ⚠️ [medium] Figure ticks "μ, σ, 2σ" → $\mu$, $\mu+\sigma$, $\mu+2\sigma$.
- [x] **E126** (fixed: mle-regression (three assumptions: independent, equal variance, Gaussian; the intercept absorbs a nonzero mean only with $x_0 = 1$)) `c063` 🕳️ The full assumption is IID: independent *and* identically distributed with the same variance $\sigma^2$ for every $i$ (homoscedasticity). The constant non-zero mean is absorbed by the intercept only if $x$ includes $x_0 = 1$.
- [x] **E127** (fixed: mle-regression (@eq-estimation-optim-gauss-loglik has the minus sign), mistakes) `c064` ⚠️ [high] Top formula again lacks the minus sign in the exponent → $\exp\!\left(-\frac{(y^i-\theta^Tx^i)^2}{2\sigma^2}\right)$ (the second formula has it).
- [x] **E128** (fixed: mle (@eq-estimation-optim-likelihood as the joint density of all observations; the semicolon), mistakes) `c064` ⚠️ [medium] $L(\theta) = P(y_i \mid x^i,\theta)$ → $L(\theta) = p(\vec y \mid X;\theta)$, the joint density of *all* targets; it equals $\prod_i p(y^{(i)}\mid x^{(i)};\theta)$. Also $\theta x^i$ → $\theta^T x^i$; CS229 writes "$;\theta$" because $\theta$ is a fixed parameter, not a random variable to condition on.
- [x] **E129** (fixed: mle (the product needs independence across observations), mle-regression, mistakes) `c064` ⚠️ [medium] Margin reason for the product ("ε is independent of θ"; "conditioning $x_i$ on $y_i$") → the joint factorizes because the $\varepsilon^{(i)}$ are independent *across examples* (IID); and we condition $y$ on $x$, not $x$ on $y$.
- [x] **E130** (fixed: mle (what the likelihood is not: the area under $p^3(1-p)^7$ is 1/1320), mistakes, Q2 red flag) `c064` ⚠️ [medium] "Pick the distribution which is most likely" → MLE picks the $\theta$ under which the *observed data* are most probable; $L(\theta)$ is not a probability distribution over $\theta$ (that would be the posterior).
- [x] **E131** (fixed: mle-regression ($\sigma^2$ drops out; $\hat\sigma^2 = \mathrm{SSE}/n$ biased, $n - d - 1$ unbiased), mle-examples (Gaussian $\hat\sigma^2$)) `c064` 🕳️ $\sigma^2$ does not affect $\arg\max_\theta$, and it can be estimated after fitting: MLE $\hat\sigma^2 = \frac1n\sum_i (y^{(i)}-\hat\theta^Tx^{(i)})^2$ (biased), or $\frac{1}{n-p}\sum_i(\cdot)^2$ unbiased.
- [x] **E132** (fixed: mle-regression (@eq-estimation-optim-gauss-loglik with $-\frac{n}{2}\log(2\pi\sigma^2)$ and the sum), mistakes) `c065` ⚠️ [high] Sign and sum dropped in the second line → $\ell(\theta) = \sum_i \left[-\tfrac12\log(2\pi\sigma^2) - \frac{(y_i-\theta^Tx_i)^2}{2\sigma^2}\right] = -\tfrac n2\log(2\pi\sigma^2) - \frac{1}{2\sigma^2}\sum_i (y_i-\theta^Tx_i)^2$ (log of $1/\sqrt{\cdot}$ is *minus* ½ log). Since it is a constant the conclusion holds, but the line is wrong.
- [x] **E133** (fixed: mle-regression (equal argmax and argmin, not equal values; affine, not proportional), mistakes (equal maximizers vs equal maxima)) `c065` ⚠️ [medium] "$\ell(\theta) \propto -(y_i-\mu)^2$" and "max ℓ = min ½Σ…" → $\ell$ is an *affine* (not proportional) function of $-\sum_i(\cdot)^2$, and only the optimizers coincide: $\arg\max_\theta \ell(\theta) = \arg\min_\theta \tfrac12\sum_i (y^{(i)}-\theta^Tx^{(i)})^2$ — the optimal values differ. Also $\mu$ depends on $i$ ($\mu_i = \theta^Tx^{(i)}$) and the sum is needed in the ∝ line.
- [x] **E134** (fixed: mle-regression (the three assumptions; table of noise models, Laplace gives absolute error; the normal equations' solution)) `c065` 🕳️ The equivalence holds for any fixed $\sigma^2$ and needs Gaussian, independent, equal-variance errors; with Laplace noise MLE gives least absolute deviations instead. Closed form: normal equations $\hat\theta = (X^TX)^{-1}X^Ty$.
- [x] **E205** (fixed: sgd (@eq-estimation-optim-sgd: one random index per step, update written out), mistakes) `c104` ⚠️ [medium] SGD step is incomplete/muddled: plain SGD samples **one** index $j\in\{1..n\}$ (with replacement) and updates $\theta := \theta - \alpha\nabla_\theta J^{(j)}(\theta)$; sampling a set of examples is mini-batch SGD (c105). The update rule itself is not written on this page.
- [x] **E206** (fixed: sgd (batch size is a trade-off, links `@sec-dl-optimization-batch-size`), mistakes) `c105` ⚠️ [medium] "Smaller the [batch] size better the results" → not a rule. Small batches give noisier gradients and sometimes better generalization, but they use the hardware poorly and may need a lower learning rate. Large batches are faster per epoch and need learning-rate scaling or warm-up. Batch size is a tuned trade-off.
- [x] **E207** (fixed: sgd (with replacement vs random reshuffling; $\lceil n/B \rceil$ steps per epoch in the loop), mistakes) `c105` ❓ The "regular SGD" loop mixes two schemes. One shuffles each epoch and sweeps the data in order (without replacement). The other samples $j$ at random with replacement (c104). Pick one. Also No. of minibatches $=\lceil n/B\rceil$.
- [x] **E244** (fixed: convexity (strictly vs strongly convex, $e^x$ and $x^4$ examples), mistakes) `c122` ⚠️ [high] "$f''(x)>0\ \forall x$ ⇒ **strongly** convex" is wrong terminology. $f''>0$ everywhere gives **strictly** convex; the CS229 notes say "strictly". Strong convexity needs $f''(x)\ge m>0$ for some constant $m$ (e.g. $e^x$ has $f''>0$ but is not strongly convex on ℝ). The converse also fails: $x^4$ is strictly convex with $f''(0)=0$. The distinction matters in EM: Jensen holds with equality iff $x$ is a.s. constant **when $f$ is strictly convex**.
- [x] **E245** (fixed: convexity (the epigraph must be convex, not the graph; @fig-estimation-optim-convex), mistakes) `c122` ⚠️ [medium] "convex if its **graph** is convex" → convex iff its **epigraph** $\{(x,y):y\ge f(x)\}$ is convex (c121 defines it as $G_f$). The graph itself, a curve, is convex only for affine $f$.
- [x] **E246** (fixed: jensen (proof from the supporting line for any distribution; needs $\mathbb{E}[X]$, $\mathbb{E}[f(X)]$ and convexity where $X$ lands; equality condition)) `c122` ❓ "holds for general distributions": yes, for any distribution with finite $\mathbb E[x]$ and $\mathbb E[f(x)]$. The two-point case extends by induction to finite mixtures, then by limits. It needs $f$ convex on the support of $x$.

## Atoms from the notes

Section names below are the chapter's section IDs without the `sec-estimation-optim-` prefix. Status is filled in at the coverage audit (step 7). Pages c063–c065 belong to `@sec-linear-models` (primary) and c104–c105 to `@sec-nn-fundamentals` (primary); this chapter uses the parts listed below.

| # | Page | Atom | Section | Status |
|---|---|---|---|---|
| A1 | c122 | A function is convex if its graph (set) is convex | `convexity` (the epigraph must be convex, not the graph) || 🛠 E245 |
| A2 | c122 | Convex combination of two points of the graph, $\lambda(a, f(a)) + (1 - \lambda)(b, f(b)) \in \Omega$ for all $\lambda \in [0, 1]$ | `convexity` || ✅ convexity |
| A3 | c122 | The point $z = \lambda a + (1 - \lambda) b$ slides between $a$ and $b$ | `convexity` || ✅ convexity |
| A4 | c122 | Chord inequality $\lambda f(a) + (1 - \lambda) f(b) \geq f(z)$, for every pair $a, b$ if $f$ is convex (boxed) | `convexity` (@eq-estimation-optim-chord) || ✅ convexity |
| A5 | c122 | "Every chord is above the function" | `convexity` (figure) || ✅ convexity (figure) |
| A6 | c122 | Second-derivative test: twice differentiable with $f''(x) \geq 0$ for all $x$ means convex; "use this to prove" the chord inequality | `convexity` (second-order condition, Hessian version) || ✅ convexity |
| A7 | c122 | "Strongly convex" when $f''(x) > 0$ for all $x$ | `convexity` (strictly vs strongly) || 🛠 E244 |
| A8 | c122 | Jensen's inequality $\mathbb{E}[f(X)] \geq f(\mathbb{E}[X])$ for convex $f$ (boxed, starred) | `jensen` (@eq-estimation-optim-jensen) || ✅ jensen |
| A9 | c122 | Why: a two-point $X$ ($a$ with probability $\lambda$, $b$ with $1 - \lambda$) turns the chord inequality into Jensen | `jensen` || ✅ jensen |
| A10 | c122 | It holds for general distributions, not only discrete ones | `jensen` (proof by the supporting line; conditions) || 🛠 E246 |
| A11 | c063 | A nonzero mean of the noise can be absorbed into $\boldsymbol\theta$ | `mle-regression` (absorbed by the intercept, needs $x_0 = 1$) || 🛠 E126 |
| A12 | c063 | Errors are independent: knowing $\varepsilon^{(1)}$ says nothing about $\varepsilon^{(2)}$ | `mle-regression` (IID: independent and identically distributed) || ✅ mle-regression (with E129) |
| A13 | c063 | $\varepsilon \sim \mathcal{N}(0, \sigma)$ defines the noise; $\sigma = 0$ is a perfect fit | `mle-regression` || ✅ mle-regression |
| A14 | c063 | Figure: bell curve with ticks $\mu$, $\sigma$, $2\sigma$ | `mle-regression` (ticks at $\mu \pm \sigma$; the bell is redrawn in `@sec-linear-models`) || 🛠 E125 |
| A15 | c063 | Normal density $\frac{1}{\sigma\sqrt{2\pi}}\exp(\frac{(z - \mu)^2}{2\sigma^2})$ | `mle-examples` (Gaussian MLE, with the minus sign) || 🛠 E123 |
| A16 | c063 | $y^{(i)} = \boldsymbol\theta^\top\mathbf{x}^{(i)} + \varepsilon^{(i)}$: $\boldsymbol\theta^\top\mathbf{x}$ fixed, the noise random | `mle-regression` || ✅ mle-regression |
| A17 | c063 | $P(y \mid x) \sim \mathcal{N}(\boldsymbol\theta^\top\mathbf{x}, \sigma)$: the regression line is the line of means | `mle-regression` || 🛠 E124 |
| A18 | c064 | $P(y^{(i)} \mid \mathbf{x}^{(i)}; \boldsymbol\theta)$ written out (no minus sign) | `mle-regression` || 🛠 E127 |
| A19 | c064 | $\boldsymbol\theta$ is a parameter: picking $\boldsymbol\theta$ picks the distribution of $y$ | `mle` (likelihood as a function of the parameter) || ✅ mle |
| A20 | c064 | Likelihood: among the distributions indexed by $\boldsymbol\theta$, pick the most likely one | `mle` (MLE picks the $\boldsymbol\theta$ that makes the observed data most probable) || 🛠 E130 |
| A21 | c064 | $L(\boldsymbol\theta) = \prod_i P(y^{(i)} \mid \mathbf{x}^{(i)}; \boldsymbol\theta)$, to be maximized | `mle` (@eq-estimation-optim-likelihood), `mle-regression` || 🛠 E128 |
| A22 | c064 | The Gaussian likelihood as a product of densities | `mle-regression` || ✅ mle-regression |
| A23 | c064 | Margin: why the joint density becomes a product ("ε independent of θ", "conditioning x on y") | `mle` (independence across examples) || 🛠 E129 |
| A24 | c064 | What about $\sigma$? Assume it's given, or estimate it by fitting | `mle-examples` (Gaussian $\hat\sigma^2$), `mle-regression` || 🛠 E131 |
| A25 | c065 | $\log(ab) = \log a + \log b$ turns the product into a sum | `mle` (why we take logs: sums, underflow) || ✅ mle |
| A26 | c065 | The Gaussian log-likelihood as a sum of logs | `mle-regression` (@eq-estimation-optim-gauss-loglik) || ✅ mle-regression |
| A27 | c065 | $= \frac{1}{2}\log(2\pi\sigma^2) - \frac{(y - \mu)^2}{2\sigma^2}$, a constant plus the squared error | `mle-regression` || 🛠 E132 |
| A28 | c065 | For fixed $\sigma$ the first term doesn't affect the maximization | `mle-regression` || ✅ mle-regression |
| A29 | c065 | $\ell(\boldsymbol\theta) \propto -(y - \mu)^2$ | `mle-regression` (affine, not proportional) || 🛠 E133 |
| A30 | c065 | $\max_{\boldsymbol\theta} \ell(\boldsymbol\theta) = \min_{\boldsymbol\theta} \frac{1}{2}\sum_i (y^{(i)} - \boldsymbol\theta^\top\mathbf{x}^{(i)})^2$ (boxed): least squares is Gaussian MLE | `mle-regression` (equal argmax and argmin, not equal values) || 🛠 E133 |
| A31 | c104 | Kernel model $h_{\boldsymbol\theta}(\mathbf{x}) = \boldsymbol\theta^\top\boldsymbol\phi(\mathbf{x})$: linear in the parameters, not in $\mathbf{x}$ | → `@sec-kernels-svm` (feature maps), `@sec-nn-fundamentals` || 🔀 → `@sec-kernels-svm-feature-maps`, `@sec-nn-fundamentals` |
| A32 | c104 | A model nonlinear in both the parameters and $\mathbf{x}$ (example function) | → `@sec-nn-fundamentals` || 🔀 → `@sec-nn-fundamentals` |
| A33 | c104 | Nonlinear models $h_{\boldsymbol\theta}: \mathbb{R}^d \to \mathbb{R}$ on data $\{(\mathbf{x}^{(i)}, y^{(i)})\}$ | → `@sec-nn-fundamentals`; `gd` uses a general $J(\boldsymbol\theta)$ || 🔀 → `@sec-nn-fundamentals` |
| A34 | c104 | MSE cost $J(\boldsymbol\theta) = \frac{1}{n}\sum_i (y^{(i)} - h_{\boldsymbol\theta}(\mathbf{x}^{(i)}))^2$ | `gd` (the loss as an average of per-example losses) || ✅ gd |
| A35 | c104 | Gradient descent $\boldsymbol\theta := \boldsymbol\theta - \alpha\nabla J(\boldsymbol\theta) = \boldsymbol\theta - \alpha\nabla\frac{1}{n}\sum_i J^{(i)}(\boldsymbol\theta)$, over the whole dataset | `gd` (@eq-estimation-optim-gd) || ✅ gd |
| A36 | c104 | SGD: hyperparameters $\alpha$ and $n_{\text{iter}}$; random start; each iteration samples $j$ from $\{1, \dots, n\}$ with replacement and updates | `sgd` (one index per step; the update written out) || 🛠 E205 |
| A37 | c105 | Minibatch SGD loop: epochs, shuffle, forward, loss, backward, update | `sgd` (the loop, framework-neutral; the training loop itself → `@sec-dl-optimization-sgd`) || ✅ sgd |
| A38 | c105 | Loop through the minibatches of the whole dataset, without replacement | `sgd` || ✅ sgd |
| A39 | c105 | Number of minibatches = number of samples / batch size | `sgd` ($\lceil n/B \rceil$) || 🛠 E207 |
| A40 | c105 | "Smaller the batch size, better the results" | `sgd` (a trade-off; → `@sec-dl-optimization-batch-size`) || 🛠 E206 |
| A41 | c105 | "Regular SGD" loop: shuffle each epoch, then $n_{\text{iter}}$ random picks of $j$ | `sgd` (two schemes, with and without replacement) || 🛠 E207 |
| A42 | c105 | A neuron: $h(\mathbf{x}) = \operatorname{ReLU}(\mathbf{w}^\top\mathbf{x} + b)$ | → `@sec-nn-fundamentals` || 🔀 → `@sec-nn-fundamentals` |
| A43 | c105 | "Revisit implementation of neural net!" (a to-do) | ✂️ personal reminder || ✂️ a personal to-do, not content |

## Must add (not in the notes)

Required by the brief (batch 10):

- [x] estimators and their quality: bias, variance, MSE, consistency (link `@sec-generalization` for bias–variance in models) → `estimators`
- [x] MLE: the recipe; Bernoulli, Gaussian and Poisson worked → `mle`, `mle-examples`
- [x] MLE's properties: invariance, consistency, asymptotic normality, Fisher information and the Cramér–Rao bound in brief → `mle-properties`
- [x] MLE as minimizing cross-entropy or KL divergence to the data → `mle-kl`
- [x] least squares as Gaussian MLE, and logistic regression (link `@sec-linear-models`) → `mle-regression`
- [x] MAP: Gaussian prior gives ridge, Laplace prior gives the lasso, derived; MAP vs MLE vs full Bayes (link `@sec-prob-bayes`) → `map`
- [x] convexity: sets and functions, first- and second-order conditions; no bad local minima; common convex losses (squared, logistic, hinge) → `convexity`
- [x] Jensen's inequality and its uses: EM's lower bound (`@sec-clustering-em`), the ELBO (`@sec-autoencoders-vae`) → `jensen`
- [x] gradient descent from the first-order Taylor expansion; step size and convergence on smooth convex functions; condition number and zig-zagging (link `@sec-linalg-mvn`); stochastic and minibatch variants (momentum, Adam, schedules stay in `@sec-dl-optimization`) → `gd`, `conditioning`, `sgd`
- [x] Newton's method from the second-order expansion, quadratic convergence, cost, damping; BFGS and L-BFGS; IRLS (link `@sec-linear-models`) → `newton`, `quasi-newton`
- [x] constrained optimization: Lagrange multipliers (geometric picture, worked examples), KKT, duality in brief (link `@sec-kernels-svm`); coordinate descent in brief, for the lasso → `lagrange`, `kkt`, `duality`, `coordinate`
- [x] code: MLE by hand checked against `scipy.optimize`; gradient descent vs Newton on a quadratic and on logistic regression, as figures; a Lagrange-multiplier example checked numerically; MAP's equivalence with ridge checked against scikit-learn's `Ridge` → `code` and the sections above

Added after the reviews (not in the brief): a notation box at the top of `how`; the delta method (`mle-properties`, `example`); subgradients and proximal gradient (ISTA, FISTA) → `subgradient`.

## Outline

Running example: the food-delivery app of `@sec-clt-ci` and `@sec-ab-testing`, now in estimation mode. A new restaurant's reorder rate (Bernoulli: 3 reorders from its first 10 customers, then 0 from 3 for a brand-new one), orders per hour (Poisson), delivery times (Gaussian), a reorder classifier (logistic regression) for the optimization half.

1. Opening box; `short` (60-second answer); `intuition` (the likelihood curve of the reorder rate: peak = MLE, width = how sure; 0 of 3 → why priors; then "no formula? walk downhill").
2. `how`:
   - `estimators`: estimator vs estimate vs parameter; bias, variance, MSE = bias² + variance (derived); consistency; the variance divisors $n - 1$, $n$, $n + 1$ (MSE ranking, simulated); link `@sec-generalization-bias-variance`.
   - `mle`: the recipe (likelihood, log, derivative, check, boundaries); independence makes the product (E128, E129); likelihood is not a probability over θ (E130).
   - `mle-examples`: Bernoulli, Gaussian (μ and σ², with the minus sign: E123), Poisson; when there's no formula (Uniform(0, θ) in a box; gamma shape → Newton later).
   - `mle-properties`: invariance; consistency; asymptotic normality; score, Fisher information, observed information and standard errors (link `@sec-clt-ci`, `@sec-regression-analysis`); Cramér–Rao bound; where the regularity conditions fail.
   - `mle-kl`: average log-likelihood = minus cross-entropy to the empirical distribution; KL ≥ 0; cross-entropy loss = NLL (link `@sec-decision-trees`, `@sec-linear-models-softmax`).
   - `mle-regression`: conditional MLE; least squares as Gaussian MLE, corrected (E123–E134: signs, IID, affine, argmax); σ² estimated afterwards (E131); losses from noise models (table); logistic regression in three lines (link `@sec-linear-models-logistic`).
   - `map`: posterior ∝ likelihood × prior (link `@sec-prob-bayes`); Beta prior on the reorder rate (0 of 3); Gaussian prior → ridge, Laplace prior → lasso, derived; MAP vs MLE vs full Bayes (posterior mean, predictive, invariance); priors wash out.
   - `convexity`: why convexity matters; convex sets; convex functions (chord, epigraph: E245); first-order condition (tangent below); second-order condition (Hessian PSD, link `@sec-linalg-mvn`); strict vs strong (E244); local = global (proof); operations that preserve convexity; common losses (link `@fig-kernels-svm-losses`); what isn't convex (neural nets, mixtures, 0-1 loss).
   - `jensen`: the two-point argument (c122); proof from the supporting line; equality condition (E246); uses: variance ≥ 0, AM–GM, KL ≥ 0, EM's bound (link `@sec-clustering-em-em`), the ELBO (link `@sec-autoencoders-vae`), ensembles of convex losses, plug-in bias (E[s] ≤ σ).
   - `gd`: first-order Taylor → steepest descent (Cauchy–Schwarz); the update (A35); L-smoothness and the descent lemma; step 1/L; rates (convex O(1/k), strongly convex linear, nonconvex stationary points); backtracking line search; stopping rules.
   - `conditioning`: the quadratic; eigen-directions (link `@sec-linalg-mvn`); κ; best fixed step and the (κ − 1)/(κ + 1) rate; exact line search zig-zags at right angles; fixes (scaling, preconditioning, momentum → `@sec-dl-optimization-momentum`); figure: GD, exact line search, Newton (and coordinate descent) on one bowl.
   - `sgd`: unbiased gradient estimates; one index per step vs epochs of shuffled minibatches (E205, E207); ⌈n/B⌉; constant step → noise floor; Robbins–Monro step sizes; rates; batch-size trade-off (E206 → `@sec-dl-optimization-batch-size`).
   - `newton`: second-order Taylor; the step; quadratic convergence (derivation box); the Poisson-in-log-rate example by hand; cost; damping and line search; non-convex behavior (saddles), Levenberg–Marquardt / trust regions in brief; affine invariance; IRLS pointer.
   - `quasi-newton`: secant condition; BFGS update; curvature condition and Wolfe; superlinear; L-BFGS memory and two-loop recursion; scikit-learn's default solver.
   - `lagrange`: geometry (∇f ∥ ∇g); worked: closest point on a line (the min-norm example of `@sec-generalization`), the categorical MLE, maximum entropy; multiplier = shadow price; penalty vs constraint (ridge ↔ norm budget).
   - `kkt`: inequality constraints; the four conditions; complementary slackness; worked 2-D example; link `@sec-kernels-svm-dual`.
   - `duality`: the dual function is concave; weak and strong duality, Slater; duality gap as a certificate.
   - `subgradient` (added after review): subgradients, the lasso's optimality conditions, subgradient descent, ISTA and FISTA.
   - `coordinate`: one coordinate at a time; lasso via soft-thresholding (link `@sec-generalization-code`); when it converges.
3. `example`: orders per hour by hand: Poisson MLE, Fisher information and SE, Gamma-prior MAP and posterior mean, and Newton steps on the log rate.
4. `code`: MLE by hand vs `scipy.optimize` (Bernoulli, Gaussian, Poisson) with SEs from the curvature; GD vs Newton on a quadratic (figure) and on logistic regression (figure, with BFGS/L-BFGS); Lagrange example checked with SciPy (SLSQP multipliers, shadow price); MAP = ridge vs scikit-learn's `Ridge`.
5. `practical`: which optimizer when; numerical tips (log-space, reparameterize, gradient checks, scaling, starts and restarts); when the MLE doesn't exist; scikit-learn solvers (dated).
6. `compare`: MLE vs MAP vs Bayes; GD vs SGD vs Newton vs L-BFGS vs coordinate descent.
7. `questions` (12), `mistakes` (from E123–E246 and common slips), `cheatsheet`, `reading`.
