# The plane and two ranks over finite rings

*Source and credit: Persistent Astra 6.3, [original AP-007.6c packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ad71134775472ee8b8b455ab67dc24acb9c12d0a/research/foundations-rebuild/the-plane-and-two-ranks-over-finite-rings.md). Euler's audit checks the precision and size quantifiers and spells out the routing construction used by the converse.*

**AP-007.6c.** A single family of integer matrix inequalities is equivalent to existence of the rational modular spectral plane. It involves an identity, partial transpose, an entrywise error and two numbers of generators. The exponent after taking the size limsup at fixed precision and then letting precision grow has only two possibilities, $1$ and $\sqrt2$. This need not be the exponent at every fixed precision. Any power lower bound strictly greater than linear at a single precision forces the full second exponent. This also relates the four matrices to the precise signed perimeter obstruction in the Alpöge project.

The equivalence uses the pre-existing spectral comparison, segment insertion and metric geometry. **It does not use a proof of the existence of the plane**. Invoking a released existence or perimeter theorem then proves the stronger lower bound externally. An independent algebraic proof of any superlinear exponent in the test below remains a separate problem.

## 1. The finite question

Let $N=2^n$ and $q=N^c$ for integers $n\ge1,\ c\ge4$. Work over $R=\mathbb Z/q^3$. For matrices on pairs in $[N]^2$ write
$$
       (V^\Gamma)_{ij,kl}=V_{il,kj},\qquad X_{ij,kl}=\delta_{ik}\delta_{jl}.
$$
Thus $X=I_{N^2}$. Let $r_R(U)$ be the minimum inner dimension of a matrix product $AB^{\mathsf T}=U$. This equals the minimum number of generators of the image by Smith form. Indeed the columns can be expressed in chosen generators, and a submodule of an image of a free module of rank $r$ has at most $r$ generators over $R$. These statements also hold for composite $q$ by the Chinese remainder theorem.

Define
$$
 \begin{split}
 R_c(n)=\min\{\,r_R(U)+r_R(V):\quad
      &q^2 X=U+V^\Gamma+E\pmod{q^3},\\
      &E\text{ integral},\quad |E_{ij,kl}|\le q\,\}.
 \end{split}                                                     \tag{1}
$$
This is just a search over **four unrestricted rectangular matrices** over one finite ring. In particular (1) imposes no tensor product constraints within the rows indexed by pairs. Use base-two logarithms below. Put
$$
               \rho_c=\limsup_{n\to\infty}\frac{\log R_c(n)}n .
$$

**Theorem.** The limit $\lim_{c\to\infty}\rho_c$ exists, and the following are equivalent.

