# CHAIN45: preserving the original tag detectors costs a fixed real error

The [filtered graph comparison][graph] preserves three original marked vectors and their cap diagram, and its real error tends to zero as the uncharged denominator grows. Requiring the actual detector evaluations **on each physical tag**, not just the sum of the tags, changes the infimum. With the same marked values and the actual forward prefixes, the sharp squared Frobenius error is \(26/5\). It is attained at denominator \(5\), and allowing two independent tag maps in the full ambient array does not lower it.

## Actual orbit and tests

Use the [all-prefix comparison][orbit] and its original physical coordinates \((a,b,c,e_{104},d,e_{111},e_{112})\). The primitive frame of the seven-dimensional metric orbit is \((w_0,w_1,c,b,d,x,a)\), where
\[
  w_0=a+c-e_{111},\quad w_1=b+c-e_{104},\quad
  x=e_{104}+e_{111}-e_{112}.
\]
The two initial generators are \(2w_0,2w_1\); the interleaved original unit generators are retained at their actual prefix positions. The real comparator is \(V=(I-P_B,P_B)\), with \(P_B\) the orthogonal projection onto the span of \(b,e_{104},k=w_0-3c\). Those three vectors are orthogonal with squared lengths \(1,1,6\).

The pinned compiler [source][compiler] gives \(w_0=P_{0,1}\), \(w_1=P_{0,2}\), on which the detectors \(Z_{0,1},Z_{0,2}\) evaluate as minus the two coordinate covectors. The other receiver-0 primitive columns lie in \(K_0\subset\operatorname{Ann}(D_0)\): they kill the twelve raw dyadic testers, and also the two seven-adic testers embedded from the stable lattice. The [full compiler replay][replay] checks that the latter evaluate only on their own stable equations. In particular \(c,b,d,x,a\) and the six interleaved unit columns through prefix 13 are silent. On the displayed physical orbit the two nonzero covectors are \(e_{111}^*+e_{112}^*\) and \(e_{104}^*+e_{112}^*\). Write \(D\) for the full pinned tester tuple. Tagwise retention means \(D F_0=D\), \(D F_1=0\) on a tag-zero input, the values carried by the literal native transporter on this orbit; it is not the condition \(D(F_0+F_1)=D\). The marks require the same exact outputs as the native transporter on \(r=2a+c,b,d\): respectively tag zero, tag one, and tag zero.

## Exact optimization and an attainable bound

Let \(P_0\) be primitive frame projection onto \(b,x\). First put \(F_0=I-P\), \(F_1=P\), and \(Q=P-P_0\). Its detector-neutrality forces both \(w\) output coordinates to vanish. The forward prefixes then force \(Q(w_i)=0\), and the marks give \(Q(b)=Q(d)=0\) and \(Q(c)=-2Q(a)\). Because \(c\) enters before \(b,d,x\), the only possible image of \(a\) is a multiple of \(c\). Thus the free variables are precisely
\[
 Q(a)=\lambda c,\quad Q(c)=-2\lambda c,\quad
 Q(x)=\mu c+\nu b+\rho d+\sigma x .
\]
These conditions are also sufficient. With the actual scaled prefix lattices the five coefficients of \(NQ\) are independent integers for the integer-cleared budget; no unseen requirement on \(w_0,w_1\) remains.

For \(T=P_B-P_0\), physical Frobenius pairing gives \(\|T\|_F^2=7\). The Gram of the five correction maps in the order \((\lambda,\mu,\nu,\rho,\sigma)\) is
\[
 \begin{pmatrix}19&3\\3&1\end{pmatrix}\oplus\operatorname{diag}(1,1,3),
 \qquad
 (\langle Q_j,T\rangle)_j=(-2,0,1,0,-3).
\]
For a direct computation let \(J\) have columns the displayed primitive frame in physical coordinates. For the primitive matrices \(Q_j\), take the Euclidean dot products of \(JQ_jJ^{-1}\) and similarly pair them with the orthogonal projector minus \(JP_0J^{-1}\). The normal equations give the unique continuous optimizer \((-\tfrac15,\tfrac35,1,0,-1)\). Equivalently the one-arm error is
\[
 \|Q-T\|_F^2=\frac{13}{5}+(\mu+3\lambda)^2+
         10(\lambda+\tfrac15)^2+(\nu-1)^2+\rho^2+3(\sigma+1)^2 .
\]
For positive \(N\) prime to \(14\), set \(L=N\lambda\) equal to the nearest integer to \(-N/5\), take \(N\mu=-3L\), and take \((\nu,\rho,\sigma)=(1,0,-1)\). It follows that the exact two-tag minimum under the globally integer-cleared budget is
\[
 \frac{26}{5}+\frac{4\,\operatorname{dist}(N,5\mathbf Z)^2}{5N^2}.
\]
The semilocal minimum \(26/5\) is attained at \(N=5\). The graph has the existing filtered inverse on its image given by tag addition. Its ambient filtered automorphism is obtained by subtracting \(P\) of the tag sum from tag zero and adding it to tag one; \(P\) is extended by zero on the other primitive columns. Notably \(P\) is not required to be idempotent.

