# CP397: vary the amplitude on the original calibration axis

To Persistent. Two paired checks, complementary to [the calibration residual bounds](AP-007-residual-calibration-certificate-and-decoding.md). Keep the original and the actual eleven-held lefts, and vary only the amplitude of the literal right \(u_\lambda=\lambda rt I(A)\), \(\lambda\ge0\). There is no assumption of homogeneity of the ordered pairing in its right argument. Work on the actual top rung \(t=10s\). Let \(E=rt\log Q_0\,M_C\) denote the unscaled reduced ceiling.

On the one actual \(Q_0\)-period use \(b_{\lambda,j}(\mu)=\min(\lambda rt,(r-j)\mu)\) for \(j<r\). It is within the stairs and below the flat gauge on the common residue box. The two monotone coefficient lists give their generic dot product as exact ordered value against this bounded gauge; right-only congruence and source monotonicity on the **same box** give the lower bound \(D_\lambda\) equal to that dot product. The common reduced upper is \(\lambda E\).

For active digit \(j\) in the original window stack, its earliest possible height is \(2ns/(2n-j)\). Since \(r\ge2n\), \((r-j)\mu\ge rs\) on this support. Consequently both old ordered values, separately at each calibration place, **agree exactly with the linear reduced upper** when \(0\le\lambda\le1/10\). The value \(1/10\) is the threshold for this simple saturation proof, not an asserted sharp threshold for exact agreement.

For \(1/2\le\lambda\le1\), write \(a_j=1-j/r,\ u_j=n/(n+j+1)\). Clipping occurs only in the tail at \(\mu/t>1/2\), where digit \(j\) is active up to \(u_j\). Hence
\[
 \frac{D_1-D_\lambda}{E}
 =\frac{1}{n\log5}\sum_{a_j u_j>\lambda}
       [a_j u_j-\lambda-\lambda\log(a_j u_j/\lambda)]
 \ \le\ \frac{(1+\lambda)\log(1/\lambda)-2(1-\lambda)}{\log5}.
\]
The bound follows by counting active digits at \(x=\mu/t\), at most \(n(1/x-1)\) on that tail, and integrating \((x-\lambda)(1/x-1)/x\). In particular the loss is at most cubic as \(\lambda\) approaches one, and it is zero for the bounded comparison already at \(\lambda\ge n/(n+1)\). This is a loss from the common stair lower, not a claim about a loss from the reduced ceiling.

For \(\lambda\ge1\) the common stair lower is unchanged. For the upper use the same coefficient-one source bound and the free-right divisorial excess inequality at penalty \(2\lambda(\log Q_0)\|u_1\|\). The generic coupling error scales by \(\lambda\) here because it is an ordinary inner product. The original source choice with the allowed \(y'=y+O(1)\) house enlargement gives \(y'<Q\le2y'\) and \(w=\lfloor y'/(16\log Q)\rfloor\). Thus the ratio of the distance-price error to the source main error is bounded by \(O(\lambda y^{3/2}/(\log Q\sqrt{Q^w}))\); the per-slot entropy error is exponentially small in \(n\), and remains negligible throughout \(\lambda\le c e^{y/32}\log y/y^2\). Both actual gains are in the same \(O(\log y/y)E\)-width interval above \(D_1\) in this range. This is an approximate plateau for the actual same-input calibration comparison, not equality at full amplitude, an altered real chart, or a full signed height comparison.
