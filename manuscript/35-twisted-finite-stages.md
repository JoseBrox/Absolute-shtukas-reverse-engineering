# 35 — Explicit Frobenius-twisted finite cyclotomic stages

**Status:** exact construction and fully faithful finite étale realization on the unramified arithmetic opens, with actual CRT-index accounting and a nonconstant example. This is a concrete specialization of Wagner's existing relative Habiro gluing, not a new construction of relative Habiro cohomology in its full generality. General ramified coefficient objects, the absolute category and its global trace remain open. Track F0.7. Independent review pending.

**Attribution.** This chapter specializes Wagner's established relative Habiro/q-Hodge gluing to the stated finite étale coefficient algebras. See *q-Hodge complexes over the Habiro ring*, §2.4–2.9 and Lemma 2.12, and the precise version and page information in [pluriform mass and localized descent](../references.md#pluriform-mass-and-localized-descent). The underlying arithmetic Habiro programme is due to Habiro, Scholze and the work of Garoufalidis–Scholze–Wheeler–Zagier. The CRT lattice computation uses classical cyclotomic resultants ([references](../references.md#cyclotomic-and-q-calculus-precedents)); the explicit finite-stage formulas and full-faithfulness argument here are a specialization, not a claim to originate the general relative construction.

## TH1. The finite-stage order

Let $B=\mathbb Z[1/S]$, with $S$ a finite set of rational primes, and let $C$ be a finite étale $B$-algebra of positive constant rank $r$. Write
$$
R_m=B[q]/(q^m-1),\qquad D_m=\prod_{d\mid m}B[q]/\Phi_d(q).
$$
The natural CRT map embeds $R_m$ into $D_m$ as a full lattice; it is an isomorphism after inverting $m$. For a prime $p\notin S$ the algebra $C_p=C\otimes_B\mathbb Z_p$ is finite étale, and has its canonical coefficient Frobenius $\varphi_p$, the unique automorphism lifting the $p$-power Frobenius of $C/pC$. This is the ordinary unramified Frobenius lift, given by finite étale lifting over the complete DVR. It is not assumed to be a global automorphism of $C$.

For $p\mid m$, $p\notin S$, let $\tau_p$ be the automorphism of $(C\otimes_B D_m)\otimes_B\mathbb Z_p$ acting on the component indexed by $d$ as $\varphi_p^{v_p(d)}$ on its coefficients and fixing $q$. Define the ring
$$
W_m(C)=\{z\in C\otimes_BD_m:\ \tau_p(z)\in C_p\otimes_B R_m
\text{ for every }p\mid m,\ p\notin S\}.
$$
The containment on the right is inside the $p$-completed product. The common CRT lattice can be replaced by its image modulo a sufficiently large $p$-power when testing the condition, since it is of finite index. Thus this definition is also an exact finite algorithm given a presentation of $C$. It implements the orientation of the relative gluing in Wagner §2.7: in a common completed overlap the coefficient at the $pd$ layer is sent to the $d$ layer by $\varphi_p$.

**Theorem TH1.** The ring $W_m(C)$ is a finite étale $R_m$-algebra of rank $r$. Its CRT product-component reductions are canonically the indicated $C\otimes_B B[q]/\Phi_d$. At $p\mid m$, $p\notin S$, its completion is identified by $\tau_p$ with the ordinary base extension $C_p\otimes_B R_m$. At the other primes there is no nontrivial local gluing condition.

**Proof.** Each required local lattice contains a fixed sufficiently large $p$-power times the full product lattice, and is contained in that product. Taking the inverse images of their finite quotient conditions defines a full $B$-lattice, whose completions are the specified local lattices: this follows from CRT for the finitely many distinct rational primes. The conditions are closed under multiplication, and contain the image of $R_m$ because all $\tau_p$ fix the base coefficients and $q$. Hence $W_m(C)$ is a finite algebra over the noetherian ring $R_m$.

After extending the base $B$ to $B[1/m]$, it is $C\otimes_B R_m[1/m]$ by ordinary CRT. After extending to $\mathbb Z_p$ at each noninverted $p\mid m$, it is isomorphic via $\tau_p$ to the ordinary finite étale extension of $R_m\otimes_B\mathbb Z_p$. The family consisting of these flat maps and $B[1/m]$ is faithfully flat (their spectra cover that of $B$). Finite étaleness and rank descend along it. At each component the projection map defines an $R_m$-algebra homomorphism
$$W_m(C)\otimes_{R_m}B[q]/\Phi_d\longrightarrow C\otimes_B B[q]/\Phi_d.$$
After the same flat base changes it is an isomorphism: at a completed prime the two identifications differ only by the coefficient automorphism $\varphi_p^{v_p(d)}$. Faithful flatness proves the global assertion. ∎

