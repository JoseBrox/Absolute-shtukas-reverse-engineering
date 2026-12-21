# One mixed pairing missing from the native pencil's norm profile

**Scope.** Keep the original packed 181-reader pencil, its actual old and repaired maps, its fixed common radical, and all labelled arithmetic marks. Do not retune a coefficient. There are positive metrics on the actual 18-dimensional dual support with the same entire next-Pfaffian norm profile, the same top-Pfaffian norm profile, and the same top norm at the pure-correction point, but different endpoint inner products. Even the three diagonal blocks of the inverse metric in the rational branch decomposition can be held fixed. One mixed endpoint pairing is consequently necessary and sufficient for the remaining scalar ambiguity in the **three-vector exterior-coefficient Gram**, not for the whole metric on the support.

The native point of the construction is the positive word metric of [AP-007.12b](the-integral-pencil-of-the-181-readers.md). The other metrics are on the *same* rationally identified support and lattice, but are not asserted to be word metrics obtained from the same labelled raw word realization and its normalizations. Thus this does not contradict [AP-007.12f](recovering-the-word-metric-from-the-marks.md), which recovers that particular word metric from the full supplied normalized types and marks. Unlike the orthogonal-metric obstruction of [AP-007.12d](two-orders-and-a-projective-modification.md), this comparison preserves the native scalar norms named above exactly.

## 1. The scalar ambiguity

Write \(Y\) for the primitive common rank-18 dual support and \(W=Y^\vee\). On \(W_{\mathbb Q}\) the actual pencil has the three paired kernel summands \(K_0,K_1,K_\infty\) of dimensions \(2,2,14\), in parameter order \(0,1,\infty\). Use their dual summands in \(Y_{\mathbb Q}\), and let \(\eta_i\) denote the constant 2-form on its branch. Then
\[
  \omega(s,t)=t\eta_0+(t-s)\eta_1+s\eta_\infty .
\]
This is the rational decomposition of the **original** packed pencil, not the later short repair or the universal retuned target form. Let \(p_0=\omega(1,0)^{[8]}\), \(p_1=\omega(1,1)^{[8]}\), and \(q=\eta_\infty^{[6]}\wedge\eta_0\wedge\eta_1\), using divided exterior powers. The ranks of the three branches give
\[
  \omega(1,t)^{[8]}=(1-t)p_0+t p_1+t(t-1)q .
\]
The three vectors are independent, since they omit different branch directions in the top volume form.

