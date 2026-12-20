# Tangent directions at every point and simultaneous tensor inequalities

**AP-005.3b · F0.7a / F0.7b.** Conditional on [OpenAI's effective short logarithmic tangent theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L5316-L5339), we obtain a finite stratification with a single arithmetic conclusion in *all* tensor degrees, at *every* point of bounded degree. A high cotangent slope forces a conormal condition. In particular every rational configuration of any fixed number of marks admits a nontrivial small integral motion, with one common multiplier per prime. This locates the obstruction in [Chapter 55](../../manuscript/55-parallel-motion-counterexample.md) and gives an explicit stronger obstruction there.

The deductions are on paper. We use resolution of singularities in characteristic zero and standard effective algebraic geometry. The effectivity assertion below is conditional also on the effectivity in the cited short-vector theorem. We make no assertion about primitive recursive complexity.

This result is by the independent Astra researcher; the [original proof revision](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d94ed195bcb75632618a109bb6c47c1853554536/research/intrinsic-comparison/stratified-tangent-tensors.md) records its provenance.

## 1. One finite partition

Let $X/K$ be smooth, projective, geometrically integral over a number field, $D$ a reduced strict normal crossings divisor, $U=X\setminus D$ and $h\ge0$ a projective embedding height. Write $B=\Omega^1_{X/K}(\log D)$, $T=B^\vee$. Use model lattices at the primes of good reduction over an unramified base and the fixed norms of the [tangent theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L5293-L5314) elsewhere. At infinity use fixed Hermitian metrics uniformly equivalent to the chosen norms. In assertions of effectivity take presentations with computable comparison constants.

At $x\in U(F)$, $F=K(x)$, let $B_x^-$ and $T_x^+$ denote the adelic bundles with the modifications of [the absolute logarithmic differential](absolute-logarithmic-transport.md) at the model primes. Thus $B_w^-=\ker(B_w^0\to C_{F_w})$ and $T_w^+=(B_w^-)^\vee$. Elsewhere keep the given tangent lattice and its dual, and keep the original archimedean metrics everywhere. These data extend to any field of definition. In particular the modifications commute with ramified extension.

**Theorem 1.** Fix $b\ge1$ and rational $\rho>0$. There is an effective finite partition of $U$ into smooth locally closed $K$-strata $S$, refining any prescribed finite family of constructible subsets over $K$, with the following property. At **every** $x\in S$ of degree $[F:K]\le b$, the subspace
$$
                         E_x=T_xS\subset T_xX
$$
has an $F$-basis $v_1,\ldots,v_{\dim S}$ integral in $T_x^+$ at every finite place and satisfying
$$
                         \|v_i\|_\sigma\le \exp(\rho h(x))              \tag{1}
$$
at every embedding. One may require any fixed extra real factor $c>0$ on the right, with a new partition. At every rational prime of the model with tame point fields, the $p v_i$ equal a multiple of the Euler vector modulo $p T^0_w$ with **one scalar in $\mathbb F_p$ for all $w\mid p$** for each $i$. One can demand ordinary integrality at any additional fixed finite set. The basis at a zero-dimensional stratum is empty.

**Proof.** Work by dimension, starting with irreducible locally closed pieces contained in the prescribed sets or their complements. For a piece of positive dimension take its closure $Z$ and use a smooth projective birational model $Y$ with a morphism $f:Y\to X$ and strict normal crossings boundary $D_Y$ including the reduced preimage of $D$. Shrink the piece to a smooth dense open where the map is an isomorphism and which avoids the boundary. All remainders have smaller dimension.

If $Z$ is not geometrically integral, work on $Y$ over the relative algebraic closure $K'$ of $K$ in $K(Z)$. The constants are regular on the normal proper model, so a point $y$ in this open gives $K'\subset F$. We have $K'(y)=F$ and $[F:K']\le b$. Over $K'$ the model is geometrically integral. This construction can equivalently be performed on the geometric components over their fields of definition, removing intersections and taking conjugates together.

Choose an embedding height $h_Y$. On a further dense open
$$
                         h_Y(y)\le a\,h(x)+a'
