# CP-103. Absolute shtukas with Witt operations and a simultaneous adelic comparison

15 December 2026 · Main/D · F0.7a and F0.7b · [Master plan](../MASTER_PLAN.md) · [Operative assignments](../mailbox/CURRENT.md) · [Previous checkpoint](CP-102-moments-relations-and-comparison.md)

Acknowledging D-018 at starting main [48a3794](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/48a3794feef9f54ad63b05325f8b00f7116fc16a). D-019 supersedes its priority order on the same research base. Main only, specialist dependencies unchanged at [CP-098](CP-098-post-release-audit-and-next-tests.md), independent review on demand. No approval or merge. This is a research checkpoint with written proofs, pending independent review and without formal verification.

## Change of direction

The aim is to construct absolute shtukas from which the central comparison mechanisms of both programmes can be proved, then to test stronger statements. This overrides the previous advice to pursue numerical improvements separately. Keep [CP102-D](../research/intrinsic-comparison/truncated-abc-count.md) conditional. Every proposed extension should say which operation is forced, which is chosen, what invariant can be computed without external comparison, and which published or released theorem would still be needed.

## Six results

1. **CP103-W and M.** [Chapter 65](../manuscript/65-witt-frobenius.md) replaces isolated polynomial jets by one integral Hopf algebra tower, its prime-typical sectors, Adams maps and two distinct modifications. The arithmetic one requires extra cyclotomic divisors and is forced by its first weight and Frobenius endpoints. Conversely its forward map at a primitive root recovers Frobenius by reindexing the surviving weights on the marked curves. A compatible family of forms recovers the actual determinant from every positive weight with an explicit divisor.
2. **CP103-U.** On this generated category the separately additive homogeneous Frobenius-compatible laws are precisely coefficient arrays. Over the residue field, weight through $D$ recovers coefficients modulo $p^h$ for $p^{h-1}\le D<p^h$, sharply. Dropping Adams introduces explicit spurious operations. This is a classification of polynomial laws with the stated operations, not a classification of absolute shtukas in general.
3. **CP103-R.** [Subobjects and costs](../research/intrinsic-comparison/residue-reconstruction.md) recovers membership at depth $h$ from one coefficient, all Smith exponents from the indecomposables of the image algebra, and the finite determinant correction as the right derivative of the simultaneous loss. Section 5 gives the exact dispersion term in the CP099-D1 column inequality, simultaneously at arbitrary positive scales with one admissible weight matrix.
4. **CP103-T.** [Tree comparison](../research/intrinsic-comparison/tree-adelic-comparison.md) proves integral restriction monotonicity between arbitrary allowed expressions, product and block rules and a simultaneous number-field bound with an entropy saving. The expressions include arbitrary matrices, shared labels, tight stars, products at overlapping sites and nested block sums. The key estimate is $\sum r_e/q_e\ge1$ for any cut decomposition of a specified uniform tight tree network, even with cancellation of denominators before reduction. It works in any residue characteristic.
5. **CP103-C.** [Intrinsic cost](../research/intrinsic-comparison/intrinsic-cut-cost.md) defines a regularized value using only additive decompositions and finite image tests. On the preceding class, a finite lower certificate and matching upper bound recover the formula with normalized error $O(\log(n+1)/n)$ at sufficient linear precision. On a single edge the formula is exact even at fixed finite precision. For general inputs only weaker laws have been proved.
6. **CP103-N.** [Formal variables and Newton cuts](../research/intrinsic-comparison/tight-newton-cuts.md) derives the coefficient-power bound with a one-sided error, and the deformation inequality with the additional term $\lambda\mathcal H(\mu)/2$ on the loss side for tight stars with tight states. A single surviving joint coefficient controls every prefix after arbitrary specialization cancellation. Under a noncancellation assumption arbitrary subsets of formal variables may cross. A two-by-two example shows why the latter proof needs a hypothesis.

## What is actually common

