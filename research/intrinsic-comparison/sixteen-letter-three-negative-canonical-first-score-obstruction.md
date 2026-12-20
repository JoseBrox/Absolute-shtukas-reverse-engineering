# The positive-root site rule does not extend to all six first scores

On a word with one positive site and three negative sites, the [positive-root star construction](sixteen-letter-full-native-positive-root-mixed-star.md) preserves the full native pair on each mixed edge and the joint vector of its three second scores. This result rules out extending that particular site rule for the first score to **all six edges** while requiring the full negative–negative, mixed–mixed and negative–mixed crossing comparisons. It holds even if the second scores can be redesigned nonlocally. It does not change the original mixed-star theorem or rule out a different joint law for the first scores.

## A tail condition on any full comparison

Index the three opposite edge pairs by \(i\), writing \(H_i\) for the negative edge and \(M_i\) for the mixed edge of a pair. Assume the native one-edge pair laws, the literal marked product on each opposite pair, and upper-intersection domination relative to the literal second scores for every adjacent pair. The individual second-score variance is \(v=1-2/\pi\); a literal adjacent covariance is \(v/2\) by its common site contribution, and opposite scores are independent. Clipping and integrating joint upper probabilities gives the same covariance lower bound for each actual adjacent pair. For distinct \(i,j\), the two opposite sums have variance \(2v\), covariance at least \(2v\), and equal means. Hence there is a common sum \(S=H_i+M_i\) almost surely for all three pairs.

Write \(U_{H_i},U_{M_i}\) for the native first scores. For \(a=5/6\) let \(F_L\) be the event \(U_{H_i},U_{M_i}\le-aL\). The common nonquarter first-score density is at least \(2\phi/3\) on the negative half-line, as in the [two-negative test](sixteen-letter-two-negative-tail-dependence.md). Each nonquarter class has conditional mass at least \(1/6\) there. In the unsplit Gaussian pair the conditional second-score mean is \(\rho u\), with \(\rho>63/100\) and conditional variance \(\tau^2<3/5\). For \(u\le-aL\), the probability of a second score \(\ge-L/2\), conditional on its particular class, tends to zero uniformly. By the marked product on pair \(i\), \(\Pr(S<-L\mid F_L)\to1\), and \(\Pr(F_L)\ge cL^{-2}e^{-25L^2/36}\) for some \(c>0\).

Now fix \(B>5\), and in another pair \(j\) put \(G_B=\{5\le U_{M_j}\le6,\ U_{H_j}\ge-B\}\). The [accepted native positive exterior allocation](sixteen-letter-four-cell-explicit-tail-seams.md) allows a negative mixed second score at \(u\ge5\) only in \([-u^{-2},0]\), so \(M_j\ge-1/25\) on \(G_B\). Thus \(G_B\) and \(S<-L\) imply \(H_j-\rho U_{H_j}<-L+1/25+\rho B\). The native negative-cell pair is dominated by four times the original bivariate normal law, so
\[
 \Pr(G_B,S<-L)\le
 4\exp\left(-\frac{(L-1/25-\rho B)^2}{2\tau^2}\right)
\]
for sufficiently large \(L\). Its quadratic exponent \(1/(2\tau^2)>5/6\) exceeds \(25/36\), the exponent for \(F_L\). Therefore
\[
 \Pr(G_B\mid F_L)\longrightarrow0.
\]
Only the accepted native positive exterior support, not arbitrary Gaussian coupling, gives the bound on \(M_j\).

## The extended site rule violates the tail condition

In the site rule, use independent positive half-normal proxies \(x_s\) and independent Haar uniforms \(r_s\) modulo one at the four sites. The conditional kernel \(K(du\mid x_s,x_t)\) for edge \(st\) is read at quantile rank \(r_s+r_t\bmod1\). On the exterior \(\lvert u\rvert\ge5\) its density relative to the common first-score law \(\pi\) is \(R_u(x_s)R_u(x_t)\). The [uniform outer bound](sixteen-letter-two-negative-tail-dependence.md#consequence-for-the-previous-star-construction) gives \(\sup_{x,y}K((-\infty,-B]\mid x,y)\to0\).

Given a first score \(u=-m\) in the negative exterior, the tagged mixed second score is at most \(-\rho m/2\) with probability tending uniformly to one as \(m\to\infty\), by the conditional Gaussian bound and the lower bound \(1/6\) on mixed class mass. Given a negative mixed second score \(-v\), the positive proxy has density proportional to \(e^{-x^2-\sqrt2vx}\) on \(x\ge0\), by the literal half-normal difference. Its probability of \(x>1\) is at most \(e^{-1-\sqrt2v}\), by substituting \(x+1\) in the tail integral. The canonical tag uses that conditional proxy law. For an exterior \(u\), the exact product form \(R_u(x_s)R_u(x_t)\) gives that tilted proxy law at both endpoints. Consequently all four proxies lie in \([0,1]\) with probability tending to one conditional on \(F_L\).

There is an \(\eta>0\) such that \(K([5,6]\mid x,y)\ge\eta\) for almost every \(x,y\in[0,1]\). Indeed for \(5\le u\le6\) and \(v\in[1/200,1/100]\), the native positive exterior assigns a negative second score \(-v\) to each mixed label with fraction at least \((1-36/100)/2>0\). On this compact interval and \(0\le x\le1\) the native density and the tagged likelihood relative to the half-normal measure are bounded below. Thus each \(R_u(x)\) has a positive uniform lower bound there, and the exterior product kernel gives the claimed \(\eta\). Choose \(B\) so the uniform lower-tail kernel mass below \(-B\) is less than \(\eta/4\).

For opposite pair \(i\) denote its quantile ranks by \(r_1,r_2\); for pair \(j\) use \(r_3\) on the mixed edge and \(r_4\) on the negative edge. On \(F_L\) the uniform outer bound gives \(r_1+r_2<\eta/8\) for large \(L\). Conditional on the proxies and \(r_1,r_2\), the crossing rank \(r_3\) is uniform and \(r_4=r_1+r_2-r_3\bmod1\). To see this, fix the two disjoint sums on pair \(i\), leaving one independent free Haar salt in each edge. The crossing rank sums one salt from each of these edges. Conditioning further on \(F_L\) does not affect this statement.

When all proxies lie in \([0,1]\), the set of ranks sending \(r_3\) to \([5,6]\) has mass at least \(\eta\). Restrict it to \([\eta/4,1-\eta/4]\), leaving mass at least \(\eta/2\). On that set \(r_4=1+r_1+r_2-r_3\ge\eta/4\), so its first score is at least \(-B\). Thus \(\liminf_L\Pr(G_B\mid F_L)\ge\eta/2\), a contradiction.

No hypothesis identifying negative-edge scores across different sign words is used. A fixed sufficiently large \(L\) gives a strict discrepancy on continuity cuts, so the exclusion extends to sequences converging jointly to this extended site rule. Convergence of one-edge laws alone does not determine that joint first-score law.
