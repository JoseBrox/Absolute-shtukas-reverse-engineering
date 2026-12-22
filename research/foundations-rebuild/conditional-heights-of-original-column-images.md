# Conditional quotients of the original column images

Ordering the original labels removes their overlap by taking one quotient per label. The ranks of the quotients add to the rank of the raw output, even when the sum of input ranks is much larger. The price of this operation is the real covolume of each surviving source quotient. We give an exact capped estimate in a finite integral chart and a short-generator criterion for paying this price. Neither step requires complements in the original inputs or a common scalar law of the scores.

## 1. The capped images

Let \(E=\mathbb Z^D\). Fix integer coefficient columns \(b_i\) in \(m\) rows and actual sublattices \(U_i\subseteq E\), not necessarily saturated. In \(E^m\) put \(I=\sum_i b_i\otimes U_i\). In any order of the original labels write
\[
 V_i=\operatorname{sat}\left(\sum_{j\le i} b_j\otimes U_j\right),\qquad
 K_i=U_i\cap (b_i\otimes-)^{-1}(V_{i-1}),\qquad
 F_i=U_i/K_i .
 \tag{1}
\]
Here \(V_0=0\). The source \(F_i\) is free, and its actual map \(a_i:F_i\to V_i/V_{i-1}\) is injective with finite index. Write \(r_i=\operatorname{rank}F_i\), \(d_i=r_i/D\), and \(r_*=\sum_i d_i=\operatorname{rank}(I)/D\).

For a prime \(p\) and depth \(h\) write
\[
 e_{p,h}(I)=h\operatorname{rank}(I)-\ell\big(\operatorname{im}(I\to E^m/p^h E^m)\big).
\]
Use the analogous definition for \(a_i\), whose target is the free primitive grade. Then
\[
                       e_{p,h}(I)\le \sum_i e_{p,h}(a_i).
 \tag{2}
\]
Indeed, filter the actual image in \(E^m/p^hE^m\) by its intersections with the reductions of the \(V_i\). Since the \(V_i\) are primitive, each modular grade injects into the reduction of \(V_i/V_{i-1}\). It contains the reduced image of \(a_i\): the vectors of \(b_i\otimes U_i\) were in the original raw input and lie in \(V_i\). Adding the lower bounds on the grade lengths proves (2). The filtration is a way to bound the actual output length. It does not identify a fresh modular solution with a reduction of an integral solution, and no image of \(U_i\) is replaced by its saturation. Equality of capped deficiencies is not asserted.

This differs from the [successive score-level charges](the-prime-loss-of-a-whole-flag.md): (1) is an order of the original labels, and its purpose is to remove overlap before charging the real side. It also differs from the [allocation of selected minors](coherent-marked-minors-in-the-row-blocks.md): it needs no full reference frame that is split into typed subsets.

## 2. A real bound for those same quotients

Use a positive definite physical metric \(H\) of determinant one, and give \(F_i\) the quotient metric from \(U_i\) and \(K_i\). Let \(h_H(F_i)\) denote its log covolume. For positive supplied prices \(z_i\), take a positive definite coefficient covariance \(G\) satisfying \(G\succeq\sum_i z_i b_i b_i^t\) and put \(\ell_i=z_i b_i^tG^{-1}b_i\). For any finite set of primes \(S\) and every depth \(h\),
\[
\begin{aligned}
 \frac2D\sum_{p\in S}\log p\, e_{p,h}(I)+\sum_i d_i\log z_i
 \le{}&\log\det G\\
 &+(m-r_*)\bigl(1+\log^+\lambda_{\max}(H)+\log^+(1/\lambda_{\min}(G))\bigr)\\
 &+\frac1D\sum_i \left(2h_H(F_i)-r_i\log(D/r_i)\right).
\end{aligned}
 \tag{3}
\]
Zero-rank terms are zero.

Equip the target with \(G^{-1}\otimes H\) and each \(V_i/V_{i-1}\) with its orthogonal quotient metric. The squared operator norm of \(a_i\) is at most \(\ell_i/z_i\): choose a shortest real representative modulo \(K_i\), apply \(b_i\otimes-\), and project orthogonally away from \(V_{i-1}\). The uncapped grade index is the Jacobian of \(a_i\) times the source covolume divided by the target covolume. It bounds every finite-prime weighted capped loss in that grade. The log covolumes of the **target** grades telescope to the log covolume of \(V=\operatorname{sat} I\). These covolumes can have either sign and are not discarded separately.

For the last covolume, the complementary lattice identity gives
\[
 h_{G^{-1}\otimes H}(V)
  =-\frac D2\log\det G+h_{G\otimes H^{-1}}(\operatorname{ann}_{\mathbb Z}V).
 \tag{4}
\]
For example, extend an integral basis of the primitive \(V\) to a basis of \(E^m\); in the dual basis the complementary vectors generate the annihilator, and the Gram determinant identity follows by orthogonal projection. The annihilator is a primitive integer lattice of rank \(D(m-r_*)\) and has Euclidean covolume at least one, by its nonzero integral exterior vector. Its metric in (4) has smallest eigenvalue \(\lambda_{\min}(G)/\lambda_{\max}(H)\). Hence its possible negative contribution is bounded by the codimension times half the sum of the two logarithmic penalties in (3). This does **not** require all primitive heights in metric \(H\) to be nonnegative.

