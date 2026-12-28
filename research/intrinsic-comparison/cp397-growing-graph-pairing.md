# CP397: a growing native graph pencil has local gain, but fixed caps do not determine it

A fixed native graph can coalesce with another one at a finite prime without producing the normalized local gain used in the prime-sum proof. On one actual CP397 held fibre we can build a **growing** graph pencil with any prescribed gain in \([0,1]\). All these pencils have exactly the same eventual original marked caps at every fixed depth. The comparison lives in the source's arity-two filtration ultrapower; it is not the source's centered adjacent-period construction from one uniform variable.

## One actual held fibre

Use the cyclic order \((c,a,b,d)=(Y_{01},Y_{12},Y_{23},Y_{30})\), the actual expanded and strict fifth holds, and \(\kappa=X_0\), \(\rho=4c-2a+b-d=7\kappa\). The [fixed original witness][sign] supplies a common zero-hold raw vector \(U\) with aggregate \(X=(1,-2,4,-8)\), hence \(Y=(0,0,0,-7)\). Let \(V\) be the actual common zero-hold lift of \(X=(0,1,-2,4)\) given by
\[
 V=\mathrm{src}_{1320}-2\mathrm{src}_{2031}
    +4\mathrm{src}_{3210}-17(z_1-z_2)+204w_*,
\]
where \(z_1,z_2\) are the [literal free ports][divisor] and \(w_*\) is the same strict unit-contrast vector there. All ties are the old copies. The pins are zero, the expanded free contrast is \(289=17(c+4d)\), and \(204w_*\) exactly cancels the strict fifth. Thus \(Y(V)=(1,0,0,4)\), \(\kappa(V)=\rho(V)=0\), with no change to the original source or holds.

For integers \(q_k,m_k\to\infty\), put \(t_k=2^{q_k}7^{m_k}\). The actual branch \(U+t_kV\) stays at fixed short \(A=(a,b)=(0,0)\), fixed holds, and fixed \((\kappa,\rho)=(1,7)\). Its two other readings are \((t_k,-7+4t_k)\). For every fixed depth at 2 or 7, all its original raw coefficients and named readings eventually agree with \(U\); in particular the old \(d=-7\) is nonzero modulo \(49\) in both branches for \(m_k\ge2\). The [replay][checker] constructs the two actual source vectors, verifies the holds, and checks representative depths. This is a relative pencil based on one original ray, not a simultaneous retention of both distinct historical \(d\) marks.

## Exact factor-scale pairing

Over \(\mathbf Q\) take the arity-two graph subspace spanned by \((1,d)\) for each displayed slope, with first coordinate the literal \(\kappa\) slot. In one fixed source model at 7, compare the indicators of the constant graph \(d=-7\) and the graph \(d=-7+4t_k\). Each has norm squared one in the source's normalization \(\dim W=1\). Their generic lines are distinct, so the indicators are orthogonal. Their reductions coincide. The source [filtration cone][cone] allows bounded sequences in the appropriate ultrapower; here we do not take a Cauchy limit of distinct graphs in the generic metric.

At a fixed \(k\) an integral unimodular shear makes the two slopes \(0\) and \(\delta=4t_k\). The order at 7 is \(m_k\). The length of the horizontal intersection as the local lattice moves a nonnegative integer distance \(h\) along the other line is exactly \(\min(h,m_k)\). Indeed the parameter is in \(B_{-h}\) and its second coordinate must lie in \(B_0\), so the exact scalar preimage rule gives \(B_{-\min(h,m_k)}\). Equivalently, using the source's [finite Rees pairing][rees-pair] before its outer scale, at an integer cut with ball depth \(c\) the baseline is the pair of clamped depths \((\bar c,\bar c)\), and the moved box is \((\overline{c-h},\bar c)\). The graph parameter in the latter has depth \(\max(\overline{c-h},\bar c-m_k,0)\). For \(h\le c\le n\) its contribution compared to baseline is \(\min(h,m_k)/n\); the at-most-order-\(h\) boundary has terms bounded by \(h/n\). Let \(n\) tend to infinity at the fixed pair and \(h\) first. This gives the exact stated length, not an exchange of the inner and outer limits.

In the actual [factorial-scale pairing][pair] put \(h_k=k!\). For any \(0\le\gamma\le1\) choose \(m_k\to\infty\) with \(m_k/h_k\to\gamma\) (use \(m_k=k\) if \(\gamma=0\)), and choose \(q_k\to\infty\) with \(q_k/h_k\to0\). The two directional pairings agree by the same shear calculation and each is
\[
 \beta=\lim_k \frac{\min(h_k,m_k)}{h_k}=\gamma .
\]
Thus the same eventual diagrams at **all fixed** depths allow every possible normalized gain in this interval. Retaining fixed caps does not determine the depth growth at the scale at which the source pairing is measured. Conversely, if one insists that the two slopes keep the **distinct** original residues \(-7\) and \(0\) modulo \(49\), their difference always has order \(1\), and no such two-line pencil gives positive normalized gain.

