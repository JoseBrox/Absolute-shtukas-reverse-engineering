# CP-003 — Integral stabilization at reduced models

**Tracks:** F0.5a–c. **Status:** exact finite comparison proved; global bound open. This supersedes the concern about a potentially nonzero high-pole defect on stable nodal models in [CP-002](CP-002-principal-parts.md).

[Chapter 9](../manuscript/09-integral-stabilization.md) supplies a stronger theorem. A differential regular on the smooth proper generic curve has bounded Taylor coefficients on the residue disc of a smooth section. After scaling so the coefficients have maximum absolute value one, its first unit coefficient occurs at order at most $2g-2$: Weierstrass preparation would otherwise produce too many zeros of a global differential. Therefore integrality of all coefficients is equivalent to integrality of the first $2g-1$.

The residue pairing identifies the dual of the image of the principal-part boundary map with the corresponding finite Taylor-integrality lattice. The latter stabilizes at length $2g-1$, so the former stabilizes as well. Since $H^1(\mathcal O)$ is torsion-free for a proper flat model with geometrically connected reduced special fiber and a section, there is no hidden torsion when passing back from the dual lattice. The high-pole comparison is consequently integral for all $2g\le a\le b$.

This solves the algebraic high-pole comparison even for a stable marked nodal model. It does not assert the individual $H^1(\mathcal O(kP))$ vanish; their torsion can persist but its transition maps are isomorphisms after stabilization.

## Next steps

1. **F0.5a–b:** work with the relative cotangent line of a stable marked model at finite places; use the canonical integral high-pole isomorphism rather than paying a fictitious cohomological defect at every singular fiber. Track stable-model base change, including the normalization of the different and extensions needed for stable reduction.
2. **F0.5c:** at infinity, compare the bounded-coefficient disc metric with an independently defined canonical metric on the same cotangent line. Uniformity as the complex curve degenerates is essential. The four-pointed benchmark in Chapter 8 shows that an upper bound for the resulting arithmetic degree by the reduced conductor is still the fundamental global problem.
3. **F0.5d:** the high-pole nonvanishing and integral descent have no exceptional locus under the stated model hypotheses. A uniform effective construction of an appropriate model and metric over controlled extensions remains to be supplied.
4. **F0.7–8:** separate the absolute coefficient geometry from arithmetic local systems; retain local Euler factors as a mandatory test for any proposed cohomology.

No conjectural target was used in the proof. The result is a finite-place structural advance, not a proof of the global conductor inequality. It is not claimed to be a new theorem in the literature.
