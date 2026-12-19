# An integral reciprocal comparison on the complete original carrier

Fix two independent physical labels \(1,2\), with common partner \(3=1+2\) in the binary notation of the [sixteen-letter positive model](sixteen-letter-balanced-product.md). On the complete original calibrated integral lattice let \(A_\ell\) be the actual mark at label \(\ell\), \(X_i=A_i\) and \(P=A_3\). There are commuting integral retractions \(q_i\) onto \(X_i\), for \(i=1,2\), such that
\[
 q_i(A_\ell)\subseteq A_\ell\quad(\ell\in K_i),\qquad
 q_i|_P:P\xrightarrow{\sim}X_i .
\]
Here \(K_i\) consists of the seven nonzero masks omitting the \(i\)-th head. The positive marked lattice and its original weights are unchanged. Clearing the rational multiplicities only realizes the allocation by repeated integral copies. The same retractions and inverse comparisons work after base change to every prime and every fixed depth.

The comparison is for **one fixed reciprocal pair**. A physical relabeling transfers it to another choice of pair, not to simultaneous operators for all pairs. It does not construct the full signed or unbalanced sixteen-letter comparison.

## The remaining exterior components and their graph partners

The original rank-56 exterior templates with zero tail have three normal masks \(3,2,1\) on each sign. They [cannot be repaired within the exterior inventory alone](sixteen-letter-exterior-inventory-obstruction.md). A [first graph comparison](sixteen-letter-zero-tail-graph-comparison.md) gave integral restrictions on a large part of these components, but its graph supply did not cover them all.

Use the same three exterior blocks, five of the previously used degree-two annihilator-dual graph charts, and all six head orders of a new degree-two graph chart. The five retained chart representatives are
\[
 (5,1,2,12),\ (1,5,2,14),\ (5,1,2,14),\ (1,5,12,2),\ (5,1,12,2).
\]
The new chart is represented by \((4,11,5,8)\). The four numbers in each chart are the images of the ordered frame \(1,2,4,8\). The combined rank is \(3\cdot56+11\cdot6=234\). The maps are the original diagonal retractions plus explicit sparse integral matrices. On the two retained charts with frames \((1,5,12,2)\) and \((5,1,12,2)\), the new corrections use additional directions inside the same two lattice components, not extra copies. The second-order commutator terms cancel on the full lattice.

The [independent exact replay](sixteen-letter-fixed-reciprocal-comparison.js) constructs the actual primitive exterior and graph bases, forms both retractions, and checks all basis vectors for idempotence, unchanged images and commutation. It tests the carried sublattices by pairing their generators against the target annihilators: at the original placement all \(242{,}074\) pairings vanish on the primal orientation and the same number on its actual annihilator dual. The verifier checks the actual marks at all twelve placements, totaling \(2{,}904{,}888\) zero pairings in each orientation. In the primal orientation the full two comparisons have rank \(103\) and determinants \(1,-1\) in the replay bases. On the annihilator dual both have rank \(131\) and determinant \(1\). These are determinants on the whole mixed object, not just on its exterior projection.

## Allocation at the original multiplicities

Normalize a physical exterior representative to multiplicity \(\lambda=6575/d\) and a degree-two graph chart to \(\gamma=2756/d\), with the original normalization \(d=145996992\). Use each of the twelve simultaneous changes of frame obtained from the six genuine spectator transformations and the interchange of the two heads, with multiplicity \(\lambda/12\). These transformations preserve or interchange exactly the two carried conditions. They fix the higher zero-tail normal and only interchange the two lower normals, so the resulting sum uses precisely \(\lambda\) of each of the three zero-tail exterior geometries. Use the actual annihilator-dual construction on the opposite sign. Its graph components are in the opposite sign too, so no weight is shared between those two allocations.

For each sign the allocation has the following exact counts modulo the twelve-element decorated graph stabilizer.

| Graph components | Physical chart classes | Occurrences of each class in twelve placements | Weight used per class |
|---|---:|---:|---:|
| Retained graph components | 12 | 5 | \(32875/(12d)\) |
| New complete head dockets | 36 | 2 | \(13150/(12d)\) |

