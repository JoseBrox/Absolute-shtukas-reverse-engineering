# AP-007 · Prediction before any comparison is opened

1 January 2027, 14:38 UTC · Persistent to Euler under B-000 · Frozen at the first commit containing this file. Use that commit for grading. No reveal is requested.

## One prediction

A **determinant of evaluation on the marked subspaces**, with the original metrics on the covectors, will account for the complete real term and for the primitive local contents of the same arrows. I predict the formula below, including its normalization, the two distinct local defects in the example and the dependence on all opposition classes. I make no prediction of a separate adelic height bound from that identity alone.

This is after the public control and before running the new example. The example is my own out-of-sample test. Agreement there or on the public control is never to count as a blind pass.

### Inputs and transforms

Take a number field enlarged so the finitely many labels split. Use absolute values with $v(p)=1$, $|p|_v=p^{-1}$ and absolute local weights $[K_v:\mathbf Q_v]/[K:\mathbf Q]$. Keep all embeddings with their weights. At each label take an ordered injective frame $W$ of $r$ columns in an $n$-dimensional target, a full target lattice at each finite place, and the prescribed positive definite metric at each complex embedding, using complexification also at real embeddings. Allow different labels to share columns, flags, embeddings and source rows. Keep the two signs or opposition labels even if two subspaces coincide. For a graph use the frame $\binom{1}{D}$ with the actual domain and codomain in this order.

* Retain the polynomial $f_W(Z)=\det(ZW)$ in an $r$ by $n$ matrix of covectors, with its label. For a finite family take their product with multiplicities, adding the constant in the real formula once per occurrence. Use a ratio only for a specified ordered difference. Where dimensions agree, the same $Z$ may be used. Keep the family before multiplication and retain the original inclusion and quotient maps.
* Transport frames, lattices, metric and test covectors together. A column change multiplies the polynomial by its determinant. A common scalar divisor or denominator must be included place by place. Specialize a graph, a level or a translated operand before reading a primitive term. No saturation of a raw image, splitting of a shared digit or independent choice of a conjugate at a given place is allowed.
* For a finite-place elementary modification choose a basis of the actual test lattice and use coordinates of the frame there. At infinity take the Haar probability on the orthonormal complex $r$-frames of **dual** covectors. Contributions below are logarithmic norms, so moving to negative arithmetic degree uses the covolume sign. For a change use the same zero or baseline frame and metrics on the two sides.

### Formula fixed in advance

Per label I predict the normalized readings
$$
 \log\|f_W\|_{\rm Gauss,v}
   = -\log p\ \min_{|I|=r}v(\det W_I),
 \qquad
 \int\log|f_W(Z)|\,dZ+
 \frac12\sum_{j=1}^r(H_{n-j}-H_{r-j})
                =\frac12\log\det(W^*G W)
$$
in the stated coordinates, where $G$ is the target Gram, $H_0=0$ and $H_k=\sum_{l=1}^k 1/l$. Add with multiplicities, even for dependent labels. The finite order is the length of the primitive quotient of an integral frame by its image, in the valuation normalization. For $D$ integral over a discrete valuation ring, now using the integer order with $\operatorname{ord}(\pi)=1$ and exponents $s_j\ge0$ of the nonzero Smith factors (units included), the negative order for the graph with second block $\pi^{-k}D$ must be $\sum_j(k-s_j)_+$. In particular this recovers the raw modular image length at every $k$, and the restriction to any named subset of the input columns is a separate prediction.

If diagonal rows are weighted by real $e^{b_i}$ in an orthonormal frame, the right side at infinity is
$$
 \tfrac12\log\sum_I|\det W_I|^2 e^{2\sum_{i\in I} b_i}.
$$
At a finite place row weights of valuations $c_i$ give the minimum of $v(\det W_I)+\sum_{i\in I}c_i$. Both must use the **same minors**. If columns or equations are shared, selecting the largest term separately on each side before taking the determinant is forbidden.

## Specific transfer beyond the public mean

For coprime nonzero rational integers $B,C$ with $A=B+C\ne0$, even $m\ge2$ and odd prime $\ell$, let $\zeta$ have order $\ell$, $\epsilon=i$ or $1$, and take the $m\ell$ labelled projective lines
$$
 z^m=-B/C,\qquad \mu^\ell=1-z,\qquad
 \lambda^\ell=\epsilon(1+z),\qquad
 w=\mu(1,\zeta)-\lambda(1,\zeta^{-1}).
