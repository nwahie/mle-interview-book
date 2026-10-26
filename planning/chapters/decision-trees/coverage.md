# Coverage: Decision trees (`decision-trees`)

Every item from the notes must end up resolved: ✅ included (§) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id). See CLAUDE.md, steps 2 and 7.

## Errata to resolve

- [x] **E538** (fixed: growing (point 2), mistakes) `r002` ⚠️ [medium] "Pure – if all leaf nodes are of same class" → purity is a property of one node: a node is pure when all training examples *in that node* have the same label; recursion stops on that branch only.
- [x] **E539** (fixed: intuition (node anatomy), mistakes) `r002` ⚠️ [medium] "Sulfur ≤ 0.5 → if ≤ 0.5 then class 0 else class 1" → the test only routes examples (True → left child, False → right child); classes are assigned at the leaves by majority vote. It happens to match a depth-1 stump here (left subtree mostly non-active, right mostly active), but that is not what a split node means.
- [x] **E540** (fixed: growing: general pseudocode) `r002` ❓ The slide pseudocode is the simplified version for binary features and binary labels ("return Tree" = return a leaf labelled with the class). Real CART searches thresholds on continuous features and also stops on max depth, min samples, or no gain. Say so if it goes in the book.
- [x] **E541** (fixed: cost: per-level derivation + shortcut remark) `r003` ⚠️ [medium] The boxed $O(m\,n\log n)$ is the standard answer for a *balanced* tree, but the argument is muddled. Each internal node only scans its own subset, not all $n$ examples, and the subsets on one tree level add up to $n$. With features presorted once, one level costs $O(m n)$, and a balanced tree has about $\log_2 n$ levels, so the total is $O(m n \log n)$. It is the depth, not "sorting only once", that gives the $\log n$ factor. Re-sorting at every node gives $O(m n \log^2 n)$. The "$n \cdot (m n \log n)$" step is only a loose upper bound (the scikit-learn docs quote the same loose bound). Worst case (degenerate tree, depth ≈ n) is $O(m n^2)$.
- [x] **E542** (fixed: cost: n leaves, n − 1 internal, 2n − 1 total) `r003` ⚠️ [medium] Slide annotation "num. nodes: $2^{\log_2 n}$ = n" → that is the number of *leaves* of a perfectly balanced tree. Total nodes = $2n - 1$ (as the page text says).
- [x] **E543** (fixed: impurity: self-information of an outcome with probability p) `r004` ⚠️ [medium] "number of bits required to encode an event with prob $1/p$" → an event with probability $p$ needs $\log_2(1/p) = -\log_2 p$ bits. That is the self-information. Entropy is the *expected* number of bits over all outcomes (defined on r005).
- [x] **E544** (fixed: correct entries in references.bib) `r004` ⚠️ [medium] Slide citations: Quinlan's book is *C4.5: Programs for Machine Learning*, Morgan Kaufmann (1993), not "Programming for machine learning … Kauffmann". CART is Breiman, Friedman, Olshen & Stone (1984).
- [x] **E545** (fixed: algorithms table + data preparation) `r004` ❓ C4.5's missing-value handling is more than "ignores them": gain is computed on known values, scaled by the known fraction, and cases with missing values are sent fractionally down all branches. Check before stating it in the book.
- [x] **E546** (fixed: impurity: cross-entropy callout) `r005` 🕳️ Link entropy and cross-entropy explicitly: $H(y,\hat p) = H(y) + D_{\mathrm{KL}}(y \,\|\, \hat p)$. With a one-hot $y$, $H(y) = 0$, so minimising cross-entropy is minimising KL. "Lesser entropy" here really means lower cross-entropy loss. (Also: trees usually use $\log_2$, i.e. bits; the left example is $H \approx 0.918$ bits.)
- [x] **E547** (fixed: example: 5-row table, Rain 2/2) `r006` ⚠️ [medium] Rain branch written "$1\cdot\log 3/3$" → the table has 2 Rain rows (both Yes), so it is $2/2$ with weight $2/5$. The result is unchanged (entropy 0).
- [x] **E548** (fixed: impurity: Gini impurity, p_k notation, interpretation) `r006` ⚠️ [medium] "Gini Entropy" → *Gini impurity*. It is not an entropy: it is the probability of mislabelling a random example from the node if you label it at random by the node's class proportions. Write $p(i \mid t)$ (proportion of class $i$ at node $t$), not $P(i \mid x_j)$.
- [x] **E549** (fixed: gain ratio section + Day example) `r006` 🕳️ Information gain favours many-valued features: an ID-like feature gets maximal gain, as Outlook does here. C4.5's gain ratio (r004) corrects for this. Interviewers ask about it.
- [x] **E550** (fixed: gain: concavity argument + figure, mistakes) `r007` ⚠️ [high] "misclassification error is not a concave fn" → it *is* concave ($\min(p, 1-p)$ is the minimum of two linear functions), but only piecewise linear, i.e. not *strictly* concave. On each side of 0.5 it is linear. So when both children keep the parent's majority class, the weighted child error equals the parent error and the gain is exactly 0 (here $1/3 = \tfrac{70}{120}\cdot0.4 + \tfrac{50}{120}\cdot0.24$). Entropy and Gini are strictly concave, so the same split scores > 0 (IG ≈ 0.020). The kink at 0.5 is not the reason. The lesson: an error-based criterion stops at a split whose children could be split perfectly one level down.
- [x] **E551** (fixed: gain: table separates entropy gain from error gain) `r007` ⚠️ [medium] "Since IG = 0 …" under the error slide → that zero is the *misclassification-error* reduction, not information gain. IG for the same split is 0.02 (left slide).
- [x] **E552** (fixed: mistakes) `r008` ⚠️ [high] "even though the entropy is same as parent of the child, still IG > 0", illustrated with parent H = 0.5 and two 25-sample children with H = 0.5 → that gives $IG = 0.5 - \tfrac{25}{50}(0.5) - \tfrac{25}{50}(0.5) = 0$. Concavity only guarantees weighted child entropy ≤ parent entropy. Equality (IG = 0) holds exactly when the children have the parent's class proportions. *Strict* concavity gives IG > 0 whenever the children's proportions differ, as in the plotted 28/42 vs 12/38 split, even when misclassification error does not change (r007).
- [x] **E553** (fixed: gain ratio: equal branches, at-least-average rule) `r008` ❓ Gain ratio's main purpose is to correct IG's bias toward many-valued attributes. Splitting into fewer, larger groups does reduce overfitting, but say it that way. "Divided by 3.32" holds only for 10 *equal-sized* branches ($\log_2 10$). C4.5 also applies the ratio only to attributes with at least average gain, because it blows up as SplitInfo → 0.
- [x] **E554** (fixed: practical: scikit-learn parameters, no χ² rule) `r009` ⚠️ [medium] Bracket "present in scikit-learn lib" covers all four bullets → scikit-learn has `max_depth`, `min_samples_split` / `min_samples_leaf` (also `min_impurity_decrease`, `max_leaf_nodes`) and cost-complexity pruning (`ccp_alpha`), but no χ²-significance stopping rule.
- [x] **E555** (fixed: practical: cost-complexity under post-pruning, formula with leaves) `r009` ⚠️ [medium] The slide files cost-complexity pruning under *pre*-pruning → in CART and in scikit-learn (`ccp_alpha`, "minimal cost-complexity pruning") it is *post*-pruning: grow the full tree, prune the weakest links, choose α by cross-validation. The missing formula is $R_\alpha(T) = R(T) + \alpha\,|\tilde T|$, where CART counts leaves $|\tilde T|$ (the slide says "total number of nodes").
- [x] **E556** (fixed: practical: bottom-up pruning) `r009` ❓ "Go steps back removing nodes from leaf & go deeper" → pruning works *bottom-up*: collapse a subtree into a leaf if validation error does not increase, moving from the leaves toward the root.
- [x] **E557** (fixed: practical: majority-class rate at depth 0) `r009` 🕳️ The slide asks "Why (when) does the accuracy start at ~50%?" and the notes do not answer. A depth-0 tree predicts the majority class, so accuracy starts at the majority-class rate (≈ 50% for a balanced binary problem).
- [x] **E558** (fixed: regression: variance reduction defined, mistakes) `r010` ⚠️ [medium] "Variance reduction is nothing but MSE at a given node" → the node MSE around its own mean is the node's *impurity* (within-node variance). *Variance reduction* is the parent's MSE minus the size-weighted average of the children's MSEs, the regression analogue of information gain.
- [x] **E559** (fixed: practical taxonomy, mistakes) `r011` ⚠️ [medium] "No parameters like deep learning models, LR" → *nonparametric* does not mean "no parameters". A tree has parameters (split features, thresholds, leaf values), but how many is not fixed in advance; it grows with the data.
- [x] **E560** (fixed: code: export_text / plot_tree) `r011` ⚠️ [medium] Code: `graph.write_png('tree.pdf')` writes PNG bytes into a file named `.pdf` → use `write_png('tree.png')` or `write_pdf('tree.pdf')`.
- [x] **E561** (fixed: practical taxonomy: Hoeffding trees) `r011` ❓ "Have to train from start including all data" is true for standard CART. Incremental trees exist (Hoeffding tree / VFDT), which is probably what the lecturer's "Online decision [trees]" refers to.
- [x] **E562** (fixed: growing: NP-complete [@hyafil1976optimal], Q1) `r011` 🕳️ "Optimization method": CART is greedy and top-down (best split per node, never revisited); finding an optimal tree is NP-complete (Hyafil & Rivest 1976). This is a common interview question.

