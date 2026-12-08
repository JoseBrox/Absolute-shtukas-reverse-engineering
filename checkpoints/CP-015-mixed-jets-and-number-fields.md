# CP-015 — Full mixed jets and number-field comparison budgets

**Tracks:** F0.5c, F0.6. **Status:** exact coupled first-layer jet classification and number-field/higher-rank degree identities proved; sharp lower slope open.

[Chapter 23](../manuscript/23-coupled-jet-lattice.md) computes the complete affine lattice of first-layer multivariable Taylor arrays satisfying the actual additive identity and prime-power cyclotomic divisibilities. The variation module is the sum of the three pair-product modules. After truncation by $`T_p^p`$ it is diagonal: a mixed monomial has denominator the product of primes whose exponent equals $p-1$, and pure axes have only their fixed critical congruences. Every mixed coefficient can be independently prescribed. In the ordinary coefficient Hilbert norm the minimum full transverse logarithmic array has length at least $c/2$; after orthogonally projecting away pure axes, the minimum nonzero length is exactly $c/R$. Thus the full first-layer mixed algebra does not itself impose new arithmetic coupling. The general proof is independent of the exact small-instance verification in computations/.

[Chapter 24](../manuscript/24-number-field-quotients.md) handles arbitrary number fields and nonprincipal common fractional ideals. A relaxed logarithmic quotient identifies with the ideal $\mathfrak cD^{-1}$; tensoring by the inverse different gives the exact normalized degree
```math
r_K+d_K-h_2(a:b:c)+\tfrac12\log3.
```
Its extension defect is the wild/outside-boundary different excess. The desired lower slope bound is equivalent to bounded-degree number-field abc. This does not derive number-field abc from rational abc. The chapter also gives a higher-rank exact Plücker height and minor-valuation formula for the determinant budget of simultaneous linear relations.

## Next steps

1. **F0.5c:** introduce structure beyond the unrestricted syzygy module: compatibility across equations, higher-layer restrictions, or an independently justified global analytic norm/positivity theorem. In particular, proving the same minimum $c/R$ again cannot establish that it is subpower.
2. **F0.5c/F0.6:** use NF4 to track exact local gains and global Plücker costs of a genuinely coupled comparison. A bound on average slope as rank grows does not give a lower bound on the relevant rank-one quotient.
3. **F0.5c:** prove the independent lower slope inequality, initially in the rational benchmark, and then its bounded-degree analogue. This remains the primary unproved theorem.
