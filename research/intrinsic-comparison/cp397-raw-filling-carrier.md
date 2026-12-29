# CP397: the actual raw pair passes, but its observer image does not

The [repeated noncomplementary filling estimate][grades] has a positive-defect instance on the original CP397 square. It is not a new ordinary toy. The instance uses the actual 168-axis raw source (with unchanged pins and ties), the two complementary coordinate projections of the original four-row observer, and their **literal primitive kernels in the raw source**. Passing to the actual rank-four observer image retains the index but **fails** the corresponding scalar gate and the sharp mixed filling estimate. Thus this instance must not be used to transfer the estimate to a different carrier.

## 1. The actual raw kernels and prime caps

Use the [original orthogonal-square record][square], without imposing later extra holds. The free raw lattice \(S\) has rank \(72\): its \(24\) tag coordinates and \(48\) free hidden coordinates determine the \(66\) tied and \(30\) killed axes. The four aggregate sums \(X_0,\dots,X_3\) are onto \(\mathbf Z^4\) by using an original tag at each site. Keep the actual observer
\[
 M(X)=(2X_0+X_1,\ 2X_1+X_2,\ 2X_2+X_3,\ X_3+X_0).
\]
Use \(A=(Y_{01},Y_{23})\), the original opposed projection, and \(B=(Y_{12},Y_{30})\), its literal complementary coordinate projection, with no residual or divided rows. Both marginal maps are onto over \(\mathbf Z\): use \(X=(0,a_1,0,a_2)\) for \(A\), and \(X=(b_2,0,b_1,0)\) for \(B\). Thus \(U=\ker A,V=\ker B\) are primitive cuts in \(S\), each of rank \(70\). Their true meet \(I=\ker M\) has rank \(68\), and their generic join is full.

On \(V\) one has \(X=(k,l,-2l,-k)\), so \(A(V)=(2k+l,-k-4l)\), of Smith factors \(1,7\). Equivalently \(4a_1+a_2\equiv0\bmod7\). On \(U\), \(X=(k,-2k,l,-2l)\), and \(B(U)=(-4k+l,k-2l)\) has the same factors, or \(2b_1+b_2\equiv0\bmod7\). Since \(S/U\simeq\mathbf Z^2\), these calculate \(S/(U+V)\simeq\mathbf Z/7\) on the original lattice. No saturated sum, changed row, or denominator was used.

Write \(U_h,V_h,I_h\) for the actual images of these primitive sublattices modulo \(p^h\). Both single kernels have length \(70h\). At \(p=2\), their sum has length \(72h\) and their cap intersection equals the true \(I_h\) of length \(68h\). At \(p=7\), their sum has length \(72h-1\) and their cap intersection has length \(68h+1\), whereas \(I_h\) still has length \(68h\). The excess is witnessed by \(7^{h-1}(1,-2,4,-8)\) on the original tags: \(A=0\) and \(B\equiv0\bmod7^h\), but this is not in the true \(I_h\). This is an actual prime-cap discrepancy, not just a determinant of an abstract quotient.

## 2. Passing mixed filling on the raw source

Normalize by the original rank \(72\). The defect is \(\delta=\log7/72\), and \(r(U)=r(V)=70/72\). The G2360 **mixed-row** budget is \(-\frac{70}{72}\log(70/72)\); it covers the defect by the exact inequality
\[
                 7\cdot35^{70}<36^{70}.
\]
The conditional middle budget and the exclusive ordered-column fee budget both equal \(\log4/72\) here and do not cover the defect. This is a genuine use of the larger mixed-row theorem. It does not say that the ordered-column theorem with that smaller sufficient budget has been proved on this entire raw roster.

For a concrete repeated placement let \(E=(U,V,S)\) with allowed base row covariance \(G_E=\operatorname{diag}\big(\left(\begin{smallmatrix}3&1\\1&3\end{smallmatrix}\right)/4,1\big)\). This is a chosen row covariance for the mixed theorem, **not** an identification with the inherited physical Gram of the original CP397 square. In the actual ordered pair of physical sites put \(E\) at the first site, \(E^2\) at both, and add an empty summand. In the first filling column link the \(E\)-row \(U\boxtimes S\) and the \(E^2\)-row \(V\boxtimes V\) by coefficient \(1\) on each. In the second link the \(E^2\)-rows \(S\boxtimes U\) and \(U\boxtimes V\) in the same way. These two pairs of coefficient rows are disjoint. Append all thirteen coordinate columns. Weight \(1/4\) throughout is allowed: the resulting frame is bounded by \(3I/16\), while the minimum eigenvalue on the nonempty covariance blocks is at least \(1/4\) (take unit cost on the empty block).

