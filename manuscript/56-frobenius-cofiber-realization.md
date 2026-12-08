# 56 — A ramification-preserving Frobenius cofiber realization

**Status:** exact local derived construction with its inverse limit, natural finite-stage image filtrations, Galois action and additive trace comparisons. This preserves a ramification module that the static Frobenius limit and the fixed-stage periodic Tor towers of Chapter 54 lose. It does not construct an absolute geometric L-function trace or identify the module with continuous inertia cohomology. Track F0.7. Independent review pending. Uses QL1–5 and the classical normal basis theorem.

## CF1. A different actual derived comparison

Use the coefficient rings $U\subset C$ and actual truncated q-Witt orders $W_k$ of Chapter 54. Fix $j\ge0$. For $k\ge j$ take the two-term complex of additive $\mathbb Z_p$-modules
$$
D_{k,j}(C)=[W_k(C)\xrightarrow{F_p^{k-j}}W_j(C)]
$$
in degrees $-1,0$. It is a mapping cone of the indicated actual Frobenius map. The transition from $k+1$ to $k$ is $F_p$ on the source and the identity on the target. It commutes with the differentials. All coefficient-ring automorphisms act on the complex and commute with these maps.

This is not the derived tensor product $W_k(C)\otimes^L_{R_k}R_j$ of QL3. In particular its degree-zero cohomology is
$$Q_{k,j}=W_j(C)/I_{k,j},\qquad I_{k,j}=F_p^{k-j}W_k(C),$$
and its induced transitions are the actual surjections $Q_{k+1,j}\to Q_{k,j}$. In QL4 the positive odd Tor groups have isomorphic underlying finite groups, but their transition maps have extra powers of $p$. Confusing those systems would destroy the following information.

**Theorem CF1.** There is a natural isomorphism
$$
\boxed{\varprojlim_k Q_{k,j}\simeq W_j(C)/W_j(U).}
$$
This is a finite free $\mathbb Z_p$-module of rank $(r-f)p^j$, with its actual coefficient automorphism action. The decreasing filtration by the images of $I_{k,j}$ in this quotient is cofinal with the $p$-adic filtration.

**Proof.** By QL1 the quotient $B_j=W_j(C)/W_j(U)$ is finite free of that rank. For $h=k-j$, QL2 gives
$$
p^h B_j\subset I_{k,j}/W_j(U)\subset p^{\max(0,h-s-j)}B_j .
$$
The middle subgroups are decreasing, since the iterated Frobenius images are. Both bounding filtrations are cofinal in the $p$-adic filtration. The quotients by the middle subgroups consequently have inverse limit the $p$-adically complete module $B_j$: this follows either from cofinality of the two systems or by intersecting the nested closed cosets in the compact module. Every map used here is the original image, inclusion or projection, and is natural in the stated coefficient morphisms. ∎

In particular no arbitrary division by $p$ in a finite torsion group is needed to recover an unscaled transition. It arises from the actual cofiber of Frobenius rather than from renormalizing a Tor group.

## CF2. The full derived limit

Write $W_\infty(U)=\varprojlim_F W_k(U)$. By QL5 it also identifies with the static coefficient limit for $C$. Both the source tower and the constant target tower in CF1 have zero positive derived inverse limits as additive modules: each is a tower of compact finite free $\mathbb Z_p$-modules, and QL5's closed finite-prefix argument proves surjectivity of the difference operator. Taking the derived inverse limit of the actual cone triangle therefore gives
$$R\varprojlim_k D_{k,j}(C)\simeq
[W_\infty(U)\longrightarrow W_j(C)].$$
The map is the projection onto $W_j(U)$ followed by its inclusion. The first map is onto, since the unramified Frobenius transitions are onto. Thus its cohomology is
$$
H^{-1}=\ker(W_\infty(U)\to W_j(U)),\qquad
H^0=W_j(C)/W_j(U),
$$
with all other cohomology zero. The first group is an unramified tail, while the second retains a finite free ramified quotient. This agrees with the direct cokernel computation in CF1. The proof uses the standard exact triangle for the countable-tower derived limit, or equivalently the product difference-map complex termwise; it does not posit a new cohomology theory.

## CF3. Galois action and refinement-compatible trace

