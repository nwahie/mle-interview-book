# Review log: Feature engineering & feature selection (`features`)

## Verification (step 5), 27 Oct 2026

### Equations and hand calculations

Every formula was re-derived and every hand calculation is asserted exactly in a hidden cell: the scaler table (mean 60, $\sigma = \sqrt{2600}$, IQR 20), the log steps of 2.30, Box–Cox at $\lambda = 0.5$ and its limit at $\lambda \to 0$, the polynomial counts ($d(d+3)/2 = 104$ for 13 features, $\binom{103}{3} = 176{,}851$), the cyclical distances ($2\sin(\pi/24) = 0.26$, 2 for opposite hours), the target-encoding numbers (0.36, 0.74), the collision probability (3.7% and 46%, and 45% in Q10), the 3/4 of the centered window (derived in a callout and checked by Monte Carlo), the coupon mutual information (0.091 bits, also against `mutual_info_score`), the variance-threshold example (15/64 and 7/64), the corrected impurity decrease (0.495), the six-order target-encoding table (against `TargetEncoder` with explicit folds), the closed-form $R^2$ values of the nesting example (0.498, 0.952, 0.954, 0.995) and the subset counts (31; 8,191; 536,870,911; 55; 490; 5,035).

### Numbers from fitted models

Printed inline from the run, with the hidden checks testing only the claims the text makes. The chapter was run 1 + 3 × 32 times with the sibling sessions' harness (`noise`: multiplicative 1e-9 noise on `load_wine` and `make_classification`; `ties`: remapped tree seeds and 1e-9 sample-weight jitter; and both). The first run of 49 found five fragile checks, all fixed:

| Check | Problem under perturbation | Fix |
|---|---|---|
| noise figure: forest within 0.1 of its start | the forest ended at 0.81 in one variant | margin 0.15; alt text "declines least, ending above 0.8" |
| MDI demo: permutation importance of the noise columns below 0.02 | reached −0.021 | below 0.03 ("about zero") |
| wine: at least 4 zero importances | 3 in two variants | at least 3; the "never cost a single wine" claim is now checked on every shuffle, not the mean |
| wine: color intensity and proline "about 0.1" | ranged 0.05 to 0.11 | claim and alt text dropped the number; both checked above 0.04 |
| ours vs scikit-learn's permutation importance: same top 3 | top 3 swapped in 4 runs | correlation above 0.9 and every value within 0.04 ("agree within the noise of the shuffles") |

### Cross-checks against references

- **Subset selection and its costs:** @hastie2009esl §3.3 and @james2023islp §6.1 (forward stepwise fits $1 + p(p+1)/2$ models, matching @eq-features-sfs-cost with the null model added).
- **Random-forest importances:** @hastie2009esl §15.3.2 (Gini importance accumulated over splits; OOB permutation importance averaged over trees), @breiman2001rf, @strobl2007bias.
- **Library behavior, read from the installed scikit-learn 1.9.1 source:** `TargetEncoder` (cross-fitting only in `fit_transform`; `shuffle`/`random_state` deprecated in 1.9; `smooth="auto"` weight $n_c\sigma^2/(n_c\sigma^2 + s_c^2)$, so pure categories get no shrinkage, checked on a one-row category), `permutation_importance` (baseline minus permuted score, per-column repeats), `Tree.compute_feature_importances` and the forest's `feature_importances_` (weighted decreases over root weight, normalized per tree, averaged, renormalized), `RFE` (squared coefficients summed over classes; $d - k$ fits plus a final one, counted with a subclass), `RFECV` (fewest features on a tie), `SequentialFeatureSelector` (CV mean per candidate; first maximum wins), `VarianceThreshold` (`np.nanvar`, divides by $n$), `SelectFromModel` (threshold $10^{-5}$ for `LogisticRegression(l1_ratio=1)`), `LogisticRegression` (`penalty` deprecated in 1.8, removed in 1.10; `liblinear` refuses three classes; objective $C\sum\ell + \lVert w\rVert_1$), `IterativeImputer` (still experimental), `max_features="auto"` (raises).
- **mlxtend**, which is not installed, was described from its documentation: `SequentialFeatureSelector(k_features, forward, floating, fixed_features, feature_groups)`, `"best"`/`"parsimonious"`, `ExhaustiveFeatureSelector`, and `feature_importance_permutation(..., feature_groups)`.
- **Leakage examples** were checked against the text of @kaufman2011leakage (account number, sick days, website keywords, session length, KDD Cup 2008 patient IDs, INFORMS 2010), and the survey numbers (17 fields, 294 papers) against the published abstract of @kapoor2023leakage.
- **Floating search:** the notes' figure from @pudil1994floating shows only the classic searches, so the chapter no longer says the floating searches reached the optimum in it; "came out on top" is attributed to @jain1997feature, whose abstract says so.

