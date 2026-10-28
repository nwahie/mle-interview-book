# Coverage: Feature engineering & feature selection (`features`)

Every item from the notes must end up resolved: ✅ included (§) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id). See CLAUDE.md, steps 2 and 7.

## Errata to resolve

- [x] **E665** (fixed: selection says PCA helps distance-based models; Common mistakes: PCA doesn't limit a tree's depth and ignores the label, so it isn't the fix for overfitting; it can help or hurt accuracy) `r054` ❓ "Useful in KNN, dec. tree also to overfit, PCA helps": reducing dimensions does help distance-based KNN. For decision trees, PCA is not a standard fix: trees already choose features, and PCA's rotated, dense components can make axis-aligned splits worse and harder to interpret. Tree overfitting is controlled with depth limits, pruning or ensembles. Also, PCA is unsupervised, so the highest-variance directions need not be the most predictive.
- [x] **E666** (fixed: embedded (only L1 selects), mistakes) `r055` ⚠️ [medium] "L1/L2 regularization" as embedded selection: only L1 (lasso) drives coefficients exactly to zero, so only L1 selects features. L2 (ridge) shrinks all coefficients but keeps every feature. Raschka's outline says "L1-regularized logistic regression".
- [x] **E667** (fixed: selection (where permutation importance sits), Q3) `r055` ❓ Listing permutation importance under wrapper methods follows the lecture outline. Strictly, it is a model-agnostic importance score computed after training on held-out data (drop in score when one feature is shuffled). It searches no feature subsets, though it can be used to rank and drop features.
- [x] **E668** (fixed: filter (what a variance threshold means), example 1, mistakes) `r056` ⚠️ [medium] "Features with higher variance may contain more info": variance ignores the target and depends on scale. It says nothing about relevance to $y$, and features in different units can't be compared (after standardisation every variance is 1). VarianceThreshold is for dropping (near-)constant features, or binary/same-scale features as on the slide. On the slide, the "green" column has $p = 3/8$ and $\text{Var} = 0.234 > 0.16$, so it is kept; the "red" column has $p = 1/8$ and $\text{Var} = 0.109 < 0.16$, so it is dropped.
- [x] **E669** (fixed: filter (scikit-learn divides by n)) `r056` ❓ "we can use n−1": that gives the unbiased sample variance, but sklearn's `VarianceThreshold` uses the population variance ($1/n$). The difference is irrelevant for spotting near-constant features.
- [x] **E670** (fixed: categorical (sparse output bullet; code prints csr_matrix)) `r056` ❓ "By default sklearn saves the data using sparse array": this is specific to `OneHotEncoder`, which returns a SciPy sparse matrix by default (`sparse_output=True`, formerly `sparse`); `.toarray()` makes it dense. Most sklearn transformers return dense NumPy arrays.
- [x] **E671** (fixed: embedded (soft threshold, standardize, C as inverse strength; → generalization for the derivation)) `r057` 🕳️ Missing *why* L1 selects features: the L1 penalty's corners on the axes (soft-thresholding; subgradient at 0) set small weights exactly to 0, while L2 only shrinks them. Standardise features first, because the penalty depends on scale. λ (sklearn's `C` = 1/λ) controls how sparse the result is.
- [x] **E672** (fixed: embedded (`sqrt` default); `auto` removal in the API-changes box (code section)) `r057` ❓ `max_features='auto'` was deprecated in scikit-learn 1.1 and removed in 1.3; `RandomForestClassifier` now defaults to `'sqrt'`, which behaves the same for classification.
- [x] **E673** (fixed: example 2 (0.495, asserted; notes had 0.53)) `r058` ⚠️ [high] The arithmetic is wrong: $\frac{6}{15}\cdot 0.65 + \frac{4}{15}\cdot 0.81 = 0.260 + 0.216 = 0.476$, so the decrease is $0.97 - 0.476 \approx 0.49$, not 0.53. (The numbers themselves are consistent: a 6:9 root has $H = 0.971$; the children are pure 5:0, 5:1 ($H = 0.650$) and 3:1 ($H = 0.811$).)
- [x] **E674** (fixed: embedded (random-number demo, one-hot remark), mistakes, Q7) `r058` ⚠️ [medium] The first caveat gets the mechanism muddled. The documented bias is toward **high-cardinality** features (continuous features, or categoricals with many levels such as IDs): they offer many more candidate thresholds, so deep trees pick them by chance, and MDI is computed on the training data. One-hot encoding works the other way: it spreads a categorical's importance across many weak dummy columns. The fix is permutation importance on held-out data.
- [x] **E675** (fixed: example 2 (three-way split noted), eq-features-mdi (N_t/N weighting, per-tree normalization)) `r058` ❓ The example uses a 3-way split, but scikit-learn's CART trees only make binary splits. The idea is the same (parent impurity minus size-weighted child impurities), and sklearn also multiplies each node's decrease by $N_t/N$, the fraction of all samples that reach the node.
- [x] **E676** (fixed: permutation (OOB: 1/e on average), mistakes) `r059` ⚠️ [medium] "There always would be 1/3 of the sample … not used": that is the average, not something that always holds. The chance an example is missed by $n$ draws with replacement is $(1-1/n)^n \to e^{-1} \approx 0.368$, so about 36.8 % of the data is OOB per tree, and the fraction varies from tree to tree.
- [x] **E677** (fixed: permutation (correlated-features demo, pros and cons), Q8) `r059` 🕳️ Permutation-importance caveats interviewers ask about: correlated features mask each other (shuffle one and its twin still carries the signal, so both look unimportant); shuffling creates unrealistic feature combinations; compute it on OOB/held-out data and repeat the shuffles to get a spread.
- [x] **E678** (fixed: rfe (never checks accuracy; fit count asserted), mistakes) `r060` ⚠️ [medium] "Set weight to zero one by one & check the effect on accuracy" and "step = no. of features to remove while checking accuracy": RFE never evaluates accuracy. It fits the model, drops the `step` feature(s) with the smallest |coefficient| (or importance), refits on the rest, and repeats until `n_features_to_select` remain. How many features to keep is chosen separately by CV (`RFECV`, or the GridSearchCV pipeline on the slide). Removing features one at a time and checking the score is sequential backward selection. (The notes state the procedure correctly on r061.)
- [x] **E679** (fixed: rfe (scaler inside the grid-search pipeline and inside RFECV's refit model), mistakes) `r060` ❓ The slide standardises `X_train` once, before GridSearchCV (`grid.fit(X_train_std, …)`), so every CV validation fold has influenced the scaler (mild leakage). The note's "can standardize in pipeline" is the right fix: `make_pipeline(StandardScaler(), RFE(...), KNeighborsClassifier())`.
- [x] **E680** (fixed: rfe (gap is 2 of 54 wines; CV score is the best of 60 configurations)) `r060` ❓ "100 % :-)": the test set is only 54 wines (30 % of 178), so 1.0 vs 0.963 is a 2-sample difference, and the 0.992 CV score is the best of 12 × 9 = 108 configurations. That is weak evidence that RFE helped.
- [x] **E681** (fixed: rfe (pros and cons; the real limit is linear effects), mistakes) `r061` ⚠️ [medium] "Assumes linear separability (if GLM is used)" is mis-stated. Logistic regression does not need linearly separable classes; perfect separation actually makes unregularised LR weights diverge. The real limitation is that GLM coefficients only capture effects that are linear in the link, so a feature that matters non-linearly or through interactions can get a small weight and be eliminated.
- [x] **E682** (fixed: rfe (judges features jointly; interactions only if the model can represent them)) `r061` ❓ "Takes feature interaction into account": RFE judges features jointly (each coefficient is conditional on the others, unlike univariate filters). Real interaction effects are captured only if the base model can represent them (trees/RF, or explicit interaction terms); a plain GLM cannot.
- [x] **E683** (fixed: permutation (step 3a shuffles held-out data, labels fixed), mistakes) `r062` ❓ Slide step 3a ("permute feature column $j$ in the original dataset") and the figure label "training examples" are loose. The shuffle should be applied to the held-out data used for the step-2 baseline, as the code `score(X_val_perm, …)` shows. Only $X_j$ is shuffled; $y$ stays fixed.
- [x] **E684** (fixed: permutation (drop-column variant; demo shows it falls to about 0 with a correlated copy)) `r062` ❓ The column-drop ("drop-column", LOCO) variant permutes nothing: it retrains without feature $j$, so it measures how much the *model family* relies on $j$, at $K+1$ fits for $K$ features. Correlated features deflate it too, because the refit model leans on the twin.
- [x] **E685** (fixed: permutation (use it for selection with care), mistakes) `r063` ⚠️ [medium] "val set is not needed for permutation selection" is misleading. It still needs held-out data: the code computes the importances on `X_test`. If those importances are then used to *select* features, the test set has been used to build the model and its score is no longer unbiased. Select on a validation set (or with CV) and keep the test set for the final evaluation.
- [x] **E686** (fixed: sequential (31, 8,191, 536 million; eq-features-sfs-cost; score subsets by CV)) `r064` 🕳️ Give the numbers: exhaustive search tries $\sum_{k=1}^{m}\binom{m}{k} = 2^m - 1$ subsets (31 for $m = 5$, about $5.4\times10^8$ for the slide's 29 features). Going all the way down, SBS needs about $m(m+1)/2$ fits, but it is greedy and can miss the best subset (the floating variants partly fix this). Each candidate subset must be scored on validation data or with CV, not on training data.
- [x] **E687** (fixed: sequential (29 features give 29 subsets of size 28)) `r064` ❓ The slide has an off-by-one: 29 features give 29 subsets of size 28, so the last row should be "Subset 29", not "Subset 28".
- [x] **E688** (fixed: sequential (forward vs backward costs for 5 and 95 of 100), mistakes, Q9) `r065` ⚠️ [medium] "[Backward is] low on computational cost too" doesn't match the plot it points at. In panel (b), SBS (≈5 s) is slower than SFS (≤2.5 s). Backward starts from all features, so its early fits use large models and it needs many rounds to reach a small subset. The "When To Use" slide on this same page gives the real rule: forward when you want few features, backward when you keep most of them.
- [x] **E689** (fixed: sequential (nesting example, floating search, Pudil's result is one experiment), example 4) `r065` ❓ "Backward is pretty close to optimal": that holds in this one 20-D experiment. Both SFS and SBS are greedy and suffer from *nesting* (a feature, once added or removed, is never reconsidered). Pudil et al. (1994) proposed the floating variants (SFFS/SBFS) to fix exactly that.
- [x] **E822** (fixed: missing (fill values are part of the model; indicator), fit-on-train) `s043` 🕳️ Imputation statistics (mean / median / mode) must be fitted on the training data only and the *same* values reused at serving time, stored with the model or feature pipeline; otherwise you get leakage and training–serving skew. A missing-indicator feature is also standard, since missingness is often informative.
- [x] **E823** (not applicable here: the deployment part of s044 belongs to monitoring-mlops (primary home of s040–s051), whose coverage lists E823 too) `s044` ❓ "TFLite": TensorFlow Lite was rebranded **LiteRT** (2024). Also name ONNX Runtime Mobile, Core ML and ExecuTorch (PyTorch) as edge runtimes.
- [x] **E824** (fixed in part: leakage (split time-ordered data by time); comparing with the production model, per-slice evaluation and deployment gates → monitoring-mlops) `s044` 🕳️ "Model evaluation – CV techniques" is thin for a pipeline stage. Time-dependent data needs time-based (out-of-time) splits, not shuffled K-fold, which leaks future data. Evaluation should also compare against the baseline / current production model and per data slice, and gate deployment (the "model validation" box in the s040 diagram).

## Outline (step 3)

| Section | Content |
|---|---|
| header | why interviewers ask, objectives, prerequisites |
| `short` | the 60-second answer: engineering, leakage, selection |
| `intuition` | the model sees only numbers; one good feature beats a better algorithm; noise features sink k-NN (figure); selection vs extraction; three jobs |
| `how` › Learn every transform from the training data | fit/transform, pipelines, reuse at serving (→ model-evaluation for CV mechanics) |
| `how` › Scaling | which models care and why; standardization, min-max, robust, max-abs; k-NN on wine raw vs scaled |
| `how` › Transforms, outliers and bins | log, Box–Cox, Yeo–Johnson, quantile (figure); capping at percentiles; binning; splines |
| `how` › Creating features | interactions (XOR), polynomial count, ratios, windowed aggregates, cyclical time |
| `how` › Missing values | drop, impute, indicator, model-based; fit on training data; native handling (→ ensembles) |
| `how` › Categorical features | one-hot (dummy trap, sparse, unknown and rare categories), ordinal, counts |
| `how` › High-cardinality categories | target encoding (smoothing, the leak, cross-fitting, demo), hashing (collisions, demo), embeddings, native (→ ensembles) |
| `how` › Leakage | definition and the "would I have it?" test; target, temporal (centered-window demo, 3/4 derivation), group/duplicate, preprocessing; detection; training–serving skew |
| `how` › Feature selection: why and how | selection vs extraction (PCA), five reasons, filter/embedded/wrapper, where permutation importance sits |
| `how` › Filter methods | variance threshold and Bernoulli variance; correlation, F, chi-squared, mutual information; pairwise correlation; XOR blind spot |
| `how` › Embedded methods | L1 path (figure), why L2 doesn't select (→ generalization); MDI algorithm, corrected example, RF randomness, high-cardinality bias demo, correlated features demo |
| `how` › Permutation importance | algorithm, OOB version, drop-column variant, pros and cons, held-out data, wine demo |
| `how` › Recursive feature elimination | algorithm, fit count, pros and cons, choosing k with RFECV / grid search (figure) |
| `how` › Sequential feature selection | exhaustive count, SBS, SFS, costs, forward vs backward, nesting and floating variants, scikit-learn vs mlxtend |
| `example` | variance threshold by hand; impurity importance by hand (corrected); smoothed and out-of-fold target encoding by hand; forward vs backward on a three-feature example |
| `code` | from scratch: permutation importance, forward selection, out-of-fold target encoder; scikit-learn: a ColumnTransformer pipeline, permutation_importance, RFE, SFS |
| `practical` | workflow; cost of each selection method; select inside CV; stability; when not to select; in production (skew, point-in-time, feature stores) |
| `compare` | encodings table; selection methods table |
| `questions` | 12 graded questions |
| `mistakes` | errors from the notes worth teaching |
| `cheatsheet`, `reading` | |

## Atoms from the notes (step 2)

Status after drafting (step 7): ✅ included (section) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id).

| # | Page | Atom | Section | Status |
|---|---|---|---|---|
| A01 | r054 | Dimensionality reduction splits into feature selection (keep or drop original columns; the output is a subset) and feature extraction (transform into a dense lower-dimensional space) | selection-why | ✅ intuition (selection and extraction), selection |
| A02 | r054 | Selection examples: $\chi^2$, t-test, iterative feature elimination | filter, rfe | ✅ filter ($\chi^2$; the t-test as the two-class F), rfe (iterative elimination) |
| A03 | r054 | Extraction examples: PCA, LDA | selection-why | ✅ intuition (PCA, LDA) |
| A04 | r054 | "Useful in KNN; for a decision tree too, to overfit [less], PCA helps" | selection-why, mistakes | 🛠 E665 (selection: PCA helps distance-based models; mistakes: not a fix for trees) |
| A05 | r054 | Why reduce dimensions: curse of dimensionality | intuition, selection-why | ✅ intuition (figure, curse of dimensionality, Going deeper), selection reason 1 |
| A06 | r054 | … computational efficiency | selection-why | ✅ selection reason 2 |
| A07 | r054 | … easier data collection | selection-why | ✅ selection reason 3 |
| A08 | r054 | … storage space | selection-why | ✅ selection reason 4 |
| A09 | r054 | … interpretability | selection-why | ✅ selection reason 5 |
| A10 | r054 | Lecture outline: categories; filter; embedded (L1-regularized LR, RF importance); wrapper (RFE, permutation importance, SFS) | selection-why | ✅ selection (families table); the chapter's section order follows it |
| A11 | r054 | Filter methods eliminate features using intrinsic properties (univariate, bivariate, multivariate statistics) | filter | ✅ selection, filter |
| A12 | r054 | Filter examples: variance threshold, information gain, pairwise correlation | filter | ✅ filter (variance threshold; mutual information = information gain; pairwise correlation) |
| A13 | r055 | Embedded methods are built into the learning algorithm | embedded | ✅ selection, embedded |
| A14 | r055 | Embedded: L1/L2 regularization | embedded | 🛠 E666 (embedded, mistakes) |
| A15 | r055 | Embedded: decision tree selects features while maximizing information gain | embedded | ✅ embedded (tree-based importance) |
| A16 | r055 | Wrapper methods optimize model performance while eliminating features | selection-why | ✅ selection (wrappers) |
| A17 | r055 | Wrappers: RFE, SFS, permutation importance | selection-why | ✅ selection · 🛠 E667 |
| A18 | r056 | Variance threshold: compute each feature's variance; "higher variance may contain more info", for discrete and continuous features | filter, mistakes | 🛠 E668 (filter, mistakes) |
| A19 | r056 | $\text{Var} = \frac{1}{n}\sum (x^{(i)} - \mu)^2$; "we can use $n-1$" | filter | ✅ filter (eq-features-variance) · 🛠 E669 |
| A20 | r056 | One-hot (Bernoulli) feature: $\text{Var} = p(1-p)$ | filter, example | ✅ filter, example 1 |
| A21 | r056 | scikit-learn `feature_selection` filters: GenericUnivariateSelect, SelectPercentile, VarianceThreshold, chi2, f_classif, f_regression, r_regression, mutual_info_classif, mutual_info_regression | filter | ✅ filter (scores against the label; SelectKBest, SelectPercentile, GenericUnivariateSelect) |
| A22 | r056 | Code: 8 colors one-hot with `drop='first'`, `VarianceThreshold(.8 * (1 - .8))` keeps one column | example | ✅ example 1 (code reproduces the slide's output column, asserted) |
| A23 | r056 | A binary feature is dropped when more than 80% of its values are the same | filter, example | ✅ filter (80% rule), example 1 |
| A24 | r056 | "By default sklearn saves the data using sparse array"; `.toarray()` | categorical | 🛠 E670 (categorical) |
| A25 | r057 | Logistic regression drawn as a single neuron (net input, sigmoid, threshold, error, updates) | embedded | ✅ embedded (described in words; slide figure not reproduced) |
| A26 | r057 | Log-loss of logistic regression | embedded | ✅ embedded (log loss, averaged per the book notation) |
| A27 | r057 | L1 norm / lasso: $\lambda\lVert\mathbf{w}\rVert_1 = \lambda\sum_j \lvert w_j\rvert$ added to the loss | embedded | ✅ embedded · 🛠 E671 |
| A28 | r057 | UCI Wine data: 178 wines, 13 features, 3 classes; `df.head()` | permutation, code | ✅ scaling (scikit-learn's bundled copy, `load_wine`, instead of downloading the UCI file); ✂️ `df.head()` table (adds nothing) |
| A29 | r057 | RF importances on wine (bar chart, proline, flavanoids, color intensity, OD280, alcohol on top) | embedded, permutation | ✅ code (fig-features-wine-importance, MDI panel) |
| A30 | r057 | Importances sum to 1 | embedded | ✅ embedded, fig-features-wine-importance |
| A31 | r057 | `forest.estimators_`: 500 trees, each with its own `random_state`; `max_features='auto'` $= \sqrt{m}$ | embedded | ✅ embedded (each tree differs), API-changes box · 🛠 E672; ✂️ the 500-tree `estimators_` listing (100 trees as on r063) |
| A32 | r057 | Two random aspects of a forest (bootstrap samples, random feature subsets at each node), which is why the trees differ | embedded | ✅ embedded |
| A33 | r058 | MDI algorithm (scikit-learn): for each tree, impurity decrease at each split on the feature, weighted by the examples at that node; averaged over trees; normalized to sum 1 | embedded | ✅ embedded (eq-features-mdi) |
| A34 | r058 | Worked example: root $N = 15$, entropy 0.97; children 5 (0), 6 (0.65), 4 (0.81); "decrease = 0.53" | embedded, example | 🛠 E673, E675 (example 2) |
| A35 | r058 | Features used near the root get more weight | embedded | ✅ embedded |
| A36 | r058 | Caveat: impurity importance inflates categorical (many-valued) features | embedded, mistakes | 🛠 E674 (embedded demo, mistakes, Q7) |
| A37 | r058 | Caveat: correlated features share importance | embedded, permutation | ✅ embedded, permutation (correlated demo) |
| A38 | r059 | OOB accuracy: predict each tree's OOB examples (~1/3), majority vote over the trees that didn't train on example $i$, fraction correct | permutation | ✅ permutation (collapsed OOB box) |
| A39 | r059 | OOB permutation importance: votes for the correct class before and after permuting feature $j$ in each tree's OOB examples; average over trees; repeat per feature | permutation | ✅ permutation (collapsed OOB box) |
| A40 | r059 | "Does not have to be OOB": a general version with a holdout set | permutation | ✅ permutation (held-out version) |
| A41 | r059 | If a feature is unimportant, shuffling it barely changes accuracy | permutation | ✅ permutation (opening) |
| A42 | r059 | "There always would be 1/3 of the sample … not used" | permutation, mistakes | 🛠 E676 (permutation, mistakes) |
| A43 | r060 | RFE (notes): standardize; find the feature with the smallest coefficient in linear/logistic regression; "set weight to zero one by one & check the effect on accuracy" | rfe, mistakes | 🛠 E678 (rfe, mistakes) |
| A44 | r060 | Code: wine split 70/30, stratified; `StandardScaler` fit on the training data | rfe, code | ✅ rfe · 🛠 E679 (scaler inside the pipeline) |
| A45 | r060 | `RFE(estimator=lr, n_features_to_select=5, step=1)`; `support_`; Alcohol, Flavanoids, Color intensity, Hue, Proline | rfe, code | ✅ rfe (same five features, asserted) |
| A46 | r060 | "step = no. of features to remove while checking accuracy" | rfe | 🛠 E678 (rfe) |
| A47 | r060 | `transform` keeps only the 5 selected features | code | ✅ rfe (`transform` passes only the kept columns) |
| A48 | r060 | RFE inside a pipeline with KNN; grid search over `rfe__n_features_to_select` 1–12 and `n_neighbors` 1–9, 10-fold CV | rfe, code | ✅ rfe (grid over 1–12 features and 1, 3, 5, 7, 9 neighbors; 5-fold instead of 10 to keep the build fast) |
| A49 | r060 | Results: 3 neighbors, 5 features, CV 0.992; test 1.0 vs 0.963 with all features ("100% :-)") | rfe | 🛠 E680 (rfe) |
| A50 | r060 | "Can standardize in pipeline" | rfe, code | 🛠 E679 (rfe, mistakes) |
| A51 | r060 | RFE works with any model exposing `coef_` or `feature_importances_` (RF, XGBoost, SVC); traditionally GLMs; "RFE with simpler model" | rfe | ✅ rfe (any model with `coef_` or `feature_importances_`; GLMs traditional; a cheap model ranks for an expensive one) |
| A52 | r061 | RFE pro: you choose the number of features explicitly | rfe | ✅ rfe pros and cons |
| A53 | r061 | RFE con: needs grid search (or similar) to choose that number | rfe | ✅ rfe (how many features to keep) |
| A54 | r061 | RFE pro: not expensive with GLMs | rfe | ✅ rfe pros and cons |
| A55 | r061 | RFE pro: "takes feature interaction into account" | rfe | 🛠 E682 (rfe) |
| A56 | r061 | RFE con: "assumes linear separability (if GLM is used)" | rfe, mistakes | 🛠 E681 (rfe, mistakes) |
| A57 | r061 | RFE con: doesn't optimize the performance metric directly | rfe | ✅ rfe pros and cons |
| A58 | r061 | RFE steps: fit on all data; rank by weight or importance; remove the least important (`step=1`); refit; repeat to the desired number | rfe | ✅ rfe (steps 1–4) |
| A59 | r062 | Permutation importance: shuffle one column, measure the drop in performance with the same model; the drop is the importance | permutation | ✅ permutation (procedure) |
| A60 | r062 | The fitted model stays the same; only the validation data changes | permutation | ✅ permutation (what stays fixed) |
| A61 | r062 | Slide steps 1–3: fit on training; baseline on validation (0.99); for each feature permute, score, take the difference | permutation | 🛠 E683 (permutation) |
| A62 | r062 | Repeat many times (50×) and average | permutation | ✅ permutation (repeats) |
| A63 | r062 | Figure: one column shuffled, $y$ unchanged; $0.99 - 0.85 = 0.14$ | permutation | ✅ permutation (0.99 − 0.85 = 0.14, credited to Raschka's lecture 13) |
| A64 | r062 | Column-drop variant: remove the column, refit, compare validation scores; more accurate but more expensive; not tied to one fitted model | permutation | 🛠 E684 (permutation: drop-column variant) |
| A65 | r062 | Pros: model-agnostic; any metric; easy to understand | permutation | ✅ permutation pros |
| A66 | r062 | ± importance is specific to the model | permutation | ✅ permutation cons |
| A67 | r062 | ± needs an independent set (not prone to overfitting), which hurts on small datasets | permutation | ✅ permutation cons |
| A68 | r062 | Con: undervalued when two features are highly correlated | permutation | 🛠 E677 (permutation demo and cons, Q8) |
| A69 | r063 | Code: wine 70/30 split; "val set is not needed for permutation selection" | permutation, mistakes | 🛠 E685 (permutation, mistakes) |
| A70 | r063 | RF with 100 trees: 100% training and test accuracy | permutation | ✅ code (100% train and test, printed from the run) |
| A71 | r063 | "Good idea to run permutation selection on a good model" | permutation | ✅ permutation cons (compute them for a model worth explaining) |
| A72 | r063 | `permutation_importance(forest, X_test, y_test, scoring='accuracy', n_repeats=50, random_state=0)` | permutation | ✅ code (`permutation_importance`, 50 repeats, accuracy) |
| A73 | r063 | mlxtend and scikit-learn give nearly identical importances: color intensity and proline on top, then flavanoids, alcohol, OD280, hue; the rest about 0 | permutation | ✅ code (same leaders; mlxtend's version described in permutation and sequential) |
| A74 | r064 | Exhaustive search over subsets: $\sum_k \binom{5}{k}$ for 5 features | sequential | ✅ sequential · 🛠 E686 |
| A75 | r064 | Sequential selection approximates exhaustive search | sequential | ✅ sequential |
| A76 | r064 | Family: SBS, SFS, SBFS (floating, extra forward step), SFFS (floating, extra backward step) | sequential | ✅ sequential |
| A77 | r064 | SBS steps 1–4 with 29 features (subsets of size 28; drop the feature missing from the best subset) | sequential | ✅ sequential · 🛠 E687 |
| A78 | r064 | Example scores 93%, 98%, 96%: keep subset 2 | sequential | ✅ sequential |
| A79 | r065 | SBS repeats until one feature is left ($n - 1$ iterations) or the desired size | sequential | ✅ sequential |
| A80 | r065 | SBS step 5: keep the best subset over all iterations; on a tie, the smallest | sequential | ✅ sequential |
| A81 | r065 | SFS adds one feature at a time: singles first, then pairs with the winner | sequential | ✅ sequential |
| A82 | r065 | Pudil et al. (1994) figure: forward, backward, generalized and optimal search on 20-D data; quality and time | sequential | ✅ sequential (collapsed box on the experiments; Pudil's figure not reproduced) |
| A83 | r065 | "Backward is pretty close to optimal" | sequential | 🛠 E689 (sequential) |
| A84 | r065 | "Forward not as good" | sequential | ✅ sequential |
| A85 | r065 | "[Backward is] low on computational cost too" | sequential, mistakes | 🛠 E688 (sequential, mistakes, Q9) |
| A86 | r065 | When to use: $m = 100$; want 5 → forward; want 95 → backward | sequential | ✅ sequential (forward or backward) |
| A87 | r066 | Code: wine 80/20 split, stratified; `StandardScaler`; KNN ($k = 5$) baseline | sequential, code | ✅ sequential (80/20 split; scaler inside the pipeline) |
| A88 | r066 | scikit-learn's `SequentialFeatureSelector`: a simpler interface; use it for a fixed number of features without floating variants | sequential, code | ✅ sequential (scikit-learn vs mlxtend, shortened after the test read) |
| A89 | r066 | `SFS(model, n_features_to_select=5, direction='forward', scoring='accuracy', n_jobs=-1, cv=5)`; `support_` | code | ✅ sequential, code (from-scratch version gives the same five) |
| A90 | s043 | Data-validation tools: Great Expectations, Deepchecks, Evidently, whylogs, Deequ | → monitoring-mlops | 🔀 → monitoring-mlops (data-validation tools; primary home of s043) |
| A91 | s043 | Preprocessing turns validated data into model inputs: cleaning (missing values, outliers, imputation), normalization/scaling, encoding, aggregation of event streams | fit-on-train, creating | ✅ fit-on-train, creating (aggregating event streams) |
| A92 | s043 | PySpark for batch features, Flink for online features | → feature-stores-serving | 🔀 → feature-stores-serving (batch vs streaming feature computation) |
| A93 | s043 | Feature engineering: like preprocessing, but more nuanced | short | ✅ short, intuition |
| A94 | s043 | Missing values: drop the row; mean or median; most frequent for categories; random sampling; model-based | missing | ✅ missing · 🛠 E822 |
| A95 | s044 | Outliers: cap at a percentile; binning; log transform (also reduces skew) | transforms | ✅ transforms (winsorizing, binning, log) |
| A96 | s044 | Scaling: min-max; z-score standardization | scaling | ✅ scaling (table of four scalers) |
| A97 | s044 | Interaction features: combine two or more features arithmetically | creating | ✅ creating (XOR demo) |
| A98 | s044 | Polynomial features ($x^2$, $x^3$) add non-linearity | creating | ✅ creating (count formula, asserted) |
| A99 | s044 | Training runs should log metadata (data version, hyperparameters, metrics); MLflow, Weights & Biases | → monitoring-mlops | 🔀 → monitoring-mlops (experiment tracking) |
| A100 | s044 | Model evaluation: CV techniques | leakage (time splits) | 🛠 E824 (leakage: time splits); rest 🔀 → monitoring-mlops |
| A101 | s044 | Deployment: serialization; online serving (REST, gRPC, SageMaker); CI/CD; batch scoring; edge (TFLite, quantization) | → monitoring-mlops, efficient-inference | 🔀 → monitoring-mlops, efficient-inference (deployment; E823) |

## Must add (not in the notes)

- [x] Encoding categorical features: one-hot, ordinal, target encoding with cross-fitting, hashing, high cardinality (categorical, high-cardinality)
- [x] Scaling and transforms where they matter (scaling, transforms)
- [x] Leakage: target, temporal, group and preprocessing (leakage), linking `@sec-model-evaluation` for leakage inside CV
- [x] Permutation importance on held-out data instead of MDI (embedded, permutation), requested by `@sec-decision-trees`, `@sec-ensembles`
- [x] Feature selection that removes noise inputs (intuition figure, selection), requested by `@sec-generalization`
