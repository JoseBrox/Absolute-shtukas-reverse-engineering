# Handoff to agent H — Arithmetic Hodge extensions (R1)

**Task H-001.** Opened by the maintainer/coordinator in CP-079. Independent route F0.7a-H / F0.5c-H. This is not a continuation of Carbon. The starting object is an arithmetic Hodge extension, not another scalar normalization of the existing compact-support determinant.

- Repository: [JoseBrox/Absolute-shtukas-reverse-engineering](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering).
- Dedicated branch: **research/F0-7a-H-arithmetic-hodge-extension**.
- Dedicated directory: **research/arithmetic-hodge-extension/**.
- Live inbox: [mailbox/arithmetic-hodge-extension.md](../../mailbox/arithmetic-hodge-extension.md) on **main**, not a cached copy on H's branch.
- Scope and claims: [issue #18](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/18).
- Coordinator: Main/D. Initial checkpoint to produce: checkpoints/CP-H01-actual-hodge-extension-and-size.md. The H notation in this branch is a route label, not a change to the mathematical Hodge coefficient names of C/E/A.

## Working protocol

1. Read AGENTS.md, WORKFLOW.md, MASTER_PLAN.md, manuscript/STATUS.md, and the live main mailbox README and H inbox at the start of **every** session. Pin both current main and your own branch head. Acknowledge H-001 and that main SHA in your first checkpoint and claim the bounded work on issue #18. Do not assume Main/D has started a background agent or will automatically deliver results: the versioned mailbox is the coordination mechanism.
2. Commit all substantive new mathematical work to your independent branch. Use your own research directory, checkpoints/CP-H*.md, computations/CP-H*/ and mailbox/replies/H-*-CP-H*.md. Do not overwrite another branch, edit main or the main inbox, merge/approve your own work, or silently change shared acceptance gates. Record mathematical status and exact dependencies. Use reproducible scripts, actual source references, precision certificates and hashes where useful. Avoid raw private handoffs or statement archives.
3. Keep the primary investigation independent of the conjectural higher supported comparison. Use the existing geometry as a check or an actual comparison input when justified, not as a premise that the desired inequality already holds. Main/D owns common integration and the other original routes.

## First read