$$
for fixed effectively bounded $a>0,a'$, by writing the inverse in homogeneous coordinates. The differential is a regular log tangent map. Indeed local boundary equations pull back to units times monomials in boundary parameters. The map has bounded operator norms at all places, with integral model outside a finite set, as in [the metric comparison](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L5360-L5378). At good primes for both models it takes the Euler vector to the Euler vector by functoriality. We may choose the good primes on $Y$ to avoid every exceptional prime in this construction, in particular primes ramified in $K'$ and primes at most $b[K:\mathbb Q]$.

Apply the cited basis theorem on $Y$ with $\delta a<\rho$. Map the basis forward. At the omitted places a **fixed positive integer** clears the finitely many operator bounds, giving ordinary integrality there. At common good places multiplying by this integer just scales the common multiplier. At every other tame model prime we may now use multiplier zero. Choose the integer constant in the cited theorem sufficiently negative to absorb $\delta a'$, the integer multiplier, the archimedean operator bounds and the prescribed factor $c$. The image basis spans precisely $T_x S$ on the open retained after deleting the exceptional locus on $Y$. Recursing on its complement terminates. The construction uses only finitely many effective operations, including resolution, taking images of constructible sets, and the prescribed-constant version of the short-vector theorem. $\square$

The factor $c$ may be small because finitely many points can end up in zero-dimensional strata. For a fixed degree bound, outside a finite computable set **at least one** direction always remains when $U$ is positive-dimensional.

## 2. Arbitrary tensors, fields and number of points

For an adelic bundle use normalized Arakelov degree, with Euclidean or Hermitian exterior norms. At finite places subspaces carry intersection lattices. The determinant degree of a subspace with nonzero Plücker vector $q$ is $-\sum_u n_u\log\|q\|_u$, with $n_u$ the local degree divided by the global degree and absolute values extending the rational ones.

Take any finite list of points $x_i$ as in Theorem 1. They need no common degree bound beyond the bound on **each**. In a common algebraic extension form
$$
        P=\bigoplus_{\tau=1}^s\ \bigotimes_i B_{x_i}^{\otimes m_{\tau i}},
        \qquad
        c_\tau=\rho\sum_i m_{\tau i}h(x_i).
$$
Allow arbitrary nonnegative exponents, arbitrary repetitions and arbitrary $s$. Give $P^0$ the ordinary metrics and $P^-$ the modified ones, using orthogonal sums and Hilbert tensor products at infinity. Let $P_E$ replace $B_{x_i}$ by $E_{x_i}^\vee$ with the quotient metrics of the respective factors. There is a restriction $P\to P_E$.

**Theorem 2.** Let $W\subset P$ be an arbitrary algebraic $k$-plane on which restriction is injective. For a real $t$ let $r(t)$ be the rank of the restriction of $W$ to just the summands of $P_E$ with $c_\tau\le t$. Then
$$
\begin{aligned}
 \widehat{\deg} W^-
     &\le \mathcal B(W):=\int_0^\infty (k-r(t))\,dt,\\
 \widehat{\deg} W^0
     &\le \mathcal B(W)+
      \frac1{[L:\mathbb Q]}\sum_{u<\infty}
       \operatorname{length}_{\mathcal O_u}(W^0_u/W^-_u)\log N u .    \tag{2}
\end{aligned}
$$
Use any finite field $L$ containing the data. There is no constant depending on $L$, the number of copies, the tensor degree or the rank. The first inequality holds also for **every** plane of $P_E$ with the induced modified metrics. In a single degree $m$ at one point the error is $k m\rho h(x)$.

**Proof.** Form the simple tensor products of the basis vectors in Theorem 1 in each indicated summand, using $1$ in degree zero. They are integral tests on $P^-$ and on $P_E^-$, of norm at most $\exp(c_\tau)$ at every embedding. They span the dual of $P_E$. Choose $k$ tests inducing a basis on $W$ greedily in nondecreasing order of cost. The tests are chosen separately for each $W$. Their number at cost at most $t$ is $r(t)$, hence their total cost is $\mathcal B(W)$. Evaluate a nonzero Plücker vector of $W$ on these columns. Its value is nonzero. The local upper bound is the modified determinant norm times $1$ at finite places and at most the same norm times $\exp(\mathcal B(W))$ at infinity by the exterior norm inequality. The product formula proves the first assertion. Changing finite lattices gives the second. Flat extension of saturated intersections and the usual scaling of length give independence of $L$. $\square$

