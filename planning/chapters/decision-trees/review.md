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

## Author review (step 9)

_Pending._
