# Coverage: Generalization: bias–variance, double descent & regularization (`generalization`)

Every item from the notes must end up resolved: ✅ included (§) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id). See CLAUDE.md, steps 2 and 7.

## Errata to resolve

- [x] **E208** (fixed: bias-variance (noise term; averaged over training sets), mistakes) `c106` ⚠️ [high] "$L(\theta)=\text{Bias}^2+\text{Variance}$" omits the irreducible noise. For $y=f(x)+\varepsilon$, $\text{Var}(\varepsilon)=\sigma^2$, the expected squared test error is $\mathbb{E}_{D,\varepsilon}[(y-\hat f_D(x))^2]=\sigma^2+\text{Bias}^2+\text{Variance}$. The decomposition holds for the error *averaged over training sets*, not for the loss of one fitted $\theta$.
- [x] **E209** (fixed: bias-variance (average over training sets), mistakes) `c106` ⚠️ [medium] "$\bar f(x)$ → average prediction over all samples" → $\bar f(x)=\mathbb{E}_D[\hat f_D(x)]$, the average over models trained on different **training sets** $D$ drawn from the distribution (the definitions of Var and Bias² are otherwise correct after the author's swap fix).
- [x] **E210** (fixed: tradeoff figure (noise floor drawn and summed)) `c107` ⚠️ [medium] Figure label "Actual test error = B + V" → $\text{Bias}^2+\text{Variance}+\sigma^2$ (noise floor); see c106.
- [x] **E211** (fixed: tradeoff (variance list), practical (fix table)) `c107` 🕳️ Variance mitigation stops at "more data / simpler model". Add regularization (L2/L1, dropout, early stopping), which c108 mentions only in passing, plus bagging/ensembling, feature selection and data augmentation.
- [x] **E212** (fixed: diagnosis (a weak symptom), mistakes) `c108` ⚠️ [medium] (3) Fold-to-fold spread of the CV error is a weak, confounded signal of model variance. It is driven largely by the small, noisy validation folds and data heterogeneity. The standard high-variance diagnostic is a large gap between training and validation error, or a learning curve whose validation error keeps falling with more data.
- [x] **E213** (fixed: diagnosis (learning-curve figure and how to read it), mistakes) `c108` ❓ (4) A high-bias learning curve plateaus with training and validation error both high and close together. Spell this out so it is not read as "plateau = good".
- [x] **E214** (fixed: capacity (norm vs squared norm, sum over d), mistakes) `c109` ⚠️ [medium] $\|w\|=\sum_{i=1}^n w_i^2$ is the **squared** ℓ2 norm ($\|w\|_2^2$; $\|w\|_2=\sqrt{\sum_i w_i^2}$), and the sum runs over the $d$ parameters, not the $n$ examples.
- [x] **E215** (fixed: double descent (why the spike; why the second descent; singular-value box), mistakes) `c109` ⚠️ [medium] The explanation of the peak is muddled. At $n\approx d$ the interpolating solution is (nearly) **unique**. The design matrix is ill-conditioned, so that solution is forced to have a huge norm, hence high variance. "Infinitely many zero-training-error solutions" describes the **$d>n$** regime. There GD from zero/small initialization picks the minimum-norm interpolant, which explains the **second descent** (c110), not the peak.
- [x] **E216** (fixed: implicit (two cautions)) `c110` ❓ "norm of parameters become very very small" overstates it. For least squares, GD/SGD started at (or near) zero converges to the **minimum-ℓ2-norm** interpolating solution. Its norm falls as $d$ grows past $n$, but it is not "very small" in absolute terms. The effect depends on optimizer and initialization; that dependence is what "implicit regularization" means.
- [x] **E217** (fixed: regularization (L1 kink and solvers; L0 flat, non-convex, NP-hard), mistakes) `c111` ⚠️ [medium] "differential surrogate … $\|\theta\|_1$" → ℓ1 is **not** differentiable at 0. It is the *convex, continuous* surrogate of ℓ0 and is optimized with subgradients or proximal/coordinate methods (soft-thresholding). Its kink at 0 is exactly what produces exact zeros. ℓ0's real problem is that it is non-convex and combinatorial (piecewise constant, gradient 0 almost everywhere), not merely non-differentiable.
- [x] **E218** (fixed: regularization (tie-breaker only as lambda -> 0+, with the 2-D example), implicit) `c111` ❓ "tie-breaker / min-norm θ among minimum-loss solutions" holds only in the limit $\lambda\to0^+$; for finite $\lambda$ the regularizer trades off loss and norm (as the next bullet says).
- [x] **E219** (fixed: regularization (elastic net), code (two copies), compare, Q7) `c111` 🕳️ For correlated features, L1 picks one feature arbitrarily, which is the usual reason to use elastic net (L1+L2). Interviewers often ask this.
- [x] **E220** (fixed: regularization (squared norm), mistakes) `c112` ⚠️ [high] Ridge is $J(\theta)+\lambda\|\theta\|_2^2$, the **squared** ℓ2 norm. An unsquared $\|\theta\|_2$ penalty is a different, non-smooth penalty (group-lasso-like) with a different solution path.
- [x] **E221** (fixed: practical (dropout zeroes activations; L1 rare in deep nets)) `c112` ⚠️ [medium] "dropout can kind of control the sparsity" → dropout does not make weights sparse. It is a stochastic regularizer (approximate model averaging; for GLMs roughly an adaptive L2 penalty). L1 is rare in deep nets for other reasons: weight-level sparsity seldom helps accuracy or speed on dense hardware, and plain SGD on an L1 term doesn't produce exact zeros without proximal steps.
- [x] **E222** (fixed: implicit (theorem with derivation), code (numerical check)) `c112` ❓ "Scientists ran experiments and found GD always finds θ nearest to initialization" → for linear least squares this is a *theorem*, not just an observation. GD iterates stay in $\theta_0+\text{rowspace}(X)$, so GD converges to the interpolant closest in ℓ2 to $\theta_0$, i.e. the min-norm solution $X^T(XX^T)^{-1}y$ when $\theta_0=0$. For deep nets the implicit bias is more complex.
- [x] **E223** (fixed: practical (deep learning uses more than L2; AdamW)) `c112` ⚠️ [medium] "in deep learning we use always L2" overgeneralizes. Weight decay (decoupled in AdamW), dropout, data augmentation, early stopping and normalization are all standard.
- [x] **E224** (fixed: implicit (random labels, benign overfitting), mistakes) `c113` ⚠️ [medium] "in deep learning it doesn't [memorize noise]" is too strong. Deep nets fit random labels and label noise perfectly (Zhang et al., 2017, "Understanding deep learning requires rethinking generalization"). The surprise is that they still generalize on real data ("benign overfitting"), not that they avoid memorization.
- [x] **E566** (fixed: bias-variance (bias squared), mistakes) `r015` ⚠️ [high] "Loss = Bias + Variance + Noise" → for squared-error loss, expected test error $= \text{Bias}^2 + \text{Variance} + \sigma^2_{\text{noise}}$: bias enters *squared*. There is no such clean additive split for 0-1 loss.
- [x] **E596** (fixed: bias-variance (bias squared), mistakes) `r028` ⚠️ [high] "Loss = Bias + Variance + noise" → for squared-error loss it is $E[(y-\hat f(x))^2] = \text{Bias}^2 + \text{Variance} + \sigma^2_{\text{noise}}$; the bias enters **squared** (r029 derives it correctly as $\text{Bias}^2$).
- [x] **E597** (fixed: bias-variance (average model vs one model), mistakes) `r028` ⚠️ [medium] Sketch label "$\hat\theta$ = avg. across datasets" → the average over training sets is $E[\hat\theta]$ (or $\bar\theta$); $\hat\theta$ is a single model's prediction (one of the three dots).
- [x] **E598** (fixed: gap (each example is IID), mistakes) `r028` ❓ "training & test are independent & identically distributed" → more precisely, every example (train and test) is drawn independently from the *same* distribution; it's the samples that are i.i.d., not "train vs. test" as two objects.
- [x] **E599** (fixed: bias-variance derivation (constant factor; independence for the noise term), mistakes) `r029` ⚠️ [medium] "why zero?" step writes $E[2(y-E[\hat y])(E[\hat y]-\hat y)] = 2\,E[y-E[\hat y]]\;E[E[\hat y]-\hat y]$, i.e. $E[XY]=E[X]E[Y]$, which is not true in general. It is valid here only because $y - E[\hat y]$ is a **constant** (fixed test point, noise ignored), so it factors out of the expectation: $2(y-E[\hat y])\,E[E[\hat y]-\hat y] = 0$. Same reason the first term's "expected value is same".
- [x] **E600** (fixed: bias-variance (decomposition and derivation with noise)) `r029` 🕳️ Noise term omitted (as the slide says): with $y = f(x) + \varepsilon$, $E[\varepsilon]=0$, $\text{Var}(\varepsilon)=\sigma^2$, $\varepsilon$ independent of the training set, $E[(y-\hat y)^2] = (f(x) - E[\hat y])^2 + \text{Var}(\hat y) + \sigma^2$ — the full result interviewers ask for; the expectation is over training sets (and noise) at a fixed $x$.
- [x] **E601** (fixed: zero-one (main prediction = mode)) `r030` ❓ For 0-1 loss the "main prediction" is the **mode** of $\hat y$ over training sets, so writing it as $E[\hat y]$ (slide, and the author's starred $\bar{\hat y} = E[\hat y]$) is notation abuse — $E[\hat y]$ of class labels is not a mean. Define $\bar{\hat y} = \text{mode}(\hat y)$ in the book.
- [x] **E602** (fixed: zero-one (variance adds or subtracts; eq-generalization-zero-one; the five-model example), Going deeper (Domingos with noise), Q9, mistakes) `r030` 🕳️ The key interview point is missing: for 0-1 loss the decomposition is **not additive**. Domingos (2000): $E[L] = c_1 N(x) + B(x) + c_2 V(x)$; in the two-class, noise-free case $c_2 = +1$ when the main prediction is correct (unbiased point) and $c_2 = -1$ when it is wrong (biased point) — variance *reduces* the error at biased points. This is why averaging/bagging can behave differently for classification than for regression.

## Outline (step 3)

The notes run: generalization gap → bias–variance → diagnosis in practice → double descent → implicit regularization → regularizers → test set. The chapter reorders this for teaching: the vocabulary first (gap, over/underfitting, capacity, the three data splits), then bias–variance and how to diagnose it, then explicit regularization, and only then double descent and implicit regularization, because both lean on ridge and on the minimum-norm solution.

| Section | Content |
|---|---|
| header | why interviewers ask, objectives, prerequisites |
| `short` | the 60-second answer |
| `intuition` | the memorizing student; one training set vs twenty training sets at three complexities (figure); the dartboard (figure) |
| `how` › `gap` | training loss $J$, test loss $J_{\text{test}}$, generalization gap, the IID assumption |
| `how` › `capacity` | underfitting vs overfitting; capacity and its levers (number of parameters, norm, smoothness / Lipschitz) |
| `how` › `splits` | train / validation / test; why the test set is used once (mechanics → `model-evaluation`) |
| `how` › `bias-variance` | estimator bias and variance; the decomposition with noise; derivation (cross terms); numbers |
| `how` › `tradeoff` | the U-shaped curve from simulation; the sweet spot; k-nearest neighbors; what reduces bias (incl. boosting) and what reduces variance (incl. bagging) |
| `how` › `diagnosis` | why bias and variance can't be measured exactly; train vs validation error; learning curves; CV spread caveat |
| `how` › `zero-one` | 0-1 loss: main prediction (mode), bias, variance, Domingos's non-additive decomposition |
| `how` › `regularization` | $J + \lambda R$; L2 / ridge (closed form, weight decay); L1 / lasso (soft-thresholding, geometry); L0; elastic net; MAP view; choosing $\lambda$ |
| `how` › `double-descent` | model-wise and sample-wise double descent (figure); why the peak (conditioning, norm); ridge removes it |
| `how` › `implicit` | GD on underdetermined least squares → minimum-norm interpolant (theorem + figure); deep nets; benign overfitting |
| `example` | a shrunk mean: a little bias buys less variance (by hand + simulation); code check of the five-model 0-1 example from `zero-one` |
| `code` | Monte Carlo bias–variance estimator; ridge and lasso from scratch vs scikit-learn; GD → min-norm; double descent in a few lines; lasso vs elastic net on two copies; `C`, `l1_ratio` and weight decay in PyTorch |
| `practical` | fixing high bias vs high variance; standardize before penalizing; intercept; library scaling conventions; AdamW; early stopping; distribution shift |
| `compare` | L2 vs L1 vs elastic net vs L0 |
| `questions` | 12 graded questions |
| `mistakes` | errors from the notes worth teaching |
| `cheatsheet`, `reading` | |

## Atoms from the notes (step 2)

Status after drafting (step 7): ✅ included (section) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id).

| # | Page | Atom | Section | Status |
|---|---|---|---|---|
| A01 | c106 | Question: how do we know a model generalizes to unseen data? Draw new examples $(x, y) \sim D$ from the test distribution | how › gap || ✅ how › gap |
| A02 | c106 | Test loss $L(\theta) = \mathbb{E}_{(x,y)\sim D}[(y - h_\theta(x))^2]$, or another loss (MSE, cross-entropy) | how › gap || ✅ how › gap (eq-generalization-test-loss, written $J_{\text{test}}$ because the book's $L(\theta)$ is the likelihood) |
| A03 | c106 | Generalization gap $L(\theta) - J(\theta)$ (test loss minus training loss); we hope it is small | how › gap || ✅ how › gap (with numbers from the simulation) |
| A04 | c106 | Two failure modes when test loss is large: overfitting ($J$ small, $L$ large) and underfitting ($J$ large, $L$ large) | how › capacity || ✅ how › capacity (table), short |
| A05 | c106 | The task is to choose the right model complexity | how › capacity, tradeoff || ✅ how › capacity, tradeoff |
| A06 | c106 | $L(\theta) = \text{Bias}^2 + \text{Variance}$ | how › bias-variance || 🛠 E208 how › bias-variance (noise term; averaged over training sets), mistakes |
| A07 | c106 | Variance $= \mathbb{E}_D[(\hat f(x) - \bar f(x))^2]$; Bias$^2 = (\bar f(x) - f(x))^2$ (labels swapped, then corrected by the author) | how › bias-variance || ✅ how › bias-variance (definitions; worked by hand) |
| A08 | c106 | $\bar f(x)$ = "average prediction over all samples" | how › bias-variance || 🛠 E209 how › bias-variance (average over training sets), mistakes |
| A09 | c107 | Figure: bias falls and variance rises with complexity; test error = B + V is U-shaped; sweet spot near the crossing | how › tradeoff (figure) || ✅ how › tradeoff (figure computed from 1,000 training sets per degree) · 🛠 E210 |
| A10 | c107 | Bias can't be fixed with more data: a linear model fit to a quadratic function underfits however much data you have | how › tradeoff || ✅ how › tradeoff (a straight line on a curved pattern) |
| A11 | c107 | Bias is the best error you can reach even with infinite data | how › tradeoff || ✅ how › tradeoff ("apart from the noise") |
| A12 | c107 | Variance: fitting spurious patterns and noise instead of the real pattern; high sensitivity to noise | how › bias-variance, intuition || ✅ intuition, how › bias-variance |
| A13 | c107 | Check variance by resampling the data and refitting: same model class, differently shaped curves, different $\theta$ | intuition (figure), how › bias-variance || ✅ intuition (bottom row of the fits figure), code (Monte Carlo listing) |
| A14 | c107 | Variance is, in a sense, the variance between models fit on different samples | how › bias-variance || ✅ how › bias-variance |
| A15 | c107 | Variance can be reduced with more data (it is partly caused by lack of data) or comes from a too-expressive model | how › tradeoff || ✅ how › tradeoff (variance list) |
| A16 | c107 | Mitigation: more data, or (usually the easiest) a simpler model | how › tradeoff, practical || ✅ how › tradeoff, practical (fix table) · 🛠 E211 (regularization, augmentation, feature selection, bagging, early stopping, dropout added) |
| A17 | c108 | Bias = lack of expressivity, doesn't depend on the amount of data; variance = lack of data or too complex a model | how › tradeoff || ✅ how › tradeoff (rephrased: for a fixed family, more data doesn't remove the family's bias; for k-NN or deep trees it can) |
| A18 | c108 | We can't measure true bias and variance (no access to $f$ or to infinitely many training sets) | how › diagnosis || ✅ how › diagnosis |
| A19 | c108 | Still useful: (1) model selection: more complex model or more regularization? | how › diagnosis || ✅ how › diagnosis |
| A20 | c108 | (2) Hyperparameter tuning: regularization strength, depth, number of features move you toward under- or overfitting | how › diagnosis, regularization || ✅ how › diagnosis, regularization (choosing lambda) |
| A21 | c108 | (3) High fold-to-fold variability in cross-validation hints at high variance | how › diagnosis || 🛠 E212 how › diagnosis (a weak symptom), mistakes |
| A22 | c108 | (4) Learning curves: error vs training-set size; error falling with more data → high variance; quick plateau → high bias | how › diagnosis (figure) || ✅ how › diagnosis (learning-curve figure) · 🛠 E213, mistakes |
| A23 | c108 | Training vs validation/test error tells you whether you underfit or overfit | how › diagnosis || ✅ how › diagnosis (symptom 1) |
| A24 | c109 | The bias–variance picture was challenged by deep learning, and the issue also shows up in linear models | how › double-descent || ✅ how › double-descent (opening) |
| A25 | c109 | Model-wise double descent: test error vs number of parameters, U-shape, peak at $n \approx d$, second descent in the overparameterized regime (#parameters > #examples) | how › double-descent (figure) || ✅ how › double-descent (figure panel a, computed with random ReLU features) |
| A26 | c109 | Sample-wise (data-wise) double descent: test error vs number of examples falls, rises to a peak near $n \approx d$, falls again | how › double-descent (figure) || ✅ how › double-descent (figure panel c) |
| A27 | c109 | Explanation 1: algorithms such as GD do badly when the number of examples ≈ the number of parameters | how › double-descent || 🛠 E215 how › double-descent (why the spike: a unique, ill-conditioned exact fit; not specific to gradient descent) |
| A28 | c109 | Explanation 2: infinitely many near-zero-training-error solutions, many with a large norm | how › double-descent, implicit || 🛠 E215 how › double-descent (describes the regime past the peak and explains the second descent), mistakes |
| A29 | c109 | $\lVert w \rVert = \sum_{i=1}^{n} w_i^2$ | how › capacity || 🛠 E214 how › capacity (norm vs squared norm; the sum runs over d), mistakes |
| A30 | c109 | A large norm means the output is very sensitive to small changes in the input | how › capacity || ✅ how › regularization › L2 (Cauchy–Schwarz: the norm is the Lipschitz constant of a linear model, with numbers), double descent |
| A31 | c110 | Regularizing the weights removes the peak: smaller norm, simpler model, less variance | how › double-descent || ✅ how › double-descent (ridge curves; singular-value box) |
| A32 | c110 | Implicit regularization: when #parameters ≫ #data the norm of the solution becomes small; the optimizer tends toward small-norm solutions | how › implicit || 🛠 E216 how › implicit (two cautions) |
| A33 | c110 | Complexity measures (levers): number of parameters, norms of the parameters, Lipschitzness/smoothness (large output change for a small input change; invariance to input perturbations) | how › capacity || ✅ how › capacity (three measures, invariance) |
| A34 | c110 | Regularization adds a term to the loss: $J(\theta) + \lambda R(\theta)$; $\lambda$ = regularization strength; $R$ is a function of $\theta$ | how › regularization || ✅ how › regularization (eq-generalization-regularized) |
| A35 | c111 | L2: $R(\theta) = \tfrac{1}{2}\lVert\theta\rVert_2^2$ | how › regularization || ✅ how › regularization › L2 |
| A36 | c111 | Intuition: the penalty pushes the optimizer toward small $\theta$ while keeping the loss small | how › regularization || ✅ how › regularization › L2 |
| A37 | c111 | The regularizer is a tie-breaker: among $\theta$s with the same loss, pick the smallest | how › regularization, implicit || 🛠 E218 how › regularization (tie-breaker only as lambda -> 0+, with the 2-D example), implicit |
| A38 | c111 | Large $\lambda$: the optimizer cares more about a small norm than about prediction error, and vice versa | how › regularization || ✅ how › regularization, choosing lambda |
| A39 | c111 | L0: $\lVert\theta\rVert_0$ = number of nonzero $\theta_j$; measures sparsity; "nobody uses it, not differentiable" | how › regularization || 🛠 E217 how › regularization › L0 (flat almost everywhere, non-convex, NP-hard), mistakes |
| A40 | c111 | L0 controls how many features $\theta^\top x = \sum_j \theta_j x_j$ uses | how › regularization || ✅ how › regularization › L0 |
| A41 | c111 | L1 $\lVert\theta\rVert_1$ is a "differentiable surrogate" for sparsity | how › regularization || 🛠 E217 how › regularization › L1 (not differentiable at 0; convex; coordinate descent, proximal), mistakes |
| A42 | c111 | Choosing: only a subset of features useful → L1; all features useful to varying degrees → L2 | how › regularization, compare || ✅ how › regularization (rules of thumb), compare · 🛠 E219 (elastic net for correlated features), Q7 |
| A43 | c112 | Lasso: $J(\theta) + \lambda\lVert\theta\rVert_1$; ridge: $J(\theta) + \lambda\lVert\theta\rVert_2$ | how › regularization || 🛠 E220 how › regularization › L2 (ridge penalizes the squared norm), mistakes |
| A44 | c112 | Any norm works for linear models; deep learning always uses a weak L2 (small $\lambda$) | how › regularization, practical || 🛠 E223 practical (deep learning uses more than L2) |
| A45 | c112 | "Dropout can control sparsity, so why use L1?" | practical || 🛠 E221 practical |
| A46 | c112 | Implicit regularization explains why deep nets need little explicit regularization even when overparameterized | how › implicit || ✅ how › implicit |
| A47 | c112 | Optimizers like GD don't just minimize the loss; they are biased toward low-norm solutions | how › implicit || ✅ how › implicit |
| A48 | c112 | Example: linear model with $n \ll d$; GD finds the $\theta$ nearest to its initialization (zero), "found by experiment" | how › implicit, code || 🛠 E222 how › implicit (a theorem, with derivation and a by-hand 2-D example), code (numerical check) |
| A49 | c112 | $n < d$: fewer equations than unknowns → underdetermined system, infinitely many perfect fits → multiple global minima | how › implicit || ✅ how › implicit |
| A50 | c113 | This could mean memorizing noise and high variance for simple models with few samples, "but in deep learning it doesn't" | how › implicit || 🛠 E224 how › implicit (random labels, benign overfitting), mistakes |
| A51 | c113 | Figure: GD path from the origin to the plane of $J(\theta) = 0$ solutions; it stops at the point nearest zero; a plane because $n \ll d$; intuition for implicit regularization in general | how › implicit (figure) || ✅ how › implicit (figure redrawn: one equation, two unknowns, two starting points) |
| A52 | c113 | Don't evaluate repeatedly on the test set: tuning against it overfits it; the test set must give an honest estimate of real-world performance | how › splits || ✅ how › splits, Q4 |
| A53 | c113 | Use a validation set for hyperparameter tuning | how › splits || ✅ how › splits |
| A54 | c113 | Split the data into train / validation (tune hyperparameters) / test | how › splits || ✅ how › splits |
| A55 | r028 | Model-evaluation roadmap (Raschka L08): basics, resampling, cross-validation, statistical tests, metrics | how › splits || 🔀 model-evaluation (the roadmap of evaluation topics; the test reader found it read as source-tracking here) |
| A56 | r028 | Main goal: generalize to unseen data, as long as it comes from the same distribution | how › gap || ✅ how › gap |
| A57 | r028 | i.i.d. assumption: "training and test are independent and identically distributed" | how › gap || 🛠 E598 how › gap (each example is IID), mistakes |
| A58 | r028 | Loss = Bias + Variance + noise | how › bias-variance || 🛠 E596 how › bias-variance (bias squared), mistakes |
| A59 | r028 | Bias $= E[\hat\theta] - \theta$ ($\theta$ the ground truth, $E[\hat\theta]$ the average estimate) | how › bias-variance || ✅ how › bias-variance (estimator view) |
| A60 | r028 | Variance $= E[(E[\hat\theta] - \hat\theta)^2]$: the spread of the estimates | how › bias-variance || ✅ how › bias-variance (estimator view) |
| A61 | r028 | Sketch: three predictions at one $x$ from three training sets; "$\hat\theta$ = average across datasets" | how › bias-variance || 🛠 E597 how › bias-variance (the average is f-bar; each model is one thin line), mistakes |
| A62 | r028 | How do you change the training data? By resampling | how › bias-variance, code || ✅ how › bias-variance, code (fresh training sets per refit) · 🔀 bootstrap resampling → model-evaluation |
| A63 | r029 | Derivation: $S = (y - \hat y)^2$; add and subtract $E[\hat y]$; expand; cross term is zero; $E[S] = \text{Bias}^2 + \text{Variance}$ (noise ignored) | how › bias-variance (derivation) || 🛠 E599, E600 how › bias-variance (derivation box with noise; why each cross term vanishes), mistakes |
| A64 | r029 | Thrower intuition: models trained on different random training sets land in a cluster; spread = variance, distance of the cluster from the target = bias, noise around the target | intuition || ✅ intuition (dartboard figure, after Domingos 2012; Raschka's notes draw the same four targets) |
| A65 | r029 | The expectations are over training sets | how › bias-variance || ✅ how › bias-variance |
| A66 | r030 | Figure: error vs capacity: training error falls toward 0, bias falls, variance rises, generalization error U-shaped; underfitting left, overfitting right; "deeper model" = more capacity | how › tradeoff (figure) || ✅ how › tradeoff (the computed figure includes the training error) |
| A67 | r030 | 0-1 loss: 0 if $y = \hat y$, else 1 | how › zero-one || ✅ how › zero-one |
| A68 | r030 | Bias–variance for classification: Dietterich & Kong (1995), Domingos (2000) | how › zero-one || ✅ how › zero-one (both cited; Domingos read in full) |
| A69 | r030 | Table, squared vs 0-1 loss: loss, main prediction (mean vs mode), bias, variance ($P(\hat y \neq$ main prediction$)$) | how › zero-one || ✅ how › zero-one (table, five-model example) · 🛠 E601 (mode), E602 (variance subtracts at biased inputs; Going deeper with noise), Q9, mistakes |
| A70 | r015 | Loss = Bias + Variance + Noise; bias ↔ "accuracy", variance ↔ "precision", noise ↔ "unmodeled" | how › bias-variance || 🛠 E566 how › bias-variance (bias squared); the accuracy/precision reading is the darts picture in intuition |
| A71 | r015 | High bias example: quadratic truth, linear model or decision stump | intuition, how › tradeoff || ✅ intuition (straight line), tradeoff (stump) |
| A72 | r015 | High variance example: unpruned tree passes through every training point | intuition || ✅ how › tradeoff (fully grown tree) |
| A73 | r015 | Over several training sets, the straight fits barely move (bagging can't fix bias); the jagged fits move a lot, and averaging them (bagging) reduces variance | how › tradeoff || ✅ how › tradeoff (why averaging fixes variance, not bias), Q3 follow-up · 🔀 bagging details → ensembles |
| A74 | r015 | Regression-tree predictions are step functions; bagging still reduces their variance | — || 🔀 ensembles (r015's home chapter); step-function regression trees are in decision-trees |

## Must add (not in the notes)

- [x] The noise term in the decomposition, with a derivation that uses the independence of test noise and training set
- [x] A simulation that measures bias², variance and noise by refitting on many training sets
- [x] Learning-curve shapes for high bias and high variance (E213), without CV mechanics
- [x] Ridge closed form, weight decay as the GD update, soft-thresholding, the L1/L2 geometry, elastic net for correlated features, the MAP (Gaussian/Laplace prior) view
- [x] Why the double-descent peak happens (small singular values, huge norm) and why ridge removes it
- [x] Proof that GD on underdetermined least squares converges to the minimum-norm interpolant; benign overfitting and random labels (Zhang et al., 2017)
- [x] Practical: standardize before penalizing, don't penalize the intercept, scikit-learn's scaling conventions (`Ridge`, `Lasso`, `C`), `l1_ratio` replacing `penalty` in `LogisticRegression` (1.8+), AdamW vs L2 in Adam, early stopping
