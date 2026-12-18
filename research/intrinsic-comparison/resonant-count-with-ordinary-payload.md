# Physical target counts sharply bound a joint ordinary/active parity repair

For the three-name **path** or **star** in the [exact half-rich resonance atlas](resonant-half-rich-path-overlap.md), now allow both arbitrary ordinary nonzero-\(E\) payload and active incidence overlap. A literal four-word-sector transport argument gives
\[
 \begin{array}{ll}
 2\epsilon_{\rm active}+3\epsilon_{\rm ordinary}\ \ge\ 227/10000
       &\text{(path)},\\[2pt]
 2\epsilon_{\rm active}+\tfrac92\epsilon_{\rm ordinary}\ \ge\ 227/10000
       &\text{(star)}.
 \end{array}
\]
Here \(\epsilon_{\rm active}\) counts each contaminated packet once at source weight, and \(\epsilon_{\rm ordinary}\) is the union mass of ordinary nonzero raw even payload. Thus a pure ordinary repair requires at least \(227/30000\) for the path or \(227/45000\) for the star. Pure active repair needs at least \(227/20000\) for either. These are **necessary** masses, not sufficiency. For the original nonresonant CP267 palette, replace \(227/10000\) on the right by \(311/10000\), as both original arms are noncounterfeitable. This strengthens prior small-perturbation phase bounds at these fixed amplitude palettes; unlike them it uses the exact signed raw amplitude labels at packet targets.

## Scope and observable rows

Maintain the old literal comparisons, old incidence Gram, disjoint upward/reverse packets with original owning incidence \(0\) at source and \(\pm2\) at targets, and literal split/own-joint grading needed for the previous raw parity reduction. Active overlaps may add incidences in other axes, but neither erase an owning target value nor add even payload to an elementary packet. Ordinary insertion is arbitrary in magnitude, centered and orthogonal to the literal bit scores; those rows may have any compensating incidence values. Amplitude signs still track direction as in the actual half-rich signed atlas. A sharper per-row argument below only uses exact role counts, not a phase-variance estimate or a common-fill reserve budget.

For each required parity \(ij\), the actual own singleton equalities force the usual two-level graph, raw diagonal grade intertwining by the upper-own-joint projection, and Walsh extraction of \((E_i+E_j,D_{ij},D_{ji})\). Independence with complementary literal bits gives these identities in each fixed complementary word slab, regardless of lower spectators. After removing rows with either incidence magnitude at least two, each mixed half retains rank at least \(1/8\) by its old Gram. Only at most \(3/64\) native sources and \(\epsilon_{\rm ordinary}\) ordinary rows can then have nonzero raw \(E_i+E_j\). If \(\epsilon_{\rm ordinary}<1/64\), the matched strict median is the common background projection and forces \(q_i=q_j\), along the connected support. Larger ordinary mass already satisfies the claimed bounds.

Keep only the two **noncounterfeitable** amplitude arms \(a,b\) of the half-rich palette. Neither \(a\) nor \(b\) is twice another active amplitude (recall the three magnitudes \(a,2a,b\) with \(2a<b<4a\)). Thus an active source cannot counterfeit either true target in these bins. A source may be deleted from the true-source class by active borrowed incidence; an ordinary row can insert a false source or target. Distinct signed amplitudes are exact grades, not intervals.

## Local mass debts

For mover \(i\), word \(w\), and one of the retained arms, let \(x_i(w)\) be its active packet mass and \(c_i(w)\) the contaminated part. Let a **boundary** site be one with an opposite-sign tested neighbor at that word. Fix a tested edge \(ij\).

