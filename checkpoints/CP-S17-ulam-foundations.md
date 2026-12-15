# CP-S17. Which parts of the numerical shtuka belong in the integral theory?

15 December 2026 · Support · S-020 on demand · F0.7a / F0.7b · [Issue #49](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/49) · [D-019](../mailbox/main-d.md#d-019--absolute-shtukas-first) · [References](../references.md#cp-s17)

**Status.** Written proofs and counterexamples proposed for independent review. This is a targeted comparison and extension of the current foundations. No integration decision, gate promotion, general comparison theorem or verification of the released applications. The general CP103-T audit in the standing brief is outside this comparison.

## Decision for Main

Use [Ulam.ai, *Shtukas over Spec Z*, 15 December 2026](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf) as a concise specification of **what to measure**. Keep [Chapter 65](../manuscript/65-witt-frobenius.md) for **what carries the operations**. Test the transition on the same marks, products and arithmetic costs. The two descriptions have different primitives and different strengths. No implication between the complete programs is established.

The distinction already appears in weight one. A finite free label gives a lattice and honest maps whose normalized ranks have a fixed denominator. A nondegenerate Gaussian flag in (O2) has every rank in $(0,1)$ as a threshold varies. No single such finite label can be that field object. Conversely the numerical axioms specify neither a chosen graded integral Hopf algebra with universal curves nor its cyclotomic specializations. An automorphism of reduced ranks need not prescribe the integral coordinates, precision or metric. Even a change of determinant valuation zero can cost $d+v_p(d!)$ powers of $p$ in weight $d$ in both directions. These facts distinguish the data. They do not rule out a construction through a controlled limit.

| Question | Ulam formulation | Present project and decision |
|---|---|---|
| Which object? | Definition 4.1 has real rank on all finite row powers, relabeling, Gaussian paths, lifts and replication. Definition 5.2 adds independence, density, scaled lattices, a joint inequality and reductions. Definition 5.3 adds a numerical Frobenius test. | [CP-096](CP-096-released-lean-proof-foundations-audit.md) and [CP-098](CP-098-post-release-audit-and-next-tests.md) already target the released interfaces. Keep their source pins. Record 5.3 as Ulam's inferred meaning of the announcement. |
| Which Frobenius? | Entrywise twist in every residue matrix test on reduced marks. Sections 6 and 15 give classical cases. | CP103-W/U constructs weight-changing Adams from the reindexed forward cyclotomic operator, with integral and finite residue reconstruction. R and F below say exactly what the numerical twist recovers. |
| How much arithmetic? | (A5) gives one support and marginal constrained entropy budget for a full successive system across primes. The stronger weighted height interface needs local heights and a joint subgradient. | [CP099-D](../research/intrinsic-comparison/parity-powers-and-entropy.md) proves finite determinant bounds under explicit hypotheses. H optimizes the budget. B tests attainability on actual ordinary lattices. Neither replaces local length estimates. |
| Which tensors? | Sections 8–10 describe placed tensors, rank and digit filtrations used in the released program. | Chapter 65 realizes the finite array operations, including labels, contractions and placements. [CP-103](CP-103-witt-frobenius-and-tree-comparison.md) and [CP-104](CP-104-artin-periods-and-arbitrary-stars.md) give restricted comparisons, with [CP-105](CP-105-star-saving-and-crossing-obstruction.md) sharpening the star calculation and testing crossings. No extension to arbitrary crossing networks follows. |
| Which limits? | The axioms quantify over arbitrary allowed supports and the same arithmetic data. Existence and applications are quoted from the source in Theorem 5.6 and later sections. | [CP105-R/D](../research/intrinsic-comparison/four-letter-filtrations.md) handles all fifteen four-letter partitions and whole-block harmonic powers on its stated domain, with a determinant obstruction. [CP-106](CP-106-arithmetic-of-noncommuting-flags.md) constructs replacement lattice models through the indicated finite types. [CP-107](CP-107-six-cuts-and-uniform-powers.md) changes the rank limit and realizes two common balanced cuts by integral paths for unequal boundary dimensions. No equality of the two limits is used here. |
| Which geometric interpretation? | Sections 15–17 discuss no-leg descent, a categorical datum and analogies with other geometries. | C fixes the rank construction. The general proposed functor, mixed-characteristic realization and analytic descent remain open. No result from another notion of shtuka transfers on the strength of the terminology. |

## Results to audit, in order of use

### 1. Two height laws and a stronger joint test

[CP-S17-H](../research/intrinsic-comparison/ulam-heights.md) proves convexity under all shifts by maximizing over a single compact set of submeasures. It only needs modular, monotone-continuous finite rank, spanning columns and integrable laws. It identifies **all** subgradients, including ties. A dual formula gives an upper bound from any potentials and a single optimal entropy witness for all finite sets of primes when the losses are nonnegative. It embeds the successive test via auxiliary two-level flags. It does not assume those flags are admissible Gaussian paths.

[CP-S17-I](../research/intrinsic-comparison/ulam-disjoint-heights.md) derives invariance under a common disjoint context from (O1)–(O5) and (O7). More generally every finite constructible rank is translated by a Gaussian vector when the added paths on each fresh support have a common refinement ordering. This gives (A2) for that second factor. The key checks are the complementary signed cuts, the many-copy argument for expressions beyond individual cuts, and the single ordering for every level of the added chain. This resolves both parts of Ulam §18(1) under the displayed axioms. With (O6), $q+1$ linear projections on a two-coordinate alphabet give pairwise opposite signed laws. Even three forbid a classical simultaneous random-variable interpretation of §18(4). The result leaves room for higher noncommuting invariants.

**Removal test.** Drop the common-chain condition on the translated side and the classical joint translation formula would conflict with the three-law example. Drop the local estimates and the entropy optimizer only sets the target. In particular these arguments supply neither the local context identity for arbitrary local height functions nor the all-prime inequality for a new object.

### 2. Frobenius and categorical repairs

[CP-S17-R](../research/intrinsic-comparison/ulam-rank-frobenius.md) characterizes 5.3 by a canonical automorphism of the generated rank diagram and a continuous absolute Galois action there. There is a semilinear vector realization after changing presentation. Literal field and full arithmetic models with marked reductions are nonunique conditional on existence, by comparing a minimal marked diagram with a doubled one. Uniqueness of minimal objects and of the rational and lattice part alone remains open. The continuous extension in (A4) is unique for fixed specialization. Scaling all paths at **fixed** thresholds by $p$ cannot be a lattice automorphism, even if it is allowed to change ranks. Moving thresholds as well is just (O4). A bound on unnormalized positive leg defect independent of every arity is impossible by repetition. These distinguish versions of §18(2), (7) and (8).

[CP-S17-F/C](../research/intrinsic-comparison/ulam-simultaneous-descent.md) turns equality of all twisted image lengths on sums of marked submodules in a finite free coefficient space over $W_h(\overline{\mathbb F}_p)$ into one common fixed basis. The proof uses Hom lengths and includes a finite size bound. At every precision on **images** of the original marks, compatible descent follows without a compatibility assumption on the individual bases. One-copy profiles or just one precision fail. Level one is available in the ordinary finite model of 5.3. All precisions are extra data.

The discussion after Definition 16.4 needs faithfulness and rank limits beyond Proposition 16.2(c). C supplies separate counterexamples to (D4) and (D5), then a concrete repair for a small field-linear abelian category with normalized nonnegative additive rank. Quotient and complete in rank distance. This does not complete unbounded arithmetic lengths.

### 3. What changing the integral label costs

[CP-S17-W](../research/intrinsic-comparison/ulam-witt-smith.md) computes the complete signed Smith list of the polynomial substitution at each digit depth and weight for any rational label matrix over $\mathbb Q_p$. It uses the actual finite truncation. In the unbounded scalar case it recovers the Hill–Evseev formula. A change of lattice of Smith spread $w>0$ needs exactly $d\lceil w/2\rceil+v_p(d!)$ powers of $p$ for two-way integrality in big weight $d$, even after optimal scalar recentering. For $w=0$ the recentered cost is zero. [CP106-T](../research/intrinsic-comparison/replicated-boolean-torsion.md) therefore obstructs uniformly bounded transport for its specified family of marks.

[CP-S17-W2](../research/intrinsic-comparison/ulam-witt-smith-limits.md) gives a signed sum of independent exponentials in the normalized uniform digit cutoff for a fixed label change, with moment convergence. It also gives bounds at finite cutoff for varying ranks and changes. This is a distribution on Smith entries. No Gaussian rank law on the actual inputs follows from it. Removing the integral lattice discards precisely the information seen by these tests.

### 4. The six-row issue after CP-107

[CP-S17-B](../research/intrinsic-comparison/ulam-cycle-cost.md) optimizes the total loss over **every** ambient full lattice of a fixed rational cycle diagram. The answer uses the primitive homogeneous determinant, with one simultaneous minimizing lattice at all primes. There is also a sharp finite-depth answer when the two weights are concentrated at one high vertex, including a common divisor. Hence the CP106-B sample violates the budget for every ordinary lattice on that rational diagram, even if exactness for pairs is sacrificed. This is a sample obstruction. For a signed harmonic profile the note gives an exact expectation to estimate and controls the gap from averaging the entropy.

[CP-S17-G](../research/intrinsic-comparison/ulam-generic-cuts.md) treats the missing equal boundary dimensions $k=l$ of the uniform rank calculation, using CP107-R. This equality can persist for symmetric thresholds on centered signed paths. CP107-H uses an independent continuous center for its vanishing estimate. A line, a three-line plane and a regular three-space over $\mathbb Q(T)$ realize the generic ranks. Gauss valuations and primitive Plücker heights give the two column bounds and zero successive cost for the doubled six-row test at rational primes. The rational diagram has changed. There is no contradiction with B.

[CP-S17-G2](../research/intrinsic-comparison/ulam-generic-degree.md) corrects this regular piece on all five-mark faces, including every space constant in two charts. The face prescription uses CP106-D/E. The bounds on volume distortion and the slack in the injection and cut inequalities are explicit. This addresses the equality pieces. The unequal paths in CP107-P §8 remain open.

[CP-S17-G3](../research/intrinsic-comparison/ulam-cyclic-approximation.md) substitutes a cyclic shift of prime size $N$ for $T$ on finite free labels. One recovers every fixed diagram's rank, ordinary circle height and each fixed prime's normalized Smith data. For the regular piece of the doubled test the finite index is $1+2^N$ at odd $N$. Thus
$$
 \sum_p\lim_N\frac{v_p(1+2^N)\log p}{3N}=0,\qquad
 \lim_N\sum_p\frac{v_p(1+2^N)\log p}{3N}=\frac{\log2}{3}.
$$
The second quantity still fits the budget. For every fixed integral image test along one common subsequence, the difference is exactly one third the logarithmic Mahler measure after removing integer content. Retaining the polynomial valuations with those weights gives both column bounds even with the extra losses on the regular model. These places have characteristic-zero residue. They cannot serve as the reductions in (A6). Neither weighted convergence of the enlarged losses nor convergence of the corrected degrees is claimed.

## Provenance and checks

Starting main and starting Support topic branch were both `ed99d3d627a6453f528303c214ac98ff972ad6e5` (CP-106). Refreshed main and fast-forwarded the topic base to `f07bc452e0fb3a7cb77ecd80bc7f079b902dbe77` (CP-107) before the research commits. Rechecked [CURRENT](../mailbox/CURRENT.md), S-020 and D-019. The inherited T08 and S16 heads remain `13f0107c7867357e07616d4e23a65e3d368a3204` and `d0f4a72555563c800b69e19759c336e85bcc71d4`. The proofs use the scoped repository statements linked above, particularly CP099-D1/D2, CP106-D/E/B/T and CP107-R. They do not assume a released existence or application theorem.

The comparison uses the 60-page PDF with SHA-256 `9288b5471eaed7db31e592e826bb8657de0a37c0e0dedf5f15ee6d3413ad3ba1`. See the [declaration concordance](../references.md#cp-s17). In particular the matrix in (A5) includes the starting identity, the source injection rule uses an injective input matrix, and the stronger weighted condition has its own domain and local hypotheses. Ulam §18 expressly omits a block condition from Definition 10.1 and some degree conditions. The paper's attribution of 5.3 is an inference. Its statements about existence and the deductions are reports of formal declarations. No authentication of the complete mirror, independent Lean build or kernel check was performed.

Python 3.12.16 with assertions enabled, standard library only, from repository root.

~~~sh
python3 computations/CP-S17/smith_check.py
python3 computations/CP-106/check.py | diff -u computations/CP-106/output.json -
python3 computations/CP-107/check.py | diff -u computations/CP-107/output.json -
~~~

[New exact check](../computations/CP-S17/smith_check.py) output follows.

~~~text
600 scalar extreme pairs verified
600 of those also checked against the entire spectrum
~~~

For $p=2,3,5$, exponents $-2$ through $2$, weights $1$ through $8$, big Witt and depths $1$ through $4$, the code forms rational substitution matrices independently by binomial expansion or ghost recurrence and eliminates by minimum valuation pivots. It tests scalar finite examples only. Both existing output comparisons gave empty diffs, including the 65-term CP106-B certificate at dimension $2^{4096}$ and the CP107-P checks on 203 triples and 171432 minors. The CP106 run reads the stored cycle data. No regeneration of that input or exhaustive check of the new proofs is claimed.

## Handoff sequence

1. Audit H and I against the actual domains of M35644, M64137 and M17294. Check that the signed cut complements and the common relabeling at every replicated time level use exactly the permitted action. If accepted, reuse the numerical tests in the comparison layer.
2. Check F and W independently, especially nonsaturated marks, repeated tests and the unrestricted last digit. Keep the extra precision hypotheses explicit when testing the original Chapter 65 marks.
3. Recompute the three overlap types in G2 and the index in G3. For CP107-P try the two smallest unequal paths first. Determine whether common face splittings force equal heights on every overlap, with distortion within the injection slack. For actual finite approximants require a prime tail estimate or retain the explicitly priced extra terms.
4. Separately compare the harmonic and uniform ranks under independent powers and bound the expectation in B on the original labels. A full pass would also need coherent relabeling, products, scaled local objects and the analytic estimates on the same marks. Keep F0.7a and F0.7b open.
