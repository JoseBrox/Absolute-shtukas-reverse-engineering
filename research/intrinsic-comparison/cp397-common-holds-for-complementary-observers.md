# CP397: five common holds restore both old mixed entries, and fewer cannot

**Absolute Shtukas · fixed original marked square.** Independent construction search and dyadic audit on the original raw carrier.

Let \(A=(Y_{12},Y_{23})\) and \(C=(Y_{01},Y_{30})\) be the complementary adjacent short observers of the [original CP397 square][square]. Although two extra integral linear measurements suffice for \(A\) alone to retain its old mixed Gram entry \(-1/17\) in an integral orthogonal raw section at 2 and 7, **at least four common extra measurements are needed to do this for \(A\) while giving an integral orthogonal raw section even without a metric-entry requirement for \(C\)**. Restoring both old crossed entries needs at least five. Both lower bounds are already dyadic and allow integral linear measurements of all the original 168 coordinates. Five common holds attain the lower bound while preserving both original hidden lattices, even if the five measurements must use original source tags only.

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


## Retaining both old crossed entries needs at least five common holds

Assume there are exactly four shared holds meeting the integrality requirement and retaining \(A\)'s old odd cross. The preceding proof forces \(V_C\) to have dimension exactly six and \(B_T\) to have rank four; \(V_A=\operatorname{row}B_T\) is nondegenerate. In particular \(L_{C,T}\) is onto modulo two, and therefore onto over \(R_2\). The identity \(G_U E_{UT}=4E_{TU}^{\mathsf T}\) now gives \(D_{C,U}\) divisible by four: apply \(E_{UT}=D_{C,U}L_{C,T}\) to an integral right inverse for \(L_{C,T}\).

Continue modulo two. Put \(J=\langle e_0,e_1,e_2\rangle\). Nondegeneracy of \(V_C\) means its pairing with \(J\) spans \(J^*\); the two \(C_T\) rows lie in \(J\) and pair trivially, so \(\operatorname{row}B_T\) itself supplies duals \(b_0,b_1,b_2\), with \(e_i\cdot b_j=\delta_{ij}\). It has basis \(e_2,b_0,b_1,b_2\); \(V_C\) has basis \(e_0,e_1,e_2,b_0,b_1,b_2\). In the ambient \(T\) dot product the characteristic vector is \(e_0+e_1+e_2\), so every \(b_i\) has self-pairing one. Since \(e_2\) pairs only with \(b_2\), nondegeneracy of \(\operatorname{row}B_T\) forces the \(2\times2\) Gram of \(b_0,b_1\) to be invertible. With both diagonals one, this says \(b_0\cdot b_1=0\).

The two fixed-extra \(C\) columns have \(T\)-parts in \(V_C\), since the projection reduces to \(E_{TT}\) there. They pair with \(C_T=(e_1,e_0)\) by the identity and with \(B_T\) by zero. If \(S_{ij}=b_i\cdot b_j\), they must therefore be \(b_1+\sum_i S_{i1}e_i\) and \(b_0+\sum_i S_{i0}e_i\). Their dot product is \(S_{01}=0\). In the original real rational Gram, the contribution from \(T\) is consequently divisible by eight over \(R_2\), and the \(U\)-contribution by sixteen. But the old \(C\) cross is \(-4/23\), of valuation two. It cannot be the new cross.

Thus no four common holds allow *both* old crossed entries, even if all free-axis linear measurements are allowed and there is no condition on the hidden images. At least five are needed in this class; the construction below attains the bound.

## Control: allowing the mixed entries to change

Use the literal source tag \(P_i\) at each site, respectively \(\texttt{0123},\texttt{1023},\texttt{2013},\texttt{3012}\). The three common measurements \(P_0,P_1+P_2,P_3\) already give raw sections at both 2 and 7 if the old mixed entries are not imposed. The least-section formula \(D=G^{-1}L^\mathsf{T}(LG^{-1}L^\mathsf{T})^{-1}\) on the literal source tags gives:

| Common measurements | \(A\) raw denominator | \(C\) raw denominator | \(A\) short cross | \(C\) short cross |
|---|---:|---:|---:|---:|
| \(P_0,P_1+P_2,P_3\) | 975 | 1185 | \(-18/325\) | \(-16/79\) |
| \(P_0,P_1,P_2,P_3\) | 85 | 115 | \(-6/85\) | \(-24/115\) |

All denominators are prime to 14. Tied coordinates are obtained by original duplication; the independent free coordinates are zero in these least lifts. In both tests, any chosen extra readings can be represented on the indicated tags and each aggregate can then be completed on one unheld literal tag per site. The same holds for any difference at fixed short and extra values. Consequently the original hidden lattices survive exactly: with the original residual word ordering they are \(u-2v\in7R\) for \(A\) and \(2u-v\in7R\) for \(C\), with full marginals and genuine capped images from the shared raw source. The chosen horizontal shifts differ from the original horizontal lifts by actual short-kernel elements, so the named residue functionals are the same.

