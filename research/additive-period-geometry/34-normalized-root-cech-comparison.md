# AP60 — Integral comparison on normalized finite root Čech nerves

**C-007 / CP-C14.** Work with the actual RA26 nonnormal log Kummer/Poincare input and A22/A115–116 complete ordinary syntomic lift. This comparison is at the level of stable-degree scalar cohomology on a specified refinement of the actual finite root Čech representatives. It is not a theorem of normalization descent for the original log-prismatic site, or a full higher filtered coefficient comparison.

## 1. The comparison lemma (including all lower degrees)

Let B be the integer ring of a finite extension of Q_p with finite residue field, Z smooth of finite type over B, K=Frac B, M=p^h, n>=1. Denote the ordinary algebraic syntomic complex of cohomology by S_n(Z)=RΓ_syn(Z,Z/M(n)), and E_n(Z_K)=RΓ_et(Z_K,μ_M^{⊗n}). The natural restriction S_n -> E_n induces an isomorphism in degrees <n and an injection in degree n.

Here the hypotheses and degree range matter. By the multiplicative comparison of Bhatt–Mathew, *Syntomic complexes and p-adic étale Tate twists*, Theorem 5.8, the algebraic syntomic sheaf is the Sato Tate twist on such a smooth model. Sato Lemma 1.3.1, triangle (1.3.3) and Definition 4.2.4 give its restriction map to τ_{<=n}Rj_* μ_M^{⊗n}, with cofiber the residue sheaf placed in degree n. Further passage from the truncated nearby cycles to Rj_* has cofiber concentrated in degrees >=n+1. Derived global sections preserve these lower bounds. Thus the cofiber of S_n(Z)->E_n(Z_K) lies in D^{>=n}, proving both assertions. This is the same triangle used in A115, now retaining the entire lower-degree range.

If Z^• is any cosimplicial diagram of such smooth schemes over finite products of complete DVRs (not necessarily smooth over one common ground DVR), the termwise restriction maps give
\[
 H^i(\operatorname{Tot} S_n(Z^\bullet))
       \longrightarrow H^i(\operatorname{Tot} E_n(Z^\bullet_K)).
 \tag{60.1}
\]
Again it is an isomorphism in degrees <n and an injection in degree n. In fact totalization in the stable derived category is exact on fiber/cofiber sequences. A cosimplicial diagram of complexes concentrated cohomologically in degrees >=n has totalization in D^{>=n}, by the usual cosimplicial spectral sequence with cosimplicial degree >=0 (or the tower of partial totalizations and its connective inverse limit). Hence the termwise cofiber bounds give the stated result. This proof does not assert that the integral normalized diagram is a descent cover. It uses only generic restriction and injectivity in the stable degree of interest.

## 2. Apply to the actual nonunit log class

Retain A115's notation: B=O_L with L=Q_2(E[3]), M=2^h, A_h the actual finite flat division algebra of a marked point P, θ=θ_h the actual theta value, and Y_B=(E^vee)^k. Write K=Frac B and A_h^nor for the product of integer rings in the generic factors of A_h. The generic θ is invertible, though θ need not be a unit in A_h. Let n=k+1.

For any s>=h form the finite saturated root Čech nerve of the single θ chart. In degree j its ordinary algebra can be written
\[
 R_{s,j}=
 A_h[X,\epsilon_1,\ldots,\epsilon_j]/
 (X^{2^s}-\theta,\ \epsilon_1^{2^s}-1,\ldots,\epsilon_j^{2^s}-1).
\]
Here X is the first root, and the other roots are \epsilon_i X; \epsilon_i are units. This is the finite version of RA26's saturated root-ratio presentation. One can equivalently specify the cosimplicial maps by the root and monoid-ratio coordinates, including permutations and repetitions; no inversion of X in the ordinary special-fiber ring is used. It is finite over B, and after inverting 2 the ordinary Čech nerve of the finite étale surjective root map on Spec A_h[1/2]. Let \widehat R_{s,j}^{nor} denote the product of integer rings in all generic field factors of R_{s,j}. (The hat here indicates these complete DVRs, not an asserted normalization of an infinite completed algebra.) Each is finite free over B. The canonical maps from R_{s,j} exist by integrality. The cosimplicial maps extend to these integer rings: they are maps of finite products of fields on generic fibers and send integral elements to integral elements. They give a genuine cosimplicial diagram of schemes
\[
             Z^j_s=Y_B\times_B \operatorname{Spec}\widehat R_{s,j}^{nor}.
\]
Each term is smooth proper over its own finite product of DVRs with perfect residue fields, and the generic diagram is exactly the original finite étale root Čech nerve of Y_{A_h}[1/2]. It follows from étale descent on the generic fiber that the target of (60.1) is the cohomology of Y_{A_h}[1/2]. No integral descent is inferred.

There are now two specified classes in H^n(Tot S_n(Z_s^•)):

