# Retaining the mass of the actual Witt corner

31 December 2026 · AP-007 · Two independent passes on the [source dependency audit](AP-007-witt-translation-to-vanishing-source-gates.md). This sharpens the positive mass estimate within the existing native signed-digit proof. It does not derive noncollapse from HN data alone or remove the noise-coupled arithmetic actor.

## A stronger selection on the same marked grid

Keep the original jointly uniform labelled tuple, its native signed one-digit tail, distributions, and all gap parameters. In the [source cell count](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/Cell.lean#L441-L478), pool counting retains at least 2^(−46)−b/ρ. The loss outside the bounded grid is at most 2^64·bn/ρ because N=σ/2^30. With the original hypothesis ρ≥2^113·bn this leaves more than 2^(−47). The number of pool choices, including the actual corner labels for the X and V variables, is at most ρ^(6b). Do not throw away the full mass into the older contradiction threshold 2ρ^(−10b): averaging yields one actual grid corner with cell at least
```
2^(−47) ρ^(−6b).
```
The [source congruence](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/Cell.lean#L296-L319) uses a single balanced relabeling of a wholly jointly uniform tuple, with the named affine read carried along. It does not permit independently relabeling its coordinates or replacing the signed negative tail by uniform residue data.

At that corner the [native high-span argument](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/Cell.lean#L246-L272) subtracts at most ρ^(−10b) for the high cap. In particular with the same shift by Δ/8 the relative dimension of the original order-zero step modulo highSpan is at least 2^(−48)ρ^(−6b). The [pre-relaxation cap estimate](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/Margins.lean#L189-L199) is sharper still: 4bn·ρ^(−20b). Keeping only this latter improvement for an already named corner with its original 2ρ^(−10b) cell certificate gives 2ρ^(−10b)−4bn·ρ^(−20b) on that very corner; the larger exponent improvement needs either a stronger certificate there or reselection.

## The exact downstream scope

Keep the original K-linear operators and the same annihilator step. In the proof of [the relative-volume detection bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/Annihilator.lean#L412-L432), integrate over the unchanged κ=1/(8ρ); the strengthened corner supplies floor 2^(−51)ρ^(−(6b+1)). The source's [finite-grid extraction](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/FiltrationLiouville/ModPrimes.lean#L69-L107) carries the strengthened predicate by the same finite pigeonhole argument: one selected corner cofinally, retaining all original z under the [actual joint shear](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/Main.lean#L115-L160). It is not necessarily the earlier opaque chosen corner. This is a mathematical source-proof sharpening, not an already patched Lean theorem, a smaller final margin, or a proof of the original residual-height inequality.

The missing transfer to a common construction is still the measured signed tail/cell law on those labelled samples. The gain shows how much noncollapse the actual native input pays; it is not a new HN-only substitute for that input.
