# 34 — Trace-dual slopes and exact comparison norms

**Status:** unconditional lower quotient-slope theorem for arbitrary finite étale arithmetic algebras, and an exact optimization theorem for all nonzero maps from their codifferents to metrized lines. The latter is a limitation of direct linear comparison, not a proof of GP. Tracks F0.5c/F0.6. Independent review pending. This uses the fixed mean-square metric of Chapter 30 and the actual relative trace; no conjectural height inequality is used.

**Sources and scope.** The codifferent and trace pairing are classical (Serre, *Local Fields*, Ch. III §6; [background](../references.md#background)); the metrized-line and slope comparisons are in the Arakelov tradition of Arakelov, Faltings, Gillet–Soulé, Bost and Chen ([references](../references.md#arakelov-slopes-and-diophantine-geometry)). The bounds below are for the specific trace-dual source, mean-square normalization and linear comparison considered in this chapter. The obstruction is not an assertion about all possible arithmetic comparisons.

## TN1. Every finite étale arithmetic algebra gives a positive source

Let $F$ be any number field, $D=[F:\mathbb Q]$, and $A=\prod_i E_i$ a finite étale $F$-algebra of positive total rank $N=\sum_i[E_i:F]$. Put $B=\prod_i\mathcal O_{E_i}$ and $M=\operatorname{Hom}_{\mathcal O_F}(B,\mathcal O_F)$ identified with the relative codifferent inside $A$ by the nondegenerate unnormalized trace pairing. At every embedding $\sigma:F\hookrightarrow\mathbb C$ use on both $B$ and $M$ the mean-square norm
$$
\|z\|_\sigma^2=N^{-1}\sum_{\tau:A\to\mathbb C,\ \tau|_F=\sigma}|\tau(z)|^2.
$$
Here a geometric point of the product algebra is an embedding of one factor. At finite places use the indicated actual projective lattices. Degrees are normalized by $D$ with finite ideal norms and infinite embedding multiplicities as in Chapter 0.

For a metrized lattice $P$, write $\mu_{\max}(P)$ for the supremum of slopes of its nonzero saturated sublattices with the induced metric, and $\mu_{\min}(P)$ for the infimum of slopes of its nonzero torsion-free quotients with their quotient metrics.

**Theorem TN1.**
$$
\boxed{\mu_{\max}(B)\le\tfrac12\log N,\qquad
\mu_{\min}(M)\ge\tfrac12\log N.}
$$

**Proof.** Let $U\subset B$ be a saturated projective sublattice of rank $k>0$. Choose a finite splitting extension $L/F$ of $A$ so that all embeddings of its factors into $L$ are defined. These give $N$ coordinate functions $B\otimes_{\mathcal O_F}\mathcal O_L\to\mathcal O_L$, since embeddings take integral elements to integral elements. Their generic restrictions span the dual of $U_L$, so choose $k$ whose combined determinant on $U_L$ is nonzero. We obtain an actual integral map
$$\det(U\otimes\mathcal O_L)\longrightarrow\mathcal O_L.$$
At every Archimedean embedding of $L$, the combined coordinate projection from $A_L$ with its mean-square norm to $\mathbb C^k$ with its usual Euclidean norm has operator norm at most $\sqrt N$. The determinant map therefore has norm at most $N^{k/2}$ at all infinite embeddings and at most one at all finite places. Normalized degree is unchanged by ordinary scalar extension, by the product formula and the equality of local degrees in towers. The determinant-line degree identity gives $\widehat{\deg}U\le(k/2)\log N$. This proves the first inequality.

For the second, the trace pairing in the geometric coordinate basis is the ordinary bilinear dot product $\sum_\tau z_\tau w_\tau$. The dual operator norm of the functional $w\mapsto\operatorname{Tr}(zw)$ with respect to the mean-square norm on $B$ is exactly $N\|z\|$ (Cauchy–Schwarz, attained with the conjugate coordinate vector). Thus the metrized dual $B^*$ identifies with $M$ with its infinite norms multiplied by $N$ and the same finite lattice. For any quotient $Q$ of $M$ with the induced metrics, its dual embeds isometrically as a saturated sublattice of $M^*$, with dual subspace metrics. Under trace, $M^*$ identifies with $B$ with infinite norms multiplied by $N$. The first inequality bounds the slope of that sublattice by $\tfrac12\log N-\log N=-\tfrac12\log N$. Dualizing its determinant gives the second. ∎

This strengthens KS2 for the codifferent and requires neither Kummer structure, a character decomposition, Galois symmetry, nor a bound for the different. It is an elementary estimate for the specified metric. The source grows more positive with rank in this normalization. It does not bound the slopes of kernels of arbitrary maps of such sources. In particular it does not assert positivity of the ramified transverse cohomology in the concurrent A3 checkpoint.

## TN2. Exact minimum norm of all direct comparisons to a line

Let $T$ be an arbitrary metrized rank-one projective $\mathcal O_F$-lattice, with finite lattice and infinite positive Hermitian norms. For a nonzero $F$-linear map $\varphi:A\to T_F$, compute its operator norms on $M$ and $T$ at all places, and put
$$
\mathcal L(\varphi)=\frac{1}{D}\left(\sum_{v<\infty}\log\|\varphi\|_v+
\sum_{\sigma:F\hookrightarrow\mathbb C}\log\|\varphi\|_\sigma\right).
$$
Finite absolute values use $Nv^{-\operatorname{ord}_v}$. At a complex place the embedding sum gives multiplicity two. At every finite place the norm is the actual lattice operator norm. This is a signed sum: it includes all divisibility gains, not just positive local losses. It is finite and invariant under multiplication of the map by an element of $F^\times$.

Set $d_{\min}=\min_i[E_i:F]$.

**Theorem TN2.**
$$
\boxed{\inf_{\varphi\ne0}\mathcal L(\varphi)
=-\widehat{\deg}_{\rm norm}T+\tfrac12\log(Nd_{\min}).}
$$
The infimum is attained. The same minimum holds if the maps are required to be integral at all finite places (but not necessarily surjective there).

**Proof.** Choose any nonzero rational frame $t$ of $T$, and write its lattice as $Jt$ for a fractional ideal $J$ of $F$. Put $j_v=\operatorname{ord}_v J$. Trace duality uniquely writes $\varphi(z)=\operatorname{Tr}_{A/F}(xz)t$ for $x=(x_i)\in A$ nonzero. Choose one factor $E=E_i$ on which $x_i\ne0$, of degree $d_i$.

At a finite prime $v$, for a prime $w$ in a nonzero factor use the extension valuation normalized to integers and write $e_w=e(w/v)$, $f_w=f(w/v)$, $\delta_w$ the relative different exponent. The trace of the ideal of valuation $\operatorname{ord}_w(x_i)-\delta_w$ has valuation $\lfloor\operatorname{ord}_w(x_i)/e_w\rfloor$ at $v$. Indeed for an ideal $I$ in a local field the condition $\operatorname{Tr}(I)\subset\pi_v^k\mathcal O_{F_v}$ is equivalent to $I\subset\pi_v^k\mathfrak D^{-1}$: use stability of $I$ under multiplication by the integral ring and the defining trace pairing of the codifferent. The largest such integer $k$ gives the formula. Thus the image of the whole local codifferent has trace ideal exponent $k_v$ equal to the minimum of these floors over all nonzero local factors. In particular
$$
k_v\le \frac{1}{d_i}\operatorname{ord}_v N_{E/F}(x_i)
=\frac{1}{d_i}\sum_{w\mid v}f_w\operatorname{ord}_w(x_i),
$$
because the right side is the weighted mean of $\operatorname{ord}_w(x_i)/e_w$ with weights $e_wf_w/d_i$. The finite operator norm is $(Nv)^{j_v-k_v}$.

At an infinite embedding $\sigma$, the exact trace operator norm is
$$
\|\varphi\|_\sigma
=\sqrt{N\sum_{\tau}|\tau(x)|^2}\,\|t\|_\sigma
\ge \sqrt{Nd_i}\,|\sigma(N_{E/F}x_i)|^{1/d_i}\|t\|_\sigma.
$$
The inequality discards other factors and applies the arithmetic-geometric mean to the $d_i$ squared moduli in the selected factor. Summing all places cancels the norm terms by the product formula for $N_{E/F}x_i$. The remaining frame terms are
$$D^{-1}\left(\sum_v j_v\log Nv+\sum_\sigma\log\|t\|_\sigma\right)=-\widehat{\deg}_{\rm norm}T.$$
This proves the lower bound with $d_i$, hence with $d_{\min}$.

To attain the minimum, take $x$ equal to the identity idempotent on a factor of minimum degree and zero on the others. Then all $k_v=0$, and exactly $d_{\min}$ coordinates at each infinite embedding have absolute value one. Both preceding inequalities are equalities. If integrality is desired, multiply $x$ by a nonzero scalar in $J$; this makes $k_v\ge j_v$ at every finite prime and leaves the total norm unchanged by the product formula. ∎

For $F=\mathbb Q$, write $T=\mathbb Z t_0$ with its primitive generator. Requiring integral maps then gives the sharper concrete statement
$$
\min_{\substack{\varphi\ne0\\\varphi(M)\subset T}}\|\varphi\|_\infty
=\sqrt{Nd_{\min}}\,\|t_0\|_\infty .
$$
The lower bound follows from TN2 since the finite log norms of an integral map are nonpositive, and equality is attained by the idempotent comparison in the frame $t_0$, whose finite trace ideal is $\mathbb Z$.

In the Kummer situation of Chapter 30 all factors have the same degree. If the Kummer algebra is a field, $d_{\min}=N$, so the extra comparison cost is precisely $\log N$. Even a split factor gives a cost of at least $\tfrac12\log N$. Increasing the rank does not reduce this obstruction. Note the distinction between the **total logarithmic norm** of a map and the Archimedean norm of a map that is integral at every finite place: the former is the quantity that enters the degree identity, and the latter is at least as large in normalized logarithmic units for integral maps.

## TN3. Application to the arithmetic differential quotient and cohomological correction

For the primitive rational triple of Chapter 18, the target degree is
$$\widehat{\deg}T=\log R-\log c-\log\eta+O(1).$$
For the relaxed number-field line of Chapter 24 with inverse different included it is exactly
$$\widehat{\deg}\mathcal T_K=r_K+d_K-h_2+\tfrac12\log3.$$
After ordinary scalar extension to $F$, these degrees do not change. TN2 consequently gives, for the number-field line,
$$
\inf_{\varphi\ne0}\mathcal L(\varphi)
=h_2-r_K-d_K-\tfrac12\log3+\tfrac12\log(Nd_{\min}).
$$
For the rational line the analogous value is $\log(c/R)+\log\eta+\tfrac12\log(Nd_{\min})+O(1)$.

Therefore the hoped-for direct map from the codifferent cannot be found by optimizing unrestricted linear maps, trace weights, character combinations, larger split algebras, or allowing arbitrary local divisibility and compensating it at infinity. The exact minimum already contains the desired arithmetic height deficit, and rank enlargement adds rather than removes cost. In fixed rank, proving independently that an actual comparison has total loss at most $\varepsilon h+C_\varepsilon$ would indeed prove the abc-equivalent lower slope; the theorem does **not** preclude such an independent geometric proof. It rules out claiming that such smallness follows from trace linear algebra alone.

There is also no conflict with the concurrent [A3 ramified transverse complex](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/df00ca865e5bc03ecfa793df582568ce9cf29cb2/checkpoints/F0-5c-A3-ramified-transverse.md). That construction replaces $T_F\otimes M$ by $T_F\otimes J_A$, where the local exponent of $J_A$ is $(e_w-1)1_{v\in S}-\delta_w$. In tame boundary-supported extensions it is exactly the integral closure $B$, not the codifferent. Its genuinely noncontractible correction cone spends the tame different. The A3 trace to $T_F$ is surjective, but its source already contains the unknown target degree. TN2 applies to the actual original codifferent source; the branch's transverse trace does not construct an independent map from that source with the desired norm. The two results are complementary.

**Research consequence:** the next admissible comparison proposal must contain a new weight-changing geometric operation whose norm is estimated independently of the arithmetic target degree. A kernel, a cohomology group, or a formally positive ambient metric will not supply this without an exact estimate on its induced quotient. Neither TN1 nor TN2 proves GP, and the sharp rational and number-field slope problems remain open.


**Concurrent confirmation.** The independently developed [A4 branch note, Theorem A21](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fa8472d9943bc898be7a8ba724b2d5cbdc7218ac/checkpoints/F0-5c-A4-trace-dual-weight.md), proves the same minimization for the rational transverse line, and adds distinct results about bounded trace-one sections and an obstruction to algebra-linear multipliers. This overlap was detected during concurrent work; see the [integration map](../checkpoints/F0-5c-integration-map.md). It is not independent proof review of the manuscript as a whole.
