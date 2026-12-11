# AKS24–27 — Nonabelian global base, retained Kummer relation jets and exact local comparison

F0.7a / F0.5c-D, CP-075; base CP-074 be32d7edcbd2f25cb57716ab39ec9a30056c1ff1. Use AKS18–23, FL19/20/23/24, and the actual local Tate parameters, not modified Frobenius endpoints. The new specialist interface is pinned in the [CP-075 audit](89-CP075-specialist-audit-and-marked-digit.md). The independently computed canonical base degree and the coefficient comparison below are **different** constructions. No theorem identifying their finite-real determinants is proved.

## AKS24. Global nonabelian root refinement with an independently bounded canonical determinant

Let $a+b=c$ be a positive primitive triple, $S$ the prime support of $abc$, $S'=S\cup\{3\}$, and $E=E_{a/c}$ the actual Legendre curve. Let $L=\mathbf Q(E[3])$ be its full 3-division field, $G=\operatorname{Gal}(L/\mathbf Q)$. Thus $[L:\mathbf Q]=|G|$ divides $|\operatorname{GL}_2(\mathbf F_3)|=48$. The normalization $B=\mathcal O_L$ is finite free over $\mathbf Z$. Use the actual quotient stack

$$
\mathcal Y=[\operatorname{Spec} B/G].
$$

Here $G$ is the constant finite group, not a diagonalizable group scheme. For $p\in S'$ write $D_p$ for the sum of the reduced prime divisors above $p$ on $\operatorname{Spec}B$, descended with its canonical $G$-equivariant divisor line and section to $\mathcal Y$. Write $e_p$ for the ramification index and $\delta_p$ for the local different exponent, normalized by a uniformizer. We have $e_pD_p=\operatorname{div}(p)$ as Cartier divisors. Give $\mathcal Y$ the associated reduced log structure along these divisors.

For each positive integer $N$, form $\mathcal Y_N$ by taking the simultaneous $N$-th roots of the $D_p$ on $\mathcal Y$. Its root-of-line-and-section description gives the morphisms for $N\mid M$, compatibly with composition and independent of all uniformizers. Raising the root line and section over $D_p$ to the $e_p$-th power gives an $N$-th root of the actual divisor $(p)$ on $\operatorname{Spec}\mathbf Z$. In particular there is a compatible map

