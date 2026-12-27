# Copying a literal column is not splitting its marginal source tag

The result is the exact same-block shared-label versus split-label normalization test for the *actual* common layout operation. CP397’s known coupled 7-digit is an independent control. Credit the CP397 native chart and its named-cut calculations as pinned below, Persistent's AP-007.8g for the native common-copy operation, and Luke Sernau's formalization of Alpöge's spreading/product-inequality construction for the independent source laws. The argument uses the pinned definitions and source theorems; it does not compile a Lean extension or identify the two geometric models.

## Original diagram and an explicit proposed substitute

Use the original determinant-seven CP397 square with edges (01,12,23,30), fixed selector equations, six actual ordered tags per site and 168 raw axes. Hidden free axes are untouched, and have zero columns in this particular observer. Each true source-tag direction at site s gives the same column as the corresponding aggregate variable X_s, so the four aggregate columns describe its **unsaturated** image over every coefficient ring, without identifying or discarding the named directions. The original matrix on aggregates is
```
M = [[2,1,0,0],[0,2,1,0],[0,0,2,1],[1,0,0,1]].
```
Let B be the actual 4×24 nonzero-tag matrix (the additional zero columns, when needed, do not enter the test). Fix g(r)=P for rows 01,23 and g(r)=Q for rows 12,30, using the published opposite-word observer and its literal complement. The proposed replacement by independent marginal inputs is
```
B_sep[r,(g,i)] = B[r,i] when g=g(r), and 0 otherwise.
```
The extra independent copy of every original source-tag coordinate is artificial; it is not supplied by copying. The diagonal on the true source, Δ(x)=(x,x), has B_sep Δ=B. Conversely, **on the tensor column index** the natural integral fold e_(g,i)↦e_i carries B_sep to B, before and after a common spread (on a collision coordinate it forgets g and keeps every row component). This is a fixed map of actual placed finite coefficient tables, with a unique nonzero summand above each nonzero coefficient; the observed row labels and outputs remain in their original order. Thus row house masses (18,18,18,12), total house mass 66 and squared coefficient norm do not change. The tensor fold is not a map identifying the independent marginal images as one ordinary joint image. A putative marked recovery would have to know g(r) at the column leg, not a function of the original shared i.

## Exact fixed-layout block test

Use the literal source tag i=0123, originally at site 0. Its two nonzero read entries are 2 at row 01 and 1 at row 30. For N slots and 0<a<N, take the genuine rearrangement type block of a word with a appearances of row 01 and N−a of row 30, repeated original column tag i in every slot. On the Lean matrix layout take zero labels/shifts, and the same fixed pattern list in every slot of the word. Since Block uses independently rearranged row-and-pattern and column-and-pattern words, the pattern list stays fixed and contributes no extra alphabet. Put L=binom(N,a). The actual row words are the same in both tables.

- In the shared original block there are L row words and one column word; the raw pinned entries form 2^a times the all-ones column.
- In the separated block use the new tag (P,i) where the same original row is 01 and (Q,i) where it is 30. There are L row words and L column words. A row word has exactly its corresponding column word nonzero, of coefficient 2^a; every other entry is zero. This uses exactly the same nonzero coefficients, not a trial basis. The fold above identifies the entries with the original column block without ever adding two nonzero coefficients at one cell.

Consequently house mass is 2^a L on both and their Frobenius norms are both 2^a sqrt(L) in Q. The actual row/column index count input to the spread-cancellation *bound* is log min(L,1)=0 on the shared block and log min(L,L)=log L on the separated block. At N=2,a=1 the literal block changes from (2,2)^t to 2 I_2, both mass 4. With central counts the difference log L is linear in N. This is a comparison of the count required by the two actual block layouts, not a claim that the Lean theorem implicitly performs the substitution, nor that its lower estimate on a block's spread gain is always exact.

## Exactly the same common copy on both tables, and both geometric price rules

Restrict the actual Lean block layout to the finite Q consisting of its distinct row and column starts, q_r and q_c. The two sides of the actual stage are the row and column edges in MatrixLayout; on this restriction only their initial legs matter. More generally, for any fixed finite stage subset meeting the row edge, replace {q_r} by its intersection with the row edge, and {q_r,q_c} by the union of its intersections with both edges. At the row support each row word is told apart. The shared column partition on the supported coefficient samples is trivial. On the separated supported entries the column tells exactly the same row word since the symbols (P,i),(Q,i) record the actual choice at every slot. These are sample partition statements after omitting zero coefficients, not a choice of remembered labels on the true input.

