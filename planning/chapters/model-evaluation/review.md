# Review log: Model evaluation & selection (`model-evaluation`)

## Self-review (step 8)

- **Build.** Every code cell runs during the render, and hidden assert cells check each number quoted in the prose, figure captions and interview answers. The asserts caught five slips while drafting:
  - the one-standard-error choice costs 0.7 points of accuracy, not "six-tenths of a point" (two rounded numbers had been subtracted);
  - our from-scratch CV and scikit-learn's differ by 1.3 points (two flowers), not "within a point"; the text now says so and gives the seed-to-seed range (93% to 95%, asserted over six seeds);
  - one hand calculation (the .632+ weight) is now checked with the rounded values the reader sees, and one assert had its own sign wrong;
  - an inline value referred to a variable computed later in the file;
  - `np.testing.assert_allclose` in NumPy 2.5 rejects a list of tolerances, so those asserts were split.
- **Own read-through.**
  - The Wald SE for 22/23 was written from rounded inputs ($\sqrt{0.957 \times 0.043/23}$ gives 0.0423, not 0.0425); it now uses exact fractions. The Wilson walk-through uses four decimals for the same reason.
  - The explanation of why the bootstrap interval is too narrow for 22/23 was wrong ("it can't imagine a test set with five mistakes"; the histogram shows it can). It now says the bootstrap treats the observed error rate as the truth: 3+ mistakes in 8% of resamples, against 40% for a 90%-accurate model (both asserted).
  - $k$ meant both folds and neighbors, sometimes in one paragraph; neighbor counts are now written in words.
  - Added the binomial probability formula (atom A17), and the ESL remark that out-of-bag bias is roughly that of 2-fold CV.
  - Dietterich reports a *low* type I error for McNemar's test, not one "close to the chosen level"; fixed in the text and the comparison table.
