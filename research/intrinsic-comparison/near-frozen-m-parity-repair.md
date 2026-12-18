# Near-original frozen numeric M does not fund a path or star repair

The [frozen-M ordinary budget](frozen-m-ordinary-payload-variance-budget.md) gives a finite bound on the ordinary \(E\)-variance compatible with the **original numerical CP267 covariance table**, after allowing packet retiming. Combining it with actual match roles and physical row counts excludes a path or star even when **ordinary nonzero payload AND active axis overlap are both allowed**, near the original weights:

* retain the signed-direction even packets, the true source/target incidence roles, matched old literal splits, and original \(p,K,M\) comparison values. In addition keep the **actual calibrated even site Gram \(G_0I\) and the original ordinary/rich aggregate gap allocations \(U,V\)**, as is automatic in the unmodulated selector-gap skeleton (including borrowed axes constant on their packets). Selector frequencies alone need not force these allocations if nonconstant borrowed axes alter adjacent gaps; that generalization is not asserted here;
* total site mass \(\mu=.0234\), ordinary mass \(s\in[.0190,.0192]\) and rich mass \(t=\mu-s\), with the original relative selector frequency within each arm;
* signed amplitudes have magnitude at least \(1/10\), and noncounterfeitable arms (no half-size active source amplitude at the corresponding sign) comprise at least \(s+t/2\) per site. This includes the explicit half-rich frozen-M spectrum at \(s=.0191\) if its packet amplitudes are kept in the same separation pattern;
* ordinary even insertions are centered, literal-bit-orthogonal, off active packets, and supported on less than \(1/64\) of rank; their amplitudes and ordinary residual compensators need not be small. Active residual overlap keeps the owning site coordinates and the old genuine literal split comparisons.

The small support assumption ensures the common mixed-source centering by the strict median; there is no assertion here for larger ordinary support. The result is a **cash-flow bound on the simultaneous repair**, not an impossibility of arbitrary far retimings or another packet template.

## Frozen numerical variance budget

The previous site-Gram argument gives \(E_i\) total Gram \(G_0I_4\), hence ordinary \(H_i\) Gram diagonal with variance \(V_i\). Exact retiming has \(V_i\le V_{\max}(s)\), with \(V_{\max}\) decreasing in \(s\) on this upper branch. At \(s=.0190\) the exact endpoint checker bounds \(V_{\max}<.0000335\); thus for any three-edge support \(G\),
\[
             \sum_{ij\in G}\|H_i+H_j\|^2
               =\sum_i \deg_G(i)V_i \ \le\ 6\cdot .0000335.
\]
Every old incidence site's transverse plane has residual trace budget \(R=(1/2)-(64/3)\mu=.0008\), after subtracting its owning magnitude-2 target stencils. This budget allows arbitrary redistribution of ordinary compensators.

## Boundary targets and routed sources

Restrict to the noncounterfeitable arms. Consider a boundary mover at a nonextreme target word, namely one with an opposite-sign tested neighbor; choose one such parity edge for that mover at that word. **Each of its two native target rows** needs a parity spectral counterpart. If its other tested incidence is not large, its signed amplitude cannot be counterfeited by an active source, or by the opposite-direction target of the same mover, or by the other mover's owning target; the counterpart must be ordinary. If its reverse incidence is large, the active counterpart, if any, is the opposite mover's true target. In such active/active matching, charge the original row's borrowed mover plane; in ordinary matching charge the copy's owner plane. In either case the copied sign/magnitude 2 and the true minority sign, together with the actual two spectator split-grade inequalities, force transverse cost at least \(2\) per row, as in the active role argument. Coefficients of an ordinary copy at the irrelevant axes are unrestricted except for these real flag-grade inequalities.

A given ordinary row and recipient plane can be charged at most once per tested edge incident to that recipient (a support perfect matching in the joint Walsh block). A charged active row is selected only at its packet's chosen boundary. Thus if \(B\) is total boundary **packet** mass, the two selected rows per packet give \(4B\le\sum_i\deg_G(i)R=.0048\), hence \(B\le .0012\). This estimate deliberately permits multiple uses of one ordinary row at different tested edges.

