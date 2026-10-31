# Coverage: Convolutional networks, architectures, transfer learning & detection (`cnn`)

Every item from the notes must end up resolved: ✅ included (§) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id). See CLAUDE.md, steps 2 and 7.

## Errata to resolve

- [x] **E401** (fixed: see the atoms marked E401) `d029` ⚠️ [medium] "Localization – combining extracted local patterns to a global pattern" → the concept is *hierarchy from many stacked layers*: deeper layers compose local features into larger, more global ones as the receptive field grows. "Localization" in CV means locating an object (bounding box), so the label is misleading.
- [x] **E402** (fixed: see the atoms marked E402) `d029` 🕳️ Siamese training loss not named. The embedding distance feeds a **contrastive loss** (pull same-identity pairs together, push different pairs at least a margin apart) or a **triplet loss** (anchor/positive/negative with margin). At test time a distance threshold decides the match: one-shot verification, e.g. FaceNet.
- [x] **E403** (fixed: see the atoms marked E403) `d029` ⚠️ [medium] $\sum_{j=1}^{9} w_j x_j$ covers only a single-channel input and no bias. In general one output element is $\sum_{c}\sum_{j} w_{c,j}\,x_{c,j} + b$ over a $k\times k\times C_{\text{in}}$ patch, then a nonlinearity. d030 counts the bias but only for $C_{\text{in}}=1$.
- [x] **E404** (fixed: see the atoms marked E404) `d030` ⚠️ [medium] Output-size formula needs a floor: $O = \left\lfloor \frac{W-K+2P}{S} \right\rfloor + 1$. Example: $W=6, K=3, P=0, S=2$ gives $\lfloor 1.5\rfloor+1 = 2$. (The parameter count, $8\cdot5\cdot5\cdot1 + 8 = 208$, is right.)
- [x] **E405** (fixed: see the atoms marked E405) `d030` ⚠️ [medium] Invariance claims are muddled. Convolution is translation-**equivariant** (shift the input → the feature map shifts). Approximate translation **invariance** comes from pooling/striding, the receptive field growing with depth, and global pooling. CNNs are not inherently scale- or rotation-invariant, and depth alone does not make them so: that robustness comes mainly from data augmentation (random resized crops, rotations) or multi-scale designs (image pyramids, FPN). Strided CNNs are not even perfectly shift-invariant, because of aliasing (Zhang 2019).
- [x] **E406** (fixed: see the atoms marked E406) `d031` ⚠️ [high] Update sign: $w := w + \frac1n(\dots)$ → gradient descent is $w := w - \eta\,(\dots)$. With "+" this is gradient *ascent*, and the learning rate is missing.
- [x] **E407** (fixed: see the atoms marked E407) `d031` ⚠️ [medium] The exact gradient of a shared weight is the **sum** over every position that uses it, $\partial L/\partial w = \sum_{k=1}^{n}\partial L/\partial w^{(k)}$. This is what autograd accumulates. The $1/n$ average only rescales the learning rate. $n$ is the number of output positions the kernel visits ($H_{out}\times W_{out}$), not a number of "strides".
- [x] **E408** (fixed: see the atoms marked E408) `d031` ⚠️ [medium] The matrices are written side by side, which reads as a matrix product, and the result is a matrix of products. Cross-correlation at one location is the **sum** of the elementwise products, $\sum_{p,q} W_{p,q}X_{p,q}$ (a scalar), after which the kernel slides. Convolution first flips the kernel by 180°: $\sum_{p,q} W_{p,q}X_{4-p,\,4-q}$ for a 3×3 kernel.
- [x] **E409** (fixed: see the atoms marked E409) `d031` ⚠️ [medium] The input matrix skips "d" (a b c / e f g / h i j), but the convolution result uses $(6)\times d$ and $(5)\times e$. For the matrix as drawn, the pairs should be $(5)\times f$ and $(6)\times e$. With the intended a–i lettering (a b c / d e f / g h i), the products shown are correct.
- [x] **E410** (fixed: see the atoms marked E410) `d032` ⚠️ [medium] Self-supervised face example. (1) "Detect faces" is detection, while the margin says recognition: they are different tasks. (2) Using an original and a distorted copy of the *same* image as a positive pair is contrastive SSL (SimCLR, MoCo). It needs negatives (other images), or BYOL/SimSiam-style predictor + stop-gradient, to avoid representational collapse. It also learns invariance to the augmentations, not to differences between *photos* of the same person (pose, age, lighting). So it is pretraining: identity recognition still needs identity-labelled pairs/triplets or fine-tuning.
- [x] **E411** (fixed: see the atoms marked E411) `d032` 🕳️ Multi-label setup: pair the per-label sigmoids with per-label binary cross-entropy (`BCEWithLogitsLoss`) and pick per-label decision thresholds. Softmax + categorical CE is only for mutually exclusive classes.
- [x] **E412** (fixed: see the atoms marked E412) `d033` ⚠️ [high] The reasoning for spatial dropout is backwards. Because neighbouring activations in a feature map are strongly correlated, dropping individual pixels is *ineffective*: the neighbours carry the same information, so i.i.d. dropout barely regularizes and mostly just lowers the effective learning rate (Tompson et al. 2015, who introduced SpatialDropout). Dropping pixels does not "destroy the learned pattern". Zeroing whole channels removes the information and forces redundancy across channels. The second bullet is right.
- [x] **E413** (fixed: see the atoms marked E413) `d033` ⚠️ [medium] "instead of individual weights inside kernel" → (spatial) dropout drops **activations**, not weights. Regular dropout zeroes individual activations (feature-map elements); dropping weights is DropConnect. `nn.Dropout2d` zeroes whole channels of the activation tensor.
- [x] **E414** (fixed: see the atoms marked E414) `d033` ⚠️ [medium] Same padding $P=(K-1)/2$ needs odd $K$ as well as $S=1$; even kernels need asymmetric padding. The output-size formula again lacks the floor, $\lfloor\cdot\rfloor$ (see d030).
- [x] **E415** (fixed: see the atoms marked E415) `d034` ⚠️ [high] VGG-16 has ≈ **138M** parameters (138,357,544), not ~125M. About 103M of them sit in the first fully connected layer (25088×4096): a common interview point about where VGG's size comes from.
- [x] **E416** (fixed: see the atoms marked E416) `d034` ⚠️ [medium] "γ & β & μ & σ calculated over N×H×W": only μ and σ² are *computed* (per channel, over N×H×W of the mini-batch). γ and β are *learned* per-channel parameters, which is why there are 2C trainable parameters. Also missing: BN keeps running mean/variance buffers (2C non-trainable) used at inference.
- [x] **E417** (fixed: see the atoms marked E417) `d034` ⚠️ [medium] PyTorch class names are `nn.Conv2d` and `nn.BatchNorm2d` (lower-case "d"). `nn.Conv2D`/`nn.BatchNorm2D` would raise an AttributeError. VGG's 2×2 max-pool uses stride 2.
- [x] **E418** (fixed: see the atoms marked E418) `d035` ⚠️ [high] ResNet-34 has ≈ **21.8M** parameters, not ~35M (ResNet-50 ≈ 25.6M; ResNet-101 ≈ 44.5M).
- [x] **E419** (fixed: see the atoms marked E419) `d035` ⚠️ [medium] VGG-16 blocks do not all have three convs: the conv counts per block are 2, 2, 3, 3, 3 (13 conv + 3 FC = 16 weight layers). Five blocks of three convs would be 15 conv layers. Also `forward` needs `self` (`def forward(self, x)`), and the PyTorch names are `nn.Conv2d`, `nn.MaxPool2d`, `nn.AdaptiveAvgPool2d`.
- [x] **E420** (fixed: see the atoms marked E420) `d035` ⚠️ [medium] `AdaptiveAvgPool2d` does not add padding. For each output cell it averages over an input window from $\lfloor iH_{in}/H_{out}\rfloor$ to $\lceil (i+1)H_{in}/H_{out}\rceil$, so it effectively adapts kernel size and stride (windows may overlap) to hit the requested output size.
- [x] **E421** (fixed: see the atoms marked E421) `d035` ⚠️ [medium] Motivation: the ResNet paper (He et al. 2015) targets the **degradation problem**: deeper *plain* nets get higher *training* error even though BatchNorm already keeps gradients healthy. Residual blocks make an identity mapping easy to represent (learn $\mathcal{F}(x)=H(x)-x$, push weights to 0), and the identity path also gives gradients a direct route. "Vanishing gradients" alone is the folk explanation.
- [x] **E422** (fixed: see the atoms marked E422) `d036` ⚠️ [medium] "$\sigma(a^l) = a^l$" only holds because $\sigma$ here is **ReLU** and $a^l \ge 0$ (it is already a ReLU output). That is the real reason the addition comes before the final ReLU. For sigmoid/tanh, $\sigma(a)\neq a$. Using the symbol σ (usually sigmoid) obscures this.
- [x] **E423** (fixed: see the atoms marked E423) `d036` ⚠️ [medium] The expanded equation drops the BatchNorm drawn in the figure. With BN, $z^{l+2} = \mathrm{BN}(W^{l+2}a^{l+1})$ and the conv bias is redundant. The identity argument needs BN's γ (and β) → 0, not just $W, b \to 0$.
- [x] **E424** (fixed: see the atoms marked E424) `d036` 🕳️ How the projection shortcut matches shapes: a **1×1 conv with stride 2** (+ BN) that halves H×W and changes the channel count to match the main path (ResNet "option B"). Option A was a parameter-free stride-2 identity with zero-padded extra channels.
- [x] **E425** (fixed: see the atoms marked E425) `d037` ⚠️ [medium] "take avg. weights across whole feature map" → GAP averages the **activations** (feature-map values) over H×W, giving one number per channel. It has no weights.
- [x] **E426** (fixed: see the atoms marked E426) `d037` ⚠️ [medium] "No. of channels = no. of classes" describes Network-in-Network's design only: the last conv emits one map per class, then GAP → softmax. Modern CNNs (ResNet, Inception, EfficientNet) use GAP → a single small linear layer ($C\times K$), so the channel count need not equal the class count.
- [x] **E427** (fixed: see the atoms marked E427) `d037` ❓ "eliminating those parameters can affect the accuracy": the usual finding is the opposite emphasis. GAP removes most head parameters, acts as a structural regularizer (less overfitting), makes the net input-size-agnostic and enables CAM-style localization, typically with little or no accuracy loss.
- [x] **E428** (fixed: see the atoms marked E428) `d038` ⚠️ [medium] A conv whose kernel covers the whole feature map is *exactly* an FC layer. It has the **same** parameter count ($C_{in}\cdot H\cdot W\cdot C_{out}$), not fewer. Any saving in this example comes from first shrinking the channels to `num_classes` with the 3×3 conv. Worth adding why one does this: the network becomes fully convolutional, so on larger inputs it outputs a spatial map of class scores in one pass (OverFeat, FCN).
- [x] **E429** (fixed: see the atoms marked E429) `d039` ⚠️ [high] `model.classifier[0].requires_grad = True` does **not** unfreeze the layer. It sets a plain Python attribute on the `nn.Linear` module, and its weight/bias Parameters keep `requires_grad=False`. So as written only the new `classifier[6]` trains. Fix: `model.classifier[0].requires_grad_(True)` (note the trailing underscore), or `for p in model.classifier[0].parameters(): p.requires_grad = True`.
- [x] **E430** (fixed: see the atoms marked E430) `d039` ⚠️ [medium] `pretrained=True` has been deprecated since torchvision 0.13 → `torchvision.models.vgg16(weights=torchvision.models.VGG16_Weights.IMAGENET1K_V1)` (or `.DEFAULT`). With those weights, `weights.transforms()` gives the matching preprocessing that d038 asks for.
- [x] **E1136** (fixed: see the atoms marked E1136) `n041` ⚠️ [medium] The slide pairs "Predicts class probabilities" with x, y, w, h trained on MSE, and both purple bullets say MSE → a localization net has two heads: class probabilities trained with cross-entropy, and box regression trained with MSE / smooth-L1 (modern detectors use IoU-based losses such as GIoU). Only the box head uses MSE.
- [x] **E1137** (fixed: see the atoms marked E1137) `n041` ❓ "Co-DETR … at 67%", "Fast RCNN etc at ~42%": these are COCO box AP averaged over IoU 0.50:0.95, not accuracy. Co-DETR (ViT-L) reports 66.0 AP on test-dev. The original Fast R-CNN gets only 19.7 AP on COCO; ≈42 AP is Faster R-CNN + FPN with a ResNet-101 backbone (Detectron2). Fast R-CNN ≠ Faster R-CNN.
- [x] **E1138** (fixed: see the atoms marked E1138) `n041` ❓ "123k images" = COCO 2017 train (118k) + val (5k), 80 object categories; the full release including test images is larger (~330k images).
- [x] **E1139** (fixed: see the atoms marked E1139) `n041` 🕳️ What "classification metrics" means for detection: per-class precision–recall. A prediction is a TP if its class matches and IoU ≥ threshold. AP = area under the P–R curve; mAP = mean over classes (for COCO, also over IoU 0.50:0.95). A missed person lowers recall; a wrong class or a duplicate box is an FP. For boxes $A, B$: $\text{IoU} = \frac{|A\cap B|}{|A|+|B|-|A\cap B|}$.
- [x] **E1140** (fixed: see the atoms marked E1140) `n042` ⚠️ [medium] "IoU threshold → 0.6" → the common TP threshold is 0.5 (PASCAL VOC, "AP50"). COCO's primary metric averages AP over thresholds 0.50:0.05:0.95. Any threshold is a convention. A TP also needs the correct class and must not match a ground truth that is already matched.
- [x] **E1141** (fixed: see the atoms marked E1141) `n042` 🕳️ Why N is so large, and what removes the excess. YOLO predicts boxes densely: every grid cell × anchors × scales, e.g. YOLOv5 at 640 px gives $(80^2 + 40^2 + 20^2)\times 3 = 25{,}200$ candidates. Low-confidence boxes are thresholded and overlapping duplicates removed by non-maximum suppression (NMS). "Not the best" is era-dependent: recent YOLO versions come close to two-stage/transformer detectors in accuracy at much lower latency.
- [x] **E1142** (fixed: see the atoms marked E1142) `n043` ⚠️ [medium] "Feature map size = 80x80 which is divided into smaller grids (8x8) size" → the 80×80 output *is* the grid (6,400 cells), and each cell predicts the 85 values. Each cell covers an 8×8-pixel patch of a 640×640 input (stride 8). YOLOv5 actually predicts 3 anchors per cell, so 80×80×(3·85), plus coarser 40×40 and 20×20 heads.
- [x] **E1143** (fixed: see the atoms marked E1143) `n043` ⚠️ [medium] "confidence = IoU score" → confidence is objectness. In YOLOv1 its training target is $\Pr(\text{object})\times\text{IoU}^{truth}_{pred}$, but at inference it is predicted (there is no ground truth to compute an IoU against). The class-specific score = confidence × class probability. The "85 labels" are 80 class scores + 4 box coordinates + 1 objectness, not labels.

