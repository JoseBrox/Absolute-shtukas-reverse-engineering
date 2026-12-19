# Exact allocations on the second-score edges of the central interval

Fix the [analytic first-score tails](sixteen-letter-four-cell-explicit-tail-seams.md) outside \([-5,5]\) in the native standardized Gaussian pair. In the relaxed positive-quarter comparison, all unknown second-score allocations may be confined to \([-18,6]\), with a prescribed minority allocation in a very small neighborhood of zero. The resulting extreme \(H,M\) quadrant inequalities are exact. Here \(H\) is the double-negative cell, \(M\) is the union of the two mixed cells with equal splitting, and \(Q\) is the positive quarter. No auxiliary quadrant inequality is required in \(Q\).

## The exact edge assignments

Write \(a=4.999\), \(\delta=10^{-14}\), and \(q_S(y)\phi(y)\) for the prescribed full column density in class \(S\). Residual means the difference after the two fixed first-score tails have been removed from that column.

* At \(y\geq6\), place the residual \(M\) density uniformly in \(x\) on \([a,5]\).
* At \(y\leq-18\), place the residual \(M\) density uniformly in \(x\) on \([-5,-1]\).
* At \(-\delta\leq y<0\), place the residual \(H\) density uniformly on \([a,5]\). At \(0<y\leq\delta\), make the same assignment for the residual \(Q\) density.

On each of these columns take the complement inside the actual native central density in the other permitted class. This prescribes actual pointwise column densities, not independent joint approximations. On the positive mixed corridor the log ratio of this allocation to native capacity is bounded by
\[
 9+12.5-y^2+\frac{(y-0.636a)^2}{2(0.770)^2}.
\]
It is less than \(-7\) at \(6\) and decreasing. On the negative mixed corridor replace \(y\) by \(|y|\), \(0.636a\) by \(0.636\), and the prefactor bound \(9\) by \(0\); the bound is less than \(-50\) at \(-18\) and decreasing. In the central neighborhood of zero the required minority density is at most \(320\delta=3.2\cdot10^{-12}\), whereas the native joint density there exceeds \(1.44\cdot10^{-10}\).

The remaining weighted row budgets are nonempty pointwise. Before these assignments the required mixed weight at \(x\) is \(2B(x)\phi(x)\), where \(B(x)=\overline\Phi((\rho/\tau)x)\), with weights \(3\) for \(y<0\) and \(1\) for \(y>0\). This mass is greater than \(4\cdot10^{-11}\) throughout \([-5,5]\), and the spare weighted capacity in the native row is \(\phi(x)\). The positive mixed prescription removes at most \(1000\overline\Phi(6)^2<2\cdot10^{-15}\) from the required mass and less than \(0.001\phi(x)\) from full capacity. The negative prescription has conditional standardized cutoff above 19, and the strip near zero removes less than \(2\cdot10^{-14}\) of weighted capacity. The remaining aggregate row and column amounts agree by subtraction. This does not yet establish a feasible allocation on the remaining box.

## Quadrant inequalities on the edges

In any completion the weighted row relation gives \(H(x)\leq\min(B(x),1/3)\) and \(M(x)=2H(x)\) for the respective conditional row probabilities. Consequently the full upper tail in \(X\) for either class is at most \(4\int_x^\infty B(u)\phi(u)\,du\); for \(M\) the full lower tail is at most \((4/3)\Phi(x)\).

* At \(y\geq6\), the high first-score patch contributes the constant fraction \(4\int_5^\infty K(u)\phi(u)/Z(u)\,du\) of each mixed column, where \(Z\) is its normalizer. This is greater than \(4(1.516)\int_5^\infty B\phi\), while \(\int_a^5 B\phi<0.1\int_5^\infty B\phi\). Thus at any central cut \(x\geq a\) the patch alone dominates the full \(M\) upper tail; for \(x<a\) the entire allocated column is above the cut.
* At \(y\leq-18\), the low first-score patch contributes at least \(2\eta/3>0.32\) of each mixed column. For \(x\leq-1\) this exceeds the full \(M\) lower-tail bound; for \(x>-1\) the whole column is below the cut.
* For \(H\) at \(y\leq-18\), the low patch accounts for at least \(q_H(y)-\Pr(X>-5\mid Y=y)\) of the native conditional column. The exceptional normal tail has standardized cutoff above 8. The low-patch fraction therefore exceeds \(1-\exp(-32)>1-10^{-13}\). The full \(H\) upper probability at \(5\) exceeds \(3\cdot10^{-13}\), as seen by integrating the native density over \([5,5.1]\times[-0.06,-0.04]\), where the high-\(H\) fraction is one. This proves the \(H\) lower-tail comparison at every central first-score cut.
* At \(-\delta\leq y<0\) the high-\(H\) fraction is at least \(\frac{2.5}{2\phi(0)\,0.772}\phi((5.1+\delta)/0.770)\), by integrating the high patch on \([5,5.1]\). This exceeds \(4B(a)\overline\Phi(a)\), giving upper dominance at \(x\geq a\). At \(x<a\) only the low patch can contribute below the cut. Its column fraction is less than \(0.25\overline\Phi(5)\), while the full \(H\) lower-tail fraction at \(-5\) is greater than \(1.32\overline\Phi(5)\).

Integrating the relevant pointwise dominance over the extreme \(Y\) thresholds gives the stated quadrant inequalities. The already verified first-score tail inequalities still hold.

## Mixed cuts near zero and the first-score joins

For the unnormalized mixed gap, changing \(y\) to zero changes the gap by at most \(0.4|y|\). At the high join its lower bound at zero is \(0.258(1.772)\int_5^\infty B\phi\), by the upper-sign fraction of the high mixed patch. At the low join it is at least \(0.49(0.66)\overline\Phi(5)\), by the lower-sign fraction of the low mixed patch. Changing the first-score cut within \(0.001\) of its join changes the gap by at most \(0.001(2B(a))\phi(a)\) at the high end and \(0.001(2/3)\phi(a)\) at the low end. The [exact outward checker](sixteen-letter-four-cell-central-second-score-edges.js) proves that each first-score change bound plus \(0.4\delta\) is below its corresponding strict gap. Mixed cuts near zero are therefore certified near both joins, without using a putative central solution.

The remaining task is a native compact allocation with the exact residual signed marginals and the quadrant inequalities inside the remaining cut ranges, including the mixed cuts near zero away from the first-score joins. A numerical grid solution does not suffice.
