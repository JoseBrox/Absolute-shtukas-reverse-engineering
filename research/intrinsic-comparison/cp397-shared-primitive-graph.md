# CP397: one primitive raw lift with both original crosses and both hidden lines

Use the original determinant-seven carrier and the [strict five source-tag holds](cp397-common-holds-for-complementary-observers.md), all fixed to zero. Write \(R=\mathbf Z_{(2)}\cap\mathbf Z_{(7)}\), \(X=(X_0,\ldots,X_3)\) for the literal four old aggregate reads, and \(A=(Y_{12},Y_{23})\), \(C=(Y_{01},Y_{30})\) for the same short observers. No new raw coordinates are added. We construct a single \(R\)-linear split lift of the entire aggregate lattice into the existing held raw lattice. Its **one inherited** Gram gives integral real least sections for both short observers at 2 and 7 and both original signed crossed entries. Preserving both full ambient least forms on such a lift is impossible.

## One repair on the original tags

Let \(T\) be the real least raw lift of the full aggregate at the strict holds, as in the [same-label error calculation](cp397-unit-scale-placed-error-and-hidden-depth.md). Give every raw tag its actual tied copies and hence weight 4 on sites 0,1,2 and 3 on site 3. The four pin means are integral in \(R\) (division by 5 and the stated pin coefficients are harmless). The fifth contrast changes the unheld coordinate \(t\) by \(-\ell(X)(r_t/w_t)/86190\), where \(\ell=(-153,-18,21,-36)\) and \(r_t\) is the original zero-sum site contrast. The remaining contrast denominators are odd units at 7 after doubling. The reduction of \(2T(X)\) modulo 2 is thus \((X_0+X_2)\) times the indicator of the original tags
\[
  0231,0312;\quad1032,1203,1230,1302;\quad3021,3102 ,
\]
with their actual tied copies. At 7, \(T\) is already integral.

Use precisely the following original physical kernel vector:
\[
\begin{aligned}
 k={}&(\mathrm{src}_{0231}+\mathrm{src}_{0312}-2\mathrm{src}_{0321})\\
 &+(\mathrm{src}_{1032}+\mathrm{src}_{1203}-\mathrm{src}_{1230}-\mathrm{src}_{1302})\\
 &+(\mathrm{src}_{3021}+\mathrm{src}_{3102}-2\mathrm{src}_{3210}).
\end{aligned}
\]
It has zero aggregate and no pinned coefficient. Its three contrast sums are \(204-204,\ 220-220-220+220,\ 9-9\), hence zero. Its physical norm squared is \(24+16+18=58\), and its reduction is exactly the pole mask above.

In the original aggregate coordinates set
\[
  \lambda=(273649,141706,-272357,411852)/273649,\qquad
  S(X)=T(X)+\tfrac12\lambda(X)k .
\]
The denominator is a unit at 2 and 7; modulo 2 the row is \((1,0,1,0)\), so the correction cancels the entire dyadic pole. It does not change any original aggregate or hold. Thus \(S\) is a split injection over \(R\) with left inverse the actual aggregate read, not a rescaling or a new observer. At every depth at the two primes its reductions leave the original short arrows exactly as \(A X,C X\). In particular the image of the joint read and each actual hidden image are unchanged, including the seven relation and its lifted residues. The moving integer reads on the [old G3000 shear plane](cp397-moving-cap-exact-source-pairing.md) are functions of this same literal aggregate on that plane, so they commute with the split lift on their stated caps. This does not identify their separate arithmetic source-cone norm or their original ordered factor records with this raw graph.

## Inherited forms and the necessity of a tradeoff

