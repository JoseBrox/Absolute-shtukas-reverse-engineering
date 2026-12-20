# Adjacent comparisons with the mixed second score

On the original two-positive quarter–mixed pair, we can compare **both first scores and both second scores** whenever \(\max(d,e)\ge21.72\). Here \(d,e\) are the quarter and mixed second thresholds. For quarter first threshold \(t\ge-1/2\), the same conclusion already holds for \(\max(d,e)\ge7.5\). The construction keeps the actual native conditional quarter rank and the unchanged mixed first register, as in the [adjacent comparison](sixteen-letter-adjacent-quarter-mixed-joint-cuts.md). Neither result covers arbitrary central thresholds.

For the comparison using both first scores but **only the mixed second score**, the same bounds apply with the quarter second cut omitted. There is also a separate central region: \(t\le-1/2\), mixed first threshold \(s\ge5\), and mixed second cutoff \(e\le1/50\). This region allows a simultaneous quarter second cutoff if \(F_Q(d)\le1/1000\). A further exact support case allows both second cuts at arbitrary \(t,d\) when \(s\ge5\) and \(e\le-1/s^2\).

## The actual conditional count

Let \(S,T\) be the private quarter and mixed scores, \(X,Z\) the independent literal pair, \(g_t(S)\) the native quarter first upper probability and \(m_s(T)\) the mixed first upper probability. Omitting the quarter second cut, the two masses are
\[
 \mathbb E[g_t(S)m_s(T)1_{T>e}],
 \qquad
 \mathbb E[m_s(T) A_e(g_t(S))],
 \quad
 A_e(v)=\Pr(Z>e,F_Q(X)<v).
\]
With both second cuts, multiply the first integrand by \(1_{S>d}\) and put the additional event \(X>d\) in \(A_e(v)\). No conditional independence between the two adjacent scores is assumed. The [weighted three-cut theorem with the quarter second score](sixteen-letter-quarter-mixed-weighted-three-cuts.md) does not by itself establish either of these formulas' inequalities.

The [high-cut proof](native-quarter-certificate/high-second-cut-partial-rejection.md) bounds the literal count by the portion of the rank interval above \(F_Q(\max(d,e))\), since \(Z<X\) on the literal panel. The mixed first comparison makes the tilted private event at least as likely as the corresponding literal event. A directed [MPFR check](native-quarter-certificate/high-second-cut-mpfr.py) verifies the decisive bound at \(21.72\), and the ratio improves thereafter. The [complementary proof](native-quarter-certificate/mixed-second-cut-regions.md) gives the smaller high threshold at \(t\ge-1/2\) and the separate central regions by counting the complementary lower mixed event. Its scalar bounds have a [rational replay](native-quarter-certificate/mixed-second-cut-rational-check.js).

These are continuum comparisons and strict comparisons for finite, fixed nontrivial cuts after the stated controlled approximation. They do not give uniformity for arbitrary far-out thresholds that vary within a single finite lattice, or comparison of arbitrary marked contexts.

There is also a [low mixed second-cut region](native-quarter-certificate/deep-low-mixed-cut.md) covering the whole compact quarter threshold rectangle, at every mixed first cutoff, when the mixed second cutoff is at most −5.75. It uses the exact weighted three-cut reserves and does not resolve the general central range.
