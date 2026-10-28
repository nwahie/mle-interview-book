# Coverage: Generative classifiers: GDA & Naive Bayes (`generative-classifiers`)

Every item from the notes must end up resolved: ✅ included (§) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id). See CLAUDE.md, steps 2 and 7.

## Errata to resolve

- [x] **E164** (fixed: two-ways (the name comes from Fisher's discriminant function; GDA is generative), mistakes) `c077` ⚠️ [medium] "Gaussian Discriminative Analysis" → Gaussian **Discriminant** Analysis. It is a *generative* model; the "discriminative" spelling contradicts the page's own taxonomy (repeated as a heading on c079).
- [x] **E165** (fixed: two-ways (discriminative = model P(y | x) directly, or the decision rule; SVMs give no probabilities; neural nets have a nonlinear score), Q1 (answer and red flag)) `c077` ⚠️ [medium] Discriminative = "$P(y|x;\theta)$ is exponential family with $\eta=\theta^Tx$" describes GLMs only (logistic/softmax regression). SVMs do not model $P(y|x)$ at all (they learn the decision function directly) and neural nets use a nonlinear $\eta=f_\theta(x)$ → discriminative = model $P(y|x)$ directly, or learn the map $x\to y$ directly.
- [x] **E166** (fixed: two-ways (eq-generative-classifiers-evidence, the class varies inside the sum), mistakes) `c078` ⚠️ [medium] Denominator / evidence written $\sum_{y'} P(x|y)\,P(y)$ → $\sum_{y'} P(x|y')\,P(y')$ (the summation variable must appear inside the sum). Arithmetic of the example is correct (0.18 + 0.32 = 0.5).
- [x] **E167** (fixed: intuition (the table of 1,000 emails, 64%), two-ways (argmax without P(x); probabilities need it; log-odds form gives 0.575 -> 0.64)) `c078` 🕳️ The example stops at the evidence. Completing it: $P(y=1|x=2)=0.32/0.5=0.64$, $P(y=0|x=2)=0.36$ → predict $y=1$ although the prior favours $y=0$. Also worth adding: $P(x)$ can be dropped for the argmax, but is needed when calibrated posteriors are wanted.
- [x] **E168** (fixed: gda (one mean per class; with one mean P(x | y) wouldn't depend on y)) `c079` ⚠️ [medium] $x|y \sim \mathcal{N}(\mu,\Sigma)$ with a single $\mu$ → GDA uses class-specific means and a shared covariance: $y\sim\text{Bernoulli}(\phi)$, $x|y{=}0\sim\mathcal{N}(\mu_0,\Sigma)$, $x|y{=}1\sim\mathcal{N}(\mu_1,\Sigma)$. With one $\mu$, $P(x|y)$ would not depend on $y$ and nothing could be classified. (Fixed later on c082, which writes $\mu_0,\mu_1$.)
- [x] **E169** (fixed: mvn (correlation between -1 and 1; -0.71 for the first four points)) `c080` ⚠️ [high] "$0 \le$ corr $\le 1$" → $-1 \le \rho \le 1$ (negative correlation exists; c079's own example has Cov = −1).
- [x] **E170** (fixed: mvn (eq-generative-classifiers-sample-cov: average of outer products, divide by n for the MLE or n - 1 for the unbiased estimate)) `c080` ⚠️ [high] $\mathrm{Cov}(z)=\sum_i (x_i-\bar x)(x_i-\bar x)^T$ → for the random vector, $\mathrm{Cov}(z)=E[(z-\mu)(z-\mu)^T]=\Sigma$; the data estimate is $\hat\Sigma=\frac{1}{n-1}\sum_{i=1}^n (x_i-\bar x)(x_i-\bar x)^T$ (or $\frac1n$ for the MLE). The normalization is missing and $z$ is mixed with data points $x_i$.
- [x] **E171** (not applicable here: the 4 x 3 worked covariance example (c081) belongs to linalg-mvn, the primary home of c080-c082, whose coverage lists E171 too; this chapter computes its covariance examples from c079's points instead) `c081` ⚠️ [high] "$\bar x_1 = (1+2+3)/3 = 2.25$" — $(1+2+3)/3 = 2$. The 2.25 is the mean of *feature 1* over the four samples, $(1+2+2+4)/4$; the mean vector is $\bar x=(2.25, 2.75, 3.25)$, which is what $x_1-\bar x$ actually uses. Subscripts mix sample index ($x_1$ = row 1) and feature index ($\bar x_1$ = column-1 mean).
- [x] **E172** (fixed: mvn (the four outer products summed and divided by n; n - 1 for the unbiased version)) `c081` ⚠️ [high] "sum these matrices" → also divide: $\hat\Sigma=\frac{1}{n-1}\sum_{i=1}^{4}(x_i-\bar x)(x_i-\bar x)^T$ (or $\frac1n$ for the MLE), and there are four samples ($x_2, x_3$ **and** $x_4$). For this X the sample covariance is $\begin{bmatrix}1.583&1.083&0.583\\1.083&0.917&0.750\\0.583&0.750&0.917\end{bmatrix}$ (÷n: $\begin{bmatrix}1.1875&0.8125&0.4375\\0.8125&0.6875&0.5625\\0.4375&0.5625&0.6875\end{bmatrix}$).
- [x] **E173** (fixed: mvn (outer product written (x - xbar)(x - xbar)^T; one point's outer product is only its contribution)) `c081` ⚠️ [medium] ⊙ normally means the element-wise (Hadamard) product; the outer product is $(x_1-\bar x)(x_1-\bar x)^T$ (or ⊗). One sample's outer product is only its contribution to Σ, not "the covariance matrix of $x_1$"; its diagonal entries are squared deviations, not Var($x_1$), Var($x_2$), Var($x_3$) (which also re-uses $x_1..x_3$ as feature names). Full outer product here: $\begin{bmatrix}1.5625&0.9375&0.3125\\0.9375&0.5625&0.1875\\0.3125&0.1875&0.0625\end{bmatrix}$.
- [x] **E174** (fixed: mvn (isotropic = sigma^2 I, not necessarily 1; the identity is the standardized special case)) `c082` ❓ Isotropic/spherical means $\Sigma=\sigma^2 I$ (equal variances, not necessarily 1); $\Sigma=I$ is the special case for standardized features. Text is fine; the example is the special case.
- [x] **E175** (fixed: mvn (simplified covariances regularize but throw away information), practical (shrinkage, Ledoit-Wolf, worked numbers on the six points, figure; lambda = 1 is nearest centroid)) `c082` ❓ "Identity cov. as regularization": fixing $\Sigma=I$ throws the covariance away (GDA becomes a nearest-class-mean classifier with Euclidean distance) — a strong bias. Practical regularization is shrinkage $\hat\Sigma_\lambda=(1-\lambda)\hat\Sigma+\lambda\,\tfrac{\mathrm{tr}\hat\Sigma}{d}I$ (Ledoit–Wolf, regularized DA) or a diagonal Σ (→ Gaussian Naive Bayes).
- [x] **E176** (fixed: gda (sharing makes the boundary linear and the posterior logistic), boundary (derivation), qda) `c082` 🕳️ Shared Σ is more than "for simplicity": shared Σ ⇒ linear decision boundary (LDA) and $P(y{=}1|x)$ is exactly a logistic function of $x$; class-specific $\Sigma_k$ ⇒ quadratic boundary (QDA). The parameter list here omits $\phi$; c083 adds it.
- [x] **E177** (fixed: mle (eq-generative-classifiers-gda-phi with n0 + n1 = n and the indicator)) `c084` ⚠️ [medium] The negative set is defined as $U_0$ but the denominator uses $|U_2|$ → $\phi=|U_1|/(|U_1|+|U_0|)$, $|U_0|+|U_1|=n$. Also "$U_1 \in \{\dots\}$" should be "$U_1 = \{i : y^{(i)}=1\}$" (a set, not a member).
- [x] **E178** (fixed: mle (divide by n for the MLE; unbiased divides by n - 2, or n - K; derivation box), mistakes, Q4) `c085` ⚠️ [high] Σ normalization $\frac{1}{n-1}$ → the MLE (what $\partial\ell/\partial\Sigma=0$ gives, and CS229's result) is $\frac{1}{n}\sum_{i=1}^n (x^{(i)}-\mu_{y^{(i)}})(x^{(i)}-\mu_{y^{(i)}})^T$. The unbiased pooled estimator would be $\frac{1}{n-2}$ (two means estimated), so $\frac{1}{n-1}$ is neither.
- [x] **E179** (fixed: boundary (one half gives the fewest mistakes only for equal costs; move the threshold, link to metrics-imbalance)) `c086` 🕳️ The 0.5 threshold assumes equal misclassification costs; with costs (or imbalanced-class operating points) the threshold moves. Worth one line in the book.
- [x] **E180** (fixed: boundary (eq-generative-classifiers-gda-posterior with the parentheses, and a sentence on them), mistakes) `c087` ⚠️ [medium] First form $\frac{1}{1+\exp(-\theta^Tx+\theta_0)}$ → $\frac{1}{1+\exp(-(\theta^Tx+\theta_0))}$ (the sign of $\theta_0$ is wrong; the author's red parentheses fix it in the boundary lines).
- [x] **E181** (fixed: boundary (mu_0 and mu_1 throughout)) `c087` ⚠️ [medium] Parameters written $\mu_1,\mu_2$ (in $P(x;\cdot)$ and "fn of φ, μ1, μ2, Σ") → $\mu_0,\mu_1$.
- [x] **E182** (fixed: boundary (open derivation box: the normalizing constants and x^T Sigma^-1 x cancel; the boundary is a hyperplane), Q5) `c087` 🕳️ The jump from Bayes' rule to the sigmoid is not derived (c088 states the resulting $\theta,\theta_0$). The key step: the log-odds $\log\frac{P(x|y=1)\phi}{P(x|y=0)(1-\phi)}$ is linear in $x$ because the quadratic terms $x^T\Sigma^{-1}x$ cancel when Σ is shared ("linear line" = hyperplane in $d$ dims).
- [x] **E183** (fixed: boundary (theta is the boundary's normal; Sigma^-1 turns the mean difference), figure, mistakes) `c088` ❓ θ is the **normal** to the separating hyperplane (the mean-difference direction "whitened" by $\Sigma^{-1}$), not a direction lying along the boundary — worth wording precisely.
- [x] **E184** (fixed: boundary (eq-generative-classifiers-midpoint: through the midpoint, shifted toward the rarer class; worked prior shift), interview tip, mistakes) `c088` ❓ θ0 is not about the *distance* between the means: $\theta_0=-\theta^T\frac{\mu_0+\mu_1}{2}+\ln\frac{\phi}{1-\phi}$, i.e. the boundary passes through the midpoint of the two means and is shifted toward the rarer class by the log prior odds. (Formulas for θ, θ0 themselves are correct.)
- [x] **E185** (fixed: vs-logistic (cost paragraph: GDA is one pass plus a d x d solve; the trouble with large d is statistical), practical (cost table), mistakes) `c089` ⚠️ [medium] "GDA more expensive, LR less expensive" is too broad → GDA fits in closed form in one pass ($O(nd^2)$ for Σ plus $O(d^3)$ to invert), while LR needs iterative optimization (many passes; Newton is $O(nd^2+d^3)$ per step). GDA only becomes costly / ill-posed when $d$ is large: the $d\times d$ Σ needs $O(d^2)$ parameters and is singular when $d \ge n$ without regularization.
- [x] **E186** (fixed: vs-logistic (the converse fails: Poisson example and exponential-family box; Efron's efficiency; Ng & Jordan's two regimes; learning-curve figure), Q6) `c089` 🕳️ The central CS229 point is missing: GDA assumptions ⇒ $P(y|x)$ is logistic, but **not** conversely (e.g. $x|y\sim$ Poisson also gives a logistic posterior). So GDA is more data-efficient when its assumptions hold, while LR is more robust when they don't (Ng & Jordan, 2002).
- [x] **E187** (fixed: naive-bayes (almost never true for text), nb-why (why it still classifies well; overconfident probabilities, demo), mistakes, Q2) `c090` ⚠️ [medium] "the naive assumption … in many cases true" → it is almost never literally true for text (words strongly co-occur). NB works anyway because classification only needs the argmax to be right, even when the probabilities are badly calibrated (usually pushed toward 0/1).
- [x] **E188** (fixed: naive-bayes (both assume independent examples; Naive Bayes also independent features; GDA keeps Sigma; the double product), mistakes) `c090` ⚠️ [medium] The GDA-vs-NB contrast is mis-stated. Both assume i.i.d. **samples**; NB *additionally* assumes the **features** are conditionally independent given y (GDA keeps a full Σ). The right-hand formula is the GDA joint likelihood $\mathcal{L}=\prod_{i=1}^n p(x^{(i)}|y^{(i)})\,p(y^{(i)})$, not $P(x|y)$. NB's full likelihood is a double product, $\prod_i p(y^{(i)})\prod_j p(x^{(i)}_j|y^{(i)})$ (c091).
- [x] **E189** (fixed: naive-bayes (eq-generative-classifiers-nb-loglik with the log)) `c092` ⚠️ [medium] Second term of ℓ is missing the log → $\sum_i\sum_j \log P(x^{(i)}_j|y^{(i)};\phi_{j|y})$. The solutions are the correct MLEs.
- [x] **E190** (fixed: laplace (the vocabulary from a dictionary or extended later; a vocabulary built from the training data avoids 0/0 but not the one-word veto), code (CountVectorizer drops unseen words)) `c093` ❓ For this to happen the word must be **in the vocabulary** (e.g. a dictionary-built vocab) but absent from every training email; a vocabulary built from the training set would just drop it (or map it to UNK). CS229 uses a conference name the dictionary knows but no training email contained. Worth saying explicitly.
- [x] **E191** (fixed: laplace (1/5, and why the denominator gets +2), example (Laplace table), mistakes, Q3) `c094` ⚠️ [high] Arithmetic: with 3 trials and 0 heads, $\frac{0+1}{0+3+2}=\frac{1}{5}=0.2$, not $\frac14=0.25$ (the denominator got +1 instead of +2).
- [x] **E192** (fixed: laplace ((count + 1)/(N + k); phi_y usually unsmoothed; Going deeper: posterior mean under Beta(1, 1) = MAP under Beta(2, 2); add-alpha; Dirichlet)) `c094` ❓ "Adding a prior" made precise: the add-one estimate is the posterior mean under a uniform Beta(1,1) prior (equivalently the MAP under Beta(2,2)). In general, for a k-valued feature it's $(\text{count}+1)/(N+k)$; the 2 here is because $x_j$ is binary. The smoothed $\phi_{j|y=0}$ is analogous; $\phi_y$ is usually left unsmoothed.

## Outline (step 3)

The notes run: generative vs discriminative → Bayes' rule and the evidence → continuous vs discrete features → GDA set-up → covariance matrix and the multivariate Gaussian (shared pages c080–c082) → Bernoulli prior → maximum likelihood → the four MLEs → prediction and the decision boundary → GDA's posterior is logistic → GDA vs logistic regression → Naive Bayes for spam → its parameters, likelihood and MLEs → the zero-count problem → Laplace smoothing. The chapter keeps that order. It adds QDA (separate covariances) after the GDA-vs-logistic comparison, Fisher's discriminant (LDA as a supervised projection) after QDA, and splits Naive Bayes into the model, smoothing, the other event models, and why it works.

| Section | Content |
|---|---|
| header | why interviewers ask, objectives, prerequisites |
| `short` | the 60-second answer |
| `intuition` | a spam filter built two ways; Bayes' rule with natural frequencies (the notes' example, completed); figure: prior-weighted class densities and the logistic posterior they imply (1-D) |
| `how` › `two-ways` | discriminative vs generative (corrected definitions); Bayes' rule and the evidence; argmax without $P(\mathbf{x})$, probabilities with it; why "generative" (sampling); the name GDA |
| `how` › `mvn` | refresher for what GDA needs: covariance matrix, the notes' three covariance sketches (figure), correlation, the density, identity / isotropic / diagonal covariances, covariance from data as an average of outer products (1/n vs 1/(n-1)) |
| `how` › `gda` | the model: Bernoulli prior, two Gaussians with a shared covariance; parameter count; the six points (running example) |
| `how` › `mle` | the joint likelihood, independence, log-likelihood, why it splits; the four MLEs with indicator forms; derivation box; by hand on the six points; joint vs conditional likelihood |
| `how` › `boundary` | prediction rule and the 0.5 threshold (costs); GDA ⇒ logistic posterior (derivation); what $\boldsymbol\theta$ and $\theta_0$ mean (normal vector, midpoint, prior shift); Mahalanobis distance; the six points by hand (figure); many classes |
| `how` › `vs-logistic` | same form, different fits; the converse fails (Poisson example; exponential-family box); separable data; data efficiency (Efron; Ng & Jordan) with learning curves (figure); robustness to outliers (figure); mixed feature types; missing labels and features (box, link to clustering-em) |
| `how` › `qda` | separate covariances; quadratic boundary (figure: 1-D and 2-D); parameter counts; when to use; regularized QDA |
| `how` › `fisher` | LDA as a supervised projection: Fisher's criterion, its solution, at most $K - 1$ directions; LDA vs PCA (figure); digits; link to dim-reduction |
| `how` › `naive-bayes` | text as a binary vector; why $P(\mathbf{x} \mid y)$ needs an assumption ($2^d$); the naive assumption; parameters, likelihood, MLEs by counting (derivation box); prediction in log space; Naive Bayes is a linear classifier |
| `how` › `laplace` | zero counts: the 0/0 case and the one-word veto; the coin (corrected to 1/5); smoothed estimates; add-alpha; the Bayesian reading (box); an unseen word cancels |
| `how` › `nb-variants` | multinomial event model; Gaussian Naive Bayes (= QDA with diagonal covariances); categorical and mixed features; complement Naive Bayes (box) |
| `how` › `nb-why` | why it classifies well anyway; double counting pushes probabilities to 0 and 1 (demo on near-duplicate features); calibration (link to metrics-imbalance) |
| `example` | spam filter by hand: 8 emails, 6 words, MLE vs Laplace; checked in code |
| `code` | GDA from scratch vs scikit-learn vs logistic regression; Bernoulli Naive Bayes from scratch in log space vs `BernoulliNB`; `CountVectorizer` + `MultinomialNB`; LDA, QDA, Gaussian NB and logistic regression on a bundled dataset (accuracy and log loss) |
| `practical` | covariance estimation and shrinkage when $d$ is close to $n$ (figure); scaling and invariance; a collapsed box of scikit-learn details; priors and label shift; Naive Bayes in practice (vocabulary, phrases vs bigrams, alpha, streaming updates, calibration); cost table; In production |
| `compare` | LDA vs QDA vs Gaussian NB vs multinomial NB vs logistic regression, with when to prefer each |
| `questions` | 12 graded questions |
| `mistakes` | errors from the notes worth teaching |
| `cheatsheet`, `reading` | |

## Atoms from the notes (step 2)

Status after drafting (step 7): ✅ included (section) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id).

| # | Page | Atom | Planned section | Status |
|---|---|---|---|---|
| A01 | c077 | Generative learning algorithms: GDA and Naive Bayes, versus discriminative learning algorithms | how › two-ways | ✅ two-ways (and the 60-second answer) |
| A02 | c077 | Name written "Gaussian Discriminative Analysis" (also the c079 heading) | how › two-ways, mistakes | 🛠 E164 two-ways (name note), mistakes |
| A03 | c077 | Discriminative model: $P(y \mid x; \theta)$ is an exponential family with $\eta = \theta^T x$ | how › two-ways | 🛠 E165 two-ways (true of logistic and softmax regression; neural nets use a nonlinear score) |
| A04 | c077 | Discriminative models learn a direct boundary that separates the classes, hence the name | how › two-ways | ✅ two-ways (why they're called discriminative) |
| A05 | c077 | Examples of discriminative models: SVM, neural net | how › two-ways | 🛠 E165 two-ways (SVMs and perceptrons give no probabilities), Q1 |
| A06 | c077 | Generative model: $P(x, y) = P(x \mid y) P(y)$; arrows: joint distribution, input, label, prior | how › two-ways | ✅ two-ways (eq-generative-classifiers-joint, with prior and class-conditional named) |
| A07 | c077 | Learn $P(x \mid y)$ and $P(y)$ | how › two-ways | ✅ two-ways |
| A08 | c077 | Inference: $P(y \mid x) = P(x \mid y) P(y) / P(x)$ by Bayes' rule | how › two-ways | ✅ two-ways (eq-generative-classifiers-bayes, with posterior, likelihood, prior, evidence) |
| A09 | c077 | Margin: at inference we still predict $y$ given $x$, like a discriminative model | how › two-ways | ✅ two-ways (at prediction time we still want P(y | x)) |
| A10 | c078 | Bayes' rule with the evidence written $\sum_{y'} P(x \mid y) P(y)$ | how › two-ways | 🛠 E166 two-ways, mistakes |
| A11 | c078 | $P(x) = \sum_{y'} P(x \mid y')P(y')$: the overall probability of seeing $x$ under any class | how › two-ways | ✅ two-ways (eq-generative-classifiers-evidence, law of total probability) |
| A12 | c078 | Example: $P(y=0) = 0.6$, $P(y=1) = 0.4$, $P(x=2 \mid y=0) = 0.3$, $P(x=2 \mid y=1) = 0.8$, so $P(x=2) = 0.5$ (stops there) | intuition | 🛠 E167 intuition (the spam-with-links story, natural frequencies table, completed to 64%), two-ways |
| A13 | c078 | $P(x)$ doesn't depend on $y$, so it can be ignored when maximizing $P(y \mid x)$ | how › two-ways | ✅ two-ways (argmax without the evidence; probabilities need it) |
| A14 | c079 | Two types of $x$: continuous → GDA; discrete → "spam filtering" | how › mvn | ✅ mvn (continuous -> GDA, discrete -> Naive Bayes, the model behind spam filters) |
| A15 | c079 | Margin: $y$ discrete, assumed Bernoulli; "if continuous, model it with a Gaussian?" | how › gda | ✅ gda (a real-valued label would be regression) |
| A16 | c079 | GDA: $x \in \mathbb{R}^d$, $P(x \mid y)$ Gaussian, written $x \mid y \sim \mathcal{N}(\mu, \Sigma)$ with one mean | how › gda | 🛠 E168 gda (two means) |
| A17 | c079 | In higher dimensions a single $\sigma$ isn't enough: use the covariance matrix $\Sigma$ | how › mvn | ✅ mvn (the covariance matrix) |
| A18 | c079 | 2-D covariance matrix: variances on the diagonal, covariances off it; figure of x- and y-spread | how › mvn | ✅ mvn (2-D covariance matrix; spread shown in the covariance figure) |
| A19 | c079 | 100-dimensional data gives a $100 \times 100$ matrix | how › mvn | ✅ mvn (100 x 100: 100 variances, 4,950 covariances) |
| A20 | c079 | Points $(-2,1), (0,1), (2,-1), (0,-1)$: $\mathrm{Cov} = \frac14(-2 + 0 - 2 + 0) = -1$, ellipse tilted down | how › mvn (figure) | ✅ mvn (Cov = -1 by hand; fig-generative-classifiers-covariance, left) |
| A21 | c079 | Points $(0,1), (2,1), (-2,-1), (0,-1)$: $\mathrm{Cov} = 1$, ellipse tilted up | how › mvn (figure) | ✅ mvn (Cov = +1; figure, middle) |
| A22 | c079 | A circle: no correlation | how › mvn (figure) | ✅ mvn (zero covariance, a circle; figure, right) |
| A23 | c079 | 3-D covariance matrix layout | how › mvn | ✅ mvn (3 x 3 mentioned; the general d x d matrix) |
| A24 | c079 | (Issue) the examples divide by $n$; c080 divides by $n - 1$ | how › mvn | ✅ mvn (divide by n = 4 vs n - 1 = 3: -1 vs -4/3; GDA uses n) |
| A25 | c080 | Covariance and correlation both say how two variables move together; correlation $= \mathrm{Cov}/(\sigma_x\sigma_y)$, "$0 \le$ corr $\le 1$" | how › mvn | 🛠 E169 mvn (correlation, -0.71) |
| A26 | c080 | Sample covariance $\mathrm{Cov}(A, B) = \sum (A_i - \bar A)(B_i - \bar B)/(n-1)$ | how › mvn | ✅ mvn (both conventions) |
| A27 | c080 | Multivariate Gaussian $z \sim \mathcal{N}(\mu, \Sigma)$, $\mu \in \mathbb{R}^d$, $\Sigma \in \mathbb{R}^{d \times d}$, $E(z) = \mu$ | how › mvn | ✅ mvn (N(mu, Sigma), mean vector, covariance matrix) |
| A28 | c080 | $\mathrm{Cov}(z) = \sum_i (x_i - \bar x)(x_i - \bar x)^T$ | how › mvn | 🛠 E170 mvn (eq-generative-classifiers-sample-cov) |
| A29 | c080 | "In reality we calculate it differently"; a 3-column example table | how › mvn | ✅ mvn (estimating a covariance matrix from data); the 3-column example table 🔀 → linalg-mvn |
| A30 | c081 | Data matrix $X$ ($4 \times 3$), rows $x_i$; "$\bar x_1 = (1+2+3)/3 = 2.25$" | → linalg-mvn | 🔀 → linalg-mvn (worked 4 x 3 example; E171 resolved there) |
| A31 | c081 | $x_1 - \bar x = (-1.25, -0.75, -0.25)$ | → linalg-mvn | 🔀 → linalg-mvn (worked 4 x 3 example) |
| A32 | c081 | Outer product $(x_1 - \bar x) \odot (x_1 - \bar x)^T$ "gives the covariance matrix of $x_1$"; diagonal labelled variances | how › mvn | 🛠 E173 mvn (outer products of the first four points) |
| A33 | c081 | Sum the outer products over all data points to get the overall covariance | how › mvn | 🛠 E172 mvn (summed and divided by n) |
| A34 | c082 | Multivariate Gaussian density; determinant; normalizing constant | how › mvn | ✅ mvn (eq-generative-classifiers-mvn, each piece explained, numbers plugged in, Mahalanobis distance) |
| A35 | c082 | Identity covariance: unit variances, no correlation | how › mvn | ✅ mvn (simpler shapes: the identity) |
| A36 | c082 | Modeling assumption: same scale, no correlation = spherical or isotropic Gaussian | how › mvn | 🛠 E174 mvn (isotropic = sigma^2 I) |
| A37 | c082 | Regularization: an identity covariance simplifies computation and reduces overfitting in high dimensions | how › mvn, practical | 🛠 E175 mvn (a form of regularization, but a strong assumption), practical (shrinkage) |
| A38 | c082 | GDA: $y \in \{0, 1\}$, $x \mid y=0 \sim \mathcal{N}(\mu_0, \Sigma)$, $x \mid y=1 \sim \mathcal{N}(\mu_1, \Sigma)$ | how › gda | ✅ gda (eq-generative-classifiers-gda-model) |
| A39 | c082 | The two covariances "can be different, but for simplicity assumed same" | how › gda, qda | 🛠 E176 gda (why share the covariance), qda (separate covariances) |
| A40 | c082 | $\mu_0, \mu_1, \Sigma$ are the parameters to learn | how › gda | ✅ gda (parameters and their count) |
| A41 | c083 | $P(y)$ is Bernoulli: $P(y=1) = \phi$, $P(y=0) = 1 - \phi$ | how › gda | ✅ gda (P(y) = phi^y (1 - phi)^(1 - y)) |
| A42 | c083 | Parameters: $\mu_0, \mu_1, \Sigma, \phi$ | how › gda | ✅ gda (1 + 2d + d(d + 1)/2 parameters) |
| A43 | c083 | Learn them by maximum likelihood | how › mle | ✅ mle |
| A44 | c083 | $\mathcal{L} = P((x^1, y^1), (x^2, y^2), \dots)$, the joint over all data | how › mle | ✅ mle (likelihood of the whole training set) |
| A45 | c083 | The observations are independent, "just like in exponential GLM", so the joint is a product | how › mle | ✅ mle (independent examples, as for logistic regression) |
| A46 | c083 | $\mathcal{L} = \prod_i P(x^i \mid y^i) P(y^i)$; $(\mu_0, \mu_1, \Sigma)$ enter the first factor, $\phi$ the second | how › mle | ✅ mle (eq-generative-classifiers-gda-likelihood; which parameters live in which factor) |
| A47 | c083 | Find the parameters that maximize this probability | how › mle | ✅ mle |
| A48 | c084 | Note: discriminative models model $y \mid x$, generative models the joint of $x$ and $y$; this leads to differences later | how › mle, vs-logistic | ✅ mle (joint vs conditional likelihood), vs-logistic (same form, different fits) |
| A49 | c084 | $\ell = \log \mathcal{L} = \sum_i \log P(x_i \mid y_i) + \log P(y_i)$ | how › mle | ✅ mle (eq-generative-classifiers-gda-loglik, with the sum around both terms) |
| A50 | c084 | Set $\partial\ell/\partial\phi = \partial\ell/\partial\mu_0 = \partial\ell/\partial\mu_1 = \partial\ell/\partial\Sigma = 0$; "4 equations, 4 unknowns" | how › mle | ✅ mle (four equations, really blocks; each has a closed form because the log-likelihood comes apart) |
| A51 | c084 | Index sets $U_1 \in \{i; y^i = 1\}$ and $U_0 \in \{i; y^i = 0\}$ | how › mle | 🛠 E177 mle (n_0 and n_1 counts with indicators instead of index sets) |
| A52 | c084 | $\phi = \lvert U_1 \rvert / (\lvert U_1 \rvert + \lvert U_2 \rvert)$, the fraction of positive examples | how › mle | 🛠 E177 mle (phi = n_1/n) |
| A53 | c084 | Boxed: $\phi = \frac1n \sum_i \mathbb{1}(y^i = 1)$; definition of the indicator function | how › mle | ✅ mle (eq-generative-classifiers-gda-phi; the indicator explained) |
| A54 | c085 | Boxed: $\mu_0$ = average of the negative examples | how › mle | ✅ mle (eq-generative-classifiers-gda-means; class averages; by hand on the six points) |
| A55 | c085 | Boxed: $\mu_1$ = average of the positive examples | how › mle | ✅ mle (as A54) |
| A56 | c085 | Indicator-sum forms of $\mu_0$ and $\mu_1$ | how › mle | ✅ mle (the indicator forms are the displayed equations) |
| A57 | c085 | Boxed: $\Sigma = \frac{1}{n-1}\big(\sum_{U_0}(x - \mu_0)(x - \mu_0)^T + \sum_{U_1}(x - \mu_1)(x - \mu_1)^T\big)$ | how › mle | 🛠 E178 mle (eq-generative-classifiers-gda-sigma with 1/n; derivation box; by hand), mistakes |
| A58 | c086 | Prediction for a new $x$: $\arg\max_y P(y \mid x; \phi, \mu_0, \mu_1, \Sigma)$, with the parameters now known | how › boundary | ✅ boundary (argmax of the posterior) |
| A59 | c086 | Bayes' rule again for the posterior | how › boundary | ✅ boundary |
| A60 | c086 | The argmax of the two posteriors = whichever is above 0.5 | how › boundary | 🛠 E179 boundary (one half and the costs of mistakes) |
| A61 | c086 | Rule: 1 if $P(y=1 \mid x) \ge 0.5$, else 0 | how › boundary | ✅ boundary |
| A62 | c086 | Decision boundary $= \{x : P(y = 1 \mid x) = 0.5\}$ | how › boundary | ✅ boundary (the decision boundary defined) |
| A63 | c086 | Figure: + and o points separated by a straight diagonal line | how › boundary (figure) | ✅ boundary (fig-generative-classifiers-gda-boundary: two classes and the straight boundary, redrawn on the six points) |
| A64 | c087 | $P(y=1 \mid x) = P(x \mid y=1)P(y=1)/P(x; \phi, \mu_1, \mu_2, \Sigma)$ | how › boundary | 🛠 E181 boundary (derivation box, mu_0 and mu_1) |
| A65 | c087 | $= 1/(1 + \exp(-\theta^T x + \theta_0))$; $\theta \in \mathbb{R}^d$, $\theta_0 \in \mathbb{R}$ are functions of $\phi, \mu_1, \mu_2, \Sigma$ | how › boundary | 🛠 E180, E181 boundary (eq-generative-classifiers-gda-posterior), mistakes |
| A66 | c087 | Boundary: $\sigma = 0.5 \Rightarrow \exp(-(\theta^T x + \theta_0)) = 1 \Rightarrow \theta^T x + \theta_0 = 0$ | how › boundary | ✅ boundary (sigma(a) = 0.5 iff a = 0) |
| A67 | c087 | $P(y=1 \mid x) > 0.5 \iff \theta^T x + \theta_0 > 0$ | how › boundary | ✅ boundary (predicts class 1 exactly when the score is positive) |
| A68 | c087 | Therefore the decision boundary is a straight line | how › boundary | 🛠 E182 boundary (a hyperplane in d dimensions; the derivation shows why) |
| A69 | c088 | $P(y = 1 \mid x) = \sigma(\theta^T x + \theta_0)$, $\sigma$ the logistic function | how › boundary | ✅ boundary (eq-generative-classifiers-gda-posterior) |
| A70 | c088 | $\theta = \Sigma^{-1}(\mu_1 - \mu_0)$ | how › boundary | ✅ boundary (eq-generative-classifiers-gda-theta; (4, 1) by hand) |
| A71 | c088 | $\theta_0 = -\frac12\mu_1^T\Sigma^{-1}\mu_1 + \frac12\mu_0^T\Sigma^{-1}\mu_0 + \ln\frac{\phi}{1-\phi}$ | how › boundary | ✅ boundary (eq-generative-classifiers-gda-theta; -17 by hand) |
| A72 | c088 | $\theta$ "captures the direction of the decision boundary, scaled by the inverse covariance" | how › boundary | 🛠 E183 boundary (theta is the normal; Sigma^-1 turns the mean difference), mistakes |
| A73 | c088 | $\theta_0$ "adjusts for class imbalance and the distance between the class means" | how › boundary | 🛠 E184 boundary (midpoint and prior shift, eq-generative-classifiers-midpoint), mistakes |
| A74 | c089 | Table, assumptions: GDA assumes Gaussian $x \mid y$ and Bernoulli $y$, models $P(x, y)$, stronger; LR assumes a logistic $P(y=1 \mid x)$, models $P(y \mid x)$ | how › vs-logistic | ✅ vs-logistic (summary table: models, assumes) |
| A75 | c089 | Data size: GDA more efficient on small data, leverages prior knowledge; LR better with large data, no restrictive assumption | how › vs-logistic | 🛠 E186 vs-logistic (data efficiency, Efron, Ng & Jordan, learning-curve figure) |
| A76 | c089 | Feature types: GDA needs a distribution for each type, can get complex; LR handles mixed types naturally | how › vs-logistic | ✅ vs-logistic (feature types paragraph; Naive Bayes sidesteps it, nb-variants: mixed features) |
| A77 | c089 | Cost: GDA more expensive in high dimensions ($\Sigma, \mu_0, \mu_1$); LR less expensive | how › vs-logistic, practical | 🛠 E185 vs-logistic (cost paragraph), practical (cost table), mistakes |
| A78 | c090 | Discrete $x$, discrete $y$ (new case); text → features → $\mathbb{R}^d$ | how › naive-bayes | ✅ naive-bayes (discrete features; x in {0, 1}^d rather than R^d) |
| A79 | c090 | Vocabulary of size $d$ | how › naive-bayes | ✅ naive-bayes (vocabulary of size d) |
| A80 | c090 | "I am awesome" → binary vector with 1s for the words present | how › naive-bayes | ✅ naive-bayes ("I am awesome" -> (1, 1, 0, 1, 0, 0)) |
| A81 | c090 | A word that occurs twice is still 1 ("simplistic?") | how › naive-bayes, nb-variants | ✅ naive-bayes (counts lost), nb-variants (multinomial model keeps them) |
| A82 | c090 | No word-order information | how › naive-bayes | ✅ naive-bayes (order lost: "dog bites man") |
| A83 | c090 | Model $P(x \mid y)$ and $P(y)$ | how › naive-bayes | ✅ naive-bayes (we need P(x | y) for each class; the 2^d problem) |
| A84 | c090 | Naive Bayes assumption: $x_1, \dots, x_d$ independent given $y$ | how › naive-bayes | ✅ naive-bayes (eq-generative-classifiers-nb-assumption, conditional independence explained) |
| A85 | c090 | "In GDA the observations are independent; here the features are independent" | how › naive-bayes, mistakes | 🛠 E188 naive-bayes (both assume independent examples; Naive Bayes also independent features), mistakes |
| A86 | c090 | "The naive assumption, but in many cases true" | how › naive-bayes, nb-why, mistakes | 🛠 E187 naive-bayes, nb-why, mistakes |
| A87 | c090 | $p(x_1, \dots, x_d \mid y) = \prod_{i=1}^d P(x_i \mid y)$ | how › naive-bayes | ✅ naive-bayes (eq-generative-classifiers-nb-assumption, indexed by j) |
| A88 | c090 | GDA column: "$P(x \mid y) = \prod_{i=1}^n p(x_i \mid y_i) P(y_i)$"; $\Sigma$ can hold correlation information | how › naive-bayes | 🛠 E188 naive-bayes (GDA's covariance captures correlations; the likelihood formula is the joint likelihood, eq-generative-classifiers-gda-likelihood) |
| A89 | c091 | $P(x_1 \dots x_d \mid y) = P(x_1 \mid y) \cdots P(x_d \mid y)$, each factor Bernoulli | how › naive-bayes | ✅ naive-bayes (each factor a Bernoulli) |
| A90 | c091 | $\phi_{j \mid y=1} = P(x_j = 1 \mid y = 1)$, so $P(x_j = 0 \mid y = 1) = 1 - \phi_{j \mid y=1}$ | how › naive-bayes | ✅ naive-bayes (phi_{j|y=1} and 1 - phi) |
| A91 | c091 | $\phi_{j \mid y=0} = P(x_j = 1 \mid y = 0)$ | how › naive-bayes | ✅ naive-bayes |
| A92 | c091 | $\phi_y = P(y = 1)$ | how › naive-bayes | ✅ naive-bayes |
| A93 | c091 | Likelihood $\mathcal{L} = \prod_i P(x^i, y^i) = \prod_i P(x^i \mid y^i) P(y^i) = \prod_i \big(P(y^i) \prod_j P(x^i_j \mid y^i)\big)$ | how › naive-bayes | ✅ naive-bayes (the double product; 2d + 1 parameters vs 2(2^d - 1) + 1) |
| A94 | c092 | $\ell = \sum_i \log P(y^i; \phi_y) + \sum_i\sum_j P(x^i_j \mid y^i; \phi_{j\mid y})$ | how › naive-bayes | 🛠 E189 naive-bayes (eq-generative-classifiers-nb-loglik) |
| A95 | c092 | Solve $\nabla\ell = 0$ | how › naive-bayes | ✅ naive-bayes (derivation box: each estimate is a coin's fraction of heads) |
| A96 | c092 | Boxed: $\phi_y = \sum_i \mathbb{1}(y^i = 1)/n$ | how › naive-bayes | ✅ naive-bayes (eq-generative-classifiers-nb-mle) |
| A97 | c092 | Boxed: $\phi_{j\mid y=1} = \sum_i \mathbb{1}(x^i_j = 1, y^i = 1)/\sum_i \mathbb{1}(y^i = 1)$, per dimension | how › naive-bayes | ✅ naive-bayes (eq-generative-classifiers-nb-mle; worked example step 1) |
| A98 | c092 | It's the probability of each word given spam; a small value means the word rarely appears in spam | how › naive-bayes | ✅ naive-bayes (fraction of spam emails containing the word; small means rare in spam) |
| A99 | c092 | Boxed: $\phi_{j\mid y=0}$ likewise (with the red correction $x^i_j = 1$) | how › naive-bayes | ✅ naive-bayes (eq-generative-classifiers-nb-mle, with x_j = 1) |
| A100 | c093 | Prediction $P(y=1 \mid x) = P(x \mid y=1)P(y=1)/P(x)$; "this term can be zero" | how › laplace | ✅ naive-bayes (eq-generative-classifiers-nb-posterior), laplace (a zero factor zeroes the product) |
| A101 | c093 | A word ("cater") never in the training set, $j = 2$, so $x^i_2 = 0$ for all $i$ | how › laplace | 🛠 E190 laplace ("cater" in the vocabulary but in no training email) |
| A102 | c093 | $\phi_{2\mid y=1} = 0$ and $\phi_{2\mid y=0} = 0$ | how › laplace | ✅ laplace (both estimates 0) |
| A103 | c093 | $P(x)$ by the law of total probability, for one observation | how › laplace | ✅ laplace (the evidence by the law of total probability is 0 too) |
| A104 | c093 | $P(x \mid y=1) = \prod_j P(x_j \mid y=1)$ contains $P(x_2 = 1 \mid y=1) = 0$; same for $y = 0$ | how › laplace | ✅ laplace (each product contains the zero factor) |
| A105 | c093 | Therefore $P(x) = 0$ | how › laplace | ✅ laplace (the posterior is 0/0; NaN in log space), example step 4 |
| A106 | c094 | A word unseen in training gives 0/0 | how › laplace | ✅ laplace (0/0), example (scikit-learn returns NaN without smoothing) |
| A107 | c094 | Laplace smoothing; simple case: estimate the bias of a coin, $z \sim \mathrm{Bernoulli}(\phi)$ | how › laplace | ✅ laplace (the coin) |
| A108 | c094 | $n$ trials, tails and heads; $\mathcal{L}(\phi) = (1-\phi)(1-\phi)\cdots\phi$ | how › laplace | ✅ laplace (the coin's likelihood) |
| A109 | c094 | $\arg\max \log\mathcal{L} = \#\text{heads}/(\#\text{heads} + \#\text{tails})$ | how › laplace | ✅ laplace (fraction of heads; derivation box in naive-bayes) |
| A110 | c094 | 3 trials and no heads give $\phi = 0$ | how › laplace | ✅ laplace (three tails: 0) |
| A111 | c094 | Laplace: $(\#\text{heads} + 1)/(\#\text{heads} + \#\text{tails} + 2) = 1/4 = 0.25$ | how › laplace | 🛠 E191 laplace (1/5 = 0.2), mistakes, Q3 |
| A112 | c094 | The $+1$ is "adding a prior" | how › laplace | 🛠 E192 laplace (Going deeper: smoothing is a prior) |
| A113 | c094 | Laplace smoothing is mostly needed when you have little data | how › laplace | ✅ laplace (matters most with little data, but rare words always have little data) |
| A114 | c094 | Smoothed $\phi_{j\mid y=1} = (\sum_i \mathbb{1}(x^i_j = 1, y^i = 1) + 1)/(\sum_i \mathbb{1}(y^i = 1) + 2)$ | how › laplace | ✅ laplace (eq-generative-classifiers-nb-laplace), example (Laplace table), code (fit_bernoulli_nb) |

## Must add (not in the notes)

- [x] Book notation: bold vectors, $n$, $d$, $\log L$ for the log-likelihood, $\phi$ for the prior as in CS229, $\boldsymbol\theta$ and $\theta_0$ for the logistic form
- [x] The completed Bayes example as natural frequencies; why the evidence is needed for probabilities but not for the argmax; why "generative" (sampling from the model)
- [x] MLE derivations for all four parameter blocks, including $\boldsymbol\Sigma$ through the precision matrix; the $1/n$ vs $1/(n - K)$ normalization and what scikit-learn uses
- [x] GDA ⇒ logistic, derived; $\boldsymbol\theta$ as the boundary's normal; the midpoint and the prior shift; Mahalanobis distance vs Euclidean (nearest-centroid); many classes (linear discriminant functions, softmax posterior)
- [x] GDA vs logistic regression: the converse fails (Poisson, exponential family); separable data; Efron's efficiency result and Ng & Jordan's two regimes (learning-curve figure); robustness to outliers (figure); missing features and unlabeled data (link to clustering-em)
- [x] QDA: separate covariances, quadratic boundaries (1-D and 2-D figure), parameter counts, regularized QDA, scikit-learn refusing rank-deficient class covariances
- [x] Fisher's discriminant: LDA as a supervised projection, between/within scatter, at most $K - 1$ directions, comparison with PCA (figure), digits
- [x] Naive Bayes: $2^d - 1$ parameters without the assumption; log space and log-sum-exp; Naive Bayes is linear in the features (log-odds weights, likelihood ratios); Bernoulli vs multinomial event models; Gaussian Naive Bayes = QDA with diagonal covariances; categorical and mixed features; complement Naive Bayes
- [x] Laplace smoothing as a Beta prior (posterior mean), add-alpha, $(\text{count} + 1)/(N + k)$; an unseen word cancels after smoothing; scikit-learn's NaN with `alpha=0`
- [x] Why Naive Bayes works (Domingos & Pazzani) and why its probabilities are extreme (double counting, demo on near-duplicate features), calibration
- [x] Practical: shrinkage covariance (Ledoit–Wolf) when $d$ is close to $n$ (figure); affine invariance of LDA; changing priors at deployment; streaming updates; costs; In production