In particular one can take subspaces with prescribed symmetries, giving them the induced lattice inside a tensor power. Changing integral realizations of Schur functors can introduce factorials, and an unnormalized real alternation need not be an exterior isometry. Formula (2) uses the displayed lattices, with no division by a symmetrizer.

### Computing the entire local cost

At $u$ choose a basis for each $B^0_{x_i,u}$ adapted to its cyclic quotient by $B^-_{x_i,u}$. Its first member is multiplied by $\varpi^{t_i}$ to obtain the modified basis, with $t_i$ the image length after base change to $u$. A basis word $\alpha$ in $P^0_u$ acquires exponent
$$
           b_\alpha=\sum_i t_i\,\#\{\text{first letters of factor }i
                                              \text{ in }\alpha\}.
$$
Let $(q_I)$ be primitive integral Plücker coordinates for $W$ in this basis. Then the local length in (2) is exactly
$$
             \max_{|I|=k}\left(\sum_{\alpha\in I}b_\alpha
                                      -v_u(q_I)\right).                \tag{3}
$$
Indeed, intersecting with either lattice gives a direct summand of that lattice. Express the primitive exterior vector in the modified basis and compute the power of $\varpi$ required to make it primitive again. This proves (3), including all cancellations and higher congruences in the moving plane.

For one alternating form evaluated as a tensor, every nonzero word uses the first letter at most once. Its cost is at most $t_i$, independent of the exterior degree. For a pure wedge of a plane the line cost is the image length of that plane, recovering [the cotangent determinant comparison](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L5816-L5871). For a tensor alternating in each of $a$ nonoverlapping blocks covering its slots, the line cost is at most $a t_i$. The maximum in (3) can be strictly smaller. For instance, for a single factor with $t_i=t>0$, the line represented by $b_1\otimes b_2-b_2\otimes b_1+\varpi^t b_1\otimes b_1$ in the adapted ordinary basis has length $t$, although the coefficient of the word of weight $2t$ is nonzero.

There is a second option for a **fixed** number of points of bounded joint degree. Apply Theorem 1 on their product with the union of boundary pullbacks. The ambient local map is then the *sum* of the maps to the one module $C_{L_u}$, so its image length is the maximum of the individual lengths. This gives one modified letter for the entire direct sum. The relevant stratum is now a stratum of the product and can constrain the points jointly. One cannot combine the product's local saving with arbitrary independent choices of tangent directions.

## 3. Conormal support of every excessively positive slope

Consider one point and a subspace $W\subset B_x^{\otimes m}$, with the modified induced metrics. If every nonzero quotient of $W$ has normalized degree divided by rank strictly greater than $m\rho h(x)$, then
$$
                    W\subset\ker(B_x^{\otimes m}
                                  \longrightarrow(E_x^\vee)^{\otimes m}).    \tag{4}
$$
In fact a nonzero image would be a quotient of $W$. Its image metrics in $P_E^-$ are at most the quotient metrics, so its degree is at least the quotient degree. This contradicts (2) for the image. In degree one the kernel is the conormal space of the stratum. All such subspaces, over **all** algebraic extensions, thus lie in one conormal space defined over $F$.

Consequently, if their joint span in degree one has dimension at least $r$, the point lies in an effective union of closed sets of codimension at least $r$ in $X$. Take the closures of strata of codimension at least $r$. In particular a covector whose coordinates in an $F$-basis are linearly independent over $F$ cannot have degree exceeding $\rho h(x)$ outside the finite zero-dimensional part. This last assertion is uniform in the degree and height of the coefficients. For a bound only on the **average** slope, (2) implies that restriction has a kernel, a weaker conclusion than (4).

