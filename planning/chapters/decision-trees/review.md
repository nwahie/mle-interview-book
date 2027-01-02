# Review log: Decision trees (`decision-trees`)

## Self-review (step 8)

- The render runs every code cell. Hidden assertions check each number quoted in the text, and the build fails if one drifts.
  - **Caught:** the information gain of the 40/80 split is 0.0206, which rounds to 0.021, not the 0.020 you get by subtracting rounded entropies. Fixed in the table, the text and Q4.
- **Figures:** the "-0.000" title, hidden parent marker and mismatched class colours were fixed, the legend moved, and plotting code was hidden (it was padding the print edition).
- **Vale:** clean after rewording four filler words. ML vocabulary was added, and Vale.Terms was turned off because it forced "zero" to "ZeRO".
- **Length:** about 25 printed pages at 7×10 in after widening the text block (DIV=14, BCOR=0.25in). This is above the 12–20 page target; it is a question for the author.

## Fresh-eyes review (subagent that never saw the notes), 26 Oct 2026

The reviewer re-derived every number in the chapter and found all of them correct. Its findings, and what was done:

| # | Finding | Resolution |
|---|---|---|
| 1 | scikit-learn accepts zero-gain splits unless `min_impurity_decrease > 0`, so "stops when no split has positive gain" is wrong as a general claim. The real defect of misclassification error is that it cannot rank splits. | Fixed: the growing section says implementations differ; the gain section and Q4 explain the ranking problem; the XOR bullet states scikit-learn's actual behaviour. Asserted in a hidden cell (4 leaves by default, 1 with `min_impurity_decrease=1e-9`). |
| 2 | CART's binary splits do not remove the bias toward many-valued features. | Fixed: "reduce but do not remove", plus conditional inference trees and GUIDE (cited). Q7 updated. |
| 3 | The 1986 ID3 paper already proposed the gain ratio, handling of unknown values and a χ² test. | Fixed: the table describes ID3 "as usually taught", a note credits the 1986 paper, and the gain ratio is attributed to Quinlan (ID3) and made standard in C4.5. |
| 4 | Only affine transforms give identical predictions; a log moves midpoint thresholds. | Fixed in data preparation and Q3. Verified: same training partition; standardizing changes 0 test predictions, a log changed 1 of 300. Asserted for standardization. |
| 5 | The `log_loss` synonym did not follow from the KL discussion. | Fixed: a leaf's average log loss is its entropy, so weighted leaf entropy is the training log loss. One-hot $\mathbf{y}$ is now bold. |
| 6 | $t$ meant both node and threshold; $k$ meant both categories and class index; children were indexed $c$ in one formula and $v$ in another. | Fixed: τ (`tau`, `threshold`) for thresholds, $q$ for categories, $c$ everywhere for children. |
| 7 | The root entropy 1.585 was unexplained; $p$ was the class-1 fraction in one place and the class-0 fraction in another. | Fixed: maxima $\log_2 K$ and $1 - 1/K$ added; $p$ is the class-1 fraction throughout (the concavity figure was redrawn). |
| 8 | Cheat sheet used $n_c/n$. | Fixed: $n_c/n_t$. |
| 9 | `flip_y=0.1` randomizes 10% of labels, so about 5% are wrong. | Fixed in the caption. |
| 10 | Hyafil–Rivest is about the fewest expected tests, not "the best tree". | Fixed in the growing section and Q1. |
| 11 | The "entropy 0.5 into halves" example was arithmetic-only. | Fixed: $[20, 40] \to [10, 20] + [10, 20]$; "positive whenever". |
| 12 | $R(T)$ in cost-complexity pruning had no weights. | Fixed: $\sum_{\text{leaves}} \frac{n_t}{n} I(t)$ (scikit-learn); CART uses misclassification. |
| 13 | The sort-once argument is incomplete rather than wrong; scikit-learn re-sorts per node. | Fixed in the cost section and the cheat sheet. |
| 14 | Minor: twoing undefined; midpoint is scikit-learn's choice; `np.unique` sorts; "(shaded)" ambiguous; "Sulfur" example not in the chapter; purity-mistake title; pruning output not interpreted. | All fixed. The pruning numbers are now inline code, so the text always matches the output. |
| 15 | Style: follow-ups missing on Q2, Q4, Q6–Q9; from-scratch listing 41 lines; plain-text math in Q9's title; $B$ clashes with minibatch size; uncited claims (reduced-error pruning, "win most tabular problems"); Gini and error formulas came before their meaning. | Fixed: every question now has a follow-up; the listing is split in two; Q9's title has no math; $M$ trees; citations added (Quinlan 1987, Grinsztajn et al. 2022); words come before formulas. |
| — | Missing: `predict_proba` calibration; how MDI is computed; ESL's equal-error example; Gini = 2 × variance for 0/1 labels; `max_leaf_nodes` → best-first growth. | All added; the ESL example is asserted. |

Not adopted: nothing. A claim about Gini vs entropy split preferences (Breiman 1996) was considered for Q2 but left out because it could not be verified.

## Rewrite in the new voice, 26 Oct 2026

The author found the first draft hard to follow and asked for full depth, an easier and more human voice, and commented code (PLAN.md, decisions 10 and 11). The whole chapter was rewritten to the new "Readers" and "Voice" rules in STYLE.md.

