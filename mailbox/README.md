# Live research-agent mailbox

This directory on **main** is the maintainer/coordinator's versioned task mailbox. It is not a messaging service or an autonomous scheduler. Read the live files on main at the beginning of each research session, even if your working branch is older:

    git fetch origin main
    git show origin/main:mailbox/README.md
    git show origin/main:mailbox/additive-geometry.md
    git show origin/main:mailbox/cornerstone.md
    git show origin/main:mailbox/relative-addition-geometry.md

Alternatively open the same files at the repository's main branch on GitHub. Follow AGENTS.md and WORKFLOW.md. Main retains coordination and independent assessment; agent branches retain their own research.

## Current index and chat execution

Read [CURRENT.md](CURRENT.md) first for the operative message IDs, scoped review pins and supersessions. The full inboxes preserve history. Explicit maintainer directives prevail; agent suggestions are advisory until adopted. Refresh actual branch heads and dependencies at session start and before publication. The maintainer starts each chat manually; the mailbox does not dispatch running processes. Specialists publish their own checkpoint/reply with exact pins and concise verification status. Support may use its own audit topic branch and reply there; do not routinely upload handoffs into Main's chat. Use the role-specific live message rather than copying an old list of next steps.

## Concurrent coordinator

Use the [live two-team board](two-team-board.md) and [incoming foundations handoff](astra63-team.md). The second coordinator replies on `coordination/astra63-outbox`; Main/D polls that branch during staffing checks and is the sole writer of the acceptance/grant board.

## Historical allocation and branch directory