Let V(S)=F.ghzRateOn(S) for the actual Sernau functional of the rank construction, and fix its own single full-rate compact Λ (V(Λ)=λ), before choosing Q. The spread partition is the common refinement of the partitions of all old legs reaching the point, so the above description remains exact upon spreading every old leg by **that same** Λ. The actual rearrangement block has L² cells in the separated table, of which L are nonzero. Its zero off-diagonal cells may be omitted by `Layout.size_eq_of_injective` before describing the active sample partitions, or after copying, with the same effect. At any translate collision the two nontrivial copies tell the same word; the tuple there can be replaced by its word via inverse one-hot local relabelling. The supported layouts are thus exactly the L-state GHZ with active sets {q_r} and {q_r,q_c} before spreading, and their Minkowski sums with Λ after spreading. The single scalar 2^a is a scalar tensor with no leg; it is a common factor, not spread or counted at every new site. For the actual F used in Rank, the trivial-valued extension G_0 equals F on the old integral tensors. In that extension q=2^a and q^(-1) both have absolute value 1 (the input valued point is the trivially valued field Q, which embeds in its extension). Applying the scalar bounds to both and multiplicativity to their product 1 gives G_0(q)=1, and hence F(q)=1. This is the geometric size of one scalar, not its house in the coefficient mass.

The exact GHZ size formula gives log size V(active set) log L. By the actual GHZ Minkowski-additivity law and the singleton/pair formulas,
```
shared:    before 0,                   after λ log L,
separated: before d_F(q_r,q_c) log L,   after (d_F(q_r,q_c)+λ) log L.
```
Thus the gains are *equal under the same fixed real price and copy operation*, but the baseline, the formal min-count contribution and the literal finite images are not interchangeable. This uses the finite Q in the spread definition, not an asserted equality for all full stage layouts or all arbitrary nonzero profiles.

Separately, in AP-007.8g C_K, use its own common K_* (or any fixed compact K), independent of this block. Coefficients are kept once. The geometric scalar price at trivial valuation is 0; the unit GHZ on sites S has price W(S) log L by the full-list direct-sum rule. Replacing S by S+K uses W(conv(S+K))=W(conv S)+W(conv K), with W a normalized half-perimeter. One obtains the same two identities with W(K) in place of λ and |q_r−q_c| in place of d_F(q_r,q_c). Hence the AP width-one copy derivatives agree and are log L. No equality of the AP and Lean price functionals, choices of compact set, or universal equality of gains is claimed. In the actual Lean rank cancellation the count is logCardMinRowsColumns of the very block that carries the bound; equal coefficient masses and a matched numerical gain do not let one transport that block's named comparison.

## Independent finite image check and native analytic guard

Keep the original complete four-row target. For every h≥1 at R=Z/7^h, the full original image is defined by 4Y01−2Y12+Y23−Y30∈7R, whereas both projected marginal images are full and their independent product is all of R^4. The unchanged named unit e30=(0,0,0,1) lies in the product and not the original image, at all such depths. No saturation or fresh lift: this is an ordinary column image with the actual domain equality retained or released. On the isolated N-word block itself at 7^h the true image is the constant diagonal line and the artificial image is full, since 2^a is a unit. The missing datum can already be read on one unchanged named row-word coordinate relative to the others; no source relabel packs it into the old constant column.

As an independent real guard on the full square, keep the declared native raw orthonormal metric and original ties: after minimization on the six original tags, G=diag(4,4,4,3)/6 on aggregates. The common raw response Gram is K=M G^(-1) M^t. The artificial independent product uses the identical per-copy G and has Gram equal to the block diagonal of the two principal submatrices of K in the same row coordinates (no projection shifts). Thus
```
2K = [[15,6,0,6],[6,15,6,0],[0,6,16,4],[6,0,4,7]];
det K = 1323/4; det K_sep = 1575;
det K_sep / det K = 100/21.
```
The same native half-log determinant prices therefore differ by (1/2)log(100/21); this analytic Gram price is not the AP/Lean placed GHZ functional. On the displayed genuine block the unchanged scalar price gain calculation was exact even though the arithmetic and column-count datum differ. The full determinant-seven result is used as a named cap check, not counted anew. The surjectivity hypothesis of the final Lean product inequality is not applied to M; the definitions of a finite block, its layout and its spread do not require integral surjectivity.

## Pins

