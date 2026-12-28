# CP397: the product of two orthogonal projections does not measure the raw hidden lattice

Work on the same original CP397 square with the common five measurements fixed at zero. Use both exact augmentations in the [sharp-five result][source]: the one involving a single measurement of four original free coordinates and the one using source tags alone. Both preserve the same two old short crosses and the same two actual hidden-lattice measurements. Yet their projection products give different arithmetic defects. This is a distinction between the actual joint image and the sum of the two inherited horizontal lattices.

## One conditional metric, three different images

Put \(A=(Y_{12},Y_{23})\), \(C=(Y_{01},Y_{30})\), and \(R=\mathbf Z_{(2)}\cap\mathbf Z_{(7)}\). At the fixed common measurements, every original aggregate \(X\in R^4\) is still attainable. The induced least aggregate metric \(G\) is the same for the two cuts within either augmentation. Write \(D_A,D_C\) for the aggregate horizontal lifts, \(\pi_A=D_AA,\ \pi_C=D_CC\), and
\[
 P=A D_C,\qquad Q=C D_A,\qquad S_C=I-QP,\qquad S_A=I-PQ.
\]
Let \(L\) be the actual image of \((A,C)\) on the full aggregate lattice \(R^4\). It is of index seven in \(R^2\oplus R^2\), given by the original literal full relation. In \(C\) coordinates, after subtracting \(Q a\), the actual hidden image is
\[
 H_C=C\ker A=\{(u,v)\in R^2:u-2v\equiv0\bmod7\}.
\]
It is independent of the chosen actual section. The image of \(S_C\) is only the image of the **other horizontal section** under that same residual map. In particular it need not equal \(H_C\).

The two horizontal planes are complementary over \(\mathbf Q\): they are \(G^{-1}\operatorname{row}(A)\) and \(G^{-1}\operatorname{row}(C)\), and \((A,C)\) is invertible over \(\mathbf Q\). Let \(F=[D_A\ D_C]\); its image is the sum of their two integral horizontal lattices, not necessarily the whole aggregate lattice. In the actual target \((A,C)F=\left(\begin{smallmatrix}I&P\\Q&I\end{smallmatrix}\right)\), elementary row elimination gives
\[
 0\longrightarrow R^4/F R^4
 \longrightarrow \operatorname{coker}S_C
 \longrightarrow R^2/H_C
 \longrightarrow 0 .
\]
Equivalently the first quotient identifies with \(H_C/\operatorname{im}S_C\). The symmetric statement holds after exchanging the two cuts. The first term is an extra failure of integral generation by the horizontal lattices, not the physical hidden digit. Over \(\mathbf R\), \(S_C\) is similar to \(I-N^{\mathsf T}N\), where \(N=G_A^{-1/2} (D_A^{\mathsf T}G D_C)G_C^{-1/2}\), and \(G_A,G_C\) are the two short metrics. Thus its eigenvalues are squared sines of the two principal angles. Real principal-angle data alone do not know which of these two arithmetic quotients is being measured.

## The metric-adjoint recovery test

In the actual integral \(A\)-kernel basis \((1,0,0,0),(0,1,-2,4)\), the residual map \(J=C|_{\ker A}\) is \(\left(\begin{smallmatrix}2&1\\1&4\end{smallmatrix}\right)\). Let \(G_H\) be the induced Gram on that actual basis, not the unaugmented hidden Gram. Since \((I-\pi_A)D_C\) is the adjoint of \(J\) for the two displayed metrics,
\[
 S_C=J G_H^{-1}J^{\mathsf T}G_C,\qquad
 v_p(\det S_C)=2v_p(\det J)+v_p(\det G_C)-v_p(\det G_H).
\]
For the adjoint assertion, if \(x\in\ker A\), then \(\langle x,(I-\pi_A)D_Cy\rangle_G=\langle Cx,y\rangle_{G_C}\) by the defining least lift for \(C\). This proves the formula on the same conditional metric, without a change of raw lattice.