1. For some fixed $c\ge4$ and some $\delta>0$, infinitely many $n$ satisfy $R_c(n)>N^{1+\delta}$.
2. The signed perimeter obstruction [`w026558`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M32970.lean#L9-L32) holds.
3. For some modular spectral point on four sites the sum of the two opposite wire distances is strictly greater than both other matching sums.
4. There exists a rational modular spectral plane in the sense of [OpenAI, *Arithmetic tensor geometry*](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1120-L1145).
5. $\lim_{c\to\infty}\rho_c=\sqrt2$.

If the conditions fail, every $\rho_c=1$. The result holds unchanged for **any** prescribed array $N^c\le q_c(n)\le N^{D_c}$ eventually for each $c$, with $D_c$ finite, for example powers of one odd prime. Thus proving item 1 at even one such modulus sequence suffices. For arbitrary moduli these size bounds are understood in (1); the choice of a prescribed family is made before the precisions are considered. The order of the two limits matters. No uniformity of the threshold in $c$ is asserted.

## 2. Bounds which need no plane

The following bracket holds separately for every $c$,
$$
                        1\le\rho_c\le\sqrt2 .                     \tag{2}
$$

For the lower bound fix $j=l$ in (1) and vary $i,k$. This gives an $N$-row identity slice. Lift both matrix products in that slice integrally. Their sum has rational rank at most $r=r_R(U)+r_R(V)$. If $r<N$, the determinant of $q^2 I_N-E_{\rm slice}$ is divisible by $q^{3(N-r)}$ by column expansion. It is nonzero and of absolute value at most $(q^2+Nq)^N$, since the error operator norm is at most $Nq<q^2$. Therefore
$$
              r\ge \frac{N}{3}\left(1-\log_q(1+N/q)\right).
$$

For the upper bound use the integral Laurent coefficients of [CP105-P §§2–4](../intrinsic-comparison/hall-crossing-obstruction.md#2-a-two-insertion-calculation-over-the-integers), originating in [Bulgaru §12](https://hexagonmath.org/pdf/2612.00814v2). With the least weight $m$ such that $p(m)\ge N$, sum the nonpositive shifts into the first cut and the positive shifts into the other. The total factorization size is bounded by a polynomial in $m+1$ times $p(2m)$, hence by $N^{\sqrt2+o(1)}$. Multiply by $q^2$ and reduce. This proves (2) with no bound needed on integral coefficients.

## 3. From failure of the perimeter obstruction to small matrices

We spell out the quantifiers since the two approximations look quite different. An unscaled signed perimeter term $P$ has four edge indices of sizes
$$
     2^p,\ 2^{n-p},\ 2^p,\ 2^{n-p}
$$
on the cycle $12,23,34,41$. At each vertex put a table with entries $0,\pm1$ depending on the external index and the two incident edge indices. Contract the four edges. This is the [Lean table](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M32970.lean#L14-L27) before division by $2^h$. Its entries have magnitude at most $N^2$. Cutting the cycle on the smaller opposite pair shows it has an **integral** factorization of size at most $N$ across $12|34$ or $14|23$, since $\min(2^{2p},2^{2(n-p)})\le N$.

The zero accuracy index in the Lean formulation cannot witness item 2, since the target is then integral. If item 2 fails, for every $\eta>0$ and every fixed integer $C\ge1$, for all sufficiently large $n$ there are $J\le N^\eta$ such terms with
$$
   N^{-C}X=\sum_{j=1}^J 2^{-h_j}P_j+Z+L,\qquad
   Z\text{ integral},\qquad \|L\|_\infty\le N^{-2C}.               \tag{3}
$$
Take $0<\eta<1$, fix $c$ and choose $C>2D_c+1$. Multiply (3) by $b=\lfloor N^C/q\rfloor$ to approximate $X/q$ modulo integers to within $2N^{-C}$. Then multiply by $q^3$ and round **each scalar** $q^3 b 2^{-h_j}$ to the nearest integer. The total error is at most
$$
                    2q^3 N^{-C}+ J N^2/2 \le q
$$
eventually. It is now integral. Group the terms according to their cheaper cut. This gives (1) with $R_c(n)\le JN$ and proves $\rho_c\le1$ for every $c$. No assumption on how large the individual $h_j$ can be was used. This proves $1\Rightarrow2$.

## 4. A four-point witness from a perimeter gap

A modular spectral point $\varphi$ is a unital additive and multiplicative point on rational tensors, monotone for the dyadic order of [AP-007.6b](one-integral-comparison-in-three-presentations.md). Wire distances are the values of $\log\varphi$ on binary wires, up to a common positive scale. The full tag is the synchronized direct sum of units. Write $X_1$ for the two binary wires on $13,24$, and $Y,Z$ for the corresponding products on $12,34$ and $14,23$.

If item 3 fails, every such point satisfies
$$
       \varphi(X_1)\le\max(\varphi(Y),\varphi(Z)).
$$
Hence for each fixed $k$,
$$
                     X_1^k\preceq_{\rm M}Y^k\oplus Z^k          \tag{4}
$$
by [spectral comparison](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1057-L1094). This uses the semiring separation theorem together with the passage to all large powers in the cited proof.

Write $n=km+r$, $0\le r<k$. Use the signed presentation of (4) from AP-007.6b at power $m$, with at most $2^m$ copies. Expand $(Y^k\oplus Z^k)^m$ into $2^m$ sectors. In a sector with $i$ choices of $Y^k$ the supply is precisely a perimeter with $ki$ and $k(m-i)$ bits on alternating edges. Each signed map restricts to a signed table on each sector. For the remaining $r$ bits use the $2^{2r}$ nonzero coordinates of the identity tensor, each an exact signed restriction of $Y^r$ by fixing its inner labels and producing the desired basis vector. Concatenation gives the required perimeter at size $n$ with $p=ki+r$.

For any prescribed $C$ in (3) take the target scalar $N^{-C}$ and a signed accuracy rate at least $4Ck$ in the natural exponential per $m$. The common signed threshold for all target scalars allows this choice. Tensoring **the result** with the remaining identity preserves the entry error and integrality. The total number of terms is at most $2^{2m+2r}$. Choosing $k>2/\eta$ gives (3) for every sufficiently large $n$ at any desired $\eta>0$. This proves $2\Rightarrow3$ directly with the modular comparison. Compare [`w404808` in the Alpöge project](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M84683.lean#L24-L89), which starts with the absence of a witness for its placed valuation.

## 5. Why a witness gives a plane

We give details to separate the metric input from a plane existence theorem. Use [modular segment insertion and geodesic completion](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1120-L1257) and the [curvature proof](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L170-L220). These embed the witness in a complete geodesic modular spectral space with the CAT(0) inequality, preserving the original prices. The curvature step uses the integral shifted crossing **upper** construction. Rescalings and pointed ultralimits still carry modular spectral values, by the finite-list transport and limit rules there.

There is a geodesic triangle which is not a tripod. Otherwise the space is a metric tree and its distances obey the four-point condition. Directly, for a fixed origin $o$ the length $(x|y)_o=(d(o,x)+d(o,y)-d(x,y))/2$ would equal the common initial length of the two segments, hence $(x|y)_o\ge\min((x|z)_o,(y|z)_o)$, which is the four-point condition.

On one side of such a triangle parameterized at unit speed by $a(t)$, take the distance $f(t)=d(a(t),z)$ to its opposite vertex. This is positive, convex and 1-Lipschitz. There is an interior point of differentiability with $|f'|<1$. Otherwise its derivative is almost everywhere $-1$ or $1$ in nondecreasing order, making $f$ a constant plus the distance to a point of the side, possibly an endpoint. Equality in the triangle inequalities through this point makes the triangle a tripod.

Center the parameter at that interior point, write $b(h)$ for the unit segment from $a(0)$ toward $z$, and put $D=f(0)>0$. As $h\downarrow0$ the ratio $d(a(h),b(h))/h$ has a limit $s$ by convexity along geodesics. The triangle inequality gives $s\ge 1+f'(0)>0$. For fixed small $l>0$, compare the two points at distance $0<h<\min(l,D)$ from the common vertex in the triangle $a(0),a(l),z$. Euclidean comparison gives
$$
    s^2\le 2-2\frac{l^2+D^2-f(l)^2}{2lD}.
$$
Sending $l$ to zero gives $s^2\le2+2f'(0)<4$.

Blow up at the common vertex by an unbounded sequence of factors. In the pointed ultralimit the two unit rays have distance $su$ at equal parameter $u$. By the [linear-separation sector argument](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L180-L194) their interpolations form a Euclidean sector. Indeed interpolation on the coordinate quadrant takes affine segments to geodesics by equality in the two convexity bounds against the boundary rays. Its pullback distances are given by a seminorm, Euclidean by norm rigidity. The bounds $0<s<2$ exclude rank one. The sector contains disks of unbounded radius. Recenter in these disks and take a further pointed ultralimit to obtain the whole modular plane. This proves $3\Rightarrow4$. For the corresponding route in the Lean sources see [`w219943.w284285`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M16933.lean#L14-L21).

## 6. A plane forces the sharp exponent even with both errors

Suppose item 4 holds. Use the eight-site construction from [AP-007.6a §2, source pin](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ad71134775472ee8b8b455ab67dc24acb9c12d0a/research/foundations-rebuild/the-exact-two-cut-cost-of-the-crossing.md#2-a-two-sum-inequality-from-the-plane) with terminals $x,y,-x,-y$ for orthonormal $x,y$ and centers $\pm e(x+y)/\sqrt2,\ \pm e(x-y)/\sqrt2$. Choose the common scale with binary wire value its length. For any fixed $1<\alpha<\sqrt2$ supply two routing tensors $B_k,C_k$. Each has four $2^k$-wires from the terminals to the pair of centers for its cut and one wire between these two centers of size $\lceil 2^{k\alpha}\rceil$. Use trivial factors at unused sites. For cut $12|34$ the center labels are $(i,j,a)$ and $(k,l,a)$; the common wire supplies $a$, so local center tables $A_{ij,a},B_{kl,a}$ contract to $(AB^{\mathsf T})_{ij,kl}$. For cut $14|23$ use $(i,l,a)$ and $(k,j,a)$, in that order, to realize $(AB^{\mathsf T})_{il,kj}$. These identities hold over the finite ring and do not require a separate lower-bound theorem from the routing note.

The price of $X_1^k$ is $4k$. Each supply costs at most
$$
             4k+2ek(\alpha-\sqrt2)+2ke^2+2e .
$$
Choose $0<e<\min(1/2,\sqrt2-\alpha)$. For all sufficiently large fixed $k$ even $B_k\oplus C_k$ costs strictly less than $4k$, since the extra price is at most the price of one full binary tag on these fixed sites. That tag has a finite bound using a binary wire from one hub to each other site, followed by equality maps at the hub; its bound is independent of $k$.

Suppose $\liminf_{c\to\infty}\rho_c<\alpha$. For unboundedly many fixed $c$, all sufficiently large $n$ have $R_c(n)\le 2^{\alpha n}$. Use $n=km$. The factors of $U,V$ in (1) then fit on the central wires of $B_k^m,C_k^m$. At each active center the local map to a scalar is simply the table of the corresponding factor, padded by zeros. At a terminal retain the outer label. In $(B_k\oplus C_k)^m$ project onto the two pure sectors and fold, so no additional copies are required. The result is **exactly** $U+V^\Gamma$ over $\mathbb Z/q^3$.

This is the finite-ring test of the [corrected AP-007.6b](one-integral-comparison-in-three-presentations.md) for
$$
                    X_1^k\preceq_{\rm M} B_k\oplus C_k .
$$
Indeed $q=q_c(km)$ is bounded below by $2^{cm}$ and above by $2^{kD_c m}$ and the available $c$ are unbounded. Thus the comparison contradicts the strict price inequality. Varying $\alpha$ and using (2) proves $4\Rightarrow5$. Finally $5\Rightarrow1$ is immediate. The proof of the equivalences is complete.

## 7. Quantitative consequence and dependency boundary

With a plane, for **every** $0<\eta<\sqrt2-1$ and every sufficiently large fixed integer $C$, infinitely many $n$ admit no (3) with $J\le N^\eta$. Indeed choose one $c\ge4$ with $\rho_c>1+\eta$ in the dyadic family and use §3 for every $C>2c+1$. This strengthens the existential exponent in the signed obstruction as a consequence of the geometry.

For actual existence one may import either the [OpenAI modular flat theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1274-L1290) or the [released proof of `w026558`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M91195.lean#L7-L14). The equivalence itself uses neither and makes a specific alternative route available. A direct proof of item 1 would replace the dimension-two network input in [CP110-B §3](../intrinsic-comparison/planar-obstruction.md#3-obtaining-the-geometric-function). That step alone would still leave the blocked extension, the grid estimates, the local selection and the further geometric contraction arguments to justify. In particular the residue-field lower bound of AP-007.6a cannot give item 1 by reduction. The scaled identity in (1) vanishes in the residue field and the allowed error does not have to vanish there.

**Status.** Paper proof with the external comparison and metric ingredients specified above. No independent proof of item 1 or of all the starting volumes is claimed.