For an equal-sign edge in a nonextreme target word, use the native opposite-middle **source** comparison. True retained source counts match up to ordinary false sources; any deleted source that contributes to an imbalance either matches an active counterfeited-target role or costs a nonzero ordinary row. A deleted source with an active target counterpart charges at least \(2\) on the borrowed mover plane by the same matched minority argument. This cost can be used at most once per physical source row and recipient plane, since its actual moved site and borrowed site fix the parity edge. A false source or ordinary counterpart has raw \(H_i+H_j\) of magnitude at least \(2/10\), as it must match a true source grade at a retained signed amplitude; outside active packets the common-centering middle background vanishes. It is charged at most once per tested edge (retained-control and deleted-role counterparts are disjoint), so the total weighted ordinary source debt is bounded by the appropriate edge \(H\)-variance divided by \(.04\).

Route the packet counts to a boundary root within each monochromatic component, as in the previous source-count proof, but now price all source debts instead of transferring erased targets. Every nonextreme component has size at most three and at least one boundary, so its total mass is at most three times its boundary mass plus source debts weighted by descendant count at most two. The total weighted active source debt is at most \(4R=.0032\) (maximal route weight two cancels its factor-two trace price). The ordinary part is at most
\[
             \frac{2}{.04}\sum_{ij\in G}\|H_i+H_j\|^2
                         \le 300\cdot .0000335 .
\]
This deliberately counts boundary and source roles separately, so any shared budget is only overestimated. Therefore all nonextreme noncounterfeitable packet mass is at most
\[
          3(.0012)+.0032+300(.0000335)=.01685 .
\]
But there is at least \(4(s+t/2)\) of the noncounterfeitable arms, and the two extreme target words hold at most \(1/16\) of packet mass, forcing nonextreme mass at least \(2(s+\mu)-1/16\ge.0223\). Contradiction. The bound also applies to the star (its source trees are no deeper).

This gives a concrete exclusion for near-original retiming, not a proof against much larger retimings near the maximum ordinary-variance weight, tiny-amplitude alternative palettes, non-sparse ordinary payload or changes to the old literal grading. Reproduce the exact endpoint budget and arithmetic in `check_near_frozen_m_parity_repair.py` next to the previous budget checker.


## Shape-specific exact endpoint improvements

The same argument for a weight \(s\) on the decreasing branch of the variance budget uses source-route multiplicity \(w=2\) for the path or \(w=1\) for the star. Writing \(V_{\max}(s)\) for the certified maximum variance and \(a_{\min}>0\) for the minimum nonzero active source amplitude, its exclusion test is
\[
 3(.0012)+ 2w(.0008)+\frac{3w}{2a_{\min}^2}\,V_{\max}(s)
               < 2(s+\mu)-1/16 .
\]
The right side increases in \(s\) and the left side decreases on the calibrated upper branch. Hence the endpoint checker strengthens the sufficient interval start to \(.018885\) for the path and \(.01844\) for the star when \(a_{\min}\ge.1\), retaining every other hypothesis. At the specific exact-M resonance \(s=.0191\), the same checker permits \(a_{\min}\ge.058\) (path) or \(a_{\min}\ge.039\) (star). These are certified exclusion thresholds for this count argument, not sharp solvability boundaries.


### Sharper edge-specific path prices

Only the central edge of a four-vertex path can carry a two-descendant source debt: it occurs on the first step from the boundary root in a size-three majority tail. Each pendant source debt has weight at most one. For active-source charges, a row is charged at most once per borrowed recipient plane; use the maximal incident weight of each recipient (two at the two internal sites, one at the two leaves). This gives \(3\,\mathrm{trace}\), rather than \(4\,\mathrm{trace}\), for the aggregate active-source price. The ordinary-source variance price improves to \(2V_{\max}(s)/a_{\min}^2\), since the three edge weights sum to four. Consequently the path exclusion already holds from \(s=.018685\) for the .1 floor, and at \(s=.0191\) requires only the .046 floor. The interval companion certifies both refined endpoint inequalities; the star threshold is unaffected.