In a matching local diagram over a DVR, if both metrics are perfect and the section-induced adjoint integral, the finite sum of Smith exponents of \(S_C\) is twice the length \(e\) of the actual hidden defect. If in addition \(\operatorname{coker}S_C\) is cyclic, the actual hidden image is recovered as the unique intermediate lattice of index \(p^e\): it is
\[
 \operatorname{im} S_C+p^e\,(\text{target lattice}).
\]
The cyclicity implication is elementary, since a cyclic module of length \(2e\) has a unique submodule of length \(e\). No doubling of an individual elementary divisor is asserted in the noncyclic case.

## Exact controls on the two original augmentations

The exact split matrices give the following local modules, with \(R_p=\mathbf Z_{(p)}\).
\[
\begin{array}{c|c|c|c}
\text{chosen common measurements} & \det S_C
 &\operatorname{coker}(S_C)_{(2)} & \operatorname{coker}(S_C)_{(7)}\\
\text{includes one free-coordinate measurement}
 &13874263025/36979963017&0&R_7/49R_7\\
\text{source tags only}
 &38093678/106574985&R_2/2R_2&(R_7/7R_7)^2
\end{array}
\]
For the first line \(S_C\bmod7=\left(\begin{smallmatrix}3&5\\5&6\end{smallmatrix}\right)\) has rank one, and the valuation is two. Thus the raw named hidden line really is recovered by \(\operatorname{im}S_C+7 R_7^2\); the exact sequence at seven is nonsplit. For the second line \(S_C=0\bmod7\) and its determinant again has valuation two, so the exact sequence at seven splits as modules, and this cyclic recovery formula does not recover the named hidden line. At two, \(S_C\bmod2=\left(\begin{smallmatrix}1&1\\0&0\end{smallmatrix}\right)\); its apparent one-digit defect is entirely from the sum of horizontal lattices, since the *actual* raw two-primary hidden image is full. Both augmentations retain identical named hidden lattices, and both actual original crosses, so these changes cannot be inferred from those calibrations.


At seven the conditional kernel and short metric determinants are units in both constructions. In the actual \(A\)-kernel basis the reduced kernel of \(J\) is generated by \((1,-2)\). Its conditional squared norm modulo seven is \(2\) in the free-coordinate construction and \(0\) in the source-tag-only construction. Under a perfect pairing, \(\operatorname{im}J^*=(\ker J)^\perp\); in dimension two an isotropic line is equal to its perpendicular. This explains why the rank-one map \(J\bmod7\) has \(JJ^*=0\bmod7\) in the second construction, but rank one in the first. At two the source-tag-only Gram determinants have \(v_2(\det G_C)=2\) and \(v_2(\det G_H)=1\) (the latter determinant is \(374/25\) on the actual kernel basis). The adjoint formula therefore accounts for its spurious \(2\)-digit, entirely in the metric term.

There is also a common raw witness for the missing generation. In the source-tag construction the left null rows of \(F\bmod2\) and \(F\bmod7\) can be taken as \((1,0,1,0)\) and \((1,1,3,4)\); in the free-coordinate construction its only missing local class is at seven, where a left null row is \((1,5,4,1)\). Hence the original aggregate \(X=(1,0,0,0)\) supplements the horizontal sum in each case at both protected primes. Its literal hold-zero lift exists by the proved full aggregate maps: for the source-tag case, take the unheld \(0321\) tag and add 153 times the previously displayed aggregate-zero unit witness for \(W_{\rm tag}\). That *same* raw vector works in both observer directions; no separate hidden coordinate was invented.

The finite matrix checks can be replayed with the [exact original-square arithmetic checker](../../computations/support/cp397-projection-composition-and-hidden-lattice.js). It computes both physical least sections, their literal off-block submatrices, reduction ranks, and determinant valuations.

The two rulers must therefore be kept separate. Even the real orthogonal projections constructed on a shared actual metric need not give a single arithmetic comparison merely by composing them. The adjoint identity explains the doubled length under a precise metric condition and the cyclic test can recover a literal local image, but the original hidden image, not the composition, is the unconditional marked invariant.

[source]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3280331ea907a87b5ace743e44f0a97090139f40/research/intrinsic-comparison/cp397-common-holds-for-complementary-observers.md
