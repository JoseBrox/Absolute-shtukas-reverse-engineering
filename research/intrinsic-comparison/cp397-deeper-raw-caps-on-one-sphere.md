# CP397: exact deeper cap fibers at a common real radius

This is an exact comparison on one fixed, original six-tag slice of the determinant-seven carrier. It concerns its literal **raw tag** readings, not recovery of a changed aggregate observer. All other raw sectors are fixed.

## The actual six-tag slice

In the [orthogonal seven split](cp397-orthogonal-seven-local-split.md), use source 0 and its six literal tags \(0123,0132,0213,0231,0312,0321\). For tag \(i\) let \(f_i\) take value one on its source coordinate and its tied axes \(01/0,01/1,03/0\), zero elsewhere. These supports are disjoint in the original orthonormal raw frame, so the Gram matrix is \(4I_6\). The held four-cycle observer maps **each** to \((2,0,0,1)\). The oriented row list is \(2X_0+X_1,\ 2X_1+X_2,\ 2X_2+X_3,\ X_3+X_0\), whose determinant is \(8-1=7\); the last edge has head and tail weight one.

Write \(b=\sum_i f_i\). Take the protected primes from the original carrier, \(p=2,7,11,19,23\), with old depths \(h_p\ge1\) and \(M=\prod p^{h_p}\). For real radius control choose \(\eta=M/m\) with \(m\) positive and a unit at all those primes. On the rational sphere
\[
 L=\{z\in\mathbf Q^6:\ \sum z_i=0,\ \sum z_i^2=2\}
\]
consider \(b+\eta\sum z_i f_i\) for \(z\) integral at those primes. All points stay in the same old raw caps, have the same aggregate (at every depth), and have exactly squared norm \(24+8\eta^2\) and squared distance \(8\eta^2\) from \(b\). For \(\eta<1/\sqrt2\) they also stay in the same positive chamber. Cross inner products with the held uniform-tag directions are unchanged. The literal source coefficient of each \(f_i\) recovers \(z_i\bmod p^\ell\) at depth \(h_p+\ell\) because \(m\) is a \(p\)-unit. Increasing \(m\) makes the common real radius arbitrarily small. The denominators of the actual rational points are allowed to vary, but remain units at all protected primes.

## Full count of deeper cap fibers

At odd \(p\) in the protected list, eliminate \(z_6=-\sum_{i=1}^5z_i\). The rank-five quadratic form has Gram \(I_5+\mathbf1\mathbf1^\mathsf T\), determinant \(6\). The quadratic Gauss sum count for the nonzero value \(2\) is
\[
 N_p(1)=p^4+\left(\frac3p\right)p^2 .
\]
Indeed the zero-frequency term of the additive-character sum is \(p^4\) and the nonzero-frequency term for a rank-five form of determinant \(\Delta\) and value \(c\) is \(p^2(\Delta c/p)\), by diagonalizing the form and using \(G^2=(-1/p)p\). Here \(\Delta c=12\) has square class \(3\). All solutions are smooth since the form is nondegenerate and the value is nonzero. Each lifts in \(p^4\) ways per digit, so \(N_p(\ell)=N_p(1)p^{4(\ell-1)}\).

At two, use the integral polynomial \(Q=(\sum z_i^2)/2\) on the sum-zero lattice. In the five eliminated coordinates this is \(\sum x_i^2+\sum_{i<j}x_ix_j\). The equation \(Q=1\bmod2\) has the 15 patterns with exactly two odd coordinates in the six-coordinate list, plus the all-odd pattern. The latter is singular and impossible over \(\mathbf Z_2\): six odd squares have sum \(6\bmod8\), whereas the required sum is 2. At every two-odd pattern the gradient has a unit component. Thus the exact number of actual \(\mathbf Z_2\)-liftable cells at precision \(\ell\) is \(N_2(\ell)=15\cdot2^{4(\ell-1)}\).

