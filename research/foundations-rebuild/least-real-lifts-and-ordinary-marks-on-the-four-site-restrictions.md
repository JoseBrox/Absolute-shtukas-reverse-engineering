# A least-real lift can lose an ordinary mark on the same native source

On the original AP-007.26p two-balance overlap, a literal primitive output has an integral lift but **no** \(2\)-local least-real lift. This holds both when the input is first restricted to the good mask and when the full source is quotiented and then evaluated on the same good output. It follows from a physical source isometry and the actual labelled word equations, not from the earlier dual-norm gap. On a distinct sibling output the same argument on the joint source also gives a \(3\)-local obstruction. We compute the invariant images on these two marked lines, not the exact denominators of the optimizers.

## 1. The original source, both orders, and the same output

Use the \(d=2\) unit-entry stock of [AP-007.26d.1, §3][unit], the original two rare and ten shared sites of [AP-007.26l.1b, §§1–2][chamber], and the [AP-007.26p.1][cuts] tests of literal equal names on shared pairs \(12\) and \(34\). Each original label has shift \(-1,0,1\). On the actual all-high chamber the two rare labels agree, with shift \(i\), and the sum of the ten shared shifts is \(-i\). Keep all four original endpoint conditions and the unchanged original common high-line factors. The source choices \(S=12,34,J\) mean imposing the first, the second, or both equalities; \(J\) does not require the two shared pair labels to agree with one another.

Write the local output coordinates as \(u,w_2,w_3,x,y_{\rm loc}\), with \(C=\mathbb Z\langle w_2,w_3\rangle\). Use either the full source for \(S\), or the true input preimages of \(C\) on the six nondesignated shared slots \(5,\ldots,10\), with full local arms at the two rare and four designated slots. The latter is the original good mask. In each case use the same actual synthesis \(\Phi_S\), the supplied CP105 product coefficient metric, and the original orthogonal direct sum on the labelled source blocks as in [AP-007.26m.2b, §2][price]. In the full case we minimize over the full-source fiber of the specified good output; in the pre-restricted case we minimize over its fiber in the pre-restricted source. We do not assume that the ordinary \(C/A\) mask splitting is orthogonal or that the two minima agree.

Let \(a\) be the complete tensor with \(x\) on the first rare site and \(w_2\) at every other site, including the second rare site, carrying all original common high lines. Use the literal read \(\ell\) with \(x^*\) on the first rare site and \(w_2^*\) at all other sites, and the duals of the common high-line generators. Thus \(\ell(a)=1\). This is a genuine primitive output in all six choices of source. In the actual word \(s\) take both rare labels \(-\), label \(+\) at shared site \(5\), and all other shared labels \(0\). The pair and balance conditions hold. From the actual local maps \(P,Q,P+Q\) of the pinned unit-stock table, the \(x\) preimage on \(P\) is \((1,0,-1,0)\), and the \(w_2\) preimages are, respectively,
\[
     (1,1,-1,1),\qquad (1,0,0,0),\qquad (0,1,0,0).
\]
Their tensor, with the old high-line generators, is a literal ordinary source vector with output \(a\), including in the pre-restricted source. In particular \(\bar a\) is seen in the actual ordinary image at every absolute prime-power cap, beginning at depth one.

## 2. Symmetry forces the dyadic loss for the actual minimizer

Let \(\sigma_2=(1\,2)(3\,4)(5\,6)(7\,8)(9\,10)\) on shared sites. This actual site permutation fixes the rare sites, preserves the two shifted totals and both equalities, and carries the six old \(C\) preimages as a set. It permutes copied source factors with their actual [CP105 metric][cp105], hence is an isometry of each of the full or pre-restricted labelled sources. It intertwines the actual synthesis with the corresponding output permutation, which fixes \(a\) and \(\ell\).

The unique least-real lift of \(a\) is therefore fixed by \(\sigma_2\). Equivalently, averaging any lift with its translate stays in the same real fiber and strictly reduces its squared norm unless the lift is fixed. This is a symmetry of the original metric, not a choice of new orbit weights. The minimizer is rational in the original bases if one wants to discuss denominators: after removing the single common positive factor of the original first-plane and high-line lengths, the copied CP105 spectator tensor Gram, its true input restrictions, and the synthesis matrices are rational. The affine minimum is characterized by rational fiber equations and orthogonality to their rational kernel.

In a \(\sigma_2\)-fixed **label word**, the ten shared shifts occur in equal pairs. Their even sum forces the original rare label to be \(0\). The actual map \(Q\), with image \(U_0\), has zero \(x\)-row on the first rare site, so every vector in that word block is killed by \(\ell\circ\Phi_S\). In each nonfixed word-pair, the two complete source components of a \(\sigma_2\)-invariant vector give equal values under the invariant read. Summing therefore shows that
\[
  \ell\!\left(\Phi_S(E_S^{\sigma_2}\otimes\mathbb Z_{(2)})\right)
          \subset 2\mathbb Z_{(2)} .
\]
This excludes any \(2\)-local least-real lift of \(a\). It does not exclude other integral lifts: \(s\) already gives one with exactly the same entire ordinary output. In fact the fixed-source image meets the literal line \(\mathbb Z a\) in exactly \(2\mathbb Z a\), since \(s+\sigma_2s\) gives \(2a\). The corresponding localized equality holds over \(\mathbb Z_{(2)}\).

