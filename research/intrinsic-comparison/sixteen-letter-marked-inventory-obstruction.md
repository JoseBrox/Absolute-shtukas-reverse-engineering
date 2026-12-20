# A marked-rank obstruction to scalar and tensor-square additions

The [compatible incoming and outgoing comparison](sixteen-letter-compatible-outgoing-comparison.md) preserves two original cuts and their intersection on the specified signed lattice. This note shows that enlarging that allocation by its original scalar slots and the natural OR tensor-square slots cannot make the full comparison an isomorphism with marked inverse. It does not exclude other graph or coordinate templates.

## Installed inventory and added balance

Keep the original solved S plus the exact installed T, with its actual graph charts and paired annihilator signs. The witness is a dimension functional, so it does not depend on the raw max-9 comparison coefficients, any Hecke/Gram form, or the choice of future allowed arrows. The marked ranks per quarter on whole, U, W, I for the solved S are (456,456),(90,128),(162,168),(40,66); the added T ranks are (1112,892),(98,137),(124,195),(36,60). Here U=A₁∩A₅∩A₁₃, W=A₄∩A₉∩A₁₂, I=U∩W and each ordered pair records source P₃ and target X₂.

The independent count uses graph edge-forest components for true dual intersections, literal zero/full/line intersections for primal cuts, the actual complement masks for the scalar lines, and genuine tensor OR mark annihilators for the two installed normal families. It checks all four physical allocations independently, verifies 768 original graph IDs per sign (288 solved and 480 additional), and recomputes the original 1,344 signed E scalar slots. On whole,U,W,I,1,4,5,8,9,12,13 the difference vector of S⊕T is (220,−77,−77,−50,−46,90,−78,44,−85,37,−98) for every quarter.

A budgeted scalar and OR allocation, specified in the replay, has difference (−220,+77,+77,+50) on the first four tests. The exact after-addition differences for the seven labelled singles are (−190,27,−134,−136,−23,−3,−166). In particular A₄ has 27 excess source dimensions. The frozen q₄ is carried on both P₃ and X₂, and has actual image A₄; hence its whole eigenspace differences after balance are (−27,+27). Thus this specific dimension patch does not even give an invertible forward comparison compatible with q₄. It is an allocation satisfying only four equations, not an operator.

## Exact separating functional and stronger OR identity

For source-minus-target differences write w=22d_whole−2d₁+23d₄+23d₅−22(d₈+d₉+d₁₂+d₁₃). The installed w is 7452 per quarter. The labelled coefficients sum to −44. On a true-annihilator sign, d_whole changes sign and each d_l changes to d_l−d_whole, since it is obtained by taking the codimension of the sum of the two literal primal marks. Hence w is identical in the two signs on every template.

For primal OR use that the original base comb marks have rank 4 inside the normal hyperplane and 1 outside. Distinct inside marks intersect in rank two; an outside line has nonzero leading coordinate, so its intersection with an inside cut is zero, and distinct outside lines are distinct and meet trivially. For base ranks u,v with intersection h, the tensor-OR intersection has rank 64−(8−u)²−(8−v)²+(8−u−v+h)²: dual OR complements are tensor squares of the base annihilators, and their intersection is the tensor square of their common annihilator. This follows using a simultaneous ordinary decomposition of two subspaces and does not assume a splitting of more cuts. If labels 3 and 2 have equal inside status, all the relevant d's vanish. Otherwise d_whole=±33 and d_l=±28 (inside) or ±6 (outside) with the same sign. The normal then sends label 1=3⊕2 outside and sends exactly one label inside in each pair (4,5),(8,9),(12,13). The sum of the weights at these three inside labels is 23−22−22=−21. The OR contribution is exactly ±[22·33+6(−44)+22(−21)]=0, in both true signs. All 30 cases also pass the independent intersection replay. This is stronger than nonnegativity and independent of companion gauges.

The scalar costs are computed at all unordered pairs (105) and XOR triangles (35) and their distinct complementary signs. The exact negative costs sum to −484 and −180 respectively. Each pair sign at a particular mask has total stock (1396800/28541)b, each triangle sign (594432/28541)b; these ratios follow from rank weights 254625 and 36120 over 12166416, orbit sizes 105 and 35 and half for its sign, compared with G1 rank 4, weight 3995740 and 20,160 physical charts per sign. The OR per signed slot is (3904/199787)b, equal to (19520/998935)b; at each normal/sign there are 1,344 such slots. Uniform rational replication preserves the inequalities, and they also hold under arbitrary fractional draws from each individual original sign inventory.

Even allowing the full original stock without first deducting what has already been used, the charge remains at least (67701168/28541)b. Debiting the installed allocations sharpens this: each sign of {1,2},{2,5},{2,7} used 48b in the actual E packets, consuming 8352b of negative credit; the old incoming scalar panel used 48b each of the dense {2,6} and {2,10} complements, consuming another 2112b. No negative triangle mask has been taken. Thus the literal remaining stock gives w≥(366354192/28541)b. In either version this excludes any scalar+OR enlargement admitting an isomorphism whose inverse also carries each named original mark. The mixed signs in w do not rule out a forward unit carrying source cuts into larger target cuts; no inference is made after adding comb, exterior or new graph inventory, or removing already installed marks.

Adding the [original normal-five receiver](sixteen-letter-kplus-to-original-or5.md) and [correcting its paired return](sixteen-letter-matched-k-and-or5-primitive-return.md) do not change the separating charge: every added natural OR block has zero charge and editing a map does not change any of these marked ranks. A different original graph allocation, however, need not have zero charge.

## Exact replay

Run from this directory with Node.js. The first three inputs are the original chart constructors and the two final inputs record actual allocated scalar slots.

```sh
node sixteen-letter-marked-inventory-obstruction.js \
  sixteen-letter-eight-donor-integral-isomorphism.js \
  sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js \
  sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js \
  incoming-intersection-replay/scalar-panel.json \
  sixteen-letter-compatible-outgoing-comparison.json
```
