# CP-S04 — Standalone IR77 transport, scoped review and strengthened estimates

**Historical review checkpoint.** The original branch review is retained here; its revised proof is now selectively integrated by [CP-S05](CP-S05-IR77-79-reviewed-transfer.md).

**Scope:** BN-01, BN-02, BN-09, BN-11; Support review of the independent all-lines experiment, at the maintainer's explicit request. Main starting pin ffcbb5ce06dc9b6d677cad3ab1ce781c38e8ea96. Reviewed independent pin [270534f](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/270534f7fbd422b7e55f006fb1e8a28285e9fc56), original IR77 blob d78e9d551c859bf4b50ffc9f033f729ce50d2488. Review-only branch research/support-IR77-transport based on that exact independent revision, so the changes can be reviewed as a focused patch. Do not treat it as a new independent experiment or a change to the operative mailbox.

## Mathematical results

* [IR77-U](../research/independent/79a-uniform-transport.md) consolidates the growing-variable matrix construction into a standalone lemma, with the exact common indexed list refinement, full ring transition, cleared Hermite matrices, simulation-prime congruences, buffered repairs, joint height and two simultaneous rank estimates. All constants in its sufficient-cost estimates are fixed before the varying fields. Its §8 supplies the uniform geometric witnesses/probes/certificate on the specified external inputs. It does not invoke a fixed-parameter theorem with growing parameters.
* [Revised IR77](../research/independent/79-growing-degree.md) replaces the old §§2–4 by the interface to that complete proof, fixes the order of the scale/aperture constants, explicitly retains the marked-line metric conventions, and incorporates the smaller midpoint correction.
* [IR77 review and R77-A–C](../research/independent/79b-transport-review.md) proves the quadratic generator overhead, halved curvature error, and optimal-order limitation of the current sufficient-cost parameter template. In particular adjusting its constants or optimizing its existing generator count alone cannot reach a polylogarithmic field cost.

**Important technical corrections and qualifications.** The node count is independent of T; the degree/mask/repair schedule fixes a single common refinement with log length O_instance(1+log(2T)). The cleared reverse paths are scalar multiples of inverse matrices, not necessarily inverses at simulation primes. No unit condition on the common multiplier is used there. Congruence of repaired permutation layers holds on every refined index, even on an unmatched boundary copy, because offsets are removed by exact inverse permutations. Formal labels remain distinct even if their values coincide. The final central label has scalar one. The two discrepancy bounds are genuinely simultaneous via a literal common initial matrix. The uniform geometric proof fixes the exceptional locus before the field and the generator count. The later certificate-prime limit takes place separately for each fixed instance.

## Reproduction

The independent earlier checker was rerun for this revision with Python 3.13.5, SymPy 1.14.0, assertions enabled:

    python3 -B computations/CP-S04/check_ir77_review.py

Source git blob 5006ba2ebe5f2be26dbc0c379e69404117c0e267, SHA-256 2435f0dbf3a9f0148803c28b2dbd15f1ed58270e7685879f18cb015a084284ce. Published bytes exactly match the locally executed checker. Exact output: [check_ir77_review-output.txt](../computations/CP-S04/check_ir77_review-output.txt).

Additional independent small-model checks use the exact same JavaScript function executed in the available JS runtime, with integer arithmetic in safely represented ranges. No dependencies:

    node computations/CP-S04/check_transport_refinement.js

[Source](../computations/CP-S04/check_transport_refinement.js) · [Output](../computations/CP-S04/check_transport_refinement-output.txt).

The checks cover the omitted-root degree bounds, balanced cyclic monomial splitting, stacked rank models, exact rational Hermite matrices including nonunit-cleared inverses, Taylor congruences and row identities, certified Euclidean distance bounds, symbolic repeated-list bijections, whole-list buffered repair congruences, discrepancy composition and simultaneous common-quotient ranks. We do not add unlike counts into an assertion of a single number of mathematical theorems or certificates. They are exact finite checks of the interfaces, not an end-to-end high-dimensional arithmetic-tensor test and not a proof of an asymptotic inequality.

## Proof status and decisive dependencies

This is a scoped independent mathematical consolidation of the conditional transport argument. It does not independently establish the external [W] polarization, packet and line lemmas, [V] geometric witnesses and canonical-twist input, [ACH] Theorem A.1, the global tensor functional, or their full Lean verification. All exact source pins and hypotheses are listed in the proof and review, including the distinction between the local packet inputs and the global adelic comparison. The inherited IR48/49 logarithmic transfer remains in the conditional application. No final Diophantine inequality is assumed as a premise in these deductions.

The revised IR77.1 remains a proposed conditional all-field theorem. It does not pass BN-11: the subpower degree loss is not polylogarithmic, no effective exceptional equations or constants are established, and the sharp discriminant term and actual absolute-shtuka identification are open. R77-C shows why a new architecture is required for the quantitative improvement.

**Recommended next independent checks:** audit the actual external tensor-functional proof (particularly [ACH] A.1 and [W] §§9–10), and the complete geometric witness and boundary/toroidal transfer inputs. Separately seek an alternative transport that permits many independent arithmetic directions before building the two large alphabets, or reduces the exponentially costly packet parameter. No edit to main, operative mailbox assignments, other specialist branches, gate promotion or PR approval/merge.
