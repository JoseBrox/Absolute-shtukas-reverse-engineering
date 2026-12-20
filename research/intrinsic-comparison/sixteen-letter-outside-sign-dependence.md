# Negative-edge scores cannot all stay fixed when an outside sign changes

This test uses the same physical edge \(ij\) in the all-negative word and in the two words where only \(i\), respectively only \(j\), is positive. If its actual first score \(U\) is the same in these three words and each one-edge pair has the exact native law, then some negative-edge second scores must change when a sign outside their edge changes. Under the conditions below the required change is unbounded in conditional mean on the left tail of \(U\). No independence of hidden site variables or coordinatewise formula for the scores is assumed.

## The exact tests used

Let \(i,j,k,l\) be four distinct sites. Denote the negative-edge second scores in the all-negative word by \(H^0_{ab}\), and those in the sole-positive words by \(H^i_{ab}\) or \(H^j_{ab}\). Write \(M^i,M^j\) for the mixed second scores on \(ij\) in the two sole-positive words. Use the literal variance-one normalization of the underlying site Gaussians and divide each two-site sum by \(\sqrt2\).

- In the all-negative word retain the two opposite products \((H^0_{ij},H^0_{kl})\) and \((H^0_{jk},H^0_{il})\), the literal one-edge laws, and upper-intersection domination on their four crossings. Equivalently for this argument, assume the four covariance lower bounds \(v/2\), where \(v=1-2/\pi\) is the half-normal variance.
- In the sole-positive words retain the native margins and the literal upper-intersection lower bounds at **equal thresholds** for the selected pairs \((M^i,H^i_{jk})\) and \((M^j,H^j_{il})\).
- On the edge \(ij\) use the same actual \(U\) and the [native one-edge laws](sixteen-letter-four-cell-native-complete.md) for all three sign types. In the word with \(i\) positive require \(U\) independent of \(H^i_{kl}\), as follows from the original marked product on opposite edges.

The first input forces
\[
  H^0_{jk}+H^0_{il}=H^0_{ij}+H^0_{kl}
\]
almost surely. Indeed the four literal adjacent covariances are \(v/2\), since the shared negative site has coefficient \(-1/\sqrt2\) in both scores. Upper-intersection comparison implies the covariance bounds by integrating clipped scores and passing in \(L^2\). Opposite products make each sum have variance \(2v\), and their covariance is at least \(2v\). The sums have equal means, so their difference vanishes.

The two equal-threshold comparisons force \(M^i\ge H^i_{jk}\) and \(M^j\ge H^j_{il}\) almost surely. For example, in the literal first pair the shared negative contribution cancels, leaving the sum of two nonnegative magnitudes. Its upper intersection at threshold \(t\) therefore equals \(\Pr(H^i_{jk}>t)\), which is already the largest possible value. Thus the comparison implies \(\Pr(H^i_{jk}>t,\ M^i\le t)=0\) for each rational \(t\), and hence the stated support order. No mixed–mixed comparison or unequal thresholds in these pairs is needed.

## Why changing outside signs matters

Put \(Q_* = M^i+M^j-H^0_{ij}\), and measure the three changes by
\[
 \Delta_1=H^i_{jk}-H^0_{jk},\qquad
 \Delta_2=H^j_{il}-H^0_{il},\qquad
 \Delta_3=H^0_{kl}-H^i_{kl}.
\]
The support orders and matching identity imply \(Q_*\ge H^i_{kl}+\Delta_1+\Delta_2+\Delta_3\). If none of these three negative-edge scores changes, independence gives \(\mathbb E[Q_*\mid U]\ge -\sqrt2\,\mathbb E\zeta\), where \(\zeta\) is standard half-normal.

But in the unsplit native law, \(Y\mid U=u\) is \(N(\rho u,1-\rho^2)\). The positive cell is supported on \(Y\ge0\), and the three nonquarter cells have the same normalized first-score law. Each therefore has conditional mass at least \(1/6\) for \(u\le0\). The mean in each such cell differs from \(\rho u\) by at most \(3\): the absolute signed first residual of any cell is bounded by the unsplit one-sided Gaussian first moment, and the conditional mass is at least \(1/6\). It follows that \(\mathbb E[Q_*\mid U=u]\le \rho u+9\). As \(\rho>1/2\), this is less than \(-3\) on the interval \((-25,-24)\), which has positive native first-score mass. In contrast \(-\sqrt2\,\mathbb E\zeta>-\sqrt2\). This contradicts keeping all three negative-edge scores unchanged.

More generally the same arguments give
\[
 \mathbb E\!\left[\lvert\Delta_1\rvert+\lvert\Delta_2\rvert+\lvert\Delta_3\rvert\mid U=u\right]
 \ \ge\ -\sqrt2\,\mathbb E\zeta-\rho u-9 .
\]
If the marked disjoint product is supplied in the all-negative word instead, take the expectation against $H^0_{kl}$ directly; then the same bound only uses the first two changes. Thus a bounded adjustment, or one with a bounded conditional first absolute moment on the left tail, does not work. The original rooted maps do not by themselves imply that the negative-edge scores stay unchanged across these outside-sign changes. A genuine change of scores consistent with those maps, or a construction with different first-score values across the three words, is not excluded.

The unchanged-score obstruction also passes to weak limits of finite joint score laws under the stated products, comparisons and actual identifications, or identifications with errors tending to zero in probability. Tightness follows from single-score tightness, and the rectangle comparisons pass at the continuous limiting marginals. The proof does not take limits of hidden register spaces or finite-stage moments.
