# CP-014 — Effective finite-support spectral reduction

**Track:** F0.8. **Status:** closed self-adjoint form realization, finite negative-index bound and failure semidecision proved. Unrestricted positivity open.

[Chapter 22](../manuscript/22-effective-spectral-reduction.md) turns the actual signed explicit formula into a closed lower-bounded quadratic form on each bounded test-support interval. The gamma multiplier grows logarithmically in frequency. The prime translations and trivial-pole correction are bounded perturbations. The resulting self-adjoint operator has compact resolvent.

For length $L$, explicit constants $B,Y$ determined by the conductor, gamma factors and finitely many prime traces give

```math
Q_\rho(f)\ge\|f\|^2-(B+1)\frac1{2\pi}\int_{-Y}^Y|\widehat f(y)|^2dy.
```

Every strictly negative subspace has dimension less than $(B+1)LY/\pi$. Moreover, on the subspace with sufficiently many initial polynomial moments zero, the form is uniformly strictly positive. This holds for every fixed support length. It does not prove positivity on the remaining directions or control the cross terms.

There is also a one-sided, terminating-if-false search for a certified negative witness using rational piecewise-linear tests and explicit gamma integral tails. The algorithm is proved but not implemented in this round.

## Next steps

1. **F0.8:** obtain an effective Schur-complement reduction or independently positive global pairing; do not identify a finite moment test with full positivity.
2. **F0.8:** construct a genuinely arithmetic-geometric trace, deriving rather than importing the local Euler factors, conductor and gamma multiplier.
3. **F0.7:** account for the continuous and integral inertia cochain distinctions in Chapter 21.
4. **F0.5c:** the independent arithmetic global slope theorem remains highest priority. No implication of the sharp cotangent inequality from this spectral construction has been established.
