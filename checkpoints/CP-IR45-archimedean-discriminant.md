# CP-IR45 — A cubic improvement at the real place

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct input [IR37](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1af328332870a1eef0f76f8c145735e46cec3b2b/research/independent/39-weight-four.md), especially its §§1–2. [Statement, proof and numerical certification](../research/independent/47-archimedean-discriminant.md)

**BN-06, proved here, pending independent review.** For the parity pencil measuring the cubic and fifth moments the logarithm of the absolute discriminant has a negative upper bound of order $m^3$. Four distinguished finite parameters admit a holomorphic continuation of large families of columns. A fifth contribution at infinity comes from the Schur complement and an exterior Cauchy determinant. The estimates hold for bounded-codimension compressions with polynomially bounded coefficients. A conclusion about primes additionally needs nonarchimedean estimates.

**Verification.** Run `python3 -B computations/CP-IR45/check_arch.py` on Python 3.12.14 with the standard library. The checker verifies the local kernel determinant and tests the Schur complement. It certifies the real constants with $8192$ cells, integer square roots and rational bounds for logarithms. The analytic continuation, residue deformation and discriminant inequalities are proved in the note.

```text
1 3/4 0.385335 0.016825 1.110696 => 1.512858
3/4 1/2 0.119185 0.027062 0.326843 => 0.473091
```

1. Adapt the column estimate in the presence of rational zeros and check the changed interval at infinity.
2. Combine with the full residue-class estimates at the finite primes. The target is a positive lower density at the first digit alone.
