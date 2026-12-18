# What a carried-bit escape must change, and one actual bit-extraction defect

This strengthens the [native opposite-bias two-edge obstruction](native-antipodal-two-edge-obstruction.md). Carried-bit additivity is forced by the comparable entropy axioms on independent lifts; the scalar bit coefficient rule on the unlifted marks is likewise forced inside an actual orthogonal scalar core. A genuinely noncommuting bit extraction can evade that last assumption, already integrally on one edge. We give a fine singleton sharing this defect and a finite obstruction to extending it by simply distributing the two edges' graph defects onto separate branches. Nothing here is a completed two-edge or six-edge calibration.

## 1. An independent carried observation has no residual freedom

For centered score flags, write \(A*B\) for their ordinary sum in a basis splitting the pair, and use normalized rank covariance. Suppose \(R\) is a joint observation of independent \(A,B\), the stipulated covariances of \(R\) with its two comparable factors are their entropy norms squared, and \(\langle A,B\rangle=0\). Then
\[
 \|A*B\|^2=\|A\|^2+\|B\|^2=\|R\|^2,\qquad
 \langle R,A*B\rangle\ge\langle R,A\rangle+\langle R,B\rangle=\|R\|^2.
\]
Cauchy in the \(R,A*B\) pair grid forces equality and identical centered scores in that grid. Thus *independent lifting is ordinary pair convolution*, not an extra discretionary residual rule. The statement is stable if all these norms and covariance tests only hold in the limit: the co-split \(L^2\) norm of the difference tends to zero, and pairing with any bounded-norm third flag changes by at most its norm times that difference (apply rank superadditivity to both directions of the common-grid difference). In the native scalar-bit core, convolution with a disjoint scalar bit is the asserted additive lift.

Even the two-edge unlifted scalar coefficients cannot be retuned while that core and the indicated tables remain fixed. A three-class split \(C\) determines \(B_x\) and is refined by \(J=B_x*B_y\); the bit coordinates in a separate orthogonal scalar layer must therefore be \(1,1/2\). A quarter singleton \(U\) is also refined by \(J\), so its bit coefficients sum to \(2p\). Its two equal singleton/bit tables force their equality and hence both are \(p\). These force the usual aux norms and the earlier native obstruction. In a noncommuting bit layer the comparison with \(J\) implies only the superadditive inequality against the separate bit covariances, not equality in that extraction.

## 2. A finite noncommuting bit-extraction witness

Divide all comparisons by \(h=\log 2\). Write \(p=1-\tfrac38\log_2 3\), \(R_0=2p(1-p)\). On four equiprobable bit states \(++,+-,-+,--\), let \(B_x,B_y\) have their actual scalar sign scores and \(J=B_x+B_y\) scores \(2,0,0,-2\). Work over the fixed free lattice with four named state lines; the two middle state lines are \(P,Q\), and use also the primitive third line \(L=\langle P+Q\rangle\). All distinct pairs among \(P,Q,L\) are primitive complements over \(\mathbf Z\).

Use ten equal direct copies. Give a split score \(C\) extreme entries \(+3/2,-3/2\), and in the middle plane equal-rank scores \(\pm5/8\). Its high middle line is \(P\) on nine copies and \(L\) on the tenth. Put on an independent scalar factor a centered fill of variance \(23/128\), so \(\|C\|^2=3/2\). The scalar fills have no bit covariances. Exact pair computations give
\[
       \langle C,J\rangle=3/2,\qquad
       \langle C,B_x\rangle=1,\qquad
       \langle C,B_y\rangle=7/16.
\]
For example the middle \(x\) contrast is \(+(5/8)(9/10)-(5/8)(1/10)=1/2\) conditional on being in the middle, the middle \(y\) contrast is \(-5/8\) on every copy, and the extreme contribution to each bit covariance is \(3/4\). Thus the comparable split/known-bit and split/joint pairs hold. The exact bit-convolution deficit is \(1/16>0\), showing where the scalar extraction argument fails.

A fine singleton score \(U\) can share the same lattice. Give it extreme scores \(\pm 2p\) and middle scores \(\pm1/4\), using \(L\) as the high line on every copy. Add a scalar fill of variance \(R_0-1/32\), with its covariance against the split fill chosen to be \(p/2+1/16\). Such a two-way scalar fill exists: \(p\in(2/5,13/32)\) and \(R_0>12/25\), so
\[
          (p/2+1/16)^2<(17/64)^2
             <(23/128)(12/25-1/32)
             <(23/128)(R_0-1/32).
\]
No scalar correlation with the physical bits is introduced. Now \(\|U\|^2=2p\), \(\langle U,J\rangle=2p\), and \(\langle U,B_x\rangle=\langle U,B_y\rangle=p-1/8\), consistent with the equal singleton/bit tables. The extreme \(U,C\) covariance is \(3p/2\); the middle contribution is \(-1/16\), so the chosen fill gives the exact fine comparable value \(2p\). All two-flag primitive middle splittings hold at every prime. Independent tensor repetition gives the corresponding pairwise Gaussian limit, without requiring a simultaneous \(P,Q,L\) basis. This does not realize the second split bias, all four singleton classes, or the adjacent comparisons.

