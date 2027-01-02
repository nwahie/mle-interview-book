# Coverage: Regression analysis: inference, diagnostics & model building (`regression-analysis`)

Every item from the notes must end up resolved: ✅ included (§) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id). See CLAUDE.md, steps 2 and 7.

## Errata to resolve

- [x] **E076** (fixed: model (β vs β̂, errors vs residuals), residuals (residuals aren't the errors: they add up to zero, are correlated, Var = σ²(1 − h)), mistakes) `c038` ❓ "$\hat\varepsilon$ = best point estimate of population error" → residuals $e_i = y_i-\hat y_i$ are observable stand-ins for the unobservable errors $\varepsilon_i$. They are not independent ($\sum e_i = 0$) and $\mathrm{Var}(e_i)=\sigma^2(1-h_{ii})$, so they are not estimates of a population parameter.
- [x] **E077** (fixed: ols (every line through the point of averages has residuals summing to zero; squares pick one line; LAD in ch11), mistakes) `c039` ⚠️ [medium] "Minimize the sum of the $\hat\varepsilon$s" → minimizing $\sum \hat\varepsilon_i$ has no minimum (move the line up and it goes to −∞). What the note means is that $\sum \hat\varepsilon_i = 0$ for **every** line through $(\bar X,\bar Y)$, so that criterion cannot pick out one line. Squaring gives a unique, differentiable, closed-form solution, which is also the Gaussian MLE. Absolute values (LAD) are the robust alternative.
- [x] **E078** (fixed: ols, anova (sums over i = 1..n; n − d − 1 residual df in general, n − 2 for one feature)) `c039` ⚠️ [medium] The summation upper limit is written as $k$ → it should be $n$ (sum over observations; $k$ is the number of predictors). $DF_{error}=n-2$ holds only for one predictor; in general it is $n-k-1$ (as on c040).
- [x] **E079** (fixed: anova (F = MSR/MSE; for the students the raw ratio is 49, F is 98), mistakes) `c040` ⚠️ [high] The F column says $SS_{reg}/SS_{error}$ → $F = MS_{reg}/MS_{error} = \dfrac{SS_{reg}/K}{SS_{err}/(n-K-1)}$. A ratio of raw sums of squares does not follow $F(K, n-K-1)$.
- [x] **E080** (fixed: nested (box: R's anova(fit) is sequential type I, anova(reduced, full) and summary(fit) give the F-tests), practical (R tools)) `c040` ⚠️ [medium] R code: `lmfit` is not base R (`lmFit` is from limma). Use `fit <- lm(Y ~ X); anova(fit)`. With several predictors, `anova()` lists sequential (Type I) SS one term at a time; the single overall F-test shown in this table is printed by `summary(fit)`.
- [x] **E081** (fixed: r2 (R² = SSR/SST = 1 − SSE/SST), mistakes (the MS ratio is R²(n − 1)/d, 2.94 for the students)) `c041` ⚠️ [high] $R^2 = MS_{reg}/MS_{total}$ → $R^2 = SS_{reg}/SS_{total} = 1 - SS_{err}/SS_{total}$. The MS ratio equals $R^2 (n-1)/K$, which can exceed 1. (A mean-square version is adjusted R², $1 - MS_{err}/MS_{total}$.)
- [x] **E082** (fixed: r2 (r = sign(β̂₁)√R² only in simple regression; √R² = corr(y, ŷ) ≥ 0 otherwise), mistakes) `c041` ⚠️ [medium] $R = \pm\sqrt{R^2}$ "indicating direction" → this holds only in simple regression, with the sign of $\hat\beta_1$: $r = \mathrm{sign}(\hat\beta_1)\sqrt{R^2}$. With several predictors, $\sqrt{R^2}$ is the multiple correlation $\mathrm{corr}(Y,\hat Y) \ge 0$ and has no direction. The range is the closed interval $[-1, 1]$.
- [x] **E083** (fixed: coef (the interval is for β, df n − d − 1), ols (s is the residual standard error, not a coefficient's SE), mistakes) `c041` ❓ "Estimating $\hat\beta_1$" → the interval is a CI for the population $\beta_1$, centred at $\hat\beta_1$. The t df is $n-2$ for one predictor and $n-K-1$ in general. "Standard Error = √MSE" is the residual standard error (same as RSE below), not the SE of a coefficient.
- [x] **E084** (fixed: model, assumptions (N(0, σ²); linearity listed first and named as the most important; homoscedasticity named; the population line vs the fitted line), mistakes) `c042` ❓ $N(0,\sigma)$ → the standard notation is $N(0, \sigma^2)$ (variance). The list also leaves out linearity and $E[\varepsilon \mid X]=0$, and the constant variance is drawn in the figure but never named as homoscedasticity. "Hypothesized fitted line" mixes two things: the population line of means ($\beta$s) and the fitted line ($\hat\beta$s) that estimates it.
- [x] **E085** (fixed: residuals (Var(eᵢ) = σ²(1 − hᵢᵢ); standardized and studentized residuals, worked for the students), mistakes) `c043` ⚠️ [medium] "$\hat\varepsilon_i \sim N(0,\sigma)$" and "standardize to account for variability in Y" → even with iid normal errors, residuals have unequal variances, $\mathrm{Var}(e_i)=\sigma^2(1-h_{ii})$ (leverage $h_{ii}$), and are correlated. Standardizing as $r_i = e_i/(\hat\sigma\sqrt{1-h_{ii}})$ puts them on a common scale, so the |r| > 2–3 outlier rule and Q-Q plots make sense. Studentized (leave-one-out) residuals are the usual refinement.
- [x] **E086** (fixed: residuals (an arch means the mean isn't linear; residuals always average zero overall), mistakes) `c044` ❓ With an intercept, OLS residuals always average exactly 0 overall, so Figure 3 does not violate "mean ε = 0" as such. It violates $E[\varepsilon \mid X]=0$: the curve means the model is misspecified (a missing nonlinear term or interaction).
- [x] **E087** (fixed: residuals (plot against each feature, including left-out ones)) `c044` ❓ "Plotting residuals vs each $X_i$ is not generally done" is overstated. Residual vs fitted is the first check, but residuals vs individual predictors (including ones left out of the model) are routinely used to find which variable needs a transform.
- [x] **E088** (fixed: vif (the added-variable plot shows the effect of x on y)) `c045` ⚠️ [medium] Direction reversed: "effect of Y (Prestige) on X (Education)" → we want the effect of education ($X$) on prestige ($Y$), adjusting for the other predictors (c046 sets Prestige = Y, education = X1).
- [x] **E089** (fixed: hetero (Breusch–Pagan and White; HC0–HC3; WLS; log y; cluster-robust)) `c045` 🕳️ The remedies for heteroskedasticity are not given: transform Y (log, Box–Cox), weighted least squares, or heteroskedasticity-robust (HC/"sandwich") standard errors. The formal tests are Breusch–Pagan and White.
- [x] **E090** (fixed: vif (added-variable plot and Frisch–Waugh–Lovell), residuals (partial-residual plot)) `c046` ⚠️ [medium] Name: regressing Y on the other Xs, regressing $X_1$ on the other Xs, then plotting residual against residual gives the **added-variable (partial regression) plot** (`car::avPlots`). A **partial residual** (component-plus-residual) plot is $e_i + \hat\beta_j x_{ij}$ vs $x_{ij}$ (`car::crPlots`), which is better for spotting nonlinearity. By Frisch–Waugh–Lovell, the AV-plot slope equals the full-model $\hat\beta_1$.
- [x] **E091** (fixed: vif (the two regressions in order); the notes' swap itself ✂️ cut, see "Cut after the author's review") `c046` ⚠️ [medium] The explanations are attached to the wrong steps (hence the author's "swap"), and the second is still off. Corrected: residuals of (1) are prestige with income and women removed; residuals of (2) are education with income and women removed. "Effect of X₁ on education" should read "on prestige". The $X_1$ label sits over "prestige", but $X_1$ is education.
- [x] **E092** (fixed: vif (VIF derived through FWL; √VIF inflates the SE; thresholds as rules of thumb, O'Brien), hetero (LM = nR² ~ χ²_q; White adds squares and products)) `c047` 🕳️ What VIF means is not stated: $\mathrm{Var}(\hat\beta_j) = \dfrac{\sigma^2}{(n-1)\,s^2_{X_j}}\cdot VIF_j$, so $\sqrt{VIF_j}$ is the factor by which $SE(\hat\beta_j)$ grows compared with uncorrelated predictors. The 5/10 cut-offs are rules of thumb. Breusch–Pagan regresses $e_i^2$ on the X's (LM = $nR^2 \sim \chi^2_k$); White's test adds squares and cross-products.
- [x] **E093** (fixed: intervals (formulas, narrowest at x̄, the CI shrinks to zero and the PI to about ±1.96σ, @fig-regression-analysis-intervals)) `c048` 🕳️ Not mentioned: both bands are narrowest at $\bar X$ and widen away from it (risky extrapolation). In simple regression $s^2_{\hat Y|x_0} = MSE\left[\frac1n + \frac{(x_0-\bar x)^2}{\sum (x_i-\bar x)^2}\right]$. As $n\to\infty$ the CI shrinks to zero width but the PI does not; it tends to $\pm z\,\sigma$.
- [x] **E094** (fixed: vif (what collinearity does and doesn't do: unbiased, inflated SEs, F vs t, predictions fine within the pattern)) `c049` ⚠️ [medium] "β can't be trusted; it doesn't affect anything else" needs qualifying. Collinearity leaves $\hat\beta$ unbiased but makes it high-variance: large SEs, unstable estimates, sign flips like this one, and insignificant t-tests even when the overall F is significant. Fitted values, R² and predictions inside the training data's correlation structure are fine. Predictions break when that structure shifts (extrapolation), and coefficient-based interpretation or feature importance is unreliable.
- [x] **E095** (fixed: vif (Longley's employment data instead); why the notes' example is degenerate ✂️ cut, see "Cut after the author's review") `c049` ❓ The example is degenerate: US population density is population ÷ (nearly fixed) land area, so it is a rescaled copy of the target (leakage), not just a correlated feature. A cleaner illustration is house sq-ft vs number of rooms. The fitted equation also has no intercept.
- [x] **E096** (fixed: vif (remedies: domain knowledge or dropping the highest VIF; marginal correlation with y is a weak heuristic)) `c049` ❓ "Retain the feature with the higher correlation with Y" is only a heuristic. Marginal correlation ignores what the features contribute jointly. Alternatives: drop iteratively by VIF, combine (average or PCA), use domain knowledge, or regularize.
- [x] **E097** (fixed: vif (SHAP explains a fitted model; ridge, lasso, elastic net), mistakes) `c050` ⚠️ [medium] "SHAP value?" as a fix for collinearity → SHAP explains a model that has already been fitted; it does not remove collinearity. With correlated features, the attribution is split among them somewhat arbitrarily (and depends on the background distribution and on whether interventional or conditional SHAP is used). Ridge also keeps all the correlated features and shrinks or shares their weights; lasso tends to keep one from each correlated group arbitrarily (elastic net keeps groups together).
- [x] **E098** (fixed: r2 (R² never goes down; it can stay the same), selection) `c050` ❓ "R² will always increase" → strictly, R² never decreases when you add a variable (it can stay the same). Use adjusted R², AIC/BIC or cross-validation to compare models; check whether c051 onward covers this. The "(k)" and "(n−(k+1))" labels are degrees of freedom ($DF_{reg}$, $DF_{err}$), not amounts of variation.
- [x] **E099** (fixed: ols (s = √(SSE/(n − d − 1)) = √MSE), mistakes) `c051` ⚠️ [high] $s_{\hat\varepsilon} = \sqrt{MSE}\,/\,(n-(k+1))$ → $s_{\hat\varepsilon} = \sqrt{SSE/(n-(k+1))} = \sqrt{MSE}$ (MSE already is SSE divided by the residual df; as written it divides twice / has MSE where SSE belongs).
- [x] **E100** (fixed: r2 (the kiss of death: s rises exactly when |t| < 1; SSE never rises)) `c051` ⚠️ [medium] "$k$ is also increased (denominator)" → incomplete: $k$ sits in the denominator $n-(k+1)$, so adding a predictor *shrinks* it, while SSE also falls. $s_\varepsilon$ goes up only when the drop in SSE is too small to make up for the lost degree of freedom; otherwise it goes down.
- [x] **E101** (fixed: r2, selection (a spent degree of freedom; the noise estimate behind every SE)) `c051` ⚠️ [medium] "lose the model's capacity to explain the unexplained variation" → muddled: the model is not meant to explain the noise. Each extra predictor uses up a residual degree of freedom and, if worthless, fits noise, so the estimate of $\sigma^2$ that every SE, t-test and CI relies on gets worse (in-sample residuals understate the true error).
- [x] **E102** (fixed: r2 (adjusted R² = 1 − s²/s_y², the same criterion as min s; rises exactly when |t| > 1, derivation box and a 500-case check)) `c052` 🕳️ $R^2_{adj} = 1 - \frac{SSE/(n-k-1)}{SST/(n-1)} = 1 - s_{\hat\varepsilon}^2/s_Y^2$, so on a fixed dataset "min $s_\varepsilon$" and "max $R^2_{adj}$" are the *same* criterion. Also: adding a predictor raises $R^2_{adj}$ iff its $|t| > 1$, so a p < 0.05 rule (step 4) and the $R^2_{adj}$ rule can disagree.
- [x] **E103** (fixed: selection (one at a time; p-values after selection are optimistic; Freedman's paradox simulated), mistakes) `c052` ⚠️ [medium] "remove the one with high p-value" → remove one at a time and refit (p-values change after each removal); with multicollinearity important predictors can show high p-values, and p-values after stepwise selection are optimistic.
- [x] **E104** (fixed: transform (1965: every year; 1975: every two years)) `c053` ⚠️ [medium] Moore's law "increase exponentially every year" → transistor count per chip *doubles roughly every two years* (Moore's 1965 statement: every year; revised in 1975 to every two years), i.e. exponential growth over time.
- [x] **E105** (fixed: causation (Granger causality is predictive precedence), mistakes) `c053` ⚠️ [medium] Granger causality is listed as a way to establish causation → it only tests predictive precedence (past X improves forecasts of Y beyond Y's own past); a common driver acting with different lags, or omitted variables, can produce Granger "causality" without true causation.
- [x] **E106** (fixed: poly (degree k bends at most k − 1 times), mistakes) `c054` ⚠️ [medium] "Order based on number of curvatures" → a degree-$d$ polynomial has at most $d-1$ bends, so order = (number of bends hypothesized) + 1 (quadratic = one bend, cubic = two).
- [x] **E107** (fixed: poly (convex only when β₂ > 0; the salary example is concave), mistakes) `c054` ⚠️ [medium] "convex fn." → $\beta_0+\beta_1X+\beta_2X^2$ is convex only when $\beta_2 > 0$ (concave when $\beta_2 < 0$).
- [x] **E108** (fixed: transform (100(e^β − 1)% per unit; multiplicative errors; e^ŷ is the median; smearing), mistakes) `c054` 🕳️ Log-linear model: $e^{\beta_1}-1$ is the proportional change in $Y$ per unit $X$ ($\approx \beta_1$ for small $\beta_1$); the error is multiplicative on the original scale, and $e^{\hat y}$ estimates the median, not the mean, of $Y$ (retransformation bias).
- [x] **E109** (fixed: poly (slope β₁ + 2β₂x; β₁ is the slope at 0; centering cuts the correlation from 0.97 to −0.08), mistakes) `c055` ⚠️ [medium] "$\beta_1$ & $\beta_2$ not interpretable because of collinearity" → the main reason is that $X$ and $X^2$ cannot be changed independently: the marginal effect is $\partial E[Y]/\partial X = \beta_1 + 2\beta_2 X$, so $\beta_1$ alone is only the slope at $X = 0$. Collinearity between $X$ and $X^2$ mainly inflates the SE of $\beta_1$ (centering $X$ fixes most of it); $\beta_2$ (curvature) and the test of $H_0:\beta_2=0$ remain meaningful.
- [x] **E110** (fixed: dummies (m − 1 dummies; the dummy-variable trap; parallel lines assume no interaction)) `c055` 🕳️ A categorical variable with $m$ levels needs $m-1$ dummies (here Govt is the omitted base); including all $m$ plus an intercept is the dummy-variable trap (perfect multicollinearity). The parallel lines assume no Hours × industry interaction.
- [x] **E111** (fixed: dummies (a level difference at equal hours, not a slope difference), mistakes) `c056` ⚠️ [medium] "$H_0:\beta_2=0$ tests a difference in relationship b/w manuf. & govt clients" → it tests a difference in *level* (mean profit at equal hours, an intercept shift); the slope on Hours is forced to be common. A difference in the relationship (slope) needs an Hours × Mfg interaction term.
- [x] **E112** (fixed: dummies (base change as an exact reparametrization, asserted); the notes' own numbers ✂️ cut, see "Cut after the author's review") `c056` ⚠️ [high] The two outputs are internally inconsistent. Changing the base level is only a reparametrization, so in the base-F2 model the F1 coefficient must be exactly −15200 with the same SE and p-value (≈0.0087) as F2 in the base-F1 model; likewise $\beta_0 = 15406+15200 = 30606$, F3 $= 74.8-15200$, F4 $= 4565-15200$. (HP unchanged at 31.56 / 0.6 is correct.)
- [x] **E113** (fixed: dummies (the base only changes which contrasts are printed; joint F; Tukey)) `c057` ⚠️ [high] "Changing the base changes the p-values … in the second regression none of the Xs is significant … since both F1 & F2 are in the model we are not comparing them" → wrong. The base level does not change the fitted model, $R^2$, fitted values, HP's coefficient, or the estimate/p-value of any given pairwise contrast; it only changes *which* contrasts (each level vs the base) are printed. In the base-F2 model the F1 coefficient *is* the F1-vs-F2 comparison, so it is just as significant as F2 was in the base-F1 model. To ask "does car type matter?" use the joint (partial) F-test on all the dummies (base-invariant); for all pairwise differences use contrasts / post-hoc tests (e.g. Tukey).
- [x] **E114** (✂️ cut, see "Cut after the author's review": a slip in reading a printout the chapter doesn't show) `c057` ⚠️ [medium] "in first one we do have F1 with significant p-value" → it is F2 (F1 is the base in the first output).
- [x] **E115** (fixed: dummies (choose a natural control or the most common level)) `c057` ⚠️ [medium] Conclusion "make all dummy coefficients the same sign" (i.e. use an extreme level as base) → only a presentation choice that shows the largest contrasts directly; common practice is the most frequent level or a natural control as base, plus a joint F-test for the variable.
- [x] **E116** (fixed: r2 (s² rose, not SSE); the notes' own numbers ✂️ cut, see "Cut after the author's review") `c058` ⚠️ [medium] "adding a variable inc. unexplained variance" → SSE can never go up when a variable is added; what rose is the *estimated* error variance $s^2 = SSE/(n-k-1)$ (as read: $s$ 10530 → 10760 when HP is added to type of car), because the lost degree of freedom outweighs the tiny drop in SSE.
- [x] **E117** (✂️ cut, see "Cut after the author's review": a row missing from printouts the chapter doesn't show; the rule, m − 1 dummies for m levels, is in dummies, and Q10 works five levels) `c058` ❓ $k = 4$ for "type of car" means 4 dummies (5 car types, F1–F5 — confirmed by the c060 model), so the c056 outputs, which list only three car-type dummies, are missing the F5 row.
- [x] **E118** (fixed: dummies (a regression on dummies is one-way ANOVA; ANCOVA; two-way ANOVA)) `c058` ❓ "ANOVA is better" → regression on the car-type dummies *is* one-way ANOVA (same fit, same F-test); Tukey HSD pairwise comparisons can be run after either.
- [x] **E119** (fixed: interactions (dummy coefficients are differences at zero hours; centering; joint F of the interactions), mistakes) `c060` 🕳️ "Intercept has no meaning as HP ≠ 0" (i.e. HP = 0 is outside the data) → also true of the dummy main effects $\beta_2$–$\beta_5$: once interactions are in, they are type differences *at HP = 0*, not at typical HP. Centering HP ($\text{HP}-\overline{\text{HP}}$) makes them differences at average HP and removes most of the collinearity between HP and the HP×F terms. Test "does the slope depend on type?" with the joint F-test of $\beta_6=\dots=\beta_9=0$.
- [x] **E120** (fixed: interactions (the ad effect is β₁ + β₃·price; β₃ < 0; center both), mistakes) `c061` 🕳️ With an interval × interval interaction, the slope of Sales on AS is $\beta_1 + \beta_3\,PP$ (here the hypothesis implies $\beta_3 < 0$), so $\beta_1$ alone is the AS effect at PP = 0; center both variables before interpreting main effects.

## Atoms from the notes

Section names below are the chapter's section IDs without the `sec-regression-analysis-` prefix. The status column is filled in at the coverage audit (step 7).

| # | Page | Atom | Section | Status |
|---|---|---|---|---|
| A1 | c038 | Process model $Y = \beta_0 + \beta_1 X_1 + \dots + \beta_k X_k + \varepsilon$ (hypothesized) | `model` || ✅ `model` (@eq-regression-analysis-model) |
| A2 | c038 | ε is a random variable that makes the model probabilistic | `model` || ✅ `model` (the error: everything the features don't capture) |
| A3 | c038 | Step 2: fit the model with sample data, $\hat Y = \hat\beta_0 + \dots$ | `ols` || ✅ `ols` |
| A4 | c038 | The $\hat\beta$s are sample statistics (point estimates), not population parameters | `model` || ✅ `model` (β vs β̂) |
| A5 | c038 | Figure: fitted line with five points and vertical residuals | `ols` || 🔀 → @sec-linear-models (@fig-linear-models-residuals draws the vertical residuals) |
| A6 | c038 | $\hat\varepsilon$ = residual, "best point estimate of population error" | `model`, `residuals` || 🛠 E076 `model`, `residuals` |
| A7 | c039 | Minimizing the sum of residuals fails: any line through $(\bar X, \bar Y)$ gives zero, so square them | `ols` || 🛠 E077 `ols` |
| A8 | c039 | Minimize SSE $= \sum \hat\varepsilon_i^2$ | `ols` || ✅ `ols` |
| A9 | c039 | Step 3, inference: ANOVA within regression | `anova` || ✅ `anova` |
| A10 | c039 | Total variability $SS_T/(n-1)$ | `anova` || ✅ `anova` (SST, n − 1 df) |
| A11 | c039 | Most of the variability is explained by $X$, some is unexplained | `anova` || ✅ `anova` (explained vs residual) |
| A12 | c039 | $SS_E/DF_E = \sum (Y_i - \hat Y_i)^2/(n-2) = s_e^2 = MS_E$ (summation limit written $k$) | `ols`, `anova` || 🛠 E078 `ols` (@eq-regression-analysis-s2), `anova` |
| A13 | c040 | $n - 2$: two degrees of freedom used to estimate $\beta_0, \beta_1$ | `ols` || ✅ `ols` (two df for one feature) |
| A14 | c040 | $SS_T = SS_E + SS_R$, with the three formulas | `anova` || ✅ `anova` (@eq-regression-analysis-decomp) |
| A15 | c040 | R code `lm = lmfit(Y ~ X); anova(lm)` | `nested` (box), `practical` || 🛠 E080 `nested` (box), `practical` |
| A16 | c040 | ANOVA table: df $K$ and $n - (K+1)$, SS, MS, $F = SS_{reg}/SS_{err}$, p from $F(K, n-K-1)$ | `anova` || 🛠 E079 `anova` (table) |
| A17 | c040 | The F-test is for the whole model; it doesn't show individual contributions | `anova` || ✅ `anova` (at least one helps, not which) |
| A18 | c041 | "Standard error $= \sqrt{MSE}$" | `ols` || 🛠 E083 `ols` (the residual standard error) |
| A19 | c041 | $R^2 = MS_{reg}/MS_{total}$ | `anova` || 🛠 E081 `r2` |
| A20 | c041 | $R = \pm\sqrt{R^2}$, a direction, in $(-1, 1)$ | `anova` || 🛠 E082 `r2` |
| A21 | c041 | Test for a single predictor: $H_0: \beta_1 = 0$ against $\beta_1 \neq 0$ | `coef` || ✅ `coef` |
| A22 | c041 | $t = (\hat\beta_1 - 0)/s_{\hat\beta_1} \sim t(n-2)$ | `coef` || ✅ `coef` (@eq-regression-analysis-t, n − d − 1 df) |
| A23 | c041 | $s_{\hat\beta_1} = RSE/\sqrt{\sum (X_i - \bar X)^2}$ | `ols`, `coef` || ✅ `ols` (@eq-regression-analysis-var-slope, derived), `coef` (@eq-regression-analysis-se) |
| A24 | c041 | $RSE = \sqrt{\sum (Y_i - \hat Y_i)^2/(n-2)}$ | `ols` || ✅ `ols` |
| A25 | c041 | Interval $\hat\beta_1 \pm t_{n-2, \alpha/2}\, s_{\hat\beta_1}$ ("estimating $\hat\beta_1$") | `coef` || 🛠 E083 `coef` (@eq-regression-analysis-ci) |
| A26 | c042 | $t^2$ with $D$ df $= F(1, D)$ | `anova` || ✅ `anova` (F = t², 9.899² = 98) |
| A27 | c042 | Assumptions: random sampling, IID | `model` || ✅ `assumptions` (independence; who the data describe) |
| A28 | c042 | $\varepsilon_i \overset{iid}{\sim} N(0, \sigma)$ | `model` || 🛠 E084 `assumptions` |
| A29 | c042 | The hypothesized model describes the population | `model` || ✅ `model` |
| A30 | c042 | Figure: normal bells of equal width centered on the line | `model` || ✅ `model` (→ the left panel of @fig-linear-models-three-targets) |
| A31 | c042 | The line is a line of means, $\mu_{Y \mid x} = \beta_0 + \sum_j \beta_j X_j$, $Y = \mu + \varepsilon$ | `model` || 🛠 E084 `model` (the line of means) |
| A32 | c043 | The regression line is a line of means | `model` || ✅ `model` |
| A33 | c043 | Residuals stand in for the errors to check assumptions; $\hat\varepsilon \sim N(0, \sigma)$ | `residuals` || 🛠 E085 `residuals` |
| A34 | c043 | Standardized residual $= \hat\varepsilon_i / s_{\hat\varepsilon_i}$ | `residuals` || 🛠 E085 `residuals` |
| A35 | c043 | Why standardize: to put residuals on one scale | `residuals` || 🛠 E085 `residuals` |
| A36 | c043 | Normality: Q–Q plot and Shapiro–Wilk on standardized residuals | `residuals` || ✅ `residuals` (Q–Q, Shapiro–Wilk) |
| A37 | c043 | Mean 0 and constant spread: plot standardized residuals against $\hat Y$ and each $X_j$ | `residuals` || ✅ `residuals` |
| A38 | c044 | Plot residuals against each $X$ (code loop) | `residuals` || ✅ `residuals` |
| A39 | c044 | "Not generally done": plot against $\hat Y$ instead | `residuals` || 🛠 E087 `residuals` |
| A40 | c044 | Figures 1–2: no pattern against $\hat Y$ or house size | `residuals` || ✅ `residuals` (@fig-regression-analysis-residual-plots, panel a) |
| A41 | c044 | Figure 3: an arch against $\hat Y$ "violates mean ε = 0" | `residuals` || 🛠 E086 `residuals` (panel b) |
| A42 | c045 | Figure: a fan of residuals = heteroscedasticity | `residuals`, `hetero` || ✅ `residuals` (panel c), `hetero` |
| A43 | c045 | Violated assumptions mean the model misses a pattern in the data | `residuals` || ✅ `residuals` |
| A44 | c045 | Residuals reflect the unexplained variance in $Y$ | `residuals` || ✅ `residuals` |
| A45 | c045 | Partial residual plot: is each predictor's effect linear? | `residuals` || 🛠 E090 `residuals` (partial-residual plot), `vif` (added-variable plot) |
| A46 | c045 | Prestige and education: "effect of Y on X" | `residuals` || 🛠 E088 `vif` (the example becomes Longley's population and year; Prestige isn't bundled with any library the book uses) |
| A47 | c046 | Prestige $= Y$, education $= X_1$ | `residuals` || ✂️ the Prestige data come from R's car package and would need a download; the same construction is shown on Longley's bundled data in `vif` |
| A48 | c046 | Step 1: residuals of prestige on income and women | `residuals` || 🛠 E091 `vif` (step 1) |
| A49 | c046 | Step 2: residuals of education on income and women | `residuals` || 🛠 E091 `vif` (step 2) |
| A50 | c046 | The explanations attached to the wrong steps ("swap") | `residuals` || 🛠 E091 `vif` · ✂️ the swap itself |
| A51 | c046 | Figure: prestige \| others against education \| others; outliers; add nonlinearity if curved | `residuals` || ✅ `vif` (@fig-regression-analysis-avplot; outliers and curvature in the text) |
| A52 | c046 | The plot shows the unique relationship of $X$ with $Y$, controlling for the others | `residuals` || ✅ `vif` (Frisch–Waugh–Lovell) |
| A53 | c047 | Test for homoscedasticity: $H_0$ homoscedastic | `hetero` || ✅ `hetero` |
| A54 | c047 | Breusch–Pagan test; White test | `hetero` || 🛠 E092 `hetero` (@eq-regression-analysis-bp) |
| A55 | c047 | $VIF_j = 1/(1 - R_j^2)$, $R_j^2$ from $X_j$ on the other $X$s | `vif` || ✅ `vif` (@eq-regression-analysis-vif, derived) |
| A56 | c047 | VIF detects multicollinearity | `vif` || ✅ `vif` |
| A57 | c047 | VIF table: 1 none, 1–5 moderate, above 5 significant, above 10 severe | `vif` || 🛠 E092 `vif` (table, rules of thumb) |
| A58 | c047 | Why not Pearson correlations: pairwise only; VIF sees combinations | `vif` || ✅ `vif` (x₃ = x₁ + x₂: pairwise ≤ 0.76, VIFs 78–181) |
| A59 | c048 | Three uses of a fitted model: describe with β, estimate the mean with a CI, predict a new $Y$ | `intervals` || ✅ `intervals` |
| A60 | c048 | Estimation interval for $\mu_Y$: $\hat Y \pm t\, s_{\hat Y}$ | `intervals` || ✅ `intervals` (@eq-regression-analysis-ci-mean) |
| A61 | c048 | Prediction interval: $\hat Y \pm t\sqrt{s_{\hat Y}^2 + s_{\hat\varepsilon}^2}$ | `intervals` || ✅ `intervals` (@eq-regression-analysis-pi) |
| A62 | c048 | The extra term accounts for the error of a single new value | `intervals` || ✅ `intervals` |
| A63 | c048 | Figure: nested estimation and prediction intervals at one $X$ | `intervals` || 🛠 E093 `intervals` (@fig-regression-analysis-intervals) |
| A64 | c049 | Collinearity example: US population against population density and against year | `vif` || 🛠 E095 `vif` |
| A65 | c049 | Fit: population $= 15 \times$ density $- 0.15 \times$ year; year's coefficient turns negative | `vif` || 🛠 E095 `vif` (the sign flip, on Longley's population and year) |
| A66 | c049 | "β can't be trusted; it doesn't affect anything else" | `vif` || 🛠 E094 `vif` |
| A67 | c049 | Handling: compute pairwise correlations | `vif` || ✅ `vif` |
| A68 | c049 | Keep the feature more correlated with $Y$ | `vif` || 🛠 E096 `vif` |
| A69 | c050 | Calculate VIF | `vif` || ✅ `vif` |
| A70 | c050 | Use regularization: ridge and lasso | `vif` || ✅ `vif` (→ @sec-generalization-regularization) |
| A71 | c050 | "SHAP value?" | `vif` || 🛠 E097 `vif`, mistakes |
| A72 | c050 | Selecting a model: simplicity (less overfitting, less data and cost, interpretability) | `selection` || ✅ `selection` |
| A73 | c050 | Maximize $R^2$, but $R^2$ "always increases", even with worthless variables | `anova`, `selection` || 🛠 E098 `r2`, `selection` |
| A74 | c050 | $Y$ = explained variation ($k$) + unexplained variation ($n - (k+1)$) | `anova`, `selection` || 🛠 E098 `anova` (the df split), `selection` |
| A75 | c050 | Some variation is random and depends on nothing | `model` || ✅ `model` |
| A76 | c051 | The unexplained variation lets us estimate the noise | `ols`, `selection` || ✅ `ols` (estimating the noise), `selection` |
| A77 | c051 | More predictors explain more, but "lose capacity to explain the unexplained" | `selection` || 🛠 E101 `r2`, `selection` |
| A78 | c051 | The noise estimate drives inference; estimated badly, it spoils inference | `selection` || 🛠 E101 `ols`, `selection` |
| A79 | c051 | Figure: explained variation rising with $k$; piling on predictors rejected | `selection` || ✅ `selection` (@fig-regression-analysis-selection) |
| A80 | c051 | How big should $R^2$ be? Depends on how predictable $Y$ is | `anova` || ✅ `r2` (how big should R² be; the A/B example) |
| A81 | c051 | Tightest fit: minimize $s$, written $s = \sqrt{MSE}/(n - (k+1))$ | `anova`, `selection` || 🛠 E099 `r2` (the tightest fit), mistakes |
| A82 | c051 | $s$ can rise when a predictor is added ($k$ in the denominator) | `selection` || 🛠 E100 `r2` |
| A83 | c051 | Kiss of death: a predictor that raises $s$ is not good | `selection` || 🛠 E100 `r2` (the kiss of death, in the author's own voice at their request, 1 Jan 2027) |
| A84 | c052 | Adjusted $R^2$ is adjusted for df, like $s$ | `anova` || 🛠 E102 `r2` (@eq-regression-analysis-adj-r2) |
| A85 | c052 | Minimize $s$ or maximize $R^2_{adj}$ | `anova`, `selection` || 🛠 E102 `r2` |
| A86 | c052 | Remove the predictor with a high p-value, watching $R^2_{adj}$ | `selection` || 🛠 E103 `selection` |
| A87 | c052 | Check the residual assumptions | `selection` || ✅ `selection`, `practical` (checklist) |
| A88 | c052 | Correlation doesn't imply causation | `causation` || ✅ `causation` |
| A89 | c052 | Spurious correlation: coincidence or a hidden factor | `causation` || ✅ `causation` |
| A90 | c052 | Hair length $= \beta_0 + \beta_1$ weight; $\beta_1 < 0$ because of the hidden factor sex | `causation` || ✅ `causation` (simulated, @fig-regression-analysis-confounding, and the OVB listing) |
| A91 | c053 | Coincidence | `causation`, `dependence` || ✅ `dependence` (spurious regression of random walks), `causation` |
| A92 | c053 | Avoid it: look for a confounder | `causation` || ✅ `causation` |
| A93 | c053 | Temporal sequence: exercise should precede weight loss | `causation` || ✅ `causation` |
| A94 | c053 | Granger causality test | `causation` || 🛠 E105 `causation` |
| A95 | c053 | Reverse causation: coffee and anxiety | `causation` || ✅ `causation` |
| A96 | c053 | Nonlinear regression: Moore's law, "exponentially every year" | `transform` || 🛠 E104 `transform` |
| A97 | c053 | Figure: transistors against year, and log transistors against year | `transform` || ✅ `transform` (@fig-regression-analysis-moore) |
| A98 | c054 | $\log Y = \beta_0 + \beta_1 X + \varepsilon$ | `transform` || 🛠 E108 `transform` |
| A99 | c054 | The log is one of many transformations that linearize | `transform` || ✅ `transform` (Box–Cox, @eq-regression-analysis-boxcox) |
| A100 | c054 | Polynomial regression $Y = \beta_0 + \beta_1 X + \beta_2 X^2 + \varepsilon$ | `poly` || ✅ `poly` |
| A101 | c054 | Figure: population against year, "convex fn." | `poly` || 🛠 E107 `poly` |
| A102 | c054 | Order based on the number of curvatures | `poly` || 🛠 E106 `poly` |
| A103 | c054 | Orders above 2 are rare | `poly` || ✅ `poly` |
| A104 | c054 | Keep the linear term when adding a higher-order term | `poly` || ✅ `poly` (hierarchy), `interactions` |
| A105 | c055 | Test $H_0: \beta_2 = 0$, no curvilinear relation | `poly` || ✅ `poly` |
| A106 | c055 | $\beta_1$, $\beta_2$ not interpretable because of collinearity | `poly` || 🛠 E109 `poly` |
| A107 | c055 | Categorical regression: create dummy variables | `dummies` || 🛠 E110 `dummies` |
| A108 | c055 | Profit $= \beta_0 + \beta_1$ Hours $+ \beta_2$ Mfg $+ \beta_3$ Serv $+ \varepsilon$ | `dummies` || ✅ `dummies` |
| A109 | c055 | Figure: three parallel lines, intercepts $\beta_0$, $\beta_0 + \beta_2$, $\beta_0 + \beta_3$ | `dummies` || ✅ `dummies` (@fig-regression-analysis-dummies, left) |
| A110 | c056 | Government is the base case; coefficients are relative to it | `dummies` || ✅ `dummies` |
| A111 | c056 | $\beta_3$: service against government at every level of hours | `dummies` || ✅ `dummies` |
| A112 | c056 | $\beta_0$: government's profit at zero hours | `dummies` || ✅ `dummies` (an extrapolation) |
| A113 | c056 | $H_0: \beta_2 = 0$ "tests a difference in relationship" | `dummies` || 🛠 E111 `dummies` |
| A114 | c056 | Choosing the base: two outputs, base F1 and base F2 | `dummies` || 🛠 E112 `dummies` (base-change table) · ✂️ the printouts' numbers, E117 |
| A115 | c057 | Changing the base changes the intercept and p-values; nothing significant in the second | `dummies` || 🛠 E113 `dummies` |
| A116 | c057 | "In the first one F1 is significant" | `dummies` || ✂️ E114 |
| A117 | c057 | F1 and F2 are the extremes; compare extremes | `dummies` || 🛠 E113 `dummies` |
| A118 | c057 | Conclusion: give all dummy coefficients the same sign | `dummies` || 🛠 E115 `dummies` |
| A119 | c058 | Model-selection table: $k$, $R^2$, $s$, highest p for HP, car type, both | `selection` || 🛠 E116 `r2` · ✂️ the table's R² and s values, E117 |
| A120 | c058 | Best model: car type alone | `selection` || ✅ `r2`, `selection` (min s = max adjusted R²) |
| A121 | c058 | "ANOVA is better, since we can use Tukey's HSD" | `dummies` || 🛠 E118 `dummies` |
| A122 | c058 | HP and car type correlated ($R^2 \approx 0.81$), so drop HP | `vif`, `selection` || ✅ `vif` (remedy 2: drop one) |
| A123 | c058 | Kiss of death: adding a variable "increased unexplained variance" | `selection` || 🛠 E116 `r2` |
| A124 | c058 | Parallel lines assume the same slope for every industry | `interactions` || ✅ `interactions` |
| A125 | c058 | What if the slope itself differs by client type? | `interactions` || ✅ `interactions` |
| A126 | c059 | Interaction model $\dots + \beta_4 X_1 X_2 + \beta_5 X_1 X_3$, base government | `interactions` || ✅ `interactions` |
| A127 | c059 | Lines per industry: $(\beta_0+\beta_2) + (\beta_1+\beta_4)X_1$ and so on | `interactions` || ✅ `interactions` |
| A128 | c059 | Figure: non-parallel lines | `interactions` || ✅ `interactions` (@fig-regression-analysis-dummies, right) |
| A129 | c060 | Car type × HP model with four interaction terms | `interactions` || ✅ `interactions` (the HP × type reading) |
| A130 | c060 | Lines for types F1 (base), F2, F3; F4, F5 left blank | `interactions` || ✅ `interactions` (lines per level) |
| A131 | c060 | The intercept has no meaning, since HP is never 0 | `interactions` || 🛠 E119 `interactions` |
| A132 | c060 | $\beta_6$: F2's extra price change per HP, relative to F1 | `interactions` || ✅ `interactions` |
| A133 | c060 | $\beta_6$–$\beta_9$: slope differences from F1 | `interactions` || 🛠 E119 `interactions` (joint F) |
| A134 | c060 | Interactions between two interval variables; when one relationship depends on a third variable | `interactions` || ✅ `interactions` (two numbers; a third variable) |
| A135 | c061 | Sales $= \beta_0 + \beta_1 AS + \beta_2 PP + \beta_3 AS \cdot PP$: ads help cheap products more | `interactions` || 🛠 E120 `interactions` |
| A136 | c061 | Wealth: income × savings | `interactions` || ✅ `interactions` |
| A137 | c061 | R output: `HP:Type.F2` $= 10.49$ | `interactions` || ✅ `interactions` |
| A138 | c061 | Each extra HP raises an F2 car's price \$10.49 more than an F1 car's | `interactions` || ✅ `interactions` |

## Must add (not in the notes)

Required by the brief (batch 10):

- [x] the model and its assumptions (linearity, independence, constant variance, normal errors): what each one buys, and what breaks without it → `model`
- [x] standard errors from $(\mathbf{X}^\top\mathbf{X})^{-1}$; t-tests and confidence intervals; the overall F-test and nested F-tests; R² and adjusted R²; each from scratch and checked against statsmodels → `ols`, `coef`, `anova`, `nested`, `code`
- [x] confidence intervals for the mean response vs prediction intervals, formulas and a figure → `intervals`
- [x] diagnostics: residual plots; leverage, studentized residuals, Cook's distance; Breusch–Pagan and HC standard errors; Durbin–Watson in brief; Q–Q plots → `residuals`, `influence`, `hetero`, `dependence`
- [x] multicollinearity: VIF derived and computed, its effect on SEs, remedies (→ `@sec-generalization` for ridge) → `vif`
- [x] model building: dummies and the dummy trap; interactions; log and Box–Cox, reading log coefficients; polynomial terms; model selection with adjusted R², AIC, BIC, stepwise methods and their problems, cross-validation (→ `@sec-model-evaluation`) → `dummies`, `interactions`, `transform`, `poly`, `selection`
- [x] causation: correlation vs causation, confounding, omitted-variable bias derived; Simpson's paradox, regression to the mean; when a coefficient can be read causally → `causation`
- [x] interview staples: interpreting a coefficient, why R² isn't enough, what to do with an outlier → `coef`, `anova`, `influence`, questions
- [x] code: OLS from scratch with SEs checked against statsmodels; diagnostics on synthetic data with planted problems (heteroscedasticity, an influential point, collinearity); a simulation of omitted-variable bias → `code`, `causation`

Promised by approved chapters:

- [x] why $n - d - 1$ is the right divisor for $\hat\sigma^2$ (`@sec-linear-models`) → `ols`
- [x] the Gauss–Markov theorem and generalized least squares (`@sec-linear-models`) → `model`, `hetero`, `dependence`
- [x] diagnosing collinearity (`@sec-linear-models`) and the VIF (`@sec-features`) → `vif`
- [x] testing for overdispersion (`@sec-linear-models`) → `hetero` (box)
- [x] finding high-leverage points (`@sec-linear-models`) → `influence`
- [x] standard errors, intervals and tests for weights (`@sec-linear-models`) → `coef`
- [x] cluster-robust standard errors (`@sec-hypothesis-tests`) → `hetero`
- [x] inference for regression in general, ANCOVA, two-way ANOVA with an interaction (`@sec-hypothesis-tests`) → `anova`, `dummies`, `interactions`
- [x] adjusted R² rises exactly when a new feature's $\lvert t \rvert > 1$ (`@sec-metrics-imbalance`) → `anova`
- [x] the CLT behind coefficient standard errors (`@sec-clt-ci`) → `coef` (box)

## Cut after the author's review (1 Jan 2027)

The author chose to drop the four Common mistakes boxes that quote their own notes, which leaves 13. Each box's general lesson was already in the main text. What went with the boxes is specific to the notes' own examples:

| Box | Its general lesson is in | ✂️ Cut with the box |
|---|---|---|
| Mixing up the two partial plots | `vif` (added-variable plot), `residuals` (partial-residual plot) | In the notes, the explanations of the two auxiliary regressions had swapped places (E091), and "the effect of $y$ on $x$" should have been the effect of $x$ on $y$ (E088) |
| Thinking collinearity spoils nothing but the coefficients | `vif` (what collinearity does, and doesn't do) | Why the notes' US-population example is degenerate: population density is population divided by a nearly fixed land area, a copy of the target, so it's leakage, not mere correlation (E095). Leakage in general is in `@sec-features-leakage` |
| Saying a useless feature makes the fit worse | `r2` (SSE never rises; $s$ rises exactly when $\lvert t \rvert < 1$) | The notes' numbers: adding horsepower to a model of car prices by car type took $R^2$ from 0.74 to 0.75 and $s$ from 10,530 to 10,760 (E116) |
| Thinking the base level changes what's significant | `dummies` (changing the base level, joint $F$-test, Tukey, ANOVA), Q10 | The notes' two printouts of car prices on horsepower and car type: with F2 as the base, F1's coefficient had to be $-15{,}200$ with the same $p = 0.0087$, and the intercept $15{,}406 + 15{,}200 = 30{,}606$ (E112); "F1" written where the significant dummy was F2 (E114); three dummies listed where five car types need four (E117) |

## Outline

The notes are the regression unit of an applied statistics course taught in R (c038–c061): the model and its ANOVA, single-coefficient tests, assumptions and residual checks, added-variable plots, VIF, confidence vs prediction intervals, collinearity, model selection by $R^2$, $s$ and p-values, causation, logs, polynomials, dummies and interactions. The chapter continues @sec-linear-models' four students (hours 1–4, scores 2, 3, 5, 6, fit $0.5 + 1.4x$, $s^2 = 0.1$) for every hand calculation, and uses the notes' own examples where they work: the consulting firm's profit by hours and industry (dummies, base levels, interactions), hair length and weight with sex as the hidden factor (omitted-variable bias), Moore's law (logs). The notes' US-population collinearity example is a disguised copy of the target (E095), so the chapter uses Longley's 1967 US data, which statsmodels ships and which has the same population-and-year flavor. Anscombe's quartet shows why $R^2$ isn't enough. Synthetic delivery times carry the code: OLS from scratch, and diagnostics with planted problems.

| Section | ID | Content | Atoms |
|---|---|---|---|
| Header box | | why asked, abilities, prerequisites, Last checked (statsmodels 0.15, SciPy 1.18) | |
| The 60-second answer | `short` | inference, diagnostics, model building, causation in three paragraphs | |
| Intuition | `intuition` | the four students: is 1.4 points per hour real? 10,000 reruns: the slope's sampling distribution, the fan narrowest at the mean; the four questions of regression analysis | |
| The model and its assumptions | `model`, `assumptions` | population vs sample, β vs β̂, ε vs e; the line of means; four assumptions in order of importance, what each buys and what breaks, simulated coverage; full rank; Gauss–Markov (box) | A1, A2, A4, A6, A27–A32, A75 |
| Least squares, and what's random in it | `ols` | recap; why squares (any line through the means has zero residual sum); β̂ = β + Aε; unbiasedness; Var = σ²(X'X)⁻¹ derived; simple-regression form; s² and why n − d − 1 (trace argument, box); the students by hand | A3, A5, A7, A8, A12, A13, A18, A23, A24, A76 |
| One coefficient: SE, t, CI | `coef` | SE, t-test, p, CI for the students; testing other values; reading a table; what a coefficient means (tip); CLT without normality (box); many coefficients | A21–A23, A25 |
| Sums of squares, R², the F-test | `anova`, `r2` | decomposition and df; the ANOVA table; F = MSR/MSE; t² = F; R², r and the multiple correlation; how big should R² be; Anscombe's quartet; adjusted R², min s, \|t\| > 1 (derivation) | A9–A12, A14, A16, A17, A19, A20, A26, A73, A74, A80, A81, A84, A85 |
| Nested F-tests | `nested` | partial F (SSE and R² forms), q = 1 gives t², overall F as a case; LR/Wald/score; Type I/II/III SS and R's `anova` (box) | A15 |
| Mean vs new value | `intervals` | three uses; CI and PI formulas; leverage of x₀; students at 2.5 and 5; figure with n = 20 and n = 200; what PIs assume; conformal pointer | A59–A63 |
| Residuals and residual plots | `residuals` | residuals aren't errors; standardized and studentized; plots against fitted, features, order; Q–Q; partial-residual plots (added-variable plots moved to `vif`, where they lead to the VIF) | A33–A45 |
| Leverage, outliers, influence | `influence` | leverage, studentized residuals, Cook's distance, DFBETAS; figure; what to do with an outlier | |
| Heteroscedasticity | `hetero` | consequences; Breusch–Pagan (Koenker) and White; HC0–HC3; WLS; cluster-robust SEs; overdispersion in GLMs (box) | A42, A53, A54 |
| Correlated errors | `dependence` | Durbin–Watson; HAC, GLS; spurious regression of random walks | A91 |
| Multicollinearity and VIF | `vif` | the notes' example and why it's degenerate; Longley's population and year; the added-variable plot and Frisch–Waugh–Lovell (figure); VIF derived through FWL; thresholds; pairwise correlations miss it; what collinearity does (figure); remedies, SHAP doesn't fix it | A46–A52, A55–A58, A64–A71, A122 |
| Categorical predictors | `dummies` | the profit example; m − 1 dummies; the trap; what each test tests; changing the base (exact reparametrization); joint F; Tukey; ANOVA and ANCOVA | A107–A118, A121 |
| Interactions | `interactions` | slopes by industry; reading interaction coefficients; centering; joint F; interval × interval; the R output | A124–A138 |
| Transformations | `transform` | Moore's law (figure); reading log coefficients (table); retransformation bias and smearing; Box–Cox | A96–A99 |
| Polynomial terms | `poly` | shape and vertex; bends; curvature test; slope β₁ + 2β₂x; centering; hierarchy | A100–A106 |
| Choosing a model | `selection` | goals; R², adjusted R² and s; p-value pruning; AIC, BIC; stepwise and Freedman's paradox (simulated); CV; figure | A72–A79, A81–A83, A85–A87, A119–A123 |
| Correlation and causation | `causation` | confounding; OVB derived and simulated (hair length); Simpson's paradox; regression to the mean (simulated); temporal order, Granger, reverse causation; when a coefficient is causal; bad controls | A88–A95 |
| Worked example | `example` | reading a delivery-time regression table: t, p, CIs, nested F from R², adjusted R², CI vs PI | |
| In code | `code` | OLS from scratch vs statsmodels; diagnostics with planted problems; the formula API with dummies, interactions and base changes | |
| Practical notes | `practical` | a checklist; statsmodels vs scikit-learn and R; defaults that bite; big data; reporting | |
| How it compares | `compare` | classical, robust, WLS/GLS, transform, robust regression, bootstrap | |
| Interview questions | `questions` | 12 graded questions | |
| Common mistakes | `mistakes` | the notes' errors | |
| Cheat sheet, Further reading | `cheatsheet`, `reading` | | |

