# CP397: the actual envelope needs a kernel and an ambient complement

Independent exact check on the specific marked rank-two forward target, not a dimension bound on every arbitrary presentation. Use the coordinates \((z,t)\) of the [actual crossing-plane audit](AP-007-34x8i-cp397-actual-envelope-audit.md), identifying the target with the forward image \(T(R^2)\), where \(R=\mathbf Z_{(2)}\cap\mathbf Z_{(7)}\). Do **not** substitute the index-four filled-ray frame \((4z,t)\) at 2 or the unmodified determinant-15 target at 7.

Let \(G,B\) be the two matrices in that audit, and let \(H,H'\) be the upper and lower conjugate envelopes in the quadratic eigenfield. In a \(G\)-orthonormal relative eigenbasis the two envelope entries are respectively the maximum and minimum of \(1,\lambda\). Hence
\[
H+H'=G+B,\qquad H^{-1}+(H')^{-1}=G^{-1}+B^{-1}.
\]
Exact rational arithmetic in the specified \((z,t)\) frame gives
\[
(G+B)_{11}=\frac{55500771621}{1650567230},\qquad
(G^{-1}+B^{-1})_{11}=\frac{11482380586375}{79579953280212}.
\]
The former has 2-adic order \(-1\); the latter has order \(-2\) at both 2 and 7. A quadratic element integral at every prime over an old prime has integral trace there. Thus neither \(H\) nor \(H^{-1}\) is integral over the old semilocal base after extending the marked module to all primes above it. Passing to a larger number field cannot remove a negative valuation above an old prime.

There is also a branchwise check at 7. The eigenfield splits there, and the relative trace, determinant and discriminant have orders \(1,2,2\), respectively. Both eigenvalues and their difference have order 1. In \(H=\alpha B+\beta G\), with \(\alpha=(\lambda_+-1)/(\lambda_+-\lambda_-)\) and \(\beta=1-\alpha\lambda_-\), the orders are \(-1\) and at least 0. Both \(G\) and \(B\) have unit entries in this frame, so all entries of \(H\) have order \(-1\) on either branch. Since \(\det H=(\det G)\lambda_+\) has order 1, all entries of the inverse have order \(-2\). The orders multiply by the ramification index in any further local extension.

Consequently, a split primitive integral flag \(T_0\subset S\subset\mathcal O^a\) realizing this exact metric on the stated target by physical unit-axis least quotient needs both:
- a nonzero read-zero kernel \(T_0\), since a kernel-free realized Gram must have integral entries;
- a nonzero ambient complementary rank, since the algebraic annihilator quotient \(T_0^\perp/S^\perp\) realizes the integral dual with inverse metric. If \(S\) has full rank in the ambient module, primitivity gives \(S^\perp=0\), a kernel-free realization of the dual.

Thus \(a\ge 4\) for this actual rank-two marked target (already branchwise at 7). The argument is a nonintegrality obstruction, not the full-rank scalar obstruction used in the author's general \(3r\) worst case. It establishes no bound of 5 or 6 for the old semilocal target. It does not identify any auxiliary axes with the old physical carrier, globalize the old graph at 3 and 5, or turn the original least correction into an integral cap map.

Native Bridge supplied the initial primal/dual trace test in a discrete filled-ray frame; the root exact rational replay and Native Audit's independent local replay verify the stated primitive forward-image frame and its scope. The duality principle being tested is in Persistent's [dual quotient note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e634722f6a24abeb33b192e4ceaaf47ab42d14f4/mailbox/replies/AP-007-34x8i-dualbound.md).