- From the RA26 construction take its **finite-stage representative**: the root-ratio Čech cocycle of weight one and degree one at modulus 2^h, given by (X_1/X_0)^{2^{s-h}} in the monoid-ratio notation, and cup it with the k pulled-back ordinary Poincare weight-one classes \alpha_i. The ratio is a genuine unit of order dividing 2^h on the normalized terms. Weight-one syntomic cohomology has the ordinary Kummer comparison used in RA26 (on these regular terms one may use the ordinary algebraic Tate-twist comparison); in degree zero it contains the actual μ_M sections. Its connective truncation gives the strict Čech cocycle. It has the correct cocycle identity and represents the pull of the explicit finite-stage RA26 product. This makes sense algebraically on the normalized nerve, independently of any algebraization theorem for all classes on an infinite completed root tower.
- Pull A115's integral complete ordinary lift \widetilde c on Y_{A_h^nor} back along the augmentation from this normalized nerve. The augmentation exists termwise by the same integral-elements argument.

The two classes have identical generic image: ordinary Čech Kummer of θ at modulus M times the actual Poincare coefficient classes. This follows directly by restricting their defining root data; \widetilde c was uniquely defined by precisely this generic image in A115. By (60.1) in degree n,
\[
 [\gamma_h]_{\operatorname{Tot}S(Z^\bullet_s)}
      =[\widetilde c]_{\operatorname{Tot}S(Z^\bullet_s)}.
 \tag{60.2}
\]
This is an **integral equality of actual cohomology classes on the finite normalized root Čech totalization**, for every s>=h and all finite coefficient levels. There is no 2-power loss or inverse ramification degree. We have used only the explicit finite-stage representative of RA26, not asserted a map from the entire original infinite log-syntomic group back to a finite normalized nerve. In particular (60.2) is stronger than just knowing equality after restriction to the generic fiber of this nerve.

All the refinements s->s+1 are compatible: pullback sends the ratio cocycle to the corresponding ratio power; the augmented ordinary class pulls back unchanged. The coefficient reductions in h and the ordinary normalized trace/projection in A116 are compatible by the original theta norm and Poincare identities. At stage h+1 one may use the finite free chart retaining both preceding theta values as in RA26; normalize the terms of its multi-root nerve. Each generic cover is again finite étale surjective, each normalized term still a product of DVR bases, and the same proof of (60.2) works without change. Thus the diagram with the A116 complete ordinary lifts, their unnormalized trace to Y_B and stable-degree integral tensor projectors has a compatible integral representative of the original explicit log input after these normalized refinements. The trace on the augmentation image is unambiguous: (60.1) implies that the augmentation pullback from H^n(S(Y_{A_h^nor})) is injective, since ordinary stable-degree restriction is injective and generic Čech descent identifies the generic target. This identifies the class there before applying the existing A116 trace, including the nonunit term. At every level the equality is exact; it does not introduce an increasing bound in h or s.

## 3. What is still missing

Equation (60.2) gives an explicit denominator-free comparison refinement and a canonical trace of the particular compatible weighted class **through the normalization augmentation image**. It is not an ordinary or log-syntomic finite-flat transfer on A_h. It does not show that normalized finite root nerves compute the log-syntomic cohomology of the original nonnormal division algebra, nor that equality (60.2) descends to an equality in that original group or in the full higher geometric filtered coefficient object. Those require effective descent for the relevant supported/higher log-syntomic complexes and compatibility with their filtration and Frobenius-pullback realization. Neither Sato's smooth-DVR triangle nor ordinary étale descent supplies those integral assertions. The extra free chart in RA27 is not integrated out on arbitrary log classes by this argument. Keep both the explicit original finite root representative and the refinement equality as marked data; a map that forgets all supported classes is not claimed to give a faithful higher comparison.

A115–116 already supplied complete ordinary trace after normalization; AP60 is a comparison of the explicit RA26 log representative with that ordinary class on actual refined Čech cohomology, not a priority claim for A22's transfer theorem. The degree-one projections still operate on the indicated scalar cohomology groups, not on all higher filtered sheaves. No implication of AP38 or solution to the all-place determinant problem follows.

**Sources:** Sato, Ann. Sci. ENS 40 (2007), 519–588, Lemma 1.3.1 and triangle (1.3.3), published p.523, https://www.numdam.org/item/10.1016/j.ansens.2007.04.002.pdf (page image checked); Bhatt–Mathew, Forum Math. Pi 11 (2023), e1, Theorem 5.8, https://doi.org/10.1017/fmp.2022.21 (published HTML checked). RA26's specific finite log root cocycle uses Park–Østvær's saturated descent and the ordinary weight-one Kummer construction, as scoped in E04. A115–116 are pinned inputs, including the stable-degree residue cancellation, actual normalized trace and projector. No unrestricted log-syntomic descent theorem on a nonnormal algebra is invoked.