For exact arithmetic on the two controls run `node computations/support/cp397-common-holds-for-complementary-observers.js | diff -u computations/support/cp397-common-holds-for-complementary-observers-output.json -`. The replay reconstructs all 24 original source tags, the inherited weights (including tie contributions), and the literal aggregate rows, then performs exact rational inversion and checks every right-inverse entry. It also checks the two determinants used in the aggregate rigidity argument. The lower bound is the block argument above, not a search over hold matrices.

## Retaining both old aggregate sections is impossible

Even permitting more than four common holds cannot repair the two observers while keeping *both* old aggregate horizontal sections and *both* old crossed entries. If each old aggregate section is preserved on the full real short plane, their column spans are contained in the allowed aggregate differences at fixed holds. Together their four columns are independent: the determinant of their integral numerators listed below is \(8211=21\cdot17\cdot23\). Thus the allowed differences fill all four aggregate dimensions. No separate hidden-image hypothesis is needed for this negative direction.

The least real norm on the constrained raw source over each aggregate \(X\) defines an aggregate Gram \(G_0+\Delta\), with \(G_0=\operatorname{diag}(4,4,4,3)/6\) the unconstrained least Gram and \(\Delta\succeq0\). For affine fixed holds use the tangent at that slice throughout. Write \(D_A,D_C\) for the old aggregate least sections and \(K_A,K_C\) for bases for their short kernels. Keeping both aggregate sections gives \(D_A^{\mathsf T}\Delta K_A=D_C^{\mathsf T}\Delta K_C=0\) by orthogonality. Keeping both old crossed entries adds the two off-diagonal conditions \((D_A^{\mathsf T}\Delta D_A)_{12}=(D_C^{\mathsf T}\Delta D_C)_{12}=0\).

These are ten independent linear conditions on the ten symmetric entries. For a reproducible integer test, the columns of \(17D_A\) are \((0,8,1,-2),(0,-3,6,5)\); those of \(23D_C\) are \((8,7,0,-8),(3,-6,0,20)\). Use \(K_A=((1,0,0,0),(0,1,-2,4))\) and \(K_C=((1,-2,0,-1),(0,0,1,0))\). In entry order \(00,11,22,33,01,02,03,12,13,23\), the row for \(u^{\mathsf T}\Delta v\) has entry \(u_i v_i\) for \(ii\) and \(u_i v_j+u_j v_i\) for \(ij\). Stack the four \(A\) section-kernel rows (section column first in the loop), the four \(C\) rows, and the two section cross rows. Its determinant is \(-2711460724560\equiv6\bmod11\). The matrix therefore forces \(\Delta=0\).

Equality of the constrained and unconstrained aggregate least norms forces their raw least lifts to coincide, by strict positivity of the original metric. For the basis directions of \(A\) the original equal-tag least lifts fail dyadic integrality. Thus any simultaneous integral realization preserving the two crosses must change at least one of the old aggregate horizontal sections. This is separate from the four-hold lower bound: it obstructs exact matching of the two targets even with arbitrarily many common measurements, not matching two scalar entries on new slices.


## A five-hold construction using original free coordinates

If measurements of the original free axes are allowed, exactly five common holds are necessary and sufficient for both original crossed entries and both original hidden lattices. The construction uses four measurements of original tags and one linear measurement involving four originally free axes; it does not give a tag-only upper bound.

Write \(a=Y_{12},b=Y_{23},c=Y_{01},d=Y_{30}\), keeping all four names. With the same four literal tags \(P_i\) as in the control above, take the measurements
\[
 P_0,\qquad P_2+2P_1,\qquad 5P_1+3P_3,\qquad 85P_1-a.
\]
At fixed zero values this sets \(P_i=s_i a\), where \(s=(0,1/85,-2/85,-1/51)\). Over \(R\) this condition is solvable for all \(P_i\) at given holds and aggregates, since the four-by-four pin coefficient determinant is a unit up to sign (\(255\)). The conditional aggregate norm at fixed pin measurements is computed by equal division on the five remaining tags at each site:
\[
 \sum_i w_i\left(P_i^2+(X_i-P_i)^2/5\right),\qquad (w_i)=(4,4,4,3).
\]
The two short crosses with these four holds alone are \(-1/17\) for \(A\) and \(-9288/46759\) for \(C\). In the \(A\) horizontal \(a\)-direction the aggregate is \((0,8/17,1/17,-2/17)\). In particular \(g=c+4d\) vanishes on that column.


Use four originally free axes \(z_1,z_2,z_3,z_4\), namely \(\texttt{0123/2/0},\texttt{0123/2/1},\texttt{0132/2/0},\texttt{0132/2/1}\) in the original descriptor/edge/depth convention. They have unit metric weights and do not enter any old \(Y\) row. With \(r=(93,110,111,117)\), hold the **single** measurement
\[
 W=r\cdot z-17 g .
\]
Its least free vector at fixed \(X,W\) is \(z=r(W+17g)/46759\), since \(r\cdot r=46759\). At \(W=0\) the extra energy is \((289/46759)g^2\). The three directions orthogonal to \(r\) need not be held; the genuine least lift makes them zero. The earlier eight-hold construction pinned them separately and gave the same crossed entries.

