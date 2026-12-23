# Absolute digit cost of weighting the original radial grades

**AP27BC.** Assigning different scalar weights to neighboring intermediate grades changes the original endpoint grade projections. The first changed ordinary digit occurs at the valuation of the weight difference. A single projected map then detects a definite total cost over many weight changes, even when the weights agree to a fixed earlier depth.

Use the [original ordinary reconstruction](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md) and the three literal radial splittings \(E_{21},E_{23},E_{13}\) of [AP27BA](triangular-stages-of-the-original-cross-zero-projection.md). The obstruction concerns a weighted comparison map, not the unweighted product \(M=-DU\). It gives neither an \(o(\sqrt T)\) upper nor a square-root lower for the separated rank sum, and no actual W anchor comparison.

## 1. The original marks that a grade weight would have to preserve

Use a finite radial mesh containing a nondegenerate compact interval \(I\subset (0,\infty)\), with opening cuts at zero and the actual final unsplit tail. The mesh spacing on \(I\) is \(\theta\); use full interior cells and adjacent pairs in them. As in BA, the identity-coordinate maps \(U:E_{21}\to E_{23}\) and \(D:E_{23}\to E_{13}\) are ordinary isomorphisms of the actual zero carrier expressed between these splittings. They are respectively lower and upper triangular in increasing radial order. Their diagonal grade maps and those of their inverses are the genuine quotient isomorphisms at every ordinary depth.

Keep the intermediate scalar weights as the **one** genuine ordinary endomorphism
\[
             W=\bigoplus_c w_c\,\mathrm{id}_{E_{23,c}}
\]
with \(w_c\in\mathbb Z\). (The prime-three assertion also works with \(w_c\) in \(\mathbb Z_3\).) It is not a family of separate output scalings. If this intermediate weighting merely changed an internal normalization while preserving the original receiver **grade subobjects**, its transported operator \(O=DWD^{-1}\) would have to preserve those grades. Since \(W\) already preserves the original common \(B_3\) prefixes, it would suffice to preserve the original receiver \(A_1\) tails as well; the intersections of the two flags are the literal \(E_{13,j}\). Preserving only the common prefixes does not suffice.

