# CP397: finite oriented trace Frobenius, and its real metric obstruction

This is a finite strengthening of the [signed native height test](../foundations-rebuild/fixed-pair-obstruction-to-signed-native-height.md). It uses the actual old four-prime packet and one native Gaussian actor with two **oriented trace** readings, not a reconstruction of proper unequal-sheet motion in the source.

## One actual packet and two literal trace covectors

Use the original signed two-coordinate CP397 carrier with actual unit tag decoder and primitive ordered rows \(U,V\). The pinned sign and CRT law gives, at fixed depth \(H=4\), independent uniform low and high pairs on the rational sheet modulo the common four-prime product to that depth. Use ordinary representatives for \(K\) and balanced signed representatives for \(X\) in each ordered low/high block. The literal sign changes send \(X\mapsto-X\), fix \(K\) and transport all the original sign labels. They are not claimed to be recoverable from the compressed old \(T=4c\) reading.

Take \(a=1\), \(b=7^2\,11\,19^3\,23^4=1034572456841\), \(c=b+1\), and retain the actual actor
\[
 Z=cK+iX .
\]
The two literal oriented trace reads are
\[
 T_\pm=\tfrac12\operatorname{Tr}((1\mp i)Z)=cK\pm X .
\]
The half trace is computed as a signed sum of the two original split integer components; no division in a dyadic output cap is used and no inverse of \(cK\) at 2 is claimed. At each of the four old tested primes, \(a,c\) are units and actual residue Frobenius of \(\mathbf Q(i)\) is conjugation. It swaps these two reads. The pointwise transfer on the source trace actors follows from the actual finite relabelling of the ordered signs and the source digit-point equivariance. The source traces themselves are rational one-sheet actors, not the two proper-sheet points.

Hold the oriented probe \(F=K+X\) fixed (do not simultaneously conjugate it). The ordered determinants against \(T_+\) and \(T_-\) are \(-b\) and \(-(b+2)\). The match is literal: \(T_+-F=bK\), so the exact common low-prefix depths at \(7,11,19,23\) are \(r=(2,1,3,4)\), while the conjugate/wrong trace has unit determinant at every tested prime.

## The exact fixed-profile test

For both traces choose the same weight-one profile \(b_H\) on the first \(H=4\) digits throughout \((1,3/2]\), with unboxed points \(y_\pm\). Keep one free labelled CRT information probe
\[
 v=\mathcal I((F\bmod p^{r_p})_p)
\]
on the same original low packet. In the actual fixed source over \(\mathbf Q(i)\), the two orientations of the pairing with this one probe are
\[
 \beta_p(v,y_+)=\beta_p(y_+,v)=r_p\log(3/2),
 \qquad
 \beta_p(v,y_-)=\beta_p(y_-,v)=0
\]
at the four stated inert places. The forward lower for the match restricts the right profile to its matched prefix, uses the literal prefix equality and right box replacement, and enlarges on the **same trace** by the source monotonicity on its full uniform \(p^H\)-box. The reverse lower can use the full-period \(r_p\)-digit profile on that same trace, right-equivalent to the actual information of \(F\bmod p^{r_p}\). The foreign CRT components do not give a new positive local read.

For the upper, right box replacement on the full short profile, with norm equality, identifies the reductions of its boxed and unboxed forms. The short band profile is central under the same full \(p\)-period stack. The source’s central inner-pairing rule then gives the exact reduced inner with the full-period \(r_p\)-prefix information: \(r_p\log(3/2)\). In both orientations one may remove the foreign CRT contributions in the generic and reduced inner products: put the actual independent uniform p-box and foreign bins on disjoint site blocks by a finite common relabelling; use both the positive block and its actual chosen opposite in that same chart. Each pairs to zero with the p-box, remains opposite under reduction, and the two additions give equality of the reduced inner with and without the foreign block. This uses no bilinearity of the Busemann pairing. For the wrong trace, the unit determinant gives actual independence of the p-box from the fixed probe; its reduced upper is zero, and the generic lower is nonnegative. This is a fixed-H finite source calculation, not an all-prime heat or height theorem.

## Why this is not the inherited real comparison

The original inherited Gram on \(U,V\) is
\[
 \begin{pmatrix}19898&-960\\-960&5123047750\end{pmatrix}.
\]
It follows from the original tied-site weights \(4,4,4,3\) and free unit coordinates of the actual sparse vectors, not from a metric fitted to the contact values. For any nonzero rational coefficients \(a,c\), the two native rays \(cU\pm aV\) have crossed inner product \(19898 c^2-5123047750 a^2\). It is never zero: the coefficient ratio has odd 5-adic valuation. In the source the corresponding equal-profile rational trace digit points are generically orthogonal by the common full-norm linear-change rule, since \((K,X)\mapsto(cK+aX,cK-aX)\) is invertible. No no-padding real isometry can identify those particular literal rays with the two source points. Recovering a separate physical metric leg or a genuine unequal-sheet spectral comparison is a different task.

Thus the same finite marked packet really detects the oriented right trace Frobenius at four different held depths. It does not supply the signed uniform height transfer, exact ordinary witness, arbitrary prime support, or proper-sheet MoveDigits. Independent exact arithmetic, two-orientation source check and original metric replay; no Lean compilation.

Exact pins: [literal split raw columns](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1b632c8b/computations/support/cp397-growing-graph-pairing.js#L6-L18), [tied-site and free-axis metric weights](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1b632c8b/computations/support/cp397-common-holds-for-complementary-observers.js#L21-L28), [old signed CRT law](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/79d9ea4a/research/intrinsic-comparison/cp397-physical-copy-parity-and-orthogonality.md#L23-L36), [actual digit equivariance](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L77-L88), [staircase and right replacement](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L111-L228), [source pairing and opposition](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L295-L360).