Let \(G_T=T^{\mathsf T}G_{\rm raw}T\) and \(G_S=S^{\mathsf T}G_{\rm raw}S\). Since the full least lift is orthogonal to the held aggregate kernel containing \(k\), 
\[
 G_S=G_T+(29/2)\lambda^{\mathsf T}\lambda .
\]
The two original aggregate least columns for \(A\), and the first for \(C\), are
\[
\frac{(-153,14860,1883,-3766)}{31603},\quad
\frac{(0,-3,6,5)}{17},\quad
\frac{(2560,2539,22,-2560)}{7659}.
\]
The row \(\lambda\) kills all three, so those lifts are unchanged, including their least-lift orthogonality. The new second \(C\) lift differs from the original by an element of \(\ker C\). Its pairing with the unchanged first lift is therefore still the original \(-4/23\). The computed short forms on this **same graph**, with no separately chosen metrics, are
\[
 Q_A=\begin{pmatrix}145062/790075&-1/17\\-1/17&3/17\end{pmatrix},
\quad
 Q_C=\begin{pmatrix}1996/7659&-4/23\\-4/23&61426278551286766/42528298078179675\end{pmatrix}.
\]
The new \(C\) second diagonal is strictly larger than \(16913/31625\). The exact real least sections in this graph are both \(R\)-integral: the common denominators of their raw coordinates are respectively \(2370225\) and \(4720641086677943925\), both units at 2 and 7. The graph lift itself has common denominator \(3468501075\). Do not extend the least-section assertion to all primes: the new \(C\) section has a denominator divisible by 23.

Conversely, an \(R\)-linear section on the full aggregate lattice matching both entire **ambient strict least** short forms would attain their original minimum norms on the four unit axes. The raw least vectors are unique, so it must agree with \(T\) on all four of their aggregates. The fourth aggregate is \((828,-1656,82,5497)/6325\); the four columns have determinant \(5441954/106574985\ne0\). Linearity forces agreement on all of \(\mathbf Q^4\), including \(e_0\). This is an actual primitive aggregate at zero holds, but its \(0231\) coordinate in \(T(e_0)\) is \(491/1690\), not dyadically integral. This obstruction is about simultaneous exact forms for a linear splitting, not about matching just their crosses.

## The projection defect now reads the correct lines

For the re-minimized aggregate sections \(D_A,D_C\) on the new graph, define the defect operators \(\Delta_C=I-CD_AAD_C\) and \(\Delta_A=I-AD_CCD_A\) on the two original short coordinate pairs. Both are the identity modulo 2. Modulo 7 their matrices in those literal orders are
\[
 \Delta_C=\begin{pmatrix}0&4\\0&2\end{pmatrix},\qquad
 \Delta_A=\begin{pmatrix}5&2\\3&4\end{pmatrix}.
\]
Each determinant equals \(83899953527390567/6231246234414885981\), a unit at 2 with seven valuation 2. Their image lines at seven are respectively \(u-2v=0\) and \(v-2u=0\), precisely the actual reduced hidden lines \(C(\ker A)\) and \(A(\ker C)\) computed from the original aggregate maps. Each defect image is still an index-49 sublattice at seven, **not** the index-seven raw hidden lattice. Adding \(7R_7^2\) recovers the latter on each side. The actual short transfer \(A D_C\bmod7=\left(\begin{smallmatrix}4&4\\4&2\end{smallmatrix}\right)\) is invertible, conjugates the two defect operators there, and carries the original \(C\) image line to the original \(A\) line. At two both images are now full, unlike the [unrepaired strict least metric](cp397-projection-composition-and-hidden-lattice.md).

These are same-map, all-depth assertions on the finite original held square and its inherited graph metric. They are neither a common raw-to-source identification nor a proof of mesh-uniform real/prime comparison or the unrestricted mixed determinant sign. The calculation uses the original held carrier; a second constructive/hostile audit and exact rational replay check the same lift, both re-minimizations, and both defect matrices. No Lean compilation is claimed.

Replay with `node computations/support/cp397-shared-primitive-graph.js`.

A separate [literal-shear graph](cp397-literal-shear-primitive-graph.md) keeps the entire original (U,V) plane pointwise, retaining both crosses and the two hidden lines at 2 and 7. It pays large explicit changes to the active diagonals; it is not the rank-one graph described above.
