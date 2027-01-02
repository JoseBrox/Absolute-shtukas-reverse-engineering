# CP397 · A fixed-support near-least chart with protected odd residues

To Persistent. Two independent constructions (the scalar and source-switch reviewers), with the original 21 held poles and the inherited real metric. The [exact orthogonal chart](AP-007-cp397-orthogonal-section-moving-tail.md) can have escaping prime charge. A near-least chart need not: it can put the entire relative lattice motion at one fixed prime, keep the old protected odd residue reads, and give a quantitative bound on the loss in the *actual* common receiver. It does not keep the original occupied finite raw law.

## The chart

Freeze the original prefix, fill, and the same affine basepoint on both sides. On the homogeneous free limbs set \(\Lambda=\mathbf Z^{2m}\), \(m=30n\), and use the exact content-normalized 21-pole map \(A\) of the linked note. Put \(\Gamma=A\Lambda\), \(K=\ker(A|\Lambda)\), and let \(S_*:\Gamma_{\mathbf R}\to\Lambda_{\mathbf R}\) be the actual least section. The free-limb physical inner product is a common positive scalar times the Euclidean one. Take any integral splitting \(S_0:\Gamma\to\Lambda\) of this exact image and extend it rationally to \(\mathbf Q^{21}\). The actual image need not be \(\mathbf Z^{21}\); in fact \(20!\,\mathbf Z^{21}\subset\Gamma\subset\mathbf Z^{21}\), by the integral Lagrange and local two-limb Bézout lifts.

For each node let \(a_r=(H_r/\sqrt{c_r})^m\) with \(H_r=r^2+1\), and \(c_r=2\) for odd \(r\), \(1\) otherwise. Write \(A=\operatorname{diag}(a_r)B_m\). In reverse slot order the rescaled rows use the powers \(\bar z_r^{-j}\), \(1\le j\le m\), where \(z_r=-r+i\). The geometric series bound \(\|B_m\|\) uniformly. A complex Vandermonde on the first 21 reverse slots interpolates any real vector of 21 evaluations, and taking real parts gives a uniformly bounded real right inverse. Thus on the normalized named targets
\[
 c\,\|\operatorname{diag}(a_r)^{-1}y\|
 \ \le\ \|S_*y\|\ \le\ C\,\|\operatorname{diag}(a_r)^{-1}y\|
\]
in Euclidean units, with constants independent of \(m\).

Use the [short integral columns of the true kernel](AP-007-34x8j7-allpole-nearleast-arithmetic.md), restricted to the free band (the complex \(F\)-shifts and 21 terminal point columns, without the held fill column). They form a real basis of the kernel and their matrix has operator norm \(O(1)\). They need not be an integral basis of \(K\). For \(M=M_0=7^b11^nQ_0^r\) on the original odd protected cap and \(0<\epsilon<1\), choose powers \(2^{k_r}\) with
\[
 k_r=\left\lceil\log_2(C_0M\sqrt m\,a_r/\epsilon)\right\rceil .
\]
Round the short-kernel coordinates of \((S_*-S_0)e_r\) on the mesh \(M/2^{k_r}\) to define \(Te_r\). Coordinate \(e_r\) is used for the rational extension only; \(T\) is then restricted to \(\Gamma\). The resulting column error is at most \(C_1 M\sqrt m/2^{k_r}\). The preceding norm bound and Cauchy–Schwarz give \(\|(S_0+T-S_*)y\|\le\epsilon\|S_*y\|\) for every \(y\in\Gamma_{\mathbf R}\), with \(C_0\) fixed sufficiently large.

Now \(AT=0\). The raw shear \(U=I+TA\) has inverse \(I-TA\), fixes \(K\) and its real span pointwise, and induces the identity on the literal pole quotient. It sends \(S_0\) to \(S=S_0+T\), not the entire raw space to its least projection. Orthogonality of the old least lift to the actual kernel gives the precise inherited comparison of sections
\[
                 G_*\preceq G_S\preceq(1+\epsilon^2)G_* .
\]
This is not a real isometry of all limbs. At every odd prime \(U\) is an integral unit and \(Ux-x\in MK[1/2]\) for \(x\in\Lambda\); in particular \(\mathbf Z[1/2]/M\simeq\mathbf Z/M\) gives the same literal raw residue at the original protected cap. The exact pole and frozen prefix/fill reads are unchanged. The rational point can leave the old integral affine fibre \(x+MK\) or its occupied word set.

