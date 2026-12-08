# 26 — An intrinsic finite Galois category in the cyclotomic coefficient model

**Status:** unconditional finite étale descent/classification theorem for the Laurent-polynomial test geometry. It recovers the usual finite Galois category from power-compatible coefficient covers. It does not construct an absolute cohomology theory, and no such classification for the Habiro completion or arbitrary absolute-shtuka objects is asserted. Track F0.7.

In Chapter 12 the ordinary Galois representation was a separate input attached to a cyclotomic modification module. Here it is possible to recover the finite Galois category from a natural class of covers of the coefficient geometry itself. This requires keeping finite étale algebra or local-system structure, not merely an underlying projective module.

**Sources and scope.** The finite étale and normalization arguments use classical covering-space theory and Grothendieck's Galois-category/descent formalism. In particular the computation of the geometric covers of the punctured line is the usual Riemann existence calculation. See [finite étale classification](../references.md#hyperelliptic-radius-and-finite-étale-classification). Habiro, Scholze, and Kottwitz motivate the arithmetic coefficient setting; FE1–FE3 classify the specified power-compatible finite étale test category, rather than identify it with their constructions.

## FE1. Power-compatible covers

Let $K$ be a number field, $B$ a nonempty open subscheme of $\operatorname{Spec}\mathcal O_K$, and

$$X_B=\operatorname{Spec}_B\mathcal O_B[q,q^{-1}]=\mathbb G_{m,B}.$$

Write $\pi:X_B\to B$ for projection and $i:B\to X_B$ for the section $q=1$. For every positive integer $n$, let $\psi_n:X_B\to X_B$ be $q\mapsto q^n$. Put $X_{B,n}=X_B[1/[n]_q]$.

A finite étale coefficient object is a finite étale $X_B$-scheme $Y$ with isomorphisms

$$\Phi_n:\psi_n^*Y|_{X_{B,n}}\xrightarrow{\sim}Y|_{X_{B,n}}$$

satisfying the same localized cocycle as C1. A normalized object has identity specialization of the extended maps $\Phi_n$ at the section $i$. The extension and the meaning of this specialization are justified next; in particular this normalization is not a request to specialize a localized map at a point where its denominator vanishes.

**Lemma FE1.** Each such $\Phi_n$ extends uniquely to an isomorphism on all of $X_B$. The extended maps satisfy the cocycle everywhere.

**Proof.** $X_B$ is normal and integral. Both sides are finite étale over it, hence are disjoint unions of normal integral schemes, each the normalization of the base in its corresponding generic function field. A generic isomorphism over the function field extends uniquely to an isomorphism of these normalizations, by the integral-closure characterization on every affine open. The localization $X_{B,n}$ is dense, so supplies precisely such an isomorphism. Uniqueness gives the cocycle on the whole base: the two compositions are the same on the dense open where the original identity holds. ∎

The same argument extends morphisms of finite étale covers from the generic point when given over the base function field. It does not apply to arbitrary non-étale finite schemes or to a map of arbitrary vector bundles with possible poles.

## FE2. Geometric monodromy vanishes

**Theorem.** A finite étale cover $Y\to X_B$ for which the displayed isomorphisms exist for all $n$ is canonically isomorphic to

$$Y\simeq \pi^*i^*Y.$$

The isomorphism is the unique one restricting to the identity on the fiber at $q=1$. For normalized objects this gives an equivalence of categories with finite étale $B$-schemes.

**Proof.** First pass to the generic fiber, and to an algebraically closed characteristic-zero coefficient field (one may embed the algebraic closure of $K$ into $\mathbb C$). The Riemann existence theorem identifies the geometric finite étale covers of $\mathbb G_m$ with finite topological covers of $\mathbb C^\times$. The fundamental group is infinite cyclic. In terms of the finite fiber over 1, the geometric monodromy is a permutation $\sigma$. Pullback by $\psi_n$ replaces that monodromy by $\sigma^n$, because the map on fundamental groups is multiplication by $n$.

FE1 gives an isomorphism of the two covers for every $n$. Therefore $\sigma$ is conjugate to $\sigma^n$ for every $n$. Taking $n$ to be the finite order of $\sigma$ proves $\sigma=1$. In fact it would suffice to require pullback compatibility for every prime: their compositions then give the same conclusion. Thus the geometric cover is trivial, a disjoint union of copies of $\mathbb G_m$.

For clarity, descent from this fact can be proved without a choice of generator of the arithmetic fundamental group. Over $\overline K$ a trivial finite étale cover has a unique isomorphism with the pullback of its fiber at 1 inducing the identity on that fiber: all maps between disjoint copies of a connected base are determined by the fiber map. This identification is Galois equivariant by uniqueness. Galois descent gives the canonical isomorphism of the generic $K$-covers with the pullback of $i^*Y_K$.

