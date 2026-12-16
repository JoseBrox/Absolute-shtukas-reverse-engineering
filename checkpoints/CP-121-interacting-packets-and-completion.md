# CP-121. Independent interacting packets, changes of alphabet and the arithmetic completion

16 December 2026 · Main/D · D-019 · F0.7a / F0.7b · [Master plan](../MASTER_PLAN.md) · [Chapter 66](../manuscript/66-adelic-bodies.md) · [CP-120](CP-120-all-primes-and-new-flags.md) · [Sources](../references.md#cp-121)

Serial work by Main/D on starting main and D head fc4b67839590df3ffb6b6145dc43ed9d69194a17. Support S-020, [CP-S19 handoff](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f4a7239fb8427e764ac1b05fd375b87f148c0e9a/mailbox/replies/S-020-CP-S19.md) at f4a7239fb8427e764ac1b05fd375b87f148c0e9a, refreshed at adcf4c8465e3e6f7325abf3249ac11c0f37c1569 (four-page summary added, proofs unchanged). CP-S18 at 34ca5f277db074f30787729f53ee217f60adce68, CP-S17 at 4d03c02269da0e02aa0e4bf7deacd87240fb0415, T08 at 13f0107c7867357e07616d4e23a65e3d368a3204, S16 at d0f4a72555563c800b69e19759c336e85bcc71d4. Issue 53 and PR 54 remain separate. No PR approval or merge. New proofs await independent review. No formal verification.

## 1. Which route now works?

**Two independently unrestricted packets have a common arithmetic comparison.** Neither factor is limited to a chain and two subspaces. One may combine scores from different colors on different packets *before* cutting, and use unrelated thresholds on repeated columns. There is one degree with exact projection cuts on the generated rows. The comparison uses actual shift flags throughout. Its real estimate does not charge the size of their determinants at increasing precision.

| Reading | Result on the replacement | Proof |
|---|---|---|
| Rational and arbitrary field ranks | Uniform error per output coordinate even when the other factors grow arbitrarily fast | [CP121-H](../research/intrinsic-comparison/uniform-shifts.md) |
| Fixed-modulus arithmetic on any finite product | Supremum over finite flags for the elementary tests, independent of order of limits. Primitive expressions recovered at increasing auxiliary precision. Rational and infinite-depth ranks agree uniformly as $p^h\to\infty$ | [CP121-U](../research/intrinsic-comparison/product-universality.md) |
| Ordered two-packet comparison | One transport across all primes. $C_2$ with one packet per column, $C_{4/3}$ with mixed columns. The coefficient on row entropy is the reciprocal of the subscript | [CP121-P](../research/intrinsic-comparison/permutation-flags.md), [CP121-T §§1–6](../research/intrinsic-comparison/product-prices.md) |
| Ordinary successive comparison | Half residual entropy and starting allowance $\frac12 h(u)+h(1-u)$, $h(u)=-u\log u$. Works also for a common packet interacting with arbitrarily many others, each row using at most one other | [CP121-T §§7–8](../research/intrinsic-comparison/product-prices.md), [CP111-D](../research/intrinsic-comparison/column-degree.md) |
| General mixtures | All finite expressions have finite scalar price and a consistent degree with an increased starting allowance of order at most the square root of the number of active packets times binary entropy | [CP121-T §8](../research/intrinsic-comparison/product-prices.md) |

The two new estimates have different purposes. For the rank, the proportions of the slope pieces form a bounded martingale. Their total expected squared movement controls the error from splitting, independently of the size and number of the pieces. For the price, a different integral basis built from free permutations suffices **only as a rational witness**. Its signed log lengths have bounded prefix sums. The aggregate selected density in one color is decreasing even when individual selections oscillate. A refinement of the scalar volume argument lets us use those lengths after orthogonalization. The fixed-modulus comparison then transfers in the required direction. A finite approximation to rational rank suffices for agreement at infinite depth. Summability requires the separate price proof.

**Calibration.** The source is the sum of indicated tensor-frame steps in column rows. The map is the given integral scalar matrix tensored with the identity into the target rows. Marks are down-sets in the upper mass coordinates. The finite cost uses primitive input and output lattices at each fixed modulus before supremum. Real prices are the displayed entropies and entry logs. Inactive factors use the identity. Unit powers and positive-weight linear quotients use the normalizations of [CP120-U](../research/intrinsic-comparison/shift-universality.md) and [CP108-W](../research/intrinsic-comparison/witt-placed-loss.md) separately, with the same shift labels. Indeed for any factorwise operation retaining CP120-S's uniform auxiliary directions and marginal limits the proofs apply verbatim factor by factor. We do not infer a comparison for new morphisms mixing Witt weights, unnormalized Frobenius or general planar networks. See the [calibration atlas](../research/benchmarks/marked-comparison-atlas.md). There is no import of a general tensor existence theorem.

## 2. Exactly which changes of alphabet?

[CP121-X](../research/intrinsic-comparison/alphabet-descent.md) constructs charts on every finite alphabet. They include all partitions of four letters, every binary cut on a prime factor and every linear direction on a prime square. A physical bijection between jointly chartable diagrams preserves all the indicated rank and arithmetic calculations, even when it mixes the factors. One can recover nonuniform factors from a polynomial of class-size observations and uniform ones from the labelled partition lattice. On overlaps the maps compose. This does not identify choices of degree made separately by compactness.

We can also join trees of charts over shared scalar scores. On sixteen letters the isolated triple $X,Y,Y'$ of [CP113-Q §4](../research/intrinsic-comparison/quarter-corrections.md) has a joint model with the two required pairings equal and the restrictions intact. This changes the earlier coefficient prescription. The gluing uses the common discrete score. The full frames would share additional noncommuting flags. **The global arbitrary alphabet action remains open.** Agreement on common restrictions cannot by itself determine mixed ranks.

## 3. What to take from Ulam.ai and Support/S

[CP121-A](../research/intrinsic-comparison/ulam-second-audit.md) gives the graded decisions on the eight pieces of CP-S19 with sources. [CP121-C](../research/intrinsic-comparison/completion-boundary.md) integrates the consequences on the new packets. The principal conclusions are as follows.

* **A+ for the obstruction and the correction.** Ulam.ai's Problem 12.2 as printed has a negative existence answer by Support's two-row obstruction. One completed object forces the defect of a fixed projection to have no common annihilator. The obstruction uses the Gaussian laws and completeness before the arithmetic applications. With generic rank zero replacing bounded exponent, a Serre quotient on actual packet sequences realizes an abelian category, complete generic ranks, primitive lifts and all fixed-depth calculations. It changes Z2. It does not construct the full polarization or refute the earlier numerical theory.
* **A for depth and finite-fibre tests.** A layerwise Lipschitz bound and explicit opposite-flag examples distinguish finite support, finite price and approximation by finite-support maps. For the last question in Problem 12.1, Support's exclusion of measurable finite-dimensional fibres can be made finite at every prescribed dimension bound. Our finite rigidity argument forces equal singleton flags there, contradicting the diagonal mass of the independent joint law. It needs no S2.
* **A− for stable extension, B+ for rigid targets, B/C for the separate conditional analytic test.** We compute all layers for integral maps over rings of integers on stable packet spaces including ramification. The exact rigid and signed word restrictions remain scoped. The one-statistic sign test supplies no new prime estimate.

Removing Ulam's new proposal would leave the independent packet proofs intact but would remove the interpretation of these obstructions. Removing the uniform estimate leaves the iterated-limit argument insufficient for independent growth. Removing the permutation witnesses loses summability for unrestricted mixtures. The comparison for the original harmonic letters is still open. In particular CP121-U says nothing about the original balanced rational share.

## 4. Verification

Run the following from the repository root with Python 3.12.16 and the standard library.

```sh
python3 -B computations/CP-121/check.py | diff -u computations/CP-121/output.txt -
```

[Source](../computations/CP-121/check.py) and [recorded output](../computations/CP-121/output.txt). The run checked 378 exact squared residual lengths, 1,023 dyadic prefixes, 499 leading wedges, 450 aggregate paths with 270 nonmonotone individual columns, 3,250 nonuniform four-letter triples in 248 orbits, and 29,161 two-factor laws from 241 prime binary diagrams. Rational elimination checks the permutation walk exclusions for two and three dimensions at lengths three and seven. The last finite example uses these checks. The dimension-independent theorem is analytic. CP-119, CP-120 and [CP-S19](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/f4a7239fb8427e764ac1b05fd375b87f148c0e9a/computations/CP-S19) checks were also replayed against their recorded outputs.

These controls do not certify the proofs. Review especially the conditional variance bound in H, both generator errors in U, the constant coefficient in P, leading exterior components and reversal in T, lifting the projected polynomial and the scalar gluing in X, and the two different Serre quotients in C.

## 5. Next steps

1. Glue both complete sixteen-letter frames over their shared **bit flags**, preserving all the named restrictions, conditional sums and primary layers. First test $12|34$ against $13|24$, then require coherence around $14|23$. A chart isometry alone gives no such amalgamation.
2. Seek $C_2$ on mixed columns, the usual starting allowance for general mixtures and a finite-support theorem or counterexample for interacting packets. The finite supremum description needs no rate, so effective size bounds would be a further improvement.
3. Test the resulting action against arbitrary partitions, the nested paths, six-row cycle, projected fourth cut, crossed placed arrays and actual Witt endpoints. The planar network dependencies remain explicit. Keep the original three-cut kernel question separate.