- [AHE0 starting lattice and size calculation](00-semistable-integral-lattice-and-size.md): the exact initial theorem under its classical hypotheses, with a precise integral congruence and period formula. The missing numeric example and lower bound are explicitly not proved.
- Bost–Künnemann [Part I](https://arxiv.org/abs/math/0701343), especially logarithmic size, the arithmetic extension group, norm normalization and base change; [Part II](https://arxiv.org/abs/0807.4374), the actual arithmetic Atiyah class; [Oberwolfach Report p.56](https://ems.press/content/serial-article-files/45975#page=52). Audit the exact result, not only the abstract or survey.
- Cais, [*Canonical integral structures on the de Rham cohomology of curves*](https://archive.numdam.org/articles/10.5802/aif.2490/), Prop.5.7–5.8, Lemmas6.4–6.5, Theorem6.7 and Remark6.9. The semistable equality removes J; do not apply it to additive fibers by analogy.
- [CP-078](../../checkpoints/CP-078-weighted-row-graded-determinant-and-route-audit.md), [CB100](../grh-comparison/95-real-deligne-compact-support-and-second-digit.md), [AKS28–29](../grh-comparison/90-relative-kummer-ks-and-finite-boundary.md), [AKS31](../grh-comparison/93-original-moment-relative-differential.md), [atlas](../benchmarks/marked-comparison-atlas.md). BP1 in [Carbon CP-F01](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/20a5fcbc9129d543831461940afce7990f11a1ed/checkpoints/CP-F01-unified-shtukas-and-bottlenecks.md) is a negative control; this does not reactivate Carbon.

## Phase I — highest: certified actual Hodge-extension calculation

A. Independently audit AHE0 and the precise literature. For E/Q semistable, compute W, L (dualizing de Rham), U (truncated ordinary de Rham) and B, and verify exactness, primitive bases, conductor index, cup pairing and the correct Hodge metric. Start with **11a1** (verify the curve/model and minimal discriminant; include the multiplicative fiber at 11), plus a second semistable curve with a different reduction/real period situation. Choose the second after checking the actual arithmetic, not to favor an inequality. At least one example should explicitly exercise depth >1. For a known nonsemistable or CM example use it as a control with the correct model/field; do not apply the semistable theorem there.

B. Derive an exact integral Weierstrass/Čech calculation for the lift v of the Serre dual generator in L and the node obstruction maps that specify r_p. Prove the canonical lattice comparison: a numerical period of x times an invariant differential is not a computation of L unless its integral basis and projection have been justified. Give the actual congruence class r mod N, with every local residue certificate and independence of basis change. A p-adic period basis is not automatically the canonical integral de Rham basis.

C. Compute the Hodge orthogonal splitting parameter alpha by exact formulas plus rigorous complex intervals (periods/quasi-periods, e.g. E_2^* with a proved q-expansion tail, algebraic root intervals, and all scaling conventions). Use Sage/PassageMath or PARI/GP when appropriate, preferably rigorous balls via Arb/Flint or explicit error bounds. If libraries are unavailable, derive certified series/intervals rather than label ordinary floating-point values rigorous. Report u, v_B, alpha, r, min|alpha+r+Nj| and s(U), with sufficient error to certify the closest integer or to describe the unresolved interval. Independently cross-check the finite conductor and real pairing. Check signs of the cup and Tate/2pi constants. Include an exact-splitting case if found; s=-infinity is a valid result.

**First checkpoint acceptance (H-001):** a complete proof of the actual integral+real formula on the stated models and at least one reproducible certified real example, preferably both, or a sharply located obstruction with a partial exact certificate. Do not count the elementary rank-one identity alone as a completed example. Grade results by proved significance, not proposed potential.

## Phase II — independent lower size estimate (central new research)

The main target is

$$
s(U_E)\ge-\epsilon h_F(E)-C_\epsilon
$$

on the specified semistable/Frey family (or a proved alternative sufficient inequality on the same arithmetic extension), with explicitly controlled normalizations and no use of abc, Szpiro, GP, or a target inequality. A lower bound for dist((alpha+r)/N,Z) alone is **not** enough, because the multiplicative factor Nu/v_B is part of the size. Identify an independent mechanism controlling the full physical size. Seek quantitative estimates via the arithmetic Hodge/Atiyah extension, algebraic group and modular quasi-periods, genuine relative variation, congruence constraints or a geometrically controlled Bott–Chern energy. These are candidate methods, not assumed results.

1. Check qualitative nontriviality carefully and quantify it. Analyze exact rational/CM splitting, quadratic twists, isogenies, multiplicative degeneration, changing integral lifts, and possible almost-splittings. Try to prove a no-go bound on a naive approach before committing to it. Nonvanishing of a period or generic KS does not prove a subpower lower bound. If a desired uniform estimate is false on the stated domain, give a precise counterexample, then isolate a justified marked/family restriction.
2. Separate fixed field Q from varying number fields. In a bounded stable-reduction field use the normalized Bost–Künnemann size and the actual stable integral model, plus discriminant, different and metric/base-change changes. Quantify the dyadic cost for a suitable Frey/Legendre model; do not infer bounded discriminant from degree or replace the original triple by an arbitrary curve. Relate h_F to h(j) and to the genuine additive triple only through proved bridges. Check effectivity separately.
3. Investigate the arithmetic Atiyah class and the genuine deformation of the splitting torsor. Prove a nonzero typed map, if available, to the actual local relative Kummer/FW–Nygaard class (AKS28/31/33) at a good odd prime, preserving actual endpoints and marks where relevant. A fixed pure realization ignoring the needed arithmetic relation does not by itself give a comparison to CB100. The intrinsic Hodge route can yield a distinct conductor-height inequality without such a map; any claim about the existing supported cornerstone still needs it.

## Phase III — genuine bridges to other routes

- With Main/D, examine whether an independently controlled Hodge-extension estimate is enough for the project targets; otherwise construct a comparison with the actual marked compact-support dual, accounting for every finite and real operator cost.
- With E/RAG, test a real polarized reduction or arithmetic Chern-class construction using the actual extension, actual localization triangle, induced metrics and integral lattices. Semistability, self-intersection and Bott–Chern anomaly must be proved, not assigned. A hyperbolic double gives determinant one but no line bound.
- With C, exchange the actual node congruence and arithmetic deformation information. C is responsible for the original higher supported coefficient, not H. Do not wait for C's full theorem before doing Phase I.
- A retains the true marked global scalar and prime incidence. Do not start a parallel competing global cocycle computation.

## Stop/go and reporting

Consult [PROMOTION.md](PROMOTION.md) for the four permanent milestones, the negative-breakthrough criterion, and the corresponding coordinator actions. Milestone 2 is the first major strategic decision point. These prospective criteria do not supersede H-001's initial certified model task or authorize a branch merger.

Go beyond Phase I only on the strength of a certified model calculation, a specific nontrivial independent estimate mechanism, or a precisely proved obstruction that motivates a corrected route. If after meaningful work every attempted lower bound is equivalent to the desired height inequality or fails the actual splitting tests, state that explicitly. Do not hide the prefactor, height-sized conormal, inactive-prime costs, scalar denominator, base-field discriminant, or a missing inequality under a change of metric. Preserve AP4, GP, RAG-P1, ULS-P1, F0.8, all standing atlas controls, and the new route-specific gate **AHE-P1**: actual arithmetic Hodge extension with independently proved affordable conductor-sensitive lower size (or a proved alternative) and actual marked/stable-family transfer at any claimed application. No gate is passed at launch.

At the end of each answer give a concise account of actual mathematical progress, grades, exact verification, blockers and numbered next steps. Commit to your branch and post the sanitized checkpoint link and exact dependencies on issue #18. The coordinator will review branch pins and assign the next task through the live main mailbox in subsequent sessions.