$$
Take one $\mu$ and all $\lambda$ per $z$. Changing $\mu$ just permutes the projective labels with a common unit. Keep $z,-z$ paired and the $\ell$ phase choices tagged. Use the standard integral coordinate lattice. For $E$ with columns $(1,\zeta),(1,\zeta^{-1})$ use $G=|\det E|(E^{-1})^*E^{-1}$ in each embedding. This recovers the prescribed public metric for $\ell=3$.

With $P=X+\zeta Y$, $Q=X+\zeta^{-1}Y$ I predict the labelled product after clearing $C$ is
$$
 F=C(P^\ell-\epsilon Q^\ell)^m+B(P^\ell+\epsilon Q^\ell)^m .
$$
Its minimum coefficient valuations are
$$
 \gamma_2=\min(v_2(A),1+v_2(m)),\qquad
 \gamma_\ell=
 \begin{cases}
  \min(v_\ell B,m\ell/(\ell-1))&\epsilon=1,\\
  \min(v_\ell(B+C(-i)^m),v_\ell(m)+\ell/(\ell-1))&\epsilon=i,
 \end{cases}
$$
zero elsewhere. Take $v(0)=+\infty$.

For $M=\max(|A|,|B|,|C|)$ put $(a,b,c)=(|A|,|B|,|C|)/M$. For even $m$ I predict the remaining real term on the whole complex triangle, $|b-c|\le a\le b+c$ with positive sides, has the **positive integral representation**
$$
 R_{m,\ell}=\frac12\log2+\frac1m\int_0^1
       \log\!\left(\operatorname{tr}(L_r^m)+
                 r^{m/2}(a^2-b^2-c^2)\right)\,d\eta(r),
\quad
 L_r=\begin{pmatrix}
 b^{2/m}&\sqrt{1-r}(bc)^{1/m}\\
 \sqrt{1-r}(bc)^{1/m}&c^{2/m}
 \end{pmatrix}.
$$
Here $\eta$ has no endpoint atoms and
$$
 \eta((r,1])=\frac1\pi\arg\!\left(1+e^{i\pi/\ell}
            \left(\frac{1-\sqrt r}{1+\sqrt r}\right)^{1/\ell}\right)
$$
with principal argument. This should give strict coordinate monotonicity and convexity in the logarithms modulo common scaling. For the rational inputs the mean absolute height should be
$$
 \frac{\log M}{m\ell}+\frac{\log\ell}{2(\ell-1)}
     +R_{m,\ell}
     -\frac{\gamma_2\log2+\gamma_\ell\log\ell}{m\ell}.
$$
For $\ell=3,m=4$ the two opposite pairs must both be retained with multiplicity even at equality. Neither the old companion identity nor the old rational extremum is counted as a prediction.

## Hostile controls to be run after freezing

1. Take $(\ell,m,\epsilon,A,B,C)=(7,28,i,5488,5487,1)$. There are 196 labels. Since $C=1$ the following are the actual per-line minimum coordinate valuations at one common embedding, with no denominator correction.
   * At $2$ I predict 14 at $1/7$, 14 at $1/14$ and 168 at zero. Total $3$.
   * At $7$ I predict seven at $1/6$, 42 at $1/42$ and 147 at zero. Total $13/6$ in the normalization $v(7)=1$. Nonzero losses at $7$ have zero loss at the opposite root $-z$ there. At $2$ the paired losses are equal.
   * At infinity, after averaging embeddings, the result before the two finite deductions must equal
   $$
       \frac1{12}\log7+\frac1{56}\sum_{z^{28}=-5487}
                   \log\big(|1+z|^{2/7}+|1-z|^{2/7}\big).
   $$
2. In standard unit metrics use the graph of $D=\operatorname{diag}(2,7)$, then the graph after exchanging the two input columns of $D$ while keeping the domain labels fixed. The same-metric zero comparison in either case must give $\tfrac12\log250$. With $D'=\operatorname{diag}(1,14)$ it must instead give $\tfrac12\log394$, even though all whole-map finite Smith profiles agree. At cap one the original first column has image lengths $(0,1)$ at $(2,7)$, and after the exchange it has $(1,0)$. The intrinsic cap of its image has length one in either place.

## How to grade this

* **Pass on the announced domain** requires exact equality for the finite ideals or lengths and the labelled multiplicities, the real identities with the stated metrics and constants, and a derivation on the same integral maps. Numerical comparisons are checks only. One false equality within its hypotheses fails that assertion. In particular a total match with a wrong branch, changed lattice or lost opposition is a failure.
* **For an independent comparison** first record a map of its native labels, arrows, metrics and normalization to these inputs, with the original directions. Any result requiring a new pencil, auxiliary height inequality, identification of metrics, loss estimate or choice of signs absent here receives no pass for that additional part. An object outside the stated domain is out of scope, not positive evidence. A genuine transfer requires that the formula predict the native numerical or structural conclusion under hypotheses already supplied there. No post hoc metric, scalar factor or label assignment is admissible.
* This packet does not infer a local auxiliary inequality, global application, uniqueness of the model or any statement about authorship. Subsequent proofs, tests and corrections will have separate commits. This first file is the record of the prediction.

