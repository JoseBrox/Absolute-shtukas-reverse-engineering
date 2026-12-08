# GRH mechanism investigation (F0.5c-D / F0.8)

**Priority:** high, coordinated with the primary rank-one cotangent comparison. [Issue #10](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/10). No claim that the GRH proof establishes the announced absolute-shtuka results, and no new proof of abc or general Artin holomorphy.

The initial source is the [readable edition at the exact pinned commit](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh). The repository identifies its proof as Levent Alpöge's with Claude, rewritten in collaboration by Lucas Sernau and colleagues; its README explicitly says some arguments were changed. Consult [Alpöge's own remark](https://alpo.ge/remark.pdf) separately. We inspect the rewrite as a concrete worked instance of the architecture, not as the literal original proof or a formalization of arbitrary Artin L-functions.

## Reading order and status

1. [Source mechanism and dependency graph](01-source-mechanism.md): shortness, abundance, and lower covolume independently constructed in the readable Lean edition; exact cancellation in star_inequality.
2. [Transferable mechanisms](02-transferable-mechanisms.md): local Frobenius-cycle multiplicity, finite-group translate abundance, exact rational twisted-lattice obstruction and carrying-index lemma.
3. [Checkpoint CP-039](../../checkpoints/CP-039-grh-comparison.md): scope, transfer tests and follow-up obligations.

The central goal is to construct all three estimates for the **same** new arithmetic comparison, with the correct reduced-conductor target and a surviving nonzero rank-one map. A local cycle relation, abstract rank sandwich, or an arbitrary choice of prime-dependent metrics is insufficient.

Coordinate with [A10](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f4c39faba170616c45e276a5998f92b8fc37a407/checkpoints/F0-5c-A10-nonabelian-tower.md) and [C AP17–AP18](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/644e00d0644c72efe537326ad749c1227b4e562c/research/additive-period-geometry/08-filtered-multiplicity.md). In particular the linear colength of the naive Higgs multiplicity family and the central-character weight obstruction must not be hidden in a large-rank normalization. Keep the additive-period geometry topic branch independent.

The Lean repository reports successful builds and axiom checks. We have inspected the specified statements and selected decisive proof bodies/dependencies; we have not independently replayed the pinned Lean build, audited every transitive proof or verified the original large formalization. No third-party Lean code is copied into this repository.

**Analytic transfer:** [Chapter 61](../../manuscript/61-prime-sum-landau-transfer.md) derives a Dedekind zeta Landau criterion and the equivalent one-sided completely split-prime remainder target, with conditional transfer to Artin factors by the classical Heilbronn argument. This is not a derivation of the bound for arbitrary Galois fields from the pinned Dirichlet proof.

**CP-C05 priority reassessment:** [03 — audit and lattice bridge](03-C05-audit-and-lattice-bridge.md) checks the source normalization and actual class lattice, sharpens the finite comparison using gcds of channel depths, and records the real-regulator rank restriction. C is now the leading constructive candidate for this coordinated programme, still on its separate branch. The matching Hodge-metric estimates are not established.

**CP-043 continuation:** [04 — reduced residue carrying](04-reduced-residue-carrying.md) computes an exact radical-power relative determinant of the actual AP19 image lattices, gives a rank-sensitive rule for selections, and bounds the correction to literal residue-coordinate integrality. The coefficient-metric short-column family fails on (1,p-1,p) uniformly in weight. The independent absolute Hodge covolume and compatible shortness estimates are now the explicit D gate. See [CP-043](../../checkpoints/CP-043-reduced-residue-carrying.md).

**CP-044 continuation:** [05 — full-support intrinsic real metric](05-full-support-real-metric.md) proves CB9–12: nondegenerate selected regulator metric (including weight two), matched absolute and reduced-support covolumes, explicit CRT columns, a balanced-family obstruction and controlled tower restriction. [06 — local derived comparison](06-local-derived-comparison.md) gives GT7–10: original-base even-weight Tate descent, refined AP25b range on its inputs, actual tame inertia and rational normalized boundary comparison, dyadic inertia bounds away from 2, cross-weight vanishing and a bounded commutator cone retract. The missing finite-height contribution and nonzero relative filtered/derived operation are explicit. See [CP-044](../../checkpoints/CP-044-full-support-comparison.md).
