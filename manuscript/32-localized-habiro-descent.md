# 32 — Localized finite étale power comparisons extend over the formal Habiro ring

**Status:** extension of localized comparisons and classification for finite étale algebras over the literal formal Habiro ring with regular excellent arithmetic base. A precise comparison to the twisted relative theory shows why this cannot be identified with the entire absolute category. Track F0.7. No arithmetic height or analytic conjecture is used.

**Attribution.** Habiro's completion and the Frobenius-twisted relative constructions of Garoufalidis–Scholze–Wheeler–Zagier and Wagner are the established coefficient background ([references](../references.md#background)). LH1–LH3 use standard regularity, normality and finite étale extension results on the specified literal completed rings; the precise Stacks Project citations are in [pluriform mass and localized descent](../references.md#pluriform-mass-and-localized-descent). The comparison in LH4 is an application of Wagner's existing relative theory, not a new general Habiro-descent theorem.

## LH1. The finite stages are regular

Let $B$ be the ring of integers of a number field localized at finitely many primes (a localization of $\mathbb Z$ is allowed), and set $R=B[q,q^{-1}]$. It is a regular excellent noetherian ring. For $m\ge1$ write
$$A_m=\varprojlim_k R/(q^m-1)^k.$$
The ring $A_m$ is noetherian and $R\to A_m$ is a flat regular morphism: completion of a noetherian G-ring along an arbitrary ideal is regular (Stacks Project Tag 0AH2). Hence $A_m$ is regular by Tag 0H7S, and in particular normal. It need not be a domain. Every $[n]_q$ is a nonzerodivisor on $R$, and by flatness is a nonzerodivisor on every $A_m$.

The literal formal Habiro ring of Chapter 27 is
$$H_B=\varprojlim_m A_m,$$
using divisibility transition maps. The substitution $\psi_n(q)=q^n$ preserves each completion ideal, since $q^{mn}-1$ is divisible by $q^m-1$, so acts compatibly on all the stages and the limit. No claim that localization at rational primes commutes with this inverse limit is needed.

## LH2. Automatic extension of localized finite étale isomorphisms

**Theorem.** For finite étale $H_B$-schemes $Y,Z$ and any $n\ge1$, an isomorphism
$$Y|_{\operatorname{Spec}H_B[1/[n]_q]}
\simeq Z|_{\operatorname{Spec}H_B[1/[n]_q]}$$
extends uniquely to an isomorphism of the finite étale $H_B$-schemes.

**Proof.** Pull back the finite étale schemes and the localized isomorphism to $A_m$. Each finite étale $A_m$-algebra is finite projective and normal: an étale morphism of noetherian rings preserves normality. The regular element $[n]_q$ is also regular on each finite projective algebra, so the isomorphism over its inversion identifies the algebras in the total quotient rings. A finite normal algebra over a normal noetherian ring is the integral closure of the base in its corresponding total ring of fractions when its generic algebra is finite étale. Indeed its elements are integral over the base, and an element integral over the base is integral over the given normal algebra and hence lies in it. One may check this separately on the finitely many normal domain components. The isomorphism therefore extends uniquely over $A_m$.

For $d\mid m$ the two candidate extensions after base change to $A_d$ agree on the localization at $[n]_q$; uniqueness there proves compatibility. In terms of finite projective algebras $P,Q$ over $H_B$, the module $\operatorname{Hom}_{H_B}(P,Q)$ is finite projective. For any finite projective $V$ over $H_B$ one has
$$V\simeq\varprojlim_m(V\otimes_{H_B} A_m),$$
by the idempotent splitting argument of HE1. This gives an algebra map from the compatible maps of the stages; the algebra identities are detected stagewise by injectivity of the limit description. The inverse maps are compatible as well and yield an inverse algebra map.

Finally localization of a finite projective module $V$ at $[n]_q$ injects into the product of its stage localizations. If $v/[n]_q^k$ maps to zero at every stage, regularity of $[n]_q$ on each stage module makes every $v_m$ zero; the inverse limit identity gives $v=0$. Thus the reconstructed map restricts to the given localized map, and uniqueness holds over $H_B$. ∎

We have deliberately used the normal noetherian stages instead of assuming the non-noetherian limit is excellent, or replacing their completions by the nonreduced quotients $q^m-1=0$ where the localization could lose information.

**Corollary LH3.** Suppose a finite étale scheme over $H_B$ has power comparisons $\Phi_n:\psi_n^*Y\simeq Y$ after inverting $[n]_q$, with the localized cocycle of Chapter 1. All comparisons extend uniquely to global isomorphisms. The global cocycle holds: the two compositions agree on the localization where the original identity holds, and uniqueness of extension proves equality. Specialization at $q=1$ is now well defined before any inversion, and one may impose the identity normalization there.