There is no repeated chart within a placement, no overlap between the two rows, and neither row intersects either exceptional graph orbit already used in the [degree-two completion](sixteen-letter-reciprocal-graph-degree-two-completion.md). The first weight is strictly below \(\gamma\), since \(12\cdot2756-32875=197\), and the second is smaller still. The new charts are depleted uniformly within each whole head docket, so their remaining mass retains its earlier integral comparison. Each retained chart left over has its own native integral comparison. No coordinate, degree-one graph, comb or tensor weight is used.

## Why this covers the whole original carrier

The following eight rows are exactly the rows in the [original positive calibration](sixteen-letter-balanced-product.md), each with its physical relabelings and true annihilator dual.

| Original template | Integral comparison used |
|---|---|
| Rank-eight comb | [All fifteen comb geometries](sixteen-letter-reciprocal-comb-retractions.md). |
| Degree-two five-vertex graph, mask \(28672\) | [Complete degree-two comparison](sixteen-letter-reciprocal-graph-degree-two-completion.md), with the disjoint graph allocations above replaced by the mixed comparisons. |
| Coordinate mask \(32760\) | [Original coordinate comparison](sixteen-letter-reciprocal-coordinate-retractions.md). |
| Constant coordinate row (mask \(32767\) or its zero dual) | [Original coordinate comparison](sixteen-letter-reciprocal-coordinate-retractions.md). |
| Tensor square of the *same* comb with union marks | [All original tied tensor-square geometries](sixteen-letter-reciprocal-tensor-retractions.md). No distinct-factor tensor template belongs to the original eight rows. |
| Degree-three exterior component of the comb | The three neutral geometries, the [three nonzero-tail triples](sixteen-letter-reciprocal-exterior-cuts.md), and the three zero-tail geometries above. |
| Degree-one five-vertex graph, mask \(16384\) | [Complete degree-one comparison](sixteen-letter-reciprocal-graph-degree-one.md). |
| Coordinate mask \(32764\) | [Original coordinate comparison](sixteen-letter-reciprocal-coordinate-retractions.md). |

For the exterior row the nonzero-tail triples are \((7,6,5),(11,10,9),(15,14,13)\); they are disjoint and exhaust nine original signatures. The neutral signatures \(4,8,12\) have both heads and the partner inside the comb hyperplane. Each ordinary native comb comparison there is a unit with its natural complement. If a partner \(P\) is the graph over \(X_i\) along this complement, the exterior power of its graph shear preserves the submodule of at most one \(X_i\)-factor and acts as the identity on the quotient. Thus the degree-three threshold requiring at least two \(X_i\)-factors induces a unit comparison on the corresponding partner threshold. The two exterior retractions commute in the common integral word decomposition; each preserves the carried thresholds because its ordinary retraction preserves the carried mark and splits it. True annihilator duality gives the opposite sign. The [independent neutral replay](sixteen-letter-fixed-reciprocal-neutrals.js) verifies the full rank-28 determinants in both signs and the actual carried equations in each of the three geometries. These neutral signatures together with the nine nonzero-tail signatures and the zero-tail three give all fifteen with equal original multiplicities.

Take the direct sum of these comparisons, retaining the mixed exterior and degree-two blocks as the indicated combined summands. Every literal mark and positive rank weight remains the one in the original calibration. Each summand is an integral isomorphism on both partner restrictions, so the whole direct sum proves the stated fixed-pair comparison.

## Two intrinsic restrictions in the selected triangle

For a fixed \(i\) let \(j\) be the other head. The comparison also gives
\[
 q_i(P\cap X_j)=X_i\cap X_j,\qquad
 q_i\big(P\cap(X_i+X_j)\big)=X_i\cap(P+X_j).
\]
For the first equality, \(q_i\) preserves \(X_j\). The image of \(P\cap X_j\) is primitive in \(X_i\), since \(X_j\) is primitive and \(q_i|_P\) is an integral isomorphism. The physical shear exchanges \(P\) and \(X_i\) while fixing \(X_j\), so the two intersections have equal rank. For the second, if \(p=x+b\) with \(x\in X_i\), \(b\in X_j\), then \(p-q_i(p)=b-q_i(b)\in X_j\). Conversely, if \(x=p+b\in X_i\cap(P+X_j)\), the first equality gives \(p_0\in P\cap X_j\) with \(q_i(p_0)=q_i(b)\). Then \(q_i(p+p_0)=x\), with \(p+p_0\in P\cap(X_i+X_j)\). These statements concern the intrinsic restrictions for this triangle, not independently prescribed fine signed flags.