In a two-row filling of this form, quotient by the filled diagonal; the resulting lattice index is exactly the primitive index of the actual sum of the two row cuts in one common physical unit. For the first column
\[
 [\text{primitive sum}:\text{actual sum}]
   =[(S/U)\otimes V : A(V)\otimes V]=7^{70},
\]
and the same calculation at the second site gives \(7^{70}\) for the second column. Remaining coordinate fills have no loss, because projected primitive predecessors stay pure when that one coordinate is made full. In the split generic cells the original coefficient determinants are units. Thus the actual first two costs are \(70\log7/72^2\) each; the genuine capped deficits are seventy at every positive \(7\)-depth and zero at \(2\). Both charged sites participate on **one same list**, with the original receiver at the shared site. The bound is the inherited rank and tower comparison for these exact inputs, not a reconstruction of any source filtration or new Lean formalization.

## 3. The actual observer carrier is not a substitute

Let \(L=M(S)\subset\mathbf Z^4\) be the actual image, not its saturation. Its \(A\)-kernel and \(B\)-kernel each have rank two, are primitive in \(L\), have zero true meet, and their sum still has index seven in \(L\). The congruence describing \(L\) is
\[
     4Y_{01}-2Y_{12}+Y_{23}-Y_{30}\in7\mathbf Z .
\]
Its **original observed caps** are ambient reductions \(L/(L\cap p^h\mathbf Z^4)\), not \(L/p^hL\). At \(7\) their lengths are \(4h-1\), the two kernel images each have length \(2h-1\), and their sum has length \(4h-2\). Thus the original observed caps already fail an intrinsic-full-unit normalization; turning them into intrinsic caps is a different test. The next comparison uses the true uncapped lattice \(L\) with its own intrinsic tower, still not its saturation. On that carrier the normalized weights are \(1/2,1/2\) and the true defect is \(\log7/4\). The actual ordered one-row \([1,1]\) test on these complementary kernels, with zero-index coordinate fill afterward, has arithmetic charge \(\log7/4\), but its determinant capacity is only \(\log2/2\) and no \(L\) terms remain. Since \(7>4\), the rank-four carrier really fails that ordered test; this is not merely failure of a sufficient proof technique. Quotienting away the rank-68 common kernel of the 72-dimensional raw setting changes the entropy budget without changing the integral index. That is why the positive result must stay attached to the original raw domain.

The rank-four receiver even fails the corresponding unrestricted linear-in-power filling estimate. This can be seen with literal integer Walsh columns, not only the scalar check. Let \(E_L=(U_L,V_L,L)\) with separate unit row, where the \(2\times2\) permitted covariance on \(U_L,V_L\) has eigenvalue \(\varepsilon=1/100\) along the sum and \(1\) along the difference. In \(E_L^n\), group the original rows by the set of sites choosing one of the two proper cuts. A group using \(k\) such sites has \(d=2^k\) rows and rank one in the power normalization. At each generic cell exactly one row in the group is initially present. The nonconstant integer Walsh vectors span the row-sum kernel and are independent modulo that one row, at every cell. Give each column \(w_j\) weight \(\sqrt{\lambda_j}/\sqrt d\), with \(\lambda_j\) the corresponding covariance eigenvalue. The column frame is the block covariance minus its constant mode and satisfies the actual covariance condition.

