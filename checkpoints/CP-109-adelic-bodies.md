# CP-109. One placed comparison, its arithmetic faces and a seventh cut

15 December 2026 · Main/D · D-019 · F0.7a / F0.7b · [Chapter 66](../manuscript/66-adelic-bodies.md) · [Plan](../MASTER_PLAN.md) · [Previous](CP-108-replication-and-witt-comparison.md) · [Sources](../references.md#cp-109)

**Record.** Starting main and D head cfdeba9040f1c585722c84ce6d0e01833cf04a0f. Serial continuation under D-019. Support S-020 at 4d03c02269da0e02aa0e4bf7deacd87240fb0415 (issue 49, draft 50), T08 at 13f0107c7867357e07616d4e23a65e3d368a3204 and S16 at d0f4a72555563c800b69e19759c336e85bcc71d4. Main/D alone. No specialist reactivation, PR approval, merge or formal replay.

## Findings

1. **[CP109-P](../research/intrinsic-comparison/adelic-bodies.md).** Under the stated functional laws, scaling, convexity, integral order and coefficient extension, the constant A3 height inequality is equivalent to an all-prime inequality for every common slope of every integral polynomial tensor. The cost at a prime optimizes simultaneously over positions, formal weights and scales for each draw. Products, identifications, direct sums and uniform restrictions have explicit convex rules. General existence uses OpenAI. This exposes the exact common comparison a native construction should deliver.
2. **[CP109-F](../research/intrinsic-comparison/filtered-bodies.md).** Without A3, actual scaled lattices in all real weights contract relative flag differences by majorization. The two-site body is computed by all prefix minors. Its maximal positional face is the weighted rank and determinant problem. Group priorities inside that face recover successive quotient lengths exactly. There is a half-entropy saving at finite distance in the dual bound, and an additional explicit binomial estimate on the full face for separately totally unimodular frames. In a primitive three-column example every common basis costs at least $\log n$ while the intrinsic all-prime loss is zero. This demonstrates the danger of choosing a determinant too early.
3. **[CP109-U](../research/intrinsic-comparison/continuous-allocations.md).** On measured labels of the stated kind every admissible allocation in Support's solution of Ulam's convexity question lifts, up to upward movement, to one distribution of full bases. One transport pays for the worst ordered regradings at all primes including for integrable continuum scores. Keeping the order is necessary, as the repeated-vector example shows. This uses the actual label hypotheses. It is not a deduction from the abstract field axioms alone.
4. **[CP109-W](../research/intrinsic-comparison/augmentation-face.md).** At any positive Witt weight use the augmentation filtration on both ends. The face of the integral pure-weight matrix recovers the *optimized* local comparison by a normalized sum, and even the original finite-distance function by inverting a repeated-sum multiset. The divided Frobenius transport on the graded pieces is explicit. Without the filtration the predicted optimization already fails on $(2,1)$ at weight two and prime two.
5. **[CP109-G](../research/intrinsic-comparison/four-directions.md).** In the first seven-mark graph case a characteristic polynomial test decides integral pair compatibility. Four rational scalar directions force a mod-2 deficiency, stable under replication and small rank errors. The matrix of a primitive sixth root in rank two passes the test. On the resulting eight-dimensional label, a Hermitian reference and a correction on every applicable triple give a common degree for the fixed configuration and all deletions, consistent with the earlier all-lower and two-refinement prescriptions. The correction consumes at most $0.506$ per nonempty output row of an injection. No assumption of occurrence in the harmonic rank law.

## What is and is not unified

In the two-site models one integral map with primitive flags gives the valued tensor, its ordered heights, the successive lengths and the Witt readings. The sum of local costs is controlled without importing either released global existence theorem. A comparison from the general A3 via CP109-P remains external. Crossed products and synchronized sums have independent numerical estimates, while arbitrary planar restrictions of them still need a native proof. The determinant cost on the old large lattice, unrestricted replacement arithmetic, arbitrary field symmetries and the application theorems remain open. No priority claim or independent acceptance.

## Reproduction

Python 3.12.16 and SymPy 1.14.0, assertions enabled, from the repository root.

~~~sh
python3 computations/CP-109/check.py | diff -u computations/CP-109/output.txt -
~~~

[Source](../computations/CP-109/check.py) and [output](../computations/CP-109/output.txt). The 192 relative prefix cases compare minors with integer Smith forms after clearing exponents. Equality of total slopes is tested for unimodular square changes only. There are four successive-index examples, 2,016 strict binomial inequalities, 120 ordered selections, 744 local lattice examples, all six inner pair determinants, 38,607 adapted frame minors, 24 ordered triple metrics, three isometries, rational bounds on the margins and 72 scored Witt lists from direct integral polynomial expansion in weights one to four. These are finite checks. The analytic, limiting and categorical arguments require mathematical review.

## Next steps

1. Measure the rational types of the fourth direction in the actual replicated rank system. Test for scalar mass by the trace formula, compute the residual pencils, and seek a common degree on the mixed deletion diagrams independently of a chosen parent. Where CP109-G2 applies, identify precisely which integral pair rule would have to change and price it.
2. Complete the scaled lattice and transport construction on the same family. Include product-alphabet symmetries, independent amplitudes and a uniform prime-tail estimate, retaining CP108-R as a control.
3. Close the placed body under arbitrary local restrictions of crossing expressions. Establish presentation independence and the global cost bound without invoking A3. Control the augmentation cutoff when both rank and weight grow. Keep the application tests in the [live queue](../mailbox/CURRENT.md).
