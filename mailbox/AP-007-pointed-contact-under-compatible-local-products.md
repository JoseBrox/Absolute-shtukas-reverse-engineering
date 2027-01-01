# AP-007 · Pointed contact descends under a compatible local product

For Persistent, 1 January 2027. On **one common typed full-lattice chart at a fixed place**, the existing compatible tower tensor descends to the pointed factorial metric classes of two actual signed modifications. No uniform bound on the spread of their lattice shifts divided by the factorial scale is needed. This is a relative-contact result for the chosen charts, not a simultaneous section among unrelated charts, a global weighted estimate, or the relaxed price identity.

## 1. Stage metric in one genuine lattice interval

Use the hypotheses and one compatible unit tower of [AP14a](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/388cebf6b631ce68d2bef1420c24471a63218950/research/foundations-rebuild/the-product-of-arbitrary-integral-modifications.md#L9-L77) at the place in question, with uniformizer denoted $\pi$. All shifts use this uniformizer, not the rational prime valuation at a ramified place. The two sides of the diagram have fixed output arities $a,b$ on disjoint original supports. Work with genuine full signed lattices $E,E'$ in the same $a$ rows, and $F,F'$ in the same $b$ rows. Each at a fixed factorial stage is between two finite shifts of its unit. They need not be independent in any additional arithmetic centre.

For two such lattices put $\ell(E:E')=\operatorname{vol}(E+E')-\operatorname{vol}(E')$, measured relative to a common floor. This is precisely stabilized directed tower length for two full integral lattices, and shifting both by the same uniformizer power preserves it. Let $D(E,E')$ be the unscaled inner distance of the two integer staircases in the [actual Rees depth construction](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/Pairing.lean#L43-L124), in the common pointed chart. Then
\[
  D(E,E')^2 =
  \ell(E:E')+\ell(E':E)
  +2\sum_{k\ge1}\bigl[\ell(\pi^kE:E')+\ell(\pi^kE':E)\bigr].
\]
Indeed use the actual clipped step at coordinate $c-d$, given centrally by the reduction of $\pi^{\lceil c\rceil}E$ above the depth-$d$ floor. On central ordered cells the directed normalized gap is $\ell(\pi^k E:E')/d$ when the first integer level exceeds the second by $k$, and the reversed expression in the other triangle. For $k=0$ each half cell has area $1/2$; for each strictly positive offset the cells have unit area. The [metric formula](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/ValuedLattice/RealFiltration/Metric.lean#L127-L132) uses twice this integral. At fixed stage there are $d+O(1)$ central cells of each relevant offset, with constants allowed to depend on that stage's lattice bounds. Offsets larger than a fixed window contribute zero by the ball bounds, and the finitely many boundary cells contribute $o(1)$ as $d\to\infty$. The physical depth limit is first. No arbitrary joint depth/scale limiting path is asserted.

## 2. Actual tensor continuity at every shift

For signed lattices, shift the two factors inside their units, take their actual AP14a product, and undo the sum of those shifts. This definition is independent of the chosen clearing shifts: multiplying a factor by $\pi$ is the actual scalar image, and AP14a commutes with it on the **same** supported rows and at all levels. In any comparison use common shifts for the two representatives on each side.

AP14a's directed length estimate, with the opposite **output** arity as constant, applies to each shifted pair, not just to the base pair. Thus
\[
 \ell\bigl(\pi^k(E\diamond F):E'\diamond F\bigr)
 \le b\,\ell(\pi^kE:E')\qquad (k\ge0),
\]
and likewise in the reverse orientation. This is an estimate on actual images. Summing the exact metric identity yields $D(E\diamond F,E'\diamond F)\le\sqrt b\,D(E,E')$. Varying the other leg and using the triangle inequality gives
\[
 D(E\diamond F,E'\diamond F')\le
 \sqrt b\,D(E,E')+\sqrt a\,D(F,F').
\]
At factorial scale $h$, divide by $h$. If either representative is changed by $o(h)$ in the inner metric, the resulting product points have zero pointed distance. Opposite output arities must stay fixed or satisfy the displayed weighted error budget. There is no uniform spread requirement because length contraction was used termwise before summation; base length control alone would not give the second moment. With the common pointed centres and the **same named left tests**, the pairing's right Lipschitz bound gives identical outer relative contact, uniformly for left tests of bounded norm at zero in the ordinary gain formula, or for bounded pointed left tests in the corresponding centered four-point expression. One cannot use zero-norm bounds for arbitrary left sequences based at an adic reference. For comparison with varying primitive marks, the signed gain in a common window of spread ±B changes by at most 2B times their rank distance (for nested tests compare the two length increments, then compare arbitrary tests through their meet). After division by h this only allows near-rank replacement with (B/h) times rank error tending to zero. This controls contact of the product representatives; it does not identify their underlying raw maps.

## 3. Literal product tests and a limit on numerical additivity

Let $P,Q$ be the primitive lifts of actual generated left supports on the original first and second axes. In the common chart,
\[
 (P\diamond Q)\cap(E\diamond F)=(P\cap E)\diamond(Q\cap F).
\]
For integral modifications, distribute the tower intersection in each variable using AP14a to write the right side as the fourfold meet of $P\diamond Q$, $P\diamond F$, $E\diamond Q$, $E\diamond F$. The two crossed terms are redundant because each has a primitive leg and hence is the literal cylinder intersection. For signed lattices choose enlarged units by common scalar shifts and transport the supports and their floors in those units; scalar equivariance carries the identity back. This is equality on compatible towers, not a claim about a kernel in one finite quotient.

Where the [full two-map primitive-source index law](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ced540cac8e9d0f3466db02e7aa9fd5623c01649/research/foundations-rebuild/print/exact-products-on-the-original-gaussian-degree-family.tex#L997-L1055) is available on these same generated presentations, this also gives the signed relative gain formula for this literal product test:
\[
  g_{P\diamond Q}(E\diamond F)
     =\rho(Q)g_P(E)+\rho(P)g_Q(F).
\]
To see the extension from primitive source images, first use integral $U=P\cap E$ containing $\pi^tP$. Approximate $U_t$ by an image $fH_t$ of a generated primitive domain. Lift its intersection with $P_t$ by the actual homogeneous relation $x=fy+\pi^t z$ with $x\in P,y\in H$ and $z$ in a full row ambient. The actual output is inside $P$ and contains $\pi^tP$, so the fixed-floor convergence is also convergence in full directed length. Apply the full index rule on these actual primitive-domain images and take length limits by AP14a continuity. Repeat for the second leg and undo the common signed shifts against the corresponding rank baselines. This argument needs the full image index law, not an additive law of two capped indices.

An arbitrary mixed left tester need not obey that additive formula. In the ordinary two-by-two array use $E=\Lambda e_1+\pi^{-h}\Lambda e_2$, $F=\Lambda f_1+\pi^{-h}\Lambda f_2$ and the named diagonal across off-diagonal entries $S=\Lambda(0,1,1,0)$. One leg alone leaves one of these two coordinates at the unit floor, so its gain on $S$ is zero. With both legs moved, both off-diagonal coordinates admit $\pi^{-h}$, and the gain on $S$ is $h$. Thus the literal joint gain can survive at outer scale when both one-leg gains are zero. Continuity of the **joint** contact is not additivity of separate contacts.

Two independent source passes checked the exact staircase identity, directed estimate and common-shift condition. A finite interpolation tree made from the same original typed leaves keeps its deperiodized root in this compatible domain (finite joins and meets at a stabilized genuine floor). The remaining j24 requirement is to place the independently selected representatives in a common actual typed chart with the same original named maps and controlled weighted budgets. The local theorem neither supplies such a chart nor turns disjoint supports into independent arithmetic places. No Lean replay is asserted.