## Outline (step 3)

| Section | Content |
|---|---|
| header | why interviewers ask, objectives, prerequisites |
| `short` | the 60-second answer |
| `intuition` | 20 questions; boxes in feature space; reading a node; interpretability (drug-discovery example) |
| `how` › Growing a tree | greedy top-down recursion, pseudocode with stopping rules, NP-completeness |
| `how` › Where to cut a feature | thresholds at midpoints; boundary points (Fayyad); categorical splits |
| `how` › Measuring impurity | self-information → entropy, Gini, misclassification error, curves, cross-entropy link |
| `how` › Information gain, and why not error | IG formula; concavity argument; 40/80 example |
| `how` › Many-valued features and gain ratio | bias of IG; SplitInfo; ID-column example |
| `how` › ID3, C4.5 and CART | comparison table |
| `how` › Regression trees | MSE impurity, variance reduction, leaf mean, no extrapolation |
| `how` › How much it costs | training O(d n log n) derivation; prediction O(depth); node counts |
| `example` | Outlook table (IG, gain ratio vs ID column); 40/80 split under three criteria |
| `code` | from-scratch CART; scikit-learn on Iris (the notes' tree); regression tree |
| `practical` | overfitting vs depth; pre-/post-pruning; ccp_alpha; missing values; categorical; scaling; staircase; instability; ML categories; online trees |
| `compare` | tree vs logistic regression vs k-NN vs ensembles |
| `questions` | 10 graded questions |
| `mistakes` | errors from the notes worth teaching |
| `cheatsheet`, `reading` | |

## Atoms from the notes (step 2)

Status after drafting (step 7): ✅ included (section) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id).