By Chapter 27, the normalized category of these *localized* finite étale objects is equivalent to finite étale $B$-schemes. Without normalization it consists of constant base covers equipped with commuting monoid actions from their specialization. To see the latter explicitly, let $\beta_n=\Phi_n|_{q=1}$; the cocycle makes these commute and satisfy $\beta_{mn}=\beta_m\beta_n$. In the proof of HE1 replace the layer map induced by $\Phi_m$ with that map composed with the constant pullback of $\beta_m^{-1}$. For $m\mid n=ms$, the reduction of $\Phi_n$ is the layer map for $m$ followed on its source by $\beta_s$, and $\beta_s\beta_n^{-1}=\beta_m^{-1}$. Hence the adjusted identifications glue by unique nilpotent lifting exactly as before. They intertwine the original power maps with the constant pullbacks of $\beta_n$, by the cocycle. This proves the unnormalized classification too. Thus the finite étale localized-descent gap of Chapter 27 is closed for the literal $H_B$ and this arithmetic base. Varying the arithmetic open recovers the finite Galois category, with ramified normalization and integral cochain distinctions as in Chapters 17, 21 and 26.

The extension theorem is about **isomorphisms of finite étale schemes/algebras**. It is false for arbitrary vector-bundle modifications: the Tate object of C1 with multiplication by $[p]_q$ has an actual noninvertible factor at a primitive $p$-th root, so its modification cannot extend to a global vector-bundle isomorphism. The finite étale subcategory is not the whole absolute-shtuka category.

## LH4. Comparison with Frobenius-twisted relative Habiro constructions

The exact relative gluing and specialization results used in this comparison are Wagner's; see the theorem and corollary citations in [pluriform mass and localized descent](../references.md#pluriform-mass-and-localized-descent).

There is a decisive difference between this category and the relative Habiro rings of number fields in the literature. We checked F. Wagner, *q-Hodge complexes over the Habiro ring*, §2.2, Remark 2.8, Theorem 2.9 and Corollary 2.13 (the October 2025 PDF, pp.16,19). The relative object is formed by gluing cyclotomic completions using the completed Frobenius on the coefficient algebra. Remark 2.8 explicitly distinguishes this gluing from the identity gluing of the naive scalar extension. At a finite stage $m$, Theorem 2.9 identifies its reduction modulo $q^m-1$ with the relative $q$-Witt algebra, and Corollary 2.13 identifies the number-field construction with Garoufalidis–Scholze–Wheeler–Zagier.

A concrete obstruction to confusing the two follows from Wagner, *q-Witt vectors and q-Hodge complexes*, Corollary 2.52 (October 8, 2025 PDF, pp.34–35). For an étale $\mathbb Z$-algebra $C$ with $C\hookrightarrow\widehat C_p$ injective, an isomorphism of the truncated $q$-Witt algebra at a level divisible by $p$ with $C[q]/(q^m-1)$ as $\mathbb Z[q]$-algebras forces the completed Frobenius to preserve $C$. This is an established result, not a discovery here.

For illustration take $C=\mathbb Z[1/6,\alpha]$ with $\alpha^3=2$ and $p=5$. The algebra is finite étale over $\mathbb Z[1/6]$ since the discriminant of the cubic polynomial is $-108$, a unit there; the natural map into its 5-adic completion is injective. Any unital $\mathbb Z$-endomorphism of $C$ induces an endomorphism of the real cubic field $\mathbb Q(\alpha)$, so fixes $\alpha$ (the other two cubic roots are nonreal). But in $C/5C$, the fifth power of $\alpha$ is $2\alpha^2$, not $\alpha$, by the monomial basis of the cubic quotient. Therefore the completed Frobenius at 5 does not restrict to an endomorphism of $C$. Wagner's theorem rules out
$$q\text{-}W_5(C)\simeq C[q]/(q^5-1)$$
as $\mathbb Z[q]$-algebras. By the reduction statement of the relative Habiro theorem, the corresponding relative completed stage likewise cannot be the naive completed stage of $C[q]$.

Consequently any proposed equivalence identifying the twisted relative finite-stage system with the normalized constant system of LH3 is untenable in general. The normalized power condition and the precise literal coefficient ring matter. If a twisted relative object were supplied with compatible normalized localized power comparisons on a finite étale algebra over our literal limit, preserving its actual finite-stage reductions, LH3 would force the constant system and contradict this example. We do not assert that every relative Habiro ring algebraizes as a finite étale algebra over that limit, or that its Frobenius morphisms are the same as the $\psi_n$ of LH1.

A full absolute theory must therefore accommodate the completed coefficient Frobenius twists, not erase them by assuming all local-system objects are constant in this naive sense. The proof in LH2 still supplies a clean classified finite subcategory and the explicit scope of automatic extension. Constructing the full twisted category, its integral derived ramification and a global geometric trace remains open.
