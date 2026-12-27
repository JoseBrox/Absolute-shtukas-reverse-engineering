# CP-397: a connecting read for the second finite cap

This is a fixed marked diagnostic on the [published CP-397 countercheck](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/44db842382b568020032dde1624fff48e9a6359a/research/intrinsic-comparison/cp397-marked-naturality-countercheck.md). Retain the [original projected word chart](global-projected-word-metric.md), exact [common-grade \(F/G\) stages](tag-mixed-global-grade-record.md), all 168 raw axes, and all six ordered tags at each source. A pair-word observation is the union of the named two-positive cuts, with singleton reads hidden. It is not a strict source support cut. The ordinary source is cut before applying the literal word-sum map. The two norms used below are the original declared orthonormal raw metric (full minimum) and its retained-axis metric (visible minimum).

The connecting construction is elementary and natural for the actual integral maps. This note does not identify their occurrence or their physical norm in a separate Lean model, does not choose a comparison graph, and does not infer a general bridge from volume data.

## The canonical finite lifting predicate

Let \(M:S\to O\) be the displayed ordinary map between the finite free source and observer lattices. The tied/zero \(F/G\) stage has a free integral presentation by its source and free target axes, so the reductions here are of the very same map. Fix a prime \(p\), write \(K=\ker(M\bmod p)\) and \(C=\operatorname{coker}(M\bmod p)\), and let
\[
  \beta_M:K\longrightarrow C,\qquad
  k\longmapsto [M\widetilde k/p].
\]
The indicated division occurs in the integral lattice before reduction. Replacing the integral lift of \(k\) by \(\widetilde k+ps\) changes the result by \(\bar M\bar s\), so the arrow needs no chosen Smith basis. For a marked \(Y\in O\) whose first reduction lies in \(\operatorname{im}\bar M\), choose an integral lift \(x_0\in S\) of any first-cap solution and form
\[
  \delta_M(Y)
   =[(Y-Mx_0)/p]\quad\text{in }\quad C/\operatorname{im}\beta_M . \tag{1}
\]
Another first-cap solution changes the class in \(C\) by the image of its difference in \(K\), and another integral lift of the same solution changes it by \(\bar M\bar S\). Thus (1) is well defined. Its vanishing is equivalent to lifting at the second cap: write a remaining error as the image of one \(K\)-lift and one \(\bar M\)-image, then add those corrections as \(\widetilde k+ps\). Conversely any second-cap solution differs from the original \(x_0\) in precisely this way.

An integral commuting square \(bM=M'a\) induces maps on \(K\) and \(C\) and commutes with both formulas. In particular deleting named observed words uses the actual coordinate projection on \(O\). It may enlarge the relevant \(\operatorname{im}\beta\) even when the first-cap obstruction on the retained row is unchanged. This is a finite comparison of literal images, not a reconstruction from scalar ranks, saturation, or an arbitrary identification of labels.

In these rigid fixtures the six tag columns for one site have the same literal image, and each individual source aggregate can be supplied on one tag. Applying (1) to the aggregate matrix is therefore valid: the raw tag-difference generators already map to zero integrally and give no additional connecting image. The replay still uses all raw tagged generators to construct the observed images.

## Before the holdout: the known triangle at \(3\)

On the original tail-two/head-one triangle, \(M=2I+P\) in the named cyclic order. Its first-cap kernel is the constant line, its cokernel is read by the sum of the three named rows, and \(M(1,1,1)=3(1,1,1)\). Hence \(\beta=0\). The weighted row \((4,-2,1)\) sends \(MX\) to \(9X_0\) and reduces to the sum at \(3\). Once \(Y\) passes the first cap,
\[
  \delta(Y)=(Y_2-2Y_1+4Y_0)/3\bmod 3 .
\]
This yields \(0\) and \(2\) for the published matched-depth-one pair \((6,5,4)\), \((-6,-4,-5)\). That pair already supplied the native scope-limited scalar-summary obstruction; it is not the independent holdout.

## Independent square holdout at \(2\)

Freeze, before the replay, the already published CP-397 dyadic shape \((2,1),(2,1),(2,1),(2,0)\), in the physical order \(01,12,23,30\), with no free leaf and every observed axis tied or killed by the original simultaneous \(F/G\) stages. Its observed matrix is
\[
  \begin{pmatrix}
  2&1&0&0\\0&2&1&0\\0&0&2&1\\0&0&0&2
  \end{pmatrix}.
\]
At the first cap the last row must vanish, and the cokernel is exactly that named last-row line. The aggregate kernel is the first source line. Its lifted generator maps to \(2e_0\), whose divided read vanishes in the last-row cokernel. Hence \(\beta=0\). The pre-frozen depth-two prediction from (1) is, once \(Y_3\) is even,
\[
  \boxed{\quad\delta(Y)=(Y_3-2Y_2)/2\bmod 2.\quad}                 \tag{2}
\]
Indeed the third row fixes \(x_3=Y_2\bmod2\). The whole labelled first-cap data for \(Y=(0,0,1,2)\) and \(Y'=(0,0,1,0)\) coincide. The first is admitted, the second is not, as (2) predicts. This square is an independent \(2\)-primary check of the rule, not the triangle with an attached row.

Now hide the actual pair-word \(23\) by postcomposing with the observer projection. Keep the same source \(F/G\) stage and the other three rows unchanged. First-cap passage still requires the retained word \(30\) to be even. In the first-cap kernel the source \(x_3\) has become free, and its divided read has value \(1\) at \(30\). Thus \(\beta\) is onto the retained last-row cokernel, and all first-cap-admitted marked targets now lift to the second cap. This tests that forgetting a literal observation is an actual operation on the connection, not an arbitrary retuning of its generator.

**Adversarial real check.** The full and visible weights of this frozen square are respectively \((3,4,4,4)\) and \((2,3,3,3)\), each divided by six. For its unique real aggregate source \(X\) this gives \(x_0^2=6(3Q_{\rm full}-4Q_{\rm visible})\). The exact combination \(Y_3-2Y_2+4Y_1-8Y_0=-16x_0\) controls the raw admission at any modulus, by successively recovering \(x_1,x_2,x_3\). Thus two real norm values actually determine **absolute** value of this combination, and with it membership at every cap in this particular square. There is no equal-both-real-norm separating pair here. The square checks the connecting rule on different physical maps; it is not a second counterexample to the prior compressed real semantics.

The [bounded exact replay](../../computations/support/cp397-marked-connection-check.js) constructs the modular images from the individual original tagged generators, compares every possible target against (1) and the pre-frozen relations on both complete observers, and checks all choices of first solution and all named subunions. The triangle has 243 compatible first-cap targets over the second ambient cap, of which 81 lift; the square has 128 and 64, respectively. After deleting \(23\), all 32 first-cap-compatible targets in the shortened second-cap ambient lift. The replay tests the fixed marked rules; it does not formalize them in Lean.

The [companion adelic calculation](cp397-marked-adelic-ray.md) tests fixed column-generated subobjects using the same triangle shape. It does not identify a physical comparison map.