$$
\mathcal Y_N\longrightarrow X_{S',N}
$$

to the global root stack of AKS18, for every $N$. Pull back the finite pre-dlog Kummer 1-motive realizations, including their marked fibers and actual root choices, by this map. The original quotient-stack projection retains the full finite division-field action. This constructs a simultaneous nonabelian **test base**, not a claim that the actual higher theta/FW–Nygaard coefficient is already defined on it.

**Exact degree.** The atlas $\operatorname{Spec} B\to\mathcal Y$ is a strict étale $G$-torsor in the stack sense. It is not the ramified tensor cover of the coarse scheme. At a completion above $p$ write $A=\mathbf Z_p$, $B_p=\mathcal O_{L_w}$, with maximal unramified coefficient ring $W$. Present $B_p$ by an Eisenstein polynomial $F(T)$ over $W$, with uniformizer $\pi$. The ordinary and absolute logarithmic cotangent presentations are respectively

$$
[B_p\xrightarrow{F'(\pi)}B_p],
\qquad
[B_p\xrightarrow{\pi F'(\pi)}B_p]
$$

in degrees $-1,0$ (use the logarithmic presentation of AKS10/14). The first determinant exponent is $\delta_p$, the second $\delta_p+1$ at a logged prime. Away from $S'$ there is no ramification: the Legendre curve has good reduction at odd $p\nmid abc$, and at $p\ne3$ the 3-torsion of its good elliptic model is finite étale over the local base. The associated geometric generic inertia is therefore trivial. The prime 2 belongs to $S$.

On the ordinary local $N$-th root of the reduced divisor on $\operatorname{Spec}B_p$, use $C=B_p[z]/(z^N-\pi)$ and the genuine fppf action of $\mu_N$. The exact ordinary relative cotangent determinant computation in AKS18 gives exponent $N-1$ in the $z$-valuation, including when $p\mid N$. The logarithmic relative cotangent is zero by the strict smooth atlas calculation there, now over $B_p$ with its log structure. Transitivity and étale pullback therefore compute the absolute determinants on $\mathcal Y_N$. Normalize finite contributions by $e_pN$ on the local root atlas and take the unit real metric in the canonical generically acyclic determinant trivialization. This is the intrinsic choice used in AKS18, not a metric imported from the marked cotangent source. One obtains

$$
\begin{aligned}
\widehat{\deg}\det L_{\mathcal Y_N/\mathbf Z}
 &=\sum_{p\in S'}\left(\frac{\delta_p+1}{e_p}
             -\frac{1}{e_pN}\right)\log p,\\
\widehat{\deg}\det L^{\log}_{\mathcal Y_N/\mathbf Z}
 &=\sum_{p\in S'}\frac{\delta_p+1}{e_p}\log p .
\end{aligned}
$$

These formulae follow by adding the two actual determinant exponents after base change (ordinary exponent $N\delta_p+N-1$, log exponent $N(\delta_p+1)$); they are invariant under a further atlas extension by normalized valuation. The displayed logarithmic complex includes the ordinary log prime contribution and the true log different. In particular its relative logarithmic determinant over the reduced logged integer base has normalized exponent $(\delta_p+1-e_p)/e_p$; this is exactly the relative different term of AKS10, not a normalization that discards it.

There is a uniform independent upper bound. In the totally ramified Eisenstein presentation of degree $e_p$, the nonzero derivative terms $i a_i\pi^{i-1}$, including the leading term $e_p\pi^{e_p-1}$, have valuations distinct modulo $e_p$. Thus $\delta_p\le e_p-1+e_p v_p(e_p)$. The maximal unramified extension adds no different. Since $e_p\mid48$, both displayed degrees are bounded above by

$$
\boxed{\log\operatorname{rad}(abc)+4\log 2+2\log 3.}
$$

At tame primes $p\ge5$ equality $\delta_p=e_p-1$ follows from the same derivative formula (the leading term is strictly least). At an unramified logged prime $e_p=1,\delta_p=0$. On FL23's actual dyadic good fields in depths 1,2,3 the sharper upper bounds for $(\delta_2+1)/e_2$ are $22/8,54/24,54/24$. No unbounded radical depth is charged by the root refinement. The finite division field does depend on the curve; this is an explicit uniformly bounded-complexity auxiliary choice, with its full normalized discriminant/log different included, not a proof of the stronger fixed-object independence condition of AKS5.

**Nonabelian residue.** In AP149's dyadic domain, the completion of this global division field gives the actual local good field. On the reduced geometric residue gerbe of $\mathcal Y$, the wild inertia $P=Q_8$ acts genuinely on the actual good-model coefficient. The character of $P$ on the divisor line is trivial on geometric points, since the residue multiplicative group in characteristic two has no nontrivial 2-primary torsion. After adjoining the root line, the stabilizer over this gerbe consists of pairs of an inertia element and a scalar on the root line whose $N$-th power is its divisor-line character. Thus the original $P$ embeds on geometric points by $g\mapsto(g,1)$, and the pullback of the actual coefficient still has its original $P$-action. The root refinement is not a replacement of this action by a diagonalizable grading. This complements AP149's obstruction to pulling the actual pure coefficient back from $X_{S',N}$ alone.

As in AKS18, the generic fiber of $\mathcal Y_N$ is $\operatorname{Spec}\mathbf Q$, so the ordinary and log cotangent complexes are rationally acyclic. A canonical determinant degree is not itself a nonzero rational marked differential. The new base retains actual nonabelian inertia and Kummer torsors with a controlled independent degree, but no nonzero rational comparison of the actual marked arithmetic coefficient to that determinant is established. In particular the determinant calculation cannot circumvent AKS17 by declaring its generic trivialization to be the desired KS map. The missing raw supported comparison remains precisely the AP150/FL24 interface, with both unmodified endpoints.

Sources: AKS18–19, AKS10, AP149–150 and FL20/23; the standard root-stack quotient and compatible line definition are in Talpo–Vistoli, *Infinite root stacks and quasi-coherent sheaves on logarithmic schemes*, [arXiv:1410.1164](https://arxiv.org/abs/1410.1164), Lemma 3.12 and Corollary 3.13 (p.16 rechecked including the page image). The local stack determinant follows from the explicit AKS18 calculation, not an external theorem about wild prismatic cohomology.

## AKS25. Retain the AKS23 relation by its ideal jets at the coefficient prime

Keep the actual three local rank-two Tate extensions on a matching place $p=\ell$ in AKS23. Their common-bottom pushout is $H$ of rank four, with bottom $B_0=\mathbf Z_p(1)$ and top $\mathbf Z_p^3$. Assume the actual half-nome columns have rank two, contain a unimodular pair, and all pairwise determinants are nonzero, as proved on AT-1 in AKS22–23. The kernel of the actual integral Kummer connecting map is the primitive rank-one line $R_p$ of AKS23; at two use the squared periods so the sign torsion is killed. Since its connecting class is zero and $H^0(\mathbf Q_p,B_0)=0$, it has the unique invariant lift in $H$. Denote that lifted line by the same symbol.

Form the canonical homogeneous relation ideal $I$ in $\operatorname{Sym} H$ generated by $R_p$, and for $0\le L\le k$ form its order-$L$ relation-jet coefficient

$$
J_{p,L}=\big(\operatorname{Sym} H/I^{L+1}\big)_k(1).
$$

All terms and the actual three channel maps are integral Galois representations. Here $L=0$ gives AKS23's compressed coefficient $W$ and $L=k$ the full symmetric power of the joint coefficient. In particular this is a genuine thickening of the old relation quotient, not a freely assigned extra evaluation row. The line in degree one of the relation ideal carries the previously lost cohomological direction.

Choose the pair of original top generators whose Kummer determinant is a unit. In coordinates $b,X,Y,Z$ for $H$ with common bottom $b$ and invariant relation generator $Z$, the third top can be written $aX+b_1Y+Z$ after an integral bottom shift of that original top basis. Indeed the coefficient of the omitted channel in the primitive relation is a unit, and the invariant lift fixes the actual bottom adjustment. The submodule spanned by the chosen channels is stable under Galois, and the relation gives an invariant direct complement; no Hodge or higher-prismatic splitting is claimed. In these coordinates the relation-jet coefficient is freely spanned by monomials with $Z$-degree at most $L$.

The original common-bottom FL19 coefficient $U_p$ maps to $J_{p,L}$ by its three actual inclusions. Decompose the underlying lattice by total top degree $j$, using the common factor $b^{k-j}$. In degree 0 the common bottom is unchanged. For $j=1$ the three actual top vectors generate the full rank-three top lattice if $L\ge1$. For $j\ge2$ they give the columns

$$
X^j,\quad Y^j,\quad
\sum_{l=0}^{\min(j,L)}
   \binom jl Z^l(aX+b_1Y)^{j-l}.
$$

The first two columns are unit pivots; after eliminating the corresponding pure powers the third has a nonzero entry for every $L\ge1$ (the $Z$-coefficient alone suffices). Thus

$$
U_p\hookrightarrow J_{p,1}
$$

is an actual injection, not just an injection of the individual channels. Its rank is $3k+1$ and the target rank is $(k+1)^2$. The composite with $J_{p,1}\to J_{p,0}$ recovers AKS23; the image of its lost relation is the actual invariant $Z$ times $b^{k-1}$ with the common twist. The original kernel is retained with unit coefficient. In higher order the same conclusion holds. At order zero the previously proved rank-one kernel remains.

Put $m=\min(v_p(a),v_p(b_1))$. For $j\ge2$ the exact one nontrivial saturation factor in this block has exponent

$$
g_{j,L}=\min\left(g_{j,0},
   \ \min_{1\le l\le\min(j,L)}
       \big[v_p\binom jl+(j-l)m\big]\right),
$$

where $g_{j,0}$ is AKS23's interior binomial content; an empty minimum has value $+\infty$. To prove it, the $Z^l$ component is disjoint from the other components. Its least coefficient valuation is $v_p\binom jl+(j-l)m$: the lower bound follows from the binomial expansion and equality holds at the pure power of the variable with smaller coefficient valuation. In the $l=0$ component only the mixed terms remain after the two pivots. These are all the entries of the single remaining column. Hence the cokernel torsion is cyclic per degree $j$, and its total length is $\sum_{j=2}^k g_{j,L}$, with maximal exponent $\max_j g_{j,L}$. For $L=k$ the entry of $Z^j$ is a unit, so the entire image is primitive. This proof uses ordinary symmetric powers (no division by a factorial).

At weight four the exact **saturation lengths** for orders $L=0,1,2,3,4$ are

$$
\begin{array}{c|ccccc}
p&0&1&2&3&4\\ \hline
2&15&9&4&3&0\\
3&4&1&1&0&0\\
5,7,17,43&0&0&0&0&0
\end{array}
$$

The first-jet factors $(g_{2,1},g_{3,1},g_{4,1})$ are $(2,2,5)$ at 2, $(0,1,0)$ at 3 and zero at the other four primes. Rank at $L=1$ is 25 with rank-13 image and rank-12 free cokernel. These are actual local lattice comparisons of the three Tate channels, not a statement that the full supported theta coefficient is rank 25. The order-zero torsion lengths at 2 and 3 reproduce AKS23.

**Cohomological carrying.** All rational graded pieces of the cokernel of $U_p\to J_{p,L}$, $L\ge1$, have positive Tate twists. Thus its rational $H^0$ vanishes and $H^1(U_p[1/p])\to H^1(J_{p,L}[1/p])$ is injective. By perfect local Tate duality the dual restriction is onto the entire original $H^1(U_p^D[1/p])$. In contrast to AKS23, no annihilator condition on the joint K-line is required. In particular all original local marked values can be retained simultaneously, not just the root projection or a specified marked subspace.

For an integral bound first replace the image by its saturation. Its dual-to-original restriction has cokernel killed by $p^{s_L}$, $s_L=\max_{j\ge2}g_{j,L}$. The saturated free quotient in the jet coefficient has a filtration with Tate weights among $1,\ldots,k-1$: degree 0 and degree 1 are filled integrally, and the other top degrees $j\ge2$ have weight $k-j+1$. The lattice filtration can be taken saturated, by intersecting the rational bottom filtration with the quotient lattice; the rational grades are scalar Tate representations and therefore their integral lattices have that scalar action. The degree-two local cohomology of its Tate dual is killed by $p^A$, where

$$
A=\sum_{i=1}^{k-1}a_{p,i},\qquad
a_{p,i}=
\begin{cases}
0,&p>2,\ (p-1)\nmid i,\\
1+v_p(i),&p>2,\ (p-1)\mid i,\\
1,&p=2,\ i\text{ odd},\\
2+v_2(i),&p=2,\ i\text{ even}.
\end{cases}
$$

Indeed $a_{p,i}$ annihilates the invariants of $\mathbf Q_p/\mathbf Z_p(i)$ by the local cyclotomic image; a filtration adds the exponents once per grade, irrespective of multiplicity, and local Tate duality identifies these invariants with the dual of $H^2$. The long exact sequences for the saturated free quotient and the finite saturation quotient prove that the local restriction on $H^1$ has cokernel killed by $p^{s_L+A}$. More precisely the same bound kills $H^1$ of the cofiber of the cochain restriction, by its two successive cofiber terms. At $k=4,L=1$ the bound is $2^{10}$ at 2, $3^2$ at 3, and one at the four larger matching primes. At full order it improves to $2^5$ and $3$ respectively, with a larger coefficient. These are sufficient clearing bounds, not asserted minimal cohomological Smith factors.

## AKS26. The other-prime finite phase and a first-order isogeny on the entire original coefficient

Now fix the single global coefficient prime $\ell=2$ on the actual AT-1 fiber. At the five odd active residue primes one must not use the preceding rank-two rational Kummer calculation. Use A219's actual Kummer relation (independently checked below). Write $q_i=t_i^2$ for the original periods, with half-nome depths $(1,p,2)$ at $p=3,5,7,17,43$. Since the principal units of $\mathbf Q_p$ are uniquely 2-divisible,

$$
H^1(\mathbf Q_p,\mathbf Z_2(1))
 \simeq \mathbf Z_2\oplus C_{2^{v_2(p-1)}}.
$$

The first endpoint relation $q_0/q_*^p$ has trivial finite unit class. The second $q_1/q_*^2$ has 2-primary order two at 5 and 17 and order one at 3,7,43. For proof use $t_i/(x_i/16)\equiv1\bmod p$ for each original endpoint; the residue of the first quotient is $16^{2(p-1)}=1$ and that of the second is $(16p/x)^2$. Our independent nome computation and residues give the latter units $(1,4,1,16,35)$ at the five primes, whose 2-primary orders are exactly $(1,2,1,2,1)$.

Use $m=2$ at 5,17 and $m=1$ elsewhere. A219's pushout of the common bottom $B_0$ to $B'_0=m^{-1}B_0$ is the minimal such bottom enlargement killing the torsion relation. **Keep the original inclusion and its index.** On the new joint rank-four coefficient $\widetilde H$ the saturated top relation lattice of rank two has its unique invariant lift $R$ by vanishing of the connecting class and $H^0(B'_0)=0$. Write $\widetilde H'= \widetilde H/R$. There is an integral stable complement generated by the carried bottom $b'$ and the root top $X$. Choose invariant generators $Z_0,Z_1$ of the lifted relation. In the actual channel maps into $\widetilde H$ we can use coordinates

$$
b\longmapsto m b',\qquad
X_*\longmapsto X,\quad
X_0\longmapsto pX+Z_0,\quad
X_1\longmapsto 2X+(m-1)b'+Z_1.
$$

To justify the bottom correction, after the pushout the two differences of the top lifts are invariant modulo the bottom. Their defects in $B'_0$ are coboundaries with unique invariant lift. For the first relation the coboundary is already integral in the original bottom, so a change of original top lift removes the adjustment. For the second, at $m=2$, the adjustment in the new bottom must be odd, otherwise its old order-two Kummer class would vanish. Shifting by integral old bottoms normalizes it to 1. At $m=1$ both adjustments can be zero. Thus these are actual maps of the original extensions (in appropriate integral coordinates), not just an agreement of rational columns.

Take the first-order relation-ideal jet

$$
J_{p,1}=(\operatorname{Sym}\widetilde H/(R)^2)_k(1).
$$

Its rank is $(k+1)+2k=3k+1$, and the map $U_p\to J_{p,1}$ is an **isogeny of the entire original coefficient**, not the lower-rank quotient of A219. For the proof order monomials by total top degree $j$, putting the $Z_0,Z_1$ directions alongside the pure $X$ direction. The common bottom gives $m^k$. For $j\ge1$, the diagonal block of the actual map is $m^{k-j}$ times

$$
\begin{pmatrix}
1&p^j&2^j\\
0&jp^{j-1}&0\\
0&0&j2^{j-1}
\end{pmatrix}.
$$

The $(m-1)b'$ in the third top contributes entries in strictly lower top degree; these are included for the Smith calculation, not dropped. The triangular determinant gives the exact index length

$$
v_2(m)\left(k+\frac{3k(k-1)}2\right)
       +2v_2(k!)+\frac{k(k-1)}2.
$$

For weight four this is 12 at $3,7,43$ and 34 at $5,17$. The actual full matrices, including the lower entries, have Smith exponent lists

$$
\begin{aligned}
m=1:&\quad (0,0,0,0,0,0,0,0,1,2,2,2,5),\\
m=2:&\quad (0,0,1,1,1,2,2,3,3,3,4,5,9).
\end{aligned}
$$

The lists are obtained by exact modular pivot elimination modulo $2^{48}$ with every pivot strictly below precision, independently for each of the five primes; the determinant formula checks the sums. These are the coefficient index exponents of this new jet, not A220's cohomological kernel indices for a different quotient. The rational map is an isomorphism, and the inverse after multiplication by $2^s$ is integral and equivariant for $s=5,9$ respectively. Dual restriction therefore has an integral inverse up to $2^s$ and the same annihilator on its cochain comparison cone. Every original local cohomological pairing and every relation direction can be carried rationally. No assumption of exact integral invariants or elimination of the unit phase is needed.

This differs from the rank-two compressed target of A219; it retains both relation directions. The added jet terms are actual symmetric monomials of the joint Kummer extension. The ordinary original coefficients and both original Frobenius endpoint maps remain inputs. It does not by itself identify these terms with the higher supported FW–Nygaard coefficient.

## AKS27. A global relative cochain comparison retaining every old local evaluation; exact limitation

Use FL19 at the **fixed global coefficient prime** 2 and fixed AT-1 fiber, and retain the actual original global root dual $L_*$. For each of its six active places take $J_{p,1}$ of AKS25 or AKS26, as appropriate. Denote by $U_p$ the original FL19 common-bottom coefficient and by $D_p=U_p^D$ its Tate dual. In particular $p=2$ is the matching place and the five others are not. Form the actual arithmetic homotopy pullback

$$
\mathcal C_{\rm jet}=
 R\Gamma(G_S,L_*)\mathbin{\times^h}_{\bigoplus_p R\Gamma(\mathbf Q_p,L_{p,*})}
        \bigoplus_p R\Gamma(\mathbf Q_p,J_{p,1}^D).
$$

Use the composite of the actual jet restriction to $D_p$ with FL19's original root projection, and exactly the original localization on the global side. All other terms and modified real terms of FL19, if retained, are unchanged. This is an actual relative arithmetic cochain diagram with a natural morphism to FL19's $\mathcal C_2$, not a claim that $J_{p,1}$ arises by restriction of a single global Galois representation.

The cofiber of the comparison is canonically the direct sum of the cofibers of the local dual restrictions: this follows from exactness of finite limits in a stable category, using the identity maps on the common global and root terms. AKS25–26 therefore give

$$
\operatorname{coker}\big(
 H^1(\mathcal C_{\rm jet})\longrightarrow H^1(\mathcal C_2)
 \big)
 \quad\text{annihilated by }2^{10}.
$$

Here the bound is the maximum of the local exponents, not their sum. The cofiber argument retains the connecting $H^0$ terms in the homotopy pullback; simply matching separate $H^1$ coordinates without their homotopies would not prove the assertion. Replacing only the matching-place jet by the full order-$4$ jet improves the sufficient exponent to 9, with the increased rank and its determinant terms retained. This is a fixed-fiber bound, not a uniform-in-height estimate over a growing weight band.

In particular the map on rational degree-one cohomology is surjective, and any original local linear evaluation, including both marked cup evaluations on the original local primal classes, is preserved on a lift by naturality of Tate duality. Integrally the corresponding scaled values are preserved after the explicit clearing. This is stronger than erasing the AKS23 lost line and correcting individual prescribed values: the entire original FL19 local-dual cohomology readout survives, including that line and the off-prime phase. It does **not** make new original global degree-one scalar values available. The map to the original global component is the very same map as before; CB93's rank-two bound and CB51's global mixed-cup obstruction remain binding.

The compact-support alternative of E21/RA172 can be enhanced by these local jet readouts: take its original local mixed-dual lifts and attach a jet dual lift of their root projection using the actual local homotopy pullback over $R\Gamma(\mathbf Q_p,L_{p,*})$. The local degree-one lifting argument just proved supplies such a lift after the indicated clearing. Forgetting the enhancement and applying the original compact-support connecting arrow gives the same scaled RA172 class and the same original evaluation. This does not turn a degree-two compact-support obstruction into a global degree-one solution. Its independent finite-real comparison is still absent.

**Degree limitation.** The independently metrized canonical determinant in AKS24 belongs to the nonabelian arithmetic base. The relative cochain comparison above belongs to the actual local Galois coefficients and their original global root. No equality of their determinant metrics, or map into the base cotangent realizing the desired arithmetic KS operation, has been constructed. The cofiber terms, finite saturation and all free quotient contributions must be retained in any determinant calculation. In particular enlarging the jet until its image is saturated does not provide an independent real bound on the resulting larger object. Nor can one get the missing real comparison by just taking an ordinary continuous additive degree character on the idèle class group of $\mathbf Q$: every such character kills the compact finite unit group and the real sign. On idèles it is determined by the finite valuation coordinates and the real absolute value; invariance under the principal idèles forces the finite coefficients to be the negatives of the corresponding real coefficient times $\log p$. Thus it is a scalar multiple of the total log norm, with no unit-phase information. This elementary restriction is not a no-go for enriched, nonabelian, derived or non-character comparisons.

The precise next theorem is a nonzero common arithmetic relative KS operation on the **actual** higher supported object with its original two unmodified endpoint maps, its true source ideal, both marks and cups, and an independent same-object finite-real comparison to the bounded base-degree mechanism. Construct its genuine grading/ramified nerve and its relation-jet or equivalent boundary realization, accounting for all determinant corrections. Neither the finite nonabelian root base, the local relation jets nor the compact-support readout alone solves that theorem.

Verification: [CP-075 checker](../../computations/CP075/check_relation_jets.js) uses the FL4 integral nome inversion at 16 digits before log normalization, exact mixed binomial content, and modular Smith elimination with exact determinant sums. The proofs use the stated AKS23, FL19, A219 and classical local duality inputs. No original higher log-prismatic computation, global Selmer cocycle reconstruction or independent real determinant comparison is asserted.