Row summation sends the original row group to the true tensor product of its \(k\) copies of \(U_L+V_L\), of normalized index \(k\delta\), where \(\delta=\log7/4\). The Walsh lattice in the contrast kernel has relative logarithmic index \(\sum_j\log\|w_j\|-\tfrac12\log d\): the primitive integer row-sum kernel has covolume \(\sqrt d\). All columns genuinely increase the generic rank in their cells, so the stage indices telescope to the actual sum index. The real weights cancel the Walsh norm contribution. Subtracting the block term \(L(G)=\tfrac12\log\det G\) leaves exactly
\[
  k\big[\delta-\tfrac12\log2-\tfrac12\log\varepsilon\big].
\]
The expectation of \(k\) over the \(2^n\) equally weighted groups is \(n/2\). For the original base calibration, symmetry and convexity in the log variables let the two proper-cut variables agree, and minimization gives \(z=\sqrt\varepsilon\) there. The separate unit contributes zero to the infimum, so \(C(E_L)=\tfrac12\log(1+\sqrt\varepsilon)-\tfrac14\log\varepsilon\). The excess per rank over \(nC(E_L)\) is therefore
\[
   \frac n2\big[\delta-\tfrac12\log2-\log(11/10)\big]>0.
\]
The sign is the exact integer inequality \(7\cdot10^4>4\cdot11^4\). This contradicts any \(o(n)\) error at this receiver. If a mixed list is required to include a long summand, keep one such summand and arbitrarily many independent coefficient blocks of the short power; the same short-block excess dominates any fixed long-block contribution. This is a counterexample on the **actual observer image as a replacement carrier**, not on the raw source and not on an abstract source model satisfying the ordered gate.

The [replay][replay] checks the actual named cap maps, ranks of the finite aggregate fibres, tensor defects and the strict comparisons. The arithmetic proof is not a new Lean formalization.


## 4. A dyadic original pair with both a true meet and a proper join

On the separate [frozen original dyadic square][dyadic] (same named word order, actual \(F/G\) pins and ties), the observation is
\[
  M_2(X)=(2X_0+X_1,\ 2X_1+X_2,\ 2X_2+X_3,\ 2X_3).
\]
Use the literal old projections \(P=(Y_{01},Y_{12},Y_{23})\), \(Q=(Y_{01},Y_{23},Y_{30})\), and their common \(C=(Y_{01},Y_{23})\). Here the cut names mean their **primitive raw kernels**. The true join is \(J=\ker C\): in its actual aggregate coordinates \(X=(k,-2k,l,-2l)\), the two primitive cuts are \(l=4k\) and \(l=0\). Their sum has rows \((1,4),(1,0)\), of Smith factors \(1,4\). The rank-68 common kernel is again the actual tag differences and free axes; the two cuts have rank 69, their join rank 70, and the original raw domain rank 72. Thus \(i=68/72,\ a=b=1/72,\ o=2/72\). The actual total defect \((\log4)/72\) **equals** the broader ordered and mixed fee (1) of [the graded theorem][grades], but exceeds the normalized middle-only allowance \((\log2)/72\). This is an actual named raw instance of that difference, not a rescaled ordinary toy or a claim that these are already specified Lean names.

At dyadic depth \(h\) the true reduced cut \(Q_h\) in \(J_h\) has \(l=0\bmod2^h\). The direct reduced equation \(Y_{30}=-4l=0\bmod2^h\) is weaker. With the true primitive reductions the separation deficit is \(\min(h,2)\). Replacing \(Q_h\) by that direct kernel would instead give zero deficit at depths 1, 2 and a deficit of one at depth 3. The actual original lift \(X=(0,0,1,-2)\) furnishes a false direct member at depth 2. Thus the defect is not produced by dividing a modular equation that should remain undivided.

A literal mixed fill exhibits it. Use \(E=(\ker P,\ker Q,S)\), put the short \(E\) at site 0 and the long \(E^2\) at sites 0 and 1, and retain the same physical pair at site 0. Link the short \(P\)-kernel row times the site-1 unit and the long \(Q\)-kernel row times the same unit, by one full column \(e_r+e_s\) at weight \(1/2\), with \(G=I\). On that pair the actual image is the inverse image of \(\ker P+\ker Q\) under \((x,y)\mapsto y-x\), while its primitive successor is the inverse image of \(J\). Therefore the actual normalized index is \((\log4)/72\), the rank increment is \(4/72\), and the actual cap cost is \(\min(h,2)/72\) at 2 only. Complete with each coordinate column at weight \(1/4\); the frame remains below \(I\) and all remaining indices are zero. This uses the original shared physical marks, not separate fills optimized branchwise. In the actual inherited quotient of \(J\), the metric is \(19k^2/6+10l^2/3\), not an orthogonal splitting along those two lines. No inherited-metric equivalence is inferred.

[dyadic]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/98d4ce4e22c228a88ddb4945cbf3b828ea701691/research/intrinsic-comparison/cp397-marked-connection-read.md#L33-L51

[replay]: ../../computations/support/cp397-raw-filling-carrier.js
[square]: cp397-orthogonal-seven-local-split.md
[grades]: ../foundations-rebuild/audits/noncomplementary-graded-filling.md
