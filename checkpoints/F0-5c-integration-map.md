# Concurrent F0.5c integration map

**Status:** coordination and mathematical crosswalk, not PR approval. Inspected branch heads and the principal latest checkpoints; the full PR diffs, historical catalogue, and all external references have not been independently reviewed. The branches remain independent, and none establishes GP.

| PR | Inspected branch snapshot | Role |
|---|---|---|
| [#3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/3) | [88400d0](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/88400d0e95c3800d97d83afad546e4b0289fa3ad) | 500-route catalogue and first Kummer-character saturation study |
| [#6](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/6) | [fa8472d](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/fa8472d9943bc898be7a8ba724b2d5cbdc7218ac) | Kummer contraction, coherent defects, ramified transverse cohomology and trace-dual weight-changing maps |
| [#7](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/7) | [25d2644](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/25d2644128e9179baef38a6d924cbbde7a47dcf0) | Capacitary leaves, hypergeometric transformations, open tubes and full connection transport |

All three PRs were reported open and nonmergeable at the initial inspection. Their newer heads were inspected; the final API mergeability state was pending. Their file lists include shared documentation and historical consequence files; blindly applying their diffs could overwrite more recent main-branch edits. These pinned links preserve provenance without making a merge decision.

## Overlap and genuinely distinct contributions

- The Kummer Wronskian/denominator bound in A2/A4 of the branch's initial note overlaps main AD1–4, CJ2–4 and NF1–3. Main should retain its existing quotient/height normalizations and link the explicit Kummer contraction as a geometric realization, not count another abc proof.
- [A2 coherent defects](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/df00ca865e5bc03ecfa793df582568ce9cf29cb2/checkpoints/F0-5c-A2-coherent-defects.md) adds actual Frobenius chain maps. Main Chapter 29 gives separate higher-layer and scalar/Witt obstructions. They are complementary; a contractible augmented graph alone does not improve the transverse slope.
- [A3 ramified transverse](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/df00ca865e5bc03ecfa793df582568ce9cf29cb2/checkpoints/F0-5c-A3-ramified-transverse.md) explicitly uses main Chapters 24 and 30, gives a noncontractible reduced-vs-pullback cone and exact trace/different accounting. Its tame cancellation consumes the different. Chapter 34 gives a stronger independent slope theorem for the *original* codifferent, and the exact norm obstruction for all direct linear maps from it. Neither gives positivity of the corrected transverse quotient. These results belong in one coordinated Kummer track.
- The [capacitary branch's B3 checkpoint](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9ae2fcb513aa83906d4f5a48e2aecb8dbbee477c/checkpoints/F0-5c-B3-open-continuation-tubes.md) is not redundant with Chapters 18–30/34. It improves actual open adelic tube capacities for a common transcendental germ, but its certified domains still have negative total degree; its individual-argument pullback obstruction requires actual continuation with cancellation beyond those domains. Keep this as an independent route; do not identify its positive *increment* with the positive absolute degree required for algebraicity.

- The newer [A4 note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fa8472d9943bc898be7a8ba724b2d5cbdc7218ac/checkpoints/F0-5c-A4-trace-dual-weight.md) independently proves the exact same norm minimum as TN2 for the rational transverse line (A21). This is concrete redundancy: consolidate the general statement in Chapter 34, retaining the branch's provenance and its distinct bounded trace section, corrected-cohomology maps and linear-height multiplier obstruction. Do not count the common minimization as two separate breakthroughs.
- The newer [B4 note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/25d2644128e9179baef38a6d924cbbde7a47dcf0/checkpoints/F0-5c-B4-full-connection-transport.md) constructs full rank-two connection transport on wider open tubes at odd primes dividing the denominator. Its logarithm obstruction for rational scalar extractions complements, but is not identical to, the general primitive Cartier test in Chapter 38. The next viable germ must eliminate the offending logarithmic dependence without losing A-analyticity or the net capacity gain. Neither new branch result closes GP; both still need independent review.

## Recommended integration sequence

1. Ask the maintainer to authorize a review-and-merge sequence. Prepare fresh focused PRs based on current main, retaining the pinned provenance. First bring in the strategy catalogue and Kummer saturation note, avoiding duplicate checkpoint IDs; then the A-series notes/tests; then the B-series notes/tests. Keep the 500-route catalogue exploratory, not a list of established implications.
2. Resolve documentation conflicts by incorporating new mathematical links into current main, not replacing it with the older branch versions. Do not copy removed applications back into the plan accidentally. Review all changed mathematical statements and scripts, execute sanitized exact checks in isolation, record discrepancies, and refresh the status ledger before approval.
3. Divide ongoing work: Kummer branch handles genuinely new weight-changing maps and derived defects (must satisfy TN2 and the A3 tame cancellation test); capacity branch handles new common analytic continuation beyond individual pullbacks; main maintains shared slope theory, number-field transfers, effective moduli, twisted Habiro and spectral foundations. Cross-link new results before pursuing a duplicate route.

No PR was approved or merged in preparing this map. The maintainer's workflow still requires explicit approval for merging. Independent review and Lean verification remain pending.

## Consolidation performed

The selected branch checkpoint files and scripts have now been copied into main, with the duplicate A21 proof replaced by the canonical TN2 reference. The [parallel archive](F0-5c-parallel-research.md) records the imported pinned snapshots (including A5 and B5), scope and crosswalk. Old shared documentation and application changes were excluded; outstanding PRs have not been approved, merged or closed. The full imported proof suite and tests still require independent review. This main-branch integration was authorized as a research-record consolidation, not acceptance of every branch claim.

## Final administrative disposition

See the [parallel archive](F0-5c-parallel-research.md) for the final snapshots through A6 and B6. The original PRs #3, #6, #7 are superseded by direct selective integration, with no mathematical approval implied. Issues #2, #4, #5 concern delivery of bounded exploratory checkpoints, not solution of their open parent theorem. Future research should start from current main and the master plan rather than reopening stale conflicting diffs.
