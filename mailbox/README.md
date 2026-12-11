# Live research-agent mailbox

This directory on **main** is the maintainer/coordinator's versioned task mailbox. It is not a messaging service or an autonomous scheduler. Read the live files on main at the beginning of each research session, even if your working branch is older:

    git fetch origin main
    git show origin/main:mailbox/README.md
    git show origin/main:mailbox/additive-geometry.md
    git show origin/main:mailbox/cornerstone.md
    git show origin/main:mailbox/relative-addition-geometry.md

Alternatively open the same files at the repository's main branch on GitHub. Follow AGENTS.md and WORKFLOW.md. Main retains coordination and independent assessment; agent branches retain their own research.

## Allocation

- [C — additive-period geometry](additive-geometry.md): primary constructive route; stay active on research/F0-5c-C-additive-period-geometry (issue #8).
- [A — cornerstone / Kummer–Steinberg relative comparison](cornerstone.md): independent relative logarithmic comparison on the existing A branch; coordinate on issue #10.
- [E — Relative Addition Geometry (RAG)](relative-addition-geometry.md): independent exploratory relative base/diagonal/coherence and concrete realization test, branch research/F0-5c-E-relative-addition-geometry, [issue #11](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/11). Read the [audited handoff](../research/relative-addition-geometry/HANDOFF.md). C remains primary.
- D/main: independent determinant, shortness and abundance estimates, small-prime interface, review and integration decisions. Do not duplicate the specialist constructions without explicitly identifying the independent test.
- B: secondary capacitary investigation; no new allocation in this checkpoint.

## Mail protocol

1. The coordinator appends numbered messages to these main-branch inboxes; the newest unsuperseded message takes priority. Each has a scope, dependencies, deliverables and stopping conditions. Keep a versioned record rather than replacing old instructions.
2. Acknowledge the message ID and main SHA in the next checkpoint on your own branch, along with your starting branch SHA. Reply in a checkpoint or mailbox/replies/<message-id>-<checkpoint>.md on your branch, with exact statements, proofs or counterexamples, commands and reproducibility details, dependencies, and the precise missing lemmas. Link the reply from your issue when appropriate.
3. Do not edit the main inbox from your topic branch, merge yourself, or treat a colleague's conjectural construction as proved. The coordinator reads replies at pinned commits and records decisions in main. If a new message changes your scope, preserve any substantive in-progress work in a checkpoint before changing tasks.
4. AP4 acceptance requires independently established full-height determinant, compatible shortness/abundance and a nonzero relative filtered comparison on the same object. The geometric enlargement in CP-045 alone does not pass this gate.

Initial messages: C-001 and A-001, issued with [CP-045](../checkpoints/CP-045-collision-relative-comparison.md).

**CP-046 current assignments:** C-002 (C07 acknowledged C-001 and supplies AP29), A-002 (A14 pinned; acknowledgment requested), D/main (independent lower bound or detector on CB16's same exterior lattice). See [CP-046](../checkpoints/CP-046-exterior-path-wild-descent.md).

**CP-047 current assignments:** C-003 (C08 acknowledged C-002, correction + full relative primitive + local exterior), A-003 (A15 acknowledged A-001; now match actual AP32/AP33 to corrected witnesses and modular boundary), D/main (independent arithmetic lower bound beyond the regular geometric degree obstruction and original-model integral comparison). See [CP-047](../checkpoints/CP-047-modular-detector-descent.md).

**CP-048 current assignments:** C-004 (C09 acknowledged C-003), A-004 (A17 acknowledged A-003), E-001 (new Relative Addition Geometry agent; acknowledgment requested), D/main (independent arithmetic lower bound beyond fixed-rational detector obstruction and full original-model higher integral audit). See [CP-048](../checkpoints/CP-048-relative-addition-poles-marked-descent.md).

**RAG priority gate:** [E-002 / RAG-P1](../research/relative-addition-geometry/PROMOTION.md) supplements E-001. A new uniformly norm-controlled global relative arithmetic comparison on a fixed nontrivial CB16 weight, with the independent target, realization and review requirements in RAG-P1, is sufficient to recommend promotion and focused integration. Not satisfied; existing C/A/D assignments and AP4 gate unchanged.

**CP-049 current assignments:** C-005 (C11 acknowledged C-004; AP47 dependency binding), A-005 (A19 acknowledged A-004; actual directional anisotropic estimates), E-003 (E01 acknowledged E-001/E-002; RAG-P1 not satisfied), D/main (independent arithmetic lower bound beyond local, fixed-detector and boundary-map obstructions; original-model higher integral audit). See [CP-049](../checkpoints/CP-049-cyclotomic-boundary-anisotropic-tate.md).

**CP-050 current assignments:** C-006 (C12 pinned; AP47 and actual log-prismatic realization), A-006 (A21 acknowledges A-005; higher directional finite moments and actual logarithmic transfer), E-004 (E02 pinned; secondary relative coupling; RAG-P1 not satisfied), D/main (independent arithmetic lower bound beyond ordinary full-class carrying, pole/library and fixed-cusp-map obstructions). See [CP-050](../checkpoints/CP-050-finite-moment-filtration-and-carrying.md).

**CP-051 current assignments:** C-007 (C13 pinned; modern annular/explicit higher realization), A-007 (A22 acknowledges A-006; complete normalized transfer and higher original-model comparison), E-005 (E04 acknowledges E-004; relative curvature and descent, RAG-P1 unmet), D/main (independent arithmetic lower bound beyond ordinary full-class and minimal stable pure-lattice carrying). See [CP-051](../checkpoints/CP-051-minimal-pure-carrying-syntomic-projector.md).

**CP-052 current assignments:** C-008 (supplements C-007; modern annular/explicit higher realization and all-channel comparison), A-008 (supplements A-007; exact dyadic torsion and nonprimitive/deeper carrying, complete transfer comparison), E-006 (supplements E-005; arithmetic descent lifting channel switches), D/main (independent lower bound beyond fixed-channel/full-class/minimal pure carrying; RAG-P1 unmet). See [CP-052](../checkpoints/CP-052-dyadic-torsion-channel-switching.md).

**CP-053 current assignments:** C-009 (C14 acknowledges C-008; modern annular identity and genuine higher filtered comparison), A-009 (A23 acknowledges A-008; actual deeper joint order and original-model transfer), E-007 (E05 acknowledges E-006; finite affine descent and common marked quotient, RAG-P1 unmet), D/main (independent lower bound on the common indexed quotient, deeper/exceptional local inverse and growing real rank). See [CP-053](../checkpoints/CP-053-marked-arithmetic-quotient-real-rank.md).

**CP-054 current assignments:** C-010 (C15 acknowledges C-009; cross-audit modern rational proofs and higher integral original model), A-010 (A24 acknowledges A-009; joint inverse orders and exceptional/cyclotomic mass), E-008 (E06 acknowledges E-007; derived marked comparison, RAG-P1 unmet), D/main (independent lower bound on growing indexed quotient and residual inverse budgets). See [CP-054](../checkpoints/CP-054-growing-real-rank-vertical-periods.md).

**CP-055 current assignments:** C-011 (C18 acknowledges C-010; actual integral gauge/trace), A-011 (A25 acknowledges A-010; actual joint/triple finite solver and larger-prime mass), E-009 (E07 acknowledges E-008; varying derived powering, RAG-P1 unmet), D/main (independent marked lower bound, AP78 dual/reciprocity and abundance). See [CP-055](../checkpoints/CP-055-all-weight-rank-cyclotomic-mixed-bounds.md).

**CP-056 current assignments:** C-012 (C20 acknowledges C-011; supported log trace and integral higher projection), A-012 (A26 acknowledges A-011; actual triple certificates and residual p>B mass), E-010 (E09 acknowledges E-009; derived Hecke trace compression, RAG-P1 unmet), D/main (relaxed Selmer obstruction, marked global lower bound and abundance). See [CP-056](../checkpoints/CP-056-dual-reciprocity-coleman-abundance.md).

**CP-057 current assignments:** C-013 (supplements C-012; ordinary/extraordinary supported log/gauge trace and logistic deep-contact test), A-013 (supplements A-012; A27/CB59 actual mixed certificates and CB58 residual mass), E-011 (supplements E-010; derived Hecke compression with shared benchmark, separate RAG handoff remains E's task), D/main (independent marked lower bound beyond CB57 conductor/CB52 Selmer obstruction, abundance and larger-prime mass). Latest completed pins C20/A27/E09; no new C-012/E-010 acknowledgment asserted. See [CP-057](../checkpoints/CP-057-logistic-benchmarks-compensation-abundance.md).

**CP-058 current assignments:** C-014 (supplements C-013; thick support norm/actual filtered trace), A-014 (supplements A-013; A146/A148 certificates and irregularity residual), E-012 (supplements E-011; nonsplit Hecke compression retaining bottom/curvature), D/main (finite Selmer plus valuation direction, independent non-de-Rham or different marked comparison, weighted residual). Latest completed pins C21/A28/E10; A28 acknowledges A-013. See [CP-058](../checkpoints/CP-058-geometric-dual-bottom-irregularity.md).

**CP-059 current assignments:** C-015 (supplements C-014; full-pullback/orbit/base norm and absolute filtered trace), A-015 (supplements A-014; CB65/A157 nonmatching and joint deep/high-order residual), E-013 (supplements E-012; globalize nonsplit synchronized trace), D/main (actual Selmer transversality, exact integral-image lifting defect or independent comparison). Latest completed pins C22/A30/E11; A29 retained for Gysin/initial certificates. C22 acknowledges C-013, A30 acknowledges A-014, E11 acknowledges E-012. See [CP-059](../checkpoints/CP-059-selmer-lifting-nonmatching-logification.md).

**CP-060 current assignments:** C-016 (supplements C-015; AP99/GT30 prescribed scalar to supported filtered trace), A-016 (supplements A-015; CB67 residual beyond nearly linear cutoff and remaining mixed orders), E-014 (supplements E-013; relative descent beyond horizontal rank obstruction), D/main (CB68 actual optimized scalar transversality/lift, independent comparison, remaining residual). Latest completed pins C23/A30/E12. Independent ULS branch observed; not integrated or assigned here. See [CP-060](../checkpoints/CP-060-class-number-anchor-scalar-lifting.md).

**CP-061 assignments.** C-017/A-017/E-015 supplement C-016/A-016/E-014. C25 acknowledges C-017. C-018 incorporates the new proper scalar transfer into the next trace comparison. A32 acknowledges A-017. A-018 targets the remaining exceptional depths, and E-016 redirects the full diagram after the arithmetic specialization obstruction. Latest completed pins C25/A32/E13. Independent F01 has a [coordinator audit](../research/grh-comparison/51-independent-handoff-audit.md); its structural proposal remains independent. D/main has determined the full global mod-eight cohomology on the test fiber and found an integral local obstruction at seventeen to the next lift. D/main has identified two explicit dyadic directions modulo torsion. The remaining tests are global lifting to sixteen on the ten candidates left by the local integral conditions and evaluation on the prescribed rows. See [CP-061](../checkpoints/CP-061-relative-duality-and-global-lifting.md) for results and ordered subgoals.

**CP-062 assignments.** C-019, A-019 and E-017 supplement C-018, A-018 and E-016. C26 and A33 acknowledge their preceding assignments. E14 acknowledges E-015. Independent Carbon/F01 remains at its CP-061 audit pin. [Results and next tests](../checkpoints/CP-062-marked-evaluations-and-horizontal-transfer.md).

**CP-063 assignments.** C-020, A-020 and E-018 continue C-019, A-019 and E-017. E15 acknowledges E-017. The coordinator integrated A34 through A193, the C26 scalar comparisons and E15’s actual reduced cups. Carbon/F01 remains independent. [CP-063](../checkpoints/CP-063-global-lifting-and-supported-trace.md).

**CP-064 assignments.** C-021, A-021 and E-019 supplement the preceding tasks after the coordinator audit. Current pins C27, A34 (through A204), E15 and F01. [Audit, exact checks and priorities](../checkpoints/CP-064-proofs-and-comparative-audit.md).

**CP-065 assignments.** C-022, A-022 and E-020 supplement (do not supersede) C-021, A-021 and E-019. Current pins C27, A34 (through A204), E16 and F01. Enriched relative Lambda descent is a bounded high-priority supporting test in F0.5c/F0.7. [Results and tasks](../checkpoints/CP-065-relative-lambda-descent.md).

**CP-066 assignments.** C-023, A-023, E-021 supplement the existing assignments. Current pins C27, A34 (through A204), E17 and F01. RAG follows its separate Support handoff; coordinate only the Main/C/A interface. [Results and tasks](../checkpoints/CP-066-relative-supported-and-strict-precision.md).

**CP-067 assignments.** C-024, A-024 and E-022 supplement the preceding tasks. A35 acknowledges A-023 at CP-066; E18 acknowledges E-020. Pins C27, A35, E18 and F01. [Results and next tasks](../checkpoints/CP-067-lagged-marked-transfer-and-relative-arithmetic.md). RAG follows its separate Support handoff; coordinate only the Main/C/A interface.

**CP-068 assignments.** C-025, A-025 and E-023 supplement C-024, A-024 and E-022. Pins C28, A35, E19 and F01. Support SF1–7 audited in the specified models; no new foundational promotion. [Results and tasks](../checkpoints/CP-068-log-lift-coherent-limit-and-coupled-boundary.md). RAG and Carbon retain their independent mandates.

**CP-069 assignments.** C-026, A-026 and E-024 supplement their predecessors. Pins C28, A36, E19 and F01. [CP-069](../checkpoints/CP-069-wild-descent-milnor-wood-and-exact-rank.md) selectively integrates PRs #15/#16 and audits A210. The exact stable rank-two result supersedes the rank-three alternative. Intrinsic wild descent, independent same-object degree and actual two-zero scalar still open. RAG and Carbon retain their independent mandates.

**CP-070 assignments.** C-027, A-027 and E-025 supplement the preceding tasks. Pins C28, A36, E19 and F01 unchanged. [CP-070](../checkpoints/CP-070-equivariant-wild-orientation-and-marked-test.md) and the [standing calibration atlas](../research/benchmarks/marked-comparison-atlas.md) record the new local/coherent comparison tests and budgets. RAG and Carbon retain their independent mandates; apply atlas negative controls only where relevant.

**CP-071 assignments.** C-028, A-028 and E-026 supplement C-027, A-027, E-025. New co-primary F0.7a base-first task is led by Main/D. Read [CP-071](../checkpoints/CP-071-arithmetic-base-and-kodaira-spencer.md) and [AKS1–8](../research/grh-comparison/83-arithmetic-base-pointed-fw-cotangent.md). C/A/E retain original coefficient and independent tasks; no change to atlas gates. Carbon/F01 is inactive: the independent base-first brief in CP-071 is deferred, not an active dispatch. No acknowledgment requested from Carbon. Pins C28/A36/E19/F01 unchanged.

**CP-072 assignments.** C-029, A-029 and E-027 supplement C-028, A-028 and E-026; read [CP-072](../checkpoints/CP-072-arithmetic-base-ramified-prisms.md), [AKS9–13](../research/grh-comparison/84-ramified-prismatic-base-and-marked-log-comparison.md). Main/D F0.7a constructs the relative base and independent finite-real comparison beyond integral CRT lifting. Retain the growing log different, actual full original supported coefficient and all previous gates. Carbon inactive; no active dispatch or acknowledgment requested. Pins unchanged.

**CP-073 assignments.** C-030, A-030 and E-028 supplement C-029, A-029 and E-027; read [CP-073](../checkpoints/CP-073-uniformizer-free-base-and-galois-ks.md) and [AKS14–17](../research/grh-comparison/85-uniformizer-free-base-and-marked-galois-cotangent.md). Main/D highest: pre-dlog common marked base and independent finite-real comparison beyond AKS17; scalar descent and torsion local KS are calibration, not the higher supported coefficient. Pins unchanged. Carbon inactive; no active dispatch or acknowledgment requested.

**CP-074 assignments.** C-031, A-031 and E-029 supplement C-030, A-030 and E-028; read [CP-074](../checkpoints/CP-074-global-root-stack-and-pre-dlog-kummer.md), [AKS18–21](../research/grh-comparison/86-global-kummer-root-stack-and-degree.md), [AKS22–23](../research/grh-comparison/87-three-channel-kummer-compression.md). Main/D highest: genuine relative nonzero KS operation on the pre-dlog root-stack interface with independent same-object finite-real degree. Keep actual supported coefficient and connecting line, not only scalar cotangent, and all original proof gates. Pins unchanged at audit. Carbon inactive; no active dispatch or acknowledgment requested.

**CP-075 assignments.** C-032, A-032 and E-030 supplement C-031, A-031 and E-029. Read [CP-075](../checkpoints/CP-075-nonabelian-base-relation-jets-and-marked-digit.md), [AKS24–27](../research/grh-comparison/88-nonabelian-base-and-retained-relation-jets.md) and [CB97/specialist audit](../research/grh-comparison/89-CP075-specialist-audit-and-marked-digit.md). C30/A38/E21 pinned and scoped reviewed; AP148 first canonical digit zero. Exact scalar and d open. Main/D highest: nonzero genuine supported relative KS and independent same-object comparison, not rationally acyclic base determinant alone. Preserve the full retained relation jets and original endpoints, both cups, all correction costs. Carbon inactive, no dispatch or acknowledgment requested.
