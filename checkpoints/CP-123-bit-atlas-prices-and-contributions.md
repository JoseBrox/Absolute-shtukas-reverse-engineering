# CP-123. Integral bit overlap, dyadic prices and contribution review

18 December 2026 · Main/D · D-019 · Baseline `a1f3f5c73c7434c8e8534b1435222e2f887a1ea6` · F0.7a / F0.7b / P2-A2

1. **CP123-B:** [Common bit atlas](../research/intrinsic-comparison/common-bit-atlas.md). All three sixteen-letter frames use the same four bit flags on an integral lattice sequence. Within-frame tests survive at each fixed depth and prime; unrestricted mixed comparisons and the common total price remain open.
2. **CP123-P and CP123-D:** [Logistic bound](../research/intrinsic-comparison/sharp-two-packet-price.md) and [dyadic witness](../research/intrinsic-comparison/dyadic-two-packet-price.md). The coefficient for mixed ordered columns decreases first to $1/(2\log 2)$ and then below $0.56105$. These are scalar sharpness results inside the comparison argument, not optimality of the mixed arithmetic price. The exact dyadic certificate ran successfully.
3. **PR #57, artuskg**, head `6deaeaf9a1655b923f0ba33370a0180f9d9059f5`. Adopt the [conditional row-entropy note](../research/intrinsic-comparison/serious-row-entropy.md) on its stated support restriction. Independent paper review checked separation, local fair coupling, posterior centering and stopping; the six-coordinate restriction is assumed, not concluded. The general product implication still needs its separate label-entropy hypothesis. [CP123-S](../research/intrinsic-comparison/affine-cube-unit-cosets.md) adds an elementary fibre bound in terms of valuation variation, including an unconditional fixed S-unit coset case. No independent Lean run.
4. **PR #58, artuskg**, head `d77c46e73c8368bdf483022ecc551b1c08974df0`. Adopt the [finite-jet and rectangle dossier](../research/intrinsic-comparison/si-fixed-site-rate-one/README.md) with its source attribution. The current head distinguishes supremal rate one from finite attainment and does not claim optimal finite rectangular sizes. The checksum list and exact checker reproduced both determinant pairs modulo $1\,000\,003$ and their duplicate-row zero controls. A second implementation independently reproduced the determinant residues. The [uniform jet extension](../research/intrinsic-comparison/si-fixed-site-universal-jets.md) gives the same maps over $\mathbf Z[1/2]$ and treats characteristic two separately. This does not certify external Lean sources not included in the repository or establish a native placed-array comparison.

Both contributions are reproduced or adapted under the credited CC BY 4.0 sources. This checkpoint records selective integration into main, not a GitHub merge or closure of either PR.

## Mixed-frame and Witt follow-ups

1. **CP123-C:** [Mixed comparable chains](../research/intrinsic-comparison/mixed-bit-chains.md) admit bit-mask separators and retain their split increment law. This controls one chain, not interactions of unrelated paths.
2. **CP123-M:** [Disjoint parity support](../research/intrinsic-comparison/disjoint-parity-sheets.md) permits genuinely mixed-frame row tests with the original all-prime two-packet comparison. On each range of the sufficient criterion, 481 of 643 physical marks are available. The included exact enumeration reproduces these counts, not the arithmetic limit.
3. **CP123-G:** [Mixed shear](../research/intrinsic-comparison/mixed-price-gauge.md) realizes a prescribed weighted log-index cost, including infinite cost, without changing the individual frame or single-chain readings. This is a counterexample to an inference, not to the existence of a better joint geometry.
4. **CP123-Q:** [Mass criterion](../research/intrinsic-comparison/quadratic-column-regime.md) gives the quadratic price even for two active packets under a test on the mean column fractions. A two-column control separates scalar optimality from arithmetic sharpness.
5. **CP123-W:** [Growth-graded Witt comparison](../research/intrinsic-comparison/witt-length-grades.md) gives split normalization and exact Smith convolution; [natural ungraded retractions](../research/intrinsic-comparison/witt-natural-retractions.md) have sharp low-weight denominators. These are native coefficient operations, not a reconstruction of actual placed Frobenius on every mixed row.

## Next steps

1. Test mixed paths, nonbit pairings and total prime-depth loss on the actual overlapped lattices.
2. Connect those same labels to normalized Witt operations without identifying away finite-real obstructions.
3. Keep the two artuskg applications as distinct calibration tracks and state each remaining assumption where it is used.
