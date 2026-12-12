# CP-IR49 — A sufficient arithmetic inequality for Jacobian minors

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct inputs [IR47](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d9acfe0d67e2711ce7b89da2e9d44a4420f169bf/research/independent/49-logarithmic-lines.md) and [IR48](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/aeaa8adaf8cea8226fbe034f2c54dbaf928321c6/research/independent/50-one-coordinate.md). [Main text](../research/independent/51-jacobian-minors.md) · [Exact projection check](../computations/CP-IR49/check_projection.py) · [Weak toroidalization](https://arxiv.org/html/1010.6171v3)

**BN-01, BN-02, BN-07 and BN-09, unconditional projection and geometric comparisons, conditional transfer, pending independent review.** For $r=n+1$, the estimate in question bounds the height of the signed Jacobian minors of $r+1$ homogeneous polynomials in $r$ variables by $r$ times the height of their values plus $\varepsilon h(x)$ and the permitted error. The rational-point estimate in dimension $n+1$ suffices for rational logarithmic Vojta in dimension $n$. The all-degree estimate gives the corresponding all-degree assertion, even for varieties over other base fields. Both estimates are open. Equations (5) and (7) identify the actual geometric and arithmetic determinant, and (10) gives an unconditional range.

**Source check.** Abramovich–Denef–Karu Theorem 1.1 and the monomial description immediately following it give simultaneous projective birational modifications over a characteristic-zero field with a prescribed closed subset upstairs. Their §2 requires integral, separated and finite type over the field. Geometric integrality is unnecessary. The application uses smooth projective models, a dominant generically finite morphism and the closed inverse image of the boundary. The log differential matrix has full rank in characteristic zero. In (9) the extra boundary is subtracted before comparing counts.

**Verification.** Run `python3 -B computations/CP-IR49/check_projection.py` from the repository root with the Python standard library. On Python 3.12.14 the output was

```text
basis determinant 1 grid 9 subsets 126
planes off resultant 1500 nonprimitive projections 6192
```

The checker uses $r=2,\ N=4$, the projection

$$
(x,y,z,w)\mapsto(x+tz+t^2w,\ t^2x+y+tw,\ t^2y+z).
$$

Its six independent coefficient rows are unimodular and the two extreme minors on the first coordinate plane are $1,t^4$. For each primitive Plücker point in the test the common factor at any label divides the fixed binary resultant. The common factor of any five projected contents divides the respective Vandermonde. The product test uses the fourth power of the resultant and the fifth power of the least common multiple of the Vandermondes. This checks the finite-place argument in §2 on the indicated inputs.

1. Prove (1) directly in the remaining range, keeping both terms of (3). No Diophantine conjecture enters the calculation of the projected height loss.
2. Transfer the rational-point result to moving fields of bounded degree with the sharp different. Account separately for the towers and exceptional equations of the explicit statement.