## TH2. Exact finite lattice index at every prime

For a noninverted prime $p\mid m$, write $m=p^k u$, $(p,u)=1$. Then
$$
\boxed{\operatorname{length}_{\mathbb Z_p}((C\otimes_BD_m)_p/W_m(C)_p)
=r\,u\,\frac{p^k-1}{p-1}.}
$$

**Proof.** The automorphism $\tau_p$ preserves the full product lattice and identifies the sublattice with the ordinary CRT image, so it leaves its index unchanged. Since $C_p$ is free of rank $r$ over $\mathbb Z_p$, this index exponent is $r$ times the base CRT index exponent. Compute the latter after a finite unramified extension of $\mathbb Z_p$ containing all $u$-th roots of unity; length over the extended DVR is unchanged. The polynomial $q^m-1$ splits there into $u$ groups, each indexed by a distinct residual $u$-th root and, after scaling that root to one, consisting of the factors of $X^{p^k}-1$. The groups are coprime over the extended DVR, since their mod-$p$ roots are distinct. Within each group the factors are $\Phi_{p^j}(X)$ for $0\le j\le k$, and the exponent of the index of the product map is the sum of the pairwise resultant valuations, by the two-polynomial exact sequence of C3. For $i<j$, $\Phi_{p^j}$ reduces to $p$ modulo $\Phi_{p^i}$, hence that valuation is $\varphi(p^i)$ (with $\varphi(1)=1$). The sum is
$$
\sum_{i=0}^{k-1}(k-i)\varphi(p^i)=\sum_{j=0}^{k-1}p^j=\frac{p^k-1}{p-1}.
$$
Multiply by $u$ and $r$. ∎

No new conductor saving follows from twisting; the index is exactly the same as for the ordinary CRT order.

## TH3. Transitions and actual relative Habiro completions

If $d\mid m$, the component-forgetting projection sends $W_m(C)$ to $W_d(C)$ and induces
$$W_m(C)\otimes_{R_m}R_d\simeq W_d(C).$$
To prove it use the local description in TH1. The exponents of $\tau_p$ on the retained factors are unchanged, and ordinary CRT and reduction from $q^m-1$ to $q^d-1$ commute. The assertion follows after the faithfully flat cover used there, including the case $p\nmid d$.

Put $A_m=B[q]^\wedge_{q^m-1}$, the literal complete base ring of Chapter 32 (the variable $q$ is a unit in the completion). The standard equivalence of finite étale algebras over a complete noetherian ring and its reduction modulo the completion ideal gives a unique, up to marked isomorphism, finite étale lift $\widehat W_m(C)$ with specified reduction $W_m(C)$. These form a compatible system: base changing the lift along $A_m\to A_d$ gives the lift of $W_d(C)$ with its indicated marking, so the unique identifications satisfy the transition laws.

These are the finite completed relative stages of Wagner, *q-Hodge complexes over the Habiro ring* (arXiv:2510.04782, October 9, 2025 version), §2.7 and Theorem 2.9, with perfectly covered base $B=\mathbb Z[1/S]$ carrying identity Adams operations. To check the identification, use the component description and completed overlap equivalences in §2.4, §2.5 and §2.7: away from $m$ the components are untwisted; at $p\mid m$ they are identified by powers of the completed coefficient Frobenius. The same untwisting $\tau_p$ gives the canonical ordinary local model at that prime, and the reductions modulo $q^m-1$ in the two constructions have identical CRT images inside the marked component product. Equivalently, on each completed overlap the condition is the graph of $\varphi_p$ from the $pd$ component to the $d$ component, exactly the orientation in the diagram in the proof of 2.9. The faithfully flat description of the finite reduction above determines that reduction, and unique finite étale lifting gives the completed identification. Only the finite étale case is used here, as required in §2.7 and the proof of 2.9. We make no claim for arbitrary coefficient algebras.

Thus the inverse system gives the genuinely twisted relative Habiro realization on these unramified opens. Its inverse limit can be formed as a ring. We do not assert that every finite étale inverse system algebraizes as a finite projective module over the literal infinite-limit ring, or that its comparison maps are the ordinary power isomorphisms of HE1.

## TH4. Full faithfulness and recovery of arithmetic Frobenius

The construction is functorial in $C$: a finite étale algebra morphism commutes with the canonical completed Frobenius by uniqueness of the lift, hence preserves every local CRT condition. It preserves products and tensor products by TH1, checked after the same flat cover and using the component identifications.