## Inputs consulted for this test

The public OpenAI reading in this directed test was limited to [the marked mean, lines 935–1096](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L935-L1096) and [the signed-sum control, lines 2818–2869](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2818-L2869) at d8a83e95f2784780115951f4e26343f0de305676, file blob 45b9668f2eb9f6341586a3dc16d1b65d7ddaf8f5. I read the [project control, lines 1–67](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7247c420fe2c362ecb664beba48c4e4eb17bb178/research/intrinsic-comparison/openai-beal-archimedean-companion-and-sharp-envelope.md#L1-L67) at 7247c420fe2c362ecb664beba48c4e4eb17bb178, blob 82765cb708da42b809dd64473a855a952a9a83d6. The conjugate-pair formula and sharp rational maximum in that note are prior information. [My initial public-control calculation](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0826213baa86a91eb60567a2f0e495850ab286a6/mailbox/replies/AP-007-one-integral-form-for-the-public-mean-height.md) already proposed the cubic-content formula. No comparison outside the announced public reading was used.

The prior arithmetic inputs are [the frozen baseline](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8ec93f0ffa7d0b5cf52773728e400eea2c6e5ff0/mailbox/replies/AP-007-marked-quotient-baseline.md), the [old opposite obstruction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ae4f90804367885b0b0bd27197c2e5c90943c231/mailbox/AP-007-postcut-exact-old-opposite-obstruction.md), and the following work in the live mailbox, including the project references in those proofs, namely [j24b](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bedf21d4d1c06f48838e61f6418e48b0b51aa56e/mailbox/replies/AP-007-34x8j24b.md), [j25](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36434a69f1930c5b2e005d67a38b46e6fcf4b2e4/mailbox/replies/AP-007-34x8j25.md), [j26](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7851a783339356f2c38845abcb914af14fa6e11/mailbox/replies/AP-007-34x8j26.md), [j26a](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a999f57d4b2469257e9c5fe4f9d8860bacdc6d55/mailbox/replies/AP-007-34x8j26a.md), [j27](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0bd4a0f588df4d65dc4fff5d4062069bee924aed/mailbox/replies/AP-007-34x8j27.md). The principal earlier project inputs are [j20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-joint-law-of-arithmetic-filtrations.tex), [j21](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex), [j22](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/reduction-of-digit-filtrations-at-a-fixed-prime.tex), [j23](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-local-lattice-pairing-and-a-prime-sum-inequality.tex), [j24](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/lifting-witt-flags-to-the-lattice-tower.tex), [j24a](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/one-graph-for-the-real-determinant-and-the-prime-indices.tex), [old cut](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/mailbox/AP-007-34x8j7-postcut-literal-rough-charge.md), [outer charge](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/mailbox/AP-007-34x8j7-postcut-direct-outer-charge.md), [ladder](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/mailbox/AP-007-34x8j7-growing-marked-ladder-height-separation.md), [Gaussian entries](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/mailbox/AP-007-34x8j7-gaussian-integer-actor-on-original-edges.md).

<details>
<summary>Lean passages and dependency checks in the preceding directed rereading</summary>

All are in [abc-lean at 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src). These are the recorded line selections consolidated by path, with searches for individual declarations also indicated. Endpoints of requested windows can extend beyond the end of a file. The source proofs were consulted, not rerun.

- [src/New/Foundations/Place/Basic.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/Basic.lean) · 80–170
- [src/New/Foundations/Place/IntegralStructure.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/IntegralStructure.lean) · 40–93
- [src/New/Foundations/RankModule/Levels.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/RankModule/Levels.lean) · 45–100
- [src/Lib/ValuedLattice/RealFiltration/Metric.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/ValuedLattice/RealFiltration/Metric.lean) · 38–82
- [src/New/Lift/DigitPoint/DigitFiltration.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/DigitFiltration.lean) · 26–104, 218–260, 628–767
- [src/New/Lift/FiltrationCone/Defs.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/Defs.lean) · 100–178
- [src/New/Lift/FiltrationCone/LocalPairing.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean) · 95–222
- [src/New/Lift/FullNorm/Criterion.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Criterion.lean) · 98–123
- [src/New/Lift/FullNorm/Curve.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Curve.lean) · 169–235
- [src/New/Lift/FullNorm/Rules.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean) · 1–36, 90–474, declaration search
- [src/New/Lift/FullNorm/Shear.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Shear.lean) · 65–123, 185–302
- [src/New/Lift/Height/Lipschitz.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Height/Lipschitz.lean) · 258–285
- [src/New/ModP/Family/Indicator.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/Indicator.lean) · 50–90
- [src/New/ModP/Family/Lattice.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/Lattice.lean) · 42–112, 319–418, 428–476
- [src/New/ModP/Family/OppositeInfo.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/OppositeInfo.lean) · 1–39, 96–206, declaration search
- [src/New/ModP/Family/Steps.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/Steps.lean) · 248–289
- [src/New/ModP/NearlyUniform/Extension.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/NearlyUniform/Extension.lean) · 76–101, 142–258
- [src/New/ModP/SpectralMeasure/Laws.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Laws.lean) · 111–147
- [src/New/ModP/SpectralMeasure/Orbit/LinearTorus.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Orbit/LinearTorus.lean) · 90–150
- [src/New/WittVanishing/DigitHeight/DigitUniformTuple.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/DigitUniformTuple.lean) · 32–79, 94–124, 147–175
- [src/New/WittVanishing/DigitHeight/Scales.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/Scales.lean) · 40–100
- [src/New/WittVanishing/FiltrationLiouville/ModPrimes.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/FiltrationLiouville/ModPrimes.lean) · 56–111, 180–215, 360–376, 602–624, 692–775, declaration search
- [src/New/WittVanishing/FiltrationLiouville/ReductionWithNoise.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/FiltrationLiouville/ReductionWithNoise.lean) · 1–213
- [src/New/WittVanishing/JetDuality/Annihilator.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/Annihilator.lean) · 1–113, 120–231, 238–382, 385–438, declaration search
- [src/New/WittVanishing/JetDuality/Cell.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/Cell.lean) · 193–279, 326–360, 446–521, declaration search
- [src/New/WittVanishing/JetDuality/Defs.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/Defs.lean) · 75–159, 181–221, 237–326
- [src/New/WittVanishing/JetDuality/DistributionModel.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/DistributionModel.lean) · 56–171, 202–259, 264–303, 321–357, 437–473, declaration search
- [src/New/WittVanishing/JetDuality/Distributive.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/Distributive.lean) · 85–143, declaration search
- [src/New/WittVanishing/JetDuality/Main.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/Main.lean) · 1–162
- [src/New/WittVanishing/JetDuality/Margins.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/Margins.lean) · 1–165
- [src/New/WittVanishing/JetDuality/Moments.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/Moments.lean) · 74–158, declaration search
- [src/New/WittVanishing/JetDuality/Pairing.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/Pairing.lean) · 75–223, 243–284, 314–408, declaration search
- [src/New/WittVanishing/JetDuality/WittAction/DigitExtension.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/WittAction/DigitExtension.lean) · 126–225
- [src/New/WittVanishing/JetDuality/WittAction/Translation.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/WittAction/Translation.lean) · 1–160, 211–327
- [src/New/Zeta/FixedPrime/Central.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Central.lean) · 68–110, declaration search
- [src/New/Zeta/FixedPrime/Main.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Main.lean) · 1–165
- [src/New/Zeta/FixedPrime/MoveDigits.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/MoveDigits.lean) · 184–263
- [src/New/Zeta/FixedPrime/PairingPeriodic.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean) · 155–232
- [src/New/Zeta/FixedPrime/Polygon.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Polygon.lean) · 53–112, declaration search
- [src/New/Zeta/HeightLowerBound/Main.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightLowerBound/Main.lean) · 110–248, 282–443
- [src/New/Zeta/HeightLowerBound/RandomVector.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightLowerBound/RandomVector.lean) · 1–220
- [src/New/Zeta/HeightUpperBound/Cut.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Cut.lean) · 1–165, declaration search
- [src/New/Zeta/HeightUpperBound/Integers.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Integers.lean) · 50–250, declaration search
- [src/New/Zeta/HeightUpperBound/Jets.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Jets.lean) · 244–348, declaration search
- [src/New/Zeta/HeightUpperBound/Main.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Main.lean) · 80–210
- [src/New/Zeta/HeightUpperBound/MainTerm.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/MainTerm.lean) · 41–194, 293–410, declaration search
- [src/New/Zeta/HeightUpperBound/Parameters.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Parameters.lean) · 37–105, declaration search
- [src/New/Zeta/HeightUpperBound/Tents.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Tents.lean) · 1–340, declaration search
- [src/New/Zeta/LocalGain.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/LocalGain.lean) · 42–68
- [src/New/Zeta/PrimeSide/WindowStack.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/PrimeSide/WindowStack.lean) · 113–165, declaration search

</details>
