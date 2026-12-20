# The full native quarter law with the complete second-score comparison

The positive quarter \(Q\) now retains the entire prescribed native joint law of its two scores, not just its two exteriors or a fraction of its center. This holds in the [complete second-score construction](sixteen-letter-full-second-score-panels-with-quarter-exteriors.md), with the conditional reverse rank used in the [partial central comparison](sixteen-letter-half-native-quarter-center.md). The construction keeps the literal joint distribution of the second scores on all sixteen sign words, both rooted transports and fine spectator cuts on disjoint edges. It does not impose the old unconditional opposite ordering of the quarter scores.

## The one-edge condition

Keep the private second score \(Y'\) from the exact panel and the physical quarter score \(Y\), independently distributed with the same cumulative distribution \(F(y)=(2\Phi(y)-1)^2\) for \(y\ge0\). Given \(Y'\), draw the first score by applying the conditional native quantile for \(U\mid Y'\) to the reversed percentile of the physical \(Y\). At atoms use the actual uniform rank within the atom interval. This gives exactly the target pair \(U,Y'\).

Write \(g_t(y)=\Pr(U>t\mid Y'=y)\), \(h_t=1-g_t\), \(b=F(d)\), and \(s=1-b\). The actual count with the physical cut \(Y>d\) is \(\int(g_t-b)_+\,dF\), since the conditional ordering is opposite within each column. The target count is \(\int_{y>d}g_t\,dF\). Their difference can be written in either form:
\[
\begin{aligned}
 &\int_{y>d}\min(g_t,b)\,dF-\int_{y\le d}(g_t-b)_+\,dF,\\
 &\int_{y\le d}\min(h_t,s)\,dF-\int_{y>d}(h_t-s)_+\,dF.
\end{aligned}
\]
The two forms are equal by complementarity. The original upper comparison on one edge therefore follows if either lower enclosure is nonnegative.

## Cover of all cuts

The [small second cuts](native-quarter-certificate/small-second-cut.md), [large second cuts](native-quarter-certificate/large-second-cut.md), [low first cuts](native-quarter-certificate/low-first-cut.md), and the unchanged [high exterior construction](sixteen-letter-half-native-quarter-center.md) handle the exterior regimes \(d\le .01\), \(d\ge 5\), \(t\le-.5\), and \(t\ge5\). On the remaining closed rectangle, the [directed certificate](native-quarter-certificate/compact.md) covers 110 first-cut intervals and 259 second-cut intervals. It uses monotonic bounds on the full rectangles, not values only at the vertices. Both integral forms are enclosed, so choosing the stronger lower bound on each rectangle is valid. In 5,797 rectangles the offending part of the second form is exactly zero; this does not assert equality of the two comparison counts. All other rectangles have strictly positive certified margin. The [independent analytic audit](native-quarter-certificate/analytic-audit.md) checks the continuous bounds and their boundary overlap.

The [ratio input](native-quarter-certificate/ratio-data.md) records 2,580 rational interval enclosures; its [generator and derivation](native-quarter-certificate/ratio-proof.md) explain their meaning. For replay, use the Python block in the compact proof with that data file. The [IEEE-754 guard](native-quarter-certificate/ieee-guard.py) checks the rounding mode and gradual underflow and verifies every square-root bracket by rational squares. The [independent MPFR replay](native-quarter-certificate/mpfr-audit.py) checks the smallest positive-margin rectangle, the tightest structural-zero rectangle and the upper tail bound using separate interval primitives. See the [directed audit](native-quarter-certificate/directed-audit.md) for precise execution assumptions.

## Exact finite realization and limits

In a finite stage, keep exact physical second-score masses. Coarsening \(Y'\) within a bin replaces \(g_t\) by its conditional average. At the bin cuts this lowers the positive-part count by convexity and preserves the target count. Mixing an arbitrarily small product table with the same margins supplies strict slack at nontrivial cuts, so the coarse masses can be made rational with the prescribed physical marginal. Then fill the fine \(Y'\) atoms proportionally within each bin. Between bin edges the positive-part count is convex in \(b\) and the target count affine, so the inequality holds at every physical finite cut. Reversed-rank intersections on these finite intervals are exact rational lengths; clearing denominators gives the finite marked realization. As the partitions refine, the product perturbation tends to zero, and the full undamped native law is recovered.

Both rooted transports carry the actual fine score and the matching private coordinate on the active positive branch, so they carry the conditional lookup itself. Opposite marked products and genuinely disjoint fine spectators are preserved by the same independence that gives the exact literal second-score vector.

The result gives one-edge comparisons and the full adjacent **second-score** laws. It does not establish joint comparisons of both scores at adjacent edges, restore the discarded native parts on the other sign types, or prove the full non-bit marked integral comparison.

The [adjacent joint-cut comparison](sixteen-letter-adjacent-quarter-mixed-joint-cuts.md) proves all four upper thresholds on the two native quarter first-score exteriors. The central joint problem is not a consequence of the individual comparisons.