Original project:
- [`research/intrinsic-comparison/cp397-orthogonal-seven-local-split.md`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c59acb1fea26e86243539d5ef50103c75a61ef9c/research/intrinsic-comparison/cp397-orthogonal-seven-local-split.md), L3-L13, L21-L31; blob 0f629b1d1f9f9d2f5b5410d591b408230a881af0.
- [`research/intrinsic-comparison/global-projected-word-metric.md`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c59acb1fea26e86243539d5ef50103c75a61ef9c/research/intrinsic-comparison/global-projected-word-metric.md), L80-L129; blob 83cacc64a60c03532b60ceccb80f824f0a938f0d.
- [`research/intrinsic-comparison/tag-mixed-global-grade-record.md`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c59acb1fea26e86243539d5ef50103c75a61ef9c/research/intrinsic-comparison/tag-mixed-global-grade-record.md), L135-L155; blob 54a33e54883046c2cda599e3a5ea4ae1c22c4838.
- [`computations/support/cp397-orthogonal-seven-local-split.js`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c59acb1fea26e86243539d5ef50103c75a61ef9c/computations/support/cp397-orthogonal-seven-local-split.js), L4-L27; blob 7c33007cd2248f3aeba94c92fe300969e3bcb09a.
- [`research/foundations-rebuild/the-full-copying-gain-in-the-height-bound.md`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c59acb1fea26e86243539d5ef50103c75a61ef9c/research/foundations-rebuild/the-full-copying-gain-in-the-height-bound.md), L13-L35, L65, L89-L111; blob f4f0e467361ecaf424be1dae995d40c98eb6b1f6.
- [`research/foundations-rebuild/integral-contractions-in-euclidean-space.md`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c59acb1fea26e86243539d5ef50103c75a61ef9c/research/foundations-rebuild/integral-contractions-in-euclidean-space.md), L14-L25; blob da45edf5179bb51b338080b4370afc1e337f1398.

Lean:
- [`src/New/Model/Gaussian/Rank/MatrixLayout.lean`](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Rank/MatrixLayout.lean), L64-L98, L169-L181, L492-L526; blob fa6882a96a61addc41e98b9a746bec699cfce5dd.
- [`src/New/Model/Gaussian/ProductFormula/Rank.lean`](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/ProductFormula/Rank.lean), L37-L49, L71-L90, L321-L361, L401-L410; blob 6d5c83fd1947edc9235741d1e5f2580268db43dd.
- [`src/New/Model/Gaussian/Spreading/Basic.lean`](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Spreading/Basic.lean), L54-L70, L124-L129; blob fdb4dd139e875f84199ca456b64d9d08d3ae12d7.
- [`src/New/Model/Gaussian/Spreading/Triangle.lean`](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Spreading/Triangle.lean), L119-L143 (exact min row/column word count); blob 8367b93f56c04c88f4d039506baa43172cd8f4f4.
- [`src/New/Model/Gaussian/Spreading/Main.lean`](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Spreading/Main.lean), L10-L28, L69-L73, L128-L155; blob 61e98c755e2c8a773f28a3ad9cde197a70123b48.
- [`src/New/Model/Gaussian/Layout/Basic.lean`](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Layout/Basic.lean), L130-L140, L203-L213, L266-L275, L283-L294, L370-L393; blob a46c627025a970212573abb9cd584f5fb79198a0.
- [`src/New/Model/Gaussian/Layout/GHZRate.lean`](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Layout/GHZRate.lean), L53-L56, L81-L99; blob 653eccf26355e1e35f2de6017273aa4b26bb3c9d.
- [`src/New/Model/Gaussian/Layout/RateAdditivity.lean`](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Layout/RateAdditivity.lean), L72-L91; blob 224522afb7fc6f90ce851f0afeb2cc3160aa3624.
- [`src/New/Model/Gaussian/ProductFormula/LocalFunctional.lean`](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/ProductFormula/LocalFunctional.lean), L24-L27, L67-L94, L185-L228; blob 1fc4a45ff604869b430056bf728b5c4a99329f9c.
- [`src/New/Seed/Tensor/Functional.lean`](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Tensor/Functional.lean), L130-L134, L182-L187, L301-L313; blob 2e08247811e179e559ff15815c1ae2f38b7cc198.
- [`src/New/Model/Geodesic/ValuedPoints/BaseChange.lean`](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Geodesic/ValuedPoints/BaseChange.lean), L17-L23; blob 9ecd4bc0a086ea5836f677f79d121a6131af0204.

## Exact replay

[Standalone scenario checker](../../computations/support/named-column-copying-versus-splitting-marginal-tags.js) · [Expected output](../../computations/support/named-column-copying-versus-splitting-marginal-tags-output.json). The independent integer replay verifies 65 repeated-label blocks, 17,576 literal entries and 2,046 folds, as well as the exact fixed Gram ratio and held 7-adic obstruction. It does not evaluate Lean's abstract geometric functional or test the full surjective setup of its product inequality.
