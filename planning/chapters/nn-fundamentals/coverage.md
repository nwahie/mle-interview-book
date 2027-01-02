# Coverage: Neural network fundamentals: MLPs, activations & backpropagation (`nn-fundamentals`)

Every item from the notes must end up resolved: ✅ included (§) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id). See CLAUDE.md, steps 2 and 7.

## Errata to resolve

- [x] **E205** (fixed: training (plain SGD picks one index per step, eq-nn-fundamentals-sgd, with the update written out; a set of examples is a minibatch), mistakes) `c104` ⚠️ [medium] SGD step is incomplete/muddled: plain SGD samples **one** index $j\in\{1..n\}$ (with replacement) and updates $\theta := \theta - \alpha\nabla_\theta J^{(j)}(\theta)$; sampling a set of examples is mini-batch SGD (c105). The update rule itself is not written on this page.
- [x] **E206** (fixed: training (batch size as a trade-off: noise, hardware, learning rate; Keskar et al. 2017, Goyal et al. 2017; details -> dl-optimization), mistakes, Q4 follow-up) `c105` ⚠️ [medium] "Smaller the [batch] size better the results" → not a rule. Small batches give noisier gradients and sometimes better generalization, but they use the hardware poorly and may need a lower learning rate. Large batches are faster per epoch and need learning-rate scaling or warm-up. Batch size is a tuned trade-off.
- [x] **E207** (fixed: training (with replacement vs random reshuffling, pick one; Gurbuzbalaban et al. 2021; ceil(n/B) updates per epoch, 1,000 / 32 = 32), mistakes, Q4) `c105` ❓ The "regular SGD" loop mixes two schemes. One shuffles each epoch and sweeps the data in order (without replacement). The other samples $j$ at random with replacement (c104). Pick one. Also No. of minibatches $=\lceil n/B\rceil$.
- [x] **E1144** (fixed: activations (Swish/SiLU minimum -0.278 at -1.278, asserted; ELU range (-alpha, inf); max(alpha z, z) is leaky ReLU only for 0 < alpha < 1, typical 0.01, asserted), mistakes) `n044` ❓ Table details check out: Swish $x\sigma(x)$ has its minimum ≈ −0.2785 at $x\approx-1.278$; ELU's range is $(-\alpha,\infty)$. $\max(\alpha x, x)$ equals Leaky ReLU only for $0<\alpha<1$ (typically 0.01).
- [x] **E1145** (fixed: activations (GELU with its tanh approximation, SwiGLU paragraph -> transformers), losses (softmax as the output layer), vanishing (sigma' <= 1/4, tanh' <= 1, (1/4)^10, measured per layer)) `n044` 🕳️ For a transformer-heavy notebook the missing entries are GELU ($x\,\Phi(x)$, used in BERT/GPT), SwiGLU (gated Swish in Llama/PaLM feed-forward layers) and softmax for multi-class outputs. The quantitative reason for vanishing gradients is also missing: $\sigma'(x)\le 0.25$ and $\tanh'(x)\le 1$, so derivatives shrink as they are multiplied through deep sigmoid stacks.

## Outline (step 3)

The notes are three pages: CS229's opening of the deep-learning chapter (kernel models → models non-linear in both $\boldsymbol\theta$ and $\mathbf{x}$ → MSE → GD → SGD → minibatch SGD → a single ReLU neuron, c104–c105) and a pasted table of activation functions (n044). Everything else is bridge content. The chapter keeps the notes' order for the opening (why non-linear models, then the neuron), puts the training loop before backpropagation (so backprop answers "where do the gradients come from?"), and moves the activation table after the MLP so the reader knows where activations sit.