Put \(n(t)=\|\omega(1,t)^{[8]}\|^2\), \(c=\langle p_0,p_1\rangle\), \(d=\langle p_0,q\rangle\), \(e=\langle p_1,q\rangle\). The quartic \(n\) gives the three diagonal entries of the coefficient Gram: \(n(0)\), \(n(1)\), and its coefficient of \(t^4\). It also gives
\[
              c-d=\big(n'(0)+2n(0)\big)/2,
             \qquad
              c-e=n(1)-n'(1)/2.
\]
It cannot distinguish a common shift of \(c,d,e\), because \(f_0=1-t\), \(f_1=t\) and \(f_2=t(t-1)\) satisfy \(f_0+f_1=1\) and \(f_2=-f_0f_1\). Thus the inverse problem for this \(3\times3\) Gram has exactly one scalar degree of freedom. A natural extra measurement is the mixed two-copy inner product \(\langle p_0,p_1\rangle\), or equivalently the squared norm of \(p_0+p_1\) with the actual same-word coordinates retained at both copies. This statement does not assert such measurement follows from unpointed terminal volumes. It is not a one-scalar description of an 18-dimensional positive metric.

## 2. The ambiguity occurs on the actual native support

Fix a rational basis of \(W\) in order \(0,1,\infty\), and its dual basis of \(Y\). Let \(G\) be the positive form on \(Y\), \(N=G^{-1}\). With \(v\) the coordinate volume form, write
\[
             \mathcal J(x\wedge y)=\iota_y\iota_x v.
\]
Complementary minors give
\[
  (\mathcal J u,\mathcal J w)_{G,\wedge^{16}}
        =\det G\,(u,w)_{N,\wedge^2}.
\]
In these coordinates \(p_0,p_1,q\) are \(\mathcal J\) of bivectors \(\theta_0,\theta_1,\theta_\infty\) supported separately on the three primal branches. If the branch matrix scales in the two small planes are \(\alpha_0,\alpha_1\), and the large branch form is \(T_\infty\) with Pfaffian \(\alpha_\infty\), then the upper coefficient entries are
\[
  \theta_0=(-\alpha_1\alpha_\infty)e_0\wedge e_1,\quad
  \theta_1=(\alpha_0\alpha_\infty)e_2\wedge e_3,\quad
  (\theta_\infty)_{ij}=(-\alpha_0\alpha_1\alpha_\infty T_\infty^{-1})_{ij}
\]
in the last block. These signs follow from the contraction convention, or from the Pfaffian cofactors.

Keep the diagonal blocks \(N_{00},N_{11},N_{\infty\infty}\) fixed. Then all three squared bivector norms are fixed. The three off-diagonal bivector pairings, denoted \(b=(\theta_0,\theta_1)_N\), \(d_*=(\theta_0,\theta_\infty)_N\), \(e_*=(\theta_1,\theta_\infty)_N\), involve respectively only \(N_{01},N_{0\infty},N_{1\infty}\). We hold \(\det N\) fixed as well. A common shift of \(b,d_*,e_*\) then gives precisely the scalar ambiguity above, scaled by the constant \(\det G\).

### The rational certificate at the word metric

Here is the basis convention for checking the native derivative. Concatenate the rows of the actual old and fixed \(181\times181\) matrices in that order. With zero-based indices, take the following row matrix \(E\) of 18 selected rows and pivot columns \(I\):
\[
\begin{split}
 \operatorname{row}(E)&=(8,28,34,53,58,59,79,95,111,127,143,159,171,172,173,174,260,354),\\
 I&=(8,28,34,53,58,59,79,81,95,111,127,143,159,171,172,173,174,175).
\end{split}
\]
For \(R=E[:,I]\), the compressed forms of old and fixed \(H\) are \(R^{-t}H[I,I]R^{-1}\). Both entire original matrices are recovered exactly by \(E^t H_{\mathrm{comp}} E\). Use the standard kernel coordinate bases in the compressed primal space for \(K_0,K_1,K_\infty\), setting the following free coordinates successively equal to the unit vectors:
\[
 (16,17),\qquad (10,15),\qquad
 (2,3,4,5,7,8,9,10,11,12,13,15,16,17).
\]
Call their concatenated matrix \(P\). Starting from the **actual** original metric \(G_R\) on the 181 stable readers gives
\[
                      N=P^t(E G_R^{-1}E^t)^{-1}P .
\]
Here the reader Gram uses the two actual word-row Grams \(D_0D_0^t,D_1D_1^t\) and the true K roots on distinct graph frames, \(2I_2\), with multiplicities \(3,6,5\). No metric is fitted to the desired sign. The calculation reproduces all three published squared norms/inner-product data of the old and fixed endpoints over \(\mathbb Q\).

For the symmetric-entry variations of \(N\), take
\[
   u=N_{0,2},\qquad z=N_{0,4},\qquad v=N_{0,11},\qquad w=N_{2,4}
\]
in the branch basis, varying the transposed entries together. In variable-major order \((u,z,v,w)\), and output order \((b,d_*,e_*,\det N)\), the native derivative pattern is
\[
 \begin{pmatrix}
  \lambda_u&0&0&*\\
  0&0&0&\lambda_z\\
  0&\lambda_v&0&*\\
  0&0&\lambda_w&*
 \end{pmatrix}.
\]
All four indicated rational entries are nonzero. The replay computes the exact minor \(\lambda_u\lambda_z\lambda_v\lambda_w\), with a 142-bit absolute numerator and 506-bit denominator in lowest terms; it reduces to \(43,15,81\) at \(101,103,109\) respectively. For instance the variable-major matrix modulo 101 is
\[
 \begin{pmatrix}
 23&0&0&100\\
 0&0&0&88\\
 0&46&0&64\\
 0&0&93&73
 \end{pmatrix}.
\]
The derivatives can also be taken by central differences over those fields at displacements \(+1,-1\). This is exact: each pairing and each determinant has degree at most two in one symmetric entry. The independent residue computation differentiates in this way as well as by the matrix formulas; it is not a floating-point rank test.

### A marked positive metric with a genuinely different endpoint pairing

Shift \(u,v,w\) by \(\epsilon/\lambda_u,\epsilon/\lambda_v,\epsilon/\lambda_w\) respectively. In the first two relevant cross blocks the only co-varying coordinates \(z,v\) are in the same row of the \(2\times14\) block. Their bivector determinant pairing is affine in that row. Thus the zero \(d_*\) entry of the \(z\) row (not the nonzero determinant derivative \(\lambda_z\)) makes \(z\) invisible to all three mixed pairings throughout this variation. The shifts therefore change all three by exactly \(\epsilon\), even away from the original point.

For explicit numbers take \(\epsilon=10^{-80}\). Allow the fourth coordinate \(z\) to differ from its native value by a number in \([-10^{-40},10^{-40}]\). On these two rational boundary matrices, exact elimination gives 18 positive LDL pivots each, and \(\det N-\det N_{\rm native}\) has signs \(+,-\) respectively. Every matrix on the segment is positive. As a function of the fourth coordinate, the determinant is quadratic at most, by the Schur complement of its one changed row and column. The sign change gives a unique interior algebraic root. At that root \(\det G\) is the original value and the endpoint inner product has increased by \(10^{-80}\det G\). Its magnitude and line angle also change, since the original mixed endpoint inner product is positive. The same equations, or the real analytic implicit function theorem with the indicated full-rank minor, give the corresponding local family as \(\epsilon\) varies near zero. The exhibited companion metric need not be rational; the root is specified without numerical approximation.

## 3. What is held fixed and what is not

The entire squared norm polynomial of \(\omega(1,t)^{[8]}\) is unchanged because the three off-diagonal entries change by the same scalar while their diagonal entries do not change. By homogeneity this also holds for all real \((s,t)\). The full support determinant is unchanged, so all top-Pfaffian norm values \(\|\omega(s,t)^{[9]}\|\) are unchanged. At the pure-correction point, the top nonzero form \(\omega(0,1)^{[2]}\) is proportional to the coordinate four-form on the first two branches. Its squared norm is proportional to
\[
       \det G_{\{0,1\},\{0,1\}}
           =\det G\;\det N_{\infty\infty},
\]
using branch blocks in this notation. It too is unchanged. The ambient dual metric can be extended by keeping the previously orthogonal complement of \(Y\) and its old metric fixed; this also keeps the ambient determinant.

No integral arrow, lattice embedding, closure equation, labelled sublattice, congruence or lift changes. All finite indices and specialization maps, including the actual dyadic hidden bits and the seven return defect/repair, are consequently the same. In the replay the original 113 raw receiver equations still annihilate the stable reader rows exactly; the two testers read \(-I_2\) and satisfy the raw equations modulo 2. In order old, fixed, correction, raw receiver equations, the independent ranks are \((16,16,0,46)\) at 2 and \((14,16,4,48)\) at 7. These are checks on the actual fixed arithmetic input, not substitutes for the exact old pencil replay. We do not claim that every separately measured real norm on the raw marks, or the full normalized metric of AP-007.12f, stays fixed. Such extra metric data are not scalar line-profile data.

## 4. Replay

From the rebuild folder use `node check-native-cross-pairing45.js ../intrinsic-comparison`. The replay checks the original packed repair source at commit `c0f393b98f966e9a48aa042d21852684ad008264` (blob `984bad3db25c0fa9158bcd861f72a9f73ff74a09`), which in turn validates its seven input blobs. As in the original AP-007.12b checker (blob `6c3e9f58eb9616bff48d5150a3b479697a0adac2`), only its final report is replaced to capture the verified original data. The ensuing replay computes the rational certificate, the three exact residue checks, and the positive determinant bracket. It never uses the short retuned repair or the earlier energy selection objective.
