# Coverage: Linear algebra & the multivariate Gaussian (`linalg-mvn`)

Every item from the notes must end up resolved: ✅ included (§) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id). See CLAUDE.md, steps 2 and 7.

## Errata to resolve

- [x] **E169** (fixed: covariance ($-1 \leq \rho \leq 1$, proved with Cauchy–Schwarz), mistakes) `c080` ⚠️ [high] "$0 \le$ corr $\le 1$" → $-1 \le \rho \le 1$ (negative correlation exists; c079's own example has Cov = −1).
- [x] **E170** (fixed: covariance (@eq-linalg-mvn-covmat as an expectation; the sample version divides by $n - 1$ or $n$), mistakes) `c080` ⚠️ [high] $\mathrm{Cov}(z)=\sum_i (x_i-\bar x)(x_i-\bar x)^T$ → for the random vector, $\mathrm{Cov}(z)=E[(z-\mu)(z-\mu)^T]=\Sigma$; the data estimate is $\hat\Sigma=\frac{1}{n-1}\sum_{i=1}^n (x_i-\bar x)(x_i-\bar x)^T$ (or $\frac1n$ for the MLE). The normalization is missing and $z$ is mixed with data points $x_i$.
- [x] **E171** (fixed: covariance (the mean vector averages columns: $(2.25, 2.75, 3.25)$), mistakes) `c081` ⚠️ [high] "$\bar x_1 = (1+2+3)/3 = 2.25$" — $(1+2+3)/3 = 2$. The 2.25 is the mean of *feature 1* over the four samples, $(1+2+2+4)/4$; the mean vector is $\bar x=(2.25, 2.75, 3.25)$, which is what $x_1-\bar x$ actually uses. Subscripts mix sample index ($x_1$ = row 1) and feature index ($\bar x_1$ = column-1 mean).
- [x] **E172** (fixed: covariance (all four outer products summed, then divided; both results shown), mistakes) `c081` ⚠️ [high] "sum these matrices" → also divide: $\hat\Sigma=\frac{1}{n-1}\sum_{i=1}^{4}(x_i-\bar x)(x_i-\bar x)^T$ (or $\frac1n$ for the MLE), and there are four samples ($x_2, x_3$ **and** $x_4$). For this X the sample covariance is $\begin{bmatrix}1.583&1.083&0.583\\1.083&0.917&0.750\\0.583&0.750&0.917\end{bmatrix}$ (÷n: $\begin{bmatrix}1.1875&0.8125&0.4375\\0.8125&0.6875&0.5625\\0.4375&0.5625&0.6875\end{bmatrix}$).
- [x] **E173** (fixed: matrices (outer product vs Hadamard), covariance (one example's contribution, not a covariance), mistakes) `c081` ⚠️ [medium] ⊙ normally means the element-wise (Hadamard) product; the outer product is $(x_1-\bar x)(x_1-\bar x)^T$ (or ⊗). One sample's outer product is only its contribution to Σ, not "the covariance matrix of $x_1$"; its diagonal entries are squared deviations, not Var($x_1$), Var($x_2$), Var($x_3$) (which also re-uses $x_1..x_3$ as feature names). Full outer product here: $\begin{bmatrix}1.5625&0.9375&0.3125\\0.9375&0.5625&0.1875\\0.3125&0.1875&0.0625\end{bmatrix}$.
- [x] **E174** (fixed: mvn (table: $\sigma^2\mathbf{I}$ is isotropic, $\mathbf{I}$ its special case)) `c082` ❓ Isotropic/spherical means $\Sigma=\sigma^2 I$ (equal variances, not necessarily 1); $\Sigma=I$ is the special case for standardized features. Text is fine; the example is the special case.
- [x] **E175** (fixed: mvn (restricting is a strong assumption; shrinkage as the gentler fix), covariance) `c082` ❓ "Identity cov. as regularization": fixing $\Sigma=I$ throws the covariance away (GDA becomes a nearest-class-mean classifier with Euclidean distance) — a strong bias. Practical regularization is shrinkage $\hat\Sigma_\lambda=(1-\lambda)\hat\Sigma+\lambda\,\tfrac{\mathrm{tr}\hat\Sigma}{d}I$ (Ledoit–Wolf, regularized DA) or a diagonal Σ (→ Gaussian Naive Bayes).
- [x] **E176** (fixed: mvn (a shared covariance gives a linear boundary and a logistic posterior; link to generative-classifiers)) `c082` 🕳️ Shared Σ is more than "for simplicity": shared Σ ⇒ linear decision boundary (LDA) and $P(y{=}1|x)$ is exactly a logistic function of $x$; class-specific $\Sigma_k$ ⇒ quadratic boundary (QDA). The parameter list here omits $\phi$; c083 adds it.
- [x] **E265** (fixed: covariance (the problem is rank $\leq n - 1$, not 'more parameters than equations')) `c129` ⚠️ [medium] "one parameter for each d … more parameters than equations ⇒ zillions of models" is not the real failure. A full covariance has $d(d+1)/2$ parameters, and the concrete problem (the one this page is heading toward with $\Sigma$ and rank) is that for $n \le d$ the MLE $\Sigma = \frac1n\sum_i (x^{(i)}-\mu)(x^{(i)}-\mu)^T$ is a sum of $n$ rank-1 terms (rank $\le n-1$ after centering), hence singular: $|\Sigma| = 0$, $\Sigma^{-1}$ does not exist, and the Gaussian density is degenerate (likelihood → ∞ on the affine subspace spanned by the data).
- [x] **E266** (fixed: rank (row reduction in two steps; the reduced form keeps the 2 of the dependent column; rank 4, and 3 with $-3$)) `c129` ⚠️ [medium] Row-reduction example: column 2 = 2 × column 1, and row operations preserve column dependencies, so no row-reduction can produce the displayed $[I_4\,|\,0]$ (that is the rank normal form, which also needs column operations). With entry (4,4) = 3 the RREF is $\begin{bmatrix}1&2&0&0&0\\0&0&1&0&0\\0&0&0&1&0\\0&0&0&0&1\end{bmatrix}$ and rank = 4 (as stated). If the entry is actually −3, rows 3 and 4 become dependent after elimination and the rank is 3.
- [x] **E267** (n/a here: factor analysis, PPCA and VAEs are in dim-reduction and autoencoders-vae) `c129` ❓ "PCA is a special case of FA": true for *probabilistic* PCA, which is FA with isotropic noise $\Psi = \sigma^2 I$ (classical PCA is its $\sigma^2\to 0$ limit); plain PCA is not a latent-variable model. "Not used in modern ML" is an opinion — FA is still standard in psychometrics/social science.
- [x] **E268** (fixed: covariance (data matrix $n \times d$, covariance $d \times d$), mistakes) `c130` ⚠️ [high] "$\Sigma = n\times d$ matrix" → the *data matrix* $X$ is $n\times d$; the covariance $\Sigma$ is $d\times d$ (the page itself says so further down).
- [x] **E269** (fixed: mvn (the density walked through term by term), mistakes) `c130` ⚠️ [high] Gaussian density written as $\frac{1}{2\pi|\Sigma|^{1/2}}\exp\big((x-\mu)^T\Sigma^{-1}(x-\mu)\big)$ → $\frac{1}{(2\pi)^{d/2}|\Sigma|^{1/2}}\exp\big(-\tfrac12(x-\mu)^T\Sigma^{-1}(x-\mu)\big)$. The missing $-\tfrac12$ makes the "density" blow up away from the mean; $2\pi$ is only right for $d=2$.
- [x] **E270** (fixed: rank ('at most'), mistakes) `c130` ⚠️ [medium] "rank of a matrix **is** min(#rows, #cols)" → rank is **at most** $\min(\text{rows},\text{cols})$ (the page states this correctly on c129). Likewise $\operatorname{rank}(AB)\le\min(\operatorname{rank}A,\operatorname{rank}B)$ is an upper bound. In the example the centered vectors are $\pm[1.5,1.5,1.5]$, so $\operatorname{rank}(\Sigma)=1=n-1$.
- [x] **E271** (fixed: inverse ($(-1)^{i + j}$, a checkerboard), mistakes) `c130` ⚠️ [medium] Cofactor written $(-1)^{m\cdot n}M^{m\cdot n}$ → $C_{mn} = (-1)^{m+n}M_{mn}$, where $M_{mn}$ is the minor (determinant with row $m$ and column $n$ deleted). Also $1/n$ is dropped from $\Sigma$ (harmless for rank).
- [x] **E272** (fixed: covariance (rank $\leq n - 1 < d$; determinant 0, no inverse), mistakes) `c130` 🕳️ The line "Rank(Σ) ≤ min(n,d) < d" should be "≤ n − 1 < d" (centering), which is what the worked example concludes; and the punchline for the Gaussian is that $|\Sigma| = 0$ makes $\frac{1}{|\Sigma|^{1/2}}$ infinite and $\Sigma^{-1}$ undefined.
- [x] **E273** (fixed: determinant (onto a line, not a point), mistakes) `c131` ⚠️ [medium] "$\begin{bmatrix}1&2\\2&4\end{bmatrix}$ compresses the area to a single point" → it squashes the plane onto a **line** (the span of $(1,2)$), which is what the sketch shows; area → 0 so det = 0. Only the zero matrix collapses everything to a point.
- [x] **E274** (fixed: mvn, mistakes (as E269)) `c131` ⚠️ [high] Same Gaussian density error as c130: missing $-\tfrac12$ in the exponent and $(2\pi)^{d/2}$ normalizer.
- [x] **E275** (fixed: determinant (signed: the sign says whether orientation flips)) `c131` ❓ "determinant = how the transformation changes the area of unit vectors" → more precisely the *signed* factor by which areas (volumes in $d$-D) scale, e.g. the unit square spanned by $\hat i,\hat j$ maps to area $|\det|$; a negative sign means orientation flips.
- [x] **E276** (fixed: covariance (diagonal or isotropic, shrinkage, jitter, factor analysis), mvn (degenerate Gaussians)) `c131` 🕳️ "By making Σ full rank" — CS229's concrete fixes are restricting $\Sigma$ to diagonal or $\sigma^2 I$, or the factor-analysis structure $\Sigma = \Lambda\Lambda^T + \Psi$ (diagonal $\Psi \succ 0$); none is named here.
- [x] **E277** (fixed: eigen (the rotation axis is a special case), mistakes) `c132` ⚠️ [medium] "If you've found the eigenvector for a transformation, you've found the axis of rotation" → true only when the transformation **is a 3-D rotation** (the axis is the eigenvector with eigenvalue 1). For a general map, eigenvectors are just invariant directions.
- [x] **E278** (fixed: eigen (no real eigenvectors for a rotation, a plane of them for $2\mathbf{I}$, too few for a shear)) `c132` ❓ "These are the only vectors that remain on their span" → precisely: every nonzero vector on those two lines (each eigenspace minus 0) stays on its span; the example has two distinct eigenvalues, so there are exactly two such lines. A matrix can have no real eigenvectors (2-D rotation) or a whole plane of them (scalar multiple of $I$).
- [x] **E279** (fixed: eigen ($(\mathbf{A} - \lambda\mathbf{I})\mathbf{v} = \mathbf{0}$; left eigenvectors), mistakes) `c133` ⚠️ [high] Factoring step written $\vec v\cdot(A-\lambda I) = \vec 0$ → must be $(A-\lambda I)\,\vec v = \vec 0$. Matrix products don't commute; $\vec v^{T}(A-\lambda I) = 0$ would define a *left* eigenvector.
- [x] **E280** (fixed: eigen (a matrix–vector product; the vector stays on its line and can flip), mistakes) `c133` ⚠️ [medium] "taken **dot product** with" → it is the matrix–vector product $A\vec v$, not a dot product. And "different magnitude or dirⁿ" → the result stays on the same line; direction can only flip (λ < 0).
- [x] **E281** (fixed: eigen (both eigenvalues, 1 and 4, with eigenvectors $(-2, 1)$ and $(1, 1)$)) `c133` ⚠️ [medium] The example is incomplete: $\det(A-\lambda I) = (2-\lambda)(3-\lambda) - 2 = \lambda^2 - 5\lambda + 4 = (\lambda-1)(\lambda-4)$, so the eigenvalues are **λ = 1 and λ = 4** (eigenvectors $(-2,1)$ and $(1,1)$). Only λ = 1 is given.
- [x] **E282** (fixed: eigen (dependent columns, equivalently determinant zero)) `c133` ❓ "Squeezes the space into lower dimension like bunch of linearly dependent transformations" → precisely: $A-\lambda I$ has linearly dependent **columns** (a nontrivial null space), which is equivalent to $\det(A-\lambda I) = 0$.
- [x] **E283** (fixed: diagonalization ($\mathbf{P}^{-1}\mathbf{A}\mathbf{P} = \operatorname{diag}(3, 2)$ evaluated; needs $n$ independent eigenvectors)) `c134` 🕳️ The product is never evaluated: $P^{-1} = \begin{bmatrix}1&1\\0&1\end{bmatrix}$, $AP = \begin{bmatrix}3&-2\\0&2\end{bmatrix}$, so $P^{-1}AP = \begin{bmatrix}3&0\\0&2\end{bmatrix}$ — the eigenvalues on the diagonal, in the order of the eigenvector columns. "Always diagonal" holds only when $A$ has $n$ linearly independent eigenvectors (diagonalizable), which the page's "if you have enough eigenvectors to span the space" condition covers.
- [x] **E293** (fixed: conditional (smaller in the Loewner order, equal only when $\boldsymbol\Sigma_{12} = \mathbf{0}$, independent of the observed value)) `c138` ❓ "Smaller than Σ₁₁" → smaller **or equal** in the positive-semidefinite (Loewner) sense, $\Sigma_{11} - \Sigma_{1|2} = \Sigma_{12}\Sigma_{22}^{-1}\Sigma_{21} \succeq 0$, with equality iff $\Sigma_{12} = 0$. Worth adding that $\Sigma_{1|2}$ does not depend on the observed value $x_2$.
- [x] **E300** (fixed: matrices, spectral, mistakes) `c142` ⚠️ [high] "Symmetric: **diagonal** elements are mirror images of each other" → the **off-diagonal** elements mirror across the main diagonal ($a_{ij} = a_{ji}$); the diagonal itself is unconstrained.
- [x] **E301** (fixed: spectral (real symmetric; indices run to the matrix size; a note on Hermitian matrices)) `c142` ❓ Spectral theorem as stated needs $A$ **real** symmetric: then the eigenvalues are real and $U$ can be chosen orthonormal ($U^TU = UU^T = I$). The eigenvalue index runs to $d$ (A is $d\times d$), not $n$, which is the sample count elsewhere on these pages.
- [x] **E302** (fixed: spectral ($\alpha_k$ are numbers, $\mathbf{q}_k \in \mathbb{R}^n$, $\mathbf{Q}^\top\mathbf{q}_k = \mathbf{e}_k$)) `c143` ⚠️ [medium] Dimension labels: $\lambda_k$ and $\alpha_k$ are **scalars** ($\in\mathbb R$), only $u_k\in\mathbb R^d$; and $e_k$ is $d\times1$. The first sum's upper limit "$k$" should be $d$. The underlying point — $U^T u_k = e_k$, so $U^T x = \alpha$ — is right.
- [x] **E303** (fixed: quadratic (the top *eigenvector*; the maximum value is $\lambda_1$; max variance only when the matrix is the covariance)) `c143` ⚠️ [medium] "Direction of largest eigenvalue" → the **eigenvector** $u_1$ belonging to the largest eigenvalue; the maximum value itself is $\lambda_1$ (Rayleigh quotient), attained at $x = u_1$. It equals the max-variance direction only when $A$ is the (centred) sample covariance $\frac1n\sum_i x^{(i)}x^{(i)T}$ — not stated here.
- [x] **E304** (fixed: quadratic ($\sum_k\alpha_k^2 = 1$; sums to $n$ for an $n \times n$ matrix)) `c144` ⚠️ [medium] Constraint written $\|\alpha^2\| = 1$ → $\|\alpha\|_2 = 1$, i.e. $\sum_k\alpha_k^2 = 1$ (follows from $\|x\| = 1$ and orthonormal $U$); with it, $\sum_k\alpha_k^2\lambda_k \le \lambda_1$, equality at $\alpha = e_1$ ($x = u_1$). Sums should run to $d$, not $n$.
- [x] **E305** (fixed: vectors (@eq-linalg-mvn-basis with $\mathbf{u}_k^\top\mathbf{x}$), spectral) `c144` ⚠️ [medium] Projection coefficient written $x^{(i)}\cdot u_k^T$ → $u_k^Tx^{(i)}$ (a $1\times d$ times $d\times1$ scalar); the page's own dimension check (right margin) gets this right.
- [x] **E306** (n/a here: the truncated PCA reconstruction belongs to dim-reduction (min-error section); this chapter keeps one notation) `c144` ⚠️ [medium] Notation switch mid-page: data dimension becomes $D$ and the number of kept components becomes $d$, contradicting $u\in\mathbb R^d$ two lines earlier. The truncated reconstruction is $\hat x^{(i)} = \sum_{k=1}^{d}(u_k^Tx^{(i)})u_k = U_dU_d^Tx^{(i)}$ (for centred data, plus μ otherwise); with $d<D$ it is an approximation, not "=".
- [x] **E307** (fixed: quadratic (PCA bullet: one $\frac{1}{n}$, and the data must be centered)) `c144` ❓ $\frac1n\sum_i x^{(i)}x^{(i)T}$ is the covariance only for **mean-centred** data (preprocessing on c141); the extra $\frac1n$ written in front of $u^T$ is a duplicate.
- [x] **E315** (fixed: svd (singular *value* decomposition)) `c148` ⚠️ [high] "**Singular Vector** Decomposition" → **Singular Value Decomposition**.
- [x] **E316** (fixed: svd ('PCA is an SVD': variance $s_k^2/n$), mistakes) `c148` ⚠️ [high] Margin note "use … $S$ as eigenvalue" → the singular values are **not** the eigenvalues of the covariance: $\lambda_j = s_j^2/n$ (or $/(n-1)$). Using $s_j$ directly gives wrong explained-variance ratios. The "$V$ as eigenvector" part depends on the layout. With the margin's own convention $\Sigma \propto XX^T$ ($X$ is $d\times n$, columns = examples), the SVD $X^T = USV^T$ does put the principal directions in the columns of $V$, so that part is consistent. With the usual $n\times d$ layout (rows = examples, as in c149's code), factorize $X$ itself and take the columns of $V$ (rows of `Vt`).
- [x] **E317** (n/a here: kernel PCA is a different method, explained in dim-reduction's box; this chapter makes no such claim) `c148` ⚠️ [medium] "Instead of calculating the cov matrix you can use the kernel trick with an RBF kernel" → that is **kernel PCA**, a different (nonlinear) method: it eigendecomposes the centred $n\times n$ Gram matrix $K_{ij} = k(x^{(i)},x^{(j)})$ and does not reproduce linear PCA (only a linear kernel does). It is not a shortcut for computing ordinary PCA.
- [x] **E318** (fixed: diagonalization (needs $n$ independent eigenvectors), svd, mistakes) `c148` ⚠️ [medium] Eigendecomposition "only if $A$ is $n\times n$" → square is necessary but not sufficient; $A$ must also be **diagonalizable** ($n$ independent eigenvectors). For symmetric $A$ one gets $Q$ orthogonal, $A = Q\Lambda Q^T$.
- [x] **E319** (fixed: svd ($\mathbf{S}$ is $m \times n$ with non-negative diagonal; written $\mathbf{S}$ to avoid the clash with $\boldsymbol\Sigma$)) `c148` ❓ Σ in the SVD is an $m\times n$ *rectangular* diagonal matrix with non-negative singular values $\sigma_1\ge\sigma_2\ge\dots\ge 0$; the denominator of the variance ratio should sum over all $d$ eigenvalues (written $\lambda_n$). Also note the reused symbol: Σ = covariance in step 2, Σ = singular-value matrix in the SVD.
- [x] **E320** (fixed: svd (rows of `Vt`), practical, mistakes) `c149` ⚠️ [high] Code comment "**column** of Vt or **rows** of V represent principal components" → it is the **rows of `Vt`** (= columns of $V$) that are the principal directions. The code itself is right: `Vt[:k].T` takes the first $k$ rows and turns them into a $d\times k$ matrix.
- [x] **E321** (fixed: svd (@eq-linalg-mvn-svd-ata with $\mathbf{S}^\top\mathbf{S}$, shapes checked), mistakes) `c149` ⚠️ [medium] $A^TA = V(\Sigma\Sigma^T)V^T$ → $V(\Sigma^T\Sigma)V^T$ — for rectangular $\Sigma$ ($m\times n$), $\Sigma^T\Sigma$ is $n\times n$ and matches $V$; $\Sigma\Sigma^T$ ($m\times m$) belongs with $U$ (as correctly written for $AA^T$).
- [x] **E322** (fixed: svd (non-negative, zero when rank-deficient), mistakes) `c149` ⚠️ [medium] "$\Sigma\Sigma^T$ is **positive** eigenvalues" → **non-negative** ($\sigma_i^2 \ge 0$; zeros for rank-deficient $A$).
- [x] **E323** (fixed: svd (`full_matrices=False`, $s_k^2/n$, signs), practical) `c149` 🕳️ Practical points worth adding: use `np.linalg.svd(X_centered, full_matrices=False)` (otherwise `U` is $n\times n$); explained variance per component is `S**2 / (n - 1)`; signs of singular vectors are arbitrary (sklearn flips them for determinism).

## Atoms from the notes

Section names below are the chapter's section IDs without the `sec-linalg-mvn-` prefix. Status is filled in at the coverage audit (step 7).

| # | Page | Atom | Section | Status |
|---|---|---|---|---|
| A1 | c080 | Covariance and correlation say the same thing in a sense: how two variables move together | `covariance` | ✅ |
| A2 | c080 | Correlation $= \operatorname{Cov}(x, y)/(\sigma_x\sigma_y)$, "normalized by" $\sigma_x\sigma_y$ | `covariance` | ✅ |
| A3 | c080 | "$0 \le$ corr $\le 1$" | `covariance` | 🛠 E169 |
| A4 | c080 | Sample covariance $\sum_i (A_i - \bar A)(B_i - \bar B)/(n - 1)$ | `covariance` | ✅ |
| A5 | c080 | $\mathbf{z} \sim \mathcal{N}(\boldsymbol\mu, \boldsymbol\Sigma)$ with "$\mu \to \mathbb{R}^d$, $\Sigma = \mathbb{R}^{d \times d}$" | `mvn` | ✅ |
| A6 | c080 | $\mathbb{E}[\mathbf{z}] = \boldsymbol\mu$ | `covariance`, `mvn` | ✅ |
| A7 | c080 | $\operatorname{Cov}(\mathbf{z}) = \sum_i (\mathbf{x}_i - \bar{\mathbf{x}})(\mathbf{x}_i - \bar{\mathbf{x}})^\top$ | `covariance` | 🛠 E170 |
| A8 | c080 | "Cov of three-dimensional x gives the info, but in reality we calculate it differently" (from data, by outer products) | `covariance` | ✅ |
| A9 | c080 | Example table with columns $x_1, x_2, x_3$, each read as one 3-d vector | `covariance` | ✅ |
| A10 | c081 | Data matrix $\mathbf{X}$ ($n \times d$: rows are examples, columns features), $\mathbf{X} = [[1,2,3],[2,3,4],[2,2,2],[4,4,4]]$ | `covariance` | ✅ |
| A11 | c081 | $\mathbf{x}_1 = (1,2,3)$, $\mathbf{x}_2 = (2,3,4)$, ... are the rows | `covariance` | ✅ |
| A12 | c081 | "$\bar x_1 = (1+2+3)/3 = 2.25$" | `covariance` | 🛠 E171 |
| A13 | c081 | Centering: $\mathbf{x}_1 - \bar{\mathbf{x}} = (-1.25, -0.75, -0.25)$ | `covariance` | ✅ |
| A14 | c081 | Outer product $(\mathbf{x}_1 - \bar{\mathbf{x}})(\mathbf{x}_1 - \bar{\mathbf{x}})^\top$, $3 \times 1$ times $1 \times 3$ gives $3 \times 3$, written with $\odot$ | `matrices`, `covariance` | 🛠 E173 |
| A15 | c081 | Its diagonal labelled Var($x_1$), Var($x_2$), Var($x_3$), off-diagonal "cov." | `covariance` | 🛠 E173 |
| A16 | c081 | Do the same for every example and sum the matrices to get the overall covariance | `covariance` | 🛠 E172 |
| A17 | c082 | Multivariate Gaussian density with $(2\pi)^{d/2}\lvert\boldsymbol\Sigma\rvert^{1/2}$ as normalizing constant, determinant $\lvert\boldsymbol\Sigma\rvert$ | `mvn` | ✅ |
| A18 | c082 | Identity covariance: variance 1, no correlation between variables | `mvn` | ✅ |
| A19 | c082 | Modeling assumption: same scale and no correlation, the spherical or isotropic Gaussian | `mvn` | 🛠 E174 |
| A20 | c082 | Regularization: an identity covariance simplifies calculations and reduces overfitting in high dimensions | `mvn` | 🛠 E175 |
| A21 | c082 | GDA: $\mathbf{x} \mid y \sim \mathcal{N}(\boldsymbol\mu_y, \boldsymbol\Sigma)$, shared $\boldsymbol\Sigma$ "for simplicity", parameters $\boldsymbol\mu_0, \boldsymbol\mu_1, \boldsymbol\Sigma$ | `mvn` (link) | 🔀 → generative-classifiers (linked from `mvn`; E176 fixed there in a sentence) |
| A22 | c129 | Side note: FA rarely used in modern ML; PCA a special case of FA; VAEs a nonlinear generalization | (moved) | 🔀 → dim-reduction, autoencoders-vae (E267) |
| A23 | c129 | When $n \ll d$: "more parameters than equations, so zillions of models" | `rank`, `covariance` | 🛠 E265 |
| A24 | c129 | Key idea of FA: a simpler latent variable that captures most of the behavior | (moved) | 🔀 → dim-reduction (factor analysis) |
| A25 | c129 | Fitting one Gaussian: $\hat{\boldsymbol\mu} = \frac{1}{n}\sum_i \mathbf{x}^{(i)}$ (fine), $\hat{\boldsymbol\Sigma} = \frac{1}{n}\sum_i (\mathbf{x}^{(i)} - \boldsymbol\mu)(\mathbf{x}^{(i)} - \boldsymbol\mu)^\top$ | `mle` | ✅ |
| A26 | c129 | Rank: number of linearly independent rows (columns) | `rank` | ✅ |
| A27 | c129 | Rank can't exceed min(rows, cols) | `rank` | ✅ |
| A28 | c129 | Rank is at least 1 except for the zero matrix | `rank` | ✅ |
| A29 | c129 | Row-reduction example ($4 \times 5$ matrix, $-2r_1$, $-3r_1$, $+4r_1$, "keep doing") ending at $[\mathbf{I}_4 \mid \mathbf{0}]$, rank 4 | `rank` | 🛠 E266 |
| A30 | c130 | "$\Sigma = n \times d$ matrix" | `covariance` | 🛠 E268 |
| A31 | c130 | $\operatorname{rank}(\boldsymbol\Sigma) \le \min(n, d) < d$ is the problem | `covariance` | 🛠 E272 |
| A32 | c130 | Gaussian likelihood written $\frac{1}{2\pi\lvert\Sigma\rvert^{1/2}}\exp((x - \mu)^\top\Sigma^{-1}(x - \mu))$ | `mvn` | 🛠 E269 |
| A33 | c130 | The density needs $\boldsymbol\Sigma^{-1}$ and $\lvert\boldsymbol\Sigma\rvert$; why is $\boldsymbol\Sigma$ not full rank? | `covariance`, `inverse` | ✅ |
| A34 | c130 | Example $n = 2$, $d = 3$: $\mathbf{x}_1 = (1,2,3)$, $\mathbf{x}_2 = (4,5,6)$ | `covariance` | ✅ |
| A35 | c130 | "Rank of a matrix is min(rows, cols)" | `rank` | 🛠 E270 |
| A36 | c130 | Rank of $\mathbf{X}$ at most 2 because $n = 2$ | `covariance` | ✅ |
| A37 | c130 | Subtracting the mean introduces a linear dependency, so rank $\le n - 1$ | `covariance` | ✅ |
| A38 | c130 | Rank of a product is at most the smaller rank; so the covariance has rank $n - 1 \ll d$, not full rank | `rank`, `covariance` | ✅ |
| A39 | c130 | $\mathbf{A}^{-1} = \operatorname{adj}(\mathbf{A})/\lvert\mathbf{A}\rvert$, adjugate = cofactor matrix transposed, cofactor "$(-1)^{m \cdot n} M^{m \cdot n}$" | `inverse` | 🛠 E271 |
| A40 | c130 | A rank-deficient matrix has determinant 0: $\begin{bmatrix} a & 2a \\ c & 2c \end{bmatrix}$ has $\lvert\mathbf{A}\rvert = 2ac - 2ac = 0$ | `determinant`, `inverse` | ✅ |
| A41 | c131 | Determinant: how a transformation changes the area of the unit vectors' square | `determinant` | 🛠 E275 |
| A42 | c131 | $\operatorname{diag}(3, 2)$ turns the unit square into a $3 \times 2$ rectangle: area 6 (figure) | `determinant` | ✅ |
| A43 | c131 | "determinant = 6 times the unit area" | `determinant` | ✅ |
| A44 | c131 | $\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$: linearly dependent, "compresses the area to a single point", $\lvert D\rvert = 0$ (figure: a line) | `determinant` | 🛠 E273 |
| A45 | c131 | $\operatorname{rank}(\boldsymbol\Sigma) \le \min(n, d) \ll d$ | `covariance` | 🛠 E272 |
| A46 | c131 | Same Gaussian likelihood (no $-\frac{1}{2}$); determinant zero and $\boldsymbol\Sigma^{-1}$ undefined when not full rank | `mvn`, `covariance` | 🛠 E274 |
| A47 | c131 | Fix: make $\boldsymbol\Sigma$ full rank | `covariance`, `mvn` | 🛠 E276 |
| A48 | c131 | Eigenvector prerequisites: linear transformations and matrices, determinants, change of basis $\mathbf{A}^{-1}\mathbf{M}\mathbf{A}$ | `matrices`, `diagonalization` | ✅ |
| A49 | c131 | $\mathbf{A}^{-1}\mathbf{M}\mathbf{A}$: $\mathbf{A}$ translates someone else's coordinates into ours, $\mathbf{M}$ acts in our world, $\mathbf{A}^{-1}$ translates back | `diagonalization` | ✅ |
| A50 | c131 | A 2-D transformation sends $\hat{\imath} \to (3, 0)$ and $\hat{\jmath} \to (1, 2)$, so its matrix is $\begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix}$: columns are where the basis vectors land (figure) | `intuition`, `matrices` | ✅ |
| A51 | c132 | Some vectors stay on their own span: they're only stretched or squeezed | `intuition`, `eigen` | ✅ |
| A52 | c132 | $\hat{\imath} = (1, 0) \to (3, 0)$: stretched by 3 | `intuition`, `eigen` | ✅ |
| A53 | c132 | $(-1, 1) \to (-2, 2)$: stretched by 2, still on its span | `intuition`, `eigen` | ✅ |
| A54 | c132 | "These are the only vectors that remain on their span" | `eigen` | 🛠 E278 |
| A55 | c132 | Figure: the two spans, labelled with their eigenvalues; "all vectors in this line are stretched by the eigenvalue" | `intuition` (redrawn) | ✅ |
| A56 | c132 | Definitions: eigenvectors, and eigenvalues as the stretch factors | `eigen` | ✅ |
| A57 | c132 | In 3-D, finding an eigenvector means finding the axis of rotation | `eigen` | 🛠 E277 |
| A58 | c132 | Reading off columns depends on the coordinate system; eigenvectors and eigenvalues describe the map independently of it | `eigen`, `diagonalization` | ✅ |
| A59 | c133 | $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$, with $\mathbf{A}$ the transformation, $\mathbf{v}$ the eigenvector, $\lambda$ the eigenvalue | `eigen` | ✅ |
| A60 | c133 | "a vector which, when taken dot product with, results in the same vector but maybe a different magnitude or direction" | `eigen` | 🛠 E280 |
| A61 | c133 | $\lambda$ as the matrix $\lambda\mathbf{I}$, scaling every basis vector by $\lambda$ | `eigen` | ✅ |
| A62 | c133 | $\mathbf{A}\mathbf{v} = (\lambda\mathbf{I})\mathbf{v}$, so $\mathbf{A}\mathbf{v} - \lambda\mathbf{I}\mathbf{v} = \mathbf{0}$, written "$\mathbf{v} \cdot (\mathbf{A} - \lambda\mathbf{I}) = \mathbf{0}$" | `eigen` | 🛠 E279 |
| A63 | c133 | Only possible if $\mathbf{v} = \mathbf{0}$ or $\mathbf{A} - \lambda\mathbf{I}$ squeezes space into a lower dimension, so its determinant is zero | `eigen` | 🛠 E282 |
| A64 | c133 | The characteristic equation $\det(\mathbf{A} - \lambda\mathbf{I}) = 0$ | `eigen` | ✅ |
| A65 | c133 | Example $\mathbf{A} = \begin{bmatrix} 2 & 2 \\ 1 & 3 \end{bmatrix}$: at $\lambda = 1$ the determinant is 0 | `eigen` | 🛠 E281 |
| A66 | c133 | Finding eigenvalues = finding the $\lambda$ that make the determinant zero | `eigen` | ✅ |
| A67 | c134 | $\begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix}$: $(3 - \lambda)(2 - \lambda) = 0$, so $\lambda = 3$ or 2 | `eigen` | ✅ |
| A68 | c134 | For $\lambda = 2$, $(\mathbf{A} - 2\mathbf{I})\mathbf{v} = \mathbf{0}$ gives every vector on the span of $(-1, 1)$ | `eigen` | ✅ |
| A69 | c134 | The map stretches vectors on that span by 2 | `eigen` | ✅ |
| A70 | c134 | Eigenbasis: when the eigenvectors span the space, use them as the basis | `diagonalization` | ✅ |
| A71 | c134 | $\mathbf{P} = \begin{bmatrix} 1 & -1 \\ 0 & 1 \end{bmatrix}$ as the eigenbasis ("empathy") | `diagonalization` | ✅ |
| A72 | c134 | $\mathbf{P}^{-1}\mathbf{A}\mathbf{P}$ is the same map seen from the eigenbasis, "always diagonal" (never evaluated) | `diagonalization` | 🛠 E283 |
| A73 | c138 | FA generative example ($d = 2$, $s = 1$, $n = 5$): sample $z$, map with $\boldsymbol\Lambda = (1, 2)$, add $\boldsymbol\mu$, add noise (figure) | (moved) | 🔀 → dim-reduction (factor analysis's generative story) |
| A74 | c138 | FA learns a linear map from low to high dimension; autoencoders learn nonlinear ones | (moved) | 🔀 → dim-reduction, autoencoders-vae |
| A75 | c138 | Partition $\mathbf{x} = (\mathbf{x}_1, \mathbf{x}_2)$, $\mathbf{x}_1 \in \mathbb{R}^{d_1}$, $\mathbf{x}_2 \in \mathbb{R}^{d_2}$, $d = d_1 + d_2$ | `conditional` | ✅ |
| A76 | c138 | $\boldsymbol\Sigma$ in blocks $\boldsymbol\Sigma_{11}, \boldsymbol\Sigma_{12}, \boldsymbol\Sigma_{21}, \boldsymbol\Sigma_{22}$ with their shapes; $\boldsymbol\Sigma_{12}$ is the cross-covariance | `conditional` | ✅ |
| A77 | c138 | Fact 1: the marginal $p(\mathbf{x}_1) = \int p(\mathbf{x}_1, \mathbf{x}_2)\,d\mathbf{x}_2$ is $\mathcal{N}(\boldsymbol\mu_1, \boldsymbol\Sigma_{11})$; cross-covariances don't affect it | `conditional` | ✅ |
| A78 | c138 | Fact 2: $\mathbf{x}_1 \mid \mathbf{x}_2 \sim \mathcal{N}(\boldsymbol\mu_{1\mid 2}, \boldsymbol\Sigma_{1\mid 2})$ with $\boldsymbol\mu_{1\mid 2} = \boldsymbol\mu_1 + \boldsymbol\Sigma_{12}\boldsymbol\Sigma_{22}^{-1}(\mathbf{x}_2 - \boldsymbol\mu_2)$, $\boldsymbol\Sigma_{1\mid 2} = \boldsymbol\Sigma_{11} - \boldsymbol\Sigma_{12}\boldsymbol\Sigma_{22}^{-1}\boldsymbol\Sigma_{21}$ | `conditional` | ✅ |
| A79 | c138 | $\boldsymbol\Sigma_{1\mid 2}$ is "smaller than $\boldsymbol\Sigma_{11}$": reduced uncertainty | `conditional` | 🛠 E293 |
| A80 | c142 | Two ways to find PCA: maximize the projected variance, or minimize the residual | `quadratic` (link) | 🔀 → dim-reduction (both views of PCA); `quadratic` links there |
| A81 | c142 | $\max_{\lVert\mathbf{u}\rVert = 1} \frac{1}{n}\sum_i (\mathbf{u}^\top\mathbf{x}^{(i)})^2$: pick the direction with the largest projections | `quadratic` | ✅ |
| A82 | c142 | Intuition: in 2-D, spin a direction around and check where the projection is largest | `quadratic` (figure) | ✅ |
| A83 | c142 | Symmetric: $\mathbf{A}^\top = \mathbf{A}$, "diagonal elements are mirror images of each other" | `matrices`, `spectral` | 🛠 E300 |
| A84 | c142 | Spectral decomposition $\mathbf{A} = \mathbf{U}\boldsymbol\Lambda\mathbf{U}^\top$, $\mathbf{U}\mathbf{U}^\top = \mathbf{I}$ (orthogonal), $\boldsymbol\Lambda$ diagonal, $\Lambda_{ii} = \lambda_i$ | `spectral` | 🛠 E301 |
| A85 | c142 | Convention $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n$ | `spectral` | ✅ |
| A86 | c142 | Recall $\mathbf{x} = \sum_k \alpha_k\mathbf{u}_k = \mathbf{U}\boldsymbol\alpha$; $\mathbf{U}$ is $d \times d$ with the eigenvectors as columns | `spectral` | ✅ |
| A87 | c142 | $\mathbf{A}\mathbf{x} = \mathbf{U}\boldsymbol\Lambda(\mathbf{U}^\top\mathbf{x}) = \mathbf{U}\boldsymbol\Lambda(\mathbf{U}^\top\sum_k \alpha_k\mathbf{u}_k)$ | `spectral` | ✅ |
| A88 | c143 | $\mathbf{U}^\top\mathbf{U} = \mathbf{I}$, so $\mathbf{U}^\top\mathbf{u}_k = \mathbf{e}_k$ (one-hot), and $\mathbf{U}^\top\mathbf{x} = \sum_k \alpha_k\mathbf{e}_k$ | `spectral` | 🛠 E302 |
| A89 | c143 | $\mathbf{A}\mathbf{x} = \mathbf{U}\boldsymbol\Lambda\sum_k \alpha_k\mathbf{e}_k = \mathbf{U}\sum_k \lambda_k\alpha_k\mathbf{e}_k$ | `spectral` | ✅ |
| A90 | c143 | Boxed: $\mathbf{A}\mathbf{x} = \sum_k \lambda_k\alpha_k\mathbf{u}_k$ (with dimension labels) | `spectral` | 🛠 E302 |
| A91 | c143 | A quadratic form $ax^2 + 2bxy + cy^2 = \begin{bmatrix} x & y \end{bmatrix}\begin{bmatrix} a & b \\ b & c \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix}$ | `quadratic` | ✅ |
| A92 | c143 | $\max_{\lVert\mathbf{x}\rVert_2 = 1} \mathbf{x}^\top\mathbf{A}\mathbf{x}$: the largest value of the quadratic form over unit vectors | `quadratic` | ✅ |
| A93 | c143 | Without the unit constraint, $\mathbf{x}$ could be scaled up without limit | `quadratic` | ✅ |
| A94 | c143 | Equivalent to the direction of maximum variance, "the direction of largest eigenvalue" | `quadratic` | 🛠 E303 |
| A95 | c144 | $\mathbf{x}^\top\mathbf{A}\mathbf{x} = \sum_k \alpha_k^2\lambda_k$, maximized subject to "$\lVert\boldsymbol\alpha^2\rVert = 1$" (sums to $n$) | `quadratic` | 🛠 E304 |
| A96 | c144 | The maximum: $\alpha_1 = 1$, the others 0, giving $\lambda_1$ | `quadratic` | ✅ |
| A97 | c144 | Back to PCA: $\frac{1}{n}\sum_i (\mathbf{u}^\top\mathbf{x}^{(i)})^2 = \mathbf{u}^\top(\frac{1}{n}\sum_i \mathbf{x}^{(i)}\mathbf{x}^{(i)\top})\mathbf{u}$, written with a second $\frac{1}{n}$ | `quadratic` | 🛠 E307 |
| A98 | c144 | Pick the principal eigenvector of the covariance matrix for the direction of maximum variance | `quadratic` | ✅ |
| A99 | c144 | Representing data: $\mathbf{x}^{(i)} = \sum_k (\mathbf{x}^{(i)} \cdot \mathbf{u}_k^\top)\mathbf{u}_k$, with a dimension check | `spectral` | 🛠 E305 |
| A100 | c144 | Notation switch to $D$ dimensions, keep $d$ eigenvectors, $\mathbf{U}_k$ is $D \times d$ | `spectral` | 🔀 → dim-reduction (E306: truncated reconstruction) |
| A101 | c148 | The $d \times d$ covariance is huge; in practice run the SVD on $\mathbf{X}$, use $\mathbf{V}$ as the eigenvectors and $\mathbf{S}$ "as eigenvalue" | `svd` | 🛠 E316 |
| A102 | c148 | PCA's constraint $\lVert\mathbf{u}\rVert = 1$ through a Lagrange multiplier gives $\boldsymbol\Sigma\mathbf{u} = \lambda\mathbf{u}$; pick the largest $\lambda$ | `quadratic` | ✅ |
| A103 | c148 | Projecting onto the top eigenvectors, $\mathbf{y} = \mathbf{U}^\top\mathbf{x}$ with shapes | (moved) | 🔀 → dim-reduction (projection) |
| A104 | c148 | Choose $K$ so the explained-variance ratio exceeds 0.9 | (moved) | 🔀 → dim-reduction (choosing $k$) |
| A105 | c148 | "Instead of the covariance matrix, use the kernel trick with an RBF kernel" | (moved) | 🔀 → dim-reduction (E317: kernel PCA box) |
| A106 | c148 | "Singular Vector Decomposition" | `svd` | 🛠 E315 |
| A107 | c148 | Every $m \times n$ matrix has $\mathbf{A} = \mathbf{U}\boldsymbol\Sigma\mathbf{V}^\top$ | `svd` | ✅ |
| A108 | c148 | Unlike the eigendecomposition $\mathbf{A} = \mathbf{Q}\boldsymbol\Lambda\mathbf{Q}^{-1}$, "only if $\mathbf{A}$ is $n \times n$" | `svd`, `diagonalization` | 🛠 E318 |
| A109 | c148 | $\mathbf{U}$ ($m \times m$) orthogonal, a rotation, the left singular vectors, unit length | `svd` | ✅ |
| A110 | c148 | The middle factor is diagonal, a stretch, holding singular values, not eigenvalues | `svd` | 🛠 E319 |
| A111 | c148 | $\mathbf{V}$ ($n \times n$) orthogonal, a rotation | `svd` | ✅ |
| A112 | c148 | The SVD uses two separate bases, unlike the eigendecomposition | `svd` | ✅ |
| A113 | c149 | $\mathbf{A}^\top\mathbf{A} = (\mathbf{V}\boldsymbol\Sigma^\top\mathbf{U}^\top)(\mathbf{U}\boldsymbol\Sigma\mathbf{V}^\top) = \mathbf{V}(\boldsymbol\Sigma\boldsymbol\Sigma^\top)\mathbf{V}^\top$: symmetric, so $\mathbf{V}$ holds eigenvectors and "$\boldsymbol\Sigma\boldsymbol\Sigma^\top$ is positive eigenvalues" | `svd` | 🛠 E321, E322 |
| A114 | c149 | The eigenvalues of $\mathbf{A}^\top\mathbf{A}$ are the squared singular values of $\mathbf{A}$ | `svd` | ✅ |
| A115 | c149 | $\mathbf{A}\mathbf{A}^\top = \mathbf{U}(\boldsymbol\Sigma\boldsymbol\Sigma^\top)\mathbf{U}^\top$, so $\mathbf{U}$ holds the eigenvectors of $\mathbf{A}\mathbf{A}^\top$ | `svd` | ✅ |
| A116 | c149 | PCA with `np.linalg.svd` on centered data; comment "column of Vt or rows of V are the principal components"; `Vt[:k].T` and `X_centered @ V_top` with shapes | `svd` | 🛠 E320, E323 |

## Must add (not in the notes)

From the brief and the chapter map ("matrix calculus basics; norms"), plus what the six chapters that point here promise.

- [x] M1 Dot products and projections; matrix–vector products as linear maps (`vectors`, `matrices`)
- [x] M2 Rank and the four fundamental subspaces in brief (`rank`)
- [x] M3 Inverses and when they exist; determinants as volumes (`determinant`, `inverse`)
- [x] M4 Least squares through the normal equations, linking `@sec-linear-models` (`least-squares`)
- [x] M5 Vector norms (L1, L2, L-infinity) and their unit balls; why L1 gives sparsity, linking `@sec-generalization` (`norms`)
- [x] M6 Matrix norms: Frobenius and spectral (`norms`)
- [x] M7 The condition number and numerical stability, with a demo (`condition`)
- [x] M8 Eigendecomposition, the spectral theorem, positive (semi)definite matrices and their tests, quadratic forms and the Rayleigh quotient, each checked numerically (`eigen`, `diagonalization`, `spectral`, `psd`, `quadratic`)
- [x] M9 The SVD: geometry, relation to the eigendecomposition, low-rank approximation (Eckart–Young); `@sec-dim-reduction` for PCA (`svd`, `low-rank`)
- [x] M10 Matrix calculus: gradients of linear and quadratic forms, the Jacobian and the chain rule in matrix form, finite-difference checks; `@sec-nn-fundamentals` for backprop (`calculus`)
- [x] M11 Covariance vs correlation; why covariance matrices are positive semidefinite (`covariance`)
- [x] M12 The density, with the determinant and the Mahalanobis distance (`mvn`)
- [x] M13 Affine transformations (`affine`)
- [x] M14 Marginals and conditionals, derived with the Schur complement, checked by simulation (`conditional`)
- [x] M15 Sampling with the Cholesky factor (`cholesky`)
- [x] M16 Links to `@sec-generative-classifiers` and `@sec-clustering-em` (`mvn`, `practical`)
- [x] M17 The maximum-likelihood estimates of a Gaussian's mean and covariance, derived (`@sec-dim-reduction` says this chapter derives them) (`mle`)
- [x] M18 Rank by row reduction, the determinant as the product of eigenvalues, and the adjugate formula in full (`@sec-dim-reduction`'s collapsed box points here); question for the author in `review.md`
- [x] M19 The largest singular value as the most a matrix can stretch (`@sec-rnn-sequences` points here) (`norms`, `svd`)

## Outline

The notes are ten primary pages from the classical notebook, written as detours inside GDA (c080–c082), factor analysis (c131–c134) and PCA (c142–c144): covariance vs correlation, the covariance matrix from outer products, the multivariate Gaussian density and isotropic covariances; the determinant as an area, eigenvectors, the characteristic equation and diagonalization (3Blue1Brown's framing and examples); the spectral theorem, quadratic forms and $\max \mathbf{x}^\top\mathbf{A}\mathbf{x} = \lambda_1$. The shared pages add rank and row reduction, why a covariance from $n \le d$ points is singular, the adjugate inverse (c129–c130), the marginal and conditional Gaussian facts (c138) and the SVD (c148–c149).

Running examples:

- **The notes' map** $\mathbf{A} = \begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix}$ (c131–c134): columns as landing spots, area 6, eigenvectors $(1, 0)$ and $(-1, 1)$, $\mathbf{P}^{-1}\mathbf{A}\mathbf{P} = \operatorname{diag}(3, 2)$, and as the non-symmetric contrast for the SVD (singular values $\sqrt{7 \pm \sqrt{13}}$, product 6) and the matrix norms.
- **The notes' eigenvalue exercise** $\begin{bmatrix} 2 & 2 \\ 1 & 3 \end{bmatrix}$ (c133), completed: $\lambda = 1, 4$.
- **A symmetric matrix** $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ for the spectral theorem, quadratic forms and the Rayleigh quotient (3 and 1, along the diagonals), with $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$ (indefinite) and $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ (semidefinite) beside it.
- **Two exam scores**, midterm and final, each with mean 70 and SD 10, correlation 0.6: $\boldsymbol\Sigma = \begin{bmatrix} 100 & 60 \\ 60 & 100 \end{bmatrix}$, eigenvalues 160 and 40, $\lvert\boldsymbol\Sigma\rvert = 6400$, Cholesky $\begin{bmatrix} 10 & 0 \\ 6 & 8 \end{bmatrix}$; given a midterm of 85, the final is $\mathcal{N}(79, 8^2)$ (regression to the mean), checked by simulation.
- **The notes' data** ($4 \times 3$, c081) for the covariance by outer products, corrected; the notes' $n = 2$, $d = 3$ example (c130) for a singular covariance; the notes' $4 \times 5$ row-reduction example (c129), corrected.
- **Worked example**: everything about $\begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}$ by hand (eigenvalues 9 and 1, square root $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, inverse, condition number 9, Cholesky, the Gaussian with that covariance: density, Mahalanobis distance, conditional, 95% ellipse).

| Section | ID | Content | Atoms |
|---|---|---|---|
| Header box | | why asked, abilities, prerequisites, Last checked (NumPy 2.5 and SciPy 1.18 behavior) | |
| The 60-second answer | `short` | matrices as maps; determinant, rank, inverse; eigenvectors, spectral theorem, PSD; SVD; norms and conditioning; the Gaussian as a round bell pushed through a matrix | |
| Intuition | `intuition` | what $\begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix}$ does to the plane: columns, area 6, the two lines that stay put (figure) | A50–A53, A55 |
| Vectors, dot products and projections | `vectors` | vectors as arrows and lists; dot product (algebra and geometry), Cauchy–Schwarz, cosine similarity, orthogonality; projection onto a vector and its matrix; orthonormal bases and coordinates | |
| Matrices are linear maps | `matrices` | two readings of $\mathbf{A}\mathbf{x}$ (rows: dot products; columns: combination); columns are where the basis vectors land; products as composition, shapes, order; transpose; identity, diagonal, symmetric, orthogonal, triangular; outer products and rank one; the design matrix | A14, A48, A50, A83 |
| Rank and the four fundamental subspaces | `rank` | span, independence, basis; column and row space, rank, $\le \min$; row reduction (notes' example, corrected); null space, rank–nullity, the four subspaces; rank of products and sums | A23, A26–A29, A35, A38 |
| Determinants | `determinant` | signed volume scaling; $\operatorname{diag}(3,2)$; $\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ squashes to a line; $2 \times 2$ and cofactor formulas; product rule, transpose, triangular, row operations | A40–A44 |
| Inverses, and when they exist | `inverse` | definition; the equivalent conditions; $2 \times 2$ and adjugate formulas (sign corrected); inverse of products, orthogonal and diagonal matrices; solve, don't invert; Woodbury (box) | A33, A39, A40 |
| Least squares and the normal equations | `least-squares` | projection onto the column space (3-D figure), normal equations, rank condition, hat matrix as a projection, pseudo-inverse, QR/SVD solvers; links | |
| Norms | `norms` | L1, L2, L-infinity, Lp, unit balls; why L1 gives sparsity (geometry and soft thresholding); Frobenius, spectral and nuclear norms; submultiplicativity | |
| The condition number | `condition` | nearly parallel lines; $\kappa = s_{\max}/s_{\min}$; digits lost; normal equations square $\kappa$; polynomial-features demo; scaling and ridge | |
| Eigenvectors and eigenvalues | `eigen` | lines that stay put; $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$; characteristic polynomial; both notes examples; trace and determinant; no real eigenvectors (rotation), defective (shear), rotation axis | A51–A69 |
| Diagonalization and change of basis | `diagonalization` | change of basis $\mathbf{P}^{-1}\mathbf{A}\mathbf{P}$, the notes' product evaluated; powers; when it's possible | A48, A49, A58, A70–A72, A108 |
| Symmetric matrices and the spectral theorem | `spectral` | statement, why (box), sum of rank-one projections, action in the eigenbasis (notes' derivation corrected) | A83–A90, A99, A100 |
| Quadratic forms and the Rayleigh quotient | `quadratic` | $ax^2 + 2bxy + cy^2$; bowls, saddles, troughs (figure); sum of squares in the eigenbasis; max over unit vectors; spinning a direction (figure); PCA, LDA links | A80–A82, A91–A98, A102 |
| Positive (semi)definite matrices | `psd` | definition; tests (eigenvalues, Cholesky, Sylvester, all principal minors for PSD); Gram matrices; Loewner order; Hessians | |
| The singular value decomposition | `svd` | rotate–stretch–rotate (figure), shapes, from $\mathbf{A}^\top\mathbf{A}$, relation to eigendecomposition, four subspaces, pseudo-inverse, what NumPy returns | A101, A106–A116 |
| Low-rank approximation | `low-rank` | Eckart–Young in Frobenius and spectral norm; ratings-matrix demo; link to PCA and recommenders | |
| Matrix calculus | `calculus` | gradient shape convention; linear and quadratic forms; least squares; Jacobian, chain rule; the softmax Jacobian; log det and trace; finite-difference checks; link to backprop | |
| Covariance and correlation | `covariance` | a halfway checkpoint; definitions, units, $-1 \le \rho \le 1$, zero correlation vs independence; covariance matrix; from data by outer products (notes' example corrected); PSD proof; when it's singular ($n \le d$ example) | A1–A16, A23, A30, A31, A33–A38, A45–A47 |
| The multivariate Gaussian | `mvn` | a round bell through a matrix (figure); density walked through; Mahalanobis distance; ellipses and $\chi^2_d$; special shapes; degenerate case | A5, A6, A17–A21, A32, A46, A47 |
| Affine transformations | `affine` | $\mathbf{A}\mathbf{x} + \mathbf{b}$; sums and averages; whitening; uncorrelated means independent for jointly Gaussian; marginally Gaussian isn't jointly Gaussian | |
| Marginals and conditionals | `conditional` | partition; marginal; conditional via the Schur complement (derivation, not collapsed); exam example (regression to the mean, figure), checked by simulation; precision matrix and conditional independence (box); noisy observations, the Kalman gain and Gaussian processes (box) | A75–A79 |
| Sampling with the Cholesky factor | `cholesky` | Cholesky by hand, algorithm, sampling, log-determinant, alternatives | |
| Fitting a Gaussian to data | `mle` | log-likelihood; MLE of mean and covariance with the trace trick and the log-det gradient; $1/n$ vs $1/(n-1)$; singular when $n \le d$ | A25 |
| Worked example | `example` | everything about $\begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}$ | |
| In code | `code` | power iteration, Cholesky, Gaussian log-density, conditioning, gradient check, each from scratch vs NumPy/SciPy | |
| Practical, compare, questions, mistakes, cheat sheet, reading | | complexity and library pitfalls; decompositions table; 12 questions; mistakes from the errata | errata |

Moved or cut: A22, A24, A73, A74 (factor analysis: `@sec-dim-reduction`); A103–A105 (PCA projection, choosing $k$, kernel PCA: `@sec-dim-reduction`); A21 is taught in `@sec-generative-classifiers` (linked).

After the fresh-eyes reviews (16 Nov 2026): the quadratic-forms section moved before the positive-definite section, so positive definiteness is defined through quadratic forms the reader has already met. Section IDs are unchanged.