At each **absolute** cap \(2^h\) the exact marked ray in the reduction is \(2(\mathbb Z/2^h)\bar a\). The lower inclusion comes from ordinary invariant lifts. For the upper inclusion the same word-pair argument applies even to fresh solutions of \(\sigma_2 z=z\) **in the finite reduction of this actual admitted source**. This does not re-solve the good-mask equations at depth \(h\) or identify fresh and ordinary invariants elsewhere. At depth one this lifted marked ray is zero for invariant sources, while \(\bar a\) itself survives via \(s\).

The mark and the permutation both matter. The all-\(w_2\) output has a \(\sigma_2\)-fixed integral all-zero-label lift, so the argument makes no primal claim on that earlier read. Omitting the swap of \(5,6\) leaves the displayed literal lift \(s\) already fixed under the remaining swaps, so that smaller symmetry does not force the obstruction.

## 3. A sibling mark on the actual joint source at two and three

On the joint source only, let \(a'\) be the same tensor as \(a\) except for the actual \(y_{\rm loc}\) coordinate on each of the four designated shared slots. Its original literal witness \(s'\) uses the **same labels** as \(s\), with the local \(Q\)-preimage \((0,0,-1,0)\) at each changed designated slot. Thus \(a'\) is again primitive in both actual source orders. The dyadic proof is unchanged, with the invariant \(y_{\rm loc}^*\) read at the four designated slots.

Now let \(\sigma_3=(5\,7\,9)(6\,8\,10)\), which commutes with \(\sigma_2\) and acts by the same genuine isometries of copied shared slots. It fixes \(a'\). On each ordered designated pair take the fixed covector
\[
  y_{\rm loc}^*\otimes\big(y_{\rm loc}^*-x^*-2u^*\big).
\]
It kills a literal \(-\) pair on its first slot and a literal \(+\) pair on its second, by \(U_-:\ y_{\rm loc}=0\) and \(U_+:\ y_{\rm loc}-x=2u\). It evaluates to \(1\) on \(y_{\rm loc}\otimes y_{\rm loc}\). On the rare and free slots keep the old reads from \(\ell\). The resulting probe is \(\sigma_3\)-invariant and evaluates to \(1\) on the complete \(a'\). For a \(\sigma_3\)-fixed word not killed by a designated read, both designated pair labels have to be \(0\). The remaining six shifts occur in triples, so balance forces rare label \(0\). The first rare \(x^*\)-read kills that word. Nonfixed word orbits contribute multiples of \(3\). Consequently the unique inherited least-real lift of \(a'\) is not \(3\)-local, in either of the two source orders.

For simultaneous invariance under the commuting group generated by \(\sigma_2,\sigma_3\), the image on the **line** \(\mathbb Z a'\) is exactly \(6\mathbb Z a'\): the two distinct probes give divisibility by \(2\) and \(3\), and the sum of the six translates of \(s'\) has the complete output \(6a'\). On the original \(a\), by contrast, \(\sigma_3\) alone admits an ordinary fixed lift: take both designated pairs \(+\), take \((5,7,9)\) all \(-\), and \((6,8,10)\) all \(0\). The shared sum is \(1\), and all four designated \(w_2\) factors are in the actual \(+\) arm. Thus this wider-prime test does not claim a \(3\)-local failure on \(a\).

These are fixed original lines, with complete unchanged outputs and true source symmetries. Neither invariant-line index computes the exact denominator of the minimum, nor supplies a uniform metric correction, a statement about EX, or a full mixed determinant comparison.

[unit]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f5382b2ca4962b6eb1e051b7581722d57cdde949/research/foundations-rebuild/uniform-multi-cut-relation-loss.md#L60-L81
[chamber]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f5382b2ca4962b6eb1e051b7581722d57cdde949/research/foundations-rebuild/rare-class-raw-loss-in-two-score-windows.md#L5-L32
[cuts]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f5382b2ca4962b6eb1e051b7581722d57cdde949/research/foundations-rebuild/four-site-original-overlap-raw-frame.md#L5-L59
[price]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f5382b2ca4962b6eb1e051b7581722d57cdde949/research/foundations-rebuild/exact-index-for-a-two-level-original-price.md#L56-L70
[cp105]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f5382b2ca4962b6eb1e051b7581722d57cdde949/research/intrinsic-comparison/four-letter-filtrations.md#L18-L53

[Standalone exact checker](../../computations/support/least-real-lifts-and-ordinary-marks-on-the-four-site-restrictions.py) · [Expected output](../../computations/support/least-real-lifts-and-ordinary-marks-on-the-four-site-restrictions-output.txt). Independent exact controls enumerate all 59,049 original shared-label strings, the claimed fixed and nonfixed orbits and the literal local coordinate equations. This is a primal test on the two stated complete outputs, not a consequence of the earlier dual metric calculation.
