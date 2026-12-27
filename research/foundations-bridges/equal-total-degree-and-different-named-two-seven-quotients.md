# Equal total degree and different named quotients at two and seven

On one actual two-band overlap of AP-007.26b.2, keep the same inherited real metric and the same two ordered names, LL and MM. The two raw lattices on these rows have equal real covolumes. The inclusions of the original paid two-column lattice into them also have the same ordinary Smith invariants, hence the same unlabelled OpenAI local matrix price. Nevertheless, the entire charge at both primes belongs to the LL row in one comparison and to the MM row in the other. The difference is visible both in a relative fresh kernel and in an independent absolute depth-two raw image. It cannot be removed by one isometry or one ambient \(p\)-local integral isomorphism preserving both named lines.

## 1. The original arrays and the literal two-row overlap

Use the full common scalar patch of [AP-007.26b.2, §§1–3][bands], or one common primitive copy transported as specified there. Its two product patterns are \(\mathsf A=A\boxtimes B\) and \(\mathsf B=B\boxtimes A\). Keep its actual site permutation on the second physical domain and **do not** reverse the ordered source names. The permutation preserves the two actual total scores on every name. In the shared lexicographic output coordinates let \(q=14\) and \(u_0=(14,4,49,14)^t\). The actual raw targets are
\[
 P_{\mathsf A}=\mathbb Zu_0+
   (q\mathbb Z\oplus q\mathbb Z\oplus q\mathbb Z\oplus q^2\mathbb Z),\qquad
 P_{\mathsf B}=\mathbb Zu_0+
   (q^2\mathbb Z\oplus q\mathbb Z\oplus q\mathbb Z\oplus q\mathbb Z).
\]
In each pattern this is the image of the union of the two literal split selections of AP-007.26b.2: LL and MM together with its own three pure donors (LK, HL, KH on \(\mathsf A\); MH, HK, KM on \(\mathsf B\)). The two relative determinant pairs, obtained by placing LL or MM first before the three stated donors, are \((-870436,-9792389)\) and \((-10663021,196)\), each with gcd one. Thus containment of the selected columns is enough for exact equality with the displayed raw targets, with no saturation. Not every offered name is asserted to lie in the same raw target on both patterns.

The unchanged original paid columns LL and MM are \(q^2e_1,q^2e_4\) on both sides. Define
\[
 U=\mathbb Re_1+\mathbb Re_4,\qquad
 D=q^2\mathbb Z e_1\oplus q^2\mathbb Z e_4,\qquad
 L_\epsilon=P_\epsilon\cap U.
\]
The two literal intersections are
\[
 L_{\mathsf A}=q\mathbb Z e_1\oplus q^2\mathbb Z e_4,\qquad
 L_{\mathsf B}=q^2\mathbb Z e_1\oplus q\mathbb Z e_4.                     \tag{1}
\]
In fact the intersection calculation also works **inside the original four-row reduction** at each \(p^h\), \(p=2,7\). Write \(R_h=\mathbb Z/p^h\). Using the triangular bases in [AP-007.26b.2, lines 65–70][bases], an \(\mathsf A\)-element is
\((qa,qb+4k,qc+7k,qk)\). Vanishing of the middle entries in \(R_h\) forces \(k\in qR_h\), since \(7\) is a unit at \(2\) and \(4\) at \(7\). Conversely every such \(k\) permits the two middle entries to vanish. An \(\mathsf B\)-element is
\((q^2a+56b+98c,2b,7c,qd)\). Vanishing of \(2b,7c\) makes their contributions to the first coordinate vanish, since \(56=28\cdot2\) and \(98=14\cdot7\). The same calculation over \(\mathbb Z\) gives (1), with \(q\mid k\) in the first case. In particular at the *absolute* cap \(p^2\), the nonzero ambient vector \(qe_1\) belongs to the \(\mathsf A\) raw image but not the \(\mathsf B\) image; \(qe_4\) does the reverse. The original paid columns \(q^2e_1,q^2e_4\) themselves are zero at this absolute cap on both sides.

## 2. Coarea in the same real norm

Use the copied physical metric and the actual site transport of [AP-007.26b.2, lines 47–51][metric]. The pure LL and MM axes keep their names under that transport. Restrict the transported positive target metric \(H\) of [AP-007.26c.2, §4][coarea] to \(U\); this is one inherited metric on the compared plane, not a new metric on each raw presentation. We do not assume orthogonality or reset either line to unit length.

Use the actual labelled projection \(\pi_{\rm LL}(xe_1+ye_4)=xe_1\), with kernel \(\mathbb Re_4\), and give its target the quotient norm. Put \(c=\|\operatorname{proj}_{e_4^\perp}e_1\|_H\), \(d=\|e_4\|_H\), both positive. The respective (quotient image, kernel) covolumes are
\[
 \begin{array}{c|cc}
     & {\rm LL\ quotient} & {\rm MM\ kernel}\\ \hline
  D             &q^2c&q^2d\\
  L_{\mathsf A} &qc&q^2d\\
  L_{\mathsf B} &q^2c&qd .
 \end{array}
\]
By exact coarea, the last two full real covolumes both equal \(q^3cd=q^3\sqrt{\det(H|_U)}\) in the fixed \(e_1,e_4\) coordinates. With the convention *log covolume of paid \(D\) minus log covolume of raw \(L_\epsilon\)*, the ordered differences (LL quotient, MM kernel) are \((\log q,0)\) and \((0,\log q)\); for *paid minus raw* Arakelov degree, both signs reverse. These are ratios of covolumes, not the operator norm of the identity \(D\hookrightarrow L_\epsilon\) on the real plane.

