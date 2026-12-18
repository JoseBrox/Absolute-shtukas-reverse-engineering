# Which affine native grade gaps can carry an escaped prime?

This is a quantitative refinement invariant for exact, no-carry crossed frame diagrams without full site symmetry. It separates robust grade intervals from the fragile intervals used by the actual rank-sixteen nonsymmetric counterexample. A further finite criterion uses actual coordinate word maps and can rescue convergence with less than transitive site symmetry.

## 1. Sharp geometric compression budget

Work in the exact crossed native grade chamber, so each word residual is an integer affine function \(R(b)=a+\sum_i t_i b_i\), \(b\in\{0,1\}^4\), \(0\le R<N\). At a literal inherited refinement \(N\mapsto mN\) let \(R'=mR+\epsilon\). Inheritance gives \(0\le\epsilon(b)\le m-1\), and exact crossed tensors imply \(\epsilon(b)=e+\sum_i u_i b_i\). Equivalently its oscillation satisfies
\[
                               \sum_i |u_i|\le m-1                     \tag{1}
\]
and its minimum is nonnegative, maximum at most \(m-1\). This follows by choosing the bit word maximizing each slope term and the opposite word minimizing it. It applies directly to a composite refinement, not a repeatedly weakened bound.

Suppose a site subgroup is imposed, with orbits \(O_j\) of size \(n_j\). Write \(c_j(b)=\#\{i\in O_j:b_i=1\}\), and \(u_j\) for the common slope on orbit \(j\). For any pair with old positive gap \(\Delta=R(b)-R(c)\) put
\[
      q(b,c)=\max_j \frac{|c_j(b)-c_j(c)|}{n_j}\in[0,1].
\]
The dual norm inequality from (1) gives
\[
  \frac{R'(b)-R'(c)}{mN}
  \ \ge\ \frac{\Delta-(1-1/m)q(b,c)}{N}
  \ \ge\ \left(1-\frac{q(b,c)}{\Delta}\right)\frac{\Delta}{N}.          \tag{2}
\]
The old strict order is retained because \(\Delta\ge1\) and \(q\le1\). This lower factor is asymptotically sharp at the level of graded word tensors: pick an orbit attaining the maximum, take multipliers \(m\equiv1\bmod n_j\) and put all the offset \((m-1)/n_j\) on the bit value in that orbit which shrinks the gap. This adds at most \(m-1\) to any word, and is realized by literal site residuals with no fine carry if the starting tensor is no-carry. Actual auxiliary maps may constrain this motion further; arbitrary marked arrows are not asserted to stay integral under a geometric sharpness move. The rank-five all-edge example verifies a genuinely marked extremal unit gap with \(q=1\).

## 2. Robust state prices are uniformly tight when the total is bounded

At a fixed \(p\), an active internal grade state is a nonempty proper subset \(S\) of expanded word axes. All words in \(S\) have larger residual than those outside, with width \(g=\min_{b\in S,c\notin S}(R(b)-R(c))>0\). Its exact apparent weight is \(g/N\). Literal inheritance preserves the strict inequalities, and the same state in the refined diagram has width the minimum of the corresponding fine gaps. Both the marked lattices and their actual charges there are identical, since this is literally the same subset of word axes enlarged by \(p^{-1}\), with the same generic coefficient maps. Coincident old thresholds may split, creating new states; no previous positive-width state is removed.

Call a state **fragile** at an old stage only if it has a nearest pair across its boundary with \(\Delta=1\) and \(q=1\). This is a unit gap across a fully switched site orbit. All other internal states are **robust**. For a robust state, pairs of distance \(\Delta\ge2\) retain at least half the normalized gap and \(\Delta=1\) pairs retain at least \(1/n_{\max}\) by (2). Therefore its future state width is at least \(c g/N\), with \(c=\min(1/2,1/n_{\max})>0\), uniformly over all future stages. For states with \(g>1\), one may simply use factor \(1-1/g\). At a fixed prime there are finitely many possible literal diagrams, determined by the subsets \(S\); the initial and final uniform-scaling states are neutral away from finite ordinary support. These observations apply to the simultaneous relative, primitive and raw charges of any fixed collection of marked lattices/maps in the chamber.

If the total weighted price of a fixed control is uniformly bounded, all contributions from states that are robust at the relevant stages form a uniformly all-prime-tight part of the price. Indeed choose for each of finitely many pairs \((p,S)\) a past stage approaching its largest robust price, and compare all to a common later stage. Distinct states still contribute separately; the total upper bound controls the sum of those suprema by its \(1/c\) multiple. Hence the supremum contributions have summable prime tails. Thus escape can only come from charges in fragile states. This refers to actual grade intervals, not a partition of the abstract Smith group into independently movable summands. In the actual two-orbit escape, the selected pair of source and target words differs by a full orbit switch and gap one, so the criterion is sharp.

## 3. A finite additional criterion from actual coordinate word links

Suppose in addition the diagram requires specified genuine coordinate arrows between copies of the labeled word ambient, or specified maps on coordinate axes. Their generic matrix coefficients are fixed rational numbers, so outside finite support all nonzero coefficients are \(p\)-units. For an arrow coefficient from \(c\) to \(b\), integrality at every graded lattice is then equivalent to \(R(b)\ge R(c)\): otherwise there is a level where the source axis is expanded and the target axis is not. Necessity follows by testing the single source axis, so no sum cancellation is presumed. If an arrow joins an old tie, every permitted affine refinement satisfies
\[
                              u\cdot(b-c)\ge0.                         \tag{3}
\]
A reversible word link gives equality. One can optimize the possible decrease of each gap over this closed bounded polytope:
\[
      \|u\|_1\le1,\quad\text{orbit equalities},\quad
      \text{the inequalities (3) for the old ties}.
\]
It is a finite rational linear program, e.g. by splitting the positive and negative parts of each coordinate. It bounds every inherited composite refinement by dividing its actual \(u\) by \(m-1\). If the maximal possible decrease is strictly below one at all admitted unit gaps for which charge can occur, persistence and tightness follow exactly as in §2. There are finitely many word and old tie patterns for fixed arrows and symmetry, so strict improvement at each relevant pattern supplies one common positive constant. For actual site tensors and only the stated coordinate-arrow constraints, the polytope is **sharp**. Given a rational feasible \(u\), choose \(m\) with \(m-1\) clearing its denominators. In the refinement add \((m-1)\max(u_i,0)\) to the scaled bit-one residual at site \(i\), and \((m-1)\max(-u_i,0)\) to the scaled bit-zero residual. Every whole word, pair and bit offset is a nonnegative integer at most \(m-1\), and all actual inherited tensors agree. The offset slope is exactly \((m-1)u\), up to a common intercept. Old strict arrow inequalities stay strict by (1), and old ties satisfy (3), so all displayed coordinate arrows remain actual. In particular a unit gap has an arbitrarily vanishing normalized width along an inherited local tower if and only if a feasible vector attains decrease one. For the forward construction the gap stays **exactly one** at every refinement, and the same direction can be repeated because the coordinate-arrow tie set only shrinks. For the converse use strict uniform persistence from the LP when its maximum is strictly less than one; the rational maximum is attained on this finite rational polytope. This exact feasibility assertion is not made for arbitrary saturated non-coordinate subobjects.

For example, consider the two \(2+2\) site orbits with slopes \(t_A=-1,t_B=1\). Require a genuine reversible coordinate link changing one \(A\)-bit and one \(B\)-bit from \(0\) to \(1\), and its site orbit. These are old equal-residue axes. Their actual inherited arrows force \(u_A+u_B=0\) at every composite refinement. The budget reads \(2|u_A|+2|u_B|\le1\), so \(|u_A|\le1/4\). For any pair of old gap \(\Delta\), the slope change magnitude is at most \(\Delta/4\), since the count differences have \(d_B-d_A=\Delta\). Thus every grade gap persists by at least \(3/4\), even without site transitivity. More generally, if tied reversible coordinate differences, including the imposed permutation equalities, pin the slope to a line \(\mathbf R t\), then the maximal relative shrink is at most \(1/\|t\|_1\); any \(\|t\|_1\ge2\) gives uniform persistence. This is a new sufficient restriction on the actual maps, not a property asserted for the original six-edge control that furnished the counterexample.

**Checks.** The [exact checker](../../computations/affine_native_gap_rigidity.py) enumerates admissible affine offset vectors, verifying the sharp geometric bound, and exactly checks the constrained \(2+2\) cone against all word-pair gaps. The proofs use the actual native grade constraints rather than numerical asymptotics.

[Exact checker](../../computations/affine_native_gap_rigidity.py).