Finally \(\sum_i\ell_i\le m\), and Jensen gives
\(\sum_{r_i>0}d_i\log(\ell_i/d_i)\le r_*\log(m/r_*)\le m-r_*\), with the empty case immediate. Combine this with (2), the Jacobian estimates and (4) to obtain (3).

## 3. Short generators and the paired-cut orbit

Suppose \(U_i\) has a set of actual integral generators of squared \(H\)-norm at most \(D/\operatorname{rank}U_i\). Orthogonal projection to \(F_i\) cannot increase their norms, and some \(r_i\) projected generators are independent. Their lattice is contained in the actual quotient lattice, so their Gram determinant bounds the quotient covolume squared from above. In particular
\[
                2h_H(F_i)\le r_i\log(D/\operatorname{rank}U_i)
                                  \le r_i\log(D/r_i).
\]
Thus (3) pays all the quotients independently of the size of the original generating menu. One can also apply (3) after a prescribed coefficient-row projection, using its own covariance block and its actual projected raw witnesses.

The same idea gives a conditional test for the [padded paired-cut orbit](rectangular-cuts-at-one-supporting-direction.md#4-a-single-permutation-orbit-of-input-conditions). Suppose the actual power cuts admit a common finite integral chart, with a determinant-one product metric \(H\) for which the simultaneous slot permutations are isometries. Use only actual labelled vectors with squared norm at most \(\exp(Na+o(N))\), uniformly over the orbit. Suppose the rank of their image differs from the rank of the original cut by \(o(NM/h_N)\) in normalized physical rank, where \(M=m^N\) and \(h_N=\lceil N^{5/4}\rceil\). The retained image is a **raw subimage**. Its clipped charge upper bounds that of the original, up to \(h_N\) times this rank difference at each fixed prime. The retained image must also have deficiency \(o(M)\) in rank and the spectral penalty in (3) must be \(o(NM)\); the latter follows if the indicated log spectral sizes are \(O(N)\).

For fixed positive base prices use \(G_B=B\operatorname{diag}(z)B^t\) and the covariance majorant \(l^L G_B^{\otimes N}\), where \(l\) is the base label count and \(L=o(N)\) the padding. Each padded column receives the product price of its prefix. Its leverage is \(l^{-L}\) times the product of the original prefix leverages \(\ell_i=z_i b_i^tG_B^{-1}b_i\). All padded words have the same counts, and their prefixes have frequencies \(\rho+o(1)\). Hence every nonzero prefix leverage has log \(N\sum_i\rho_i\log\ell_i+o(N)\); zero coefficient words need no witnesses. In the proof of (3) one can use this estimate **directly**, before Jensen. Each source quotient is generated by projections of the actual short witnesses, so it contributes at most \(r_i(Na+o(N))/2\) in log covolume. Thus \(a\le-\sum_i\rho_i\log\ell_i\) pays the quotient cost. It is enough that \(a\le H_{\rm Sh}(\rho)-\log m\), since \((\ell_i/m)_i\) is a probability vector and relative entropy bounds the cross-entropy. This yields the original base determinant price after the paired-cut limit, for each fixed finite set of primes.

This test requires the common integral chart, an actual metric bound, and the rank estimate for the actual short spans. They do not follow from a condition on the real coefficient Gram matrix or generic cut ranks alone. The result does not assume or establish a real height theory for arbitrary mixed signed frames.

## 4. The named six-column test

Use the original three primitive half-cuts in [the six-column comparison](a-mixed-prime-invisible-to-every-scalar-minor.md), with physical directions \(e_1,e_2,e_1+e_2\). The six columns, in their original order, have coefficient matrix
\[
 B=\begin{pmatrix}
 1&0&0&1&-1&-2\\
 0&1&0&2& 2&-1\\
 0&0&1&-1&2&-2
 \end{pmatrix},
\]
with each physical direction used by one successive pair. Thus the literal map in the [marked integral chart](rational-projective-heights-inside-one-row.md) is the same six-by-six matrix \(\left(\begin{smallmatrix}P&0&R\\0&Q_0&R\end{smallmatrix}\right)\), where \(P,Q_0,R\) are the successive coefficient pairs. The canonical physical metric \(3^{-1/2}\left(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\right)\) gives squared norm \(2/\sqrt3\le2\) to every named generator, so the short-generator criterion applies.

In the original order, the prefix saturation indices are \(1,1,1,1,2,14\); the corresponding grade indices in (1) are \(1,1,1,1,2,7\). These follow by integer elimination against the saturated preceding spans. The literal combined map has Smith entries \((1,1,1,1,1,14)\). Each physical coordinate has weight \(1/2\), so the raw loss is \(1/2\) at both \(2\) and \(7\) at every positive depth, and zero otherwise. The digit at \(7\) is therefore charged on the original witnesses, although every maximal scalar coefficient minor is a unit at \(7\).
