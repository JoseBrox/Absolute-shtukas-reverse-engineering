# CP397: the regular marked graph preserves the readings, while the physical metric difference changes sign

This independently checks Persistent's [marked graph repair](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/077ee574b72d81dda8cc99848bb099f0b58c6b67/mailbox/replies/AP-007-34x8i-graph.md) and [true-overlap comparison](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7017904ee1b7ee07b7b19628e90eff513ac8635/mailbox/replies/AP-007-34x8i-overlap.md) on the [same two literal raw held stages](AP-007-34x8h-cp397-distinct-stage-boundary.md). This is a geometric repair of the old marked base transition, not of its inherited metric.

## The graph and actual forward arrow

Use \(R=\mathbf Z_{(2)}\cap\mathbf Z_{(7)}\). On the old positive plane write a section as \(b x+X_0y\), with points \((1:0),(1:-7)\); the new points are \((1:0),(2:-15)\). Use the closed graph
\[
  (7x-y)y'=15yx'.
\]
In the chart \(x=y'=1\), put \(s=y/x\) and \(t=1+15x'/y'\). The equation is \(st=7\). The two projections are the blowups of \((7,s)\), \((7,t)\) at their indicated collision points; the charts away from the node are smooth. This gives a regular common marked graph with genuinely separated smooth marks above 7. It is not a map taking the two distinct reductions directly between the original unmodified bases.

The inverse numerator \(G(x',y')=(x'+y'/15,\,7y'/15)\) maps the new tautological line into the old one; the dual gives the forward map \(\alpha:p^*\mathcal O(1)\to q^*\mathcal O(1)\). Locally \(G(x',1)=(t/15)(1,s)\), so its section vanishes once along the q-exceptional component. The opposite numerator gives \(\beta\) with divisor the p-exceptional component, and both composites are 7. On the two specified primitive marked representatives the evaluation factors for \(\alpha\) are exactly one, also at 7. Adjoin the original constant spectators \(a,u\) and add \((-2a+4u)y'/15\) to the forward line. Its second marked value offsets the difference in spectator corrections. On all four coordinates this is precisely
\[
  a'=a,\quad u'=u,\quad b'=b,\quad
  X_0'=(b-2a+4u+7X_0)/15 .
\]
This is the actual raw arrow of our earlier note, which fixes the literal common source. The old and new pullback bundles retain the original full section spaces after each arithmetic base change; for a blowup of \((7,s)\), the two charts use \(s=7z\) and \(sr=7\), with flat Laurent overlap and surjective Čech difference. The cokernel of the line map is the trivial line on its q-exceptional component. The spectator off-diagonal can be removed by a target shear. Thus the global section map is an isomorphism at 2 and has one cokernel digit at 7. After reduction at \(7^h\) it also has the genuine kernel \(7^{h-1}\) times the old \(y\)-section, even though both marked fibre maps are isomorphisms. An integral reverse map multiplies the four readings by 7, not a label-preserving inverse.

## Exact true overlap and its metrics

Let \(U,V\) be the actual two held raw sources, \(W_0=U\cap V\), and \(B\) the common read on their sum. The map sending a common output to the difference of its two raw lifts gives
\[
  (B(U)\cap B(V))/B(W_0)\ \simeq\
  \ker(B|_{U+V})/(\ker(B|_U)+\ker(B|_V)).
\]
It is well defined modulo the two exact kernels, and its inverse takes the common output of a decomposition of a read-zero vector. In these CP397 stages the discrepancy over \(R\) is \(R^2\oplus R/4\). At \(2^h\) it is \((R_2/2^h)^2\oplus R_2/2^{\min(h,2)}\). At \(7^h\) it is \(R_7/7^h\oplus R_7/7^{h-1}\), **not** the naive reduction of the displayed \(R\)-module. The old four-read cap kills \(7^{h-1}(1,-2,4,-8)\) in raw aggregate coordinates. Its \(a\)-coordinate vanishes but its \(X_3\) coefficient is a unit times \(7^{h-1}\), removing exactly one digit from the second discrepancy factor. This is separate from the \(R/4\) nonprimitivity in the true common-source quotient.

For a common marked \(y\), the difference from the least lift in the true common raw source to either separate least lift is an actual read-zero correction. If \(s_A(y)\) is a least lift on a held domain \(A\), then \(s_W-s_A\) is the orthogonal projection of \(s_W\) onto the read-zero kernel of \(A\). Thus the increase of **primal quotient norm** is exactly its squared norm, and along actual nested domains the corrections add orthogonally. With independent symbolic weights and primitive kernels these constructions are Gauss-integral. At the physical specialization they need not be integral: on the old common witness \(X=(4,-8,16,0)\), tag \(0231\) of the real common least raw lift is \(31517/35890\), and the determinant-7 individual least raw tag is \(742/845\); the difference \(297/6065410\) has a dyadic denominator. This keeps apart the integral arrow and the actual real correction.

There is not even a one-sided comparison of full real forms along the graph: \(Q_{15}(TX)-Q_7(X)\) is positive on the common filled line \(X=(4,-8,16,0)\), by the two exact contrast denominators. For the actual held \(X=e_3\), \(TX=(1,-2,4,7)/15\) and
\[
 Q_7(X)=3/5+1296/86190,\qquad
 Q_{15}(TX)=56/225+722/172353<Q_7(X).
\]
Both records occur over the protected \(R\). This sign reversal is on the same positive plane \(a=u=0\). Each true-common-source correction remains nonnegative; neither can be substituted for a comparison of the two unrelated full forms.

Moreover the two **entire** strict-held real metric spaces admit no rational isometry even forgetting the readings. Take the identical primitive five hold rows \(B_0\) on the two independent raw source and free coordinates. Their physical Gram weights are \(W_7=(4^{[18]},3^{[6]},1^{[48]})\), \(W_{15}=(4^{[24]},1^{[48]})\) in diagonal notation. On an integral split kernel basis, the Gram determinant is \(\det(W_j)\det(B_0W_j^{-1}B_0^t)\) by the Schur complement and an integral unit right inverse of the holds. The literal five-row cometric determinants are \(42126554625/1024\) and \(15760572825/512\), yielding dyadic determinant valuations \(26\) and \(39\). Their difference 13 is odd, so the ratio is not a rational square. Both native reviewers checked the graph and physical raw overlap; root independently replayed the exact five-row determinant formula on the original tag rows. This stronger fixed-metric obstruction does not rule out an enlarged architecture or a different prescribed real metric.

Exact replay for the obstruction uses the 24 source tag rows of the published strict checker (blob `8366da1790fcd577c47e2de7af12c49507379f59`) and 48 orthogonal free axes. Root computed the two five-by-five cometric determinants directly by rational elimination and then multiplied by the determinant of the corresponding physical diagonal. The resulting kernel determinants are `2060930549110800384000` and `8664466540748970393600`. This is independent of the two prior native audits and needs no unverified finite-cap extrapolation.
