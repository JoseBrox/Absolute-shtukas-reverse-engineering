# CP-111. Which comparison would give a working degree?

15 December 2026 · Main/D · D-019 · F0.7a / F0.7b · [Master plan](../MASTER_PLAN.md) · [Chapter 66](../manuscript/66-adelic-bodies.md) · [Previous checkpoint](CP-110-planar-and-replication.md) · [Sources](../references.md#cp-111)

Starting main and D head f83ba85d8fdd6ddcf7c5ffeabc776a4aea95a3c2. Serial continuation under D-019. Support S-020 unchanged at 4d03c02269da0e02aa0e4bf7deacd87240fb0415 (issue 49, draft 50), T08 at 13f0107c7867357e07616d4e23a65e3d368a3204 and S16 at d0f4a72555563c800b69e19759c336e85bcc71d4. Main/D alone. No PR approval or merge. Proofs await independent review. No formal verification.

## Change of priority

A common foundation must assign consistent arithmetic to the same objects through all restrictions, changes of labels, powers and operations, and prove the required comparisons with the correct constants. It must also produce the objects used in applications. We evaluated the previous queue by asking which unmet obligation each result would discharge.

| Earlier priority | What a complete solution would settle | Decision |
| --- | --- | --- |
| Raw seven-cut multiplicities | Detects particular integral splitting obstructions. A nonzero index can be retained. Its mere occurrence does not violate an arithmetic allowance. | Use as a test of a proposed bound. |
| Compatible degree | Needed on every generated row space. Choosing new labels separately on each deletion can destroy prime consistency. | First, together with the actual comparison on those labels. |
| Independent planar proof | Would reduce the external inputs in CP110-B. Even an independent planar norm bound would still require an entropy estimate on growing flags. | Prioritize the precise two-site estimate below and keep the external dependency visible. |
| Unrestricted changes of alphabet | Needed even for the linear part of the full field. The product of small charts has only some symmetries. | A separate essential construction, to be tested against the same modulus data. |
| Stronger applications | Test whether the construction reaches the required objects, error terms and limiting regimes. | Keep one end-to-end application in view. Further optimization of unrelated estimates is secondary. |

## Results

1. [CP111-D](../research/intrinsic-comparison/column-degree.md) proves a criterion for integral rank limits. The successive-column inequality on elementary inputs is equivalent to a system of additive heights with prices on rows, a column rule and a graph rule. The height gives a degree with **no additive cut error**. Every derived integer map has finite total cost. The proof staggers copies so that a later test can mix the kernel of one copy and the projected image of the preceding one. It gives optimized bounds even for maps with kernel. The second version charges half the residual entropy. The released consistency method of Alpöge, Anonymous and Claude is a direct precedent.
2. [CP111-R](../research/intrinsic-comparison/replicated-degree.md) proves that the same criterion suffices for **one** degree on the raw harmonic four-letter model, invariant under restrictions and independent, even unequal-amplitude, copies. A second harmonic refinement makes the powered and unpowered inputs close after permitted relabeling. Taking the infimum over all nearby rank representatives keeps the inequalities. Exact cuts restore additivity in the reverse direction. This removes a separate requirement of continuity of the original degree. The rank and fixed-modulus identifications themselves are unconditional.
3. [CP111-P](../research/intrinsic-comparison/priority-rays.md) identifies the needed sum with a limit of actual two-site gaps, using the normalized linear part of the integral Witt labels. A Smith calculation bounds both sides at finite precision. On this chart a common lift makes all test profiles positive while preserving the gaps and all shift subgradients, even for signed starting rows. Thus positive comparison on just these lifted families would give the signed elementary degree. Conversely the limiting bound with the indicated allowance is exactly the column criterion. This does not imply the complete weighted law.
4. **Unconditional working example.** [CP111-P §5](../research/intrinsic-comparison/priority-rays.md) proves the stronger quadratic version on sign packets ordered lexicographically, with no bound on width in a single starting row. The elementary entropy coefficient can be reduced from one to log(4/3) divided by four times log(2), less than 0.104. This is a restricted type of threshold. Majority thresholds and raw Gaussian cuts are different tests.

## Exact open obligation

Prove [CP111-R (3)](../research/intrinsic-comparison/replicated-degree.md) for all finite original diagrams and **one arbitrary composite modulus at a time** using the same real budget. Equivalently prove [CP111-P (2)](../research/intrinsic-comparison/priority-rays.md) with the residual entropy allowance of [CP111-D (2)](../research/intrinsic-comparison/column-degree.md). This is a comparison of actual arithmetic losses. The old elementary determinant volume diverges even on some inputs with zero loss. A bound on the planar norm of those same large bases does not replace the missing estimate.

This reduction uses each fixed modulus before the rank limit and then takes a supremum. It avoids uniform tail hypotheses for this implication. It cannot justify exchanging full determinant sums with the rank limit. The current model also lacks arbitrary product-alphabet changes, the full local field structure and unrestricted weighted and application comparisons. The existence of the sought common theory remains open.

## Verification

Run from the repository root with Python 3.12.16 and SymPy 1.14.0, assertions enabled.

~~~sh
python3 computations/CP-111/check.py | diff -u computations/CP-111/output.txt -
~~~

[Source](../computations/CP-111/check.py) and [output](../computations/CP-111/output.txt). The run covered 72 graph and contextual projection tests, 525 priority calculations by exhaustive full minors on the indicated matrices, 324 two-column tests including 43 strict lower bounds, 1,022 exact entropy comparisons for lexicographic prefixes and 54 rational squared-weight refinements. Smith transformations are checked against the input and unimodularity. The tests include projections with nonunit indices and maps with kernel. They do not prove compactness, the limit arguments or the missing Gaussian estimate.

## Next steps

1. Attack (3) for the raw harmonic model. Begin with a modulus divisible by two distinct primes and genuinely overlapping three-direction columns. Use the same row prices for the entire modulus. Look for an argument uniform in the number of copies or a strict limiting violation. Check the seven-cut examples against this budget.
2. Construct and test a change of alphabet mixing two blocks, tracking the rational ranks and all fixed-modulus images simultaneously. If impossible in this model, preserve the criterion and replace the labels.
3. Extend the priority rays to general regradings and verify the actual local spaces, residue operations and all placed laws on the same field. Follow the [operative programme](../MASTER_PLAN.md) for the application test.