- **PDF.** Looked at the chapter's pages in the full render. Figures, code listings and callouts print cleanly. The seven-column comparison table was cramped (hyphenated cells, a formula split across lines) and left a half-empty page, so it was transposed to one row per method.
- **Vale:** 0 errors, 0 warnings. 21 remaining suggestions are filler words in conversational sentences ("really better", "just"). New vocabulary appended to `accept.txt`.
- **Code width:** every visible line fits in 72 characters.
- **APIs checked against the venv** (scikit-learn 1.9.1, SciPy 1.18.1, statsmodels 0.15.0, NumPy 2.5.4): `cross_val_score(cv=int)` uses an unshuffled `StratifiedKFold` for classifiers and `KFold` otherwise; the notes' `KFold` outputs reproduce exactly; `ParameterSampler` samples without replacement for all-list grids and with replacement once a distribution appears; `scipy.stats.randint` excludes its upper end; `GridSearchCV.cv_results_["std_test_score"]` divides by $k$; a callable `refit` sets `best_index_`; `HalvingGridSearchCV` still needs `sklearn.experimental.enable_halving_search_cv`; `enable_hist_gradient_boosting` is a no-op that warns; `LogisticRegression` no longer accepts `multi_class`; `statsmodels` `mcnemar`, `cochrans_q` and `multipletests` match the hand formulas. Most of these are asserted in hidden cells.
- **The notes' own numbers reproduce** on scikit-learn 1.9.1 with the bundled iris data: manual shuffled 10-fold CV 95.26%, `cross_val_score(cv=10)` 96.09%, test accuracy 95.65% (22/23), and the list-of-grids search's best 96.09% with Gini impurity and depth 3. All are asserted.
- **Cross-checked against two references from PLAN.md §5:**
  - *ESL* (Hastie et al., Ch. 7): K-fold CV and LOOCV bias/variance (§7.10.1), the one-standard-error rule, the wrong and right way to cross-validate (§7.10.2, reproduced in code), the leave-one-out bootstrap, the .632 estimator, the no-information rate, the relative overfitting rate and .632+ (§7.11), including the 1-nearest-neighbor random-label example (ESL's .632 error of 0.316 is our .632 accuracy of 0.684).
  - *ISLP* (James et al., Ch. 5): the validation-set approach, LOOCV and its least-squares shortcut (asserted numerically, also for ridge), k-fold CV with k = 5 or 10, and the bootstrap standard error with $1/(B-1)$.
  - Also Raschka's arXiv paper behind the lectures (`raschka2018model`) for the decision table and the McNemar tables.
- **References.** 24 entries added after checking authors, title, venue, volume, pages and year online (Kohavi 1995 is pp. 1137–1145, not 1137–1143 as sometimes cited). Statistics entries sit in the "probability, statistics, sampling" section; model-selection and hyperparameter-search entries in "classical ML".
- **Length.** 65 printed pages after both reviews (book pages 25–89 in the full render), against 39 for the pilot. The notes for this chapter are 19 pages against the pilot's 10, so the ratio is similar. Full depth was the author's call (PLAN.md, decision 10); this is a question for the author.

## Fresh-eyes reviews (two subagents that never saw the notes), 27 Oct 2026

### Technical reviewer

It recomputed every worked number (all correct), re-derived the formulas, checked the attributions against the papers, verified the API claims on the installed versions, and ran simulations for the claims about CV variance and LOOCV. Its findings, and what was done:

| # | Finding | Resolution |
|---|---|---|
| 1 (high) | "The spread of the fold scores understates how much the CV estimate would change" is wrong in direction. In simulation the raw fold SD *overstates* that variation about threefold; it's the naive SE, SD/√k, that understates it, by 10–25%. "No unbiased way" overstates Bengio & Grandvalet, and "the folds overlap" should be "the training sets overlap". | Fixed: the property now says the naive SE understates, cites the precise Bengio–Grandvalet result, and talks about overlapping training sets. |
| 2 | Bootstrap interval: degrees of freedom tied to the number of rounds $b$ have no justification, and the interval should be centered on the original estimate, not the mean of the replicates. | Fixed: $\hat\theta \pm 1.96\,\mathrm{SE}_{\text{boot}}$; the $t$ variant (the notes' version) is mentioned as unjustified but harmless. |
| 3 | Picking the best nested score is itself a selection, so the winner's nested score is slightly optimistic again. | Fixed: a caveat in the nested-CV section (put the choice inside the outer loop, or use a final test set), and "honest estimate" is now qualified as "for a procedure fixed in advance". |
| 4 | Choosing $k$ discussed only bias and cost, not variance; the LOOCV-variance folklore was unqualified in Q3; LOOCV has a known balanced-class failure (Kohavi 1995). | Fixed: a variance paragraph (depends on learner stability), Q3 qualified, and the balanced-class failure added: a majority-class predictor scores 0% under LOOCV against a true 50% (asserted). |
| 5 | The unpaired-proportions logic was reversed: the unpaired test is conservative on a shared test set and valid on different test sets from one population. | Fixed in the McNemar section and the Q9 follow-up. |
| 6 | Per-round out-of-bag scores aren't bootstrap replicates of the estimator, so their spread isn't a valid confidence interval. | Fixed: the text now warns against it, and the comparison table no longer says the .632+ bootstrap gives error bars. (The notes' slide built its CI exactly this way; coverage A43 and E618 updated.) |
| 7 | No effect size or CI for the paired difference; nothing on statistical vs practical significance. | Added the paired SE of $(B - C)/n$, a 95% interval for the spam example (1.4 to 7.6 points, asserted, and the formula checked against the per-example variance), and a paragraph on deciding in advance what gap matters. |
| 8 | 96.1% vs 96.0% is noise, not "a touch higher because of more training data". | Fixed: "the same within the noise". |
| 9 | The 5x2cv tests compare algorithms at half the data size and have low power; "the one to prefer" was too strong. | Fixed: a paragraph on their limits, the corrected resampled $t$-test named as the alternative, and "preferable to the $t$ version" in the text, table and cheat sheet. |
| 10 | The winner's-curse number assumes independent scores; correlated candidates inflate less. | Fixed in the text and Q2; asserted that correlated scores still inflate, by less. |
| 11 | Dietterich's derivation doesn't need the numerator independent of $s_1^2$ in the stated sense. | Reworded. |
| 12 | FWER statement dropped the independence condition; the omnibus test is optional; Cochran's Q needs trained models on one test set (Q12). | All fixed. |
| 13 | The 0-1 loss sentence was inverted. | Fixed (also flagged by the test reader). |
| 14 | The Wilson interval stays inside [0, 1] because of where the quadratic changes sign, not because of the pull toward 0.5; the no-information accuracy is $1/K$ with balanced labels alone. | Both fixed. |
| 15 | `gamma` is used by the poly and sigmoid kernels too. | Fixed: "the linear kernel ignores it". |
| 16 | A $\gamma$ 100× smaller is a kernel 10× wider, not "a hundred times smoother". | Fixed and asserted. |
| 17 | A before/after design can't attribute the change to the course. | Fixed. |
| 18 | One test set can't confirm the winner's curse; the nested-CV ± was an unlabeled ddof=0 SD. | Both fixed. |
| 19 | Text and code handled the .632+ edge cases differently. | Text now matches the code (cap at the no-information accuracy, $R = 0$ when out-of-bag beats resubstitution). |
| 20–22 | Bates et al.'s "nested CV" is a different procedure; torchvision, not PyTorch core; the corrected-$t$ table wording; the cheat-sheet "don't $t$-test"; an assert for a number not in the prose; "the notes" in reader-facing text; small nits (identical inputs with different labels, `cv=10` with continuous targets, "any model"). | All fixed. |

Not adopted: a citation for Bouckaert & Frank (2004) on test replicability. The text names the corrected resampled $t$-test without it, since adding the reference would need its own verification.

### Test reader (playing a software engineer new to ML)

Scores: 7/10 for ease of following and 7/10 for interest (the pilot's first rewrite scored 7 and 6). It ran the visible code cells on their own. Its findings, and what was done:

| Finding | Resolution |
|---|---|
| The letters collided: models A and B next to table cells B and C (worked example, Q9). | Models and filters are now 1 and 2 everywhere; the section title no longer says "model A". |
| Missing one-line reminders: what a 95% interval means, what a p-value is, the 3.84 cutoff. | All three added; "90% accurate means 87% to 93%" reworded to avoid the misreading. |
| The nested-CV arrow started inside the outer test fold. | Redrawn: a bracket over the four training folds with an arrow arcing over the test fold. |
| "The notes" in reader-facing text and code comments; changelog asides about code the reader never sees. | Removed or reworded as "older code"; the MNIST/mlxtend aside cut. |
| The chapter broke its own advice: a learning curve on the test set, "logistic regression wins" by one point inside the noise, an unlabeled ddof=0 spread. | All three fixed (an illustration note, a noise-aware conclusion, a labeled ddof=1 SD). |
| Symbols with several meanings: $p$, $\gamma$, $k$, $N$. | 5x2cv differences are now $d$; the no-information accuracy is $\mathrm{ACC}_{\text{none}}$ with class shares $\pi_k$; neighbor counts are in words; McNemar uses $n$. |
| Skipped statistics steps; contradictory sentences ("narrow band" spanning 13 points, "honest" pessimistic score, "no normality assumption" then a normal approximation, CV's "turn in the test set"). | Each reworded; the Bernoulli variance now has its one-line derivation. |
| Terms before their explanation (2-fold CV, SVM `C`/`gamma`, "5x2cv", leave-one-out bootstrap, disjoint training sets, `f_classif`). | Each explained at first use. |
| Visible code that fails on its own (`np`, `stats`, `train_test_split`, `make_circles`), a stale `grid` in the final-model suggestion, a misleading reason for `make_model`, our `cross_validate` shadowing scikit-learn's, `np.float64(...)` output, unexplained negative $t$, `p_bar[:, None]`. | Imports added, the final model is now built in the listing, the reason rewritten (`warm_start`, `clone`, PyTorch), the function renamed `kfold_accuracy`, output formatted, sign and broadcasting explained. |
| Too much .632 material; Cochran's Q formula without intuition; niche asides; two near-duplicate recipes; length. | The by-hand .632 example was dropped; Cochran's Q moved to a box with intuition; the exponential and `ParameterSampler` asides shortened; the CV recipe merged into the holdout one; a "good place to pause" callout added after the estimation half. |
| Missing examples: the winner's curse number, LOOCV variance, test-set sizing, early stopping, the two meanings of bias and variance, offline scores overstating online ones, the one-SE choice at the edge of a cliff, a search winner at the edge of its range, a linear learning-rate grid. | All added (the 1.9-standard-error explanation, ≈3,500 examples for ±1 point, and so on), each number asserted. |
| Figures: bootstrap legend over the bars, truncated bars in the repeated-holdout plot, missing percentages in the splits diagram. | All fixed (headroom, dots instead of bars, 20% labels). |

Not adopted: a TimeSeriesSplit diagram, and a visible simulation for the stratification numbers (the text now names the hypergeometric distribution instead). Left for the author: the first-person "I made each of these mistakes in my own notes" in Common mistakes, which follows the pilot.

## Author review (step 9)

27 Oct 2026. The author answered the three open questions from the hand-over and kept the chapter as drafted:

| Question | Answer |
|---|---|
| Is 65 printed pages acceptable, or should the .632+ and 5x2cv material become optional reading? | 65 pages is fine; both stay in the main text. |
| Keep the first-person "I made each of these mistakes in my own notes" opening to Common mistakes, as in the pilot? | Keep it. |
| The two McNemar example tables reuse the numbers of Raschka (2018), with credit. Replace them with our own? | Keep them. |

No change to the chapter. Approved for merging by the author and merged into main on 27 Oct 2026.

## Platform robustness (27 Oct 2026, after merging)

CI on Linux failed hidden checks that passed on the Mac: trees and nearest neighbors meet exact ties, and rounding breaks them differently on the two machines. Every score from a fitted model in the prose, the alt texts and Q7 is now printed from the run with inline code, and the hidden checks test only the claims the text makes, with margins. Exact checks remain for hand calculations, closed forms, data shapes and fixed counts.

Tested by rerunning every cell 97 times with ties disturbed (multiplicative 1e-9 noise on the features; decision trees with a remapped `random_state` and 1e-9 sample-weight jitter): no check fails and every inline value evaluates. The old exact checks failed in 13 places under the same test. Reworded claims:

| Where | Before | After |
|---|---|---|
| CV from scratch | "differ by two flowers out of 150, 1.3 points"; seeds move the score "between about 93% and 95%" | any gap comes only from the folds; the range over ten other seeds is printed from the run |
| 5x2cv run | F significant under all three shuffles, $t$ under exactly one; lower in every split | the two verdicts and the number of splits are printed from the run; a general sentence explains why the $t$ verdict can swing |
| scikit-learn CV | the two CV runs "differ by almost a point"; the test score's standard error "about 4 points" | they "differ only in their folds"; "a score near 95% has a standard error of about 4.5 points" |
| One-SE rule, alt text | "near 0.93 from about 0.18 to 30", best "about 18", chosen "about 0.18" | a plateau "just above 0.9" spanning more than two powers of ten; best near its right end, chosen at its left edge |
| .632 tree, repeated holdout | "within two points"; 90/10 dots at "0.80, 0.87, 0.93 and 1.0" | "within about two points"; "a few levels from about 0.8 to 1.0" |
| CI section | "Now try our iris tree, with 22 right out of 23" | "Now try a test set as small as our tree's: 22 right out of 23" (the hand calculation no longer depends on the fit) |

## Change after approval, 6 Nov 2026

The full title overflowed the running head of even pages in the PDF, by about 30 pt, as chapter 38's session found. The running head now reads "Model evaluation & selection", set with `\markboth` right after the heading as chapter 38 does. The chapter's text is unchanged.