The cover $i^*Y$ is finite étale over $B$. Both $Y$ and $\pi^*i^*Y$ are finite étale over the normal integral $X_B$, and their generic fibers have just been canonically identified. Normality, as in FE1, extends the identification over all of $X_B$. Any morphism of two such covers is pulled back from its specialization: this is true over $\overline K$ by triviality and connectedness, then over $K$ and over $X_B$ by uniqueness. Therefore pullback and evaluation at 1 are mutually inverse equivalences on the indicated full subcategory of covers.

For the additional modification data, after the canonical identification every $\Phi_n$ is the pullback of an automorphism $\beta_n$ of the finite étale cover $i^*Y$. The cocycle becomes $\beta_{mn}=\beta_m\beta_n$, since the power maps fix the base. In the normalized category all $\beta_n$ are the identity; conversely a base cover pulled back with these identity maps is an object. This proves the claimed equivalence, including morphisms. ∎

Without the normalization the same theorem classifies the objects as finite étale base covers together with an action of the multiplicative monoid of positive integers by commuting automorphisms of that cover. These extra automorphisms are not the noncommuting Galois Frobenius.

## FE3. The recovered finite Galois category and ramification

Allow $B$ to shrink by deleting finitely many closed primes, and identify two covers or morphisms if they agree on a common smaller open. This directed category of finite étale base covers is equivalent to finite étale $K$-schemes:

- Every finite separable extension of $K$ is finite étale after removing its finitely many ramified primes, by normalization and localization. Finite products give all finite étale $K$-algebras.
- Every map on the generic finite étale schemes extends after shrinking, or directly over a common normal finite étale model by the integral-closure argument.

Thus the normalized coefficient cover category in the same directed sense is the usual Galois category of $K$. With the geometric fiber functor at $q=1$ over a separable closure, its automorphism group is $G_K$ (the elementary Galois-category reconstruction for finite étale algebras). Finite Galois sets and finite-image representations can accordingly be read from this coefficient cover category. In particular they are not modeled by the commuting power modification operators.

One can also work with finite-monodromy locally constant sheaves of finite modules, or finite-monodromy free $\mathbb Z_\ell$-lattices, on $X_B$. They are specified by a finite étale trivializing cover and equivariant fiber data. The same monodromy proof applies: restriction from a dense open to the generic point does not lose a morphism between such sheaves (the induced fundamental-group map from a dense open in a connected normal scheme is surjective), and every power pullback isomorphism forces the finite geometric monodromy generator to be trivial. A normalized sheaf therefore descends to $B$ and yields its usual Galois lattice by specialization and passage to the generic fiber. This supplies a realization in the test category with its local-system structure retained. The fact about finite étale covers alone already gives the Galois category, independently of this module formulation.

For a connected cover whose generic field is $L$, its normalization over the full Laurent-polynomial arithmetic base is

$$\operatorname{Spec}\mathcal O_L[q,q^{-1}].$$

Indeed this is finite over $\operatorname{Spec}\mathcal O_K[q,q^{-1}]$, normal (a Laurent polynomial ring over a normal domain), and has fraction field $L(q)$, so is the integral closure in that fraction field. If the cover is Galois, the group action is recovered as its deck automorphisms. At ramified primes the inertia and decomposition data of this normalization specialize at $q=1$ to the ordinary number-field ramification groups. The constructible direct-image realization of Chapter 17 and the integral/continuous correction data of Chapter 21 can then be applied to the recovered Galois lattices.

Thus the arithmetic and geometric Frobenius directions are not confused: the coefficient power map acts on $q$ and eliminates geometric finite monodromy; the residual arithmetic Galois category comes from the actual finite étale base covers. Nonabelian finite Galois groups are allowed.

## Scope of the achievement

FE2 is a classification of a specified **finite étale** subcategory of the Laurent-polynomial model, using classical covering-space and descent theory. It is not a classification of the finite projective modules with modification maps of C1: forgetting the finite étale algebra or finite local-system data loses information (even distinct finite étale covers can have isomorphic underlying generic vector bundles). Nor has an equivalence with the finite étale geometry of the Habiro completion or a global absolute arithmetic base been proved. A full integral absolute theory would need to construct this subcategory and its refinement-compatible ramified realization intrinsically in that larger geometry; the wild cochain and rational trace distinctions of Chapter 21 still apply.

In particular no global cohomological trace formula or spectral positivity follows from this classification. The theorem supplies a successful finite Galois test for the coefficient geometry, rather than a solution of all of F0.7–8.
