# A212 — common-bottom support correction and a new obstruction to ordinary arithmetic coupling

Scope A-024. Use CP-067 FL12--14, E18 RA151--154, and A207. This note distinguishes (i) the actual local Tate coefficient, (ii) the underlying common scalar divided-power ring with its two distinct Frobenius structures, and (iii) the original thick theta support and its lagged good-field comparison. They are not identified by assumption.

## 1. Exact relative support charge after sharing the bottom

On the ordinary common scalar ring R of RA153--154 use the two scalar supported complexes
\[
 K_i=[R\xrightarrow{f_i}R],\quad
 f_i=\phi_i(x)^N,\quad \gamma=f_0/f_1=(y/W)^N\in R,
\]
in degrees -1,0. Both f_i are nonzero. The actual scalar comparison s:K_0->K_1 has components gamma and 1, respectively. Its cone is (R/(gamma))[1] by RA154, equivalently by the exact sequence R/(gamma)->R/(f_0)->R/(f_1). The source ideal has not been removed.

Here is a precise common-bottom extension of that support test. Let V_0,V_1 be finite free coefficient modules of equal rank k+1, sharing a primitive rank-one submodule B, with free quotients. The local raw A207 common-bottom coefficient is U=V_0 amalgam_B V_1. Form the **derived** supported pushout
\[
 P=(K_0\otimes V_0)\amalg^{\mathbf L}_{K_0\otimes B}
       (K_1\otimes V_1).
\]
In this formula the second map from K_0 tensor B uses s and the bottom inclusion, not an identification of the two source ideals. There is a natural map to the common-target-support realization K_1 tensor U. In the derived category its cone is exactly
\[
 \boxed{
 \operatorname{cone}(P\to K_1\otimes U)
   \simeq \operatorname{cone}(s)\otimes_R^{\mathbf L}(V_0/B).}
\]
Indeed express each pushout by the cofiber of the difference of the two bottom maps. The resulting commuting diagram of exact triangles has vertical maps s tensor B, (s tensor V_0) direct sum identity, and the asserted comparison. Taking cofibers gives the cofiber of cone(s) tensor B -> cone(s) tensor V_0, as claimed. This proof works in any stable linear category where the indicated tensor products are exact and the shared bottom inclusion is a specified morphism.

At the allowed DVR evaluations of RA154 the lost support term has total length
\[
 k\,v(\gamma)= kN((p-1)d-1)
\]
for the ordinary scalar cusp, and the corresponding kN(d-1) on the corrected scaled dyadic chart with d>=5. In particular at the weight-four test the cost is four times, not zero times, the scalar discrepancy. If both channels carry their actual two marked tops in addition to the pure coefficient and share just the same one bottom line, their quotient by the bottom has rank k+2. With the actual extensions and inclusions used as input, the identical cofiber proof gives (k+2)v(gamma). It does not divide a marking by a power of p or replace a nonsplit extension by its graded pieces. A207's additional symmetric saturation is a separate finite quotient and must also be retained. These exact support corrections are rationally acyclic on the punctured chart, so they do not supply a new nonzero generic regulator.

This is a test of the **underlying ordinary scalar supported diagram** with fixed coefficient modules, not a proof that the original geometric theta support is f_i or that its log-prismatic coefficient is K_i tensor V_i. In particular it cannot be used to manufacture a simultaneous delta-log comparison from the two distinct structures of RA153. The actual two Frobenius endpoints must remain as a diagram.

The lagged FL12 result gives a genuine variable-mark norm on its original cofinal good-field tower, conditional on its pinned comparison inputs. It provides the right formal pattern for a coefficient-bearing pushout: work at a fixed precision over a common earlier-stage base, use the actual pullbacks of the horizontal marks, and keep the commutative diagram including the common bottom and its homotopies when applying the cofiber functor. The preceding calculation identifies the support charge when the scalar comparison RA154 is the supported arrow in such a diagram. It does **not** identify the common Tate module A207 on a multiplicative fiber with the potentially-good dyadic horizontal gauge of FL12. Their local hypotheses differ. The missing map is a comparison of the actual higher coefficient systems in the same supported category, with the bottom map, both divided Frobenius maps and the nonabelian phase matched. Without it neither the cone calculation nor the projection formula supplies a full higher norm. E18's two-cup and nonzero Laurent-series residue obstructions remain binding; there is no one-path splitting asserted here.

## 2. None of the twelve actual lifted elliptic coefficients admits an ordinary global linear coupling with the original pure coefficient

This is a concrete strengthening of the FL13 globalization obstruction, on E_(96/215) at coefficient prime two. It does not use a conjectural comparison of transcendental Tate parameters.

For p=2,3,5,7,17,43 choose the FL4 small cusp coordinates a/c respectively
\[
 96/215,\quad 96/215,\quad 215/96,\quad119/215,\quad119/215,\quad215/96 .
\]
The two actual lifted Legendre parameters are x_0=(a/c)^p and x_1=1-((c-a)/c)^p. Let S_f={2,3,5,7,17,43}. For each lift there is an odd prime outside S_f at which the lifted curve has potentially multiplicative reduction while the original curve has good reduction.

For the first lift strip all S_f-prime factors from |c^p-a^p|; for the second strip them from |c^p-(c-a)^p|. All twelve remaining integers are >1. For example the first two at p=2 are 311,167, and at p=3 they are 76081,28657. The attached exact integer check treats all six p, including the negative 1-x cusp coordinate at 5,43. Since a,c,c-a are pairwise coprime, any prime dividing the remaining integer is coprime to a,c,c-a. The corresponding Legendre parameter is 1 or 0 in its residue field, with nonzero denominator. The numerator 1-x+x^2 of the j formula is a unit. Thus v(j)<0, proving potentially multiplicative reduction. This uses actual rational lifted elliptic curves, not a formal series specialization.

Let V be Sym^k V_2 E(1) of the original curve, k>0. The full inverse image theorem CB77 makes its algebraic monodromy GL_2, hence V is irreducible in characteristic zero (ordinary symmetric powers of the standard two-dimensional representation). For any of the twelve lifts E', a nonzero global equivariant map V->Sym^k V_2 E'(1) would be injective, hence an isomorphism by dimension. But at the new bad prime just constructed the original coefficient is unramified. After a finite splitting extension the lifted Tate representation has nonzero inertia shear (the Tate parameter has positive valuation), whose k-th symmetric power is still nontrivial. Thus no such isomorphism exists. Duality, using the same elliptic determinant twist on both sides, excludes the reverse map as well. This works also after any finite number-field extension, since the nonzero unipotent inertia shear stays nonzero on every finite-index subgroup and the original image stays open.

Consequently even the actual algebraic direct sum W of FL13, with all of its additional bad places allowed, has no ordinary degree-zero equivariant linear coupling to or from the original pure symmetric-power representation. The same holds for the sum of any subset of its components. A construction retaining the original primitive residual cannot simply project to a direct summand of that representation. Relative cohomological couplings, shifted morphisms, higher extensions and boundary-supported operations are not ruled out; their actual source and cup compatibility remain necessary.

This excludes the unshifted pure global coupling route, not every enriched relative construction or every independent lower bound. On the fixed original fiber A211 additionally excludes rank-three global-dual determinants even with auxiliary good support. No claim is made that the same obstruction holds for every arithmetic fiber.

The arithmetic witness check is computations/A36/check_lifted_bad_primes.py. The derived pushout identity above is a direct exact-triangle proof; no prismatic-stack computation is claimed.
