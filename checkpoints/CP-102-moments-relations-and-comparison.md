# CP-102 — Multiplicities, large powers and the quantitative abc count

15 December 2026 · Main/D, [D-018](../mailbox/main-d.md#d-018--six-questions-on-the-common-arithmetic-construction) continuation · F0.7b and F0.5c. Starting main and review base [000ca1d](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/000ca1d046aff7416164462d076c1f68e481af7e). [Plan](../MASTER_PLAN.md) · [Current assignments](../mailbox/CURRENT.md) · [Previous checkpoint](CP-101-witt-grids-and-seven-flags.md). Specialist dependencies remain at the [CP-098 pins](CP-098-post-release-audit-and-next-tests.md). Main only, review on demand.

## Most consequential result

[CP102-D](../research/intrinsic-comparison/truncated-abc-count.md) gives a **conditional quantitative refinement** of the released rational abc argument. For positive coprime $a+b=c$, $R=\operatorname{rad}(abc)$ and $t=\log_2\log_2\log_2 c$, the proposed bound for $t\ge160$ is
$$
     \log c-\log R\le \frac{11.01\,\log c}{t-4\log_2 t-62}.
$$
The corresponding integer threshold is $\log c\ge 2^{2^{11.01j+4\log_2 j+62}}$ for the strict inequality $\log R>(1-1/j)\log c$, $j\ge6$. The leading coefficient changes from 12 to 11.01. The thresholds remain extremely large. Compare with the existing bound at finite heights.

The main change keeps the second total-degree constraint in both kinds of coefficient rows. An exact finite comparison with three integrals then permits smaller auxiliary depth. Two numerical enclosures give a positive margin, with the second proving $>0.00030938$ after the uniform discretization errors. The derivation uses the released frame and power support, local divisibility and derivatives, homogeneous elimination, general bounded vanishing and the arithmetic implication. The [note](../research/intrinsic-comparison/truncated-abc-count.md) spells out the adaptation at each use, including the precise parts of the old sufficient numerical premise being replaced. This is a written argument pending review. There is no independent proof of abc, formal verification of this change or assertion of a literature record.

## Six investigations

1. **Large powers at depth two.** [CP102-C](../research/intrinsic-comparison/large-powers-and-split-rules.md) disproves extension of CP101-C to unrestricted powers. A low-weight class survives the actual permitted ideal and already has bounded multiplier representations. The saving can grow linearly in the powers.
2. **Higher depths and the full graph.** CP102-T proves the obstruction at every depth $n\ge2$, including the depth-three mixed generators. It works for all first-stage powers of the three-equation graph, the prescribed degree cut at specified weights and the actual multiplier bound over the stated range. The class vanishes at all solutions. The numerical weights have not been obtained from admissible integer data. This separates failure of the product test from the arithmetic vanishing question.
3. **Simultaneous comparison.** CP102-R proves the same polynomial length works with zero tolerances at arbitrary deep centers when the charged shallow variables split into two compatible groups. A fractional cover also works under a stated inequality. Self-dependence on the charged factor away from zero in general grid data is open.
4. **Interpolation.** [CP102-G](../research/intrinsic-comparison/witt-moments-all-depths.md) proves a direct shifted $n$-th moment bound at all depths and all centers with distinct bottom digits. Together with CP101-G this gives $M^n\le L_{\min}\le(n!+o(1))M^n$ at fixed depth, independently of parameter count, with an explicit finite test. This uses the elimination method studied in the release. It does not invoke its grid theorem.
5. **Seven flags.** [CP102-F](../research/intrinsic-comparison/cyclotomic-jets-and-seven-flags.md) rules out exact binary plane addition in characteristic different from two, for every common nonconstant finite weight law with simultaneously split independent basis triples. The first positive grade of a common total flag would represent the Fano plane. That grade can have vanishing relative dimension along a sequence. General asymptotic addition remains open.
6. **Quantitative consequence.** CP102-D gives the estimate above. The gain comes from the coefficient count, independently of the improvement in grid size. The full arithmetic theorem used in that deduction remains an external input.

## Status of the absolute-shtuka candidate

[CP102-S](../research/intrinsic-comparison/cyclotomic-jets-and-seven-flags.md) puts the real Witt Hasse tests on marked copies of the original C1 category. It measures the exact integral cost of changing centers, bounds every Smith exponent of their joint map using CP102-G, and gives a lower bound for the real exterior volume of a given integral polynomial family satisfying divisibilities at several primes. The unmarked isomorphism classes alone forget this improvement. In a rank-24 example the valuation of the index in the saturation drops from 203 to 36 at $p=7$.

This is a useful incomplete local model. Removing it leaves every result in the six investigations intact. Even the Smith and exterior-volume conclusions can be proved directly with the scaled Hasse matrices. The new comparison does not produce the auxiliary family, pay its real cost, or give the required common global degree. Do not make the arithmetic programme wait for the full category. Require the next categorical step to contribute an estimate on the same objects.

## Checks and reproducibility

[Code](../computations/CP-102/check.py) · [Output](../computations/CP-102/output.json). Standard Python 3.12.16 with assertions enabled. Both integral enclosures use integer or rational arithmetic. The independent rectangle implementation uses directed rounding and monotone endpoints. The finite checks also cover 86,862 raw row-count cases, 16 graph-weight examples, the earlier $p=53$ seed, 1,280 center changes, three joint Smith computations and 297 determinant row bounds. The row checks are finite tests of the indexing, with no numerical extrapolation in the theorem.

Run from the root. The following reproduced all four outputs byte for byte.

```sh
set -eo pipefail
for n in 099 100 101 102
do
  python -B computations/CP-$n/check.py | cmp - computations/CP-$n/output.json
done
```

As in [CP096](CP-096-released-lean-proof-foundations-audit.md), we use the [pinned source mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic). [Sutherland's verification](https://math.mit.edu/~drew/alpoge-anon-claude/project-11/index.html) applies to the released targets. No new kernel replay or certification of the mirror or of our written adaptations. The post-release methods are explicitly informed by Alpöge, Anonymous and Claude.

## Ordered continuation

1. Recheck CP102-D against the exact coefficient maps at M66244 and the proof inputs of M42692 and M58921. A useful formal milestone is a lemma taking the truncated mass inequality directly to the pointwise output of `w506519`. Keep independent review on demand.
2. Optimize over the frame constraints themselves. Determine which eliminated rows are genuinely independent on each first total, and whether a further saving survives all prime and degree quantifiers.
3. Replace full ideal injectivity by evaluation-sensitive control on $I_n$, separating the part killed at the marked solution. First test the images in the reduced chart on the same coefficient cut. Retain the actual multiplier bounds.
4. Extend the factor comparison to self-dependence away from zero. Test the actual grid expressions with CP102-G and a single common length.
5. Seek an auxiliary family whose integral constraints in CP102-S give a strict gain after its true real coefficient volume is bounded. Keep the two marked comparisons and degree on that family.
6. For parity determine whether small addition error forces a Fano obstruction on a positive proportion of the weights. Track the loss under Gaussian approximation. For interpolation the unresolved leading constant starts with the depth-two interval $[M^2,M^2+M]$.

No branch merge, independent sign-off or parent-gate promotion.
