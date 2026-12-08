# CP-009 — Ramified finite realization and signed spectral criterion

**Tracks:** F0.7–8. **Status:** classical ramified constructible descent and signed explicit formula established; restricted-support positivity proved. Intrinsic absolute descent, global geometric trace and unrestricted positivity remain open.

[Chapter 17](../manuscript/17-ramified-spectral.md) extends the separate finite Galois local-system test to quotient stacks of ramified normalizations. The direct image is intrinsically $`j_*\mathcal V`$, with fibers the correct inertia invariants, including wild primes over characteristic-zero coefficients. It recovers the Artin conductor expression and local Frobenius traces. It does not assert an integral wild-inertia projector.

Using classical Brauer–Hecke meromorphy and the functional equation (not Artin holomorphy), the chapter obtains the signed global explicit formula, including the conductor and gamma factors. The exact positivity condition for the completed signed divisor with the expected trivial-summand poles removed is proved equivalent to having only nonnegative multiplicities on the critical line. The proof uses Gaussian interpolation and smooth compact-support cutoffs. This is a classical Weil-type criterion, not its unconditional global positivity proof.

A genuine restricted estimate is proved: for an actual representation without trivial summands and any test supported in an interval of length $L$,
```math
Q_\rho(f)\ge(\log N_\rho-A_\rho-P_\rho(L))\|f\|_2^2,
```
with fully specified digamma and finite prime-trace terms. A quadratic twist of the standard $`S_3`$ representation gives strict positivity for every nonzero test of support length less than $\log13$. The proof does not cover unbounded support.

## Next steps

1. **F0.7:** construct the generic Galois local system from an intrinsic absolute coefficient category, rather than adjoining it separately; account for ramified integral structures and wild inertia.
2. **F0.8:** build a geometric trace realization of the signed formula, with the Archimedean term derived from that realization.
3. **F0.8:** replace the support-dependent lower bound by a positive form valid on arbitrary test supports. Positivity of the finite test range, or of individual local terms, is not sufficient.
4. **F0.5c:** retain the independent arithmetic cornerstone GP (CP-008). No derivation of one branch from the other is established.
