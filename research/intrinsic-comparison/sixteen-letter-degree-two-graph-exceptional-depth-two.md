# The exceptional degree-two graph orbits cannot lift from depth one to two

The [degree-two construction](sixteen-letter-degree-two-graph-natural-companions.md) compares \(4{,}920\) of the \(5{,}040\) original four-chart orbits with the two natural companions fixed. For each of the other \(120\), the obstruction is sharp **on the isolated orbit**. Allow an arbitrary marked first-head retraction, including mixing between the two areas in its chart. Both \(P_3\) and \(P_5\) restrictions have corank at least three over \(\mathbb Q\) and in odd characteristic, and neither can be an isomorphism modulo \(4\). Over \(\mathbb F_2\), the three \(P_3,P_5,P_7\) restrictions can be isomorphisms simultaneously. We do not exclude comparisons involving other orbits or changing the natural companions.

## The filtration comes from the carried sublattices

Both companions have effective cross-fiber maps in an exceptional orbit. The two vertex-bit fibers have sizes two and three, so their within-fiber root lattices \(L,T\) have ranks one and two. Write \(V_0=L\oplus T\), \(Z=\Lambda^2V_0\), and \(W\) for the full graph root lattice in a chart.

Every actual carried map between chart copies preserves \(Z\). For any independent roots \(v,w\) in the within-fiber graphs, the literal carried areas have intersection
\[
  (v\wedge W)\cap(w\wedge W)=\mathbb Z(v\wedge w).
\]
Two independent edge roots extend to a spanning-tree basis of \(W\), so this is a primitive coordinate-line computation valid after base change. Such intersections span \(Z\). In \(Z=(L\wedge T)\oplus\Lambda^2T\), preservation of the three lines obtained by wedging a generator of \(L\) with the three roots of the \(T\) triangle forces one scalar on \(L\wedge T\), while \(\Lambda^2T\) has its own scalar. In the quotient \(\Lambda^2W/Z\simeq V_0\), the actual carried marks become their root lines. They force one scalar on each fiber there too. No constraint excluding a map from quotient to lower layer has been imposed.

## The two natural companions force incompatible signs

On the quotient each natural companion acts by the original rooted projection \(r\) on \(V_0\). On \(Z\), its rank-one formula is
\[
  x\wedge y\ \longmapsto\ r(x)\wedge y+x\wedge r(y).
\]
Its nonzero cross-fiber term has a unit entry also on the lower layer: when its head is in \(L\), evaluate on a basis wedge of \(T\); when its head is in \(T\), wedge the generator of \(L\) with a root independent of its projected head vector. The relative shear flips that term precisely when its companion bit flips, in each layer. Between different shear-parity charts exactly one companion flips. Intertwining both is therefore one equality and one opposite equality for the two scalars, up to unit signs. Both scalars vanish over \(\mathbb Q\) and in odd characteristic. Modulo \(4\) both are even, hence the induced off-parity maps are zero on reduction modulo two.

Under the literal filtration, the lower layer is present exactly in the full mask and the quotient exactly in the active-or-full mask, with rank three in either layer on an occupied chart. Both \(P_3\) and \(P_5\) translate each mask by an odd-parity shear. The total ranks on corresponding layers are identical. In each exceptional orbit one of these masks counts one extra occupied chart in a parity class: \(48\) fail in the quotient and \(72\) in the lower layer. Since the graded maps cannot move this excess between parity classes, they miss at least three ranks. In primitive bases the whole filtered restriction is block triangular with square graded blocks, so a deficient graded block gives the asserted corank bound. A hypothetical unit modulo \(4\) would reduce to a unit modulo two, contradicted by that same parity deficiency for the graded reductions. The genuine annihilator sign has the same unit/nonunit implication by the common-kernel condition.

In characteristic two the two signs are identical, and the original occupation retractions act across the entire quartet. The [characteristic-two replay](sixteen-letter-degree-two-graph-exceptional-depth-two-mod2.py) verifies the three actual partner units on all \(120\) orbits in both signs, with \(233{,}280\) literal carried pairings per sign. The [negative replay](sixteen-letter-degree-two-graph-exceptional-depth-two-negative.py) uses the full \(36\)-variable area map between each of \(960\) ordered opposite-parity chart pairs. It verifies the forced graded rows by exact rational row membership and by row-module membership modulo \(4\), without imposing the sectorwise restriction of the positive construction.

The sharp exclusion is due to the independent signed reviewer. The graph construction worker independently checked the integral argument on both graded layers, the parity counts, and the characteristic-two construction.
