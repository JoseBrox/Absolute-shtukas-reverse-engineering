# Independent experiment · review and continuation

The mathematical snapshot is [e82e8301](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/e82e83018041bc8905308494ece3fe4e253c5fb2). It covers IR1–26 and FP1–19 on `research/independent-all-bottlenecks`, based on [main a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). [Issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20) · [Draft PR #21](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/21) · [Complete index by bottleneck](README.md) · [Independent research mandate](../../INDEPENDENT_RESEARCH.md)

These are written arguments on specified hypotheses, pending independent review. The computations check particular inputs and finite identities. No Lean proof or promotion of a project gate is claimed.

## What changes for the arithmetic degree question

Start with [IR25](27-negative-degrees-at-every-weight.md). On the all-channel comparison hypotheses, take $a=3^D$, $c=(2^m+3)^D$ and $b=c-a$. The middle entry is divisible by $2^m$. The prime divisors of $2^m+3$ each force at least one layer in the **actual** marked index, apart from a controlled exceptional set. This cancels that base's radical contribution in the upper bound for the degree. No primality or squarefreeness of the base is needed.

* With $D=5$, weight four loses at least one fifth of the log height up to sublinear error. A nonzero rational section of the squared line therefore costs at least two fifths up to sublinear error in summed positive log norms.
* With $D=K+1$, one above the original weight cutoff, every retained degree is negative. The loss is at least half the log height up to sublinear error when summed over all weights. Any positive fraction still costs linearly. This rules out the corresponding uncompensated section estimates on this object. A comparison with a different source must account for its degree and the map norms.
* The example leaves open a sublinear loss **per growing weight**. [IR24](26-positive-degrees-at-every-weight.md) also gives simultaneous positivity at every weight outside at most $X^{4/3+o(1)}$ triples in $X\le c<2X$. Its aggregate estimate permits the entire counterexample family.

Read [IR22](24-index-at-every-weight.md) before pursuing the remaining bound. It estimates the actual index on the full weight interval, including a separate contribution for depths greater than the weight. The middle-depth minor uses the normalized moment columns of [A32](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c79e72d0aa6e0c1473897feede7d03ab0b49c654/research/kummer-frobenius/A32/odd-primes.md). Check the direction of the mixed lattice enlargement and both sides of the indexed source sandwich, then the sign of the index and the factor from the real norm in [CB100](../grh-comparison/95-real-deligne-compact-support-and-second-digit.md). The rational specialization and integral image inputs from [C39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry) remain explicit dependencies.

[IR26](28-prime-order-statistic.md) separates the uniform mean problem into two open estimates. One is the qualitative radical inequality on the original domain. The other is (IR26.1), a sum over primes whose intrinsic cyclotomic orders are high for many of the original weights. This sum alone characterizes the mean log index. Its necessity comes from packing many such primes into a **single** test triple from [IR23](25-concentrated-degree-tests.md). Check the order of the quantifiers, including varying sets of weights at different primes. Finite truncation gives an exact test at each cutoff. The open question concerns growth across cutoffs. For control along every sequence of growing weights, (IR26.9) requires a sum over all primes at a single weight. The qualitative radical inequality cannot be used to establish independent positivity in a proof of abc.

## Fixed arithmetic test and other routes

[IR17](../../checkpoints/CP-IR17-exact-ideal.md) gives valuation two for the marked scalar and the vanishing of the original two-zero ideal on the weight-four Legendre fiber at 96/215 and coefficient prime two. Review [the integral lift](16-strict-119.md), [the five projections](17-projected-lift.md), [the dyadic correction](18-dyadic-next-digit.md) and [the joint odd orientations](19-odd-next-digit.md) in order. The orientations at 5 and 7 must be paired. The result uses one certified nonzero digit. The full scalars remain unknown. [IR18](20-precision-boundary.md) leaves a separate finite test for the normalized values (0, 0, 32) modulo 512.

[The independent construction](first-principles/HANDOFF.md) starts from the public Lean statements. Its power system is a candidate definition. The horizontal splitting index and the reduced contact lengths are computed, and bounding their discrepancy remains open. This branch also records the sharp field-cost example in IR4, the six ordinary cup tests in IR6 and IR8, the joint contact bound in IR9, and the sharp density obstruction in IR14. The [open-work list](README.md#open-work-by-bottleneck) distinguishes these results from the higher comparison, intrinsic base, arithmetic Hodge, exterior and spectral goals.

## Reproduction and pins

Run from the repository root with Python 3 and the standard library.

```bash
set -e
for script in computations/CP-IR*/check*.py research/independent/first-principles/check*.py
do
    python3 -B "$script"
done
```

All twelve entry points passed. The [specialist replay log](../../computations/CP-IR01/replay.md) records twelve additional checks. [CP-IR22](../../checkpoints/CP-IR22-index-at-every-weight.md) records the separate A32 replay. Refresh remote heads before continuing. Review dependencies at the pins below and in each checkpoint before substituting a later result. The ordinary assignments and main branch are unchanged.

| Review topic | Pinned checkpoint |
| --- | --- |
| Marked ideal and finite precision | [IR17 `8f6f5dc5`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/8f6f5dc5fd1bfc4e36bb7bc3c8bb051b17fef6cd) · [IR18 `9aa2d717`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/9aa2d71736ddc84353f0d055f62663e39c1365e1) |
| Index, test family and prime criteria | [IR22 `739c5e3b`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/739c5e3b7c78fa601f0b21b493773c6454942469) · [IR23 `a65856e0`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a65856e03b10ac1765f34b2b74c5cf82c28b11ed) · [IR26 `e82e8301`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/e82e83018041bc8905308494ece3fe4e253c5fb2) |
| All-weight count and counterexamples | [IR24 `f2f8de2a`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/f2f8de2a9a25393197e89591688c1f25dcaf863c) · [IR25 `13e4f5a7`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/13e4f5a7ff56b0c1745b220aba0f1fdd137c2c45) |
| Height and restricted degree bounds | [IR10 `0339a0a0`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/0339a0a02a1b21a85df4b5b7068d8426c701a0d1) · [IR11 `06d4c79a`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/06d4c79a2351d66b2f85aef31a21f3d22cabe1ea) · [IR20 `e27f86f7`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/e27f86f7cd0d3c31a2d5216ed07808886a3b0b0b) |
| Other obstructions and endpoints | [IR04 `aaa0b0a0`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/aaa0b0a0b4c5ccdc7e2c57b36595b5f1a38728dc) · [IR06 `0dc2269d`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/0dc2269d0c85366c6e423d009e2aeb165658e76f) · [IR08 `f5e35ee1`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/f5e35ee1733c1e68e63fa65e59871dc228a4520d) · [IR14 `f3ba807d`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/f3ba807de92177941e8a9c52b835c200849abcce) |
| First-principles construction | [FP01 `63c1c3b8`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/63c1c3b8f95a0225c49084876cb50465f0456eb4) · [FP02 `aa2f23d4`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/aa2f23d460efc4042f96de77baa8744197d6f342) · [FP03 `da1f4f3d`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/da1f4f3df31e7138889420a9275254068ce4ea9e) · [FP04 `f0608018`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/f060801844cb1f2a7a15534a4169cc1838dac7bb) |
