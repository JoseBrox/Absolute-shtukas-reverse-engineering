# An integral fourth-head comparison on the repaired graph packets

The [exceptional degree-one graph and coordinate repair](sixteen-letter-exceptional-graph-coordinate-released-companion.md) can be enlarged on each of the 24 actual exceptional quartets so that the original fourth-head restriction \(P_5\to X_4\) is also an integral isomorphism. The new packet has rank \(44\), preserves the three existing integral first-head restrictions, and keeps \(q_2\) literal natural. The three retractions commute and carry the literal marked sublattices. The construction uses only original coordinate masks at their original weights.

On each of these packets \(q_1:P_3,P_5,P_7\to X_1\) and \(q_4:P_5\to X_4\) have full integral determinant of absolute value one, at rank \(20\) in the displayed primal orientation and \(24\) in its true annihilator dual. In contrast \(q_2:P_3\to X_2\) has source rank \(20\), target rank \(8\), and primitive image of rank \(7\) in the primal orientation; in the dual these are \(24,36,23\). We do not obtain fourth-head isomorphisms on the untouched graph and coordinate components, or a full signed comparison.

## The actual scalar orbits and the signed discrepancy

Write \(\ell=1,3,5,7\) for the four physical first-head shears. Start with the earlier rank-\(20\) packet and add six original four-slot scalar orbits:
- one set of complements of \(\{\ell,14\}\), denoted \(B_+\);
- two independent sets of complements of \(\{\ell,2\}\), denoted \(B_b,B_a\);
- one sparse orbit \(\{\ell,4\}\), denoted \(S\);
- the two sparse orbits \(\{\ell,6\}\) and \(\{\ell,12\}\), denoted \(U_6,U_{12}\).

Use the original scalar first-head retractions on all six, and keep their literal natural second heads. The three dense orbits are full for head four with one missing partner slot each. In \(S\) the head is full and the partner occupies one slot. Each of \(U_6,U_{12}\) contributes a single partner input with zero head. Together the new parts balance the four surplus inputs from the primary packet and its added two inputs against six target directions. They also balance the two **actual second-head eigenspaces**. The simpler pairing of the primary primal packet with its true dual does not: its combined source ranks in the two second-head eigenspaces are \((10,10)\), and target ranks are \((12,8)\). Even arbitrary mixing of those two packets commuting with the literal second head cannot give a unit there.

## Arrows preserving the literal marks

Only the fourth-head map changes. In the primary packet let \(s\) be its full first-head graph chart and \(t\) the full \(P_5\) graph chart. Four source functionals are used: the coefficient of the actual second-head root at \(s\) after the first and second projections; the coefficient of the actual first-head root at \(t\) after the first projection; a primitive vertex functional at \(t\) which vanishes on the large \(K_4\) fiber and on the small-fiber vertex meeting the head-four root; and the coefficient of the scalar \(\{5,14\}\). The primitive vertex functional takes value one on the remaining small-fiber vertex, with the usual subtraction at the base vertex of the graph lattice.

Number each new scalar orbit by \(0,1,2,3\) in increasing order of \(\ell\). Send the first two functionals to slot \(2\) in \(B_+\), \(B_b\) respectively. Send the third to \(e_0-e_1-e_2-e_3\) in \(B_a\), the actual first-head kernel vector there. Send the last to \(e_1-e_0\) in \(S\). Finally send the occupied slot \(2\) in \(U_6,U_{12}\) to \(e_3-e_0,e_2-e_0\) in \(S\), respectively. These arrows kill the actual fourth-head image and land in that image, so they give a new fourth-head retraction after addition to the old one. The first-head and second-head maps themselves are unchanged. The source and target marks for these arrows use the actual fibers and actual scalar masks: for example, the small-fiber functional annihilates the three relevant large-fiber carried roots, and the final two scalar sources are empty on every carried fourth-head mark. The replay verifies the whole commutators and all carried pairings on these maps.

The first three arrows supply the three dense missing partner slots, while the last three fill the missing slot directions in \(S\) modulo its occupied partner slot. The complete primitive determinants, rather than a dimension calculation alone, verify the asserted isomorphisms. The additional fourth-head change has primitive rank six, giving total rank change nine from the natural packet projection.

## Calibration and exact verification

Across all 24 exceptional orbits, let \(\lambda=w_G/6720\) denote the aggregate multiplicity charged for one use of a signed scalar mask. Taking the actual dual construction as well, exactly 40 original signed masks are used: 16 at \(2\lambda\) and 24 at \(\lambda\). Availability for one \(\lambda\) is \(58200/28541>2\) times the need at each such mask. The remaining fractions of that mask after two uses and one use are respectively \(559/29100\) and \(29659/58200\). Every member of a scalar shear orbit is charged equally. Thus the original exact calibrated multiplicities suffice, and the residual coordinate orbits remain intact.

The [construction replay](sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js) rebuilds the exact signed packets and checks 192 full integer unit determinants and 214,560 original marked pairings per sign. The [independent replay](sixteen-letter-exceptional-graph-coordinate-fourth-head-unit-independent.py) checks the literal marked maps, complete physical comparisons and original mask-supply arithmetic separately. Only the exceptional mixed packets are covered by the new fourth-head claim. A [separate comparison on clean degree-one orbits](sixteen-letter-degree-one-clean-orbit-fourth-head-unit.md) uses disjoint original graph copies and no scalar reserve.

The construction is due to the exact diagram worker, with the complete original-chart and calibration check by the paired signed reviewer.
