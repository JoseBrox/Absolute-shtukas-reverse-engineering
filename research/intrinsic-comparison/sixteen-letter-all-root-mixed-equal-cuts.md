# Equal mixed cutoffs at every root

The [site-symmetric two-block comparison](sixteen-letter-all-root-negative-equal-cuts.md) gives equal negative cutoffs at every root. It also gives **equal mixed cutoffs at every real threshold** in the native limit, and at every fine cutoff simultaneously on all sufficiently fine odd-binomial stages. Both incident edges must be mixed. This neither compares unequal cutoffs nor gives a mixed/negative comparison in this site-symmetric construction. No test may condition on the private choice of the distinguished site.

Fix actual signs with the two leaf signs opposite to that of the shared site. The two mixed reference laws are equal. The auxiliary second coordinates are identical when their edges share a private pair and independent otherwise. Each case has probability \(1/2\), so their auxiliary upper intersection is \((p+p^2)/2\) for marginal upper mass \(p\). This leaves the actual rooted transports and disjoint edge products unchanged.

A [different construction for a one-negative word](sixteen-letter-one-negative-mixed-star.md) recovers the full joint law of its three mixed second coordinates, including unequal cutoffs. The two-block construction proved here is used for the general equal-cut result.

## The continuous comparison

Use independent positive site magnitudes with half-normal density \(f\) and distribution function \(F\). Express thresholds in raw difference units: the standardized sum of one positive and one negative site score is this signed difference divided by \(\sqrt2\). For a nonnegative difference cutoff \(d\), the two rooted literal intersection probabilities concern one shared magnitude greater than both others by \(d\), or less than both others by \(d\).

The shared-maximum case is at least as large as the shared-minimum case. To see this, sort the magnitudes as \(x,x+l,x+l+u\), where \(l,u\ge0\). On \(u>d\ge l\), interchange \(l,u\) to pair with the region having the lower gap large and the upper gap small. The endpoints stay fixed, and the original middle density \(f(x+l)\) is at least \(f(x+u)\). Regions where both gap tests agree cancel. This argument also applies to a decreasing lattice mass, using a bijection of sorted triples with the same permutation multiplicities, including ties.

The marginal upper probability and the shared-maximum upper intersection are respectively
\[
 p(d)=\int_0^\infty F(x)f(x+d)\,dx,\qquad
 r(d)=\int_0^\infty F(x)^2 f(x+d)\,dx.
\]
We need \(k(d)=r(d)/p(d)\le(1+p(d))/2\). The likelihood tilt of \(f(x+d)\) as \(d\) increases decreases in \(x\). After weighting by \(F(x)\) and normalizing, the distribution defining \(k(d)\) therefore decreases stochastically, so \(k\) is nonincreasing. The tail probability \(p\) is nonincreasing as well.

The [directed integer replay](sixteen-letter-all-root-mixed-equal-cuts.js) tests only the interval bounds needed to conclude the all-real statement. On \([d_i,d_{i+1}]\) with \(d_i=i/20\), it certifies \(k(d_i)<(1+p(d_{i+1}))/2\) with reserve greater than \(0.0066\), for \(0\le i<29\). At \(d=29/20\), it verifies \(k(d)<0.4974<1/2\) and \(p(d)>0.046\). Monotonicity then proves the assertion for the entire tail. For the enclosures, split \(x\in[0,5]\) into intervals of length \(1/1000\); use monotone endpoint bounds for \(F\) and compute the \(f(x+d)\) mass of each interval by outward CDF differences. Bound the omitted integrals by \(1-F(5+d)\). The normal CDF is evaluated by an alternating power series with a directed bound for the first omitted term on the stated compact domain. All tests are in integer fixed-point intervals; the displayed decimal bounds are rounded outward. Negative thresholds follow by complementing both events and reflecting the signed differences; equality of score marginals preserves the comparison.

## All thresholds on fine physical stages

For odd \(N\) let \(f_j\) be the decreasing log-concave mass of the \(j\)-th positive magnitude of the literal \(N\)-flip site score, \(j=0,\ldots,(N-1)/2\), and \(F_j=\sum_{i\le j}f_i\). Its step size is \(\Delta=2/\sqrt N\). For a positive raw difference cutoff \(m\Delta\), use the event “difference at least \(m\Delta\)” with integer \(m\ge1\). The exact formulas are
\[
 p_m=\sum_j F_j f_{j+m},\qquad r_m=\sum_j F_j^2 f_{j+m}.
\]
Log concavity makes \(f_{j+m_2}/f_{j+m_1}\) nonincreasing in \(j\) for \(m_2\ge m_1\) on their common support, with the appropriate zero extension at the upper end. Thus \(r_m/p_m\) is nonincreasing wherever \(p_m>0\). For \(m\le0\), complement and reflection take the test to the positive integer step \(1-m\); this includes atoms at equality exactly.

To pass to all moving finite cutoffs, let \(\varepsilon_N\) be the uniform distance from the finite magnitude CDF to \(F\). Conditional convergence to the continuous half-normal distribution implies \(\varepsilon_N\to0\). The representation \(p_N(d)=\mathbb E[F_N(B_N-d)]\) gives \(|p_N(d)-p(d)|\le2\varepsilon_N\); its squared-\(F_N\) version gives \(|r_N(d)-r(d)|\le3\varepsilon_N\). Indeed, replacing the CDF costs at most \(\varepsilon_N\) or \(2\varepsilon_N\), respectively, and replacing the argument distribution in a monotone test of range \([0,1]\) costs at most \(\varepsilon_N\).

If \(\varepsilon_N\le1/50000\) and \(\Delta\le.001\), the directed compact reserve proves the desired inequality at every threshold up to \(29/20\): the limit gap exceeds \(.0066\cdot.046\) and the perturbation is at most \(6\varepsilon_N\). At the first step at or above \(29/20\), the cutoff is at most \(29/20+.001\), so the density bound \(f<.8\) gives \(p>.045\) there. The bound \(k<.4974\) gives a limit gap between \(p/2\) and \(r\) of more than \(.0026\cdot.045\), against perturbation at most \(4\varepsilon_N\). Hence \(r_m/p_m<1/2\) there, and discrete monotonicity controls every later cutoff, including those escaping to infinity with \(N\).

The replay also checks finite stages by exact integer arithmetic: every odd \(N=39,\ldots,251\) passes the all-cut test, whereas the nontrivial odd stages below \(39\) fail some cut. This finite check is separate from the eventual all-threshold theorem and does not establish that the eventual cutoff is \(39\).

## Unequal mixed cutoffs still fail for these blocks

With a common positive site and negative leaves, take the raw difference cutoffs \(0\) and \(2\). The literal condition \(A-C>2\) forces \(A>2\), so the probability of \(A-B>0\) conditional on that event is at least \(1-\Pr(B\ge2)>.945\) for the half-normal magnitudes. If \(q=\Pr(A-C>2)\) and \(p=\Pr(A-B>0)\le1/2\), the auxiliary intersection is only \(q(1+p)/2\le.75q\). Thus the comparison reverses strictly at these unequal cutoffs. The same obstruction occurs on the \(N=39\) stage, which passes all equal cutoffs: its conditional magnitude tail at \(2\) is exactly \(14637774688/274877906944<.054\). This is a restriction on the rotating two-block construction, not on the designated triangle or on other edge couplings.

The all-threshold argument and its directed numerical certificate are due to the independent marked-index worker. Its paired construction worker checked the underlying ordering arguments and the exact directed and finite comparisons.
