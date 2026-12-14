# CP088-R — Derived character groups and a bounded dynamical-base test

**F0.7a / F0.7b, restricted native algebra.** Extend Support's [Dyn-P](dynamics-pressure-comparison.md#dyn-p-derived-root-refinement-versus-inversion-at-a-fixed-level) and CP087-P. No identification with a rational Witt-space Frobenius or proof of a global arithmetic flow. Deninger's actual [2023 discussion, §4](https://arxiv.org/html/2301.11643v1) identifies missing Steinberg relations in rational cohomology and describes the mod-p additivity condition in the local variant. His [2024 construction](https://arxiv.org/html/1807.06400v4) realizes periodic-orbit packets and the local A_inf/Fargues–Fontaine interface. Those constructions are not assumed to be our base.

## R1. All diagonalizable character groups

For an abelian group M let D_A(M)=Spec A[M] be the actual diagonalizable group scheme over a commutative base A. Its identity cotangent, derived pulled back to the augmentation, has the canonical natural description

$$
e^* L_{D_A(M)/A}\simeq A\otimes_{\mathbb Z}^{\mathbf L}M.
\tag{R1}
$$

The covariance here is in the character group M (contravariant in the group scheme). Proof first for finitely generated M: choose a free presentation 0->R->F->M->0 of finite rank. The group algebra A[M] is obtained from the Laurent polynomial algebra A[F] by imposing x^r-1 for a basis of R. After unimodular changes of the two integer bases, the relations are the independent monic equations x_i^{n_i}-1 in separate Laurent variables. They form a regular sequence over any nonzero A (monic with unit constant term). The usual cotangent presentation pulled back at the identity has [A tensor R -> A tensor F] with the actual inclusion matrix: dlog of a monomial gives its exponent vector. Under a map of presented character groups the conormal generator associated with a relation is carried to the corresponding linear combination of relations at the identity, and dlog to the same exponent matrix in degree zero. Choices of lifts change the two-term chain map by the ordinary resolution homotopy. This proves naturality in the derived category, not merely equality of ranks. For arbitrary M use its filtered union of finitely generated subgroups, the group algebra colimit, and the filtered-colimit/base-change property of the cotangent complex. The derived tensor has the identical filtered-colimit property. This proves (R1) in general.

The root and independent deck maps of CP087-P are literal instances of this theorem. It preserves the entire multiplicative character group, not just the cotangent map over a rational field. It does not preserve nonlinear group-scheme operations merely by forgetting to the linear complex, nor recover addition relations of an arithmetic ring.

## R2. The actual refinement and derived completion

Let A be p-flat, let M be p-primary torsion and p-divisible. Use A tensor^L_Z M (for computations with p-primary M, one may first localize A at the integers prime to p). Derived reduction modulo p^N has only the shifted p^N-torsion group:

$$
(A\otimes^{\mathbf L}M)\otimes_A^{\mathbf L}A/p^N
\simeq (A\otimes_{\mathbb Z} M[p^N])[1].
\tag{R2}
$$

Indeed resolve Z/p^N by multiplication by p^N, and use p-surjectivity on M and p-flatness on A. The actual transition on the shifted torsion is multiplication by p, as follows from the chain map (p,1) of the resolutions for coefficient reduction. It is surjective, by p-divisibility. Thus the derived completion is the shifted inverse limit of the indicated actual torsion modules. In the finite Tate-rank case M=(Q_p/Z_p)^r (as abstract p-primary torsion), a compatible basis of its Tate module identifies the result with \hat A_p^r[1]; no interchange of an inverse and direct limit is needed. This recovers Dyn-P for a single tower and applies to the actual product of root and independent deck towers, with their actual character linear combinations. The statement extends to the all-integer character group Q/Z prime by prime, giving the shifted completed profinite coefficient when A=Z.

Refinement of the root group mu_(p^a) in CP087-P is the power-p *map between different levels*: on character group Z/p^a -> Z/p^(a+1) it is multiplication by p, yielding the direct union Q_p/Z_p. On the other hand iteration of the fixed-level p-power endomorphism is multiplication by p on one finite group; its localization is zero. Rationalization first kills both the finite p-torsion and the refined p-divisible torsion complex, whereas completing the refined complex first and then inverting p can give Q_p^r[1]. This precise distinction generalizes Dyn-P. A Q-linear realization of any actual finite p-primary additive morphism group sends every p-power-torsion morphism to zero; rational spectral data cannot be a faithful integral realization of those phases.

## R3. Narrow base/dynamics decision

Adopt this as a mandatory test for an actual proposed arithmetic Frobenius suspension: a rational return may live in a different realization, but the integral derived refinement must either be retained or its exact loss recorded. Start with one local p-adic Witt/root chart and its character group, actual maps and mod-p addition condition. Deninger's rational Witt construction does not yet include the needed rational Steinberg relations; investigate whether the actual Kummer–Steinberg objects and their original marked homotopies provide a compatible enhancement rather than simply quotienting the rational cohomology algebra by an ideal. The direct computation (R1)–(R2) is not that enhancement. No global arithmetic trace, nonzero original cup, or positivity follows from it.

The other concrete new local result is [CP088-T](joint-lattice-pressure.md). The common duality/positivity and quantum-chaos questions remain long-term hypotheses, not axioms. The finite-image trace test is separately developed in [CP088-A](../../research/grh-comparison/CP088-single-kernel-analytic-criterion.md).
