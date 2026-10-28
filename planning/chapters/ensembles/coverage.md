# Coverage: Ensembles: bagging, random forests, boosting & stacking (`ensembles`)

Every item from the notes must end up resolved: ✅ included (§) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id). See CLAUDE.md, steps 2 and 7.

## Errata to resolve

- [x] **E563** (fixed: intuition, voting (the two assumptions), right panel of the vote figure, mistakes) `r012` ⚠️ [medium] Slide: "independent means that the errors are uncorrelated" → independence is stronger than being uncorrelated, and the binomial calculation needs (mutually) independent errors. Real ensemble members make positively correlated errors, so the actual gain is far smaller than the binomial curve suggests.
- [x] **E564** (fixed: voting, @eq-ensembles-vote-error starts at ⌊M/2⌋ + 1; 0.0343 asserted) `r013` ⚠️ [medium] Boxed sum's lower limit "k = k" → the sum starts at $k_0 = \lfloor n/2 \rfloor + 1$ (= 6 for n = 11). The slide formula also omits it. The worked value 0.034 is correct (0.0343).
- [x] **E565** (fixed: voting: equal weights are the default in both kinds of vote; soft voting is `voting="soft"` and needs `predict_proba`) `r013` ⚠️ [medium] "for soft voting" (arrow to `weights=[1, 1, 1]`) → mlxtend's `EnsembleVoteClassifier` defaults to `voting='hard'`. Weights apply to both hard voting (weighted vote counts) and soft voting. Soft voting needs `voting='soft'` and base models with `predict_proba`. The code shown does plain hard majority voting.
- [x] **E566** (fixed: variance section (bias squared, 0-1 loss pointer to @sec-generalization), mistakes) `r015` ⚠️ [high] "Loss = Bias + Variance + Noise" → for squared-error loss, expected test error $= \text{Bias}^2 + \text{Variance} + \sigma^2_{\text{noise}}$: bias enters *squared*. There is no such clean additive split for 0-1 loss.
- [x] **E567** (fixed: AdaBoost API paragraph, mistakes; all code uses `estimator`) `r016` ⚠️ [medium] Outdated API: `BaggingClassifier(base_estimator=…)` → the parameter is `estimator=` since scikit-learn 1.2; `base_estimator` was removed in 1.4.
- [x] **E568** (fixed: boosting contrast table; gradient boosting "The difference from AdaBoost") `r016` ❓ "Differ in the way weights are updated": AdaBoost re-weights *training examples* and combines learners with weights $\alpha_r$. Gradient boosting has no example weights: each new tree is fit to the negative gradient (pseudo-residuals) of the loss and is added with a learning rate. State it that way in the book.
- [x] **E569** (fixed: XGBoost section opening) `r016` ❓ "Earlier was not used due to computational resources" is loose history: gradient boosting (Friedman 2001, R `gbm`) was widely used before XGBoost. XGBoost and LightGBM made it fast and scalable (second-order splits, histogram binning, sparsity handling, parallel split finding).
- [x] **E570** (fixed: boosting section defines the indicator function) `r017` ⚠️ [medium] "$\mathbb 1(h_j(x))$ – identity fn" → it is the *indicator* function $\mathbb 1[h_j(\mathbf x) = i]$: 1 if the condition holds, else 0. (r018 labels it correctly.)
- [x] **E571** (fixed: AdaBoost, values of α: ½ ln 99 = 2.30 with the natural logarithm; asserted) `r018` ⚠️ [medium] "$\varepsilon = 0.01 \Rightarrow \alpha = \log_2(99)$" → with the slide's formula $\alpha = \tfrac12\log\tfrac{0.99}{0.01} = \tfrac12\ln 99 \approx 2.30$ (the ½ was dropped and the base changed). The intuition (small error → large say) is right.
- [x] **E572** (fixed: AdaBoost "What the model stores") `r018` ⚠️ [medium] "No. of parameters: $\alpha \to r$, $w \to (r \times n)$" → the sample weights $w$ are training-time bookkeeping, not parameters of the fitted model. The final ensemble stores $k$ weak learners plus their $k$ weights $\alpha_r$.
- [x] **E573** (fixed: Going deeper "two ways to write the update, and SAMME"; ε defined with $f_m(\mathbf{x}^{(i)}) \neq y^{(i)}$; the from-scratch code asserts scikit-learn's weights are twice ours) `r018` ❓ The slide (½ log, update by $e^{\mp\alpha}$) and the paper (log without ½, multiply only misclassified points by $e^{\alpha}$) give the same normalised weights: both raise the misclassified/correct weight ratio by $(1-\epsilon)/\epsilon$. Say so if both versions appear in the book. For SAMME the "better than chance" condition becomes $\mathrm{err} < 1 - 1/K$, not $< 1/2$. The slide's line 8 should read $h_r(\mathbf x^{[i]}) \ne y^{[i]}$.
- [x] **E574** (fixed: AdaBoost API sentence (SAMME only, `estimator`); version history in the old-API mistake, checked on scikit-learn 1.9.1: no `algorithm` argument) `r019` ⚠️ [medium] Outdated API (same as r016): `AdaBoostClassifier(base_estimator=…)` → `estimator=` (scikit-learn ≥ 1.2). `algorithm='SAMME.R'` (the lecturer's note, and the old default) was deprecated in 1.4 and removed in 1.6. SAMME is now the only algorithm.
- [x] **E575** (fixed: gradient boosting "Why it's called gradient boosting", mistakes) `r020` ⚠️ [medium] "residual = y − ŷ ↳ it can be MSE" → the residual is not the MSE. For squared-error loss $L = \tfrac12(y-\hat y)^2$, the *negative gradient* $-\partial L/\partial \hat y = y - \hat y$ is exactly the residual. That is why fitting residuals is gradient descent in function space. For other losses the tree fits pseudo-residuals (r021).
- [x] **E576** (fixed: gradient boosting "The difference from AdaBoost") `r020` ❓ "Doesn't use weights for training examples or classifiers (explicitly)" is right about example weights. But every tree is scaled by the learning rate α, and per-leaf values come from a line search (r021, step C). That plays the role of AdaBoost's $\alpha_r$.
- [x] **E577** (fixed: gradient boosting "Which losses work", mistakes) `r021` ⚠️ [medium] "This is one of the conditions for boosting to work: a differentiable fn" → *gradient* boosting needs a differentiable loss. Boosting in general does not: AdaBoost is defined through weighted 0-1 errors (equivalently, it minimises exponential loss). "SSE" and "MSE" give the same pseudo-residuals up to a constant factor.
- [x] **E578** (fixed: "The learning rate and the number of trees", learning-rate figure with asserted minima) `r021` ❓ Slide: "if α = 1, low bias but high variance" → better put: a large learning rate fits faster and overfits sooner for a fixed number of trees. Shrinkage (α ≈ 0.01–0.1) with more trees generalises better (Friedman). It is a bias–variance trade-off only *for fixed T*.
- [x] **E579** (fixed: algorithm step (c) sums over $\mathbf{x}^{(i)} \in R_{jm}$) `r021` ⚠️ [medium] Slide index typo, repeated on r022: the sum in step C runs over $\mathbf x^{(i)} \in R_{j,t}$, not $R_{i,j}$.
- [x] **E580** (fixed: "Two details are easy to get wrong", loss table, worked example, mistakes) `r022` ⚠️ [medium] "$\hat y$ is the avg. of the labels in that node" → for squared loss, $\hat y_{j,t}$ is the mean of the *pseudo-residuals* in leaf $R_{j,t}$, not of the original labels $y$. Only $h_0$ (Step 1) is the mean of the labels. For other losses it is a one-dimensional line search (e.g. median of residuals for absolute loss; a Newton step for log-loss).
- [x] **E581** (fixed: "Two details are easy to get wrong", mistakes) `r022` ⚠️ [medium] "If not, sum over its value" (with the slide's "Summation just in case examples end up in multiple nodes") → in a tree each example lands in exactly one leaf. The sum $\sum_j \hat y_{j,t}\,\mathbb 1(\mathbf x \in R_{j,t})$ only writes the piecewise-constant tree as one expression: the indicator picks the single leaf containing $\mathbf x$. Nothing is summed over several leaves.
- [x] **E582** (fixed: XGBoost "Parallelism inside each tree", mistakes) `r023` ⚠️ [medium] "XGBoost was born to make it more efficient … can be run parallelly across CPUs" → XGBoost still builds trees one after another; boosting stays sequential. The parallelism is *inside* each tree: split finding across features and threads over presorted column blocks, plus distributed and out-of-core training.
- [x] **E583** (fixed: Going deeper "how XGBoost finds splits at scale": weighted quantile sketch and why it weights by $h_i$, global vs local proposals, mergeable sketches for distributed training; checked against the paper) `r023` ❓ The approximate global/local columns mean candidate split points proposed from (weighted) quantiles of each feature, once per tree (global) or again after each split (local). Quantile sketches can be merged across machines, which is what makes distributed training possible. The note mixes "approximate splits" with "distributed".
- [x] **E584** (fixed: Going deeper "how XGBoost finds splits at scale" (the three `colsample_by*` multiply), translation box, mistakes) `r023` ❓ "50% of features at each node (like random forests)" → XGBoost's column subsampling is per tree by default (`colsample_bytree`). Per level is `colsample_bylevel`. Per split, as in random forests, is `colsample_bynode`.
- [x] **E585** (fixed: Going deeper "how XGBoost finds splits at scale" (`hist` default since 2.0, `device="cuda"`); version history in the old-API mistake (`gpu_hist` deprecated in 2.0, removed in 3.1, checked in the 3.1.0 release notes)) `r023` ⚠️ [medium] Outdated: since XGBoost 2.0 the default is `hist` (`auto` now just means `hist`), and GPU training is chosen with `device="cuda"`, not `tree_method="gpu_hist"`.
- [x] **E586** (fixed: "What LightGBM added": leaf-wise growth, GOSS, EFB; "faster, yes, but not more accurate as a rule") `r023` 🕳️ LightGBM (Microsoft; Ke et al., NeurIPS 2017): leaf-wise (best-first) tree growth, GOSS (gradient-based one-side sampling) and EFB (exclusive feature bundling), not just histograms. "Better accuracy" is not guaranteed; leaf-wise trees overfit small data unless `num_leaves` / `min_data_in_leaf` are tuned.
- [x] **E587** (fixed: end of "What LightGBM added" (on 38 test examples one prediction moves accuracy by 2.6 points), mistakes) `r024` ❓ The three accuracies (0.95 / 0.97 / 1.00) come from a 38-example test set, so they differ by one or two predictions (1/38 ≈ 0.026). They do not show that LightGBM is more accurate (see the "better pred. accuracy" note on r023).
- [x] **E588** (fixed: leaf-wise bullet (`num_leaves`, `min_data_in_leaf` are the main controls; `max_depth` defaults to no limit), mistakes) `r024` 🕳️ In LightGBM, `max_depth=8` is not the main capacity control: trees grow leaf-wise and are capped by `num_leaves` (default 31).
- [x] **E589** (fixed: random forests, "How many features": √d, d/3, Breiman's log₂ d + 1, scikit-learn defaults, a hyperparameter; max_features figure) `r025` ❓ The author's boxed $\log_2 m + 1$ candidate features per split is one of the settings Breiman (2001) tried ($F = \text{int}(\log_2 M + 1)$), probably taken from the lecture; the default most interviewers expect is $\sqrt m$ for classification (sklearn `max_features="sqrt"`) and $m/3$ (Breiman's recommendation) for regression (sklearn's regressor defaults to all features, `1.0`). Present it as one heuristic among several, and as a hyperparameter.
- [x] **E590** (fixed: "How a forest predicts": Breiman's votes vs scikit-learn's equal-weight probability average; the leaf example) `r025` ❓ "Don't have [$w_i$] in RF" — true only in the sense of *no tunable weights*: sklearn's RF averages the trees' `predict_proba` with equal weights $w_i = 1/T$ (soft voting), whereas Breiman's original RF used hard majority voting. "The node" in the $p_{i,j}$ example should be the **leaf** the sample lands in (class proportions of the bootstrap training samples there).
- [x] **E591** (fixed: @eq-ensembles-variance with derivation and floor figure; random forests motivation; out-of-bag section; feature-importance tip) `r025` 🕳️ Missing the *why*: per-split feature subsampling decorrelates the trees; for $T$ trees with pairwise correlation $\rho$ the ensemble variance is $\rho\sigma^2 + \frac{1-\rho}{T}\sigma^2$, so lowering $\rho$ cuts the variance that bagging alone can't remove. Also not mentioned: OOB error estimate, feature importance.
- [x] **E592** (fixed: stacking "The trap", the stacking demo (asserted), Q11, mistakes) `r026` ⚠️ [medium] "prone to overfitting if any one initial classifier is overfitting" → the real problem is *leakage*: in naive stacking the meta-classifier is fit on base-model predictions for the **same samples the base models were trained on**. Those in-sample predictions are optimistically good (an unpruned tree or 1-NN reproduces $y$ almost perfectly), so the meta-learner learns to over-trust whichever base model memorised the training set. Fix = out-of-fold predictions via K-fold CV (r027).
- [x] **E593** (fixed: "Making stacking work" (diversity; majority voting is the special case with a fixed combiner), mistakes) `r026` ❓ Green "Majority voting" label on the stacking algorithm: stacking is *not* majority voting — hard majority voting is the special case where $h'$ is fixed to the mode instead of learned (the crossed-out "mode" suggests the author caught this). Also, "same model doesn't make sense" should read "need diverse base models (uncorrelated errors)"; the same algorithm with different hyperparameters/feature sets can still be stacked.
- [x] **E594** (fixed: book notation throughout: $n$ examples, $d$ features, $M$ models; the meta-learner's table is $n \times M$) `r026` ❓ Notation clash to settle in the book: the slide (Tang et al.) uses $m$ samples / $n$ features and $h_1 \dots h_n$ for models on the next slide; the author relabels $n$ = samples, $m$ = features, $T$ = models.
- [x] **E595** (fixed: last paragraph of stacking (scikit-learn follows the four steps; mlxtend's two classes); our own demo shows the leak, and the text says its small gain is within noise, asserted on six more datasets) `r027` ❓ The two demos give identical scores (0.98 / 0.95) on the small Iris split, so they don't actually show the benefit of CV stacking — don't cite them as evidence. (mlxtend's CV variant is `StackingCVClassifier`; sklearn's `StackingClassifier` builds the meta-features with `cross_val_predict` and refits the base estimators on the full training set, i.e. Step 3 of Algorithm 19.8.)

## Outline (step 3)

| Section | Content |
|---|---|
| header | why interviewers ask, objectives, prerequisites |
| `short` | the 60-second answer: voting, bagging and random forests, boosting, stacking; variance vs bias |
| `intuition` | 11 spam filters at 25% error; independence and correlated mistakes; vote figure (S-curve, correlated voters); accurate and diverse |
| `how` › Voting | hard voting; binomial error with the corrected lower limit; the two assumptions; soft voting with the notes' 0.8/0.9/1.3 table and a case where the two disagree; weights |
| `how` › Why averaging works | bias² + variance + noise; bias–variance figure (redrawn); $\rho\sigma^2 + (1-\rho)\sigma^2/M$ with derivation and floor figure; bias can't be averaged away; ambiguity decomposition |
| `how` › Bagging | bootstrap table; $(1 - 1/n)^n \to 1/e$; pseudocode; unstable learners, parallel training, step functions, soft voting in scikit-learn; out-of-bag evaluation |
| `how` › Random forests | random feature subsets per split; max_features choices; trade-off figure; how a forest predicts (votes vs probabilities, leaf example); out of the box; more trees don't overfit; strength and correlation, extra trees; importance tip |
| `how` › Boosting | weak learners (Schapire); recipe; weighted vote with numbers; indicator; how learners use weights; bagging vs boosting table |
| `how` › AdaBoost | pseudocode; ε, α, update with numbers (0.3 → 0.424 → weights 1/6 and 1/14); last learner at error ½; AdaBoost figure; what the model stores; two versions and SAMME; exponential-loss derivation; training-error bound; scikit-learn API |
| `how` › Gradient boosting | four houses; residual tree; learning rate; negative gradient = residual; general algorithm (corrected); loss table and log-loss derivation; learning rate vs trees figure; tree size, subsampling, AdaBoost contrast, losses |
| `how` › XGBoost | history; regularized objective; second-order step and leaf value; gain; gamma and min_child_weight; systems side (exact/approx/hist, missing values, parallelism, subsampling, GPUs); Higgs-1M numbers |
| `how` › Histogram boosting and LightGBM | binning, histograms, sibling subtraction (figure); bins as regularizer; library bins; leaf-wise growth (figure), GOSS, EFB; library translation table |
| `how` › Stacking | meta-learner on an $n \times M$ table; the leak; out-of-fold algorithm with figure; Wolpert's original; diversity, probabilities, simple meta-learner, voting as a special case, honest evaluation; blending; scikit-learn and mlxtend |
| `example` | two rounds of gradient boosting on the houses; XGBoost leaf values and gain by hand; checked in code |
| `code` | from scratch: bagging with OOB, AdaBoost (matches scikit-learn), gradient boosting (matches scikit-learn), histogram split finding; scikit-learn model comparison; naive vs out-of-fold stacking |
| `practical` | which ensemble to reach for; tuning; probabilities (calibration code and reliability figure); categorical features and missing values (one-split demo, CatBoost box); cost table; production callout; interpretation |
| `compare` | voting, bagging/RF, AdaBoost, gradient boosting, stacking; trees vs other model families; tabular foundation models (TabPFN) box |
| `questions` | 12 graded questions (4 easy, 6 medium, 2 hard) |
| `mistakes` | 12 mistakes from the errata |
| `cheatsheet`, `reading` | |

## Atoms from the notes (step 2)

Status after drafting (step 7): ✅ included (section) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id). Notation is the book's throughout: the notes' $n$ classifiers, $T$ trees and $h$ models are $M$ and $f_m$ here, and the learning rate $\alpha$ is $\eta$.

| # | Page | Atom | Section | Status |
|---|---|---|---|---|
| A01 | r012 | Ensemble methods overview: majority voting, bagging, boosting, gradient boosting, random forests, stacking | short, intuition | ✅ short, intuition (four recipes) |
| A02 | r012 | Majority voting classifier: train $n$ models on the training set, each predicts, a vote decides (flow diagram) | how › voting | ✅ how › voting |
| A03 | r012 | $\hat y_f = \mathrm{mode}\{h_1(\mathbf x), \dots, h_n(\mathbf x)\}$ | how › voting | ✅ how › voting (with $f_m$, $M$) |
| A04 | r012 | Three steps: train the classifiers, predict with each, choose by majority vote | how › voting | ✅ how › voting |
| A05 | r012 | Why majority voting works: $n$ independent classifiers, binary task, base error $\varepsilon < 0.5$ | how › voting | ✅ how › voting (two assumptions) |
| A06 | r012 | Slide: "independent means the errors are uncorrelated" | how › voting, mistakes | 🛠 E563 how › voting, mistakes |
| A07 | r012 | The vote is wrong when $k > n/2$ classifiers are wrong; binomial PMF $\binom{n}{k}\varepsilon^k(1-\varepsilon)^{n-k}$ | how › voting | ✅ how › voting (each factor explained) |
| A08 | r012 | $\binom{n}{k} = \frac{n!}{k!(n-k)!}$ | how › voting | ✅ how › voting |
| A09 | r013 | Ensemble error = binomial upper tail (cumulative probability), lower limit written "k = k" | how › voting | 🛠 E564 @eq-ensembles-vote-error |
| A10 | r013 | Worked example: $n = 11$, $\varepsilon = 0.25$ → 0.034 | intuition, how › voting | ✅ intuition, how › voting (term by term: 0.0268 + 0.0076; asserted), Q5 |
| A11 | r013 | Plot of ensemble error vs base error: below the diagonal for $\varepsilon < 0.5$, crossing at 0.5, above beyond | intuition (figure) | ✅ intuition (vote figure, left panel, redrawn) |
| A12 | r013 | Soft voting $\hat y = \arg\max_j \sum_i w_i p_{i,j}$; $p_{i,j}$ classifier $i$'s probability for class $j$; $w_i$ optional, default $1/n$ | how › voting | ✅ how › voting (@eq-ensembles-soft-vote) |
| A13 | r013 | Code: mlxtend `EnsembleVoteClassifier` over three Iris trees (depths None, 1, 3), 84/28/38 split, validation accuracies 0.86/0.82/0.93/0.93 | how › voting | ✂️ slide code not reproduced; scikit-learn's `VotingClassifier` described instead, and its 28-example validation scores prove nothing (see E587) · 🛠 E565 |
| A14 | r013 | Author: `weights=[1, 1, 1]` means soft voting | how › voting, mistakes | 🛠 E565 how › voting, mistakes |
| A15 | r014 | Bagging algorithm: for $i = 1..n$ draw a bootstrap sample of size $m$, train $h_i$; predict by majority vote | how › bagging | ✅ how › bagging (pseudocode, also regression) |
| A16 | r014 | Each bootstrap sample has the training-set size, drawn uniformly with replacement | how › bagging | ✅ how › bagging |
| A17 | r014 | Bagging is voting with a different bootstrap sample per model instead of the same data | how › bagging | ✅ how › bagging |
| A18 | r014 | Bootstrap figure: 10 examples, 3 bootstrap samples with repeats; left-out examples are out of bag | how › bagging | ✅ how › bagging (table from our own seeded draw; asserted) |
| A19 | r014 | $P(\text{not drawn}) = (1 - 1/m)^m \to 1/e \approx 0.368$ | how › bagging | ✅ how › bagging (@eq-ensembles-oob, why the limit holds), Q2 |
| A20 | r014 | $P(\text{chosen}) \approx 0.632$, 63.2% unique; plot from 0.672 at $m = 5$ to 0.632 | how › bagging | ✅ how › bagging (table of values instead of the plot; asserted) |
| A21 | r015 | Loss = Bias + Variance + Noise | how › variance, mistakes | 🛠 E566 how › variance, mistakes |
| A22 | r015 | Annotations: bias ~ "accuracy", variance ~ "precision", noise ~ "unmodeled" | how › variance | ✅ how › variance (bias, variance and noise defined in words) · 🔀 the accuracy/precision analogy → @sec-generalization |
| A23 | r015 | High-bias example: a linear model or stump fit to a curved true function with noisy training data | how › variance (figure) | ✅ how › variance (bias–variance figure, left panel, redrawn) |
| A24 | r015 | A decision stump is a one-split tree | how › boosting | ✅ how › boosting |
| A25 | r015 | High-variance example: an unpruned tree passes through every training point | how › variance (figure) | ✅ how › variance (figure, middle panel) |
| A26 | r015 | With several training sets the straight-line fits barely change: "bagging can't help" high bias | how › variance | ✅ how › variance ("What averaging can't fix is bias") |
| A27 | r015 | Bagging reduces the variance of high-variance models: the average of the jagged fits is smooth | how › variance (figure) | ✅ how › variance (figure, right panel; asserted over 30 training sets) |
| A28 | r015 | Regression trees predict step functions ("axhlines"), not curves, but bagging still reduces variance; sketch $x_1 > 5$ cm with leaf values and a new example | how › bagging | ✅ how › bagging ("Averaged trees are still step functions") · ✂️ the sketch's numbers are partly scribbled out |
| A29 | r016 | Code: `BaggingClassifier(base_estimator=tree, n_estimators=500, oob_score=True, bootstrap=True, bootstrap_features=False, n_jobs=1)` on Iris; OOB 0.93, test 0.95 | code | 🛠 E567 code (from-scratch bagging with OOB, and `BaggingClassifier(estimator, …, oob_score=True)`) · ✂️ the Iris scores (38 test flowers) |
| A30 | r016 | Bagging works with any base model, not just trees | how › bagging | ✅ how › bagging (stable vs unstable learners [@breiman1996bagging]) |
| A31 | r016 | `max_depth=None` because we want unpruned, high-variance trees | how › bagging | ✅ how › bagging |
| A32 | r016 | `n_estimators` = number of bootstrap rounds | how › bagging, code | ✅ code |
| A33 | r016 | `n_jobs`: bagging is parallel; each bootstrap model can train on its own CPU | how › bagging | ✅ how › bagging, cost table |
| A34 | r016 | OOB samples act as a validation set (`oob_score_`) | how › OOB | ✅ how › OOB (plus caveats), code |
| A35 | r016 | A trailing underscore marks attributes available only after fitting | how › OOB | ✅ how › OOB |
| A36 | r016 | Boosting works with high-bias models to improve accuracy | how › boosting | ✅ how › boosting |
| A37 | r016 | Two families: adaptive boosting (AdaBoost, Freund & Schapire 1997) and gradient boosting (Friedman 2001; XGBoost, Chen & Guestrin 2016; LightGBM; scikit-learn's `GradientBoostingClassifier`) | how › boosting, AdaBoost, gradient boosting | ✅ (cited at each section) |
| A38 | r016 | "Gradient boosting wasn't used earlier for lack of computing power; XGBoost and LightGBM optimized it" | how › XGBoost | 🛠 E569 how › XGBoost |
| A39 | r016 | AdaBoost and gradient boosting differ in how weights are updated and models combined | how › boosting, gradient boosting | 🛠 E568 boosting table, gradient boosting "The difference from AdaBoost" |
| A40 | r017 | General boosting: training sample → $h_1$; weighted sample → $h_2$; …; sequential | how › boosting | ✅ how › boosting (recipe) |
| A41 | r017 | Binary prediction $\mathrm{sign}(\sum_j w_j h_j(\mathbf x))$ for labels $\pm 1$; worked example with votes 1, 1, −1 → sign(1) = 1 | how › boosting | ✅ how › boosting (@eq-ensembles-weighted-vote; weights 0.9, 0.6, 1.2) |
| A42 | r017 | Multiclass: $\arg\max_i \sum_j w_j \mathbb 1[h_j(\mathbf x) = i]$; "identity function" | how › boosting | 🛠 E570 how › boosting (indicator defined) |
| A43 | r017 | Training is sequential, not parallel like bagging | how › boosting | ✅ how › boosting (table), AdaBoost (no `n_jobs`) |
| A44 | r017 | Boosting combines like majority voting, with weights | how › boosting | ✅ how › boosting |
| A45 | r017 | Algorithm: uniform weights; loop: fit a weak learner to the weighted data, raise the weights of mistakes; weighted vote | how › boosting | ✅ how › boosting |
| A46 | r017 | Weak learner = slightly better than random guessing, e.g. a stump | how › boosting | ✅ how › boosting [@schapire1990strength] |
| A47 | r017 | Weights enter the information gain (weighted impurity) so the next model focuses on mistakes; logistic regression can weight its loss too | how › boosting | ✅ how › boosting (three ways a learner uses weights) |
| A48 | r017 | Alternative: draw a bootstrap sample with probabilities proportional to the weights | how › boosting | ✅ how › boosting |
| A49 | r018 | AdaBoost pseudocode: $k$ rounds, $w_1(i) = 1/n$, normalize, fit, $\epsilon_r$, stop if $\epsilon_r > 1/2$, $\alpha_r = \frac12\log\frac{1-\epsilon_r}{\epsilon_r}$, update by $e^{\mp\alpha_r}$, predict $\arg\max_j \sum_r \alpha_r \mathbb 1[h_r(\mathbf x) = j]$ | how › AdaBoost | ✅ how › AdaBoost (pseudocode in book notation, each formula walked through) · 🛠 E573 (line 8 written with $\neq$) |
| A50 | r018 | Normalizing does nothing in the first round (weights are already uniform) | how › AdaBoost | ✅ how › AdaBoost ("In the first round all weights are 1/n") |
| A51 | r018 | $\epsilon_r$ = number of mistakes weighted by the example weights | how › AdaBoost | ✅ how › AdaBoost |
| A52 | r018 | Stop if the learner is worse than random guessing | how › AdaBoost | ✅ how › AdaBoost (stop at $\varepsilon \geq 1/2$; SAMME's $1 - 1/K$) |
| A53 | r018 | Each classifier gets its own $\alpha$ | how › AdaBoost | ✅ how › AdaBoost |
| A54 | r018 | "Number of parameters: $\alpha \to r$, $w \to r \times n$" | how › AdaBoost, mistakes | 🛠 E572 "What the model stores", mistakes |
| A55 | r018 | Intuition for $\alpha$: $\varepsilon = 0.5$ gives $\alpha = 0$; $\varepsilon = 0.01$ gives a large $\alpha$ ("$\log_2 99$") | how › AdaBoost | 🛠 E571 how › AdaBoost (values for 0.5, 0.3, 0.01 and above 0.5; asserted) |
| A56 | r018 | Figure: AdaBoost with stumps on 2-D data, misclassified points up-weighted over three rounds, combined boundary | how › AdaBoost (figure) | ✅ how › AdaBoost (figure redrawn from our own run) |
| A57 | r018 | Each classifier has its own weakness; the weighted vote combines them | how › AdaBoost | ✅ how › AdaBoost (figure text) |
| A58 | r018 | SAMME (Zhu et al. 2009) and the paper's binary AdaBoost: $\alpha = \log\frac{1-\mathrm{err}}{\mathrm{err}}$, multiply only mistakes by $e^{\alpha}$, renormalize | how › AdaBoost | 🛠 E573 Going deeper (the two versions agree) |
| A59 | r018 | SAMME's $\alpha$ adds $\log(K - 1)$; reduces to AdaBoost for $K = 2$ ($\log 1 = 0$) | how › AdaBoost | ✅ Going deeper (and why the term is needed) |
| A60 | r019 | Code side by side: bagging with an unpruned tree vs AdaBoost with a stump, 500 estimators each | code | ✅ code (from-scratch AdaBoost with stumps; model comparison) |
| A61 | r019 | AdaBoost has no `n_jobs` because it's sequential | how › AdaBoost | ✅ how › AdaBoost |
| A62 | r019 | `AdaBoostClassifier(base_estimator=stump, n_estimators=500, algorithm='SAMME')` on Iris: test 0.97; `estimator_weights_` 1.33, 2.20, 2.73, … | code | 🛠 E574 code (`estimator`; SAMME only; our listing shows `estimator_weights_` are twice our $\alpha_m$) · ✂️ the Iris numbers |
| A63 | r019 | Lecturer's note "SAMME.R" | how › AdaBoost | 🛠 E574 (removed in 1.6) |
| A64 | r020 | Gradient boosting is like AdaBoost: sequential trees fix earlier errors, weak to strong, but uses deeper trees than stumps | how › gradient boosting | ✅ how › gradient boosting ("Tree size") |
| A65 | r020 | Gradient boosting uses no weights for examples or classifiers (explicitly) | how › gradient boosting | 🛠 E576 "The difference from AdaBoost" |
| A66 | r020 | Harder to parallelize | how › XGBoost, cost | ✅ how › XGBoost (parallel inside each tree), cost table |
| A67 | r020 | Conceptual steps: base tree (root only); next tree fits the errors of the previous; combine and repeat | how › gradient boosting | ✅ how › gradient boosting (steps 1–3) |
| A68 | r020 | House example: rooms, city, age → price ($M): 1.5, 0.5, 0.25, 0.1; base prediction 0.5875 | how › gradient boosting, example | ✅ how › gradient boosting (table; the city column, unique per row, dropped as useless), worked example |
| A69 | r020 | The root node predicts the average | how › gradient boosting | ✅ how › gradient boosting |
| A70 | r020 | Residuals $y - \hat y$ = 0.9125, −0.0875, −0.3375, −0.4875; "it can be MSE" | how › gradient boosting | ✅ residual table · 🛠 E575 |
| A71 | r020 | Residual tree: Age ≥ 30 → 0.9125; Rooms ≥ 10 → −0.0875; else → average −0.4125 | how › gradient boosting, example | ✅ how › gradient boosting, worked example (checked against scikit-learn's tree) |
| A72 | r020 | The residuals become the new target | how › gradient boosting | ✅ how › gradient boosting |
| A73 | r021 | Predict Lansing as $0.5875 + \alpha \times (-0.4125)$ | how › gradient boosting | ✅ how › gradient boosting (0.546 with $\eta = 0.1$; 0.175 with $\eta = 1$) |
| A74 | r021 | Learning rate between 0 and 1; "if $\alpha = 1$, low bias but high variance" | how › gradient boosting | 🛠 E578 learning-rate section and figure |
| A75 | r021 | Adding the predictions of each step gives an additive model | how › gradient boosting | ✅ how › gradient boosting |
| A76 | r021 | Step 0: data and a differentiable loss (MSE, SSE, NLL) | how › gradient boosting | ✅ general algorithm, loss table · 🛠 E577 |
| A77 | r021 | Step 1: $h_0(\mathbf x) = \arg\min_{\hat y} \sum_i L(y^{(i)}, \hat y)$ | how › gradient boosting | ✅ general algorithm step 1 (and the best constant per loss) |
| A78 | r021 | Step 2: pseudo-residuals $r_{i,t}$; fit a tree with leaves $R_{j,t}$; per-leaf $\hat y_{j,t} = \arg\min$ (sum over "$R_{i,j}$"); update with $\alpha \sum_j \hat y_{j,t} \mathbb 1(\mathbf x \in R_{j,t})$ | how › gradient boosting | ✅ general algorithm steps 2a–d · 🛠 E579 |
| A79 | r021 | Step 3: return $h_T$ | how › gradient boosting | ✅ general algorithm step 3 |
| A80 | r021 | $T$ = total number of trees | how › gradient boosting | ✅ ($M$ in book notation) |
| A81 | r021 | "A differentiable loss is a condition for boosting to work" | how › gradient boosting, mistakes | 🛠 E577 "Which losses work", mistakes |
| A82 | r022 | $h_0$ turns out to be the average for squared loss | how › gradient boosting | ✅ loss table |
| A83 | r022 | Pseudo-residual of tree $t$ and example $i$ is the derivative of the loss | how › gradient boosting | ✅ "Why it's called gradient boosting", general algorithm |
| A84 | r022 | The tree is fit on the dataset's features; leaves $R_{1,t}, R_{2,t}, R_{3,t}$ in the example | how › gradient boosting | ✅ general algorithm step 2b |
| A85 | r022 | Step C: "$\hat y$ is the average of the labels in the node" | how › gradient boosting, mistakes | 🛠 E580 details, worked example, mistakes |
| A86 | r022 | Add the previous prediction, then compute the loss (inside the argmin) | how › gradient boosting | ✅ general algorithm step 2c |
| A87 | r022 | "Summation just in case examples end up in multiple nodes" | how › gradient boosting, mistakes | 🛠 E581 details, mistakes |
| A88 | r022 | Learning rate usually 0.1; e.g. $T = 100$ trees | how › gradient boosting | ✅ learning-rate section, translation table |
| A89 | r022 | Prediction combines all trees: $h_0 + \alpha \sum_t$ tree$_t$ | how › gradient boosting | ✅ additive model $F_M = F_0 + \eta \sum_m f_m$ |
| A90 | r022 | Each step reduces the pseudo-residuals by a small amount | how › gradient boosting, example | ✅ worked example (each round closes a tenth of the gap) |
| A91 | r023 | Original gradient boosting is sequential and expensive; XGBoost was created to make it efficient | how › XGBoost | 🛠 E569, E582 how › XGBoost |
| A92 | r023 | XGBoost paper's table of systems: exact greedy, approximate global/local, out-of-core, sparsity aware, parallel; pGBRT, Spark MLlib, H2O, scikit-learn, R GBM | how › XGBoost | ✅ the five features (parallelism and missing values in the text; the rest in the "how XGBoost finds splits at scale" box) · ✂️ the 2016 system-by-system grid, now outdated (all these libraries have changed) |
| A93 | r023 | Approximate split finding across machines: combine running statistics from each node | how › XGBoost | 🛠 E583 systems side |
| A94 | r023 | "Can run in parallel across CPUs" | how › XGBoost | 🛠 E582 systems side |
| A95 | r023 | Out-of-core: data needn't fit in memory | how › XGBoost | ✅ systems side |
| A96 | r023 | Sparsity-aware: handles missing values automatically | how › XGBoost, practical › categorical | ✅ systems side (default direction), missing values |
| A97 | r023 | Table 3 (Higgs-1M, 500 trees): XGBoost 0.684 s/tree, AUC 0.8304; colsample 0.5: 0.640 s, 0.8245; scikit-learn 28.51 s, 0.8302; R gbm 1.032 s, 0.6224 | how › XGBoost | ✅ XGBoost vs scikit-learn (about 40 times faster, same AUC; checked against the paper) · ✂️ the colsample and R gbm rows (minor) |
| A98 | r023 | `colsample=0.5`: "50% of features at each node, like random forests" | how › XGBoost, mistakes | 🛠 E584 systems side, table, mistakes |
| A99 | r023 | XGBoost summary: regularized loss, sparsity-aware, weighted quantile sketch, cache-aware access, compression, sharding, CART trees, complexity penalty, second-order approximation, row and column subsampling, exact greedy on one machine | how › XGBoost | ✅ how › XGBoost (all items; cache, compression and sharding summarized as column blocks, out-of-core and distributed) |
| A100 | r023 | Column subsampling = features; row subsampling = examples | how › XGBoost | ✅ systems side |
| A101 | r023 | LightGBM: "faster and better prediction accuracy" | how › histograms | 🛠 E586 "What LightGBM added" |
| A102 | r023 | Histogram split finding: exact greedy sorts; histograms bucket continuous features into bins; faster, less memory | how › histograms | ✅ how › histograms (three tricks, figure), code (from-scratch histogram split) |
| A103 | r023 | LightGBM parameters `max_bin`, `min_data_in_bin`, `bin_construct_sample_cnt` | how › histograms | ✅ `max_bin` (text, table) · ✂️ `min_data_in_bin`, `bin_construct_sample_cnt` (rarely tuned, not interview material) |
| A104 | r023 | XGBoost `tree_method`: auto, exact, approx, hist; `max_bin` default 256 | how › XGBoost | 🛠 E585 how › XGBoost, table (checked against the XGBoost 3.x docs) |
| A105 | r023 | Author: histograms "reduce overfitting too", "GPU enabled" | how › histograms, XGBoost | ✅ binning as a mild regularizer (LightGBM tuning guide), GPUs |
| A106 | r023 | Histogram = bucketing interval-level features | how › histograms | ✅ how › histograms (trick 1) |
| A107 | r023 | (gap) GOSS, EFB, leaf-wise growth | how › histograms | ✅ "What LightGBM added" (figure for leaf-wise) · 🛠 E586 |
| A108 | r024 | Code: `GradientBoostingClassifier(learning_rate=0.1, n_estimators=100, max_depth=8)` on Iris, test 0.95; "not a stump" | code, how › gradient boosting | ✅ deeper trees than stumps ("Tree size"); `GradientBoostingClassifier` in the model comparison · ✂️ the Iris code and score |
| A109 | r024 | XGBoost native API: `DMatrix`, `max_depth` 8, `eta` 0.1, `multi:softprob`, `num_class` 3, `num_boost_round=100`, argmax of probabilities; test 0.97 | how › histograms (table), how › gradient boosting | ✅ `eta`, `num_boost_round` (default only 10), multiclass via $K$ trees per round and softmax · ✂️ the code (XGBoost isn't in the book's environment) |
| A110 | r024 | LightGBM `LGBMClassifier(n_estimators=100, max_depth=8, learning_rate=0.1)`, test 1.00; LightGBM is by Microsoft | how › histograms | ✅ LightGBM from Microsoft; defaults in the table · ✂️ the code · 🛠 E587, E588 |
| A111 | r024 | (gaps) the 38-example test set; `num_leaves` | how › histograms, mistakes | 🛠 E587, E588 |
| A112 | r025 | Random forests work well out of the box without much tuning | how › RF | ✅ how › RF, practical › choosing |
| A113 | r025 | Random forest = bagged trees + random feature subsets | how › RF | ✅ how › RF |
| A114 | r025 | A fresh random subset of features at each node (figure with Iris columns crossed out at the root and at a child) | how › RF | ✅ how › RF (the root/child example in words) · ✂️ the slide's table figure |
| A115 | r025 | Number of features per node $= \log_2 m + 1$ | how › RF | 🛠 E589 how › RF (one of several heuristics) |
| A116 | r025 | Soft voting in RF; "no $w_i$ in RF" | how › RF | 🛠 E590 "How a forest predicts" |
| A117 | r025 | Worked soft vote: [0.2, 0.2, 0.6], [0.3, 0.4, 0.3], [0.3, 0.3, 0.4] → totals 0.8, 0.9, 1.3 → class 3 | how › voting | ✅ how › voting (table, plus the hard vote) |
| A118 | r025 | $p_{i,j}$ from a node with labels 1, 1, 2 → 2/3 and 1/3 | how › RF | ✅ "How a forest predicts" · 🛠 E590 (the leaf, from the bootstrap sample) |
| A119 | r025 | (gaps) decorrelation formula, OOB, feature importance | how › variance, RF, OOB | 🛠 E591 |
| A120 | r026 | Stacking (Wolpert 1992): data $n \times m$ → base predictions $n \times T$ → a combiner | how › stacking | ✅ how › stacking ($n \times M$ table) · 🛠 E594 |
| A121 | r026 | Algorithm 19.7: learn $T$ base classifiers on $D$; new data $\mathbf x'_i = (h_1(\mathbf x_i), \dots, h_T(\mathbf x_i))$; learn $h'$; $H(\mathbf x) = h'(h_1(\mathbf x), \dots)$ | how › stacking | ✅ "The trap" (the naive version, and why it leaks) |
| A122 | r026 | A base model can contribute a class-probability vector (0.1, 0.3, 0.6) instead of a label | how › stacking | ✅ how › stacking (probability columns; feed probabilities, not labels [@ting1999issues]) |
| A123 | r026 | Notation: $n$ samples, $m$ features (relabelled from the slide) | how › stacking | 🛠 E594 |
| A124 | r026 | Label "Majority voting" on the stacking algorithm; "mode" crossed out | how › stacking, mistakes | 🛠 E593 "Making stacking work", mistakes |
| A125 | r026 | Diagram: training set → models → predictions → meta-classifier → final prediction | how › stacking | ✅ how › stacking (described; the out-of-fold figure shows the full procedure) |
| A126 | r026 | Using the same model makes no sense; use different kinds (LR, AdaBoost, XGBoost, LightGBM) | how › stacking | 🛠 E593 (diverse models; same algorithm with different settings can work) |
| A127 | r026 | Naive stacking overfits "if any initial classifier overfits" | how › stacking, mistakes | 🛠 E592 "The trap", demo, Q11, mistakes |
| A128 | r026 | Fix with $k$-fold cross-validation (5-fold figure, averaged performance) | how › stacking | ✅ "The fix" (out-of-fold figure, redrawn for stacking) · 🔀 cross-validation itself → @sec-model-evaluation |
| A129 | r027 | Algorithm 19.8: split into $K$ folds; fit base models on $D \setminus D_k$, predict $D_k$; meta-features from out-of-fold predictions; learn $h'$; refit base models on all of $D$ | how › stacking | ✅ "The fix" (four steps) |
| A130 | r027 | Each base learner is fit $K$ times (5× for $K = 5$) | how › stacking | ✅ ($k + 1$ times including the refit), cost table |
| A131 | r027 | The folds' held-out predictions together form the whole $n \times T$ meta-feature matrix | how › stacking (figure) | ✅ out-of-fold figure |
| A132 | r027 | Refit the base models on all data, otherwise you must pick one of the CV models at prediction time | how › stacking | ✅ "Why refit in step 4?" |
| A133 | r027 | Code: mlxtend `StackingClassifier` (naive) with kNN, RF, HGB, AdaBoost, tree, LR meta; train 0.98, test 0.95 | code | ✅ our own naive-vs-out-of-fold demo (asserted), mlxtend's two classes named · ✂️ the slide code and its Iris scores · 🛠 E595 |
| A134 | r027 | Code: scikit-learn `StackingClassifier(estimators, final_estimator=lr, cv=10)` (new in 0.22); same scores | code | ✅ code (`StackingClassifier(…, cv=5)`), stacking section (follows the four steps; `passthrough`) · 🛠 E595 |

## Must add (not in the notes)

- [x] Why averaging cuts variance: $\rho\sigma^2 + \frac{1-\rho}{M}\sigma^2$, derived and simulated (the pilot sends readers here)
- [x] Random forests' feature subsampling, with the trade-off measured (ambiguity decomposition, @krogh1995neural)
- [x] Histogram-based gradient boosting: up to 255 bins, the sibling-subtraction trick, checked in scikit-learn's source (`grower.py`) and the LightGBM docs (the pilot sends readers here)
- [x] Native handling of categorical features: sorting by gradient statistics (Fisher 1958), scikit-learn, LightGBM, XGBoost, CatBoost's ordered target statistics (the pilot sends readers here)
- [x] Usable probabilities from tree models: forests, boosting, AdaBoost's squeezed range, calibration with `CalibratedClassifierCV`, reliability diagram (the pilot sends readers here)
- [x] Missing values in boosting libraries (default directions; scikit-learn's missing-value bin)
- [x] AdaBoost as exponential-loss minimization, the "last learner at error ½" property, the training-error bound
- [x] Log-loss gradient boosting (pseudo-residual $y - p$, Newton leaf values, $K$ trees per round)
- [x] XGBoost's second-order leaf values and gain, `gamma` and `min_child_weight`
- [x] Early stopping, tuning order, cost table, production callout, interpretation (SHAP pointer)
- [x] Extremely randomized trees; stochastic gradient boosting; blending
- [x] Library translation table (scikit-learn 1.9.1, XGBoost 3.x docs, LightGBM 4.7.0, checked Oct 2026)
- [x] Tabular foundation models (TabPFN) vs gradient-boosted trees, cited to the Nature paper, TabArena and the TabPFN-2.5 report
