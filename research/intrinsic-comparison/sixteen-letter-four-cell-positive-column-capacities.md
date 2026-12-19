# An exact column-capacity test for the positive mixed comparison

The [native ordered allocation](sixteen-letter-four-cell-native-nonpositive-comparisons.md) proves the negative-cell comparison and the mixed comparison at all nonpositive second-score cuts. To seek the remaining comparisons, keep the exact first-score marginal of the positive mixed part and its exact second-score columns. Rearranging only its central density leaves both full first-score marginals and all previously established negative comparisons unchanged.

A sufficient condition for the remaining positive quadrant inequalities is that at almost every **positive** second score the full mixed column dominate the **full mixed first-score marginal** in upper stochastic order. This condition is stronger than the required integrated cut comparisons. We show that each native column admits this condition individually and identify the exact additional inequalities needed to fit the prescribed first-score rows. Those additional inequalities are not proved here.

## The finite capacity condition

Write \(\mu\) for the normalized full mixed first-score marginal and \(q(y)=2\overline\Phi(y)\) for its original conditional column mass at \(y>0\). Let \(L(y)\) and \(H(y)\) be the fixed low and high first-score tail contributions to that column, and \(d(y)=q(y)-L(y)-H(y)\) the central residual. For increasing central bins \(I_i\) with upper endpoints \(t_i\), set \(p_i(y)=\Pr(X\in I_i\mid Y=y)\). The column constraints are \(0\leq m_i\leq p_i\), \(\sum m_i=d\), and
\[
  \sum_{i\le k}m_i\le b_k(y)=q(y)\mu((-\infty,t_k])-L(y)
\]
for the interior endpoints. Put \(b_0=0\), \(b_n=d\) and truncate values above \(d\) at \(d\). For any subset \(S\) of bin indices define
\[
 r_y(S)=\min_{0\le k\le n}\left(b_k(y)+\sum_{\substack{i\in S\\i>k}}p_i(y)\right).
\]
This is a nondecreasing submodular rank function. For submodularity, take minimizing indices \(k\leq l\) for two sets and use \(l\) for their union and \(k\) for their intersection. Compare the capacity terms below \(k\), between \(k\) and \(l\), and above \(l\). The displayed constraints are exactly the base of \(r_y\) when \(r_y(\{1,\ldots,n\})=d(y)\): one direction uses every prefix cap and the remaining individual caps, and the other follows by choosing \(k=0\) for a singleton and the relevant \(k\) for a prefix.

Let \(\mu_i^+\) be the prescribed positive mixed central mass on \(I_i\) from the exact existing allocation. There is a feasible selection on this partition **if and only if**
\[
  \sum_{i\in S}\mu_i^+\ \le\ \int_0^\infty r_y(S)\phi(y)\,dy
  \qquad\text{for every }S.
\]
To see sufficiency, order any linear objective on the row masses and apply the finite greedy formula for a submodular base in that order. The same order gives measurable maximizing vertices in every column and their integrals give the corresponding vertex of the integrated base. Finite convex combinations realize that whole base. Necessity follows by integration. This is not a reduction to testing only prefixes in the physical first-score order: for example, two unit columns with capacities \((3/4,0,3/4)\) and \((0,1,0)\), and common first two prefix caps \((3/4,1)\), admit each column. The row target \((0.6,0.8,0.6)\) passes every singleton and prefix inequality but violates the aggregate inequality for \(\{1,3\}\).

If these inequalities hold along nested refining partitions, fill in each bin proportionally to its native conditional density. The resulting measures have the exact column marginals and each partition's bin masses, and are dominated by the fixed Gaussian. A weak limit preserves the exact marginals and native capacity. Test the desired cut inequalities against arbitrary intervals of positive second scores on the dense set of partition boundaries. Atomless Gaussian boundaries allow passage to the limit, and then to every first-score cut. This proves the claimed sufficient domination condition, not its converse for the integrated quadrant problem.

## The native columns satisfy their individual capacities

The fixed low-tail positive column at \(X=-u\), \(u\geq5\), has density relative to \(q(y)\) at most \(\phi_\tau(u)\): on the forced support \(y\leq u^{-2}\) the ratio \((1-\alpha)\phi_\tau(u+\rho y)/q(y)\) decreases from that value. The full mixed marginal density there is at least \((4/3)B(-u)\phi(u)>\phi_\tau(u)\), where \(B(u)=\overline\Phi((\rho/\tau)u)\). On the high tail the positive column ratio is the weighted combination of \(\phi_\tau(u-\rho y)/q(y)\) and \(4K(u)\phi(u)/Z(u)\) from the [exact tail formulas](sixteen-letter-four-cell-explicit-tail-seams.md). The first term is at least \(\phi_\tau(u)>4B(u)\phi(u)\) wherever its weight is nonzero, and the second exceeds \(4B(u)\phi(u)\) by the tail bounds. The full mixed marginal density is at most \(4B(u)\phi(u)\) there. Thus the fixed tails meet the comparisons at every exterior cut.

For a central cut \(t\), the native upper capacity \(\Pr(t<X<5\mid Y=y)/q(y)\) increases on \(y>0\). Its logarithmic derivative is at least \(h(y)-(\rho/\tau)^2 y>0\), where \(h=\phi/\overline\Phi\): the conditional mean of \(X\) truncated to \((t,5)\) is nonnegative, by first tilting the symmetric interval and then truncating it further on the left. It remains to compare at \(y=0\):
\[
 \int_t^5\phi_\tau(u)\,du\ \geq\ \mu((t,5)).
\]
Write \(A_+(u)\) for the positive mixed probability in the native \(X=u\) row. The full normalized density is \((4/3)(B+A_+)\phi\), with \(0\leq A_+\leq\min(1-B,2B)\). These inequalities give lower bounds for \(\mu((-\infty,t])-\Phi(t/\tau)\). Let \(u_0\) satisfy \(B(u_0)=1/3\). On the successive ranges use
\[
 \begin{aligned}
 L_1(t)&=\tfrac43\int_{-\infty}^{t}B\phi-\Phi(t/\tau), && t\leq-0.2,\\
 L_2(t)&=1-\tfrac43\left(\Phi(u_0)-\Phi(t)+3\int_{u_0}^\infty B\phi\right)-\Phi(t/\tau), && -0.2\le t\le u_0,\\
 L_3(t)&=1-4\int_t^\infty B\phi-\Phi(t/\tau), && t\ge u_0 .
 \end{aligned}
\]
As functions of \(\Phi(t/\tau)\), the first on \([-5,-0.2]\) and the third on \([u_0,1]\) are concave by their decreasing density ratios; the middle bound is increasing since \(4/3>1/\tau\). The [directed scalar replay](sixteen-letter-four-cell-positive-column-capacities.py) verifies all relevant endpoints, the lower gap \(3.78\cdot10^{-7}\) through \(t=1\), and the omitted upper Gaussian mass \(\overline\Phi(5/\tau)<10^{-9}\). For \(1\le t\le5\), the decreasing ratio \(4B\phi/\phi_\tau\) is at most \(0.886534\), so direct integration proves the same capacity bound. This establishes every individual prefix capacity and hence \(r_y(\{1,\ldots,n\})=d(y)\).

The verified individual columns, the exact existing negative comparisons, and the preceding equivalence still leave the integrated subset inequalities as a separate task. No full positive mixed comparison follows without that task or another sufficient argument.