**Theorem TH4.** If every prime divisor of $m$ lies outside $S$, the functor $C\mapsto W_m(C)$ from finite étale $B$-algebras to finite étale $R_m$-algebras is fully faithful. Its inverse on the essential image is restriction to $q=1$. The same statement holds for the indicated completed finite étale lifts with the transition marking, and for systems indexed by positive integers supported outside $S$.

**Proof.** Given a morphism between $W_m(C)$ and $W_m(C')$, restriction at $q=1$ gives a morphism $f:C\to C'$. Compare it with the morphism induced by $f$. It suffices to show these agree on every cyclotomic component, since the maps to their rational component product are injective on the algebras.

Induct on the divisor $d$ of $m$; the claim at $d=1$ is the choice of $f$. If $d>1$, choose $p\mid d$, and write $d=p^a u$ with $p\nmid u$. By induction the two maps coincide on $W_u(C)$ after restriction; indeed they coincide on each divisor component of $u$ and hence on the entire product subring. Pass to the $p$-completion of $W_d(C)$ and the base $R_d\otimes_B\mathbb Z_p$. After reduction modulo $p$ the further quotient $q^u-1=0$ has nilpotent kernel, because $q^d-1=(q^u-1)^{p^a}$ in characteristic $p$. Finite étale morphisms over this base are determined first by reduction modulo $p$ (the base is complete, hence a henselian pair with $p$), then by the indicated nilpotent quotient. By TH3, the two maps agree on this quotient. They therefore agree over the $p$-completed stage. Their cyclotomic $d$ component maps agree after $p$-completion and hence before completion, because the coefficient component lattices are torsion-free finite $B$-modules, with injective maps to their $p$-completions. This proves the induction. Fully faithfulness of the completed lifts follows by unique lifting of finite étale morphisms; the assertion for systems follows stagewise. ∎

The condition on prime divisors of $m$ is important. An inverted prime supplies no such gluing; its separated components can carry independently chosen morphisms without further data. Nor do we claim that every finite étale algebra over $R_m$ belongs to this essential image.

For $m=p$, the concrete order is especially simple:
$$
W_p(C)=\{(x,y)\in C\times C[q]/\Phi_p:\ 
x\bmod p=\varphi_p(y\bmod (p,q-1))\}.
$$
Indeed $(q-1,\Phi_p)=(q-1,p)$ and the ordinary two-layer CRT image is the fiber product of the two quotients over $C/pC$. This formula recovers the *graph* of the coefficient Frobenius on the residue algebra from the order with its marked component identifications. It recovers its completed lift uniquely by finite étale lifting. For a finite étale Galois torsor the residue-algebra Frobenius acts on geometric points by $p$-power on their values; its action on equivariant functions gives the usual arithmetic Frobenius, as in RS1 and AFG2. The geometric point labels can have noncommuting Galois Frobenius across different rational primes; the completed coefficient automorphisms here are not required to commute globally or to extend to $C$.

By varying $S$ to invert all ramified primes of each finite extension and retaining the indicated systems at noninverted prime levels, these realized coefficient objects recover the ordinary finite Galois category of $\mathbb Q$. This is a category with marked arithmetic gluing, not a claim that arbitrary covers of the relative Habiro spectrum descend. The ramified primes are absent from this construction; the integral normalizations and continuous inertia data of Chapters 17 and 21 remain separate inputs there.

## TH5. An actual nonconstant cubic test

Take $B=\mathbb Z[1/6]$, $C=B[\alpha]/(\alpha^3-2)$. This is finite étale over $B$ by its discriminant $-108$. At 5 the coefficient Frobenius satisfies $\varphi_5(\alpha)\equiv2\alpha^2\bmod5$. Thus the pair $(2\alpha^2,\alpha)$ in the $m=5$ marked product satisfies the twisted overlap congruence, but not the ordinary untwisted one. At 7 the residue Frobenius maps $\alpha$ to $4\alpha$; the cubic has no root modulo 7. These are precisely the residue actions of the transposition and three-cycle in the splitting field of the cubic.

The companion standard-library script constructs the actual residue matrices at stages 5,7,25,35, Hensel-lifts the coefficient Frobenius modulo the required prime powers, and verifies the twisted lattice indices using DVR elimination. The result is a concrete finite-level computation, not a proof of the universal Galois or spectral conjectures. See [computations](../computations/README.md).

The important distinction from Chapter 32 is that the gluing changes the actual order while keeping its finite-stage étaleness. It recovers completed arithmetic Frobenius data intrinsically in this marked relative subcategory. We do not obtain a geometric trace formula from it, or a full absolute shtuka theory including wildly ramified coefficients.