| # | Page | Atom | Section | Status |
|---|---|---|---|---|
| A01 | r002 | Decision trees are highly interpretable / explainable ("interpretable ML") | intuition | ✅ intuition |
| A02 | r002 | Example tree from drug discovery: splits on chemical groups (sulfur, 12-hydroxy, sulfate ester, 3-keto) separate active from non-active molecules | intuition | ✅ intuition [@raschka2018automated] |
| A03 | r002 | Reading a scikit-learn node: test (feature ≤ threshold), impurity, samples, value (class counts), class (majority) | intuition | ✅ intuition (node anatomy list) |
| A04 | r002 | value = [23, 15] means 23 examples of class 0 and 15 of class 1 | intuition | ✅ intuition (shown on the Iris root, value = [35, 35, 35]) |
| A05 | r002 | A split's test routes examples left (True) / right (False) | intuition, mistakes | ✅ intuition, mistakes · 🛠 E539 |
| A06 | r002 | Trees are built by divide and conquer (recursion) | how › growing | ✅ how › growing |
| A07 | r002 | Pseudocode GenerateTree(D): leaf if all labels equal; else pick best feature, split into D0 / D1, recurse on each | how › growing | ✅ how › growing (generalized to thresholds + all stopping rules) · 🛠 E540 |
| A08 | r002 | Loop: split to max information gain → stop if children pure or no improvement → otherwise repeat | how › growing | ✅ how › growing |
| A09 | r002 | Best feature = the one with maximum information gain | how › growing | ✅ how › growing, how › gain |
| A10 | r002 | Split into two parts on a threshold (≤ 0.5 threshold = "pivot") | how › growing, how › where to cut | ✅ how › thresholds |
| A11 | r002 | Stop when a node is pure | how › growing | ✅ how › growing, mistakes · 🛠 E538 |
| A12 | r003 | Training cost of a balanced tree is O(m n log n) (book: O(d n log n)) | how › cost | ✅ how › cost (in book notation: O(d n log n)) |
| A13 | r003 | Sorting each feature costs O(n log n); m features → O(m n log n) | how › cost | ✅ how › cost |
| A14 | r003 | A perfect binary tree with n leaves has 2n − 1 nodes, n − 1 of them internal (split) nodes | how › cost | ✅ how › cost · 🛠 E542 |
| A15 | r003 | Author's derivation n·(m n log n) = m n² log n, "but sorting once" → m n log n | how › cost | 🛠 E541 how › cost (correct derivation + shortcut remark) |
| A16 | r003 | Optimal threshold lies on a boundary between adjacent (sorted) examples with different labels (Fayyad, 1992) | how › where to cut | ✅ how › thresholds [@fayyad1992handling] |
| A17 | r003 | Candidate thresholds sit between adjacent sorted values (petal-length number line) | how › where to cut | ✅ how › thresholds |
| A18 | r003 | Grow until nodes are pure, i.e. possibly until every example is its own leaf | how › growing | ✅ how › growing (point 3) |
| A19 | r004 | ID3 (Quinlan 1986): early; categorical features only; no pruning, overfits; short, wide multiway trees; maximizes IG | how › algorithms | ✅ how › algorithms (table) |
| A20 | r004 | C4.5 (Quinlan 1993): continuous + discrete features; continuous is expensive (all thresholds); handles missing values; post-pruning; gain ratio | how › algorithms | ✅ how › algorithms · 🛠 E545 |
| A21 | r004 | CART (Breiman et al. 1984): continuous + discrete; strictly binary splits (taller trees); binary trees can be better but larger and harder to read | how › algorithms | ✅ how › algorithms |
| A22 | r004 | A categorical feature with k values has 2^(k−1) − 1 binary partitions | how › where to cut | ✅ how › thresholds (+ the sorting shortcut) |
| A23 | r004 | CART uses variance reduction (MSE) for regression, Gini or twoing for classification, cost-complexity pruning | how › algorithms | ✅ how › algorithms, how › regression |
| A24 | r004 | Self-information −log₂ p measures how surprising an event is | how › impurity | ✅ how › impurity · 🛠 E543 |
| A25 | r005 | Entropy H(X) = E[−log P(X)] = −Σ P log P (expected self-information) | how › impurity | ✅ how › impurity (eq-decision-trees-entropy) |
| A26 | r005 | [1,1,1,1,0,0] → H < 1 (0.918); [1,1,1,0,0,0] → H = 1 (maximum for two classes) | how › impurity | ✅ how › impurity |
| A27 | r005 | Higher entropy = more mixed; good splits give low-entropy children | how › impurity | ✅ how › impurity |
| A28 | r005 | Cross-entropy H(y, p̂) = −Σ y log p̂ reduces to −log p̂(true class) for one-hot y | how › impurity | ✅ how › impurity (callout) · 🛠 E546 |
| A29 | r006 | GAIN(D, x_j) = H(D) − Σ_v (|D_v|/|D|) H(D_v); parent entropy minus weighted child entropy | how › gain | ✅ how › gain (eq-decision-trees-gain) |
| A30 | r006 | Worked example: 5-row Outlook/Play table, H(parent) = 0.97, Outlook gives pure children, IG = 0.97 | example | ✅ example (part 1, checked in code) · 🛠 E547 |
| A31 | r006 | Gini impurity 1 − Σ p_i²; uses class proportions; cheaper than entropy (no log) | how › impurity | ✅ how › impurity · 🛠 E548 |
| A32 | r006 | Gini or misclassification error can replace entropy | how › impurity | ✅ how › impurity |
| A33 | r007 | Misclassification error = 1 − max_i p_i | how › impurity | ✅ how › impurity |
| A34 | r007 | Plot of entropy, scaled entropy, Gini, error vs p; all 0 for pure nodes, peak at 0.5 | how › impurity (figure) | ✅ how › impurity (figure redrawn from code) |
| A35 | r007 | Gini and entropy behave almost the same | how › impurity | ✅ how › impurity |
| A36 | r007 | Misclassification error is not used to grow trees | how › gain | ✅ how › gain · 🛠 E550 |
| A37 | r007 | Parent [40, 80] → [28, 42] + [12, 38]: IG = 0.02 > 0 (split) but error reduction = 0 (no split); children could be split into pure leaves next | how › gain, example | ✅ how › gain (table), example (code) · 🛠 E551 |
| A38 | r008 | Concavity of entropy: weighted child average lies on the chord, below the parent → IG ≥ 0 (figure) | how › gain (figure) | ✅ how › gain (two-panel figure, redrawn) |
| A39 | r008 | Claim: children with the parent's entropy still give IG > 0 (50 → 25/25 example) | mistakes | 🛠 E552 mistakes |
| A40 | r008 | Gain ratio = Gain / SplitInfo; SplitInfo = entropy of the partition (of the feature, not the labels) | how › gain ratio | ✅ how › gain ratio |
| A41 | r008 | Gain ratio penalizes many-valued attributes (date column, row ID); 10 equal branches → divide by log₂10 = 3.32; 100 → 6.64 | how › gain ratio | ✅ how › gain ratio, example (Day column) · 🛠 E549, E553 |
| A42 | r008 | Gain ratio prefers fewer, larger groups, which also helps against overfitting | how › gain ratio | ✅ how › gain ratio (rephrased per E553) |
| A43 | r008 | Shortcoming: axis-parallel splits give a staircase on a diagonal boundary (x1 + x2 = 1); needs a deep tree, overfits | practical (figure) | ✅ practical › weaknesses (figure + feature fix) |
| A44 | r009 | Overfitting vs depth: training accuracy keeps rising, test accuracy rises then falls | practical (figure) | ✅ practical › overfitting (figure) |
| A45 | r009 | Q: why does accuracy start at ~50%? | practical | ✅ practical › overfitting · 🛠 E557 |
| A46 | r009 | Impurity criteria always encourage more splits | practical | ✅ practical › overfitting |
| A47 | r009 | Roles of train / validation / test; max depth is a hyperparameter tuned on validation data | practical | ✅ practical › overfitting (tune on validation/CV) |
| A48 | r009 | Pre-pruning: max depth; χ² significance; minimum samples per node; (slide also lists cost-complexity) | practical | ✅ practical › pre-pruning · 🛠 E554, E555 (cost-complexity moved to post-pruning) |
| A49 | r009 | These are hyperparameters, available in scikit-learn | practical | ✅ practical · 🛠 E554 |
| A50 | r009 | Post-pruning: grow the full tree, then remove nodes (C4.5); reduced-error pruning on a validation set (bad with little data); convert to rules then prune rules | practical | ✅ practical › post-pruning |
| A51 | r009 | Post-pruned validation accuracy stays near its peak as depth grows | practical | ✅ practical › post-pruning |
| A52 | r009 | Pruning can keep the depth but remove nodes at each level | practical | ✅ practical › post-pruning · 🛠 E556 |
| A53 | r010 | Regression trees use variance reduction; node MSE = within-node variance | how › regression | ✅ how › regression · 🛠 E558 |
| A54 | r010 | Leaf predicts the mean target of its examples; [1.1, 1.2, 3.1] → 1.8 | how › regression | ✅ how › regression (recast as house prices of 110, 120 and 310 thousand dollars → 180; checked in code) |
| A55 | r010 | Pros: easy to interpret and communicate; can represent any (complete) hypothesis space | compare, practical | ✅ intuition (interpretable), practical › overfitting (complete hypothesis space) |
| A56 | r010 | Cons: easy to overfit; elaborate pruning needed; expensive to fit a diagonal; regression outputs bounded by the training range | practical, how › regression | ✅ practical › overfitting/weaknesses, how › regression (bounded outputs, figure) |
| A57 | r011 | ML categories: supervised; classification and regression; optimization = greedy max IG; eager; batch (retrain from scratch); nonparametric; deterministic | practical | ✅ practical › taxonomy · 🛠 E559, E561, E562 |
| A58 | r011 | Code: Iris petal length/width, stratified 70/30 split → [35, 35, 35] / [15, 15, 15] | code | ✅ code |
| A59 | r011 | DecisionTreeClassifier(criterion='entropy', max_depth=2, random_state=1); decision-region plot | code | ✅ code (decision regions drawn with matplotlib, no mlxtend) |
| A60 | r011 | Export the tree with export_graphviz + pydotplus | code | 🛠 E560 code: export_text and plot_tree instead of export_graphviz + pydotplus |
| A61 | r011 | Fitted tree: root petal width ≤ 0.75 (entropy 1.585, 105 samples); pure Setosa leaf; petal length ≤ 4.75 → pure Versicolor (30) and [0, 5, 35] (entropy 0.544) | code | ✅ code, intuition (figure; asserted in code) |
| A62 | r011 | A tie in class counts goes to the first class | code | ✅ intuition, code (+ scikit-learn's random feature order on ties) |

## Must add (not in the notes)

- [x] Missing values in scikit-learn (native NaN support, checked on 1.9.1) and the C4.5 approach
- [x] Categorical features in scikit-learn need encoding (no categorical option on 1.9.1)
- [x] Cost-complexity pruning formula and `ccp_alpha` chosen by cross-validation
- [x] Prediction cost O(depth)
- [x] Instability / high variance → forward reference to ensembles; impurity-based feature importance bias → forward reference to features chapter
- [x] scikit-learn's random feature permutation at each split (set `random_state`)
