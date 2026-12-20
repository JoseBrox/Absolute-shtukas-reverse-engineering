# An eight-donor marked comparison isomorphism modulo two

**Result.** With all 24 original exceptional matched-sign pairs and the published first and fourth projections fixed, there is an actual marked second comparison isomorphism over \(\mathbb F_2\) after adding eight whole matched-sign clean donors. The isomorphism is on a \(1824\)-dimensional source and target. The [eight-donor lower bound](sixteen-letter-eight-donor-lower-bound.md) holds already over this field, so the donor count is sharp here. This does not establish an integral isomorphism, impose global complementary-transpose symmetry, or close the original sixteen-letter comparison.

## Original slots and carried subspaces

Use every original rank-44 exceptional packet in each sign, including its previously assigned scalar slots. Add the following rank-96 clean cosets in both true signs, with the original projections on their published class representatives and the induced maps on the stated cosets.

| Class representative | Actual physical cosets |
|---|---|
| \([1,7,2,8]\) | \([1,7,2,8]\), \([1,11,2,4]\), \([1,13,4,2]\), \([2,14,4,1]\) |
| \([3,4,9,5]\) | \([3,4,9,5]\), \([3,4,9,6]\), \([3,4,9,12]\), \([3,8,5,9]\) |

The two families of slots use 96 and 192 distinct original raw graph charts per sign, with no overlap or extra scalar draw. The total ambient dimension is \(3648\). The source is the reduced original \(P_3=A_3\) and the target is \(X_2=A_2\). The seven marks preserved by the new projection are \(A_\ell\) for \(\ell\in\{1,4,5,8,9,12,13\}\). The original mark lattices are primitive on each raw chart, so their bases and the true annihilator signs reduce to the corresponding actual subspaces.

## Explicit map and independent verification

Write the new row-acting projection as \(q_2=e_2+N\), with \(e_2\) the natural second projection. Each directed block of \(N\) kills the source natural image and lands in the target natural image. In each block, take the simultaneous eigenspace decomposition for the fixed first and fourth projections, and impose the full carried equations on original mark generators and target annihilators across all eigenspaces together, as in the [complete marked-map calculation](sixteen-letter-seven-donor-affine-obstruction.md). This gives a finite linear space of permitted corrections. The deterministic seed \(3744618773\) in the construction replay specifies one coefficient matrix in the ordered bases of these spaces. The construction is an explicit witness over \(\mathbb F_2\); the use of a seed to specify coefficients is not the reason its rank is known.

The independent replay recovers actual ambient blocks from those coefficients rather than relying on the smaller restricted matrix. It verifies all original graph slots, all 64 signed packet slots, 179,328 raw row checks for the image, killing condition and fixed commutators, and 592,512 carry checks on original generators. It then restricts the reconstructed map to the literal \(A_3\) and expresses it in the literal \(A_2\) basis, checking 116,736 coordinate restrictions. Separate highest-pivot elimination gives 1824 pivots. The raw conditions \(e_2 N=0\) and \(Ne_2=N\) imply \(N^2=0\) and make \(e_2+N\) a projection with exactly the original image, not just a map of full rank between spaces of the correct size.

This comparison permits maps between both signs and different original slots. It does not assert an integral lift, compatibility with all other marked operations or comparisons, or positivity and bounds at the real place.

## Replays

From this directory, the [map construction](sixteen-letter-eight-donor-binary-isomorphism.js) and [independent raw audit](sixteen-letter-eight-donor-binary-isomorphism-independent.js) run with Node 18 or later:

```sh
E=sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js
D=sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js
node sixteen-letter-eight-donor-binary-isomorphism.js "$E" "$D"
node sixteen-letter-eight-donor-binary-isomorphism-independent.js "$E" "$D" sixteen-letter-eight-donor-binary-isomorphism.js
```