## Outline (step 3)

The notes run: CNN basics (Siamese network, sparse connectivity, parameter sharing, the kernel as a sliding feature detector) → output size and parameter count → invariance and pooling → cross-correlation vs convolution → backprop with shared weights → architectures by name, multi-channel convolution, multi-label outputs, self-supervised faces → padding, valid and same → spatial dropout → BatchNorm2d → VGG-16 (count and code) → ResNet (skip connections, the identity argument, projection shortcuts) → strided convolutions instead of pooling → global average pooling → FC as convolution → transfer learning and fine-tuning in PyTorch. A separate notebook (n041–n043) adds object detection: localization heads, COCO, IoU, the TP threshold, YOLO's motivation and its output tensor.

The chapter keeps that order for the basics, but gathers the arithmetic (output size, parameters, FLOPs, receptive field) into one place, puts the matrix view and backprop together, and moves the architecture tricks (strided convolutions, GAP, 1×1 and depthwise convolutions) before the architecture line that uses them. Siamese networks and self-supervised faces move to the transfer-learning section, where embeddings belong. Detection and segmentation close the chapter.

| Section | Content |
|---|---|
| header | why interviewers ask, objectives, prerequisites |
| `short` | the 60-second answer |
| `intuition` | an MLP on a 224×224 photo (150M weights in one layer, a cat learned separately at every position); a 3×3 edge detector slid over an 8×8 digit (figure: two kernels, two feature maps); the three ideas: local connections, shared weights, a hierarchy of features |
| `how` › `conv` | one output by hand (single channel); multi-channel inputs and many filters; the general formula with bias; PyTorch shapes (N, C, H, W) and (C_out, C_in, K, K); cross-correlation vs convolution (flip; PyTorch; why it doesn't matter for learning) |
| `how` › `arithmetic` | output size with floor, padding, stride, dilation; valid and same (odd K); PyTorch `padding="same"`; checked against PyTorch on a grid |
| `how` › `params` | parameter count (208; 2,359,808), FC comparison, BatchNorm2d's 2C parameters and 2C buffers; MACs and FLOPs; where memory and compute go |
| `how` › `receptive-field` | the recurrence with jumps; 3×3 stacks (VGG's argument); VGG-16's 196/212; measured with gradients; effective receptive field (box) |
| `how` › `im2col` | a convolution as a sparse, weight-shared matrix (1D and 2D); im2col and GEMM; other algorithms (box) |
| `how` › `backprop` | gradient of a shared weight = sum over positions; the update with a minus sign and a learning rate; 1/n only rescales; input gradient = transposed convolution (→ autoencoders-vae) |
| `how` › `pooling` | max and average pooling, no parameters, backprop through max; strided convolutions instead (All-Conv Net); global average pooling (one number per channel; NIN vs GAP + linear); adaptive pooling windows |
| `how` › `equivariance` | translation equivariance (exact, in code); invariance from pooling and GAP; aliasing; no built-in rotation or scale invariance; augmentation |
| `how` › `1x1` | 1×1 convolutions (channel mixing, bottlenecks); depthwise-separable convolutions and the cost ratio; grouped convolutions |
| `how` › `anatomy` | a CNN end to end: conv-BN-ReLU blocks, downsampling, channels up as H×W goes down; heads: flatten + FC, GAP + linear, FC as convolution (same parameters; fully convolutional networks); multi-label outputs |
| `how` › `architectures` | LeNet, AlexNet, VGG, GoogLeNet/Inception, ResNet (degradation, identity, BN, projection shortcuts, bottlenecks), MobileNet, EfficientNet; DenseNet, ResNeXt, SENet (box); ConvNeXt and ViT → transformers; table |
| `how` › `transfer` | why features transfer; feature extraction vs fine-tuning; what to freeze; lower learning rates; BatchNorm with small batches; preprocessing; the `requires_grad` trap; embeddings, Siamese networks, contrastive and triplet losses, self-supervised pretraining |
| `how` › `detection` | classification vs localization vs detection; two heads and their losses; IoU; sliding windows → R-CNN → Fast → Faster R-CNN (RPN, anchors); one-stage: YOLO, SSD, RetinaNet; YOLO's output tensor; NMS; evaluation: matching, PR curves, AP, mAP, COCO AP; DETR (→ transformers) |
| `how` › `segmentation` | semantic vs instance; FCN (convolutionalized classifier, upsampling, skips); U-Net; dilated convolutions; mIoU and Dice |
| `example` | by hand: a 5×5 input and a 3×3 edge kernel (valid, same, stride 2), a max pool, parameter count, receptive field, IoU; checked in code |
| `code` | NumPy convolution (loops and im2col) vs `F.conv2d`; a tiny CNN on digits vs an MLP, with shifted test images; VGG-16 and ResNet-18 from formulas and in plain PyTorch (meta device; FLOPs); IoU, NMS and AP from scratch; transfer learning on digits (runnable) and with torchvision (shown, not run) |
| `practical` | design defaults; preprocessing; compute and memory; debugging (overfit one batch, visualize, CAM); spatial dropout (→ dl-regularization); multi-label; CNN or ViT |
| `compare` | MLP vs CNN vs ViT; architectures; detectors |
| `questions` | 12 graded questions |
| `mistakes` | errors from the notes worth teaching |
| `cheatsheet`, `reading` | |

## Atoms from the notes (step 2)

Status after drafting (step 7): ✅ included (section) · 🔀 moved (→ chapter) · ✂️ cut (reason) · 🛠 corrected (E-id).

| # | Page | Atom | Planned section | Status |
|---|---|---|---|---|
| A001 | d029 | Section title: CNN | intuition | ✅ chapter title; intuition |
| A002 | d029 | Figure: Siamese network: image 1 and image 2 through the same CNN backbone, two embeddings, a distance trained as the loss | transfer | ✅ how › transfer (one backbone, two embeddings, a distance, in words) |
| A003 | d029 | Siamese use: face and signature similarity (recognition) | transfer | ✅ how › transfer (signature and face verification; one-shot with a threshold) |
| A004 | d029 | Sparse connectivity: one feature-map element connects to a small patch of pixels, unlike a fully connected layer | intuition, im2col | ✅ intuition (idea 1), how › im2col (the zeros of the matrix) |
| A005 | d029 | Parameter sharing: the same kernel weights are used across patches | intuition, im2col | ✅ intuition (idea 2), how › im2col (the repeated entries) |
| A006 | d029 | "Localization": combining local patterns into a global pattern | intuition, receptive-field | 🛠 E401 intuition (idea 3 is named a hierarchy of features; "localization" is kept for finding boxes, how › detection) |
| A007 | d029 | Weight sharing: a feature detector (kernel) slides over the image to produce a feature map | intuition, conv | ✅ intuition (fig-cnn-edges), how › conv |
| A008 | d029 | A 3×3 kernel of learnable weights $w_1, \dots, w_9$ | conv | ✅ how › conv (one output by hand) |
| A009 | d029 | Figure: a digit 5, a 3×3 patch sliding; $\sum_j w_j x_j$ gives one feature-map cell ("3×3 → 1"), the next patch the next cell | intuition, conv | ✅ intuition (fig-cnn-edges, redrawn with a T and two kernels), how › conv |
| A010 | d029 | Formula $\sum_{j=1}^{9} w_j x_j$, $x_j$ a pixel value in the patch | conv | 🛠 E403 how › conv (channels and bias: eq-cnn-conv) |
| A011 | d029 | Rationale: an edge detector good in one patch is good everywhere; each kernel detects one feature | intuition | ✅ intuition (weight sharing) |
| A012 | d030 | Output size $O = (W - K + 2P)/S + 1$ ($W$ input width, $K$ kernel, $P$ padding, $S$ stride) | arithmetic | 🛠 E404 how › arithmetic (floor, eq-cnn-out-size; W = 6 example), mistakes |
| A013 | d030 | Height and width are the same (square case) | arithmetic | ✅ how › arithmetic (the same formula gives the height) |
| A014 | d030 | Parameter count: 8 kernels of 5×5 on 1 channel: $8 \times 5 \times 5 \times 1 + 8 = 208$ | params | ✅ how › params (worked), code (asserted) |
| A015 | d030 | "Pretty small compared to fully connected" | params | ✅ how › params (3.6 million for the dense layer vs 208) |
| A016 | d030 | CNNs are not really invariant to scale, rotation, translation | equivariance | 🛠 E405 how › equivariance |
| A017 | d030 | Figure: a small 5 and a larger, shifted 5 map to different feature-map positions; "invariant to some scale but not totally" | equivariance | 🛠 E405 how › equivariance, code (fig-cnn-digits: digits moved by one or two pixels) |
| A018 | d030 | Deeper networks with many convolutions become more and more invariant to scale and translation | equivariance | 🛠 E405 how › equivariance (depth doesn't add rotation or scale invariance; augmentation does), mistakes |
| A019 | d030 | Pooling layers help with local invariance | pooling, equivariance | ✅ how › pooling, how › equivariance |
| A020 | d030 | Pooling window (3×3) and stride are hyperparameters; no learnable parameters | pooling | ✅ how › pooling (no parameters, asserted) |
| A021 | d031 | Cross-correlation and convolution are the original concepts the names come from | conv | ✅ how › conv |
| A022 | d031 | Cross-correlation: kernel and patch multiplied position by position | conv, example | 🛠 E408, E409 how › conv (a sum of products; the a-i lettering) |
| A023 | d031 | Convolution: the kernel flipped by 180° | conv, example | 🛠 E408, E409 how › conv, example (the flip negates this kernel's output) |
| A024 | d031 | PyTorch computes cross-correlation but calls it convolution | conv | ✅ how › conv (asserted against PyTorch and SciPy) |
| A025 | d031 | Backprop in CNNs: the multivariable chain rule plus a weight-sharing constraint | backprop | ✅ how › backprop |
| A026 | d031 | $\partial l/\partial w_1$ as a sum of two chain-rule paths through $a_1$ and $a_2$; same weight, different activations | backprop | ✅ how › backprop (three paths in a 1-D example, checked against autograd) |
| A027 | d031 | Update $w := w + \frac{1}{n}(\partial l/\partial w_1 + \partial l/\partial w_2 + \dots)$ | backprop | 🛠 E406, E407 how › backprop (minus sign, learning rate, a sum), mistakes |
| A028 | d031 | "A kernel moves 10 strides so $n = 10$" | backprop | 🛠 E407 how › backprop (n = H_out x W_out output positions) |
| A029 | d031 | The weights are the same but their gradients differ | backprop | ✅ how › backprop |
| A030 | d032 | Common architectures: ResNet, Inception, AlexNet, VGG | architectures | ✅ how › architectures |
| A031 | d032 | Color input: 3 channels, so the kernel has 3 channels; summed into one feature map | conv | ✅ how › conv (color images and many filters) |
| A032 | d032 | Multi-label: a meme-harm classifier (race, disability, religion, gender); softmax forces a sum of 1, so use sigmoids | anatomy, practical | 🛠 E411 how › anatomy (one sigmoid per label, BCEWithLogitsLoss, per-label thresholds; the example is photo tags instead of meme categories) |
| A033 | d032 | Self-supervised face model: a Siamese network on an original and a distorted image | transfer | 🛠 E410 how › transfer (Going deeper: self-supervised pretraining: SimCLR's negatives, BYOL/SimSiam; pretraining, not recognition) |
| A034 | d033 | Padding controls the output size; added before the convolution | arithmetic | ✅ how › arithmetic |
| A035 | d033 | Figure: a 4×4 input with a one-cell border of zeros that the kernel then slides over | arithmetic | ✅ how › arithmetic (fig-cnn-padding: valid, same, stride 2, dilation) |
| A036 | d033 | (1,1,1,1) padding notation; padded cells are zeros | arithmetic | ✅ how › arithmetic (F.pad's order, asserted) |
| A037 | d033 | $O = (I + 2P - K)/S + 1$ | arithmetic | 🛠 E414 how › arithmetic (floor) |
| A038 | d033 | Valid convolution: no padding, the map shrinks | arithmetic | ✅ how › arithmetic |
| A039 | d033 | Same convolution: output size = input size; $P = (K - 1)/2$ if $S = 1$ | arithmetic | 🛠 E414 how › arithmetic (odd k; even kernels pad asymmetrically; padding="same" only for stride 1, asserted) |
| A040 | d033 | Spatial dropout drops entire feature maps instead of "individual weights inside kernel" | practical | 🛠 E413 practical (activations, not weights; nn.Dropout2d), mistakes |
| A041 | d033 | Why: pixels within a map are highly correlated, so dropping them destroys the learned pattern | practical | 🛠 E412 practical (dropped pixels are recoverable from neighbors), mistakes |
| A042 | d033 | Dropping whole channels forces redundancy across channels | practical | ✅ practical |
| A043 | d033 | Heading also names BatchNorm (covered on d034) | params | ✅ how › params (BatchNorm2d) |
| A044 | d034 | BatchNorm2d on $[N, C, H, W]$: per channel, $\gamma, \beta, \mu, \sigma$ over $N \times H \times W$ | params | 🛠 E416 how › params (mean and variance computed per batch; gamma, beta learned; running buffers) |
| A045 | d034 | Six channels give 12 extra parameters | params | ✅ how › params (2C; asserted for 192 channels) |
| A046 | d034 | Code: `nn.Conv2D(3, 192, kernel_size=5)`, `nn.BatchNorm2D(192)`: 192 $\gamma$ and 192 $\beta$ | params, code | 🛠 E417 how › conv (nn.Conv2d, asserted), how › params (with bias=False: 14,400 + 384) |
| A047 | d034 | VGG-16 has ~125M parameters | architectures, code | 🛠 E415 how › architectures (138,357,544; fig-cnn-vgg), code (asserted), mistakes |
| A048 | d034 | VGG-16 is very large and slow | architectures | ✅ how › architectures (15.5 billion multiply-adds) |
| A049 | d034 | Simple design: 3×3 convs, stride 1, same padding, 2×2 max pooling | architectures | 🛠 E417 how › architectures (2 x 2 max pooling with stride 2) |
| A050 | d034 | conv3-512: $(3 \times 3 \times 512) \times 512 + 512$ | params, architectures | ✅ how › params (2,359,808, asserted) |
| A051 | d034 | General formula $(K_H \times K_W \times C_{in}) \times C_{out}$ (+ bias) | params | ✅ how › params (eq-cnn-params) |
| A052 | d035 | VGG code: 5 blocks, each three conv–ReLU pairs and a max pool | architectures, code | 🛠 E419 how › architectures (blocks of 2, 2, 3, 3, 3), code (vgg16 builder), mistakes |
| A053 | d035 | Fully connected block: Linear, ReLU, Dropout, Linear, ReLU, Dropout, Linear | architectures, code | ✅ code (vgg16 builder) |
| A054 | d035 | `forward`: blocks 1–5, avgpool, flatten with `x.view(x.size(0), -1)`, logits | code | 🛠 E419 code (nn.Sequential builder; nn.Flatten) |
| A055 | d035 | `nn.AdaptiveAvgPool2d((h, w))` forces the output size; "adds extra padding or stride" | pooling | 🛠 E420 how › pooling (Going deeper: adaptive windows, no padding, asserted) |
| A056 | d035 | ResNet: deeper networks bring vanishing/exploding gradients; residual connections improve the flow | architectures | 🛠 E421 how › architectures (the degradation problem), questions (Q7), mistakes |
| A057 | d035 | ResNet-34 has ~35M parameters | architectures, code | 🛠 E418 how › architectures (21.8 million), code (21,797,672 asserted), mistakes |
| A058 | d035 | Figure: residual block $x$ → weight layer → ReLU → weight layer → ⊕ → ReLU, skip connection, $f(x) + x$; weight layers "like CNN, Linear" | architectures | ✅ how › architectures (fig-cnn-resblock, redrawn) |
| A059 | d036 | Figure: residual block with BN: Conv → BN → ReLU → Conv → BN → ⊕ → ReLU, with $z^{l+1}, a^{l+1}, z^{l+2}$ labels | architectures | ✅ how › architectures (fig-cnn-resblock, left panel; equations) |
| A060 | d036 | The addition comes before the ReLU because the input is already activated | architectures | ✅ how › architectures |
| A061 | d036 | $a^{l+2} = \sigma(z^{l+2} + a^l) = \sigma(a^{l+1} W^{l+2} + b^{l+2} + a^l)$ | architectures | 🛠 E422, E423 how › architectures (BatchNorm in the branch; ReLU) |
| A062 | d036 | If $W, b \to 0$, the block becomes the identity: $\sigma(a^l) = a^l$ | architectures | 🛠 E422, E423 how › architectures (BatchNorm's gamma and beta go to zero; ReLU of a non-negative input), mistakes |
| A063 | d036 | $z^{l+2}$ and $a^l$ need the same shape, so same convolutions; e.g. 255×255 | architectures | ✅ how › architectures (the shapes must match) |
| A064 | d036 | But CNNs shrink H×W and grow channels, so the plain skip can't work there | architectures, anatomy | ✅ how › anatomy (halve H and W, double the channels), how › architectures |
| A065 | d036 | Projection shortcut: Conv2d–BN on the skip path "to reduce the size" | architectures | 🛠 E424 how › architectures (1 x 1 stride-2 convolution + BatchNorm; option A), fig-cnn-resblock (middle), code (BasicBlock) |
| A066 | d036 | Code: `shortcut = x`; `x = self.conv1(x)`; `relu(x + shortcut)`; no conv or BN on the skip | architectures, code | ✅ code (BasicBlock: identity shortcut when shapes match, projection otherwise) |
| A067 | d037 | Replace max pooling with stride-2 convolutions: "learnable pooling" | pooling | ✅ how › pooling (the All Convolutional Net) |
| A068 | d037 | Figure: Conv s=1 → MaxPool (crossed out) → Conv s=1, replaced by Conv s=2; "halving effect same" | pooling | ✅ how › pooling (in words), fig-cnn-padding (stride 2) |
| A069 | d037 | Replace fully connected layers with global average pooling | pooling, anatomy | ✅ how › pooling, how › anatomy |
| A070 | d037 | Figure: feature maps → FC1 → FC2 → classes; FC layers add many parameters | pooling, anatomy | ✅ how › pooling (VGG's 123.6 million dense parameters), fig-cnn-vgg |
| A071 | d037 | Figure: GAP: one feature map per class, averaged to one value | pooling | ✅ how › pooling (Network in Network's design) |
| A072 | d037 | Assumption: number of channels = number of classes | pooling | 🛠 E426 how › pooling (NIN only; modern networks add a linear layer), mistakes |
| A073 | d037 | "Take avg. weights across whole feature map" | pooling | 🛠 E425 how › pooling (averages activations; no weights), mistakes |
| A074 | d037 | PyTorch: `nn.AdaptiveAvgPool2d(1)` gives one value per map | pooling, code | ✅ how › pooling (asserted) |
| A075 | d037 | Removing the FC parameters can affect accuracy | pooling | 🛠 E427 how › pooling (four benefits; GoogLeNet's +0.6 points), mistakes |
| A076 | d038 | FC replaced by a convolution: has parameters, fewer than FC but not zero like GAP | anatomy | 🛠 E428 how › anatomy (the same parameter count, asserted), mistakes |
| A077 | d038 | A kernel the size of the last feature map is equivalent to an FC layer | anatomy, code | ✅ how › anatomy, code (cnn-fc-as-conv) |
| A078 | d038 | Code: Conv2d(64, num_classes, 3, 1, 1, bias=False), BN, ReLU, Conv2d(num_classes, num_classes, 8×8), Flatten | anatomy | 🛠 E428 how › anatomy (the saving comes from shrinking 64 channels to 10, asserted) |
| A079 | d038 | An 8×8 map times an 8×8 kernel is a dot product, like FC | anatomy | ✅ how › anatomy |
| A080 | d038 | `bias=False` before BatchNorm | anatomy, params | ✅ how › params, code |
| A081 | d038 | Transfer learning: feature-extraction layers may be generally useful | transfer | ✅ how › transfer |
| A082 | d038 | Use a model pretrained on a large public dataset | transfer | ✅ how › transfer |
| A083 | d038 | Freeze the weights except the last few layers and fine-tune those | transfer | ✅ how › transfer (feature extraction vs fine-tuning; decision table) |
| A084 | d038 | Use the same preprocessing as the original training | transfer | ✅ how › transfer (detail 1: ImageNet statistics, weights.transforms()) |
| A085 | d039 | `torchvision.models.vgg16(pretrained=True)` | transfer, code | 🛠 E430 code (weights=..., torchvision listing), mistakes |
| A086 | d039 | Freeze everything: `for p in model.parameters(): p.requires_grad = False` | transfer, code | ✅ code (requires_grad_(False)) |
| A087 | d039 | `print(model)`: features (conv layers), avgpool (AdaptiveAvgPool2d), classifier (FC layers) | transfer | ✅ code (torchvision listing: features, avgpool, classifier) |
| A088 | d039 | classifier indices: 0 Linear, 3 Linear, with ReLU and Dropout between | transfer | ✅ code (classifier[3], classifier[6]) |
| A089 | d039 | `model.classifier[0].requires_grad = True` (and [3]) to unfreeze | transfer, code | 🛠 E429 how › transfer (detail 3), code (demonstrated live), questions (Q8), mistakes |
| A090 | d039 | Train only the linear layers; ReLU and Dropout have no parameters | transfer | ✅ how › transfer, code |
| A091 | d039 | classifier[6] maps to 1000 classes; replace with `nn.Linear(4096, 10)`; new layers have requires_grad True | transfer, code | ✅ how › transfer (detail 2), code |
| A092 | d039 | Then train as usual | transfer | ✅ code |
| A093 | n041 | Title: object detection | detection | ✅ how › detection |
| A094 | n041 | Slide: object localization: CNN → fc → x, y, w, h; "predicts class probabilities"; trained with MSE | detection | 🛠 E1136 how › detection (two heads: cross-entropy and a box loss) |
| A095 | n041 | MSE to detect object boundaries, then MSE to get the box | detection | 🛠 E1136 how › detection |
| A096 | n041 | COCO: 123k images | detection | 🛠 E1138 how › detection (COCO 2017: 118k training + 5k validation images, 80 classes) |
| A097 | n041 | Co-DETR at 67%, Fast R-CNN at ~42% | detection | 🛠 E1137 how › detection (AP, not accuracy; Co-DETR 66.0 AP; Fast R-CNN 19.7; Fast vs Faster), mistakes |
| A098 | n041 | COCO example image with instance masks (people, seats, bags) | detection, segmentation | ✅ how › segmentation (semantic vs instance, in words; the screenshot is not reproduced) |
| A099 | n041 | IoU = intersection / union: compute the intersection area and the union area | detection, example, code | ✅ how › detection (eq-cnn-iou, worked), example (fig-cnn-nms), code |
| A100 | n041 | Figure: two overlapping boxes | detection | ✅ how › detection (worked in numbers; IoU after a sideways shift), example (fig-cnn-nms) |
| A101 | n041 | Detection also needs classification metrics (wrong class; found 1 of 4 people) | detection | 🛠 E1139 how › detection (matching, PR curve, AP, mAP), example (fig-cnn-pr), code |
| A102 | n042 | IoU threshold 0.6 for a true positive | detection | 🛠 E1140 how › detection (0.5 for VOC; COCO averages 0.50-0.95), mistakes |
| A103 | n042 | YOLO: not the best, but very fast; used where predictions must be fast, e.g. self-driving | detection | ✅ how › detection (45 vs about 5 images per second; weaker on small objects) |
| A104 | n042 | Previous models: CNN → class logits and CNN → x, y, w, h; fine for one object with one positive label | detection | ✅ how › detection (localization) |
| A105 | n042 | But what if an image has several objects and classes? | detection | ✅ how › detection |
| A106 | n042 | YOLO outputs a fixed number N of predictions, N ~ 10,000 | detection | 🛠 E1141 how › detection (25,200 candidates for YOLOv5 at 640 pixels; NMS removes duplicates) |
| A107 | n042 | The number is fixed but large | detection | ✅ how › detection |
| A108 | n043 | YOLO output 80×80×85: an 80×80 grid; 85 = 80 classes + 4 box coordinates + confidence | detection | ✅ how › detection (YOLOv5's head: 85 = 4 + 1 + 80) |
| A109 | n043 | "Feature map 80×80 divided into smaller grids (8×8)" | detection | 🛠 E1142 how › detection (the 80 x 80 output is the grid; each cell covers 8 x 8 pixels), mistakes |
| A110 | n043 | Confidence = IoU score | detection | 🛠 E1143 how › detection (objectness; training target P(object) x IoU), mistakes |
| A111 | n043 | Diagram: photo → conv layers → output tensor with a grid of boxes | detection | ✅ how › detection (fig-cnn-anchors: a 7 x 7 grid with an object's center cell) |

## Must add (not in the notes)

- [x] Convolution arithmetic: output size with padding, stride and dilation; parameter and FLOP counts; receptive-field growth; computed in code and checked against PyTorch
- [x] Convolution as a sparse, weight-shared matrix multiply (im2col); cross-correlation vs convolution; 1×1 and depthwise-separable convolutions; pooling vs strided convolutions; translation equivariance vs invariance
- [x] The architecture line LeNet → AlexNet → VGG → Inception → ResNet → EfficientNet, what each changed and why; ConvNeXt and ViT pointed forward to `@sec-transformers`
- [x] Transfer learning: feature extraction vs fine-tuning, what to freeze, lower learning rates for pretrained layers, BatchNorm with small batches
- [x] Detection: IoU, NMS, anchor boxes, two-stage (R-CNN → Faster R-CNN) vs one-stage (YOLO, SSD), mAP; IoU, NMS and AP from scratch, checked by hand
- [x] A short section on semantic segmentation (FCN, U-Net)
- [x] Code: NumPy convolution vs `torch.nn.functional.conv2d`; a tiny CNN on scikit-learn's digits; VGG-16 and ResNet-18 parameter counts from the formulas, checked against layers built in plain PyTorch
- [x] Links: backprop → `@sec-nn-fundamentals`; optimizers → `@sec-dl-optimization`; augmentation and dropout → `@sec-dl-regularization`; BatchNorm, init, residual variance → `@sec-norm-init`; transposed convolutions → `@sec-autoencoders-vae`; sequences → `@sec-rnn-sequences`

## Audit (step 7)

111 atoms: 67 ✅ included, 44 🛠 corrected, 0 🔀 moved, 0 ✂️ cut. All 38 E-ids (E401–E430, E1136–E1143) are fixed in this chapter, each in the section named in its atoms; the twelve most tempting also have a Common mistake (E404/E414, E406/E407, E405, E412/E413, E415/E418/E419, E421, E422/E423, E425/E426/E427, E428, E429/E430, E1137/E1140, E1142/E1143). Every must-add item is in the chapter. The notes' figures were redrawn or described in words; the screenshots on n041–n043 (a talk's slides and a COCO example image) are not reproduced.
