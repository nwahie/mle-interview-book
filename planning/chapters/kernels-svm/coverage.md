# Coverage: Kernel methods & SVMs (`kernels-svm`)

Every item from the notes must end up resolved: ✅ included (§) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id). See CLAUDE.md, steps 2 and 7.

## Errata to resolve

- [x] **E193** (fixed: feature-maps (a cubic is linear regression on the features (1, x, x^2, x^3); fig-kernels-svm-cubic), mistakes) `c095` ⚠️ [medium] "cubic polynomial is needed, LR will not work" → *plain* linear regression on raw $x$ won't fit it, but linear regression on the features $[1,x,x^2,x^3]$ (polynomial regression) is still linear regression, as the page itself goes on to show. Also, this page is really about **feature maps**; no kernel appears yet (that's the trick on c097–c098).
- [x] **E194** (fixed: feature-maps (six features with the constant 1; it's a feature map, not a kernel), mistakes) `c096` ⚠️ [medium] Quadratic example: $(x_1,x_2,x_1^2,x_2^2,x_1x_2)$ has 5 entries but is called $\mathbb{R}^6$ → the 6th is the constant 1: $\phi(x)=(1,x_1,x_2,x_1^2,x_2^2,x_1x_2)$. Also, this is a quadratic **feature map**; calling it "applying a quadratic kernel" mixes up φ and $K$.
- [x] **E195** (fixed: feature-maps (ordered 1 + d + d^2 + d^3 vs distinct C(d+3, 3), table asserted; why the ordered count makes the inner product factor), mistakes) `c096` ❓ $p=1+d+d^2+d^3$ counts **ordered** monomials (CS229's φ lists $x_1x_2$ and $x_2x_1$ separately, which is what makes $\langle\phi(x),\phi(z)\rangle=1+\langle x,z\rangle+\langle x,z\rangle^2+\langle x,z\rangle^3$). Distinct monomials of degree ≤ 3 number $\binom{d+3}{3}$ — still $O(d^3)$. And the $d=2$ quadratic example above is counted the distinct way (6 = $\binom{4}{2}$, not $1+2+4=7$), so the page uses two conventions.
- [x] **E196** (fixed: trick (derivation box: any start in the span works; a start outside it rides along; representer theorem for the regularized optimum), Q12 follow-up) `c098` ❓ "Initialization has to be zero" is sufficient but stronger than needed: any $\theta^{(0)}$ in the span of the $\phi(x^{(i)})$ works (and with L2 regularization the representer theorem gives the span form for the *optimum* regardless of the optimizer).
- [x] **E197** (fixed: valid (valid if some feature map exists), mistakes (checking a kernel on one dataset)) `c101` ❓ Definition as written ("$K$ is a valid kernel if $\phi$ such that …") is missing the quantifier: $K$ is a valid kernel iff **there exists** a feature map $\phi$ with $K(x,z)=\langle\phi(x),\phi(z)\rangle$ for all $x,z$.
- [x] **E198** (fixed: trick (kernel least squares keeps every training input), dual and kernel-svm (only support vectors; O(n_SV d) per prediction), mistakes) `c101` 🕳️ "need to look at training data at test time" is right for this kernelized least-squares model (all $\beta_i$ generally non-zero); worth adding that for SVMs only the support vectors ($\alpha_i \neq 0$) are kept, which is what makes SVM prediction cheaper.
- [x] **E199** (fixed: valid (the transformation is usually nonlinear; the model is linear in the features), intuition) `c102` ⚠️ [medium] "instead of choosing the linear transformations of $x$" → the feature map $\phi$ is in general a *non-linear* transformation; the model is linear in $\phi(x)$, not in $x$.
- [x] **E200** (fixed: trick and valid (K = Phi Phi^T; X X^T only for the linear kernel; i, j = 1, ..., n), mistakes) `c102` ⚠️ [medium] "$(n\times d)\cdot(d\times n)=n\times n$" is the Gram matrix $XX^T$ of the *linear* kernel only; in general $K=\Phi\Phi^T$ with $\Phi\in\mathbb{R}^{n\times p}$ (rows $\phi(x^{(i)})^T$). Also "$i,j=n$" should read $i,j=1,\dots,n$.
- [x] **E201** (fixed: valid (symmetric and PSD, one-line proof; Mercer's theorem both directions in a box; finite-set construction asserted), mistakes) `c102` 🕳️ Only necessity is stated, and symmetry is omitted. Mercer's theorem: $K$ is a valid kernel **iff** for every finite set $\{x^{(1)},\dots,x^{(n)}\}$ the kernel matrix is **symmetric** PSD — sufficiency is what is used in practice to prove a kernel is valid. (c103 moves on without stating it.)
- [x] **E202** (fixed: valid (feature map of (x^T z + c)^2 with every cross term; two-input version checked by hand and asserted), mistakes) `c103` ❓ The $p=2$ feature map as drawn shows only $c$, $\sqrt{2c}\,x_i$ and squares $x_i^2$. It must also contain every cross term $x_ix_j$ ($i\neq j$), or $\sqrt2\,x_ix_j$ for $i<j$: $(x^Tz+c)^2=\sum_{i,j}(x_ix_j)(z_iz_j)+\sum_i(\sqrt{2c}x_i)(\sqrt{2c}z_i)+c^2$. The "⋮" between $x_1^2$ and $x_d^2$ probably stands for them (CS229 orders them $x_1x_1, x_1x_2,\dots,x_dx_d$); make this explicit in the book.
- [x] **E203** (fixed: trick (cost table; kernels trade p for n^2; 80 GB at n = 1e5), practical (scale demo, Nystrom and random features), mistakes) `c103` ⚠️ [medium] The cost argument is muddled. Kernel GD costs $O(n^2 d)$ to build $K$ plus $O(n^2)$ per iteration; closed-form kernel ridge costs $O(n^3)$, and $O(n^2)$ memory; prediction costs $O(n\,d)$, or $O(\#SV\cdot d)$ for an SVM. Linear regression with explicit features costs $O(nd)$ per iteration and $O(d)$ per prediction. The real limitation is the **quadratic-to-cubic scaling in $n$**. "Not used in practical situations" is overstated: SVMs and GPs are standard on small and medium datasets, and Nyström or random Fourier features scale them up.
- [x] **E204** (fixed: rbf (derivation box: Taylor series gives one feature per power; asserted by truncating at 40 terms)) `c103` ❓ "$\phi$ → infinite dimension vector?" Yes: the RBF kernel's feature map is infinite-dimensional (Taylor-expand $\exp(x^Tz/\sigma^2)$). The question mark can be dropped.

Issues flagged in the transcripts without an E-id (resolved here too):

- [x] **N1** (fixed: feature-maps (theta in R^p)) `c096` Notation "$\theta:\mathbb{R}^p$" → $\boldsymbol\theta \in \mathbb{R}^p$.
- [x] **N2** (fixed: trick (the representation holds for any p; storing beta wins when p >> n)) `c097` Notation: "$\theta\,\phi(x^i)$" → $\boldsymbol\theta^\top\phi(\mathbf{x}^{(i)})$; "p ≫ n" is when storing β beats storing θ, but the span representation holds for any p.
- [x] **N3** (fixed: trick (the two rescuing facts: precompute the Gram matrix, cheap inner products)) `c099` Cost detail: each $\beta_i$ needs $n$ inner products of $p$-dimensional vectors, so the saving only comes from precomputing the Gram matrix.
- [x] **N4** (fixed: trick (inner product of whole vectors; the cubic expansion stops at the cube; K: R^d x R^d -> R)) `c100` Notation $\langle x_i, z_i\rangle$ → $\langle \mathbf{x}, \mathbf{z}\rangle$; the cubic expansion stops at the cube (no "+ …"); $K:\mathbb{R}^d\times\mathbb{R}^d\to\mathbb{R}$.
- [x] **N5** (fixed: trick (simultaneous update, matrix form), code (kernels-svm-kernel-gd), mistakes) `c100` The β update must be simultaneous (batch): $\boldsymbol\beta := \boldsymbol\beta + \alpha(\mathbf{y} - \mathbf{K}\boldsymbol\beta)$; updating in place is a different scheme.
- [x] **N6** (fixed: valid (1 + s + s^2 + s^3 vs (1 + s)^3 = 1 + 3s + 3s^2 + s^3), mistakes) `c100` The usual polynomial kernel $(\mathbf{x}^\top\mathbf{z}+c)^k$ has a feature map with *scaled* monomials, not the unweighted $1+s+s^2+s^3$ derived here; both are valid, but they aren't the same kernel.
- [x] **N7** (fixed: trick (cost table), kernel-svm (support vectors grow with n), practical (scale demo; Nystrom, random Fourier features)) `c100` The flip side: $O(n^2)$ memory, $O(n^2 d)$ to build the Gram matrix, $O(n^2)$ per step; remedies (Nyström, random features); $O(nd)$ per prediction.

## Atoms from the notes (step 2)

Status after drafting (step 7): ✅ included (section) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id).

| # | Page | Atom | Planned section | Status |
|---|---|---|---|---|
| A01 | c095 | Kernel methods: a way to deal with non-linearity | intuition, how › feature-maps || ✅ intuition, how › feature-maps |
| A02 | c095 | Figure: 1-D data that rise, level off, dip and rise again; a cubic curve through them; "cubic polynomial is needed, LR will not work" (kernel use case) | how › feature-maps (figure) || 🛠 E193 how › feature-maps (fig-kernels-svm-cubic, redrawn: straight line vs cubic) |
| A03 | c095 | Model $h_\theta(x) = \theta_0 + \theta_1 x + \theta_2 x^2 + \theta_3 x^3$ | how › feature-maps || ✅ how › feature-maps |
| A04 | c095 | Linear in $\theta$, non-linear in $x$; we can still fit a linear model because we optimize in the parameter space | how › feature-maps || ✅ how › feature-maps |
| A05 | c095 | Feature map $\phi(x) = (1, x, x^2, x^3)$, $\phi: \mathbb{R} \to \mathbb{R}^4$ | how › feature-maps || ✅ how › feature-maps (with a worked value at x = 2) |
| A06 | c095 | Boxed: $h_\theta(x) = \theta^\top\phi(x)$, still linear in $\theta$ and in $\phi(x)$ | how › feature-maps || ✅ how › feature-maps |
| A07 | c096 | The original data $(x^{(i)}, y^{(i)})$ becomes a new dataset $(\phi(x^{(i)}), y^{(i)})$ | how › feature-maps || ✅ how › feature-maps |
| A08 | c096 | Linear regression on the new data: loss $\frac{1}{2}\sum_i (y^{(i)} - \theta^\top\phi(x^{(i)}))^2$ | how › feature-maps || ✅ how › feature-maps (half the sum, as in the notes; the 1/n of linear-models explained) |
| A09 | c096 | Gradient descent update $\theta := \theta + \alpha\sum_i (y^{(i)} - \theta^\top\phi(x^{(i)}))\phi(x^{(i)})$ ("gradient term") | how › feature-maps || ✅ how › feature-maps (eq-kernels-svm-feature-gd; eta for the notes' alpha, since alpha is the dual variable) |
| A10 | c096 | Example: $\mathbf{x} \in \mathbb{R}^2$, "quadratic kernel" $(x_1, x_2, x_1^2, x_2^2, x_1x_2)$, "$\mathbb{R}^2 \to \mathbb{R}^6$" | how › feature-maps || 🛠 E194 how › feature-maps, mistakes |
| A11 | c096 | General case: $\phi: \mathbb{R}^d \to \mathbb{R}^p$ (feature map), $\theta: \mathbb{R}^p$ | how › feature-maps || 🛠 N1 how › feature-maps |
| A12 | c096 | Problem: $p$ can become very large | how › feature-maps || ✅ how › feature-maps |
| A13 | c096 | "Cubic kernel" on $\mathbb{R}^d$: $1 + d + d^2 + d^3$ terms; boxed $p = 1 + d + d^2 + d^3$ | how › feature-maps || 🛠 E195 how › feature-maps (table of both counts), mistakes |
| A14 | c097 | Cost: each gradient step is $O(p)$ per example, then a sum: $O(np)$ per step, "very high" | how › feature-maps, how › trick || ✅ how › feature-maps (10^12 operations and 13 TB for d = 1000, n = 10,000, asserted) |
| A15 | c097 | Kernel trick: to make it computationally efficient | how › trick || ✅ how › trick |
| A16 | c097 | Boxed: $\theta = \sum_i \beta_i\phi(x^{(i)})$, $\beta_i \in \mathbb{R}$ | how › trick || ✅ how › trick (eq-kernels-svm-span) |
| A17 | c097 | If $p \gg n$, store $\beta$ ($n$ numbers) instead of $\theta$ ($p$ numbers) | how › trick || 🛠 N2 how › trick |
| A18 | c097 | Intuition: $\alpha$ times the residual is a scalar, so each step adds a combination of the $\phi(x^{(i)})$ | how › trick || ✅ how › trick |
| A19 | c097 | Proof by induction; base case $\theta = 0 = \sum_i 0 \cdot \phi(x^{(i)})$ | how › trick (derivation) || ✅ how › trick (derivation box) |
| A20 | c097 | Iteration 1: $\theta = \sum_i \alpha y^{(i)}\phi(x^{(i)})$, so $\beta_i = \alpha y^{(i)}$ | how › trick (derivation) || ✅ how › trick (derivation box) |
| A21 | c098 | Induction step: if $\theta = \sum_i \beta_i\phi(x^{(i)})$ at step $t$, the new $\beta_i = \beta_i + \alpha(y^{(i)} - \theta^\top\phi(x^{(i)}))$, a scalar | how › trick (derivation) || ✅ how › trick (derivation box) |
| A22 | c098 | Note: the initialization of $\theta$ has to be zero for this to work | how › trick || 🛠 E196 how › trick (derivation box), Q12 follow-up |
| A23 | c098 | Now we maintain $\beta$ only: $p$ parameters become $n$ parameters | how › trick || ✅ how › trick |
| A24 | c098 | The new $\beta$ must depend on the old $\beta$, not on the old $\theta$, or it defeats the purpose | how › trick || ✅ how › trick |
| A25 | c098 | $\beta_i := \beta_i + \alpha(y^{(i)} - \theta^\top\phi(x^{(i)}))$ still has a $p$-dimensional $\theta^\top\phi$ ("doesn't help") | how › trick || ✅ how › trick |
| A26 | c099 | Substitute $\theta = \sum_j \beta_j\phi(x^{(j)})$: $\beta_i := \beta_i + \alpha(y^{(i)} - \sum_j \beta_j\langle\phi(x^{(j)}), \phi(x^{(i)})\rangle)$ | how › trick || ✅ how › trick (eq-kernels-svm-beta-update) |
| A27 | c099 | The inner products are still $p$-dimensional, so no time saved yet ($O(np)$) | how › trick || 🛠 N3 how › trick |
| A28 | c099 | "The magic" (1): the inner products don't change over iterations, so precompute them once | how › trick || ✅ how › trick |
| A29 | c099 | (2): the inner products are often fast, computed without forming $\phi(x)$ | how › trick || ✅ how › trick |
| A30 | c099 | Not every $\phi$ has a fast inner product; we choose $\phi$ so that it does | how › trick || ✅ how › trick |
| A31 | c099 | Setup: $\langle\phi(x), \phi(z)\rangle = (1, x_1, \dots, x_d, x_1^2, \dots)\cdot(1, z_1, \dots, z_d, z_1^2, \dots)$ | how › trick || ✅ how › trick |
| A32 | c100 | Expansion: $1 + \sum_i x_iz_i + \sum_{i,j}(x_ix_j)(z_iz_j) + \sum_{i,j,k}(x_ix_jx_k)(z_iz_jz_k)$ | how › trick || 🛠 N4 how › trick (the double sum factored step by step) |
| A33 | c100 | The sums factor: $= 1 + \langle x, z\rangle + \langle x, z\rangle^2 + \langle x, z\rangle^3$, $O(d)$ instead of $O(p)$ ("wow") | how › trick, example || ✅ how › trick (1 + 5 + 25 + 125 = 156 for x = (1, 2), z = (3, 1), checked against the 15-entry map) |
| A34 | c100 | Kernel function $K(x, z) = \langle\phi(x), \phi(z)\rangle$, $K: \mathbb{R}^d \cdot \mathbb{R}^d \to \mathbb{R}$ | how › trick || 🛠 N4 how › trick |
| A35 | c100 | Kernel method, step 1: precompute $K(x^{(i)}, x^{(j)})$ for all pairs, $O(d)$ each, $O(n^2 d)$ in total | how › trick || ✅ how › trick (the three-step algorithm) |
| A36 | c100 | Step 2: initialize $\beta = 0 \in \mathbb{R}^n$ | how › trick || ✅ how › trick |
| A37 | c100 | Step 3: loop $\beta_i := \beta_i + \alpha(y^{(i)} - \sum_j \beta_j K(x^{(i)}, x^{(j)}))$ for every $i$ | how › trick, code || 🛠 N5 how › trick, code (kernels-svm-kernel-gd: identical predictions to explicit GD at every step), mistakes |
| A38 | c100 | Cost: $O(n)$ per $\beta_i$, times $n$: $O(n^2)$ per step, $O(n^2 T)$ for $T$ steps; "no $p$ involved now" | how › trick || ✅ how › trick (cost table) |
| A39 | c101 | The whole algorithm uses only inner products | how › trick || ✅ how › trick |
| A40 | c101 | Test time: $\theta^\top\phi(x) = \sum_i \beta_i K(x^{(i)}, x)$ | how › trick || ✅ how › trick (eq-kernels-svm-kernel-prediction) |
| A41 | c101 | At test time we still need the training data, unlike earlier methods | how › trick, how › dual || 🛠 E198 how › trick, how › dual, mistakes |
| A42 | c101 | "$K$ is a valid kernel if $\phi$ such that $K(x, z) = \langle\phi(x), \phi(z)\rangle$" | how › valid || 🛠 E197 how › valid, mistakes |
| A43 | c101 | Kernel trick: in kernel methods (kernel SVM, kernel ridge regression) the feature map appears only inside inner products; a kernel that computes them directly means you never build or store $\phi$ | how › trick || ✅ how › trick (the kernel trick stated in bold; least squares, SVMs, ridge, logistic regression, kernel PCA) |
| A44 | c101 | Figure: an arrow from $K(x, z)$ up to $\langle\phi(x), \phi(z)\rangle$: one replaces the other | how › trick || ✂️ cut (a schematic arrow; the definition K(x, z) = <phi(x), phi(z)> and the bold statement of the trick carry it) |
| A45 | c102 | "Instead of choosing the linear transformations of $x$, we choose the best kernel function directly", computed in $d$ dimensions | how › valid || 🛠 E199 how › valid, intuition |
| A46 | c102 | Polynomial kernel $K(x, z) = (x \cdot z + c)^p$: no need to expand to higher dimensions | how › valid || ✅ how › valid (eq-kernels-svm-poly; degree written k, since p is the feature count) |
| A47 | c102 | How do we know a kernel is valid? | how › valid || ✅ how › valid |
| A48 | c102 | Kernel matrix $K \in \mathbb{R}^{n \times n}$ for $n$ points; "$(n \times d)\cdot(d \times n) = n \times n$" | how › valid || 🛠 E200 how › valid, mistakes |
| A49 | c102 | Boxed: $K_{ij} = K(x^{(i)}, x^{(j)})$, "$i, j = n$" | how › valid || 🛠 E200 how › trick (i, j = 1, ..., n) |
| A50 | c102 | Theorem (necessary condition): if $K$ is a valid kernel, then for all $x^{(1)}, \dots, x^{(n)}$ the kernel matrix is PSD | how › valid || 🛠 E201 how › valid (Mercer's theorem callout and box), mistakes |
| A51 | c103 | Polynomial kernel $(\langle x, z\rangle + c)^p$: feature map for $p = 2$ drawn as $(c, \sqrt{2c}\,x_1, \sqrt{2c}\,x_2, \dots, x_1^2, \dots, x_d^2)$ | how › valid, example || 🛠 E202 how › valid (all cross terms; numbers for two inputs), mistakes |
| A52 | c103 | Gaussian kernel $K(x, z) = \exp(-\lVert x - z\rVert_2^2/(2\sigma^2))$ | how › rbf || ✅ how › rbf (eq-kernels-svm-rbf, with sigma and gamma; fig-kernels-svm-rbf) |
| A53 | c103 | "$\phi$: an infinite-dimensional vector?" | how › rbf || 🛠 E204 how › rbf (derivation box) |
| A54 | c103 | Why kernels are used less: the cost drops from order $p$ to $n$ ($O(n^2)$), but vanilla regression is $O(n)$, so SVMs and other kernel methods are "not used in practical situations" | how › trick (cost), practical › scale || 🛠 E203 how › trick (cost paragraph), practical › scale, mistakes |
| A55 | c103 | A kernel forces one transformation on all the data; a neural net also computes $\phi(x)$, but parameterized by $W$, so it learns which transformation to use | practical › scale, compare || ✅ practical › scale (fixed kernel vs learned features, closing paragraph), compare |

## Outline (step 3)

The notes run: feature maps (c095–c096) → the cost of explicit features → the kernel trick for least squares by gradient descent, with the induction proof (c097–c099) → the cubic kernel in $O(d)$ and the kernelized algorithm (c100) → prediction and the definition of a kernel (c101) → the polynomial kernel and the PSD condition (c102) → the polynomial feature map, the Gaussian kernel and why kernels are used less (c103). The notes stop before support vector machines (the next page starts neural networks), so the SVM half of the chapter is new. The chapter keeps the notes' order for kernels, then builds the SVM: margin → hard margin → soft margin → hinge loss → dual → kernel SVM, so the dual can reuse the kernel machinery.

| Section | Content |
|---|---|
| header | why interviewers ask, objectives, prerequisites |
| `short` | the 60-second answer: max-margin classifier, support vectors, kernel trick, C and gamma, scaling, when to use |
| `intuition` | two pictures: points on a line that no threshold separates, lifted onto a parabola (feature map); many separating lines, one widest street (margin) |
| `how` › `feature-maps` | the notes' cubic example (figure); linear in θ, not in x (E193); φ and the new dataset; least squares and its GD update; the 2-D quadratic map (E194); how fast p grows (E195, table); cost O(np) |
| `how` › `trick` | θ stays in the span (derivation by induction, E196); β update; substituting θ; precomputing inner products; the cubic inner product in O(d); kernel K; the algorithm and its cost; vectorized simultaneous update (N5); prediction (E198); the kernel trick stated; kernel ridge regression (closed form); implicit regularization link; cost table (E203) |
| `how` › `valid` | the polynomial kernel and its feature map with cross terms (E202, N6); valid kernel definition (E197); Gram matrix K = ΦΦᵀ (E200); PSD proof; Mercer's theorem, both directions (E201); building new kernels (closure rules); an invalid kernel shown numerically |
| `how` › `rbf` | Gaussian kernel, σ and γ; similarity reading; infinite feature map (E204, derivation); positive definite Gram matrix; what γ does (figure: kernel ridge fits); other kernels (Laplacian, string/graph kernels briefly) |
| `how` › `margin` | labels in {−1, +1}; functional vs geometric margin; distance to a hyperplane (derivation); max-min margin → minimize ½‖w‖²; the street; hard-margin primal (convex QP); why maximize the margin (robustness, capacity box); implicit regularization of logistic regression (→ generalization) |
| `how` › `soft` | slack variables; reading ξ; C; Σξ bounds the training mistakes (figure: small vs large C) |
| `how` › `hinge` | ξ at the optimum is the hinge; SVM = L2-regularized hinge loss, λ = 1/(nC); loss figure (0-1, hinge, squared hinge, log loss); hinge vs log loss (→ linear-models): sparsity, probabilities, what each estimates (Lin 2002); subgradient |
| `how` › `dual` | Lagrangian; stationarity; substitution, step by step; dual problem; strong duality and KKT; support vectors; b; prediction from dot products; soft-margin dual (box constraint) and the three kinds of points; why the dual matters; leave-one-out bound |
| `how` › `kernel-svm` | kernelized dual and prediction; PSD needed for a convex dual; RBF SVM as a sum of bumps (figure: C × γ grid with support vectors); prediction cost O(#SV d); RKHS and the representer theorem (box); SMO and LIBSVM (box) |
| `how` › `svr` | ε-insensitive loss, the tube, primal and dual briefly, support vectors outside the tube (figure) |
| `example` | hard-margin SVM on six points by hand (w, b, margin, α, KKT); the polynomial kernel by hand; checked in code |
| `code` | from scratch: kernel GD for least squares (the notes' algorithm) vs explicit features; the SVM dual with SciPy vs `SVC`; a linear SVM by subgradient descent (Pegasos) vs `LinearSVC`; scikit-learn: pipeline with scaling and a grid over C and γ |
| `practical` | C and γ, tuning ranges, `gamma="scale"`; scaling (demo on the wine data); multi-class (one-vs-one in `SVC`, one-vs-rest in `LinearSVC`); probabilities (Platt, → metrics); class imbalance; `SVC(kernel="linear")` vs `LinearSVC`; scale: costs, #SV growth, Nyström and random features (demo), when to choose something else (c103 argument corrected); In production |
| `compare` | kernel SVM vs linear SVM vs logistic regression vs gradient boosting vs neural nets |
| `questions` | 12 graded questions |
| `mistakes` | errors from the notes worth teaching |
| `cheatsheet`, `reading` | |

## Must add (not in the notes)

- [x] Labels in $\{-1, +1\}$; functional and geometric margins; distance from a point to a hyperplane
- [x] The hard-margin SVM: max-min margin, the scaling argument, $\min \frac{1}{2}\lVert\mathbf{w}\rVert^2$ subject to $y^{(i)}(\mathbf{w}^\top\mathbf{x}^{(i)} + b) \geq 1$; convexity and uniqueness; why a wide margin helps
- [x] The soft margin: slack variables, $C$, what each kind of slack means
- [x] The hinge loss; the SVM as L2-regularized hinge-loss minimization ($\lambda = 1/(nC)$); comparison with log loss (link to `linear-models`), without re-teaching logistic regression
- [x] The dual: Lagrangian, stationarity, substitution, KKT conditions, support vectors, computing $b$; soft-margin box constraints; kernelizing the dual; prediction from the support vectors only
- [x] $C$ and $\gamma$; tuning on a log scale (link to `model-evaluation`); why scaling matters (link to `features`)
- [x] SVR, briefly: ε-insensitive loss and the tube
- [x] Practical scale: kernel SVMs vs `LinearSVC`, Nyström and random Fourier features, support-vector counts
- [x] SVM scores are distances, not probabilities; Platt scaling lives in `metrics-imbalance`
- [x] The maximum-margin line and implicit regularization (link to `generalization`); the RBF SVM of the one-standard-error figure (link to `model-evaluation`)
- [x] Kernel ridge regression (closed form) and the representer theorem, so the notes' GD derivation connects to the regularized optimum
- [x] Mercer's theorem in both directions; closure rules for building kernels; the RBF feature map
- [x] Cross-link to kernel PCA in `dim-reduction`

## Audit (step 7)

55 atoms: 35 ✅ included, 19 🛠 corrected, 1 ✂️ cut (A44, a schematic arrow that the definition and the bold statement of the trick replace), 0 🔀 moved. All 12 E-ids and the 7 unnumbered transcript issues (N1–N7) are resolved, and every must-add item is in the chapter. Coverage: 100%.
