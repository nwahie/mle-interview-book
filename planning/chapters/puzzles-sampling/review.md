# Review log: Probability & sampling puzzles for coding rounds (`puzzles-sampling`)

Written 5 Nov 2026 in the batch-9 session for chapter 39 (worktree `.worktrees/ch39-puzzles-sampling`, branch `ch39-puzzles-sampling`).

## What the chapter covers

The notes (c004–c010, r069–r071) cover rejection sampling, rand7 to rand10, rand3 and rand2 to rand7, continuous rejection sampling on a two-peaked target, and reservoir sampling with its proofs. The chapter turns "How it works" into a run of puzzle families, each as problem, idea, proof, code, cost and follow-up:

- rand7 to rand10 on a 7 x 7 grid (fig-puzzles-sampling-grid), the geometric number of attempts (2.45 calls), why no bounded method exists, recycling the rejects (329/150 = 2.19 calls), and the 1.18-call entropy floor;
- how to check a sampler: exact enumeration, error bars, the chi-square test;
- randM to randN in general, with a table, rand2 to rand7, rand7 to rand14, modulo bias and how CPython and NumPy avoid it;
- von Neumann's fair coin, and a biased coin from a fair one in 2 flips;
- continuous rejection sampling: envelope, proof, acceptance Z/M, uniform (23.5%) and normal (53.8%) proposals (fig-puzzles-sampling-rejection), a too-low envelope, the curse of dimension, and speculative sampling in a box, pointing to `@sec-efficient-inference`;
- reservoir sampling: one item, Algorithm R with both proofs (product and induction), every k-set equally likely, Algorithm L, merging with random keys;
- weighted reservoir sampling (A-Res) with the exponential-race proof, successive sampling versus proportional inclusion, and the Gumbel-max trick;
- Fisher–Yates with two proofs, the naive shuffle's bias (fig-puzzles-sampling-shuffle), Sattolo's off-by-one, random keys and random comparators, the inside-out shuffle as reservoir sampling, partial shuffles and Floyd's algorithm;
- a set with $O(1)$ random picks, and a lazy Fisher–Yates for draws without repeats (added after the test read);
- weighted picks by binary search, the inverse transform, the alias method (fig-puzzles-sampling-alias) and sum trees;
- a point in a circle (fig-puzzles-sampling-circle), balls and spheres in d dimensions;
- Monte Carlo for pi and an integral, with error bars (fig-puzzles-sampling-mc) and variance reduction;
- the classics: HH versus HT (fig-puzzles-sampling-states, the overlap rule, the casino argument, Penney's game), the coupon collector, the birthday problem, the secretary problem (fig-puzzles-sampling-secretary) and Monty Hall;
- a worked example (k nodes of a linked list, by hand and by exact enumeration), vectorized versions, the library calls, practical notes, two comparison tables, 12 questions, 13 mistakes and a cheat sheet.

## Verification (step 5)

- **Exact results are asserted exactly** in hidden cells, with `Fraction` where it matters: 49/40 attempts and 2.45 calls; 329/150 with recycling; every row of the randM to randN table, by enumerating every digit sequence; the bug's 4/49 to 7/49; the binary digits of 0.3; the coupon collector's 14.7 and variance 39; the birthday products for 22, 23 and 50 people; the secretary rule's 37 and 37.1%; the Monty Hall posteriors; successive-sampling inclusion probabilities 0.235, 0.441, 0.608, 0.716.
- **Exact enumeration of whole algorithms**: Fisher–Yates (n = 3 and 5), the naive shuffle (n = 3: three orders at 4/27 and three at 5/27; n = 4: 8 to 15 paths per order), Sattolo (cycles only), the inside-out shuffle and its first k slots, reservoir sampling (n = 4, k = 2 and n = 6, k = 3), one-item sampling, Floyd's algorithm, a partial Fisher–Yates. The naive shuffle's 7 x 7 position matrix is computed exactly and checked against a simulation.
- **Simulations** are seeded, their numbers are printed inline from the run, and only their claims are asserted, with margins of at least about 4 standard errors. The cells and inline values were run in document order, like Quarto, under shifted seeds (every integer seed given to `np.random.default_rng` and `random.Random` shifted), about 800 runs in all. What that found and fixed:
  - the area estimate from the acceptance rate had a 3.1-SE margin; it's now about 4 SE;
  - two chi-square checks fell below their $p > 10^{-4}$ threshold by chance (the alias sampler's p-values were checked to be uniform over 300 seeds, KS p = 0.99); all such thresholds are now $10^{-6}$;
  - one recycling-`rand10` chi-square gave $p = 7 \times 10^{-7}$ under one seed; that generator is exactly uniform (240/2401 per answer per pass, its p-values uniform over 400 seeds), so the check is now an exact enumeration instead.
  The final version passed 200 of 200 shifted seeds.
- **Numbers re-derived by hand** in the text: the two-peaked target (max 4.15 at 0.31, area 5.894, 5.880 on (-3, 3), sup f/g = 10.94), the too-low envelope's 22% cut, ball-in-cube acceptance, 1.1^d, the antithetic correlation (-0.96) and variance ratio (25), the pi standard error and the 10 million darts, the ID-collision numbers (77,000; 5 billion; 116 pairs).
- **References cross-checked** (by a research subagent, with links and commit hashes): Knuth TAOCP vol. 2, Section 3.4.2 (Algorithms S, R and P, R credited to Waterman; via Vitter 1985, the SGI STL documentation and WG21 N3925, since the 3rd edition itself wasn't available online); von Neumann (1951), read in the Collected Works reprint, which has both the fair-coin trick and acceptance-rejection; Chen et al. (2023), Table 2 (Chinchilla 70B with a 4B draft); Ferguson (1989) on the history of the secretary problem; Schaul et al. (2016), the sum tree; Weir (2010) and Computerworld on the browser ballot; CPython `Lib/random.py` (main, d7465429) and NumPy `_generator.pyx` (main, 9a65034f) for `randrange`, `choices`, `sample`, `shuffle`, `integers` (Lemire), `choice` with and without `p`, and `shuffle`/`permutation`. All nine LeetCode numbers and titles were checked; Further reading lists them, dated November 2026.
- **Errata**: all 17 E-ids resolved; see `coverage.md`.

## Citations

- 31 entries added to `references.bib` (30 from the research check, plus `morgan1991lets` from the technical review), in one block at the end of the "probability, statistics, sampling" section, with a comment saying what each was checked against; `vitter1985reservoir` (DOI) and `robert2004monte` (series, ISBN, DOI) were completed in place. No other chapter cites those two.
- Caveats, also in the bib comment: `penney1969penney` is checked only against MathWorld and Wikipedia; the two Selvin letters have no DOIs of their own, so the entries carry the DOIs of the journal's "Letters to the Editor" sections; the editors of the von Neumann volume were left out, as they rest on one catalog snippet.
- The "Still to add" list in the bib header was not edited, and none of its items were added.
- Braces balanced in every entry and no duplicate keys (1,267 entries); every key the chapter cites is in the file.

## Timing

- `time quarto render chapters/puzzles-sampling.qmd --to html`: 14.6 s wall clock (10.2 s user) for the first draft, and 11.3 s (8.0 s user) for the final version, with other sessions rendering on the same Mac. Budget: 30 s. The 79 cells themselves take about 1.5 to 2 s.
- Full book, using the main checkout's freeze cache copied into the worktree (git-ignored): HTML 3 min 30 s, no warnings (every cross-reference and citation resolves); EPUB 6 min 1 s. epubcheck isn't installed here, so it runs in CI; this chapter's XHTML in the EPUB is well-formed, with no duplicate IDs, no scoped styles and no sized MathML operators.

## PDF

- `quarto render --to pdf` hung after writing `index.tex`, as described in the shared `ch30-render-hang.md`; the build script stopped its own deno process (by pid) and compiled `index.tex` directly with LuaLaTeX, twice, into `_book/ch39-pdf/` (exit 0, no LaTeX errors, no undefined references). The chapter is **72 printed pages** (book PDF pages 2349 to 2420 of 2,556). I looked at 13 of its pages (opening box, code, the rejection, shuffle, alias, circle and state figures, the new section, the comparison tables, the cheat sheet): tables fit, code stays inside the margins, math and figures render.
- The first build had three overfull lines in the chapter. The worst, 8.6 pt, came from the C++ row of the bounds table (`std::uniform_int_distribution<int>(a, b)`, now shortened). The PDF was rebuilt for the final version: 72 pages again, no errors, and two overruns left, 3.6 pt from the unbreakable inline code `rng = np.random.default_rng(seed)` in Practical notes and 0.7 pt in the Monty Hall display equation. Neither is noticeable, and the book has about 420 overruns of this kind.

## Fresh-eyes reviews (step 8)

Two fresh subagents read a reader copy (prose, visible code and output, inline values filled in, figures as PNG files), without the notes.

### Test reader (a backend engineer, rusty on probability, two weeks before a coding round)

Could outline all 12 questions from the chapter; found the four-part "strong answer", the rand10 grid, the reservoir induction, the naive-shuffle count, the bounds table, the circle figure, the state diagram and the cheat sheet most useful. Changes made:

- **Terms used before they were explained.** The inverse CDF is now defined in a clause where rejection sampling first mentions it; the exponential variable in A-Res gets its one-line derivation, $P(E > t) = P(u < e^{-t}) = e^{-t}$, and the race states the density $w e^{-wt}$ and survival $e^{-wt}$; "envelope" is explained in the 60-second answer. (Moving the discrete section ahead of rejection, as suggested, would have broken the chapter's reject / decide / transform grouping, so I fixed the forward references in place.)
- **Missing steps.** The secretary problem now says why the best of the first $i - 1$ must be among the first $r$; the 4.36 in the normal envelope is named as the bracket's maximum; the 89% in the 25-digit trick shows its $2 \times 10^{25}$ of $2.25 \times 10^{25}$; Floyd's algorithm got its code and a proof by induction in a Derivation box; the shuffle caption explains why the naive shuffle's first row and last column are uniform anyway; Fisher–Yates says positions count from 0; the worked example recaps Algorithm R.
- **Priorities.** A new tip, "what to read first", splits coding-round staples from breadth-round brain teasers and gives a 30-minute path.
- **Coverage gaps a candidate would worry about.** New section `@sec-puzzles-sampling-changing`: a set with $O(1)$ insert, delete and random pick (LeetCode 380), a lazy Fisher–Yates for draws without repeats from a huge range (519) and the blacklist variant (710), with exact checks. Added to the cheat sheet and the comparison table.
- **Code.** A visible imports cell; `WeightedPicker` now does its binary search by hand, with the boundary condition explained, and names `bisect_right` as the one-line library version; `expected_calls` reuses a `digits_needed` helper instead of a log with an epsilon; the rejection code's batch-size argument is `size`, not `m`; the vectorized simulations assert that every row found its pattern (no silent `argmax` of 0), and the text says a plain loop is fine in an interview; the randM-to-randN code prints the table itself, so the duplicate Markdown table is gone.
- **Testing without SciPy.** A rule of thumb: worry if $X^2 > K - 1 + 3\sqrt{2(K - 1)}$, about 22 for ten bins, which a correct sampler crosses about 1% of the time (checked: 0.98%).
- **Depth.** The information-theory floor moved into a collapsed box, and the $2^{53}$ float detail moved to Practical notes.
- **Overselling and tone.** The exact-enumeration tool is no longer "the strongest evidence you can give in an interview" (the hand table is what you'd show); "makes this obvious" became "helps here" and "easier to see".
- **The secretary simulation** now says that its 0.365 is 2.3 standard errors from the exact 0.371, within what 30,000 runs allow.
- **Questions.** Q5 is now a combination question (a uniform point from several rectangles: weight by point count, then a point inside, then the alias table), instead of restating the weighted-pick section.
- **Mistakes.** Dropped "treating shuffling as a kind of reservoir sampling" (E010 is resolved by the separate sections), and reworded the normalized-density mistake as "thinking you need the normalizing constant first", a misconception people do have.
- **Not changed.** The repetition of a few key facts across the body, Q&A, mistakes and cheat sheet is deliberate (STYLE: say important things twice; the mistakes and cheat sheet are for skimming). The continuous rejection section stays at full depth because it's in the notes (r069 to r070) and asked in ML breadth rounds; its high-dimension follow-up is short.

### Technical reviewer

Reran every listing in document order (each reproduced its printed output) and re-derived the numbers; confirmed the rand10 and randM-to-randN arithmetic, the coins, the rejection numbers and the speculative-sampling identity, both reservoir inductions and the set-uniformity proof, Algorithm L (chi-square over all 120 sets), A-Res and its inclusion probabilities, both shuffle proofs and the exact 7 x 7 matrix, the alias invariant, the circle, the Monte Carlo errors, the HH/HT rule and casino argument, the coupon, birthday, secretary and Monty Hall numbers. Findings and what was done:

1. **Error, fixed.** The Mistakes box said comparing `randint(0, t)` with 0 "works under either convention"; it has $t + 1$ values, so it fires with probability $1/(t + 1)$. Now: use a call with exactly $t$ values (`randrange(t)`, `integers(0, t)`, `randint(1, t)`) and compare with any one of them.
2. **Error, already fixed in my own proofreading pass.** Keeping 41 of 49 values for `rand14()` leaves one answer a value *short*, not long (now asserted: thirteen answers own 3 values, one owns 2).
3. **The rejection test couldn't see the truncation it was meant to illustrate**, because its bins covered only $(-3, 3)$. Two tail bins added: the normal sampler passes, the uniform one now fails with empty tail bins (about 50 expected in each), and the text uses it as a "test what you claim" example.
4. **"A few thousand draws" catch percentage-point bugs** was overstated: 10% to 11% needs about 18,000 draws for 90% power at the 5% level (checked with the noncentral chi-square). Now "a few tens of thousands", with that number.
5. **Binary search for weights that change every draw** had no edge: every method is $O(K)$ then. Text and table fixed (linear scan, running totals, or Gumbel-max on a GPU).
6. **60-second answer**: 49/40 attempts versus 2.45 calls; already fixed.
7. **Von Neumann's assumption** is "the same bias within each pair"; the bias may drift between pairs. Fixed in the section and in Q8.
8. **State-diagram caption**: both arrows out of H differ. Fixed.
9. **"When $M^k$ sits just above a multiple of $N$"** was backwards for the smallest $k$; now "an extra digit pays when it lands just above a multiple of $N$, as 16 sits just above 15".
10. **Monty Hall with a host who prefers a door** (Morgan et al. 1991, verified on Crossref and added to the bib): door 3 opened means switching wins for sure, door 2 means 1/2, still 2/3 overall. Added to the section and the Mistakes box, with exact asserts.
11. **`AliasTable` didn't normalize its input**: weights like [1, 3, 2] would have sampled uniformly. It now divides by the total; asserted, and the floating-point note mentions it.
12. **Unremarked 2-SE gaps**: the secretary (already done after the test read) and the birthday simulation now say how many standard errors they are from the exact values.
13. **Algorithm L's "random resident"** now explains that the evicted resident has the largest key, which is equally likely to be any slot.
14. **Importance sampling degrades with the dimension too**: qualified, with the second moment of the weights for the 10%-wider Gaussian ($1.0154^d$, 4.6 at $d = 100$, asserted in closed form and by quadrature).
15. **Attribution of the target**: the reviewer believes it's Exercise 2.18 of *Introducing Monte Carlo Methods with R*; the research check couldn't confirm it. The text now cites both books with "often credited", and the question stays open below.
16. **Nits**: NumPy's switch to a partial Fisher–Yates is at about 2% of a population over 10,000 (now stated); the 2010 ballot ordered its five main browsers (now stated); `simulate_cutoff` asserts $r \geq 1$; the vectorized simulations already assert that every row found its event.

## Open questions for the author

1. **Where the two-peaked target comes from.** The video in the notes calls it `casella_fn`, and the technical reviewer believes it's Exercise 2.18 of *Introducing Monte Carlo Methods with R*, but the research check couldn't find $e^{-x^2/2}(\sin^2 6x + 3\cos^2 x \sin^2 4x + 1)$ in either Robert and Casella book. The authors' solutions to the odd-numbered exercises of *Introducing Monte Carlo Methods with R* don't have it, so if it's an exercise there it's an even-numbered one (2.18 would fit); a variant with a 4 on $\sin^2 6x$ appears in an Uppsala course that cites *Monte Carlo Statistical Methods*. The chapter says only that it's "often credited to Robert and Casella" and cites both books. If you have either book, a look at Chapter 2's accept-reject exercises would settle it.
2. **Penney (1969)** is cited from MathWorld's and Wikipedia's references (J. Recreational Math. 2, 241); no scan of the original was found. Keep, or cite only Li (1980) for the pattern races?
3. **Additions beyond the notes and the brief.** After the test read I added `@sec-puzzles-sampling-changing` (a set with $O(1)$ random picks, a lazy Fisher–Yates, the blacklist trick) because the test reader rated LeetCode 380 the most common "random" coding question. I also added a dated list of LeetCode problem numbers to Further reading. Both are easy to cut if you'd rather not name LeetCode.
4. **"How often it comes up"** is my judgment ("a classic coding-round question, especially for ML and data roles"). Your own interview experience may say otherwise.

## Author review (step 9)

Approved for merging by the author and merged into main on 6 Nov 2026, together with chapters 4, 5 and 38. The questions above are still open.

## Author's answers to the open questions, 1 Jan 2027

Answered on the decision sheet that gathered every chapter's open questions (Claude artifact "Book decision sheet").

| Question | Answer | What changed |
|---|---|---|
| Source of the two-peaked rejection-sampling example | Keep the hedged credit as it is | Nothing; the chapter stays as it was. |
| Citing Penney (1969) for Penney's game | Keep the Penney (1969) citation | Nothing; the chapter stays as it was. |
| Changing-set section and the LeetCode problem list | Keep both as they are | Nothing; the chapter stays as it was. |
| How often chapter 40's puzzles come up | Keep the line as written | Nothing; the chapter stays as it was. |
