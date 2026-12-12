# CP-IR50 — One discriminant for all bounded-degree points

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct inputs [IR49](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/78ec84ab32feaefc8ad147d735c94edaebe7eb6b/research/independent/51-jacobian-minors.md), [IR48](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/aeaa8adaf8cea8226fbe034f2c54dbaf928321c6/research/independent/50-one-coordinate.md) and [IR47](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d9acfe0d67e2711ce7b89da2e9d44a4420f169bf/research/independent/49-logarithmic-lines.md). [Proof](../research/independent/52-degree-descent.md) · [Inertia checks](../computations/CP-IR50/check_inertia.py)

**BN-01, BN-02, BN-07 and BN-09, proved reduction, conditional Diophantine conclusion, pending independent review.** Assuming the rational polynomial inequality of IR49 through $r[k:\mathbf Q]\dim X+1$, the logarithmic inequality at points of relative degree at most $r$ holds with one root discriminant and one truncated count. Allowing the larger dimension in IR50.1 gives the same bound simultaneously for every algebraic subspace of the logarithmic cotangent fiber with the original field on the right. The converse in all dimensions follows from IR49. No tower estimate is obtained.

**Checks of hypotheses.** The movable class on each model is obtained from a generic rational sequence. The two slope tests in Campana–Păun Theorem 1.4 follow by adding a small positive multiple of rank to the determinant degree before maximization. The maximizing rational subspace descends twice, from the adapted cover and then from the algebraically closed constants. The quotient uses Abramovich–Denef–Karu Theorem 1.1 over the rationals. The single-divisor tame specialization is covered by Stacks [0EYG](https://stacks.math.columbia.edu/tag/0EYG) and [0BMB](https://stacks.math.columbia.edu/tag/0BMB). Equations (12)–(15) compare the geometric normal coefficient with the actual specialized permutation field. Auxiliary Galois closures contribute no arithmetic discriminant.

**Provenance.** The reduction was worked out before examination of OpenAI’s [*Vojta’s conjecture and strong Bombieri–Lang*](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf). This checkpoint was finalized afterward. The overlap on orbifold slopes and conjugate points is substantial. See especially §§9–11. The preprint has a more precise Euler functional for subspaces. It is not a premise here.

**Verification.** From the root run `python3 -B computations/CP-IR50/check_inertia.py`. Python 3.12.14 with the standard library gave

```text
contact vectors 19602
inertia cycles 1430 strict aggregated comparisons 65143
```

The checker tests chart changes and the orbit arithmetic for cycle lengths through 26 and contact orders through 55. The aggregate comparison uses three contacts with fixed weights and two choices of total height. It is a finite check of the local formulas only.

1. Audit the external compact input, including its adelic dependency, for a proof of the rational Jacobian inequality without assuming logarithmic Vojta.
2. Seek degree-uniform estimates on the original variety. The symmetric-product dimension in (10) prevents a direct deduction of the unbounded-degree error from this argument.
