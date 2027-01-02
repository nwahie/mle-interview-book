# Review log: Generative adversarial networks (and what came next) (`gans`)

## Self-review (step 8), 30 Oct 2026

- **The running example.** Every trained model uses a ring of eight Gaussians in 2-D (radius 2, standard deviation 0.05): small enough to train in a second or two on one CPU thread, and every model's samples can be plotted and counted. Models: a GAN (two MLPs with two hidden layers of 128 units, leaky-ReLU discriminator, Adam with $\beta_1 = 0.5$, lr $10^{-3}$, 2,000 steps), the same GAN with the discriminator's learning rate cut tenfold (mode collapse), WGAN-GP (same networks, 5 critic steps per generator step, $\lambda = 1$, Adam $(0.5, 0.9)$, 1,000 generator steps), and a DDPM ($T = 100$, $\beta_t$ linear from $10^{-3}$ to 0.2, a 3-hidden-layer MLP noise predictor with a sinusoidal time code, 4,000 steps). Metrics on the coordinates themselves: Fréchet distance, the ideal mode classifier's Inception Score, Kynkäänniemi precision and recall ($k = 3$), and a mode count.
- **Build time.** `time quarto render chapters/gans.qmd --to html` takes 21 to 23 s here after the review fixes (three runs) (Quarto alone is about 11 s for a chapter that only imports torch, scikit-learn and SciPy), and the chapter's code runs in 12.6 to 13 s on its own, inside the 30 s budget. All training runs use `torch.set_num_threads(1)`.
- **Seed robustness.** I ran the whole chapter under 24 shifts of every seed (`torch.manual_seed`, `torch.Generator().manual_seed`, `np.random.default_rng`) with the seed harness from the shared notes folder, patched to skip `eval: false` cells. Torch's CPU kernels round differently on arm64 and x86, and GAN training is chaotic, so a different machine behaves like a different seed.
  - **Caught and fixed:** the GAN occasionally drops a mode late (7 of 8 in one variant) or starts slowly (no modes at step 500), so the text now prints the mode count and says a healthy GAN keeps moving; the collapsed blob briefly spread out in one snapshot of one variant, so the text quotes the median spread; the fraction of clipped weights at the bounds ranged from 36% to 59% after 1,000 steps, so the clipping critics now train 2,000 steps and the text counts weights within 10% of the bounds (95–98% in every variant); PyTorch's `spectral_norm` needed more than 20 forward passes on a random $128 \times 128$ matrix (now 200: $\sigma = 1.0000$ to $1.0017$); "WGAN-GP has lower precision than the GAN" held in only 22 of 24 variants and was replaced by a statement that the order changes from run to run; the blob-travel and precision floors were loosened.
  - **Result:** all 24 variants pass every assert (twice, after the last edits).
  - **After the fresh-eyes fixes** I ran the 24 variants again. Two new asserts failed in one variant each and were rewritten to what holds everywhere: the GAN generator's loss rose by 0.18 between steps 500–1,000 and 1,500–2,000 in one variant, so the text no longer says the losses "move only slightly", just that they stay near $\log 2$; and the WGAN-GP gap's first window was 0.86 in another, so the alt text says "starts near 1". The rerun passes 24 of 24, and the original seeds pass.