Suppose now that $C=O_L$, for a finite Galois extension $L/\mathbb Q_p$ with group $D$ and inertia subgroup $I$. Then $U=O_{L^I}$. At $j=0$ the recovered module is
$$B_0=O_L/O_{L^I},$$
an integral Galois lattice. If $L'/L$ is a further finite extension Galois over $\mathbb Q_p$, put $H=\operatorname{Gal}(L'/L)$, $C'=O_{L'}$ and $U'=O_{(L')^{I'}}$.

**Theorem CF3.** For each finite stage $k$ one has
$$W_k(C')^H=W_k(C),\qquad W_k(U')^H=W_k(U).$$
The additive map $\sum_{g\in H}g$ defines an actual trace from the larger to the smaller order. It commutes with Frobenius, hence gives trace maps of the cofiber towers and recovered quotients. The inclusions give injective maps on the recovered quotients, and trace composed with inclusion is multiplication by $[L':L]$. Trace maps compose in towers and commute with the action of the residual group on the receiving module.

**Proof.** An invariant ghost tuple lies in the product of $D_i(C)$ because the cyclotomic polynomial is monic and each coefficient in its free polynomial basis is $H$-invariant. Such a tuple lies in $W_k(C)$ by the induction of QL1(1): lift its top coordinate in the smaller order, subtract, divide the lower tuple by $p$, and induct. Here the coefficient sublattice $C\subset C'$ is saturated (an integral element of $L'$ in $L$ belongs to $O_L$). This proves the first equality. The same argument applies to $U'$ since $(L')^{I'}\cap L=L^I$; an unramified subfield of $L$ is contained in its maximal unramified subfield, and the inclusion in the other direction follows from that of fields. The sum of the group actions is invariant and thus belongs to the smaller ring's additive module. It commutes with functorial Frobenius. The same construction preserves the unramified submodules. This gives the asserted maps on $B_j$ by CF1. Injectivity of inclusion follows from the same invariant ghost argument and the intersection with the unramified component product. The formulas for composition are the elementary coset sum identities. ∎

At $j=0$ this trace is the ordinary field trace, not divided by the degree. It need not be onto integrally. Dividing by the degree gives a rational retraction after inverting $p$, not in general an integral norm-one map. For higher stages we use the additive Galois sum, not an asserted multiplicative q-Witt trace for arbitrary non-Galois morphisms.

**Trace character.** The rational ghost isomorphism gives $W_j(C)\otimes\mathbb Q_p\simeq L\otimes_{\mathbb Q_p}R_j[1/p]$ as $D$-modules, with trivial action on the cyclotomic polynomial factor; similarly for $U$. The ordinary normal basis theorem identifies $L$ as the regular representation of $D$, and $L^I$ as the regular representation of $D/I$ inflated to $D$. Hence
$$
\boxed{\operatorname{tr}(g\mid B_j[1/p])
=p^j\left(|D|1_{g=1}-|D/I|1_{g\in I}\right).}
$$
In particular the correction has no rational inertia invariants: exactness of rational invariants, applied to $L^I\subset L$, proves this directly, and tensoring by the trivial factor preserves it. Its wild inertia action is not discarded when wild inertia is nontrivial: a nonidentity wild element has trace $-p^j|D/I|$, unlike the identity of this nonzero representation. This is an ordinary finite Galois character recovered from the actual cofiber system.

For clarity, the rational **unramified** summand still carries the Artin inertia-invariant information. For a finite-dimensional representation $V$ of $D$ over a characteristic-zero coefficient field, after extending scalars to split the unramified coefficient field, the invariant part of $V\otimes L^I$ is the equivariant-functions module on $D/I$. Evaluation at the identity coset identifies it with $V^I$. If $\varphi$ is arithmetic Frobenius on the coefficient field, the action of $1\otimes\varphi^{-1}$ gives the usual Frobenius action on $V^I$ in this convention: equivariance is $v_{\sigma g}=\rho(g)^{-1}v_\sigma$. Thus the finite Artin determinant is recovered in degree zero with the conventional orientation. This is the ordinary rational Galois descent of Chapter 17, now accompanied by the actual ramified cofiber correction. It does not assert an integral exact invariants functor or the full continuous inertia cohomology.

## CF4. Exact example and scope

For $L=\mathbb Q_p(\zeta_{p^2})$, $p$ odd, the extension is totally ramified, so $B_0=\mathbb Z_p[\zeta_{p^2}]/\mathbb Z_p$. The character is regular minus trivial. The companion script computes actual integral power-basis Galois substitution matrices using the cyclotomic polynomial, drops the constant basis vector, and checks their traces for every group element at $p=3,5,7,11$. All 178 trace checks and four nontrivial wild actions modulo $p$ passed. The wild action on the quotient is thus concrete even before rationalization.

The recovered object has a precise source and transition law. It is a local, additive derived realization of the lost ramified coefficients, not a reconstruction of ramified relative Habiro cohomology in its entirety. In particular it has no established geometric global trace, archimedean comparison, or identification with the continuous inertia complex. Those are still the required F0.7–8 steps. Neither GP nor unrestricted spectral positivity follows.
