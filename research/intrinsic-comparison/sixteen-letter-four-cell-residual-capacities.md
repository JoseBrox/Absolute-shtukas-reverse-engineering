# Exact capacities for a central allocation

The [native four-cell comparison](sixteen-letter-four-cell-feasibility.md) requires an allocation of central Gaussian masses compatible with the [exact extreme tails](sixteen-letter-four-cell-native-tails.md). Here are two exact tests for the remaining construction: the possible bin masses when the second-score marginal is imposed at every point, and the reserve supplied by the already verified grid. Neither test constructs the central allocation with all the required inequalities.

## Possible bin masses for a prescribed residual column

For a fixed interval \(J\) in the second score, let \(P_i(y)\) be the available density from the \(i\)-th first-score bin and \(d(y)\) the prescribed mixed density remaining after the tails. Assume \(P_i,d\geq0\), that all the functions are integrable, and \(d\leq\sum_iP_i\) almost everywhere. We want measurable functions \(0\leq m_i\leq P_i\) with \(\sum_i m_i=d\). Define
\[
 R(A)=\int_J \min\!\left(d(y),\sum_{i\in A}P_i(y)\right)dy
\]
for each subset \(A\) of bin indices. The possible vectors \(z_i=\int_Jm_i(y)\,dy\) are exactly those with \(z_i\geq0\), \(\sum_i z_i=R(\mathrm{all})\) and \(\sum_{i\in A}z_i\leq R(A)\) for every \(A\).

The inequalities follow by integration. Conversely, order the indices by any given real linear objective, from largest coefficient to smallest, and allocate the density in that order at each \(y\). Each allocation is the minimum of the remaining density and the current capacity. The integral masses of every prefix equal its bound \(R(A)\). After subtracting the smallest objective coefficient, which changes the objective by a fixed constant, the objective is a nonnegative linear combination of prefix masses. Thus the allocation maximizes it over the displayed inequalities. This holds for every linear objective. The convex hull of these finitely many ordered allocations therefore equals the stated set. In particular any feasible mass vector in these capacities has a realization by a convex combination of explicit pointwise allocations. This also applies if it is more convenient to allocate the complementary density \(P_i-m_i\) near the interface \(Y=0\).

One can use separate intervals on either side of zero and impose the prescribed weighted first-score rows on the resulting bin masses. This supplies exact pointwise second-score columns and exact aggregate first-score rows; the [central repair](sixteen-letter-four-cell-central-completion-test.md) still requires capacity and cut reserves for those same functions.

## The cut inequalities at the two joins

In a fixed sign cell \(S\), write \(G(x,y)\) for the conditional lower/lower quadrant gap. Split \(X\) at \(l\) and \(h\) into the left tail, the central part \(C\), and the right tail. For \(l\leq x\leq h\), put \(r=\Pr(X\leq x\mid S,C)\) and let \(G_C(x,y)\) be the conditional quadrant gap inside \(C\), relative to its own two marginals. With \(p_C=\Pr(C\mid S)>0\) the exact identity is
\[
 G(x,y)=(1-r)G(l,y)+rG(h,y)+p_CG_C(x,y).
\]
Indeed the full joint mass below \(x,y\) is the left-tail contribution plus its central contribution; the difference \(G(h,y)-G(l,y)\) is \(p_C\) times the difference between the central and full conditional second-score marginal at \(y\). The identity follows by subtracting the product of the full marginals. In particular nonnegative join gaps and central quadrant order relative to the **residual** marginals suffice. More generally the two join gaps provide an explicit allowance for a central deficit.

## Strict reserves at the existing grid cuts

In this paragraph use unnormalized ambient masses. If a positive submeasure of mass \(\delta\) is removed from a cell measure \(\nu\), with positive residual total, its absolute quadrant gap changes by at most \(4\delta\). Indeed for the product term \(ab/m\), the three partial derivatives in \(a=\nu(A)\), \(b=\nu(B)\), \(m=\nu(\mathrm{all})\) have absolute value at most one along the linear removal path because \(a,b\leq m\); each coordinate changes by at most \(\delta\). The joint mass changes by at most one further \(\delta\).

The [verified sixteen-bin table](sixteen-letter-four-cell-finer-bin-certificates.md) has strict nontrivial gap and capacity bounds exceeding \(6\cdot10^{-6}\), using the [corrected interval verifier](../../computations/four-cell-native-bins/sixteen.js): the maximum native mass error is less than $1.4\cdot10^{-8}$, and the loss of a cut gap is at most 64 times that error. If verified tails lie inside the first and last first-score bins and have combined native mass below \(1.5\cdot10^{-6}\), subtract their actual aggregated native and mixed masses in those bins. The residual capacities stay nonnegative, the exact aggregate weighted rows and residual column masses follow by subtraction, and the central table has strict quadrant order at the same nontrivial cuts relative to its residual marginals. The [explicit native joins at −5 and 5](sixteen-letter-four-cell-explicit-tail-seams.md) satisfy the condition: the total tail mass is below $6\cdot10^{-7}$, so the resulting strict central gaps are greater than $3.6\cdot10^{-6}$.

A table satisfying these aggregated cuts need not realize the native joint density or the pointwise weighted rows and columns. The unresolved step is an allocation satisfying those constraints with enough reserve between the grid cuts.
