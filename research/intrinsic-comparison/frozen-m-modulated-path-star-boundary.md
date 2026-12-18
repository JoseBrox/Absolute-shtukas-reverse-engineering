# Near-original frozen numeric 207 still blocks path and star with nonconstant gaps

The [exact modulated 207 construction](frozen-m-modulated-gap-retiming.md) shows that the original numerical \(M\), other covariance entries, and all old literal rank tests do **not** freeze the actual even-site Gram or the original gap allocations. Nevertheless the [sharp modulated payload budget](frozen-m-modulated-payload-optimum.md) suffices to restore the earlier source-role exclusion **without** assuming that they are fixed.

## Scope and conclusion

Keep the original numerical 207 comparisons, literal bit cuts and both actual split-grade constraints, rank pivots, and real packet source/target incidence roles, with constant total site packet mass \(\mu=.0234\) and original selector/minority proportions within each amplitude cohort. Each site's ordinary weight \(s_i\) is allowed to differ. Borrowed axes can vary across the active source/targets. Allow the same ordinary off-packet payloads and active overlaps in the [previous source-role theorem](near-frozen-m-parity-repair.md). In particular keep its sparsity bound (the ordinary nonzero even support has mass below \(1/64\)), its hypothesis that at least \(s_i+t_i/2\) packet mass per site is noncounterfeitable at the corresponding signed amplitudes, and the same support-perfect-matching and mixed-source conditions. These hypotheses ensure the original genuine parity source/target charges; an arbitrary algebraic replacement of a parity cut is not being tested.

With amplitude magnitude at least \(.1\), the count still excludes a path whenever all \(s_i\ge.018880\), and a star whenever all \(s_i\ge.018861\). At the nearby fixed-M retiming \(s_i=.0191\), amplitude floors \(.066\) and \(.0645\), respectively, suffice. The numerical interval is not stronger than the more restrictive unmodulated-only theorem; what is stronger is that we no longer require a diagonal total even Gram, a fixed ordinary/rich aggregate gap budget, or commuting fixed borrowed axes.

The moment and loss identities used here permit both physical packet directions: on a reverse packet, both the raw score and moved literal bit sign reverse, so the common reference gap is now high-minus-source rather than source-minus-low. Use the reverse elementary pivot from that high target to the source as in the earlier signed-direction model. The relative loss product and the literal split-preservation condition are the same in this order; the borrowed difference merely changes its signed coefficient \(u^\epsilon\). The raw even projection still subtracts \(16q_i^2\) since the sign of the physical bit reverses along with the packet score. The packet amplitudes entering the budget are their positive magnitudes, with the old uniform selector/minority distribution required separately in each signed amplitude cohort.

## A uniform sharp-tangent bound from a single endpoint

Let \(s_\ell\) be a lower bound for all ordinary masses. In the optimal budget proof fix the candidate \(z\) at \(s_\ell\) and compute the scalar reference gaps \(A_z,B_z\), as there. For arbitrary retimed mass \(s_i\), the concave tangent for the square-root expression is joint in mass and squared gap; equivalently
\[
 \sqrt{s_i U_i}\le(A_z s_i+U_i/A_z)/2,\qquad
 \sqrt{t_i V_i}\le(B_z t_i+V_i/B_z)/2.
\]
Relative to the prior fixed-mass dual this adds just
\((A_z-B_z)(s_i-s_\ell)/2\) to the bound on \((3-8\mu)(q_i-q_z)\). At the named endpoints \(A_z<B_z\) exactly, so the new term is nonpositive and can be dropped. Thus that endpoint's stationary tangent gives
\[
                T:=\sum_i\|H_i\|^2\le 4h(s_\ell,z)
\]
for the full interval and even heterogeneous masses. The checker verifies \(h<.00005350\) at the path endpoint, \(h<.00005596\) at the star endpoint, and \(h<.000023929\) at \(.0191\).

## The weighted source energy does not need diagonal ordinary Gram

Let \(h_i=\|H_i\|^2\) and \(c_{ij}=\langle H_i,H_j\rangle\) for distinct sites. Disjoint old numeric comparisons force \(c_{ij}=-c_{k\ell}\) for complementary pairs, as in the incidence proof. This uses the actual decomposition of the site scores, not an independence assumption about \(H\).

For a path \(1-2-3-4\), only its central source debt can have route multiplicity two. With path weights \(1,2,1\) the ordinary source score energy is
\[
 \mathcal E_{\rm path}=T+2(h_2+h_3)+4c_{23}
   \ \le\ T+2(h_2+h_3)+2(h_1+h_4)=3T.
\]
Here \(c_{14}=-c_{23}\) and \(2|c_{14}|\le h_1+h_4\) by positivity. For a star all route weights are one. Average the positive semidefinite \(H\)-Gram over permutations of the leaves; the energy and trace are unchanged and the complementary constraints persist. With hub variance \(a\), a leaf variance \(b\), a hub/leaf covariance \(x\), all leaf/leaf covariances must be \(-x\). Positivity in the hub and common leaf direction gives \(3x^2\le a(b-2x)\), or \((a+3x)^2\le aT\). The star energy is \(3a+3b+6x\le T+2\sqrt{aT}\le3T\). Both constants are sharp as pure Gram bounds: put all variance on one internal path vertex or the star hub.

## Source count and exact margins

The genuine boundary and routed source charges of the earlier theorem only use the owning stencil, actual opposite split bounds, actual source/target roles and raw ordinary source mismatch. Thus their boundary term \(3(.0012)\) and active-source terms \(3R=.0024\) for the path or \(2R=.0016\) for the star do not depend on assuming fixed \(G,U,V\). Every charged ordinary source of amplitude magnitude at least \(a_{\min}\) consumes squared score at least \((2a_{\min})^2\) in its edge \(H_i+H_j\). With the proved weighted energy bound the total routed ordinary charge is at most \(3h(s_\ell,z)/a_{\min}^2\). The extremal physical target capacity forces nonextreme noncounterfeitable packet mass at least \(2(s_\ell+\mu)-1/16\). Hence the sufficient strict exclusion test is now
\[
 3(.0012)+
 \begin{cases}.0024 & \mathrm{path},\\.0016 & \mathrm{star}\end{cases}
       +\frac{3h(s_\ell,z)}{a_{\min}^2}
       < 2(s_\ell+\mu)-1/16 .
\]
The two \(.1\)-floor endpoints above have certified positive excesses \(10^{-5},3.4\cdot10^{-5}\), respectively. This proof retains all geometric role and sparsity restrictions of the source theorem; it does not exclude larger retimings, different selector/amplitude designs, stronger ordinary payload localization, or mechanisms outside the fixed owning target stencil.

Run `python scattering-check/check_modulated_path_star_retiming.py` next to the modulated-budget checker for the interval stationary points, dual coefficient tests and exact endpoint margins.
