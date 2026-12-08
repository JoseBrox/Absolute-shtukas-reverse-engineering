# Parallel F0.5c research — consolidated checkpoint archive

**Integration status:** selected mathematical checkpoint files and their companion scripts from PRs #3, #6 and #7 are preserved on main. This is a research-record consolidation, not approval of every theorem, a merge of the old PR trees, or a claim that the global estimate is proved. Shared older README/plan/application changes have deliberately not been imported. The imported proofs retain their branch status and original execution reports; the complete suite and external citations have not been independently re-audited.

## Provenance and reading order

| Source | Pinned snapshot | Contents |
| --- | --- | --- |
| [PR #3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/3) | [88400d0](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/88400d0e95c3800d97d83afad546e4b0289fa3ad) | [500-route catalogue](CP-010-ranking.md), [Kummer saturation](CP-010-kummer-character-positivity.md) |
| [PR #6](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/6) | [9f1b4d1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/9f1b4d152d091a483b05c3e726c185f45001854d) | [A1](F0-5c-A-kummer-frobenius.md), [A2](F0-5c-A2-coherent-defects.md), [A3](F0-5c-A3-ramified-transverse.md), [A4](F0-5c-A4-trace-dual-weight.md), [A5](F0-5c-A5-sparse-crossed-products.md) |
| [PR #7](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/7) | [3d93f5c](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/3d93f5c28529351e1777bcc432b577bec9058fa0) | [B1](F0-5c-B-capacitary-leaf.md), [B2](F0-5c-B2-multicoordinate-leaves.md), [B3](F0-5c-B3-open-continuation-tubes.md), [B4](F0-5c-B4-full-connection-transport.md), [B5](F0-5c-B5-mirror-normalized-frobenius.md) |

The catalogue's priorities are heuristic and may be stale; do not treat them as 500 proved or independently audited routes. The main manuscript and STATUS.md remain the canonical statement ledger. CP-010 in the main chronological sequence is still the separate arithmetic-differential checkpoint; these catalogue filenames identify historical parallel work, not new sequential checkpoint numbers.

## Consolidated mathematical crosswalk

- GP3 (Chapter 16) is the general fixed-map obstruction; the K7 alternative argument in the original Kummer note is explicitly a special case, not an additional breakthrough.
- KS1 (Chapter 30) contains the general character degree calculation; TN1 (Chapter 34) is the stronger source-slope theorem without Kummer hypotheses. The original Kummer note retains its additional specialization, index and Fermat-cover calculations.
- TN2 (Chapter 34) is the canonical trace-norm minimum. A21 in the imported A4 note now cites its proof rather than repeating the common argument. The pinned original A4 file retains the independently developed proof. A4's bounded integral trace-one section, corrected-cohomology maps and multiplier obstruction are distinct.
- A2's coherent chain maps, A3's noncontractible specialization cone, and A5's inertia-selective partial traces and sparse crossed-product bounds are retained as separate research results. A3's tame correction removes the tame different; A5 gives smallness only in explicitly restricted cases, not a uniform abc estimate.
- B1–B5 form a distinct capacitary development. The improved open tubes and relative connection transport are not positive *total* adelic degree bounds. B4's rational scalar extraction fails A-analyticity; the main Cartier test in Chapter 38 is complementary. B5 obtains the actual normalized geometric Frobenius by specializing a theorem of Asakura–Hagihara, and tests the integral mirror quotient at its boundary points; this does not prove a global capacity gain.

The original test scripts are preserved under computations/ unchanged. Re-run them only in an isolated environment; the branch authors' reported finite checks are not independent review or formal verification. The consolidation preserves the branch content in main without approving or closing the PRs. Any subsequent changes should be coordinated on the current main base, so the historical import does not overwrite new work.

See the [integration map](F0-5c-integration-map.md) and [master plan](../MASTER_PLAN.md).

## Subsequent A6 integration

The [A6 dense mixing checkpoint](F0-5c-A6-dense-mixing.md) and its companion script are now preserved from [0e01328](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/0e01328cf3f0f08742fcdde703128b5bceb15966). Its actual reduced-base-radical correction has been incorporated into A4 and clarified in A5, with the common A21 proof still consolidated into TN2. Its rank-dependent theorem is not a uniform smallness estimate. The imported A6 computations have not been independently rerun; PR approval remains separate.

## B6 and disposition of the original PRs

The final [B6 checkpoint](F0-5c-B6-nonlinear-cubic-transport.md) and its companion script are preserved from [f564a95](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/f564a95ad3460328a04bc61ebcbfc3e8f02afc9f). It studies nonlinear residue cancellation, a stronger unit-root obstruction using Crew's monodromy theorem, and a cubic isogeny correlation giving a positive-width collar for the full connection matrix, not for the proposed scalar. The arguments and external references remain subject to independent review. The original execution report is preserved; it is not a new independent execution.

The maintainer requested resolution of the three outstanding PRs and their bounded research issues. The disposition is **superseded by selective integration**, not formal mathematical approval. The complete changed-file inventories were compared against main at ca2334e. All substantive research files and scripts of PRs #3 and #6 were already present (with intentional normalization corrections and TN2 consolidation); B6 and its script are the two additional files from PR #7. The older shared documentation and historical application deletions are not reapplied. The three historical heads remain preserved. Closing the bounded issues records delivery of the requested research notes and tests, not completion of F0.5c or a proof of GP.
