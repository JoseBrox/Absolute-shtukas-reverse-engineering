# Concurrent F0.5c integration map

**Status:** coordination and mathematical crosswalk, not PR approval. Inspected branch heads and the principal latest checkpoints; the full PR diffs, historical catalogue, and all external references have not been independently reviewed. The branches remain independent, and none establishes GP.

| PR | Inspected branch snapshot | Role |
|---|---|---|
| [#3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/3) | [88400d0](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/88400d0e95c3800d97d83afad546e4b0289fa3ad) | 500-route catalogue and first Kummer-character saturation study |
| [#6](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/6) | [df00ca8](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/df00ca865e5bc03ecfa793df582568ce9cf29cb2) | Kummer contraction, coherent defects and ramified transverse cohomology |
| [#7](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/7) | [9ae2fcb](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/9ae2fcb513aa83906d4f5a48e2aecb8dbbee477c) | Capacitary leaves, hypergeometric transformations and open tubes |

All three PRs were reported open and nonmergeable at inspection. Their file lists include shared documentation and historical consequence files; blindly applying their diffs could overwrite more recent main-branch edits. These pinned links preserve provenance without making a merge decision.

## Overlap and genuinely distinct contributions

- The Kummer Wronskian/denominator bound in A2/A4 of the branch's initial note overlaps main AD1–4, CJ2–4 and NF1–3. Main should retain its existing quotient/height normalizations and link the explicit Kummer contraction as a geometric realization, not count another abc proof.
- [A2 coherent defects](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/df00ca865e5bc03ecfa793df582568ce9cf29cb2/checkpoints/F0-5c-A2-coherent-defects.md) adds actual Frobenius chain maps. Main Chapter 29 gives separate higher-layer and scalar/Witt obstructions. They are complementary; a contractible augmented graph alone does not improve the transverse slope.
- [A3 ramified transverse](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/df00ca865e5bc03ecfa793df582568ce9cf29cb2/checkpoints/F0-5c-A3-ramified-transverse.md) explicitly uses main Chapters 24 and 30, gives a noncontractible reduced-vs-pullback cone and exact trace/different accounting. Its tame cancellation consumes the different. Chapter 34 gives a stronger independent slope theorem for the *original* codifferent, and the exact norm obstruction for all direct linear maps from it. Neither gives positivity of the corrected transverse quotient. These results belong in one coordinated Kummer track.
- The [capacitary branch's B3 checkpoint](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9ae2fcb513aa83906d4f5a48e2aecb8dbbee477c/checkpoints/F0-5c-B3-open-continuation-tubes.md) is not redundant with Chapters 18–30/34. It improves actual open adelic tube capacities for a common transcendental germ, but its certified domains still have negative total degree; its individual-argument pullback obstruction requires actual continuation with cancellation beyond those domains. Keep this as an independent route; do not identify its positive *increment* with the positive absolute degree required for algebraicity.

## Recommended integration sequence

1. Ask the maintainer to authorize a review-and-merge sequence. Prepare fresh focused PRs based on current main, retaining the pinned provenance. First bring in the strategy catalogue and Kummer saturation note, avoiding duplicate checkpoint IDs; then the A-series notes/tests; then the B-series notes/tests. Keep the 500-route catalogue exploratory, not a list of established implications.
2. Resolve documentation conflicts by incorporating new mathematical links into current main, not replacing it with the older branch versions. Do not copy removed applications back into the plan accidentally. Review all changed mathematical statements and scripts, execute sanitized exact checks in isolation, record discrepancies, and refresh the status ledger before approval.
3. Divide ongoing work: Kummer branch handles genuinely new weight-changing maps and derived defects (must satisfy TN2 and the A3 tame cancellation test); capacity branch handles new common analytic continuation beyond individual pullbacks; main maintains shared slope theory, number-field transfers, effective moduli, twisted Habiro and spectral foundations. Cross-link new results before pursuing a duplicate route.

No PR was approved or merged in preparing this map. The maintainer's workflow still requires explicit approval for merging. Independent review and Lean verification remain pending.