The \(C\) short Gram changes by exactly this quadratic term, since \(g=c+4d\) is fixed on each \(C\) fibre. Its cross becomes \((-9288+4\cdot289)/46759=-4/23\). The extra term does not alter the previous \(A\) \(a\)-column, since that least lift already makes \(g=0\). Its pairing with the new \(b\)-column is unchanged: the latter differs in the old \(A\) kernel and was orthogonal to the old \(a\)-column for the former conditional energy; the new term pairs zero on the \(a\)-column. Thus the \(A\) cross remains \(-1/17\).

The full augmented sections, for arbitrary values of the five holds, use the actual diagonal raw metric \(G\) and each literal set of seven rows \(L\) in \(D=G^{-1}L^{\mathsf T}(LG^{-1}L^{\mathsf T})^{-1}\). Exact inversion in the companion replay gives least common denominators \(336116775\) and \(3506925\) for \(A\) and \(C\), both units at 2 and 7, and checks every entry of \(LD=I\) and both crossed entries. The raw free tags not explicitly used are zero in these least lifts, and original tied axes duplicate the corresponding actual tag values. The inherited orthogonal projection is \(DL\).

The first four extra measurements are jointly onto over \(\mathbf Z\): all four pin values and the short word \(a\) can be supplied independently using remaining tags, \(\gcd(5,3)=1\) handles \(5P_1+3P_3\), and the coefficient of \(a\) in \(85P_1-a\) is \(-1\). On their kernel, the four free coordinates vary independently and \(\gcd(93,110,111,117)=1\). Thus the fifth measurement is onto there, and the five together are primitive. This does not claim either full seven-row observer is onto over the integers.

Finally over \(R\) at fixed extra readings, *every* original aggregate \(X\) remains available. First solve the four pin equations at that \(X\), complete the aggregates through untouched tags, then realize the free reading on the original free coordinates. Consequently at fixed short and extra values both original two-dimensional hidden images survive as literal ordinary images, not merely in cardinality. The semilocal orthogonal sections reduce on the same caps at every depth. Their hidden quadratic norms need not be the old ones, and by the rigidity result the two old aggregate horizontal sections have not both survived.

## The sharp five can use source tags alone

The free-axis construction above is not needed to attain the lower bound. Keep the same first four tag measurements. For the fifth use the following integral functional \(W_{\mathrm{tag}}\) of the actual source tags only:
\[
 W_{\mathrm{tag}}=-153X_0-18X_1+21X_2-36X_3+\sum_t r_t x_t .
\]
Here \(x_t\) is the original source coordinate of descriptor \(t\). The nonzero added coefficients, all on unheld source tags, are
\[
\begin{array}{c|rrrrrrrrrr}
 t&0132&0213&0231&0312&1032&1203&1230&1302&3021&3102\\
 r_t&184&-184&204&-204&220&-220&220&-220&9&-9 .
\end{array}
\]
They sum to zero at each site. The common integer measurements are jointly primitive: on aggregate- and pin-zero actual directions, \(\mathrm{src}_{0132}-\mathrm{src}_{0321}\) and \(\mathrm{src}_{3021}-\mathrm{src}_{3210}\) give \(184\) and \(9\), respectively. The combination with coefficients \(7,-143\) gives one. These source directions include their actual tied coordinates.

The two true least sections follow by exact rational inversion of \(LG^{-1}L^{\mathsf T}\), now with the four base rows and \(W_{\mathrm{tag}}\), using **only the original source-tag coefficients** and their inherited weights. The replay gives:
\[
\begin{array}{c|r|c|c|c}
 &\text{least raw common denominator}&\text{first diagonal}&\text{second diagonal}&\text{cross}\\
 A&2370225&145062/790075&3/17&-1/17\\
 C&179029125&1996/7659&16913/31625&-4/23 .
\end{array}
\]
The replay checks every entry of the right inverse on the full seven-column base (not just the zero-hold slice); both denominators are prime to 14. Ties are duplicated as originally prescribed and all free axes are zero in these least lifts.

For any \(R\)-integral prescribed aggregate vector, solve the first four hold equations on the four \(P_i\) and complete the aggregates through untouched tags as before. Correct the fifth by a multiple of the explicit aggregate-zero unit witness. This proves every original aggregate is still attainable at fixed holds, preserving both exact named joint hidden lattices and their actual ordinary caps as above. The five-hold lower bound allowed an even larger class of original raw measurements, so the minimum is exactly five also with the strict source-tag-only restriction. The old full short and hidden metrics and both old aggregate sections are not asserted to survive.

[square]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7cad1ce304bcbaa0fe90eafcaf81ff765fae9c9b/research/intrinsic-comparison/cp397-orthogonal-observer-sections-at-two-and-seven.md
