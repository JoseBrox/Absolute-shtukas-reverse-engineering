# The adjacent quarter–mixed three-cut comparison holds at every threshold

On the original two-positive sign word, use the actual quarter edge \(12\) and mixed edge \(13\) of the [adjacent comparison](sixteen-letter-adjacent-quarter-mixed-joint-cuts.md). The joint upper comparison for the two first scores and the **quarter** second score holds for every threshold:
\[
 U_Q>t,\qquad U_M>s,\qquad D_Q>d.
\]
The two first scores and the physical quarter cutoff are the actual flags of the [conditional reverse-rank construction](sixteen-letter-full-native-quarter-conditional-comparison.md). The theorem also holds with the same carried relabelings. It does not assert the additional mixed second cutoff in the central region, or the corresponding other three-cut test that keeps only that mixed second score.

## Why the weighted comparison works

Let \(F\) be the literal quarter second-score distribution, \(b=F(d)\), \(g_t(x)=\Pr(U_Q>t\mid S=x)\) in the private panel, and \(r_s(x)=\Pr(U_M>s\mid S=x)\). The difference from the literal comparison is
\[
 \int r_s(x)\left[1_{x>d}g_t(x)-(g_t(x)-b)_+\right]\,dF(x).
\]
The previously proved single-mixed-first-score test implies that \(r_s\,dF/\int r_s\,dF\) stochastically dominates \(dF\); if the denominator is zero the comparison is trivial. Thus an increasing lower bound on the signed integrand can be integrated first against the unweighted law, without assuming that \(r_s\) is increasing. In particular the monotonicity needed here is a property of the tilted distribution, not of its density.

The [analytic exterior proof](native-quarter-certificate/weighted-D-exteriors.md) covers \(d\le .01\) and \(d\ge5\); the previously proved first-score exteriors already cover all three cuts. In the compact rectangle the [directed replay](native-quarter-certificate/weighted-D-compact-suffix-replay.py) forms a pointwise lower envelope on the whole score bins, then replaces it by the minimum over each bin and all bins to its right. This produces an increasing lower bound. It certifies 28,471 of the 28,490 parameter rectangles, including the 5,797 where the complementary offending term is identically zero. The [analytic repair](native-quarter-certificate/weighted-D-compact-analytic-repair.md) places all 19 remaining rectangles in \(t\in[-.5,0]\), \(d\ge4\), where a separate estimate proves the sign. Thus the exceptions are failures of one lower bound, not counterexamples or gaps in the result. The two boundary proofs are checked by the [MPFR exterior replay](native-quarter-certificate/weighted-D-exteriors-check.py) and the [rational strip check](native-quarter-certificate/weighted-D-compact-analytic-repair-check.js). To run the compact replay, pass the earlier [compact certificate](native-quarter-certificate/compact.md) and [ratio data](native-quarter-certificate/ratio-data.md) as its arguments.

## Exact finite named comparisons

Fix finitely many displayed first-score thresholds. For a nontrivial comparison, mixing a small product quarter row with the same margins gives a strict reserve: the weighted difference is concave in \(g_t\), and for the constant product row \(p\) it is at least
\[
  \left(\int r_s\,dF\right)\big[(1-b)p-(p-b)_+\big]>0 .
\]
The mixing also brackets each nontrivial \(g_t\) away from zero and one. Approximate the rows on a common rational finite grid while retaining the exact mixed one-edge inequalities and the original rational conditional percentile ties. On a closed interior range of \(b\), the strict reserve survives sufficiently fine approximation. The convergence in the second cutoff is uniform: the literal positive part is Lipschitz in the rows and \(F\), and the auxiliary upper-step probabilities converge uniformly by the atomless limiting second-score law. At the two extreme ranges of \(b\), the brackets on \(g_t\) give exact saturation or absence of an adverse term, using the finite mixed single-score comparison for the same grid. Let the product mixing tend to zero along refinements. This gives exact comparisons for the named first cuts, not an unrestricted new marked integral model.