- **Voice:** concrete cases come before terms: 20 Questions, 120 emails (40 spam) for the 40/80 split, and house prices of 110, 120 and 310 thousand for the leaf mean. Sentences average 15 words. Every formula is walked through with numbers, and side topics sit in collapsed *Going deeper* boxes.
- **Code:** every function has a docstring, every block a comment, and visible lines fit in 72 characters (the new `tools/check_code_width.py`). The listings gained a printer for our own tree and the running-count sweep.
- **Length:** 39 printed pages (book pages 39–77), up from 28. Full depth was the author's call.

Two fresh subagents then read the rewrite without the notes.

### Test reader (playing a software engineer new to ML)

Scores: 7/10 for ease of following and 6/10 for interest. Its findings, and what was done:

| Finding | Resolution |
|---|---|
| Skipped steps: the 0.918 entropy arithmetic, the $2^{q-1} - 1$ count, the chord argument, and the ESL example had no numbers. | Each is now walked through. The ESL gains (Gini 0.125 vs 0.167, entropy 0.189 vs 0.311) are asserted. |
| The cross-entropy tip was the hardest stretch: a skipped step, KL undefined, and two meanings of $H$. | The tip now works a 3-email leaf, showing that its log loss equals its entropy. KL moved to a collapsed box that defines it. |
| Terms used before they were introduced: ID3/C4.5/CART, surrogate splits. Also, $n$ meant both examples and leaves. | Introduced at first use. Surrogate splits are explained. Leaves are now $L$. |
| "Handed down to the children" was unexplained, and the user guide says scikit-learn doesn't re-sort. | The stable-partition walk is explained. A footnote points to the code (`_partitioner.pyx`), which does re-sort. |
| Overclaim: "the leaves it removed were fitting noise" rested on 2 of 171 test tumors. | Reworded: about the same accuracy, with less than half the leaves. The counts are inline, and an assert bounds them. |
| Code snags: `best[2]`, `~left`, `kind="stable"`, `1e-12`, `best_estimator_`; only our root was printed; no fast sweep. | Named the gain, added comments, dropped `kind`, added `show()` and `best_cut()`. The sweep is asserted equal to `best_split`. |
| Missing interview questions: a by-hand calculation; missing values and categoricals. | Added Q2 and Q10; there are now 12 questions. Q4 leads with the rule, and Q12 says boosting mainly reduces bias. |
| Tics: "Here's" ×10, "worth" ×10, "exactly" ×18, "There's one…", stock lines. Common Mistakes repeated the body; "the author" sounded odd. | Cut to 1, 6 and 10, plus the stock lines. Each mistake now says why it's tempting. The intro is in the first person (check with the author). |
| Order: the gain-ratio argument came 80 lines before its example. | Added a pointer to the five-day example. The template fixes the section order. |

### Technical reviewer

It recomputed every number and confirmed the scikit-learn behaviors, the iris tree, the root tie (petal length 49, petal width 51 over 100 seeds) and Breiman's sorting shortcut. Its findings, and what was done:

| # | Finding | Resolution |
|---|---|---|
| 1 (high) | "Gini and entropy rarely produce different trees" is wrong. They differed on 50 of 50 synthetic datasets, and the root differed 11 times. | Fixed in the text and Q3: similar accuracy, often different trees. Asserted: at most 3 of 10 trees identical, and a mean accuracy gap under 0.05 (rerun: 0 of 10 identical, gap 0.026). |
| 2 | C4.5 dropped the χ² test, and the 1986 paper is the standard reference, not the first. | Fixed. |
| 3 | NP-hardness is worst-case, and exact solvers exist. | Fixed in the growing section and Q1, citing Bertsimas and Dunn (2017). |
| 4 | `min_impurity_decrease` compares against the weighted gain. | Explained. Asserted: 129 splits have an unweighted gain ≥ 0.01, but the capped tree stops at 3 leaves. |
| 5 | Weakest link: the smallest gain per extra leaf, $g(t)$. | Added $g(t)$ and fixed "improves the fit by more than the price of its extra leaves". |
| 6 | The pruned-beats-full assert fails for 20 of 30 seeds. | The claim is now about size. The asserts are on size and a bounded accuracy difference. |
| 7 | Calibration can't add resolution to 0/1 probabilities. | Fixed: keep leaves bigger, then calibrate, or use an ensemble. |
| 8, 9 | An unbalanced tree costs O(d n² log n) when re-sorting. The naive code with running counts is O(d n_t log n_t). | Fixed in the cost section, Q6 and the fast-sweep text. |
| 10 | PCA won't find the diagonal when the covariance is isotropic. | Replaced with oblique splits (CART linear combinations, OC1 [@murthy1994oblique]), here and in Q11. |
| 11 | C4.5's own pruning is error-based, and rule post-pruning is C4.5rules. | Error-based pruning added as the fourth method. |
| 12 | Concavity gives ΔI ≥ 0, not > 0. | Fixed: "never worse, usually better". |
| 13 | A missing value at prediction time goes to the child with more samples when training had none. | Added. Asserted with the user guide's example. |
| 14 | Grinsztajn et al. benchmarked medium-sized data. | "Medium-sized tabular data". Not adopted here: TabPFN-style tabular foundation models belong in the ensembles chapter. |

Also checked here: the boundary-point property holds for Gini as well as entropy. There were 0 failures in 5,000 random trials, and it is now asserted on 300.

## Author review (step 9)

Approved by the author on 1 Jan 2027, as it is, on the decision sheet that gathered every chapter's open questions. It was the pilot: its voice, commented code, hidden asserts and review log set the pattern for every later chapter.
