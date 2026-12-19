# Balanced tensor and comb corrections for a shared head

Fix the physical heads \(1,2,4\) and their designated partners \(3\) and \(5\) for the two reciprocal pairs sharing head \(1\). On the four original normal classes \(2,3,4,5\), there are integral commuting marked retractions on the original tied tensor-square component, and on a larger object also using the original comb components of those same normal classes. In both cases the one shared head has two full integral partner isomorphisms. The two companion comparisons gain independent primitive directions but are **not** isomorphisms.

## Integral correction on the four tied tensor blocks

Each original tensor mark on a given block is \(A_\ell\otimes V+V\otimes A_\ell\), using its own original comb normal in both factors. On the geometry arrow \(3\to2\) take the literal shear \(1\mapsto1+2\), and on \(5\to4\) take \(1\mapsto1+4\). Project each integral transport from the old head-negative source into the old head-positive target. Write \(F\) for their sum, so \(F^2=0\) and \(S=1-F\) is unimodular. Conjugation by \(S\) gives the shared-head retraction nondegenerate comparisons on both partners without changing its literal image.

Before conjugation add a marked rank-two port for head \(2\) from normal \(3\) to \(5\), and its physical head-\(2\)/head-\(4\) mirror for head \(4\). Each port preserves the other head words and raises its own. The two ordered products vanish on the chosen integral matrices. Thus the literal projections plus these ports are commuting idempotents. Conjugation propagates the actual ports through the original shear blocks; it is important to check all the actual carried marks *after* applying this conjugation, not merely the separated word entries. The [tensor-only replay](sixteen-letter-shared-head-balanced-tensor-blocks-tensor.js) independently reconstructs the original raw marks and verifies these equations, the images, the commutators and the unit pivots on the full comparison maps.

On this rank-256 object the two shared-head comparisons are integral isomorphisms of rank 126. The other two images grow from primitive rank 93 to primitive rank 95, in target rank 126. On its actual annihilator dual the shared-head maps are units of rank 130 and the other image ranks grow from 97 to 99. Thus in either sign the latter two comparisons have corank 31.

## The genuine cross-template contribution

Take one original comb component as well as one tied tensor-square component in each of the same four normal classes. The rank is now \(4(8+64)=288\). Apply the same two head-1 shear formulas on the comb factors, and retain the corrected tensor maps above. For head \(2\) add the exact native port from comb normal \(3\) to tensor normal \(5\); for head \(4\) take its physical mirror. The two ordered products of the full port maps are again zero. Conjugate the combined maps by the same type of \(S\); the port propagation is checked on the actual original carried cuts and annihilators.

The [mixed replay](sixteen-letter-shared-head-balanced-tensor-blocks-mixed.js) verifies the full image and identity on each head, all three commutators, and both actual annihilator signs. The companion comparison ranks, on the **same rank-288 carrier** at all three stages, are:

| Orientation | Full source and target rank | Shared-head units | Companion ranks: baseline, tensor ports, then mixed ports |
|---|---:|---|---|
| Primal | 136 | both rank 136 | 100, 102, 104 |
| Actual annihilator dual | 152 | both rank 152 | 116, 118, 120 |

The extra two ranks in the final column are genuine mixed directions, not a second count of the tensor-port gain. The two diagonal comparison blocks remain exactly unchanged in the last step. The new off-diagonal map has rank two on the actual kernel of the old source comparison after quotienting by the old target image. The verifier checks primitive full and diagonal images, so the two new directions are primitive in that quotient. The dual has the analogous assertion with the two factors reversed.

These are original marked components. The per-sign, per-normal copy ratio of the tied tensor square to the comb in the original calibration is \(3904/18863\); the equal-copy comparison can therefore be realized within the original inventory without borrowing differently marked factors. Its remaining corank is 32 on the two companion maps in each sign. In particular it cannot simply replace an earlier full fixed-pair comparison and be advertised as preserving that earlier companion isomorphism.
