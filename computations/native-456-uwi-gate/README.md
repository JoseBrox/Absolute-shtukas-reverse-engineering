# Exact replay: the literal U/W/I gate on the signed 456 core

This verifier uses the original paired core, with `P3` as source and `X2` as target. It evaluates `U=(1,5,13)`, `W=(4,9,12)` and `I=U∪W` in their actual physical slots. It does not construct an integral second head, use the literal 457 border, or read any attached carrier.
The [accompanying proof](../../research/foundations-rebuild/literal-uwi-meets-on-the-signed-456-core.md) explains the exact defect sequence and ordinary reduction.

## Run

From the repository root, use Node.js 24 (checked with 24.24.0). No packages, network access, hand-entered coordinates, or exported matrix arrays are needed.

```sh
REPLAY=computations/native-456-uwi-gate
node "$REPLAY/verify.js" . > reproduced-native-456.json
diff -u "$REPLAY/expected.json" reproduced-native-456.json
```

The repository argument can instead point to a separate checkout with the pinned input files. `verify.js` verifies their Git blob IDs before reading their benchmark data. It reconstructs the matrices in memory; the checked JSON contains ranks and small certificates, not those matrices.

## Inputs and exact pins

Inputs are present in the public repository at commit `900b9f551d704dc1e9e9c3ba3026f658596b6330`.

| Repository path | Git blob |
|---|---|
| `research/intrinsic-comparison/sixteen-letter-compatible-outgoing-comparison.js` | `6e60551abe5ece6be170b5b3cd3254f2b4a03231` |
| `research/intrinsic-comparison/sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js` | `5bfdcda3130ace3ce3671444882e0fb5add23fe7` |
| `research/intrinsic-comparison/sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js` | `4f8479776deb26dcb086e4b751b2b1c1ad38b71a` |
| `research/intrinsic-comparison/sixteen-letter-eight-donor-small-integral-isomorphism.json` | `2eb2fd3e7697220d80fe8a58e2b364be239e489c` |
| `research/intrinsic-comparison/sixteen-letter-fixed-W-scalar-obstruction.js` | `6466990b322bf5b560f12a62bab930aa28b7e556` |
| `research/foundations-rebuild/rebuild-joint-uw32.js` | `e35fdb6fc2d4954d322f10fa75e21a9bb8c35d93` |

The [released signed unit](../../research/intrinsic-comparison/sixteen-letter-fixed-UW-integral-signed-second-head.md#a-determinant-one-comparison-on-the-same-paired-core) remains an input to the mathematical argument. Its separate checker is `research/intrinsic-comparison/sixteen-letter-fixed-UW-integral-signed-second-head.js`, blob `759be211f6c56c283e7ea868634e2ea6fff217f1`.
The present verifier uses the pinned **frozen comparison on the named rows** that this unit preserves, not an identification of their unrelated entries. It does not re-prove the signed-unit determinant or construct a compatible real metric.

## What the outputs mean

- `P`, `X` and `slotCutRanks` give the literal endpoint cut ranks from exact integer annihilator equations. The script compares the computed cut kernels to the documented port bases in each physical slot. It applies the frozen map to these original source cuts and checks the opposite target-annihilator equations. For the image `J_S` of the original source cut, the full target cut has free defect of rank 38, 6, or 26 for `U`, `W`, or `I`, respectively. Freeness uses the previously established integral unit and the primitivity of its source cut, not only the displayed rational rank.
- The endpoint sums `P_U+P_W` and `X_U+X_W` are primitive with ranks 212 and 230. Integral unit pivots verify the sums, not just the individual cut kernels. The free defect sequence has ranks 26, 38+6 and 18; the rank-26 injection has zero `W` component.
- `mixed` checks `J_U∩X_W` and `J_W∩X_U`. The first is `J_I`; the second is `X_I`, so `X_I` is contained in `J_W`. This does **not** make `J_I` equal to `X_I`: their quotient is free of rank 26. The mixed constraints have maximal-rank minors with gcd 1 (`-3,-4` and `-25,25,4`), so the corresponding mixed sums are primitive. Modular pivot selection only locates candidate minors; their displayed determinants are evaluated over the integers.
- The small witness in `I` is an actual target-meet vector paired to 1 by an integer detector that vanishes on `J_I`. Its raw coordinates are indexed by `(physical slot, local raw coordinate)`. The detector is given in the verifier’s literal `X_I` basis, not in unmarked ambient coordinates.

An **ordinary reduction** means the image of one of these fixed integral sublattices in the reduction of its original endpoint. Primitivity of the relevant sums is what lets the corresponding meets be computed on those reduced images. Separately, the checked primitive constraint images show that the kernel of each **same pinned named equation matrix** after reduction is the reduction of its integral kernel. This is a calculation for these exact presentations, not a rule that fresh kernels always commute with reduction, a fresh choice of comparison at each modulus, or a test of another carrier. The full literal `I` target still has the free rank-26 defect: its quotient by the ordinary image has length `26h` modulo `p^h` at every prime `p`.