| Section | Content |
|---|---|
| header | why interviewers ask, objectives, prerequisites |
| `short` | the 60-second answer |
| `intuition` | XOR: no line separates it; hand-made features fix it; a two-unit ReLU network learns the features (Goodfellow et al.'s numbers); figure: input space → hidden space → boundary |
| `how` › `nonlinear` | linear model, fixed features / kernels ($\boldsymbol\theta^\top\phi(\mathbf{x})$), models non-linear in both; the notes' example; the neuron (ReLU, sigmoid = logistic regression); history box (McCulloch–Pitts, perceptron, XOR) |
| `how` › `mlp` | layers, notation, the forward pass (vector and batch form), a forward pass by hand, shapes, parameter counts, depth/width terms; why stacked linear layers collapse; the last layer is softmax regression on learned features (→ linear-models); `nn.Linear`/`nn.Sequential`/`nn.Module` |
| `how` › `activations` | what an activation needs; sigmoid, tanh, ReLU, leaky ReLU/PReLU, ELU, GELU, SiLU/Swish, softplus; derivatives; zero-centering; dying ReLU; figure (functions and derivatives); table; SwiGLU paragraph; which to use |
| `how` › `losses` | output layer + loss by target type (table); each is a negative log-likelihood; the gradient at the logits is prediction minus target (derivation); why not MSE on sigmoid outputs; logits into the loss (stability) |
| `how` › `training` | the notes' GD → SGD → minibatch; epochs, shuffling, with vs without replacement; $\lceil n/B\rceil$ updates per epoch; batch size as a trade-off; the PyTorch loop; non-convexity in one paragraph (→ dl-optimization) |
| `how` › `backprop` | why not finite differences; the chain rule; a computational graph by hand (figure); local rules for add, multiply, max, sigmoid; backprop for an MLP (derivation, matrix form, shapes); cost (backward ≈ 2× forward) and memory |
| `how` › `autodiff` | symbolic vs numeric vs automatic; forward mode (dual numbers, JVP) vs reverse mode (VJP), worked on one function (table); why training uses reverse mode; PyTorch autograd (graph, `grad_fn`, accumulation, `no_grad`, `detach`, non-scalar `backward`); custom `autograd.Function` (box) |
| `how` › `uat` | statement (Cybenko, Hornik, Leshno); ReLU construction in 1D (figure, error bound); what it doesn't promise; other universal approximators; deep narrow nets (box) |
| `how` › `depth` | the sawtooth (Telgarsky): $2k$ units deep vs $2^k$ shallow (figure, asserted piece counts); linear regions; Eldan–Shamir; compositional features; depth makes training harder |
| `how` › `vanishing` | product of per-layer factors; $\sigma' \leq 1/4$; per-layer gradient norms at initialization for sigmoid / tanh / ReLU (figure); exploding gradients; remedies as pointers; symmetry breaking in brief |
| `example` | backprop by hand on a 2-2-1 ReLU network with a sigmoid output and one example; one gradient step; checked in code (NumPy, finite differences, PyTorch) |
| `code` | NumPy MLP (forward, loss, hand-written backward); gradient check; minibatch SGD on a three-class spiral vs softmax regression (figure); the same network in PyTorch, gradients matched; PyTorch training loop with `DataLoader` |
| `practical` | parameter and FLOP counts, memory; sanity checks before training (loss at init $\approx \log K$, overfit one batch, gradient check); debugging NaN / stuck losses; input scaling; when an MLP is the right tool (tabular data vs GBDTs); In production (MLPs inside transformers, recommenders) |
| `compare` | MLP vs logistic/softmax regression vs kernel SVM vs gradient-boosted trees |
| `questions` | 12 graded questions |
| `mistakes` | errors from the notes and common code mistakes |
| `cheatsheet`, `reading` | |

## Atoms from the notes (step 2)

Status after drafting (step 7): ✅ included (section) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id).