This is the actual kernel/image coarea underlying [Sernau, LogVolume.lean, lines 171–178][svolume] and the quotient-norm degree in [SlopeInequality.lean, lines 76–89][sdegree]. Alpöge's [image-plus-kernel rank identity, M96269.lean, lines 49–51][arank] gives the corresponding rank bookkeeping, not a metric or a marked comparison by itself. Here coarea is verified directly on the original overlap, without treating any full external comparison theorem as an axiom.

## 3. Relative local charge and its named row

For this calculation the modulus is **relative to the true domain and target lattices**: reduce \(D/p^hD\) and \(L_\epsilon/p^hL_\epsilon\) separately, in their literal LL and MM generators from (1). The inclusion is \(\operatorname{diag}(q,1)\) on \(\mathsf A\), and \(\operatorname{diag}(1,q)\) on \(\mathsf B\). The ordinary whole Smith invariants are \((1,14)\) in both cases; at either \(p=2\) or \(7\) the full relative cokernel length is \(\min(h,1)\).

The old LL projection, restricted to this inclusion and with target \(\pi_{\rm LL}(L_\epsilon)/p^h\pi_{\rm LL}(L_\epsilon)\), is \([q,0]\) versus \([1,0]\). The ordinary integral kernel of this projection on \(D\) is its MM line. The freshly solved relative kernel at depth \(h\ge1\) is \(p^{h-1}R_h\oplus R_h\) on \(\mathsf A\), and \(0\oplus R_h\) on \(\mathsf B\). Thus its excess over the ordinary MM reduction is exactly one \(p\)-digit versus zero. On the named MM kernel line the scalar inclusion has the opposite local indices. This is precisely the finite rank scalar instance of [Sernau's truncated index and fresh-versus-ordinary kernel law][sindex]. Summing the local indices times \(\log p\), the labelled LL difference is \(\log2+\log7=\log14\) versus zero, and the MM difference is the reverse, exactly as in the real log-covolume computation. This freshly solved last layer does not assert a fresh modular section in the full four-row patch, and is not the absolute vector \(qe_1\) from §1.

For the scale-one two-index matrix example in [OpenAI's simultaneous adelic comparison, lines 257–264][oai], both relative inclusion matrices give \(H_{\rm geom}=\log2\) and \(P_\lambda=\log(1+p^{-\lambda})\) at \(p=2,7\). Their first-order losses are both \((\log p)/2\) by [lines 1032–1036][derivative]; multiplying by rank recovers the total indexed weight \(\log p\). The rank-one formula for the actual LL image gives instead \(P_\lambda=-\lambda\log p\) versus \(0\), hence gives the labelled difference above without interchanging names. This uses the local Smith formula for these integral matrices, not a claim that the real physical norm is an OpenAI random comparison realization.

## 4. Failure of transport preserving the two marks

An isomorphism \(L_{\mathsf A}\to L_{\mathsf B}\) preserving the two named rational lines has to stretch them by \(\pm q,\pm q^{-1}\), respectively. Thus it has determinant of absolute value one, but its operator norm on the common \(H\)-space is at least \(q\) and its minimum stretch at most \(q^{-1}\), as seen on the two eigenlines themselves. This rules out an \(H\)-isometry even if one allows rescaling the representatives of the marks. An ambient \(\mathbb Z_{(p)}\)-isomorphism preserving both named lines cannot do the job at either prime: sending the corresponding raw line intersections forces valuations \(+1,-1\), and an ambient integral isomorphism must have both valuations zero. The absolute depth-two witness of §1 is a direct named comparison in the original reduction, independent of this norm argument. A row swap matches the two diagonal descriptions but exchanges the original names, and need not be an isometry of \(H\).

The failure concerns only transport preserving these two original lines in the stated patch. It neither contradicts the cited unlabelled source rules nor changes the existing full AP-007.26b.2 primitive section. It does not establish a common metric on other native carriers or the general mixed determinant estimate.

[bands]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/011573d7936dbc2235486b5e92ceb3aaeed6ec8e/research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md#L5-L45
[bases]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/011573d7936dbc2235486b5e92ceb3aaeed6ec8e/research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md#L65-L70
[metric]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/011573d7936dbc2235486b5e92ceb3aaeed6ec8e/research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md#L47-L51
[coarea]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/011573d7936dbc2235486b5e92ceb3aaeed6ec8e/research/foundations-rebuild/unequal-supported-sums-and-removed-patterns.md#L119-L136
[svolume]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/RankModule/LogVolume.lean#L171-L178
[sdegree]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Degree/SlopeInequality.lean#L76-L89
[sindex]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/IntegralStructure.lean#L78-L145
[arank]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M96269.lean#L49-L51
[oai]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L257-L264
[derivative]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1032-L1036

## Exact replay

[Standalone checker](../../computations/support/equal-total-degree-and-different-named-two-seven-quotients.py) · [Expected output](../../computations/support/equal-total-degree-and-different-named-two-seven-quotients-output.txt). The checker uses the original four-row bases, preserves both named axes, and distinguishes the two kinds of finite cap. It does not choose a different real norm for either target.