- **Settings chosen by experiment, and said so in the text.**
  - *WGAN-GP's penalty weight.* With the paper's $\lambda = 10$ at our learning rate ($10^{-3}$), about half of 12 seeds collapsed or failed to cover the ring; with $\lambda = 1$ (or 0.1) all 12 covered all eight modes. The text gives this reason. (The authors' own toy-data code also uses a smaller penalty, $\lambda = 0.1$, although the paper says 10 throughout; not mentioned in the text.)
  - *Mode collapse.* With balanced settings our GAN covers all eight modes in every seed tested, so collapse had to be provoked. I tested four knobs: a discriminator learning rate ten times smaller (chosen: it's the original paper's "Helvetica scenario", one knob, and it reproduces mode hopping), three generator steps per discriminator step, a one-hidden-layer discriminator, and 64- or 256-dimensional noise with Metz et al.'s settings. All four collapse onto a single wandering blob.
  - *The saturating loss.* With Adam, a GAN trained with the saturating loss still covered all eight modes in 11 of 11 seeds in a side experiment, because Adam rescales each parameter's step. So the chapter doesn't claim that the saturating loss fails in practice; it measures the gradient ratio against a discriminator that's ahead (400 to 760 times smaller across variants) and explains that Adam undoes the size but not the per-sample weighting.
  - *Weight clipping.* PyTorch's default initialization puts about 90% of the critic's weights at the bounds after the first clamp, before any training (the technical reviewer's finding). The clipped critic now starts inside the box, $U(-0.005, 0.005)$, and still ends with 90–98% of its weights within 10% of the bounds across the 24 variants and the original seeds.
  - *The Dirac-GAN* uses the zero-sum (minimax) game, started at $(\theta, \psi) = (1, 0)$ so that the narrative (the discriminator's slope turns negative and the generator moves left) matches the first step. It reproduces Mescheder et al.'s lemmas exactly: simultaneous steps spiral out, alternating steps keep a constant radius, and R1 converges. (With the non-saturating loss the dynamics converge very slowly, which Mescheder et al. also note; not shown.)
- **Not run:** the MNIST listing (needs torchvision and a download) and the torchmetrics FID listing (needs torch-fidelity and Inception weights). A hidden cell builds the MNIST listing's networks and checks them on random tensors, and reproduces each bug in the bug table (the second-backward error without `detach()`, the size-mismatch error, plain BCE rejecting logits, the unflattened $(B, 100, 1, 1)$ noise). The DCGAN networks are built and shape-checked (3,576,704 and 2,765,568 parameters).
- **Library facts checked:** PyTorch 2.14.1 (`torch.nn.utils.parametrizations.spectral_norm` refines its estimate on every training-mode forward pass; `torch.linalg.matrix_norm(ord=2)`; `F.logsigmoid`; the error messages quoted in the bug table); scikit-learn 1.9.1 (`LogisticRegression(penalty=None)` is deprecated, so the example uses `C=np.inf`); SciPy (`linalg.sqrtm`, `optimize.linear_sum_assignment`, `stats.wasserstein_distance`). torchmetrics 1.9.0 (`FrechetInceptionDistance(feature=2048)`, `update(imgs, real=...)`, `compute()`, uint8 input by default, needs torch-fidelity) and the torchvision v2 transforms were checked against the current docs.
- **Hand calculations asserted exactly:** the minimax numbers, $D^*$ for two Gaussians and $C(G) = -\log 4 + 2\,\mathrm{JSD}$ by quadrature, the saturating and non-saturating gradients (autograd), the earth mover's example, JSD $= \min(\lvert\theta\rvert, 1)\log 2$ for shifted uniforms, the Fréchet example (and its symmetric form for non-commuting covariances, and $W_2^2$ in 1-D by sorted samples), the Inception Score examples, the forward-diffusion step, $\bar\alpha_{1000} \approx 4 \times 10^{-5}$, the two forms of the posterior mean, the score of Gaussian data, the guided density's score, the latent-diffusion arithmetic, power iteration on the $2 \times 2$ example. Guidance is also sampled with exact scores: on the two-class mixture, DDPM and DDIM land on the class without guidance (mean 1.00, standard deviation 1.00 and 0.98) and overshoot the sharpened target with $w = 3$ (means 1.95 and 2.34 against 1.54), stable to 0.02 across all 24 variants.
- **Vale:** 0 errors and 0 warnings after rewording "simply" (twice) and "clearly" (twice); 40 words appended to `accept.txt` (names, and terms such as minimax, strided, DDPMs, FIDs). 23 suggestions remain, all conversational "just", "very" and "really".
- **Code width:** 24 lines over 72 characters fixed; the check passes.
- **References.** 63 new entries (55 at first, 8 more after the fresh-eyes reviews) in one block at the end of the "deep learning" section, headed "Generative adversarial networks and diffusion models (chapter gans)", plus `goodfellow2014gan` completed in place (NIPS 27, pages, URL). Three subagents verified every entry against Crossref, the proceedings pages (PMLR, papers.nips.cc for the NIPS page ranges, CVF and IEEE, ICLR via ML Anthology because OpenReview blocks scripts), JMLR, arXiv and the Hugging Face model card, and checked each claim the chapter makes against the paper. CVPR and ICCV pages follow the IEEE record of the DOI, as elsewhere in the file. Braces balance, no key is duplicated (562 entries in the file), and every entry in the block is cited. The 8 later entries (f-GAN, LSGAN, SAGAN, ADA, Carlini et al. on memorization, Esser et al.'s rectified-flow transformers, DiT, flow matching) were checked against PMLR, NeurIPS's own BibTeX, the IEEE record of the DOI, USENIX and arXiv.
- **Claims corrected after checking the papers:**
  - classifier-free guidance: $p(\mathbf{x} \mid \mathbf{c})\,p(\mathbf{c} \mid \mathbf{x})^w$ is presented as the exact-score idealization, with Ho and Salimans' warning that guided predictions generally aren't the score of any distribution;
  - Stable Diffusion's $64 \times 64 \times 4$ latent and 10% text dropout come from its model card, not the LDM paper, so they cite the card;
  - DDIM: comparable quality in 20 to 100 steps (not "50 or fewer"); score SDEs: two closely related equations, not "the same" one;
  - WGAN: the "clearly terrible way" remark about clipping is only in the arXiv versions, so the attribution was dropped; Adam made training unstable "at times", not always;
  - one-sided label smoothing: Salimans et al. give no value; the 0.9 is Goodfellow's tutorial;
  - FID: the paper used 50,000 images; the "at least 10,000" rule is in the authors' code README, so it's no longer attributed to the paper; KID added for small samples;
  - Inception Score: "never looks at real data" now cites Heusel et al.; Barratt and Sharma's numbers (an 11.5% gap between two Inception implementations; gaming) are quoted;
  - StyleGAN uses R1 with the non-saturating loss for its face models only; StyleGAN2's demodulation replaces AdaIN's normalization step; the guidance-scale convention $s = 1 + w$ cites Imagen; "instance noise" is not Arjovsky and Bottou's term; the tutorial's autoregressive example isn't PixelCNN (the chapter now names PixelRNN and cites it).
- **Cross-check against two references (PLAN.md §5):** *Dive into Deep Learning*, §20.1–20.2 (the label-flipping generator loss, `detach()` in the discriminator step, DCGAN's blocks with 4×4 kernels, stride 2, BatchNorm except on the discriminator's input, leaky ReLU 0.2, tanh output, and $\beta_1 = 0.5$), and the original papers for every named method (Goodfellow et al. 2014 Algorithm 1, Proposition 1, Theorem 1, Proposition 2 and Section 3; Ho et al. 2020 Eqs. 2, 4, 6–7, 11, 14 and Algorithms 1–2; Arjovsky and Bottou's Theorem 2.5; Gulrajani et al.'s Eq. 3 and Algorithm 1; Mescheder et al.'s Lemmas 2.4, 2.5 and 3.3). Prince's chapter 18 notebooks agree on sampling with $\sigma_t = \sqrt{\beta_t}$. The *Deep Learning* book's §20.10.4 couldn't be fetched as text.

## Fresh-eyes reviews (step 8), 30 Oct 2026

Two subagents read the chapter without the notes: a test reader playing a backend engineer moving into ML (read the earlier chapters on neural networks and optimization, not the CNN, normalization, transformer or VAE chapters), and a technical reviewer who checked every claim and ran all 48 code cells. Their reports were returned as text; the main findings and what I did are below.

### Test reader: ease 7/10, interest 8/10

They found the GAN half the best-explained material they'd read in the book (the ring running through every model, freezing vs `detach()`, the experiments that break things on purpose, the ganhacks verdict table) and the diffusion half where they started skimming.

| Finding | What changed |
|---|---|
| The saturating-loss explanation contradicts itself: "the curve is flat, so the slope is small", then "the slope with respect to $D$ is about $-1$"; the left panel, plotted against $D$, shows the $-1$ | The left panel is replotted against the logit $a \in [-8, 8]$, where $\log(1 - \sigma(a))$ really is flat; text and caption say "flat as a function of the logit"; hidden asserts check both slopes |
| Diffusion's hard steps are skipped or hidden: ELBO to noise MSE in words only, $\tilde\beta_t$ used before it's defined, conditional to marginal score in a box, no step from the $\epsilon$ formula to the guided distribution, the probability flow ODE first appears in Q10 | $\tilde\beta_t$ defined in the main text; a derivation box from the per-step KL to the weighted noise MSE; the conditional-to-marginal argument in the main text; the probability flow ODE introduced before Q10; the guidance derivation written out; pseudocode for training and sampling |
| Too long and repetitive: worked examples repeat the text, 12 Common-mistakes boxes all about GANs, four on the generator loss | The worked example now has seven new calculations (logistic-regression fit of $D^*$, JSD and $W_1$ at two shifts, $W_1$ from the CDFs, a squared Fréchet distance, an Inception Score, one reverse diffusion step both ways, one guided prediction); Mistakes cut to 10 by merging the four generator-loss boxes and the two tips boxes, with three diffusion and evaluation traps added |
| "Decent precision, poor recall" is stated three times, but the collapsed GAN scores precision 0.05 | The text explains that its blob sits off the ring; a one-mode baseline (technical review) now shows the textbook signature |
| Missing interview topics: how DDIM skips steps, text-to-image end to end, DiT / flow matching / v-prediction, the hinge formula, why the Dirac-GAN rotates, objective → divergence → no-overlap behavior | All added: the DDIM update, a text-to-image walkthrough, a "beyond predicting the noise" box, the hinge formula, the Dirac-GAN linearization, and @tbl-gans-losses |
| Prerequisites leave out CNNs and normalization; StyleGAN2's sentence uses four undefined terms; SAGAN and "perceptual loss" undefined | @sec-cnn and @sec-norm-init added to the prerequisites; progressive growing and perceptual loss defined; the StyleGAN2 sentence reworded; SAGAN now cited where it's named |
| The Nash argument for the generator uses $C(G)$, which re-optimizes $D$; why the outer player moves first is never explained | Rewritten with $D$ held at $\frac{1}{2}$ ($V = -\log 4$ for every generator), the minimax property stated separately, and the order of play explained |
| The Inception Score "one dog and one cat" example scores 2, not high | Now one good image per class |
| Figures: DDPM reverse row runs right to left; losses y-axis zoomed to 0.60–0.90; collapse panels crop the streaks; "curve flattens" in the 1-D figure | DDPM rows both run left to right in time; losses axis 0 to 1.4 with markers at steps 500 and 2,000; snapshots at $\pm 5$ and "blob or short streak"; 1-D text says "less steep" |
| Notation clashes ($\sigma$ three ways), listings without imports, the MNIST grid sampled with dropout on, the Q1 follow-up contradicting the loop | $\sigma_{\max}$ for the spectral norm, the GP's interpolation weight renamed $u$; an imports listing at the start of "In code"; `G.eval()` and `G.train()` around the grid; Q1's follow-up corrected |

Smaller items also fixed: $C(G)$ convex "in $p_g$, treating the density itself as the variable"; BCE as an average; dates harmonized; the truncation trick's order (BigGAN popularized it first); R1 and the hinge loss written with the logit; the power-iteration error ratio explained; the JSD $= \lvert\theta\rvert\log 2$ derivation; the saturation ratio sentence (500 against 749 for one sample); the score check's covariance step; the guidance example's classes $\mathcal{N}(\pm 1, 1)$; a conditional-GAN listing; "all eight" printed from the run; `noise_part` in `sample_ddpm`.

### Technical reviewer: 9 high or medium findings, 22 low

Every printed number reproduced and every hidden assert passed on their machine (13 s for all 48 cells). Their "checked and found correct" list covers the optimal discriminator and JSD numbers, the generator-loss gradients, the WGAN and WGAN-GP settings, spectral normalization's numbers, the Dirac-GAN lemmas, DCGAN's parameter counts, IS and FID, the DDPM algebra, score matching, the guidance algebra, and every Common Mistake.

| # | Finding | What changed |
|---|---|---|
| 1 | Guidance doesn't *sample* $p(\mathbf{x} \mid \mathbf{c})^{1+w}/p(\mathbf{x})^w$, even with exact scores; that's only the target at each noise level | Section retitled "The distribution guidance aims at"; main-text caveat gives both reasons; caption and Q11 corrected; a new cell samples with exact scores (DDPM 1.95, DDIM 2.34 against the target's 1.54; both match the class at $w = 0$), with asserts |
| 2 | The Inception Score example is wrong | Fixed (as for the test reader) |
| 3 | Saturation explanation contradicts itself | Fixed (as for the test reader) |
| 4 | Nash argued with $C(G)$ | Fixed (as for the test reader) |
| 5 | FD and IS can't see the ring: a single Gaussian blob with the ring's mean and covariance beats every model on FD | Added a "one blob" row and a paragraph: FD and IS are fooled, recall too, only precision (0.01–0.03) catches it |
| 6 | The collapse demo doesn't show "decent precision, poor recall"; "land in between" doesn't hold for the GAN | Added a "one mode" row (precision 0.95–0.99, recall 0.11–0.14 across variants); bullets reworded to claims the asserts back |
| 7 | The clipping pile-up is mostly initialization | The clipped critic starts inside the box; still 90–98% near the bounds; caption and text say so |
| 8 | Q8's reason for coverage is wrong | Now the likelihood bound: maximum likelihood is mode-covering |
| 9 | "What came next" is dated: U-Net only, no flow matching | Backbone sentence, "beyond predicting the noise" box, "Where GANs stand today" and "In production" now mention transformers and flow matching / rectified flow, citing DiT, Lipman et al. and Esser et al. |
| 10 | R1 and hinge written with a probability | Written with the logit |
| 11 | "λ = 10 was tuned for images" | The paper used 10 everywhere; our failures are stated as ours |
| 12 | "It's Langevin dynamics" overstates | "Resembles", citing Ho et al., with the distinction from Langevin steps at one level |
| 13 | MNIST grid generated with dropout on | `G.eval()` / `G.train()` |
| 14 | DCGAN "follows `train_gan` line for line" would hit the shape bug | The note gives the two shape changes; a hidden check reproduces the error and the fix |
| 15 | Plain BCE on logits raises an error, not only a wrong loss | Bug-table row says both; a hidden check confirms both |
| 16 | Latent diffusion's saving is spatial | Added: 64 times fewer positions, attention by its square |
| 17 | DDIM "in 20 to 100 steps" | "Close in 50 to 100 steps, usable at 20" (DDIM paper, Table 1) |
| 18 | Classifier guidance scale "greater than 1" | "A tunable scale, often greater than 1" |
| 19 | Q5 "no equilibrium at all" | "No pure-strategy Nash equilibrium" |
| 20 | Clipping "estimates K·W1" | "At most $K \cdot W_1$", with when that's enough |
| 21 | Instability attributed to the reverse-KL result | Attributed to the separate heavy-tailed-updates result |
| 22 | The uniform-shift example isn't WGAN's Example 1 | The text now describes Example 1 (parallel segments, JSD $= \log 2$ for every $\theta \neq 0$) and how ours differs |
| 23 | FID is the *squared* Fréchet distance | "Squared Fréchet distance" throughout, defined once; the code section calls its number FD |
| 24 | "Not copies" needs a memorization caveat | One sentence citing Carlini et al. (2023), and a "nearest training images" item under Monitoring |
| 25 | Losses "look much the same" at 500 and 2,000 | Reworded to what holds across seeds (see Seed robustness) |
| 26 | Spectral normalization caveats | The reshaped-kernel caveat for convolutions; SAGAN, not BigGAN, put SN in the generator first |
| 27 | "Hundreds of times", "a second or two" | The ratio is printed from the run (about 1,000 to 2,300 across variants); "a few seconds" |
| 28 | Dirac narrative vs code; power-iteration order | Start at $(1, 0)$; one update order in text and code |
| 29 | "Image, video and audio" | Audio dropped; dates harmonized |
| 30 | Missing: KID, f-GAN, LSGAN, the density-ratio view, ADA | KID (earlier), f-GAN and LSGAN in a bullet, the density-ratio reading of $D^*$, and ADA in the debugging table, all cited |
| 31 | Nits: $-1.1635$ vs rounded inputs, `mean` in `sample_ddpm`, likelihood through the probability flow ODE, "true backward Gaussian", alt text | All fixed; $C(G)$ is now written as $2\,\mathrm{JSD} - \log 4$ with the computed value |

### Not adopted

- CLIP score, Fréchet distance on DINOv2 features, dynamic thresholding, negative prompts, GAN inversion and W-space editing, R3GAN, DiffAugment (reviewer #30): useful, but each needs a paragraph and a citation, and the chapter is already long. "In production" mentions prompt alignment and human preference ratings; ADA stands in for data-efficient GANs.
- Citing Bradley and Nakkiran (2024) for the guidance overshoot: not verified, and the chapter shows the effect in code instead.

## Open questions for the author

1. **Length.** The chapter is 82 printed pages because it covers diffusion in full depth as well as GANs. Diffusion could become its own chapter later; for now it's the "what came next" half, as the plan says.
2. **WGAN-GP's $\lambda = 1$.** The code uses 1 instead of the paper's 10, because 10 made about half our runs fail at our learning rate; the text says so. Fine, or would you rather match the paper and tune elsewhere?
3. **Common mistakes.** Seven boxes come from the notes; three (the diffusion target, guidance weight vs scale, comparing FIDs) are traps the notes don't contain, and the opener says so. Keep them?
4. **Two listings don't run** (MNIST training needs torchvision and a download; the torchmetrics FID needs Inception weights). Both are checked on random tensors in hidden cells.
5. **Products.** "In production" describes current image generators generically and names no product or model version. Should it name some (Stable Diffusion 3, Flux, SDXL-Turbo)?
6. **Mode collapse is provoked** with a tenfold smaller discriminator learning rate, because the balanced GAN never collapsed on the ring. The text says so.

## Author review (step 9)

Approved for merging by the author and merged into main on 31 Oct 2026, together with chapters 22–24. The questions above are still open.

## Author's answers to the open questions, 1 Jan 2027

Answered on the decision sheet that gathered every chapter's open questions (Claude artifact "Book decision sheet").

| Question | Answer | What changed |
|---|---|---|
| WGAN-GP penalty weight: 1 instead of 10 | Keep lambda = 1 with the current explanation only | Nothing; the chapter stays as it was. |
| Three mistake boxes not from the notes | Keep all ten boxes, with the opener as written | Nothing; the chapter stays as it was. |
| Name today's image generators in In production? | Keep the box generic, with no model names | Nothing; the chapter stays as it was. |