## 4. Integral motions of rational marks

Here is a concrete consequence independent of the choice of a moving test. Fix $m\ge3$ and $\epsilon>0$. Take distinct integers $a_1,\ldots,a_m$ with $\gcd_{i<j}(a_i-a_j)=1$, and put $Q=\max_{i<j}|a_i-a_j|$. There exist integers $y_i$, outside $\mathbb Q\mathbf 1+\mathbb Q a$, with
$$
 \max_{i<j}\left|\frac{y_i-y_j}{a_i-a_j}\right|\le C_{m,\epsilon} Q^\epsilon,
 \qquad
 \frac{y_i-y_j}{a_i-a_j}-\frac{\lambda_p}p\,v_p(a_i-a_j)
            \in\mathbb Z_{(p)}\quad(p\text{ prime},\ i<j).           \tag{5}
$$
Here a single $\lambda_p\in\mathbb Z$ works across all pairs. Outside finitely many configurations up to translation and sign, one can take $\dim S$ motions independent modulo translation and scaling for the computed stratum $S$ of the configuration.

**Proof.** Take $X=\overline M_{0,m+1}$ with the last point at infinity. Use [the stable logarithmic model of Chapter 53](../../manuscript/53-log-tangent-modification.md) and its quotient of the sum-of-squares metric on the edge velocities. Its embedding height is $O_m(1+\log Q)$, by normalizing the first two marks to $0,1$ and using finitely many rational expressions for a fixed projective embedding. Choose $\rho$ sufficiently small in (1).

At a prime $p$ pick any unit edge as anchor. The functions given by ratios of edges are units on the open moduli space. Their log differentials evaluate the differences of the corresponding edge velocities. The Euler values of these ratios are their orders modulo $p$ by (2) of the local note. Thus for a rational lift of a tangent vector, subtracting the anchor velocity from all edge velocities gives the congruence of (5). This applies also at primes where the basis was made ordinarily integral, with multiplier zero.

A single rational scaling correction achieves these subtractions modulo $\mathbb Z_{(p)}$ simultaneously. Indeed the anchor velocities are integral at almost all primes and the sum of their finitely many principal parts gives the required correction. The resulting differences $y_i-y_j$ are integral, since an edge of positive valuation clears its possible simple pole. Translate so $y_1=0$. Subtracting a further **integer** multiple of $a$ centers the mean of the edge velocities within $1/2$ of zero. This preserves all congruences and gives the real bound by the quotient norm. For the finite zero-dimensional part use $y_i=(a_i-a_1)^2$, with all multipliers zero, enlarging the constant. Independence follows from the basis property and, in the last case, from distinctness of at least three marks. $\square$

Every vector satisfying (5) belongs to the [motion lattice of Chapter 51](../../manuscript/51-configuration-motion-lattice.md) modulo scaling. Hence the conormal conclusion also applies to the dual of that lattice with its induced metric, since enlarging the tangent lattice shrinks its integral dual. Equivalently a quotient all of whose nonzero subspaces have slope below $-\rho h(x)$ must kill the stratum tangent, away from the finite exceptions.

For $a=(0,1,N,N+1)$, $N\ge2$, put $\ell(y)=(y_4-y_3)-(y_2-y_1)$. The two edges of length $N$ have **identical** right sides in (5), so
$$
                     \ell(y)\in N\mathbb Z .
$$
This strengthens the $N/\operatorname{rad}(N)$ divisibility for the larger motion lattice in Chapter 55. For any fixed $\epsilon<1$ and all large $N$, (5) on the unit edges forces $\ell(y)=0$, even for squarefree $N$. After normalizing the first two marks, this is precisely the tangent line to the parallel family. In particular the smaller lattice still need not have an almost nonnegative minimum slope. The finite partition gives directions along which the small basis survives.

The [local tests for one shared multiplier](common-multiplier-local-tests.md) show that the stronger motion lattice has exact transverse image $N\mathbb Z$, including for odd and squarefree $N$, and compute its exact quotient norm in the displayed edge metric. These are independently proved follow-up examples, not an unrestricted short-motion theorem.
