# Coverage: Metrics & imbalanced data (`metrics-imbalance`)

Every item from the notes must end up resolved: ✅ included (§) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id). See CLAUDE.md, steps 2 and 7.

## Errata to resolve

- [x] **E654** (fixed: multiclass (balanced accuracy is the macro recall, 0.908; APC is mlxtend's `average`), mistakes) `r050` ⚠️ [high] "this method [mlxtend `method='average'`] will automatically calculate balanced accuracy" and "In sklearn → `balanced_accuracy_score`" → the slide's APC ACC (mean of the one-vs-rest binary accuracies, 85.93 %) is **not** scikit-learn's balanced accuracy. `balanced_accuracy_score` is the macro-averaged **recall**: $(3/3 + 50/69 + 18/18)/3 \approx 0.908$ for this matrix. The confusion comes from the names: the slide title "Balanced Accuracy / Average Per-Class Accuracy" and mlxtend's docs ("'average' … average per-class (balanced) accuracy") both call APC "balanced", but mlxtend has a separate `method='balanced'` for the scikit-learn-style value.
- [x] **E655** (fixed: multiclass (APC = 1 - (2/K)(1 - accuracy), derived and asserted), mistakes) `r050` ⚠️ [high] "each having equal impact … results will not be skewed as in normal accuracy" → false for APC. Each misclassified sample is one FN (for its true class) and one FP (for its predicted class), so $\sum_k \text{acc}_k = K - 2(1-\text{ACC})$, i.e. $\text{APC} = 1 - \tfrac{2}{K}(1-\text{ACC}) = 1 - \tfrac{2}{3}\cdot\tfrac{19}{90} \approx 0.859$. That is just a rescaling of plain accuracy, so it ignores minority classes just as much. Only balanced accuracy (macro recall) weights classes equally. Also, the comparison is one-vs-rest, not "pairwise" (which usually means one-vs-one).
- [x] **E656** (fixed: rates (table with denominators, row-vs-column rule), mistakes) `r051` ⚠️ [high] The denominators are wrong: $\text{TPR} = \frac{TP}{TP+FN}$ (all actual positives) and $\text{FPR} = \frac{FP}{FP+TN}$ (all actual negatives). $TP+FP$ is the number of *predicted* positives, which is precision's denominator, and $TN+FN$ is the number of predicted negatives. The words "total positives / total negatives" are right; the brackets are not.
- [x] **E657** (fixed: ROC (true, and why it misleads: model B, the 1/49 point), PR (ten copies, binormal figure), mistakes, Q5) `r051` ⚠️ [medium] "Unaffected by imbalanced data (cool with it)": ROC/AUC doesn't change with the class ratio because TPR and FPR are each computed within one true class. That is also why it can look good when positives are rare: a small FPR can still mean FP ≫ TP, i.e. poor precision. Under heavy imbalance, use the PR curve or average precision.
- [x] **E658** (fixed: ROC (ranking probability, pair count, Mann-Whitney, ties, AUC < 0.5), interview tip, Q3) `r051` 🕳️ What AUC means: the probability that a randomly chosen positive gets a higher score than a randomly chosen negative (Mann–Whitney U). It depends only on the ranking, not on any threshold. AUC < 0.5 means worse than random, i.e. the scores are inverted.
- [x] **E659** (fixed: code (k-NN 5 vs 50 neighbors: the gap closes with a simpler model; training ROC of k-NN is optimistic), mistakes) `r052` ⚠️ [medium] "A lot of overfitting. Use better complex model." If this means a *more* complex model, it is backwards. A train/test gap (AUC 0.86 vs 0.70) means high variance, so the fix is a simpler or more regularised model (for KNN, a larger k), more data, or better features. Also, a KNN's ROC on its own training set is optimistic, because each training point is among its own nearest neighbours.
- [x] **E660** (fixed: multiclass (balanced accuracy = macro recall; macro precision is a third number), mistakes) `r052` ⚠️ [medium] "Same as balanced accuracy calc." (on $PRE_{macro}$): only the averaging scheme (an unweighted mean over classes) is the same. Balanced accuracy is the macro average of **recall**, not of precision, and the APC on r050 is neither.
- [x] **E661** (fixed: multiclass (which average to use), mistakes) `r052` ⚠️ [medium] Slide wording: "macro-averaging weights all classes equally … with regard to the most frequent class labels" is muddled. Macro gives every class the same weight whatever its size, so rare classes count as much as frequent ones. It is *micro* averaging that the most frequent classes dominate.
- [x] **E662** (fixed: multiclass (micro = accuracy, with the reason), Q4, code (classification_report's accuracy line)) `r052` 🕳️ For single-label multiclass, micro-precision = micro-recall = micro-F1 = accuracy, because every FP for one class is an FN for another. This is a common interview check.
- [x] **E663** (fixed: code (the listing keeps two weak feature columns and says so)) `r052` ❓ The code comment "smaller training set" is misleading: `X_train[:, [4, 14]]` keeps 2 feature *columns*, i.e. fewer features, not fewer samples.
- [x] **E664** (fixed: multiclass (weighted 0.86 vs macro 0.70; macro when rare classes matter), mistakes) `r053` ⚠️ [medium] The table's "Use Case" column is misleading. Micro (= accuracy for single-label multiclass) and weighted averages are both dominated by the large classes, so they hide a weak minority class. When rare classes matter in imbalanced data, macro averaging (or a per-class report) is the right choice. On balanced data the three averages nearly coincide, so "Macro → balanced data" has it backwards. The worked example shows this: weighted = 0.86, but macro = (0.9 + 0.5)/2 = 0.70 exposes the poor class-B precision.
- [x] **E771** (fixed: resampling (ENN kind_sel all/mode, NearMiss versions 1-3, noise sensitivity)) `s022` ❓ ENN: in imbalanced-learn's `EditedNearestNeighbours` the default `kind_sel='all'` removes a sample if *any* of its k = 3 neighbours has a different class; "most of its neighbours" is the `kind_sel='mode'` variant. NearMiss has three versions: NM-1 keeps the majority samples closest on average to their k nearest minority samples, NM-2 uses the k farthest minority samples, and NM-3 keeps the M nearest majority samples for each minority sample. The note describes NM-1. NearMiss is also sensitive to noise and outliers.
- [x] **E772** (fixed: resampling (cluster centers are synthetic; voting="hard" keeps real examples)) `s022` ❓ Cluster Centroids puts *synthetic* points (k-means centroids, with k = target majority count) in place of the real majority samples. That is fine for some models but distorts the majority density.
- [x] **E773** (fixed: resampling (SMOTETomek removes both members of each link), mistakes) `s023` ⚠️ [medium] "use Tomek links to remove the oversampled data from minority class" → a Tomek link is a pair of mutual nearest neighbours from *opposite* classes. In SMOTE-Tomek (Batista et al., 2004; imblearn `SMOTETomek`) the cleaning step removes **both** members of each link, majority and (often synthetic) minority alike, to clear the overlap zone. Plain Tomek-link undersampling removes only the majority member. The page's own figure shows both points of each pair removed.
- [x] **E774** (fixed: resampling (formula, k = 5, numeric features, SMOTE-NC/SMOTEN, Borderline danger/noise/safe rule)) `s023` ❓ SMOTE mechanics, for the book: pick a minority sample $x_i$ and one of its k (default 5) nearest *minority* neighbours $x_{nn}$, then create $x_{new} = x_i + \lambda(x_{nn} - x_i)$ with $\lambda \sim U(0,1)$. It works in feature space, so it needs numeric features (SMOTE-NC for categorical ones). Borderline-SMOTE (Han et al., 2005) uses only "danger" minority points (more than half, but not all, of their m neighbours are majority). Points whose neighbours are all majority are treated as noise and skipped, which partly addresses the noise caveat above.
- [x] **E775** (fixed: weights (`is_unbalance` is LightGBM only and exclusive with `scale_pos_weight`; XGBoost's suggested value)) `s024` ⚠️ [medium] "is_unbalance = True in XGBoost/LightGBM" → `is_unbalance` is a **LightGBM-only** parameter, and it is mutually exclusive with `scale_pos_weight`. XGBoost has only `scale_pos_weight` (default 1). Its docs suggest `sum(negative instances) / sum(positive instances)`, which equals majority/minority only when the positive class is the minority.
- [x] **E776** (fixed: resampling (ADASYN weights by the share of majority neighbors; amplifies outliers; figure)) `s024` ⚠️ [medium] ADASYN "oversamples from low-density regions" → ADASYN (He et al., 2008) gives each minority point a weight $r_i = \Delta_i / K$, the share of *majority* points among its K nearest neighbours, and generates synthetic samples in proportion to it. The criterion is local difficulty (majority-dominated neighbourhoods near the boundary), not low density as such. It does amplify outliers ("may overshoot outliers"), since an isolated minority point surrounded by majority gets the highest weight.
- [x] **E777** (fixed: resampling (GANs for images and tables, CTGAN; text via paraphrasing; augmentation first)) `s024` ❓ "GANs useful for images, text & audio" → GANs are hard to train on discrete text (non-differentiable token sampling). Text augmentation usually uses back-translation or LLM generation. Tabular data has CTGAN, and diffusion models are now common for images.
- [x] **E778** (fixed: resampling (EasyEnsemble is a bagging of AdaBoosts; balanced random forest; RUSBoost)) `s024` ❓ EasyEnsemble (Liu, Wu & Zhou, 2009) = an ensemble of **AdaBoost** learners, each trained on a different random balanced undersample of the majority class. "Balanced AdaBoost" undersells the bagging-of-boosters structure. Balanced Random Forest (Chen, Liaw & Breiman, 2004) undersamples the majority class in each tree's bootstrap sample. RUSBoost is the boosting counterpart.
- [x] **E779** (fixed: what-breaks (order of remedies), resampling (training folds only, SMOTE-before-CV demo), weights (probability correction), practical (does rebalancing help?), focal loss, mistakes, Q7, Q9, Q11) `s024` 🕳️ Section-level points interviewers expect. Resample **only the training data**, inside each CV fold, never the validation/test sets. Judge results with PR-AUC, F1 or recall at fixed precision, not accuracy. Resampling and class weights distort predicted probabilities, so recalibrate (or apply a prior correction) when probabilities matter. A strong simple baseline is class weights + decision-threshold tuning. Focal loss is the usual deep-learning alternative to weighted cross-entropy.

## Outline (step 3)

Three levels of evaluation organize the chapter: decisions at one threshold (confusion matrix and the rates built from it), rankings across all thresholds (ROC and PR curves), and the probabilities themselves (calibration). The imbalance remedies come after, because each of them is easiest to explain as "what it does to the threshold and the probabilities".

| Section | Content |
|---|---|
| header | why interviewers ask, objectives, prerequisites (`model-evaluation`, `prob-bayes`, `linear-models`) |
| `short` | the 60-second answer: three levels of evaluation; accuracy misleads; fix the metric and threshold before resampling |
| `intuition` | 1,000 transactions, 20 frauds: the do-nothing model's 98% vs a useful model's 97.2%; scores and a sliding threshold (figure: the two score distributions, redrawn from r051's sketch, at true scale) |
| `how` › confusion matrix | TP/FP/FN/TN, conventions, accuracy, the majority baseline, type I/II errors |
| `how` › precision, recall and relatives | recall/TPR, precision, specificity, FPR, FNR, NPV; rows vs columns (E656); precision vs prevalence in odds form (likelihood ratio) |
| `how` › one number | F1 (harmonic mean, count form), F-beta, balanced accuracy (= mean recall), MCC; kappa in a box |
| `how` › more than two classes | r050 matrix (credit Raschka): one-vs-rest counts, per-class P/R, macro/micro/weighted (r052, r053), micro = accuracy (E662), APC vs balanced accuracy (E654, E655), macro-F1 two definitions, multiclass AUC (OvR/OvO), multilabel |
| `how` › ROC and AUC | threshold sweep, ten scored transactions, perfect/random curves, AUC = ranking probability (E658), ties, invariance to class ratio and why that misleads (E657), partial AUC, train vs test ROC (r052, E659) |
| `how` › PR curves | PR curve, prevalence baseline, average precision (step sum, not trapezoids), ROC vs PR as prevalence falls (binormal figure), when to use which (McDermott et al. nuance) |
| `how` › choosing the threshold | costs (t* = C_FP / (C_FP + C_FN)), constraints, max F1 / Youden; tune on validation data; F1-optimal threshold = F1*/2 (derivation box) |
| `how` › calibration | reliability diagrams, ECE, Brier (keeps ch15's definition) and log loss as proper scoring rules, base-rate reference and skill score, Murphy decomposition (box); why models miscalibrate; Platt, isotonic, temperature; calibrate on held-out data; calibrating trees (keep leaves bigger, then calibrate) |
| `how` › what imbalance breaks | metric and threshold, few minority examples, overlap, training dynamics; the playbook |
| `how` › class weights | weighted loss, `class_weight="balanced"` formula, sample weights = duplicated rows, XGBoost/LightGBM knobs (E775), weighted CE and focal loss; weights shift the odds: correction formula; balanced weights = threshold at the base rate |
| `how` › resampling | s022 tree; undersampling (random, Tomek, ENN, NearMiss, Cluster Centroids: E771, E772); oversampling (random, SMOTE, Borderline-SMOTE, ADASYN, generative models: E774, E776, E777); combinations (SMOTE-Tomek, SMOTE-ENN: E773); balanced ensembles (E778); imbalanced-learn API; resample training folds only (E779) |
| `example` | three interview calculations by hand: screening-test PPV; AUC from a score list; cost threshold and expected cost; checked in code |
| `code` | from scratch: metrics from counts, ROC/AUC with ties, rank AUC, AP, SMOTE, Platt scaling; scikit-learn: reports, threshold tuning with a cost scorer, calibration with `FrozenEstimator`, class weights and the probability correction, PyTorch weighted losses and focal loss; the SMOTE-before-CV leak |
| `practical` | does rebalancing help? (demo with logistic regression and boosting, plus the literature); which metric when; reporting with uncertainty (Hanley–McNeil, bootstrap); production (prevalence shift, recalibration, alert budgets) |
| `compare` | metrics table; remedies table |
| `questions` | 12 graded questions |
| `mistakes` | errors from the notes worth teaching |
| `cheatsheet`, `reading` | |

## Atoms from the notes (step 2)

Status after drafting (step 7): ✅ included (section) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id).

| # | Page | Atom | Section | Status |
|---|---|---|---|---|
| A01 | r050 | Balanced accuracy is a metric for class-imbalanced data | how › one number, multiclass | ✅ how › one number (balanced accuracy), multiclass |
| A02 | r050 | One-vs-rest binary confusion matrices for each class of a 3-class problem; correct = TP + TN (83 for class 0) | how › multiclass | ✅ how › multiclass (one class against the rest; 83/90 for class 0) |
| A03 | r050 | 3-class confusion matrix [[3, 0, 0], [7, 50, 12], [0, 0, 18]] (class sizes 3, 69, 18) | how › multiclass | ✅ how › multiclass (table, credited to Raschka), code (classification_report) |
| A04 | r050 | Average per-class accuracy APC = (83/90 + 71/90 + 78/90)/3 ≈ 0.86 | how › multiclass | ✅ how › multiclass (box: average per-class accuracy; 0.859, asserted equal to mlxtend's 85.93%) · 🛠 E655 |
| A05 | r050 | Standard accuracy = (3 + 50 + 18)/90 ≈ 0.79 | how › multiclass | ✅ how › multiclass (71/90 = 0.789) |
| A06 | r050 | If the small class's 3 correct became 0, accuracy would barely change | how › multiclass | ✅ how › multiclass (all three wrong: 68/90 = 0.756) |
| A07 | r050 | Claim: balanced accuracy compares each label with the rest ("pairwise"), each class has equal impact, so it isn't skewed like accuracy | how › multiclass, mistakes | 🛠 E655 how › multiclass (box: APC is a rescaled accuracy; one-vs-rest, not pairwise), mistakes |
| A08 | r050 | mlxtend `accuracy_score(method="binary", pos_label=k)` and `method="average"`; outputs 78.89%, 92.22%, 78.89%, 86.67%, 85.93% | how › multiclass, code | ✅ how › multiclass (mlxtend's `average` and `balanced` methods named; the slide's numbers asserted); own scikit-learn code instead of the slide's |
| A09 | r050 | Claim: `method="average"` computes balanced accuracy | how › multiclass, mistakes | 🛠 E654 how › multiclass, mistakes |
| A10 | r050 | scikit-learn: `balanced_accuracy_score(y_true, y_pred)` | how › multiclass, code | ✅ how › one number, multiclass, code |
| A11 | r051 | ROC curve shows the trade-off between TPR and FPR | how › ROC | ✅ how › ROC |
| A12 | r051 | The ROC curve is traced by varying the decision threshold | how › ROC | ✅ how › ROC (threshold sweep on ten transactions) |
| A13 | r051 | Sketch: two overlapping class densities over the score, threshold at 0.5; TN, TP, FN, FP regions | intuition (figure) | ✅ intuition (fig-metrics-imbalance-scores, redrawn, plus a true-scale panel) |
| A14 | r051 | Moving the threshold up increases FN; moving it down increases FP | intuition, how › threshold | ✅ intuition (figure annotation and text), how › choosing |
| A15 | r051 | Pick the threshold by whether TPR or FPR matters more | how › threshold | ✅ how › choosing (costs, constraints, metrics) |
| A16 | r051 | ROC plot: staircase curve (AUC = 0.80), random-guessing diagonal, perfect classifier along the left and top edges | how › ROC (figure) | ✅ how › ROC (fig-metrics-imbalance-toy-curves on our own data; random and perfect curves) |
| A17 | r051 | AUC = 1 for a perfect classifier, 0.5 for random guessing | how › ROC | ✅ how › ROC |
| A18 | r051 | TPR = TP / total positives, FPR = FP / total negatives (with wrong denominators) | how › rates, mistakes | 🛠 E656 how › rates, mistakes |
| A19 | r051 | Claim: ROC is unaffected by imbalanced data | how › ROC, how › PR, mistakes | 🛠 E657 how › ROC, PR, mistakes, Q5 |
| A20 | r052 | ROC in code: k-NN pipeline with `StandardScaler`, `roc_curve(y, proba[:, 1], pos_label=1)`, `auc(fpr, tpr)`, `plt.step` | how › ROC, code | ✅ code › with scikit-learn (own listing: two features of the breast cancer data, k-NN, `roc_curve`, `auc`) |
| A21 | r052 | Two feature columns kept, commented "smaller training set" | how › ROC | 🛠 E663 code ("two weak features") |
| A22 | r052 | Training ROC (AUC 0.86) above test ROC (0.70); random and perfect reference lines | how › ROC | ✅ code (fig-metrics-imbalance-knn-roc; AUCs printed from the run) |
| A23 | r052 | Claim: the gap means overfitting, so "use better complex model" | how › ROC, mistakes | 🛠 E659 code, mistakes |
| A24 | r052 | Precision = TP/(TP + FP); recall = TP/(TP + FN) | how › rates | ✅ how › rates |
| A25 | r052 | Micro precision = (TP_1 + … + TP_c)/(TP_1 + … + TP_c + FP_1 + … + FP_c) | how › multiclass | ✅ how › multiclass |
| A26 | r052 | Macro precision = (PRE_1 + … + PRE_c)/c | how › multiclass | ✅ how › multiclass |
| A27 | r052 | TP_1 … TP_c are the one-vs-all true positives | how › multiclass | ✅ how › multiclass |
| A28 | r052 | Slide: micro weights every instance equally; macro weights all classes equally "with regard to the most frequent class labels" | how › multiclass, mistakes | 🛠 E661 how › multiclass, mistakes |
| A29 | r052 | Claim: macro precision is "the same as balanced accuracy" | how › multiclass, mistakes | 🛠 E660 how › multiclass, mistakes |
| A30 | r052 | Use micro to weight every example equally, macro to weight every class equally whatever its size | how › multiclass | ✅ how › multiclass |
| A31 | r052 | `precision_score(y_true, y_pred, *, labels, pos_label=1, average="binary", sample_weight, zero_division="warn")`; average options None, binary, micro, macro, weighted, samples | how › multiclass, code | ✅ how › multiclass (`average` options, `zero_division`) |
| A32 | r052 | Multiclass targets need `average=` set, or the default `"binary"` raises an error | how › multiclass, code | ✅ how › multiclass (asserted: the default raises an error) |
| A33 | r053 | Weighted precision: class A (90 examples) 0.9, class B (10) 0.5 → 0.86 | how › multiclass | ✅ how › multiclass (with macro 0.70) · 🛠 E664 |
| A34 | r053 | Comparison table of micro / macro / weighted: formula, class importance, use case | how › multiclass, mistakes | 🛠 E664 how › multiclass (which average), mistakes |
| A35 | s022 | Four families of remedies: undersampling, oversampling, a combination, ensemble methods | how › resampling | ✅ how › resampling (the four families) |
| A36 | s022 | Random undersampling: may lose useful data; a good baseline | how › resampling | ✅ how › resampling; practical (undersampling costs average precision) |
| A37 | s022 | Cluster Centroids: replace clusters of majority points with their k-means centroids | how › resampling | ✅ how › resampling (box: three more undersampling methods) · 🛠 E772 |
| A38 | s022 | Edited Nearest Neighbours: remove majority samples whose neighbors are mostly another class | how › resampling | ✅ how › resampling (box: three more undersampling methods) · 🛠 E771 |
| A39 | s022 | NearMiss: keep the majority samples closest to the minority class, drop those in dense majority regions; expensive; loses data | how › resampling | ✅ how › resampling (box: three more undersampling methods) · 🛠 E771 |
| A40 | s023 | Random oversampling duplicates minority samples; overfits; rarely helpful | how › resampling | ✅ how › resampling (equals a class weight in the loss; deep trees memorize copies) |
| A41 | s023 | SMOTE: synthetic minority points by linear interpolation between minority neighbors (before/after scatter plots) | how › resampling (figure), code | ✅ how › resampling (formula, from-scratch listing, fig-metrics-imbalance-smote on our own data) · 🛠 E774 |
| A42 | s023 | SMOTE overfits less than duplicating | how › resampling | ✅ how › resampling |
| A43 | s023 | SMOTE creates between-class noise where the classes overlap | how › resampling | ✅ how › resampling (figure, middle panel) |
| A44 | s023 | Borderline-SMOTE: only generates near the boundary; amplifies noise if those points are noisy | how › resampling | ✅ how › resampling · 🛠 E774 |
| A45 | s023 | SMOTE-Tomek: SMOTE, then remove Tomek links (figure of removed pairs) | how › resampling | 🛠 E773 how › resampling (figure, left panel: Tomek links), mistakes |
| A46 | s024 | ADASYN: oversample "low-density" regions, the hard-to-learn minority areas; may amplify outliers | how › resampling | 🛠 E776 how › resampling (figure, right panel) |
| A47 | s024 | Train a GAN on the minority class to generate data; "useful for images, text and audio" | how › resampling | 🛠 E777 how › resampling |
| A48 | s024 | Cost-sensitive learning: penalize minority-class mistakes more in the loss | how › weights | ✅ how › weights |
| A49 | s024 | XGBoost `scale_pos_weight`, typically #majority / #minority | how › weights | ✅ how › weights · 🛠 E775 |
| A50 | s024 | `is_unbalance = True` "in XGBoost/LightGBM" uses that ratio | how › weights, mistakes | 🛠 E775 how › weights |
| A51 | s024 | Weighted cross-entropy does the same for CNN-like models | how › weights, code | ✅ how › weights, code (PyTorch `BCEWithLogitsLoss(pos_weight=...)`) |
| A52 | s024 | Balanced learners: trees grown on random undersamples; EasyEnsemble ("balanced AdaBoost"); Balanced Random Forest | how › resampling | 🛠 E778 how › resampling |

## Must add (not in the notes)

- [x] confusion matrix, accuracy and its baseline
- [x] precision, recall, specificity, NPV; precision vs prevalence
- [x] F1, F-beta, MCC (kappa in a box)
- [x] PR curves, average precision, ROC vs PR under imbalance
- [x] threshold choice from costs, constraints and metrics; tuning on validation data
- [x] calibration: reliability diagrams, Brier score (same definition as `ensembles`), log loss, Platt scaling, isotonic regression, temperature scaling
- [x] calibrating tree probabilities (promised by `decision-trees`)
- [x] `class_weight="balanced"` and sample weights (promised by `decision-trees`)
- [x] resampling on training folds only (promised by `model-evaluation`)
- [x] uncertainty of AUC and F1 (bootstrap in `model-evaluation`)

## Added after the author's review (28 Oct 2026)

Not in the notes; requested by the author when approving the chapter.

- [x] Regression metrics (§ regression, `sec-metrics-imbalance-regression`): MAE, MSE and RMSE (units, reaction to outliers, RMSE ≥ MAE), which loss fits which metric (mean for squared error, median for absolute error, with a fitted demo and a figure), $R^2$ (the four students of `linear-models`: 0.98) and adjusted $R^2$ (0.97, tied to that chapter's $n - d - 1$ divisor), MAPE and its pitfalls (zeros, no true zero, rewards predicting low), RMSLE, median absolute error, and a table of when to report each. R² and the least-squares facts link to `@sec-linear-models` rather than re-deriving them.
- [x] The pinball (quantile) loss for lopsided costs, added after the technical review of the additions: $\tau = c_{\text{late}}/(c_{\text{late}} + c_{\text{early}})$, the nudge argument, quantile regression in scikit-learn, and a third delivery model trained for the 0.8 quantile (§ regression, table, cheat sheet, Q9).
- [x] Calibration-in-the-large (and the calibration intercept) and the calibration slope (Going-deeper box in § calibration): computed on held-out data, weak calibration, what Platt and temperature scaling can fix. The slope of class-weighted probabilities, and why misspecification changes it, in § weights.
- [x] Interview layer: Q8's follow-up now carries the SMOTE-before-CV scenario (formerly Q9), and Q9 is a new regression-metrics question (MAE vs RMSE vs $R^2$, negative test $R^2$). New Common mistake: comparing $R^2$ across datasets. Cheat sheet: three regression rows.