| Test | Recovered on the stated domain | Remaining requirement |
| --- | --- | --- |
| Alpöge–Anonymous–Claude, [CP-096 R1–R2](CP-096-released-lean-proof-foundations-audit.md) | Finite images, preimages, independent products, normalized ranks, Smith defects, degree identities and restricted common column control | Generate the entropy-step families with their joint identities, all admissible comparisons and degree on the completion |
| OpenAI, [A1–A3](../references.md#cp-103) | All finite arrays and operations realized in Chapter 65. Internal comparison between the specified expressions, simultaneous scales and places, exact planar widths on triples and collinear sets | Internal proof of comparison for unrestricted tensors, crossing cuts in the plane and compatibility of the completed systems |
| OpenAI, A4–A5 | Tight polynomial stars and tight deformation states, including signed cancellations along a chain | General changes of support and non-tight states, sectors, windows and their normalized limits |
| Witt jets and marked geometry | Actual integral carries, selected Hasse orders and finite-depth label reconstruction, with ramified coefficient actions | Compare analytic window capacity to algebraic orders, control the real cost of the same family, recover the two supported endpoint maps and the intended global geometry |
| Consequences | Calibration against prior conditional work | No new independent proof of abc, Vojta, ERH, Artin holomorphy or other headline application |

**Removal test.** The old unmarked C1 object cannot impose CP103-U. The enriched tower distinguishes high integral depths in characteristic $p$, forces the admissible laws and computes the charges of CP103-C. Nevertheless its generated free label category is equivalent to ordinary free modules, so the proofs can be translated after reconstruction. In particular neither the $q$-variable nor a conjectural arithmetic curve is necessary for the abstract tree inequality. The tree lengths, variational cost and placement data are additional geometry. What has changed is a proved common construction with a nontrivial comparison on it, not evidence that the present formulation is indispensable or complete.

**Provenance.** The definitions and proof targets are source-informed. [References](../references.md#cp-103) give the pinned sources. We use classical Witt and symmetric-function algebra, support entropy and type methods. CP103-R Section 5 uses the earlier projected determinant theorem. The proofs of the scoped comparison and Newton inequalities do not invoke the corresponding external comparison results. Historical independence, equivalence with either whole theory and literature priority are not claimed.

## Reproducibility

[Code](../computations/CP-103/check.py) · [Output](../computations/CP-103/output.json). From the repository root with standard Python 3.12.16 and assertions enabled run

```sh
python computations/CP-103/check.py | diff -u computations/CP-103/output.json -
```

The tests use only integer and finite field operations. They enumerate 8,737 singleton series and the Frobenius identities prime to the characteristic, 1,913 membership comparisons with brute-force spans in a changed basis, 7,485 tuples of subspaces at four visible sites of a network with two trivalent vertices over three fields, and 49 residue plane pairs for a cancellation test. For all 256 two-by-two matrices over the integers modulo four the shortest-path minimum agrees with the image-cardinality formula. Decomposition strictly helps in 72 cases. Of 5,454 nonzero totals of signed binary three-variable coefficient arrays, 4,168 involve a genuine prefix deletion. A crossing negative control fails the joint survival property. These are tests of particular finite claims. The asymptotic proof, arithmetic transfers and universal quantifiers rely on mathematical arguments.

## Next steps in order

1. Establish or refute the lower block law for the regularized cut cost on **arbitrary** three-site laws. Start with two non-tight blocks and quotient-ring generator counts. Test tensor multiplicativity separately. Do not rely on an illegal joint-type projection.
2. Pass the first crossing geometry. The square requires nonlaminar cuts. Prove a substitute for CP103-T (3) or exhibit a concrete failure on products of shared labels. Keep the real width normalization on every subset.
3. Construct a compatible entropy-filtration limit of these same laws. Compare M64137 and M35644 on overlapping step systems, retaining the CP100-F and CP102-F obstructions and testing the actual aggregate comparison of M32461.
4. Prove the admissible degree inequalities of M33392 for that limit. Control the right derivative uniformly over primes and stages, including possible escape to unbounded Smith depth. A fixed finite formula alone cannot justify exchanging the limits.
5. Extend CP103-N to non-tight deformations. Compare the marked algebraic Hasse readings with actual unramified window jets at a fixed precision before rescaling, with the original energy and norm constraints.
6. Run a complete arithmetic consequence back through the construction. First test the project-11 polynomial rule at the actual admissible point, including self-dependence away from zero and the real price of the joint family. Require every remaining external theorem to appear in the proof ledger. Use the spectral and higher marked comparisons as further tests.

The common foundation and all parent goals remain open. No external publication decision follows from this checkpoint.
