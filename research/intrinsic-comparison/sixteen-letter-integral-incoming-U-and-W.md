# One integral incoming map on both original marked quotients

**Result.** Keep the actual integral eight-donor solved second-head diagonal and the [verified scalar and tensor-square incoming map](sixteen-letter-integral-incoming-U-surjection.md) for U=A₁∩A₅∩A₁₃. An additional disjoint allocation of original primal tensor-square charts with normal 3 gives a primitive surjection onto the W=A₄∩A₉∩A₁₂ quotient as well. The same combined integral map thus supplies the rank-152 and rank-24 incoming quotients for U and W, respectively, keeping both original solved companions fixed and not reusing a donor. This is a joint incoming comparison, not a closed full second-head unit on the whole atlas, nor an outer full signed comparison on these donor components.


**Fixed diagonal in the explicit witness.** The quotient and its given coordinates use the [four-correction integral witness](sixteen-letter-eight-donor-integral-isomorphism.md) specified by the original correction data, not the later entry-bound-nine or complementary-transpose witnesses. All use the same physical marks and frozen first and fourth projections, but the images of their relative source cuts need not coincide. The incoming maps themselves have the stated literal carries; surjectivity onto the relative quotients for a different diagonal must be checked separately.


[The refined exact replay](sixteen-letter-compatible-incoming-intersection.md) also proves these same incoming maps on the entry-bound-nine diagonal. The three-cut construction there adds two disjoint scalar lines per group to cover the intersection. The complementary-transpose diagonal is not covered by that replay.

## What the actual existing U map does on W

Per solved quarter, the literal P₃∩W and X₂∩W dimensions are 162 and 168. The existing solved unit's restriction has primitive image of rank 162. All 24 scalar rank-one arrows used for the U panel whose source mask also permits W take their W inputs into this fixed image: after the exact W quotient change of basis, their six output coordinates vanish integrally. The already chosen primal OR normal12 source has literal P₃∩W=0. Thus the already specified incoming U panel supplies no W quotient direction.

The quotient change is computed by actual unimodular normalization of the 162 primitive diagonal images in the true 168-dimensional target W lattice. Its six surviving coordinates are unit permutations of raw receiver coordinate 9 in the six literal E-negative slots [4,5,6,7,10,11], all canonical W target-basis index 3 there. No other original raw output contributes. The [exact $W$ quotient data](sixteen-letter-integral-incoming-U-and-W-quotient.json) specify the primitive coordinates and the unchanged $U$ panel's output. No equality of U and W quotient directions is presumed: U uses raw33, W uses raw9.

## A W-only original OR donor with a primitive actual return

Use the original primal OR template in the physical-to-template frame (8,9,2,4), with outside normal 3. Keep its three original natural projections. The same 12 nonzero entries give an exact directed raw map to either normalized frozen E-negative gauge. In zero-based row coordinates its sole nonzero rows are

| OR row | E-negative output |
|---:|:---|
| 12 | −e₁−e₅−e₉−e₁₃ |
| 20 | −e₁−e₅−e₉−e₁₃ |
| 28 | +e₁+e₅+e₉+e₁₃ |

Here the e entries are raw E receiver coordinate indices. The literal source
\[
 e_{24}-e_{28}-e_{29}-e_{30}-e_{31}
 \in (P_3\cap W)_{\mathrm{OR}}
\]
maps to −e₁−e₅−e₉−e₁₃, which belongs to the actual receiver X₂∩W and has raw9 value −1. The source P₃∩W has rank two, and the other displayed source basis vector contributes zero at raw9. The source P₃∩U is literally zero, certified by 64 unit pivots on the combined actual annihilator equations; this remains true at every finite depth. Thus adding this donor does not change the U comparison.

The direct checker verifies all 4,192 raw original K₂ carry pairings for each of the two frozen receiver gauges, exact original natural e₂ killing and landing, and both frozen companion intertwiners. The source uses its original natural q₁,q₄, not the companions selected by a distinct outer OR comparison. One copy to each of the six receivers supplies a unit diagonal on the true W quotient, up to the exact output permutation and sign.

## One map using disjoint original allocations

For normal 3 use the same explicitly verified integral comb/tensor-chart conjugacies as the normal12 U panel. They give 1,344 distinct genuine original primal slots over all 168 invertible three-bit linear changes and their eight affine shifts. All indicated literal marks and natural projections are carried. In the exact original weighted inventory, each group of 56 positions has rank-coordinate mass (1093120/998935)b>b, where b is the solved G1 coordinate unit. Select 24 disjoint groups of 56 at the equal fraction 998935/1093120 of that mass, applying common rational replication just as before. The entire normal-3 list is disjoint from the entire original primal normal-12 list (verified 2,688 distinct chart IDs), as well as from the prior scalar and graph carriers.

The combined map is the sum of the fixed solved second-head correction and the previously verified U scalar, U normal12 and new W normal3 incoming blocks, plus the old natural diagonal on all involved coordinates. All corrections kill the same original e₂ image and land in that image, so their sum is strict and squares to zero in row action. Companion commutation and native carries are linear and persist under the integral marked transports. Both quotient surjections are therefore achieved by this one literal idempotent on disjoint charged original source copies; no comparison outside the two incoming requirements is inferred. In particular we have not constructed the unresolved global unit or shown that these natural donor companions themselves realize all outer partner isomorphisms.

The independent verification reconstructed the literal natural source projections, the two frozen receiving gauges, and the exact sum of the actual carried maps. It established primitivity of the two relative source calculations and checked the disjoint 1,344-chart families and their original weight separately.

## Exact replay

The [raw replay](sixteen-letter-integral-incoming-U-and-W.js) checks the marked equations, relative source ranks, primitive receiver entries, and all disjoint original transports. It reads the [sparse integer data](sixteen-letter-integral-incoming-U-and-W.json) and the [exact quotient certificate](sixteen-letter-integral-incoming-U-and-W-quotient.json). From this directory use Node 18 or later:

```sh
node sixteen-letter-integral-incoming-U-and-W.js \
  sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js \
  sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js \
  sixteen-letter-eight-donor-local-integral-comparison.js \
  sixteen-letter-integral-incoming-U-and-W.json sixteen-letter-integral-incoming-U-and-W-quotient.json
```