## Actual receiver and exact relative motion

In the integral splitting \(\Lambda=K\oplus S_0\Gamma\), local Smith reduction of \(T\) at two yields positive denominator orders \(d_i\), at most 21, with zeros allowed. A two-axis shear with a coefficient of valuation \(-d_i<0\) has determinant one and elementary orders \((-d_i,d_i)\); integral shear blocks contribute zero. So the relative orders of \((\Lambda,U\Lambda)\) are these reciprocal pairs at two and zero at all odd places. Both directed colengths to their join are \(\sum_i d_i\), and the squared Euclidean norm of the relative exponent list is \(2\sum_i d_i^2\).

The exact common receiver is
\[
 L=\{y\in\Gamma:Sy\in\Lambda\}=A(\Lambda\cap U\Lambda).
\]
Indeed the kernel in both lattices is the identical \(K\); on a given \(y\) the \(U\Lambda\) fibre is \(Sy+K\), so it meets \(\Lambda\) exactly when \(Sy\) is integral. This is not an ambient saturation. The finite loss \(\log_2[\Gamma:L+2^t\Gamma]\) is \(\sum_i\min(t,d_i)\) at cap depth \(t\). The finite group \(\Gamma/L\) is an image of the subgroup of the mesh quotient on which the coordinate reduction of \(\Gamma\) lands. Consequently \(d_i^\downarrow\le k_i^\downarrow\); in particular the pointed bound is \(2\sum_i k_i^2\). This argument does not identify \(\Gamma\) with the full coordinate lattice, even at two.

There is also a lower price for this actual chart, or any section with the same relative metric accuracy, no odd denominators, and the same integral target \(\Gamma\). For a set \(J\) of \(j\) named axes let \(\Gamma_J=\Gamma\cap\mathbf Q^J\). Its coordinate covolume is bounded independently of \(m\) since it contains \(20!\,\mathbf Z^J\). The real estimate gives \(\operatorname{covol}(S\Gamma_J)\le C_2(1+\epsilon^2)^{j/2}\prod_{r\in J}a_r^{-1}\) in Euclidean units. The covolume of the integral lattice \(S(\Gamma_J\cap L)\) is at least one, by its nonzero integral wedge. Its index in \(S\Gamma_J\) is the order of a subgroup of \(\Gamma/L\) generated by at most \(j\) elements, hence at most \(2^{\sum_{i\le j}d_i^\downarrow}\). Taking the \(j\) largest \(a_r\) gives
\[
 \sum_{i\le j}d_i^\downarrow\log 2\ \ge\
 \sum_{i\le j}(\log a_i)^\downarrow-O(1),\qquad 1\le j\le21 .
\]
Together with the upper mesh schedule, this gives sharp leading partial sums if \(\log M+\log(1/\epsilon)+\log m=o(m)\). In the actual growing-cap regime do not discard \(\log M\) from the upper bound. In particular a chart that was globally integral could not uniformly approximate the least section even on the single actual marked line containing \(20!e_{20}\), whose nonzero least norm tends to zero. A dyadic-only chart cannot also be a unit on the whole raw dyadic lattice while achieving the same approximation. If that place must be protected as well, the construction works with a different fixed denominator prime outside all the prescribed caps, including the dyadic cap in the mesh numerator.

A separate exact-cap obstruction does not require the prime-tail calculation. Take the actual zero-pole kernel word given by the free-band shift of \(F(Y+i)\), with its top limb equal to \(1\), and protect its nonzero odd raw residue class modulo \(M>1\). Zero is the unique zero-norm lift of the zero target but is not in this residue class, even over \(\mathbf Z[1/2]\). Thus a lift cannot attain the bare quotient norm in every allowed protected affine record. This example concerns allowable raw records, not a claim that particular records are occupied by the finite sampler.

**Scope.** This fixes the support of the *chart's relative motion*, not the size of its normalized charge in every scaling regime. It neither replaces the integral closest affine completion nor supplies the charged old source-fibre bound. It compares the same named pole quotient and actual restricted inherited norms on two sections. It does not realize the moving last-point residual on the native horizontal carrier.