The product of all selected \(N_p(\ell_p)\) is attained **simultaneously** by rational points integral at these primes, not just independent place witnesses. Here is an explicit weak-approximation argument on the same sphere. Write \(r=e_1-e_2\), \(u=e_3-e_4\), and \(R_a(v)=v-2(a\cdot v)a/(a\cdot a)\). At a local solution \(z_p\), choose the smaller valuation of \(\|r-z_p\|^2,\|r+z_p\|^2\), whose sum is 8. In the former case the two reflections use \(a=u,\ c=r-z_p\), in the latter \(a=r,\ c=-r-z_p\); in either case \(R_cR_a r=z_p\). These denominators are nonzero and of bounded valuation (at most \(v_p(8)\), and \(v_p(2)\) for \(a\)). For each finite requested precision, sufficiently precise approximation of the five coordinates of \(a,c\) by integer CRT makes the resulting rational double reflection equal to \(z_p\) modulo that cap. The sixth coordinate remains the negative sum. Both reflections preserve this hyperplane and the squared norm, giving an exact rational point at the same common radius. This proves equality in the product count, as well as an explicit finite construction.

Thus no rule using just the held data above can decide an independently prescribed deeper literal raw tag return. An additional joint label must have at least the displayed product number of states on this one fiber. This says nothing against using the actual full raw record, and imposes no extra state count for the unchanged four-cycle aggregate, which is already constant.

## Sharp radius for actual integers, with a different scale

On this same six-tag slice, two integer points in the same old raw cap class and with the same aggregate differ by \(M\sum z_i f_i\), where \(z_i\in\mathbf Z\) and \(\sum z_i=0\). The shortest nonzero integer difference has squared norm \(8M^2\). Hence a common covering ball of radius less than \(\sqrt2M\) contains at most one such point. If \(M\) is even, take \(B>M/2\) integral and the center \(Bb\); the two positive integer points
\[
 Bb\ \pm\ (M/2)(f_1-f_2)
\]
have equal absolute norm, the same old caps as one another, and lie at exactly \(\sqrt2M\) from the center. At that radius at most two points can occur: equality in the diameter bound makes any distinct pair antipodal. The center does not have to have the two points’ own cap class. Requiring that class at the center \(Bb\) instead makes the first nonzero radius \(\sqrt8M\), attained by the 30 signed root displacements \(M(f_i-f_j)\), \(i\ne j\), for \(B>M\). Odd protected primes distinguish signs in the next digit. At two opposite roots coincide in the first new digit; different supports already distinguish that digit.

Both thresholds are restricted to this site, these actual fixed tags, and the same aggregate. Other sites or free hidden directions can change the shortest displacement. The arbitrary small radius result above is semilocal rational, not an unrestricted integer bound or a statement for one fixed denominator. This finite cap theorem does not put these raw points inside the Langlands representation flags or identify a new native metric. Independent literal fixture, local counts, and CRT checks; no new Lean compilation.

Exact independent replay: site-0 layout reconstructed inside all 168 raw axes. Initial counts for (2,7,11,19,23) are (15,2352,14762,129960,280370); the dyadic precision-three count is 3840. A separate exact double-reflection replay realized all 35,280 joint first-level cells at 2 and 7 with varied simultaneously prescribed cells at the remaining places. These are finite replay checks; the proof above supplies the all-depth result.

Physical pins: [actual determinant-seven cycle and inherited raw metric](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e1e1110109f2bf793eff67ab0cc310bab0063fca/research/intrinsic-comparison/global-projected-word-metric.md#L86-L105), [six tags](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ee98d22169a6ca197b3682e6e99574c4cf129976/research/intrinsic-comparison/tag-mixed-global-grade-record.md#L4-L28), [physical descriptors](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ee98d22169a6ca197b3682e6e99574c4cf129976/research/intrinsic-comparison/common-active-filtered-comparison.md#L12-L33).