| # | Page | Atom | Planned section | Status |
|---|---|---|---|---|
| A01 | c104 | Heading "Neural Nets": the topic starts here, after kernels | intuition, how › nonlinear || ✅ how › nonlinear (the chapter opens after kernels, as the notes do) |
| A02 | c104 | Kernel-based model on $\{x^{(i)}, y^{(i)}\}$: $h_\theta(x) = \theta^T\phi(x)$, linear in $\theta$, non-linear in $x$ through $\phi$ | how › nonlinear || ✅ how › nonlinear (linear model on fixed features; kernels -> kernels-svm) |
| A03 | c104 | "What if we want both parameter and $x$ to be non-linear?" | how › nonlinear || ✅ how › nonlinear |
| A04 | c104 | Example $h_\theta(x) = \sqrt{\theta_1^3 x_2 + \sqrt{\theta_5 - \theta_4 x^2}}$ (indices unclear): "more complex, learn intricate patterns" | how › nonlinear || ✅ how › nonlinear (shown as the book's own example, without naming the notes, with why an arbitrary formula is a poor model; the unclear indices are written x_2 and x_1) |
| A05 | c104 | Non-linear models: $x^{(i)} \in \mathbb{R}^d$, $y^{(i)} \in \mathbb{R}$, $h_\theta: \mathbb{R}^d \to \mathbb{R}$ | how › nonlinear || ✅ how › nonlinear |
| A06 | c104 | Cost function: MSE, $J(\theta) = \frac1n\sum_i (y^{(i)} - h_\theta(x^{(i)}))^2$ | how › nonlinear, losses || ✅ how › nonlinear (eq-nn-fundamentals-mse), losses (with and without the 1/2) |
| A07 | c104 | GD: $\theta := \theta - \alpha\nabla J(\theta) = \theta - \alpha\nabla_\theta\frac1n\sum_i J^{(i)}(\theta)$; "whole dataset" | how › training || ✅ how › training (written with the book's eta for the learning rate) |
| A08 | c104 | SGD hyperparameters: $\alpha$ and $n_{iter}$ | how › training || ✅ how › training |
| A09 | c104 | SGD step 1: initialize $\theta$ randomly | how › training, vanishing (symmetry) || ✅ how › training, how › vanishing (why not zero: symmetry breaking, asserted) |
| A10 | c104 | SGD step 2: for $i = 1..n_{iter}$, sample $j$ from $\{1..n\}$ "with replacement" and update $\theta$ (update rule not written) | how › training || 🛠 E205 how › training (one index per step, update written out), mistakes |
| A11 | c105 | Minibatch SGD ("alternative, deep learning"): for each epoch, shuffle; for each minibatch: forward, compute loss, backward pass, $W = W - \alpha \times$ gradients | how › training, code || ✅ how › training (the loop as a text listing), code (train() in NumPy; DataLoader loop in PyTorch) |
| A12 | c105 | Margin: "loop through minibatches of whole data"; "no replacement" | how › training || ✅ how › training (random reshuffling, no replacement within an epoch) |
| A13 | c105 | Number of minibatches $=$ number of samples / batch size | how › training || 🛠 E207 how › training (ceil(n/B)), Q4, mistakes |
| A14 | c105 | "Smaller the [batch] size, better the results" | how › training, mistakes || 🛠 E206 how › training (batch size is a trade-off), mistakes |
| A15 | c105 | Regular SGD: update $\theta$ at every iteration; for each epoch: shuffle, then for $1..n_{iter}$ select $j$ at random and update | how › training, mistakes || 🛠 E207 how › training (the two schemes; pick one), mistakes |
| A16 | c105 | "Essentially a neuron is": $x \in \mathbb{R}^d$, $y \in \mathbb{R}$, $h_\theta(x) = \mathrm{ReLU}(w^Tx + b)$, $w \in \mathbb{R}^d$, $b \in \mathbb{R}$ | how › nonlinear || ✅ how › nonlinear (eq-nn-fundamentals-neuron, worked numbers; sigmoid neuron = logistic regression) |
| A17 | c105 | To-do: "Revisit implementation of neural net!" | code || ✅ code (a NumPy MLP with hand-written backprop; the to-do itself is no longer quoted) |
| A18 | n044 | Table of activation functions (a pasted chatbot answer, dark mode): name, formula, range, pros, cons | how › activations || ✅ how › activations (redrawn as an own-words table, tbl-nn-fundamentals-activations, and a figure; the pasted chatbot table itself is not reproduced) |
| A19 | n044 | Sigmoid $1/(1+e^{-x})$, $(0,1)$; pros: outputs probabilities, good for a binary output layer; cons: vanishing gradients, not zero-centered | how › activations || ✅ how › activations (saturation, slope <= 1/4; zero-centering in a box; output layer and gates) |
| A20 | n044 | Tanh $(e^x - e^{-x})/(e^x + e^{-x})$, $(-1,1)$; pro: zero-centered; con: vanishing gradients | how › activations || ✅ how › activations (tanh = 2 sigma(2z) - 1, asserted) |
| A21 | n044 | ReLU $\max(0, x)$, $[0, \infty)$; pros: no vanishing gradient for positive inputs, cheap, sparse; cons: dying ReLU, not zero-centered | how › activations || ✅ how › activations (dying ReLU, sparsity asserted at init, subgradient at 0), Q6 |
| A22 | n044 | Leaky ReLU $\max(\alpha x, x)$, $(-\infty, \infty)$; pros: mitigates dying ReLU, cheap; cons: improvement not guaranteed, not zero-centered | how › activations || 🛠 E1144 how › activations (alpha < 1, PyTorch default 0.01 asserted), mistakes |
| A23 | n044 | ELU: $x$ for $x > 0$, $\alpha(e^x - 1)$ for $x \leq 0$; $(-\alpha, \infty)$; pros: mitigates dying ReLU, closer to zero-centered, smooth; con: costlier than ReLU | how › activations || 🛠 E1144 how › activations (range (-alpha, inf); smooth at 0 for alpha = 1) |
| A24 | n044 | Swish $x\,\sigma(x)$, range $\approx(-0.278, \infty)$; pros: non-monotonic, smooth, often performs well in deep networks; con: costlier than ReLU | how › activations || 🛠 E1144 how › activations (minimum -0.278 at z = -1.278, asserted; naming history in the fine-print box) |
| A25 | n044 | Red notes: the piecewise forms ($x$ / $\alpha x$; $x$ / $\alpha(e^x - 1)$; $x\cdot\frac{1}{1+e^{-x}}$) and $\sigma(x) = 1/(1+e^{-x})$ | how › activations || ✅ how › activations (piecewise forms in the table; sigma(x) defined) |

## Must add (not in the notes)

- [x] Why linear models fail on XOR, and how hidden units build features (fig-nn-fundamentals-xor, with Goodfellow et al.'s numbers, credited)
- [x] The MLP: notation, forward pass in vector and batch form, shapes, parameter counts; why stacked linear layers collapse; the last layer as softmax regression on learned features; `nn.Linear`, `nn.Sequential`, `nn.Module`
- [x] Activations beyond the table: derivatives (figure), saturation and zero-centering explained, dying ReLU, PReLU, GELU, SiLU, softplus, SwiGLU, softmax as an output layer
- [x] Output layers and losses (MSE, BCE, cross-entropy, multi-label); prediction minus target at the logits; passing logits for stability
- [x] The full SGD update; epochs with and without replacement; $\lceil n/B\rceil$; batch size as a trade-off; the PyTorch loop; non-convexity and permutation symmetry
- [x] Backpropagation: chain rule, computational graph worked by hand (figure), local rules, matrix form (derivation box, batch form, shape table), cost (backward ~2x forward, 6 FLOPs per parameter) and memory (checkpointing)
- [x] Automatic differentiation: symbolic vs numeric vs automatic, forward vs reverse mode by hand and in PyTorch (dual numbers), PyTorch autograd details, custom autograd.Function, gradient checking
- [x] NumPy MLP with hand-written backprop, gradient check (4,547 parameters), spiral training vs softmax regression (figure), the same network in PyTorch with matching gradients, DataLoader training
- [x] Universal approximation theorem, honestly (ReLU connect-the-dots construction with error bound, figure); why depth helps (tent map, piece counts asserted, Telgarsky, Eldan-Shamir, Montufar)
- [x] A first look at vanishing and exploding gradients: product of factors, measured per layer for sigmoid/tanh/ReLU (figure); remedies as pointers; symmetry breaking

## Audit (step 7)

All 25 atoms resolved: 18 ✅ included, 7 🛠 corrected (E205, E206, E207, E1144), 0 🔀 moved, 0 ✂️ cut. All five E-ids resolved. Nothing from the notes was dropped. The pasted activation table (n044) is an AI-assistant answer, so every entry was re-derived or checked (ranges, minima and defaults are asserted in code) and rewritten in the book's own words.