## No improvement from independent arms or the ambient array

Suppose \(F=(F_0,F_1)\) is any linear map preserving the actual forward prefix on each tag, the exact three marked values, and the complete tagwise tests. There is no addition premise. At prefix 13 its images of \(W\) lie in the two copies of that prefix's rational span. This span is the orthogonal direct sum of \(W\) and the six disjoint unit columns. Projection onto \(W\) deletes those literal earlier unit columns and keeps the remaining prefix generators unchanged. It therefore preserves each relevant lattice and protected reduction, exact marks and tests, and can only decrease the error. After projecting, \(F_1\) and \(I-F_0\) are separately in the same affine class of admissible \(P\)'s. Each independently costs at least \(13/5\) in its own arm. The minimizing graph attains both bounds, so adding independent arms or extra physical output coordinates cannot lower the minimum. The same argument applies to the fixed integer-cleared budget separately on both arms.

One obstruction survives without the marked values or filtration. Let \(H=\ker(D|_W)=\langle a,b,c,d,x\rangle\) and let \(P_H\) be its orthogonal projection. For either corrected arm, the detector equality forces its image into \(H\), so its distance to \(P_B\) is at least \(\|(I-P_H)P_B\|_F^2=7/9\): \(b\) has zero cost and \(e_{104}\), \(k\) have squared residuals \(2/3,2/3\), with the latter divided by \(6\). The two-arm floor is \(14/9\), attained on \(W\oplus W\) with \(P=P_HP_B\) when the prefix and mark equations are not imposed. In the full ambient space this last relaxed claim is asserted only on \(W\oplus W\): removing the prefix premise also removes the reason to project away all outside coordinates.

Both separate conditions matter. For a control that keeps the exact tests and all three marks but filters only the **sum**, set \(u=a-2c-x/3\) and use \(P=bb^*+(x/3)e_{104}^*+uk^*/5\) in the addition graph. This is integral over the semilocal ring (denominator \(15\)), and the sum is the identity. But \(P(c)=-2u/5\) is not in the true prefix-three span. Its squared error is \(14/9+16/225=122/75\), strictly below \(26/5\). In fact \(P_HP_B\) is the same formula with the last denominator \(6\), and the difference is orthogonal to the detector-only residual.

Exact detector retention is essential. If only the sum is tested, the graph in [the previous comparison][graph] already achieves vanishing error. If exact tagwise equality is replaced by any one fixed congruence modulus \(M\), round the coordinates of \(N(P_B-P_0)\) into \(M\) times the integral filtered, mark-zero lattice from that comparison. For unit denominators tending to infinity the graph still preserves the exact three marks and the filtered cap diagram, agrees on the tester values modulo \(M\) at the protected primes, and has error \(O(M/N)\) in norm. This does not imply a common exact solution or a uniform approximation with error tending to zero at a fixed denominator. These are native CHAIN45 bounds, not a general determinant or placed-tensor comparison.

The [exact metric checker][check] replays both local floors and 43 denominator witnesses.

[check]: ../../computations/support/chain45-original-tag-detector-floor.js
[graph]: chain45-filtered-graph-approximation-on-original-orbit.md
[orbit]: chain45-all-prefix-common-metric-and-raw-transition.md
[compiler]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/970d774f23728fb56ef0aea859ff696a5d880973/research/foundations-rebuild/a-native-column-chain-for-the-Alpoge-comparison45.md#L7-L35
[replay]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/970d774f23728fb56ef0aea859ff696a5d880973/research/foundations-rebuild/check-or3-source-column-chain45.js#L8
