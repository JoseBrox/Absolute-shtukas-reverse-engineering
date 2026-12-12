# CP-IR48 — One-coordinate transfer to a compact canonical height

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct input [IR47](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d9acfe0d67e2711ce7b89da2e9d44a4420f169bf/research/independent/49-logarithmic-lines.md) for the degrees, and the classical inputs listed in [references](../references.md#one-more-coordinate-ir48). [Theorems and proofs](../research/independent/50-one-coordinate.md) · [Exact check](../computations/CP-IR48/check_lifting.py)

**BN-01, BN-02, BN-07 and BN-09, unconditional lifting and Jacobian inequalities, conditional application, pending independent review.** Inequalities (10)–(11) remove the boundary by one projective coordinate and a principalization. The reduced count enters just once. The lifting can avoid any fixed proper exceptional locus upstairs, away from a proper locus downstairs. The rational lift stays over $\mathbf Q$. The all-degree extension has degree eight with $\delta_L-\delta_F\le\log 16+3\log 233$, and the all-degree polylogarithmic exponent is preserved. The sharp bounded-degree discriminant estimate cannot be inferred by the all-degree lift.

**Verification.** From the repository root run `python3 -B computations/CP-IR48/check_lifting.py` with the standard library. Python 3.12.14 gave

```text
Passed 514 exact grids, 646 lattice reductions, 67 nontrivial paths, 23 heavy dyadic tests.
```

The checker finds two primes of equal characters, solves prime-power congruences, follows the forced path from arbitrary assignments, and checks determinant, minima, primitivity, forbidden points and archimedean bounds by integer arithmetic. It uses $L_1$ for the interval size, $Q$ exactly the largest modulus in $\mathcal L$ or one, and an integral value for the scale $\exp(k_\infty/m)$. The empty support is included. It verifies the elementary prime list in §2. The arbitrary-field construction, the truncated sieve for $L_2$, the Jacobian divisor comparison and the uniform geometric application are symbolic proofs.

1. For review check the simultaneous split at large prime powers, the denominator after projectivizing and the local class dimensions at dyadic primes. The same scale at all embeddings in §2 is essential in (6).
2. Prove the compact height bound independently. Quantify the models and all exceptional equations if applying this transfer to the explicit, as opposed to qualitative, release.