### References added

All checked against Crossref, OpenAlex, JMLR's pages or the paper: `rubin1976inference`, `box1964analysis`, `yeo2000new` (Crossref lists only the first author; the second, Johnson, confirmed on Semantic Scholar), `kraskov2004estimating`, `ross2014mutual` (statistics section, after `fisher1958grouping`); `bellman1961adaptive`, `guyon2003introduction`, `kohavi1997wrappers`, `guyon2002gene`, `pudil1994floating`, `jain1997feature`, `ng2004feature`, `meinshausen2010stability`, `ambroise2002selection`, `strobl2007bias`, `fisher2019all`, `hooker2021unrestricted`, `micci2001preprocessing`, `pargent2022regularized`, `kaufman2011leakage`, `kapoor2023leakage`, `kuhn2019feature` (classical ML section, after `lundberg2020local`); `beyer1999nearest` (retrieval section, after `indyk1998lsh`; LNCS volume left out because Crossref doesn't list it). `weinberger2009hashing` gained its pages and DOI.

## Self-review (step 8)

- **Build:** `quarto render chapters/features.qmd --to html` and a full `quarto render` (HTML, PDF, EPUB) both succeed with no warnings beyond the cross-chapter references that only resolve in the full book. All cells run in about 11 s.
- **Length:** 69 printed pages (book pages 145–213) after the review fixes, up from 65 before them; chapters 8 and 15 run 65 and 66. Reading time is given as about 2 hours.
- **PDF pages looked at:** the opener, the scaling and target-encoding pages, the leakage derivation, the worked example, the questions and the further reading. Code fits the page, figures and tables are legible, math renders. One printed output line (the backward-selection feature list) reaches the right margin but doesn't overflow.
- **EPUB:** epubcheck isn't installed locally (CI runs 5.4.0). Instead: all 49 XHTML files parse as XML, the chapter's five images exist and all have alt text, and no ID is duplicated.
- **Vale:** 0 errors, 0 warnings, 3 filler suggestions left where the word reads naturally. Ten words appended to `accept.txt` (imputer, interquartile, winsorizing, discretization, missingness, AUCs, PCA's, univariate, Pudil, flavanoids). Two warnings ("clearly", "obviously") and a dozen fillers were reworded.
- **Code width:** passes after three listings were rewrapped.
- **Figures:** five, all drawn here: accuracy against noise features, a skewed feature three ways, the L1 path on wine, MDI against permutation importance on wine, and the RFECV curve. The quantile transform's lone bars at $\pm 5.2$ were turned into a sentence in the text rather than hidden.
- **API currency (scikit-learn 1.9.1):** the notes' `LogisticRegression(solver='liblinear')` on three-class wine no longer runs (liblinear refuses three classes), `penalty` is deprecated, `max_features='auto'` is gone, `OneHotEncoder(sparse=...)` became `sparse_output`, and `TargetEncoder`'s `shuffle`/`random_state` are deprecated. The chapter uses the current forms and says so where readers will meet old code.

## Fresh-eyes reviews (step 8)

### Test reader (playing a backend engineer moving into ML)

Scores: 7/10 for ease of following (8 from scaling through leakage, about 6 for the filter statistics and the selection math) and 7/10 for interest (leakage and target encoding 8–9, the second half of selection about 6). It ran every visible cell. Its findings, and what was done:

| Finding | Resolution |
|---|---|
| "Large units" read backwards (cents are a small unit with big numbers) | Reworded in the scaling section and the L1 bullet around large and small *values*, tied to dollars and cents |
| Box–Cox had no numbers and no reason for wanting normal features; ±5.2 unexplained and the edge bars hard to see | Worked numbers (4 → 2, 100 → 18) and one sentence on why; ±5.2 explained as the one-in-10-million point; all asserted |
| $q$ used before it was defined; why dot products matter | Defined first; one clause added |
| Filter statistics too dense (r, F formula, ANOVA, t, chi-squared) | Each filter now one plain question; the formulas moved to a collapsed box, with a warning about p-values |
| $z$ meant the logit and then the unpenalized weight | The weight is now $\hat{w}$, with the loss stated, numbers for L1 and L2 (λ = 0.5: 2 → 1.5 vs 1.33; 0.3 → 0 vs 0.2, asserted), and the L1 diamond in one sentence; Q5 and the cheat sheet follow |
| "From here on, the 70% split" but SFS uses 80% | "For the next few examples"; the SFS text says the lecture used a different split |
| "Similar importances" next to 0.68 and 0.85 | "Both get large importances, as they should" |
| GLMs undefined; "the code behind the figure" was hidden | Defined with a link to `@sec-linear-models`; the RFECV code is now a visible, commented listing |
| Floating search hard to follow | A step-by-step SFFS trace on the nesting example; the experiments moved into a collapsed box |
| Worked example 4 skipped steps | One-feature $R^2$ formula shown, $\operatorname{Cov}(y, x_1) = 1$ explained, the $\{x_1, x_3\}$ projection moved into a collapsed derivation |
| L1 legend not in order of entry; RFECV error bars unexplained | Legend in order of entry; caption says one standard deviation across folds |
| Version trivia read like release notes | Gathered into one collapsed "API changes that break old tutorials" box |
| PCA-and-trees tangent, OOB importance and the mlxtend list dragged | PCA tangent cut (kept in Common mistakes), OOB in a collapsed box, mlxtend in two sentences |
| Corrections said twice, and "my notes" about 14 times in the body | Body states facts; corrections live in Common mistakes. "My notes" in the body is down to one, in the worked example; the wine examples are credited to the lecture instead. The in-joke about a smiley is gone |
| "Select inside CV" and the production callout repeated earlier text | Both trimmed to a short recap with links |
| Code snags: `np.c_`, `cv_wine` on XOR data, the sigmoid lines, `[:, None]`, the hashing lines, `rfe[-1]`, `step__param` names, `odd`/`even`, `smooth`, noise variances, the per-restaurant lookup, "-0.00" | All commented or renamed (`cv5`, `fold_a`/`fold_b`, `score`); "-0.00" now prints as 0.00 |
| `P(late) = 0.94` uninterpreted; why one-hot hours after teaching sin/cos | Both explained; the high probability is asserted |
| Missing interview material: SHAP, a template for "What features would you use?", why sin *and* cos, VIF, the L1 diamond, transforming the target, text features, `TimeSeriesSplit` | All added: an interview tip on permutation importance vs SHAP, an interview tip on organizing features in system design, a paragraph on two columns and trees, a sentence on multicollinearity and VIF, a paragraph on log targets (with the median catch), a text bullet, and `TimeSeriesSplit` by name |
| Tics: "honest" 12×, "That's …" and "So …" openings, mechanical mistake boxes | "Honest" down to a few, about 20 openings varied, three mistake boxes now lead with the fact |
| The Raschka credit interrupted a one-line subtraction | Moved to a footnote |

Kept, as the reader asked: the delivery-order thread from the raw table to the pipeline, the small one-point experiments with real numbers, and the frank reporting of results ("2 wines out of 54", "optimistic by construction").

### Technical reviewer

It ran all 53 cells on scikit-learn 1.9.1, re-derived every formula and number, checked every library claim against the installed source and every citation against the references, and confirmed Q1–Q7 and Q9–Q12. It found 3 high, 8 medium and 13 low issues. Its findings, and what was done:

| # | Finding | Resolution |
|---|---|---|
| 1 (high) | The forest's robustness to noise isn't because informative features "win most splits": only about 5% of splits use them | Now: each split takes the best of the few features it considers, so an informative one wins when it's in the running, and averaging 100 trees washes out the noise splits |
| 2 (high) | Q8's follow-up offered drop-column importance for correlated features, which the chapter's own demo shows is fooled the same way | Now: group and shuffle or drop together, or permute conditionally; single-feature drop-column has the same blind spot |
| 3 (high) | "Regularized linear models cope well with useless features" is wrong for L2: the chapter's own L2 logistic regression fell from 92% to 71% (72% even with tuned C, against 89% for L1) | "L1-regularized"; the figure's model is called out as L2, with a pointer to the Ng (2004) box |
| 4 | A *forward* wrapper can't find the XOR pair (each feature alone is at chance); "near zero" was loose for F(x2) = 5.1 | Now: a backward or exhaustive search with a model that can represent the interaction; forward selection is as blind as a filter at its first step. "Far below the weak copy" |
| 5 | The PCA-for-trees point was overstated (a combination like $x_1 + x_2$ can help a tree; rotation forests use PCA) | Common mistake rewritten around the solid reasons: PCA doesn't limit depth and ignores the label; it can help or hurt |
| 6 | scikit-learn reports mutual information in nats, not bits | Said so, with the conversion |
| 7 | `flip_y=0.3` reassigns 30% of labels at random, so only about 15% change | Reworded in the text and the code comment |
| 8 | The ±5.2 edge bars are about 1 px tall | Text now says the axis stretches to ±5.2 because the extreme values land there |
| 9 | RFE's weights must be on a common scale | Added to the RFE description |
| 10 | The soft-threshold formula holds for squared loss, not log loss | Already reworded during the test-reader fixes (squared loss stated); added the log-loss version (zero whenever the loss's slope at zero is below λ) |
| 11 | Couldn't verify the Pudil et al. summary; suggests leading with the floating result | The summary describes the paper's figure as transcribed in the notes (classic searches against the optimum). The floating result couldn't be verified from the paper either, so the box attributes "came out on top" only to Jain & Zongker (1997), whose abstract says so |
| 12–19 | A tautological assert; FeatureHasher's sign bit; SelectFromModel sums weights across classes; `interaction_only` keeps the originals; RFECV costs about $F \cdot d$; "probably" for the KDD Cup explanation; F = t² for the pooled t-test; dropping rows "in general" only under MCAR | All fixed |
| 20 | "The code behind the figure" was hidden | Already fixed: the RFECV code is a visible listing |
| 21 | The grid couldn't choose "no selection", and the all-13 baseline reused the k tuned for 7 features | The grid now includes 13 (65 configurations), and the baseline tunes its own k. Same outcome: 7 features, 100% vs 96.3% on the test set |
| 22–24 | Wrappers overfit the validation score; Guyon & Elisseeff file RFE as embedded; "the path is a ranking" and "reflects the data, not the software" overclaimed | Added, with RFE described as on the border; both overclaims softened |

After both reviews, the 97-run robustness test passes with no failures, Vale shows 0 errors and 0 warnings, and the width check passes.

## Author review (step 9)

Approved for merging by the author and merged into main on 28 Oct 2026. Two hand-over questions are still open: the voice around Raschka's wine examples and "my notes", and whether training-serving skew and point-in-time joins belong mostly in chapters 30 and 31.