By ordinary triangular matrix multiplication, including at the same finite marked depth on every leg,
\[
 \begin{split}
 O_{jj}&=w_j\,\mathrm{id}_{E_{13,j}},\\
 O_{j,j+1}&=(w_{j+1}-w_j)\,D_{j,j+1}D_{j+1,j+1}^{-1}.                \tag{1}
 \end{split}
\]
Indeed \(OD=DW\) at the \((j,j+1)\) block has only two terms, and the next diagonal map of \(D\) is invertible. No complement is modified. On the source end, \(O'=U^{-1}WU\) is lower triangular with
\[
 O'_{jj}=w_j\,\mathrm{id}_{E_{21,j}},\qquad
 O'_{j+1,j}=(w_{j+1}-w_j)\,U_{j+1,j+1}^{-1}U_{j+1,j}.                \tag{2}
\]
Here one would have to preserve the original \(B_1\) prefixes in addition to the already fixed \(A_2\) tails. The equations illustrate why a grade weight on the intermediate carrier need not represent a benign weight on either original marked end.

## 2. A definite first altered absolute digit on each actual adjacent grade

The two adjacent entries \(D_{j,j+1},U_{j+1,j}\) have generic rank and original 3-adic depth-one image rank \(\ge c_I\theta\), uniformly for sufficiently fine meshes and interior pairs. This is the [pointwise fixed-scaled-gap lower of AP27BA §4](triangular-stages-of-the-original-cross-zero-projection.md#4-direct-blocks-or-later-contributions-on-a-separated-rectangle), using the [positive original profile of AP27AT](original-gaussian-projection-profile-and-rank-variation.md#3-a-nonzero-profile-at-every-fixed-scaled-gap-for-generic-rank-and-p3): for \(D\) the true score is the negative same-side \(S_3\) transition with the two radial indices reflected; for \(U\) it is the positive same-side \(S_2\) transition; choose \(T=1/\theta\) and \(\delta T=1/2\) to fit both literal width-\(\theta\) adjacent bins of the actual same-side transition. This only uses a fixed scaled gap, with centers in the indicated compact interval. The maps of identity in the quotient and the unit zero-projection signs preserve their actual ranks.

For \(v_j=v_3(w_{j+1}-w_j)<\infty\), (1) therefore gives an exact nonzero **off-grade** contribution in the ambient digit
\[
 3^{v_j}E_{13,j}/3^{v_j+1}E_{13,j}.
\]
It is zero in the earlier ambient digits, and its image rank in this digit is at least \(c_I\theta\). The absolute position is \(v_j\) in the original ordinary row. There is no separate per-cell source dilation or reset. More generally
\[
       w_{3,H}(\operatorname{im}O_{j,j+1})
                      \ \ge\ c_I\theta (H-v_j)_+ .                  \tag{3}
\]
If \(w_{j+1}=w_j\) put \(v_j=\infty\), giving zero. To justify (3), a primitive source reduces onto each lower depth. Multiplication by \(3^{v_j}\) identifies the lower ordinary image at depth \(H-v_j\) with its corresponding shifted image in the ambient at depth \(H\). Given a nonzero depth-one image of an ordinary map, the image of its product with the \(k\)-th ambient power contains a copy of that entire residue image in the \(k\)-th ambient digit, by lifting the residue source from the primitive domain and multiplying the lift. The last-layer kernels and their lengths therefore give \(w_{3,H-v_j}\ge (H-v_j) w_{3,1}\) for the unshifted adjacent map. This argument uses the actual image of the original map and literal multiplication, not a claim that the raw image is primitive. It applies without alteration to (2).

In particular, preserving the original receiver or source marked grades at **every** ordinary depth forces \(w_{j+1}=w_j\) on all these adjacent pairs. Preserving them at a single depth \(H\) forces the corresponding weights to agree modulo \(3^H\). The same exact generic calculation forces equality of rational weights if the literal generic grades are preserved, since the nonzero scalar multiples of their positive adjacent ranks remain positive.

## 3. Weighted count realized by one actual projected map, not a sum of support degrees

Of the pairs with both endpoints interior to \(I\), choose the even or odd parity of \(j\) with at least half the sum of \((H-v_j)_+\). Within the actual receiver splitting project \(O\) from the primitive sum of the \(E_{13,j+1}\) for these \(j\)'s to the primitive sum of the \(E_{13,j}\) for the same \(j\)'s. The two grade lists are disjoint. In increasing order its matrix is upper triangular: a strictly greater selected row \(j'>j\) has \(j'\ge j+2\), so the genuine upper triangle gives zero in source grade \(j+1\). Its diagonal consists of the actual adjacent maps (1). For a block-triangular map the image length is at least the sum of the diagonal image lengths: inductively project to the last output and add the image of the subsource with last input zero in its kernel. This ordinary argument uses neither generic ranks at \(3\) nor additivity of overlapping images. Thus one genuine off-grade map on this fixed ordinary carrier has at least
\[
        \frac{c_I\theta}{2}\sum_{\text{interior }j}(H-v_j)_+
      = \frac{c_I\theta}{2}
        \sum_{k=1}^H\#\{j:w_{j+1}\not\equiv w_j \pmod{3^k}\}         \tag{4}
\]
depth-\(H\) image length. The corresponding source-end test uses the opposite parity-directed projection of (2) and the genuine lower triangle. In the generic sort the lower bound is \(c_I\theta/2\) times the number of unequal adjacent rational weights.

For example alternating the weights \(1\) and \(1+3^v\) across \(I\) retains the original residue up to depth \(v\) (the added operator differs from identity by a factor \(3^v\)). Nevertheless at depth \(v+1\) it creates an actual off-grade image of rank bounded below independently of \(\theta\), using one common map with disjoint primitive source and receiver grade groups as above. Likewise the consecutive diagnostic \(w_c=3^c\) on \(I\) has \(v_j=j\) after numbering the interval from zero; at a common depth on the order of the number of its grades, (4) is linear in that depth. The powers of 3 here define a weighted comparison endomorphism, not an invertible ordinary normalization. Neither this weighting nor the unit contrasts can be treated as cost-free on the original graded ends.

## 4. Forced scalars and the cost of an additive correction

Suppose an ordinary endomorphism of the zero carrier preserves the actual \(A_2(r_c)\) tails and \(B_3(r_c)\) prefixes, and its induced maps on the original \(A_2(r_c)/A_2(r_{c+1})\) grades are the prescribed scalars \(w_c\). Each \(E_{23,c}\) is the intersection of one of these tails and one of these prefixes. It is therefore invariant and maps isomorphically to its designated quotient; on this actual intermediate grade the endomorphism must equal \(w_c\,\mathrm{id}\). Since the primitive grades split the row, the endomorphism is exactly \(W\). The same argument works at any fixed ordinary depth with the scalar maps understood in that sort. Thus preserving both marked intermediate flags does not leave a further off-diagonal adjustment with those grade scalars.

For a separate quantitative statement, allow any additive correction \(N\) to \(W\), without assuming preservation of those intermediate flags. At fixed depth \(H\), denote by \(\iota\) and \(\pi\) the exact disjoint original receiver-grade inclusion and projection chosen for (4). In the receiver chart,
\[
  \pi D(W+N)D^{-1}\iota
       =\pi DWD^{-1}\iota+\pi DND^{-1}\iota .
\]
If the corrected map preserves the original receiver grades, the left side vanishes because the two grade lists are disjoint. Since \(D\) is an ordinary isomorphism, the length of the image of the second summand is at most \(w_{3,H}(\operatorname{im} N)\). Thus a correction that removes this off-grade component must itself have image length at least (4). If it leaves some off-grade image, the sum of that remaining length and the correction length is at least (4) by rank subadditivity. The opposite triangular projection gives the same assertion on the source end; the two bounds are not added. The generic version uses the corresponding generic ranks and the count of unequal consecutive scalars.

These are restrictions on scalar weights relative to the **actual** marked ends, not on all imaginable changes of presentations. They do not give a rank bound for \(M\), a fixed-gap curvature value, or a comparison of actual scored windows. No real price or physical lift metric is reset.