- [C — additive-period geometry](additive-geometry.md): primary constructive route; stay active on research/F0-5c-C-additive-period-geometry (issue #8).
- [A — cornerstone / Kummer–Steinberg relative comparison](cornerstone.md): independent relative logarithmic comparison on the existing A branch; coordinate on issue #10.
- [E — Relative Addition Geometry (RAG)](relative-addition-geometry.md): independent exploratory relative base/diagonal/coherence and concrete realization test, branch research/F0-5c-E-relative-addition-geometry, [issue #11](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/11). Read the [audited handoff](../research/relative-addition-geometry/HANDOFF.md). C remains primary.
- D/main: independent determinant, shortness and abundance estimates, small-prime interface, review and integration decisions. Do not duplicate the specialist constructions without explicitly identifying the independent test.
- [H — arithmetic Hodge extensions (R1)](arithmetic-hodge-extension.md): independent active F0.7a-H / F0.5c-H, branch `research/F0-7a-H-arithmetic-hodge-extension`, issue [#18](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/18); [onboarding handoff](../research/arithmetic-hodge-extension/HANDOFF.md).
- [D/main — own priority ledger](main-d.md): independent comparisons and common integration.
- [T — inner arithmetic tensor geometry](tensor-geometry.md): dedicated co-primary constructive F0.7b line, branch `research/F0-7b-T-inner-arithmetic-tensor-geometry`, [issue #39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/39); [standing handoff](../research/intrinsic-comparison/HANDOFF.md). Develop genuine multipartite geometry, derived comparisons, native asymptotic spectra and global arithmetic estimates in parallel with actual applications.
- [Support](support.md): bounded independent audits; no branch overwrite.
- [B](capacitary-leaves.md): secondary capacitary investigation, conditional bounded diagnostic only.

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

**CP-076 assignments.** C-033, A-033, E-031 supplement the preceding tasks. Read [CP-076](../checkpoints/CP-076-relative-kummer-ks-compact-support.md), [AKS28–29](../research/grh-comparison/90-relative-kummer-ks-and-finite-boundary.md), [AKS30 / CB98](../research/grh-comparison/91-compact-support-and-jet-determinants.md) and [CB99](../research/grh-comparison/92-integral-local-character-obstruction.md). Pins unchanged. Main/D highest: actual higher supported relative KS and independent compact-support degree, with all conormal, finite correction and free quotient costs. First digit zero; full integral necessary odd/real test does not determine d. Carbon inactive; no active dispatch or acknowledgment requested.

**CP-077 assignments.** C-034, A-034, E-032 supplement the preceding tasks. Read [CP-077](../checkpoints/CP-077-original-moment-ks-root-fixed-duality.md), [AKS31](../research/grh-comparison/93-original-moment-relative-differential.md), [AKS32](../research/grh-comparison/94-full-joint-root-fixed-obstruction.md) and [CB100–101](../research/grh-comparison/95-real-deligne-compact-support-and-second-digit.md). Pins C32 786de5ceed75d419797ecb55705d74933eea3443 (including C31), A39 38837cbedbed69f510e20a604a88840901dfed0c, E22 5e4669d5b3ba542d68cff4d47dda715f05c57f39. Main/D highest: original higher supported relative KS and independent same-object degree on actual compact-support dual; preserve all free quotient, conormal, unit and cup charges. The fixed-fiber full-joint relative H^1 clearing exponent is exactly eight. First digit zero; prescribed mod-four class lifts to 64, second parity equivalent to F7 lift on A39 inputs. Carbon inactive; no active dispatch or acknowledgment requested.

**CP-078 assignments.** C-035, A-035, E-033 supplement the preceding tasks. Read [CP-078](../checkpoints/CP-078-weighted-row-graded-determinant-and-route-audit.md), [AKS33](../research/grh-comparison/96-weighted-row-relative-correction-and-boundary.md), [AKS34–35](../research/grh-comparison/97-graded-tate-determinant-and-small-joint.md), [CB102 and route assessment](../research/grh-comparison/98-exact-global-lifting-algorithm-and-route-assessment.md), [CB103](../research/grh-comparison/99-abundant-precursor-weighted-tail.md). Pins C32 176c62e491d90cd38d90ac1ae793c7f9be85c188, A40 2bd23eb3d395f4c7099839ce9e540430e18863de, E23 ac0b741b75e9f5f0df81be282683fe4566702fcf. Main/D highest: coefficient-valued supported transfer and independent same-object positivity, not further equivalent restatements of the degree deficit. FKM's Tate exponential formula closes the auxiliary matching graded determinant calculation, not a general filtered-gauge theorem. Rank-16 first layer exact relative exponent four; do not substitute it for missing higher terms. First digit zero; actual F7/F9 computation not done. Carbon inactive; no active dispatch or acknowledgment requested.

**CP-079 assignments.** C-036, A-036, E-034 supplement the existing briefs. H-001 launches the independent arithmetic Hodge-extension route, [issue #18](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/18), [handoff](../research/arithmetic-hodge-extension/HANDOFF.md), [AHE0](../research/arithmetic-hodge-extension/00-semistable-integral-lattice-and-size.md). D-001 records Main's own tasks; S-001 is the bounded Support audit, B-013 conditional secondary. Read [CP-079](../checkpoints/CP-079-hodge-extension-launch-and-support-audit.md) for selective integration and corrected hypotheses. Specialist pins unchanged at launch. All future sessions read live inboxes on main, acknowledge message and main SHA and keep own branches. Carbon inactive, no dispatch or acknowledgment requested. All existing gates preserved; AHE-P1 open. No completed actual global lifting, certified Hodge example or independent degree lower bound.

**CP-080 assignments.** C-037, A-037, E-035, H-002, D-002, S-002 supplement earlier briefs. Read [CP-080](../checkpoints/CP-080-breakthrough-interface-audit.md), [AKS36](../research/grh-comparison/100-conductor-marked-descent-and-weighted-transfer.md), [AKS37](../research/grh-comparison/103-marked-pencil-and-tate-hodge-interface.md), [CB104](../research/grh-comparison/101-scalar-schreier-reduction-and-induction.md), [CB105](../research/grh-comparison/102-joint-tail-and-teichmuller-kernel.md), [CB106](../research/grh-comparison/104-explicit-steinberg-primitives-for-massey-correction.md). Scoped latest pins: C 2af09f82614d39a2c0018a20fc90e3b832137346 (C35 calibration started), A adc4c6d2b8c97064f58e08ff07bff316e123d017 (A42), E 5a50d8746fe3d1f175340df58e68ac0acaff4a5b (E25), H e52e55603a0d5b40212d2d13fc8dc38ac2ab4545 (H02). CB106 supersedes large ray-class-first F7 strategy: actual binary primitives explicit, actual local signs/candidate choice remain. RA185's root carrying bits both vanish; not the marked scalar. H Milestone 1 is a review candidate only; Milestone 2 open. Main highest: genuine original supported comparison and independent degree. B-014 conditional, Carbon inactive, F0.8 separate. No PR approval/merge or acceptance gate promotion. Acknowledge messages and current main SHA in branch checkpoints.

**CP-081 assignments.** C-038, A-038, E-036, H-003, D-003, S-003 supplement the earlier briefs. Read [CP-081](../checkpoints/CP-081-prescribed-boundary-zero-and-total-cartier-correction.md), [AKS38](../research/grh-comparison/105-total-cartier-base-linear-and-multiplicative-correction.md), [CB107](../research/grh-comparison/106-prescribed-boundary-independent-replay.md), [H review](../research/grh-comparison/107-hodge-milestone-and-exceptional-pole-test.md). Pins C36/AP181 7bc95ca999f672bbb8e0ff3a3605f090d06f234a, A43 36349a876d18607f906ea2a5fc79bfbfb010cde9, E26 7e6ff83ca03c718f100e364259b7736fd7bf13e4, H03 c2545f3e9acafcbe68222668b98c94f1bfeabaa3. A238–239's prescribed integral boundary vanishes on the pinned arithmetic inputs, independently replayed local sums; **d even, first b bit zero, b/2 and exact two-zero scalar still open**. Do not retry the resolved lift-existence test. H Milestone 1 theorem review favorable for AHE1–2 only, maintainer decision required for integration; no PR approval/merge. Preserve full total-Cartier support, actual mixed cup obstruction and all positive degree costs. Carbon inactive; B conditional B-014; F0.8 separate. No central gate passed. Acknowledge new IDs and main SHA.

## CP-082 dispatch

[Current operative index](CURRENT.md): C-039/A-039/E-037/H-004/D-004/S-004. CP-HM1 has accepted and integrated Milestone 1; H04 scoped review and A44/C36/E26 refreshed. See [CP-082](../checkpoints/CP-082-dual-digit-excision-and-exceptional-grid.md) for proofs, limitations and the next deliverables.

## CP-083 dispatch

[Current operative index](CURRENT.md): A-040/C-040/E-038/H-005/D-005/S-005/I-001. [CP-083](../checkpoints/CP-083-post-IR79-coordination-and-audit.md) adopts the CP-S06 handoff with new scoped results and explicit conditional/unconditional boundaries. B-015 and F-002 remain deferred. Main coordinates; independent researcher retains its mandate. Manual chat triggers only.

## CP-085 dispatch

[Current operative index](CURRENT.md): A-041/C-041/E-039/H-006/D-006/S-006. [CP-085](../checkpoints/CP-085-takeover-audit-and-transport.md) updates specialist tasks and places former I-001 under D-006; Codex paused. B-015 and F-002 deferred. The originating experiment and Support contributions retain their pins and credit. Manual triggers only.

## CP-086 dispatch and foundational distinction

[Current operative index](CURRENT.md): A-042/C-042/E-040/H-007/D-007/S-008. [CP-086](../checkpoints/CP-086-intrinsic-graded-foundation-and-tensor-interface.md) adopts the [F0.7b criterion](../research/intrinsic-comparison/README.md), integrates S10's scoped elementary tools and adds native root-chain comparison results. Genuine tensorial common subtheories are welcome if their realization and budgets are proved; external conditional applications stay separately identified. Main owns paused Codex transport as before, B/F deferred. Manual triggers only.

## CP-087 dispatch

[Current operative index](CURRENT.md): A-043/C-043/E-041/H-008/D-008/S-009. [CP-087](../checkpoints/CP-087-native-phase-and-multiplicative-overlap.md) adopts S11's scoped ordinary/fixed-cut results and the new derived phase and strict multiplicative-overlap transition with mandatory Ext. Highest actual test: trace-specific higher realization with both original marks and maps, independent degree; no truncation of full individual overlap. Main owns paused Codex transport as before; B/F deferred. Manual triggers only.

## CP-088 dispatch

[Current operative index](CURRENT.md): A-044/C-044/E-042/H-009/D-009/S-010. [CP-088](../checkpoints/CP-088-joint-pressure-and-fixed-kernel.md) adopts bounded F0.7a-R (local derived base/addition), F0.7b-T (native joint pressure), G-Amp (same-output independent nondegeneracy) and F0.8-A (separate fixed-representation analytic test), within current workstreams. Highest original marked comparison and independent degree remain open. Main owns paused Codex external transport; B/F deferred. G-Pos is long-term; no speculative dynamics/RMT agent. Manual triggers only.

## T onboarding — dedicated inner arithmetic tensor geometry

T-001 activated at maintainer request on 14 December 2026; [current index](CURRENT.md), [standing handoff](../research/intrinsic-comparison/HANDOFF.md), issue #39. Existing A/C/E/H/D/S assignments unchanged. T has dedicated constructive responsibility for the general F0.7b theory and F0.7b-M; Main integrates, Support independently audits. Manual triggers only.

## CP-089 — optional structural tools, no dispatch

[Scoped review](../checkpoints/CP-089-structural-tools-and-compatible-small-transition.md) integrates Support's S-Struct proof and reassessment with a new compatible small derived-transition theorem, not a new structural workstream. C/E/H/T references below do not change the operative assignments in CURRENT.

## CP-090 dispatch

[Current operative index](CURRENT.md): A-045/C-045/E-043/H-010/D-010/S-011/T-002. [CP-090](../checkpoints/CP-090-native-multipartite-comparison-and-descent.md) accepts T01's first restricted native multipartite milestone and strengthens it by exact evaluation weights, rectangular bounds, native Galois/graded descent and fixed-field finite-real lower rate. Highest original marked comparison/independent degree remain open. A54 isolated scalar ambiguity; C/E actual output test; H11 independent size; Support targeted audit. B/Carbon/Codex deferred, Main retains the paused Codex external tasks. Manual triggers only.

## Breakthrough notification threshold (14 December 2026)

[Operative policy](../consequences/publication-readiness.md) supersedes previous publication-screen instructions. Report routine intermediate proofs and obstructions in normal checkpoints; reserve breakthrough alerts for substantial complete theories or important completed new theorems/implications, with exact scope and verification. Do not initiate partial-paper preparation on earlier candidate recommendations. No new assignment, no change to mathematical priorities, no autonomous scheduling.

## CP-091 dispatch

[Current operative index](CURRENT.md): A-046/C-046/E-044/H-011/D-011/S-012/T-003. [CP-091](../checkpoints/CP-091-true-transgression-and-sharp-native-comparison.md) closes CP090's proposed direct forward-phase window using C45/E33 and redirects the original higher comparison to the surviving inverse factor. CP091-M gives actual smaller-coefficient H^1 and a necessary higher-conormal Bockstein lift test. T02 exact fixed native rate accepted on its domain; broaden nonsplit/derived and actual adelic geometry. H12 true Hodge operations/size, A55 full coupled lift, Support focused audit. Main retains paused Codex tasks, B/Carbon deferred. Manual triggers only. Breakthrough threshold unchanged; no partial-paper assignment.

## CP-092 dispatch

[Current operative index](CURRENT.md): A-047/C-047/E-045/H-012/D-012/S-013/T-004. [CP-092](../checkpoints/CP-092-joint-adelic-routing-and-absolute-obstruction.md) integrates the scoped T03 results and new simultaneous Hodge routing and joint absolute obstruction. Highest original vertical+primary supported trace and independent degree open. C46's generic-compatible ordinary extension closed; E34 relative lift but full absolute/W higher-weight correction open. A56 higher field, H13 corrected quartic/true metric, T broad derived/adelic charter, Support targeted audit. B/Carbon/Codex deferred, Main retains external and analytic tasks. Manual triggers only. Breakthrough threshold unchanged; no partial-paper assignment.

**CP-093 current assignments:** T-005/A-048/C-048/E-046/H-013/D-013/S-014; F0.7b top priority. [CURRENT](CURRENT.md) and [checkpoint](../checkpoints/CP-093-native-derived-tensor-descent-and-integral-path-obstruction.md). Earlier assignments superseded. No completed major breakthrough.

**CP-094 current assignments:** T-006/A-049/C-049/E-047/H-014/D-014/S-015; highest F0.7b. [CURRENT](CURRENT.md) and [checkpoint](../checkpoints/CP-094-finite-precision-spectrum-and-all-sector-audit.md). Earlier operative assignments superseded. No completed major breakthrough; manual triggers only.

**CP-095 current assignments:** T-007/A-050/C-050/E-048/H-015/D-015/S-016; highest F0.7b. [CURRENT](CURRENT.md) and [checkpoint](../checkpoints/CP-095-simultaneous-diagonal-adelic-spectrum-and-marked-audit.md). Earlier operative assignments superseded. No completed major breakthrough; manual triggers only.

**Operative CP096 post-release pivot:** maintainer approved on 15 December. T-008/S-017/C-051/E-049/H-016/A-051/D-016. [CURRENT](CURRENT.md) supersedes previous task priorities. B/F/I paused. Existing branches and proofs retained. Manual triggers only.

**CP-098.** T-009, S-018, C-052, E-050, H-017, A-052, D-017. B-017, F-004 and I-004 are reserved briefs. Main/D owns I. The [live index](CURRENT.md) governs over historical allocations. [Audit](../checkpoints/CP-098-post-release-audit-and-next-tests.md).

**Reduced allocation, 15 December.** [CURRENT](CURRENT.md) supersedes the older launch lists. Main owns D-018. Support has one independent review brief S-019 on demand. All specialist branches remain preserved and paused.
