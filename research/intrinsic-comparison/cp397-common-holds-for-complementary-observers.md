# CP397: restoring the old mixed entry needs at least four common holds

**Absolute Shtukas · fixed original marked square.** Independent construction search and dyadic audit on the original raw carrier.

Let \(A=(Y_{12},Y_{23})\) and \(C=(Y_{01},Y_{30})\) be the complementary adjacent short observers of the [original CP397 square][square]. Although two extra integral linear measurements suffice for \(A\) alone to retain its old mixed Gram entry \(-1/17\) in an integral orthogonal raw section at 2 and 7, **at least four common extra measurements are needed to do this for \(A\) while giving an integral orthogonal raw section even without a metric-entry requirement for \(C\)**. This lower bound is already dyadic and allows any integral linear measurements of the original 168 coordinates.

## A dimension obstruction in the original metric

Work over \(R_2=\mathbf Z_{(2)}\). On the independent raw coordinates the metric is \(4I_T\oplus G_U\): \(T\) comprises the six tags at each of sites 0, 1, 2, and \(U\) the six site-3 tags and the 48 free axes, with \(G_U=3I_6\oplus I_{48}\). Tied axes pull back integral linear measurements to this actual raw source, and killed axes contribute zero. For an onto augmented observer \(L\) with an \(R_2\)-integral real least section \(D\), put \(E=DL\). The orthogonal idempotent obeys
\[
 G_U E_{UT}=4E_{TU}^{\mathsf T}.
\]
Thus \(E_{UT}=0\) modulo two. In the rest of the argument take all reductions modulo two. The block \(E_{TT}\) is symmetric and idempotent, and \(\ker E_{TT}=\ker L_T\): if \(E_{TT}x=0\) then \(E(x,0)=0\), and \(LD=I\) forces \(L_Tx=0\). The converse is direct. Therefore \(V_L=\operatorname{row}L_T=\operatorname{im}E_{TT}\) is nondegenerate for the standard dot product. Also \(\ker D_U=\operatorname{im}L_T\): the forward inclusion follows by \(y=L D y=L_TD_Ty\) when \(D_Uy=0\), and the reverse follows from \(E_{UT}=0\).


Here is the useful strengthening when **all** fixed-extra short basis columns for the first observer have independent \(U\)-parts modulo two. For shared extra measurements \(B\), take \(L_A=(A,B)\). The subspace of its target spanned by the short coordinate vectors is disjoint from \(\ker D_{A,U}=\operatorname{im}L_{A,T}\). Thus \(B_T x=0\) implies \(A_T x=0\), or
\[
  \operatorname{row} A_T\ \subseteq\ \operatorname{row} B_T.
\]
If \(\operatorname{row} A_T+\operatorname{row} C_T\) contains a totally isotropic \(d\)-dimensional subspace, that subspace is contained in the nondegenerate \(\operatorname{row}(C_T,B_T)\). This row space must have dimension at least \(2d\): the orthogonal complement of the isotropic subspace inside it has codimension \(d\) and contains the subspace itself. Counting rows gives \(2d\le r_C+k\), for \(r_C\) short measurements of the second observer and \(k\) independent common holds.

Onto augmented ambient bases are not necessary for this negative direction. If both fixed-extra short fibres are full, use the same free basis of the actual image of the shared extra measurements over the DVR \(R_2\). The resulting augmented observers are onto because the short readings can be changed arbitrarily within the actual kernel of the extra measurements. An integral real least section on each actual image then meets the proof hypotheses.

## Evaluation for the two named observers

Let \(e_i\) be the indicator of the six original tags at site \(i\) in \(T\). The rows of \(A_T\) reduce to \(e_2,0\). If its two fixed-extra basis columns retain an odd real mixed entry (in particular \(-1/17\)), their reduced \(U\)-pairing is 1, because the even-weight block contributes zero. The literal sum of their site-3 tag coordinates has values 0 and 1, since it is \(Y_{23}\) modulo two. The first \(U\)-vector is nonzero by the odd pairing and the second cannot equal it, so they are independent even if free-axis components occur. Therefore \(e_2\) must lie in \(\operatorname{row}B_T\). Since the rows of \(C_T\) are \(e_1,e_0\), its augmented row space contains all of \(e_0,e_1,e_2\). These distinct six-tag indicators form a totally isotropic three-space. With \(r_C=2\) the bound is \(k\ge4\).

This obstruction does not require the old \(C\) cross, a condition at seven, or any hidden-image claim to rule out three common holds. It does not assert that four holds suffice for both specified old crosses. The one-cut results remain valid; the obstruction is to using the same extra measurements.

## Control: allowing the mixed entries to change

Use the literal source tag \(P_i\) at each site, respectively \(\texttt{0123},\texttt{1023},\texttt{2013},\texttt{3012}\). The three common measurements \(P_0,P_1+P_2,P_3\) already give raw sections at both 2 and 7 if the old mixed entries are not imposed. The least-section formula \(D=G^{-1}L^\mathsf{T}(LG^{-1}L^\mathsf{T})^{-1}\) on the literal source tags gives:

| Common measurements | \(A\) raw denominator | \(C\) raw denominator | \(A\) short cross | \(C\) short cross |
|---|---:|---:|---:|---:|
| \(P_0,P_1+P_2,P_3\) | 975 | 1185 | \(-18/325\) | \(-16/79\) |
| \(P_0,P_1,P_2,P_3\) | 85 | 115 | \(-6/85\) | \(-24/115\) |

All denominators are prime to 14. Tied coordinates are obtained by original duplication; the independent free coordinates are zero in these least lifts. In both tests, any chosen extra readings can be represented on the indicated tags and each aggregate can then be completed on one unheld literal tag per site. The same holds for any difference at fixed short and extra values. Consequently the original hidden lattices survive exactly: with the original residual word ordering they are \(u-2v\in7R\) for \(A\) and \(2u-v\in7R\) for \(C\), with full marginals and genuine capped images from the shared raw source. The chosen horizontal shifts differ from the original horizontal lifts by actual short-kernel elements, so the named residue functionals are the same.

For exact arithmetic on the two controls run `node computations/support/cp397-common-holds-for-complementary-observers.js | diff -u computations/support/cp397-common-holds-for-complementary-observers-output.json -`. The replay reconstructs all 24 original source tags, the inherited weights (including tie contributions), and the literal aggregate rows, then performs exact rational inversion and checks every right-inverse entry. The lower bound is the block argument above, not a search over hold matrices.

[square]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7cad1ce304bcbaa0fe90eafcaf81ff765fae9c9b/research/intrinsic-comparison/cp397-orthogonal-observer-sections-at-two-and-seven.md