There is also a real price to growth. A nonzero integer difference of order \(m\) at 7 has absolute size at least \(7^m\). Against the fixed slope \(-7\), the old integer graph equation's row house mass therefore has logarithm at least \(\log(7^m-6)\), for \(m\ge1\). In the displayed pencil this logarithm divided by \(h_k\) tends to \(\gamma\log7\). The actual raw Frobenius height \(\log\|U+t_kV\|_{\mathrm F}\), separately, has the same asymptotic rate by \(V\ne0\) and \(q_k=o(h_k)\); the raw real vectors themselves are unbounded. The lower bound is for this fixed integer-slope comparison and does not price all conceivable real/Gaussian replacements.

## Why this is not yet a centered digit pair

For two distinct generic graph lines in an equal-dimension plane, subtracting the constant mean from either indicator leaves jumps \(a,-a\) with \(a>0\). Two such indicators have generic product \(-2ab\) times the dimension unit, rather than zero. If the underlying line is the same the sign is positive, not zero. Consequently no nonzero centered orthogonal pair can arise by independently rescaling or subtracting constants from the two line indicators. Even a direct sum of independently centered sectors with generically distinct lines in every paired sector has nonpositive cross and is orthogonal only if the two signals have no shared active sector, whereupon the graph gain vanishes too. This is a restriction on these particular ansätze.

A third, common spectator does allow the **numerical** constraints, so a no-go based only on mean and generic Gram would be too strong. In a three-unit model put the same jumps
\[
 a=\tfrac12(1-1/\sqrt3),\quad b=-\tfrac12(1+1/\sqrt3),\quad
 c=1/\sqrt3
\]
on the graph line, planar quotient, and spectator. Both means vanish, the generic cross is \(2ab+c^2=0\), the common squared norm is one, and the same three jumps coincide after reduction. For flags with these jumps the [Rees degree calculation][rees-degree] gives, after subtracting the constant plane displacement, the extra term
\[
 (a-b)\min(a-b,\lim m_k/h_k).
\]
Indeed at finite scale \(h\) the relative length at the graph jump is \(hb+\min(h(a-b),m)\), the whole-plane degree is \(h(a+b)\), and the spectator contributes \(hc\); integer jump rounding costs \(O(1)\). Pairing those lengths with the second flag's jumps gives the generic cross and the displayed extra term. Here \(a-b=1\), so this realizes the same numerical gain through saturation.

This still fails the **source's** one-variable centering test if its named spectator is held static by every local permutation. The positive spectator indicator then depends on a constant independent of the proposed uniform \(V\). But the constructed flag pairs with it by \(c>0\), contrary to the source's [nonpositive independent pairing rule][independent] for a centered point depending on \(V\). More broadly, a pure constant-coefficient graph construction from the full standard module $W^r$ using only linear kernels, images, joins, and meets is invariant under every local permutation, since the source symmetries act componentwise and commute with these operations. This remains true of sequences with varying scalar coefficients. Any equivariant embedding of such a pure graph point into the arity-one cone makes it depend on a constant. If that invariant point were centered, applying the independent pairing rule to it twice (constant variables are independent) would make its squared norm nonpositive. Thus a nonzero centered one-variable realization needs actual variable-dependent proper subspaces or a nontrivial action, not merely more static graphs. The result does not exclude such an enlargement.

There is a separate **second-period** obstruction for just replacing the full module by a flag depending on the first digit alone. Take \(V=U_0+pU_1\) uniform on two independent \(p\)-sites. Equivariant arithmetic graph operations, taking the cone sum, and reduction all preserve invariance under the local permutations that fix \(U_0\). The actual union of the two periods must reduce to the information point of \((U_0,U_1)\) by the [full-period residue rule][period]. Swapping \(U_1\) with a fresh independent \(p\)-site fixes \(U_0\) but moves this information point a squared distance \(2\log p\), by the ordinary disjoint-block rule. So a graph pencil whose only variable dependence is \(U_0\) cannot pass that held-out union test even if it matches each period's first residue. The argument uses the known union rule as a test, not as a derived prime-sum theorem.

No common centered digit construction, single \(V\) supplying its periods, Frobenius shift of the period parameter, or extension-field Witt action is inferred from this graph calculation.

[sign]: cp397-site-local-simultaneous-sign-control.md
[divisor]: cp397-literal-image-divisor-correction.md
[cone]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/Defs.lean#L126-L139
[pair]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L279-L292
[rees-pair]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/Pairing.lean#L43-L56
[checker]: ../../computations/support/cp397-growing-graph-pairing.js
[rees-degree]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/Pairing.lean#L124-L145
[independent]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/EntropyCone.lean
[period]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L364-L382
