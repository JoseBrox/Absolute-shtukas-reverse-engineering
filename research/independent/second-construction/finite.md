# SC1 — A finite permutation model and its modifications

**Question.** How much degree can a global section gain from ramification at a single arithmetic point? The [rational abc statement](https://alpo.ge/statements_only.tar.gz) suggests charging each bad finite fiber once, regardless of intersection multiplicity. Normalizing the fiber before taking its trace-dual gives just such a bound in tame rank one.

## 1. Definition at finite monodromy

Start with finite sets with sum and product. For pointed sets take wedge and smash. No addition of morphisms is required. We use the following specific enrichment of this elementary $\mathbb F_1$ picture.

* Over a number field $F$, take the site of finite continuous $G_F=\operatorname{Gal}(\overline F/F)$-sets $T$, equivariant maps and jointly surjective covering families. Retain the disjoint union and Cartesian product. Change of field is restriction, up to conjugacy.
* At $v$ finite retain the restriction to a decomposition group $D_v$ with distinguished inertia $I_v$. The orbit set $T/I_v$ carries arithmetic Frobenius. Conjugation identifies the diagrams for different choices of embeddings. At each infinite embedding retain the split set with its descent to the conjugate embedding, including the involution at a real place.
* Linearize contravariantly by

$$
A(T)=\operatorname{Map}_{G_F}(T,\overline F).
$$

This is a finite étale algebra. Sum and product become product and tensor product. Let $M(T)$ be its integral closure over $\mathcal O_F$ with the Euclidean metric on split functions at infinity. For a product of sets we normalize the tensor order inside the tensor algebra. Normalization can enlarge the tensor lattice.

Choose a lift $\tau$ of arithmetic Frobenius at $v$. On split functions the shift and pairing are

$$
(\Phi_\tau f)(t)=\tau(f(\tau^{-1}t)),\qquad
 (f,g)=\sum_{t\in T} f(t)g(t).
$$

The shift preserves integral functions and transports the pairing by $\tau$. It is independent of the lift on the invariants for the semilinear inertia action. It acts trivially on the descended $F_v$-algebra. Iterates give the shifts at successive powers of Frobenius.

An **absolute shtuka of finite permutation type** in this note is this diagram, with its shifts, and a pair of full $\mathcal O_{F_v}$-lattices $\Lambda_v,\Lambda'_v$ in each descended fiber, both equal to the specified integral lattice off a finite set. We also allow finite direct sums, duals and tensor powers with their indicated lattices. The two lattices are compared by the common rational identification and the split shift after scalar extension. The relative elementary divisors measure the modifications. Linear morphisms are rational maps of the descended spaces with compatible split shifts, carrying both lattices into their counterparts. This is a candidate definition at a limited level. The shifts supply no rational differential by themselves. No representing scheme, infinite-level comparison, or identification with an unpublished construction is assumed.

## 2. A canonical pair

Take $\Lambda=M$ and $\Lambda'=M^\vee$, the trace-dual of the normalization. At $v$, write $A_v=\prod_j E_j$, with ramification indices $e_j$, residue degrees $f_j$, and different exponents $d_j$ measured in $E_j$. Then

$$
M_v^\vee=\prod_j\mathfrak p_j^{-d_j}.
$$

Write $d_j=q_je_j+r_j$, $0\le r_j<e_j$.

**Proposition SC1.1.** The exponents of $M_v\subset M_v^\vee$ contributed by $j$ are $q_j+1$ with multiplicity $r_jf_j$ and $q_j$ with multiplicity $(e_j-r_j)f_j$. In the tame case they are zeros and ones, with $|T|-|T/I_v|$ ones.

Indeed the image of $\mathfrak p_v^b M_v^\vee$ in the $j$-th summand of the quotient has length $f_j\max(0,d_j-be_j)$ over $\mathcal O_{F_v}$ for $b\ge0$. Consecutive differences count exponents exceeding $b$. In the tame case $d_j=e_j-1$ and the number of inertia orbits in that summand is $f_j$.

Let $n=|T|$, $d_F=[F:\mathbb Q]$ and $c_{v,k}$ be the sum of the $k$ largest exponents. Put

$$
C_k=d_F^{-1}\sum_{v\text{ finite}}c_{v,k}\log Nv,
 \qquad D_F=d_F^{-1}\log|\operatorname{Disc} F|.
$$

Thus $C_n=d_F^{-1}\log N_{F/\mathbb Q}\operatorname{Disc}(A/F)$. In contrast $C_1$ charges one copy of each ramified tame prime.

For completeness,

$$
e_j-1\le d_j\le e_j-1+e_j\operatorname{ord}_v(e_j).
 \tag{1}
$$

Pass to the maximal unramified subextension and take an Eisenstein equation of a uniformizer. The derivative generates the different. Its nonzero terms have pairwise distinct valuations modulo $e_j$, all at least $e_j-1$, and the leading term gives the upper bound. See Serre, *Local Fields*, III §6. If all $e_j$ divide a common $J$, it follows that

$$
C_1\le d_F^{-1}\sum_{v\ {\rm ramified}}\log Nv+\log J .
$$

One may use the order of the finite arithmetic permutation group for $J$. This estimate includes products of fields.

## 3. Uniform control of subspaces and quotients

Use normalized Arakelov degrees. For a line take minus the sum of log norms of a nonzero rational section divided by $d_F$. At $v$ a uniformizer has norm $(Nv)^{-1}$ and the unit ball is the given lattice. Count each archimedean embedding, or count complex pairs with weight two. For a vector bundle take its determinant and put $\mu=\deg/\operatorname{rank}$. Subspaces and quotients have saturated or quotient lattices with induced or quotient Hermitian metrics. A lattice enlargement of length $a$ at $v$ increases degree by $a\log Nv/d_F$.

**Theorem SC1.2.** Every subspace of $M$ has degree at most zero. For every quotient $W$ of $M$ of rank $k$,

$$
\deg W\ \ge\ -\min(C_k,C_n/2).
 \tag{2}
$$

Equivalently each rank-$k$ subspace of $M^\vee$ has degree at most $\min(C_k,C_n/2)$. The assertions apply anew after any finite base change, with integral closures and exponents recomputed.

**Proof.** Over a splitting field $L$ the pulled-back lattice $M\otimes\mathcal O_L$ lies in $\mathcal O_L^T$ and the metrics agree at infinity. A nonzero Plücker coordinate of a subspace determinant gives a nonzero morphism to $\mathcal O_L$ of norm at most one everywhere. The product formula and invariance of normalized degrees under ordinary scalar extension give the assertion for $M$.

Trace identifies $W^\vee$ with a subspace of $A$ in the lattice $M^\vee$. Intersect it instead with $M$. On returning to the trace-dual the gain is bounded by $C_k$, by the $k$-th exterior power of the inclusion of lattices. Further, the split bilinear pairing identifies the metric with the dual metric. Hence $\deg M^\vee=-\deg M$, and the index formula gives $\deg M=-C_n/2$. Subtract the degree of the kernel of $M\to W$ to obtain the second bound. $\square$

## 4. What a map would have to achieve

Let $H$ be a metrized line. If an $F$-linear map $H\to M^\vee$ is nonzero and the normalized sum of log operator norms is at most $D_F+E$, its saturated image has degree at least $\deg H-D_F-E$. Thus

$$
\deg H\le C_1+D_F+E.
$$

Only one global map suffices, but there must be a common rational map at all places. Scalar rescaling over $F$ leaves the sum unchanged.

For the logarithmic canonical bundle on the three-pointed projective line, use its identification with $\mathcal O(1)$ and the usual height metric, so $\deg H|_x=h(x)$. To prove a height inequality this way one must produce the map with the required small loss. [SC2](kummer.md) gives a family obstructing this for the natural Kummer targets.