* On a **mixed** word, a clean mover-\(i\) target keeps \((|D_{ij}|,|D_{ji}|)=(2,0)\), and grade \(-a_r\) where \(a_r\) has sign equal to the direction. At the swapped word, its same-owner genuine target has the opposite amplitude sign. Neither any genuine target of \(j\) nor a native source can counterfeit this clean target type (the original owning axis remains, and the arm is not a doubling). Thus its packet mass must be met by ordinary false pure-owner rows in the swapped word, at half their physical rank. Write \(d_b\) for this pure debt at a chosen boundary site \(b\). Then \(x_b\le c_b+d_b\).
* A true mover-\(i\) target in that mixed word ceases to be pure only if the other incidence magnitude reaches two or more. Record these erased true rows at half rank. At the swapped word actual old counterpart must be a true mover-\(j\) target at the same signed arm (requiring both incidences magnitude two), or a false ordinary double-type row. An oversized borrowed magnitude can only have the latter counterpart, which is covered by the same budget. Thus the erased mass at the boundary is at most \(c_j(w')\) plus the false-double debt \(d_{\rm dbl}\) on \(w'\). In particular
\[
                         x_b(w)\le c_j(w')+d_b+d_{\rm dbl}.
\]
* On an **equal-sign** word \(w\) the native source comparison at the corresponding paired mixed words requires equality of retained source population plus ordinary false-source rows. For the directed edge \(u\to v\) between two such sites, one gets
\[
                         x_u(w)\le x_v(w)+c_u(w)+s_{u\to v}.
\]
Here \(s_{u\to v}\) is the mass of ordinary false-source rows on the actual source word \(w^v\) of the parent \(v\), in the corresponding raw grade bin \(2a_r\). True source deletion contributes at most \(c_u\); the opposite false-source term can only help the bound. There is no double count with native target stages.

These bounds use the matched joint grades, not a global stochastic model. Selecting the two incidence magnitudes less than two defines the source type; the pure and double types are disjoint from it. A single ordinary payload row can therefore pay at most one of these three charge types **per tested edge**. It enters at most one of the two retained signed arm bins for that charge, because its actual \(E_i+E_j\) value is fixed. For a double charge in a mixed word, the sign of that value also determines which mover's signed target it could counterfeit.

## Route the debts on the physical four-bit words

At each nonextreme word consider the monochromatic components in the parity support graph; each contains a boundary vertex and has at most three sites. Root each component at a chosen boundary \(b\), and direct its tree toward that root. Propagate the above equal-edge inequality upward. Each source debt is then counted by the number of descendant sites below its arc:

- Singleton component: \(x_b\le 2c_b-c_b+d_b\). It has spare clean inequality budget \(c_b\), besides its pure debt.
- Size two: total mass at most \(2\sum c_i+2d_b+s\).
- Size three: total mass at most \(2\sum c_i+x_b+2d_b+\sum\) of routed source debts. Its unique odd vertex is a leaf of the whole graph. Transport \(x_b\) across that odd leaf's mixed edge by the erased-target identity, giving the additional debts \(d_b+d_{\rm dbl}\) and a recipient \(c_j(w')\). In \(w'\) the recipient leaf is now **isolated** in its own sign component; its spare \(c_j(w')\) exactly cancels this charge. Recipients are injective by word, leaf and arm.

Thus nonextreme total is at most \(2\epsilon_{\rm active}\) plus routed ordinary-row debts. For a star, each tested edge costs at most \(3/2\) per ordinary row: the greatest pure debt coefficient is three times the half-row target charge, a double debt costs half, and any source debt costs at most one (rooted majority component is shallow). This gives \(9/2\) total. For a path, check the sixteen physical words using lexicographically first boundary root in each component. For each ordinary row \(w\) and each tested edge, take the maximum of the pure target, double target and source weights deposited there by this routing. The three-edge sum is at most **3**. The exact companion reconstructs the components, roots, recipient injectivity, and all word charges directly; it does not select unverified covariance values. Allowing a row to hit each edge separately is already a conservative upper bound.

The retained half-rich arms total \(4(s+t/2)=.0852\) of packet mass, whereas the two extreme target words can hold only .0625 (each packet contributes two target rows). At least .0227 must therefore be routed through nonextreme words. The inequalities above follow. If \(\epsilon_{\rm ordinary}\ge1/64\), they hold trivially; otherwise the median step already justified the raw grade comparison. No optimization or scalar phase estimate enters. Reproduce with `python scattering-check/check_resonant_count_with_ordinary_payload.py`.