## 3. A finite no-go for the disjoint-branch extension

Consider two adjacent edges \(f=(x,y)\), \(g=(x,z)\), with actual independent scalar bits. Allow equal-weight branches of mass \(w>0\) designated \(f\)-graph and \(g\)-graph, and a scalar baseline of mass \(u=1-2w\ge0\). On the \(f\)-graph branch let the common structural part of its two split biases be \(M\): extremes \(\pm T\) and middle \(\pm G\) on the third line \(L\) of its own \((x,y)\) state plane, where \(G>0\); it is independent of \(z\). On the same branch let \(g\)'s common structural score be \(cB_x+dB_z\), and swap edges on the other graph branch. On the baseline let the structural scores be \(\alpha B_x+\beta B_y\) and \(\alpha B_x+\beta B_z\). Give each bias arbitrary jointly scalar centered correction scores, independent of all these structural branches. All comparisons asked here are the *split* comparisons from the native obstruction: norm \(3/2\), the comparable known bit and own two-bit joint, all carried-bit comparable split pairs, and equality of same-edge opposite-bias and disjoint adjacent split tables. In particular this already tests less than the full singleton problem.

Put \(\tau=\min(1,\max(0,c))\), \(A=(T+G)/2+d\). For the raw graph flag \(M\), its own individual bit comparisons are \((T-G)/2\) and its joint one is \(T\). The graph/scalar cross value is \((cT-|c|G)/2\): compare to the true positive or negative scalar \(x\) flag, not its formal negative covariance. In the graph-type branch the defect of comparing \(M\) to \(B_y+cB_x+dB_z\) rather than separately is
\[
             \frac G2\bigl(1+|c|-|c-1|\bigr)=G\tau.
\]
Indeed on the middle plane the scalar contrast changes from \(2c\) and \(-2\) separately to \(2(c-1)\); the third line is opposite to either scalar high line. In the reverse type the left scalar flag and the carried scalar bit reduce the same carried-bit slots, so there is no defect. The comparable known bit and joint impose \(u\beta=1/2-wA\). The unknown locally unrefined bit covariance is then \(1/2-wG\), so the required cross split covariance, from the carried comparisons, is
\[
                         r=1+wG(1-\tau).
\tag{1}
\]
All four cross choices require this same \(r\) because their structural components agree and the carry preserves the arbitrary scalar fill by §1.

Let \(n\) be the common structural split norm squared and \(r_0\) its cross covariance. Both same-edge opposite-bias comparisons must have total \(r\) by the given equal-table test. Averaging the two scalar correction flags on either edge gives squared norm \((3/2+r)/2-n\), while their cross average is \(r-r_0\). The ordinary scalar Cauchy bound requires
\[
                         n-r_0\le (3/2-r)/2 .
\tag{2}
\]
But the actual structural difference is
\[
        n-r_0=u\beta^2+w\bigl((T^2+G^2)/2+c^2+d^2-cT+G|c|\bigr).
\]
The comparable condition on \(\beta\) gives \(u\beta^2\ge 1/4+w(1/2-A)\): for \(u>0\) the difference is \(w^2(A-1)^2/u\), and at \(u=0\) feasibility gives \(A=1\) and both sides are zero. Substituting in (2) and completing squares gives the strictly positive lower bound for its violation
\[
 \begin{split}
 n-r_0-(3/2-r)/2\ \ge\ w\bigl(&\tfrac12(T-c-\tfrac12)^2+(d-\tfrac12)^2
          +\tfrac12(c-\tfrac12)^2\\
          &+\tfrac12G^2+G(|c|-\tau/2)\bigr)>0 .
 \end{split}
\]
Here \(|c|-\tau/2\ge0\) for every real \(c\). Thus merely placing a bit-extraction defect on each edge in *separate disjoint branches* cannot close even the opposite-bias split table, despite permitting arbitrary cross covariance of the scalar fills. This is a finite scoped obstruction, not a no-go for joint entanglement in both edges or other structural scores.

The [checker](../../computations/check_noncommuting_bit_extraction.py) verifies 56 exact rank/carry cases from intersection dimensions, the unit half-line pivots and the fine-singleton fill margin.
