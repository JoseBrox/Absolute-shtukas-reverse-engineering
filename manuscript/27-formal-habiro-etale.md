# 27 — Power-compatible finite étale objects over the formal Habiro ring

**Status:** exact classification with full power isomorphisms and identity normalization. This extends Chapter 26 to a specified inverse-limit coefficient ring. It does not extend arbitrary localized shtuka modifications, nor identify the announced absolute geometry. Track F0.7.

Let $B$ be a commutative ring, and define the formal coefficient ring

$$H_B=\varprojlim_{m,k} B[q,q^{-1}]/((q^m-1)^k),$$

where transition maps go from $(n,l)$ to $(m,k)$ if $m\mid n$ and $l\ge k$. For $B=\mathbb Z$ this is the usual cyclotomic completion; the definition with coefficients in a localized base is used literally, without claiming that localization commutes with the inverse limit.

The cofinality with the product-ideal definition follows directly. Each finite product $\prod_{j=1}^N(1-q^j)$ divides $(1-q^m)^N$ if $m$ is a common multiple of $1,\ldots,N$. Conversely $(1-q^m)^k$ divides $\prod_{j=1}^{km}(1-q^j)$ by selecting the factors with indices $m,2m,\ldots,km$. There is an augmentation $i^*:H_B\to B$ at $q=1$, and the constant inclusion $B\to H_B$ splits it. The substitution $q\mapsto q^n$ defines a continuous endomorphism $\psi_n$ of $H_B$: the substituted polynomial $q^{mn}-1$ is divisible by $q^m-1$.

**Attribution.** The formal coefficient ring is an instance of Habiro's cyclotomic completion. The broader arithmetic Habiro programme is due to Habiro, Scholze and his collaborators Garoufalidis, Wheeler and Zagier; Wagner develops the relative Frobenius-twisted theory. See [background](../references.md#background) and [formal coefficient covers](../references.md#formal-coefficient-covers-and-window-certificates). The full-power, identity-normalized category below is a particular test category. Its finite étale lifting uses the classical invariance under nilpotent thickening (Stacks Project, Tag 04DY); the classification here does not identify it with the general relative Habiro category.

## HE1. Full power comparison

An object is a finite étale scheme $Y$ over $\operatorname{Spec}H_B$ together with **global** isomorphisms

$$\Phi_n:\psi_n^*Y\xrightarrow{\sim}Y\qquad(n\ge1),$$

satisfying $\Phi_{mn}=\Phi_m\circ\psi_m^*\Phi_n$, and restricting to the identity on the fiber at $q=1$. Morphisms are finite étale scheme morphisms compatible with the $\Phi_n$.

**Theorem.** Pullback from $\operatorname{Spec}B$ with the canonical power identifications and specialization at $q=1$ are mutually inverse equivalences between finite étale $B$-schemes and these normalized objects.

**Proof.** Write $B_{m,k}=B[q,q^{-1}]/((q^m-1)^k)$ and $Y_0=i^*Y$. On $B_{m,1}$ the composite of the power map $\psi_m$ with reduction is the constant evaluation at $q=1$: it is so on Laurent polynomials and therefore on the completion, since the maps to this quotient are continuous. Consequently $\Phi_m$ gives an isomorphism

$$\theta_{m,1}:Y_0\times_B B_{m,1}\xrightarrow{\sim}Y\times_{H_B} B_{m,1}.$$

Finite étale schemes over a ring are invariant, as a category, under quotient by a nilpotent ideal. Apply this standard infinitesimal lifting theorem to $B_{m,k}\to B_{m,1}$. Both finite étale schemes already exist over $B_{m,k}$; the given isomorphism has a unique lift $\theta_{m,k}$, and the lift is an isomorphism because its inverse also lifts uniquely.

For $m\mid n$, write $n=ms$. Reduction of $\Phi_n=\Phi_m\circ\psi_m^*\Phi_s$ to $B_{m,1}$ gives precisely $\theta_{m,1}$: the second map is pulled back from the specialization at $q=1$, where it is the identity by normalization. Thus the $\theta_{m,1}$ are compatible for divisibility. Unique nilpotent lifting then proves compatibility of every $\theta_{m,k}$ with the transition maps of the full inverse system.

Both finite étale algebras in question are finite projective modules over $H_B$. A finite projective $H_B$-module $P$ satisfies

$$P\simeq\varprojlim_{m,k} (P\otimes_{H_B} B_{m,k}).$$

Indeed $P$ is the image of an idempotent on a finite free module; the inverse limit commutes with this split idempotent decomposition, and the assertion for finite free modules is the definition of $H_B$. Taking compatible inverse limits of the isomorphisms on the finite étale algebras gives an algebra isomorphism between $Y$ and the constant pullback of $Y_0$.

It is compatible with every power map. To verify this on $B_{m,1}$, compare the two candidate maps $\Phi_j\circ\psi_j^*\theta$ and $\theta$. The restriction of $\theta$ to this layer is induced by $\Phi_m$. Pulling it back by $\psi_j$ is legitimate on the same layer since $\psi_j$ preserves its defining ideal. The first map is induced by $\Phi_j\circ\psi_j^*\Phi_m=\Phi_{jm}=\Phi_{mj}$. Its reduction equals that of $\Phi_m$ by the cocycle and normalization as above. Equality on $B_{m,k}$ follows by unique lifting, and equality over $H_B$ follows from the projective inverse-limit identity.

Finally a morphism between normalized objects is, on $B_{m,1}$, pulled back from its specialization by compatibility with $\Phi_m$. Unique lifting and passage to the inverse limit give the same assertion over $H_B$. This proves full faithfulness and the equivalence. ∎

The same argument works directly for compatible finite étale systems over the rings $B_{m,k}$ equipped with the indicated full power comparisons, even if one has not established algebraization of arbitrary systems as finite projective algebras over $H_B$. We only used the projective inverse-limit identity for objects already given as finite étale over $H_B$.

## HE2. Arithmetic realization and limitations

For $B=\mathcal O_K[1/S]$, HE1 recovers the finite étale category over the indicated unramified arithmetic open from the full-power formal coefficient geometry. Varying $S$ recovers the usual finite Galois category of $K$, as in FE3. The finite-set fiber functor is specialization at $q=1$ followed by a geometric fiber. Thus ordinary finite Galois sets and finite-image representations can be realized via this category, and their ramification can be studied through the integral normalizations and continuous inertia cochains of Chapters 17 and 21.

The full-power hypothesis is stronger than a modification isomorphism only after inverting $[n]_q$. Such a localization can remove precisely the cyclotomic layers that HE1 uses to recover the constant fiber. The normality/finite-normalization argument of Chapter 26 cannot simply be transferred to this non-Noetherian formal ring. We have not proved that these localized comparisons extend, or that more general absolute objects belong to this normalized subcategory.

There is also a distinction from the Frobenius-twisted Habiro rings of number fields of Garoufalidis–Scholze–Wheeler–Zagier, and the relative étale Habiro constructions in Wagner's work. HE1 classifies normalized objects with *full* power comparison on the stated base. It does not identify all twisted étale lifts with the constant scalar extension, or assert that all relative Habiro objects possess these particular isomorphisms. Their comparison is a separate task.

This proves an intrinsic finite Galois test for the full-power formal model, not the global arithmetic comparison or the desired geometric trace.
