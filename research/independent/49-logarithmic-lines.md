# IR47 — Logarithmic cotangent determinants and the arithmetic different

**BN-01, BN-02 and BN-09.** The count in the logarithmic Vojta inequality charges a prime once even when many boundary components meet. We construct its combination with the discriminant in two ways. The first uses Frobenius on the integral disc presenting a local field. The second uses the absolute trace pairing on a tower of finite sets with Galois action. We compare the resulting lattices, including the archimedean error. The construction applies in every dimension.

This is a candidate realization of a part of the arithmetic base in [the framework](../../manuscript/00-framework.md). It starts from [Alpöge’s statement archive](https://alpo.ge/statements_only.tar.gz), SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`, file `VojtaConjecture.lean`, especially lines 170–186 and 316–359. We attribute no definition of a shtuka to those statements. All claims in this note are unconditional. They identify the degree to be estimated. The upper bound for that degree remains the central problem.

## 1. Conventions and statement

Take a number field $F$, put $d=[F:\mathbf Q]$ and write $\mathfrak D_F$ for the absolute different. Let $\Gamma=\prod_v\mathfrak p_v^{k_v}$ be any nonzero integral ideal, with $v$ finite. Put

$$
\delta_F=\frac{\log|\operatorname{disc}F|}{d},\quad
 B=\frac{\log N\Gamma}{d},\quad
 \epsilon_v=\mathbf1_{k_v>0},\quad
 R=\frac1d\sum_v\epsilon_v\log N\mathfrak p_v .
$$

An arithmetic degree is divided by $d$, with one term per complex embedding, including both members of a conjugate pair. A fractional ideal has its ordinary archimedean absolute values unless otherwise indicated.

Let $P\in X(F)\setminus D$, with $X$ smooth proper over a number field $k\subset F$ of dimension $a$ and $D$ a reduced normal crossings divisor. Take
$E=P^*\Omega^1_X(\log D)$, so $C=\det E=(K_X+D)_P$. Away from a fixed finite set of places of the base take a smooth proper model with relative normal crossings and use its lattices. Take $\Gamma$ there to be the contact ideal of $D$, including all multiplicities. At omitted places take $k_v=0$. Use fixed model or adelic metrics at the remaining places. Thus $R$ is the corresponding normalized reduced count outside the omitted set. For the zero boundary take the unit ideal. We also allow a prescribed ideal and arbitrary plus lattices in the local constructions.

**Theorem IR47.1.** There is an integral Frobenius modification of $C$ with the following properties.

1. With its given lattices denoted by $C^+$, its other specialization is

$$
C^-= C^+\otimes\mathfrak D_F\operatorname{rad}(\Gamma),
 \qquad
 \widehat{\deg} C^-=h_{K_X+D}(P)-\delta_F-R .                     \tag{1}
$$

Here the height uses the specified metric. The two specializations have the same generic and archimedean line.
2. At a place where logarithmic differential evaluation is defined on the model, $C^-$ is canonically the determinant lattice of the **derived fiber** of that evaluation. This includes any cokernel.
3. At $w\mid v$ in $L/F$, with ramification index $e$ and relative different exponent $d_{w/v}$, pull back the plus lattice and the mark. The new minus lattice lies inside the pullback of the old one with length

$$
d_{w/v}-(e-1)\epsilon_v.                       \tag{2}
$$

4. Put $\mathcal T=C^+\otimes(C^-)^\vee$. There are lines $U_n$ in actual absolute trace-duals with a finite permutation action, using the normalized metric of §4, and canonical maps relative to the chosen roots

$$
\mathcal T\longrightarrow U_n,\qquad
 \delta_F+R-B/n\le\widehat{\deg}U_n\le\delta_F+R.                   \tag{3}
$$

The maps are integral at every prime and are isomorphisms of finite lattices for $n>\max k_v$. Their archimedean log norms have mean $B/n$ and may be made nonnegative at every embedding up to any prescribed tolerance.

In particular the line required in (1) is intrinsic after specialization. It uses one different, without a factor $a$, and one mark even at a crossing. The relative degree in (2) vanishes at marked tame places. There is no assumption of tame ramification in (1)–(3).

## 2. A disc with Frobenius and an arithmetic leg

At $v\mid p$, let $W=W(\kappa_v)$ be the unramified coefficient ring, let $\pi$ be a uniformizer of $\mathcal O_v$ and let $f(T)$ be its monic Eisenstein equation over $W$. Use the diagram

$$
\mathcal B_v=W[[T]],\qquad \sigma|_W=\operatorname{Frob}_p,\quad
 \sigma(T)=T^p,\qquad \theta:\mathcal B_v\to\mathcal O_v,\quad T\mapsto\pi .
$$

Thus $\ker\theta=(f)$. The free powers of one generator form a multiplicative monoid. The enrichment here consists of its completed integral algebra with Witt coefficients, the conormal of the chosen leg and the actual additive differential. The coefficient Frobenius comes from the permutation of the residue embeddings. It acts on the disc even when there is no corresponding endomorphism of the ramified trait.

In this note a framed shtuka on these discs means a metrized $F$-space together with free $\mathcal B_v$-modules, maps $\Phi_v:\sigma^* M_v\to M_v$ invertible at the generic point of the leg, and identifications of the generic specializations with the corresponding $F_v$-spaces. The two lattices are obtained by specializing the original modules and the images of their maps, with standard lattices almost everywhere. The frames are part of the presentation. Unframed equivalence of different Frobenius modules would require more than equality of their specialization lattices.

Choose a local basis of $C^+$, lift the line freely to the disc, and in that basis set

$$
\Phi_v(1\otimes e)=T^{\epsilon_v} f'(T)e.             \tag{4}
$$

We retain the vertical factor of this equation in wild residue characteristic. Separability makes the specialized scalar $q_v=\pi^{\epsilon_v}f'(\pi)$ nonzero. The monogenic different formula gives

$$
q_v\mathcal O_v=\mathfrak D_{F,v}\,\mathfrak p_v^{\epsilon_v}.
$$

This proves (1). At an unramified unmarked place one may take $f=T-p$ and $\Phi_v=1$. One may replace (4) by $T^{\operatorname{ord}_v q_v}$ times a unit lifting $q_v/\pi^{\operatorname{ord}_v q_v}$ to obtain the same two specialized lattices. Such a replacement need not preserve the unspecialized object.

Here is why (4) uses exactly this scalar. At the trait with the indicated mark the ordinary or logarithmic relative differential module over $\mathbf Z_p$ has free presentation

$$
C_v^\bullet=[\mathcal O_v\xrightarrow{q_v}\mathcal O_v],
                              \qquad\text{in degrees }-1,0 .         \tag{5}
$$

The source is generated by the conormal of $f=0$. The target has generator $d\pi$ at an unmarked place and $d\log\pi$ at a marked place, where $d\pi=\pi\,d\log\pi$. This follows by the conormal presentation over $W$, which is unramified over $\mathbf Z_p$. The logarithmic presentation is independent of the uniformizer because $d\log(u\pi)=d\log\pi+du/u$ for any unit $u$. We use (5) as a resolution of the differential module.

Let $E_v$ be the plus lattice for the cotangent. Pulling back logarithmic differentials gives a map $E_v\to H^0(C_v^\bullet)$ at compatible places. For example, an equation whose value is $u\pi^b$ maps logarithmically to $du/u+b\,d\log\pi$. This works simultaneously for the local branches at a crossing, also after unramified descent. Lift the map to a functional $\rho:E_v\to\mathcal O_v$. The derived fiber is represented in degrees $0,1$ by

$$
[E_v\oplus\mathcal O_v\to\mathcal O_v],\qquad
                  (x,s)\longmapsto\rho(x)+q_v s .                  \tag{6}
$$

After tensoring with $F_v$ project its kernel to $E_v$. A basis of generic lifts $(x_i,-\rho(x_i)/q_v)$ completed by $(0,1/q_v)$ has determinant $1/q_v$ relative to the integral basis in degree zero. Hence the determinant of (6) in $\det E_v\otimes F_v$ is exactly $q_v\det E_v$. This proves the second assertion, including the case of the zero map. For that case retaining just the kernel would lose the entire modification.

## 3. Exact change of field

For $w\mid v$ use the ordinary or logarithmic relative differential module $C_{w/v}$, marking both traits if $\epsilon_v=1$ and neither otherwise. There is a short exact sequence

$$
0\longrightarrow H^0(C_v^\bullet)\otimes_{\mathcal O_v}\mathcal O_w
       \longrightarrow H^0(C_w^\bullet)
       \longrightarrow C_{w/v}\longrightarrow0 .
$$

Indeed the final cokernel is the relative module by the defining differential relations. In the unmarked case its length is $d_{w/v}$. For a positive mark first pass through the maximal unramified intermediate extension, which adds no differential and keeps $\pi_v$ as uniformizer. Write the remaining Eisenstein equation as
$g(X)=X^e+\pi_v h(X)$ with $h(\pi_w)$ a unit. The relation from $d\log\pi_v=0$ in the relative module has coefficient

$$
e-\frac{\pi_w h'(\pi_w)}{h(\pi_w)}
                         =\pi_w^{1-e}g'(\pi_w)
$$

on $d\log \pi_w$. This follows by differentiating $\pi_v=-\pi_w^e/h(\pi_w)$. It implies the ordinary relation $\pi_w g'(\pi_w)$. The relative length is therefore $d_{w/v}-e+1$. Comparing lengths using transitivity of the different proves injectivity as well. This gives (2) and

$$
\delta_L+R_L\ge\delta_F+R_F                       \tag{7}
$$

for the pulled-back support. If the different is recomputed at a higher field, (2) is the exact additional cost. It is not the index of a pullback with the old different retained.

There is also a direct comparison of the two equations before specialization at a relatively tame place. Choose $\pi_w$ with $\pi_v=\eta\pi_w^e$, where $\eta$ is a Teichmüller unit. This is possible by Hensel's lemma on principal units. The map $T_v\mapsto\eta T_w^e$, with the unramified coefficient inclusion, commutes with the two Frobenii. If $e_v$ is the absolute ramification index at $v$, monicity and the degrees give

$$
f_v(\eta T_w^e)=\eta^{e_v}f_w(T_w).
$$

Differentiation shows that the ratio of the pulled-back scalar (4) to the scalar at $w$ is

$$
\eta^{e_v+\epsilon_v-1} e^{-1} T_w^{(e-1)(\epsilon_v-1)} .
$$

In particular at a marked place the two modifications differ by a unit. This computation does not require the absolute extensions to be tame. We only assert (2) for arbitrary wild relative extensions.

## 4. A trace-dual realization with transitions

Use the [finite permutation construction](second-construction/finite.md). For a finite étale algebra over $F$ this retains its set of geometric embeddings with inertia, Frobenius on the orbits and the semilinear split shift. Normalize the order, then use its **absolute** trace-dual. Give the split functions the square root of the mean of their squared absolute values at each embedding. This Haar normalization makes pullback along equal-size fibers isometric. We specify the integral character lattices in this metric, without replacing them by a saturation at wild primes.

Choose $b>0$ and $a_0\in\mathcal O_F$ with $\Gamma^b=(a_0)$, possible by finiteness of the class group. For every integer $n\ge1$ set

$$
A_n=F[w_n]/(w_n^{bn}-a_0),\qquad M_n=\text{integral closure of }\mathcal O_F\text{ in }A_n,\qquad
 M_n^\sharp=\{x:\operatorname{Tr}_{A_n/\mathbf Q}(xM_n)\subset\mathbf Z\}.
$$

We write $w_n$ also for the class of the variable. In the character space $F w_n^j$, $0\le j<bn$, take

$$
L_{n,j}=w_n^j\mathfrak D_F^{-1}
                  \prod_v\mathfrak p_v^{-\lceil j k_v/n\rceil}.
$$

Then

$$
\bigoplus_j L_{n,j}\ \subset\ M_n^\sharp\
                  \subset\ (bn)^{-1}\bigoplus_j L_{n,j}.             \tag{8}
$$

For the left inclusion fix a field factor at $v$ with ramification index $e'$. In its integer valuation the order of the displayed monomial after the ceiling correction is
$e'(j k_v/n-\lceil j k_v/n\rceil)$, an integer strictly greater than $-e'$. The relative different exponent is at least $e'-1$. Multiplying by the absolute codifferent of $F$ thus gives the claim, even when the polynomial is reducible. For the other inclusion test $\sum c_j w_n^j$ against the integral element
$\pi_v^{\lceil j k_v/n\rceil}w_n^{-j}$ and all its local integral scalar multiples. Summing over the $bn$ roots keeps just the $j$-th term with multiplier $bn$. This gives (8) by local trace duality.

The distinct characters are orthogonal because all roots over one embedding have the same modulus. The product formula gives

$$
\widehat{\deg} L_{n,j}
    =\delta_F+\frac1d\sum_v
       \left(\left\lceil\frac{j k_v}{n}\right\rceil-\frac{j k_v}{n}\right)
              \log N\mathfrak p_v .                                 \tag{9}
$$

Take $U_n=L_{n,1}$ for $n\ge2$. Equation (9) gives (3). Multiplication by $w_n$ on
$\mathcal T=\mathfrak D_F^{-1}\operatorname{rad}(\Gamma)^{-1}$
gives the claimed integral map, with equality on lattices as soon as every positive $k_v$ is less than $n$. Its archimedean log norms are $\log|\sigma a_0|/(bn)$, of mean $B/n$. For the last clause of (3) replace $(b,a_0)$ by $(lb,a_0^l u)$ for a unit $u$. By the unit theorem these log norms can be made arbitrarily close to their common mean by taking $l$ large and using a bounded fundamental region in the sum-zero hyperplane. This optional balancing has no bearing on the identity (9).

If $n\mid n'$, send $w_n$ to $w_{n'}^{n'/n}$. This agrees with the geometric shifts and sends the chosen character lattices to orthogonal summands with the same ceiling and the same metric. For a finite orthogonal sum of these lines, at any level, every subspace has slope at most the largest line degree. Indeed at least one Plücker coordinate of its determinant is nonzero and the projection to that product of lines has norm at most one everywhere. The product formula proves the bound, also after scalar extension with pulled-back lattices. It follows that

$$
\sup_{n\ge2}\mu_{\max}\left(\bigoplus_{j=0}^{bn-1} L_{n,j}\right)
                         =\delta_F+R.                              \tag{10}
$$

This is an assertion for the indicated integral subobjects. At primes dividing $bn$, (8) explicitly allows enlargement in the full absolute dual. The integer $b$ is absent from (9)–(10).

## 5. Relation to the marked programs

For $X=\mathbf P^1$ and $D=0+1+\infty$, take the canonical logarithmic line $\mathcal O(1)$ with the usual maximum metric. At $P=a/c$ for a primitive sum $a+b=c$ with positive integers, (1) is exactly $\log c-\log\operatorname{rad}(abc)$. In the other direction the target (10) has degree $\log\operatorname{rad}(abc)$ over the rationals. For a configuration with several collisions above a single prime, (1) still charges one, whereas the motion enlargement in [GM2](../../manuscript/51-configuration-motion-lattice.md) can charge the higher collision rank. The distinction comes from using the single conormal map (5).

Equation (1) also exhibits the geometric deficit in the original indexed comparison, with the opposite sign convention for the detector in [IR22](24-index-at-every-weight.md). That detector has additional index and metric terms. The present construction gives no cancellation of those terms. It does not impose a new map on the raw Cartier chart excluded in [IR36](38-supported-map.md), or solve the two marked cup conditions. A noncircular estimate on the actual line remains necessary.

[Checkpoint, inputs and review tests](../../checkpoints/CP-IR47-logarithmic-lines.md)
