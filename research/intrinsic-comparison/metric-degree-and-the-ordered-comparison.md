# A metric degree equivalent to the ordered comparison

**Result (Persistent Astra 6.3, AP-006.5).** We define a real metric degree, without using the released source height, on the [system with the overlap arrows](permutation-arrows-and-arithmetic-volume.md). The inputs to its formula are actual finite-place indices, the real order on positive matrices and a translation-invariant mean. It uses no source degree. Finiteness is proved by the ordered determinant estimate. Conversely the degree inequalities recover that estimate, including the allowance on arbitrary filtered columns.

The construction permits non-diagonal metrics, kernels and ordinary matrices involving the new integral arrows. The projection inequality has no additional error constant beyond the actual local index. It need not be an equality. The bound for an arbitrary map uses exactly the top part of its logarithmic singular-value distribution. On the original scalar matrices this is the usual Euclidean singular-value bound with a fractional last multiplicity. On the new arrows one uses the group trace. The log covolume is geodesically convex. Its slopes at infinity recover all projected ranks, with a uniform finite error bounded by the initial height. The argument builds on the continuation and staggered cut in [CP111-D](column-degree.md#3-continuation-tests-and-exact-cuts). We take a translation-invariant mean of bounded marginal values after allowing elementary inputs at a prescribed real cost.

## 1. Statement

Write $H_{\rm bin}(x)=-x\log x-(1-x)\log(1-x)$, with the endpoint values given by continuity. Use the generated rational objects in row powers $M^n$ of mass $n$, with primitive lifts $\Lambda_p S$ and integral indices as in [AP-006.2](geometry-from-prime-power-tests.md). Let $\Gamma$ be as in [AP-006.4b](permutation-arrows-and-arithmetic-volume.md), or trivial for the scalar theorem. Integral matrices have entries in $\mathbb Z\Gamma$. Put
$$
 \mathcal A=C_r^*(\Gamma;\mathbb R),\qquad
 L(G)=\tfrac12\tau_n\log G
$$
for a strictly positive invertible covariance $G\in M_n(\mathcal A)$, with the unnormalized matrix trace over the usual group trace. The real metric is $G^{-1}$. Write $r(S)$ for rank, $m(S)=n-r(S)$, and
$$
 D(g,S)=\sum_p\log p\,\ell_p(\Lambda_p(gS):g\Lambda_p S).
$$
For a single integral column $v$ write $S'=S+vM$ and
$$
 d_v=r(S')-r(S),\qquad
 q_v(S)=\sum_p\log p\,\ell_p(\Lambda_p S':\Lambda_p S+vO_p).
$$
For $B\in\mathrm{GL}_n(\mathbb Q\Gamma)$ put
$$
        I(B,S)=D(bB,S)-r(S)\log b
$$
for any positive integer $b$ clearing denominators. Invertibility here means a two-sided inverse in the rational group ring matrices.

**Theorem.** There exists a single simultaneous additive function $h(S;G)$ on the specified states. Define the log covolume and degree by
$$
                  f(S;G)=h(S;G)-L(G),\qquad
                  \deg(S;G)=-f(S;G).
$$
Direct sums use block diagonal covariances. At unit metric $f\ge0$. The normalizations are $h(0;G)=L(G)$ and $h(M^n;G)=0$. Both functions are continuous in $G$. For positive $a$,
$$
\begin{aligned}
 h(S;a^2G)&=h(S;G)+m(S)\log a,\\
 f(S;a^2G)&=f(S;G)-r(S)\log a.
\end{aligned}
$$
In increasing covariance order $h$ is nondecreasing and $f$ is nonincreasing.

* **Real calibration.** For $D_0=\bigoplus_i U_i$ elementary, $u_i=r(U_i)$, we have
$$
 h(D_0;G)\le F(G,u):=
 \inf_{z_i>0}\left[L(G+\operatorname{diag} z)-\tfrac12\sum_i u_i\log z_i\right].
                                                                    \tag{1}
$$
In particular $\deg(U;1)\ge-\tfrac12 H_{\rm bin}(r(U))$.
* **Column inequality.** If $G\ge G'+a^2vv^*$ with $G'>0$, then
$$
               h(S;G)\ge q_v(S)+d_v\log a+h(S';G').                 \tag{2}
$$
* **Change of coordinates.** For $B$ as above,
$$
                f(BS;BGB^*)=f(S;G)-I(B,S).                          \tag{3}
$$
Thus for any integral unitary chart change with integral inverse the degree is preserved under transport of the covariance. The same change on all rows commutes with scalar metrics on row indices.
* **Projection.** Split the ambient rows as $X,Y$. For $K=S\cap X$ in $X$, $T=\pi_Y S$ in $Y$ and $H=\left(\begin{smallmatrix}G&C\\C^*&J\end{smallmatrix}\right)>0$,
$$
 f(S;H)\ge D(\pi_Y,S)+f(K;G-CJ^{-1}C^*)+f(T;J).                     \tag{4}
$$
The identical inequality holds for $h$.
* **All maps.** For an integral matrix $g$ with $l$ output rows put $K=S\cap\ker g$, $T=gS$, and $Z=J^{-1/2}gG^{1/2}$. Then
$$
 f(K;G)+f(T;J)+D(g,S)
       \le f(S;G)+\mathcal L_{r(T)}(Z),                              \tag{5}
$$
where
$$
 \mathcal L_r(Z)=\inf_{a>0}
     \left[r\log a+\tfrac12\tau_l\log_+(ZZ^*/a^2)\right].
$$
Here $\log_+ x=\log\max(1,x)$. This is the integral of the top $r$ logarithmic singular values, with trace multiplicities. Indeed the scalar infimum cuts the spectral distribution at a quantile, counting a suitable part of a tied mass. Endpoints follow by a limit.

Use the assumptions of AP-006.4b for the forward implication. More precisely the only numerical allowances used are the ordered bound starting with elementary rows followed by full columns and the free isogeny formula there. The latter is already true in that realization. The local operations, index laws and finiteness on generated maps are as proved in AP-006.2. Conversely (1), (2) and the full-state normalization imply the entire filtered ordered bound on this system.

## 2. Arithmetic and real identities

For an integral $B$ invertible over $\mathbb Q\Gamma$, its inverse times an integer is integral. Thus it is injective on the unit lattices. It gives
$$
 q_{Bv}(BS)=q_v(S)+D(B,S')-D(B,S).                                  \tag{6}
$$
At a prime compare $B(\Lambda S+vO)$ with $\Lambda(BS')$ through $B\Lambda S'$ and also through $\Lambda(BS)+BvO$. The additional denominator in the second comparison has length $D_p(B,S)$ because
$$
     \Lambda(BS)\cap B\Lambda S'=B\Lambda S
$$
by the constrained inverse image rule. Length is preserved on applying the injective map to the first quotient. Sum the equality. Also
$$
                q_{bv}(S)=q_v(S)+d_v\log b
$$
for a positive integer $b$. Indeed the column contribution modulo $\Lambda S$ is the quotient of $O_p$ by the pure constrained kernel inside it, of quotient rank $d_v$. Scaling costs $d_v v_p(b)$ in local length. These identities also prove independence of the denominator in $I$. In particular $I(B,M^n)=L(BB^*)$ by [the free isogeny formula](permutation-arrows-and-arithmetic-volume.md#5-the-free-isogeny-formula).

We use
$$
 L(BGB^*)=L(BB^*)+L(G),\qquad
 L(H)=L(J)+L(G-CJ^{-1}C^*).                                         \tag{7}
$$
For the first identity vary $G$ along a positive segment from the identity. The trace derivative of $\tau\log G$ is $\tau(G^{-1}G')$ by the resolvent formula for the logarithm and cyclicity. It is unchanged by congruence with an invertible $B$. In particular $L$ is order preserving. A block shear has $L(BB^*)=0$, by the same derivative along the shear path, whose logarithmic derivative is strictly triangular. Factor a block covariance by a shear to obtain the second identity.

## 3. Continuation values

For $(S;G)$ take any finite ordered list of integral columns filling the rational ambient from $S$, with prices $a_i>0$ satisfying
$$
                       \sum_i a_i^2 v_i v_i^*\le G.
$$
Its value is the sum of $q_{v_i}(S_{i-1})+d_i\log a_i$ at the successive states. Define $P$ as the supremum of these values and put
$$
               P_*(X)=\sup_{k\ge1} k^{-1}P(X^{\oplus k}),\qquad
                       X=(S;G).
$$
Disjoint tests concatenate. Coordinate columns give the lower bound $\tfrac12 m(S)\log\lambda_{\min}(G)$, using any positive scalar lower spectral edge. Hence the supremum over $k$ equals the limit by superadditivity, allowing infinity for now. $P_*$ is superadditive on lists and homogeneous in integral copies.

For an elementary product the ordered bound with $[I\mid V]$ gives $P(D_0;G)\le F(G,u)$. Indeed take arbitrary positive $z$ on the identity columns and $a_i^2$ on the continuation, then use monotonicity of $L$. If needed, append a basis with weights tending to zero. The initial identity increments are $u_i$, and all the conditional entropy terms vanish. The function $F$ adds exactly on elementary products with block diagonal covariance because the infima separate. This proves the same upper bound for $P_*$. Full states have $P=0$, since their index and increment are always zero.

We use the word **context** for any other summand kept unchanged on both sides of an inequality. The next rules for $P_*$ hold in every context, before additivity is established.

1. Monotonicity in $G$ and the column rule (2) follow by allowing more tests or prepending one column on each copy. Disposing of a state earns at least the coordinate lower bound by a separate test.
2. Change of coordinates for $P_*$ has the correction $L(BB^*)-I(B,S)$. For integral $B$, send each test column to $Bv$. Sum (6) to telescope. Any reverse test can be pulled back using $B^{-1}$ and clearing each denominator while dividing its price by the same factor. The scalar column identity makes this exact. More explicitly, for an integral multiple $w=bB^{-1}v$ of a reverse column $v$, applying (6) to $w$ compares $Bw=bv$ with $w$, and the scalar adjustment cancels on the price. This proves equality for integral $B$. Rational scaling, then clearing a denominator of $B$, gives the assertion for rational group ring changes. In a context use $B\oplus I$. The index of that map has the same correction.
3. For block diagonal covariance, (4) holds for $P_*$, as proved next.

### Exact projection with a context

When adding only columns in $X$, let $S_i$ be the resulting states and $K_i$ their kernels under projection to $Y$. The latter are obtained by the same additions to $K$. At each prime the successive quotient projects onto
$$
                       \pi_Y\Lambda S_i/\pi_Y\Lambda S_{i-1}.
$$
The kernel of this map of quotients is the successive quotient on $K_i$. Indeed subtract an old lift when the projection is already in the preceding image. The intersection with the old denominator is exactly $\Lambda K_{i-1}+v_i O$ for a column in $X$. This uses the primitive kernel identity **before** reduction. Hence filling $X$ modulo $K$ gains precisely the kernel-test value plus $D(\pi_Y,S)$, since the final state is $X\oplus T$. Ranks gained are the kernel increments. The argument permits other free summands on the kernel side.

To allow a continuation test mixing the two outputs with a context $R$, take any such test on $k$ copies of $(K,T,R)$. Start with $N+1$ batches of $k$ copies of $(S,R)$. Fill the first batch's kernel separately. At step $j$ run the fixed test jointly on the kernel of batch $j$, the now separate output $T$ of batch $j-1$ and the context of batch $j$. Fill the unused end terms separately. This is the [staggered construction of CP111-D](column-degree.md#3-continuation-tests-and-exact-cuts). The real block budgets are disjoint, since each step uses whole coordinate blocks with their own covariances once. The $N$ tests each gain an additional $kD(\pi_Y,S)$. The end scores have a fixed finite lower bound independent of $N$. Divide by $k(N+1)$, send $N$ to infinity and take the supremum over fixed tests. This proves contextual (4) for $P_*$ with $C=0$.

## 4. A formula for one degree

The continuation value need not itself be additive. We first allow extra elementary inputs at their real prices, and afterwards average marginal values.

A list of priced states is added by direct sum. Identify permutations of the rows and their covariances, which leave $P_*$ unchanged. For each such list $X$ put
$$
 Q(X)=\sup_{E\ \mathrm{elementary}}\{P_*(X\oplus E)-F(E)\}.             \tag{8}
$$
An elementary list may have any strictly positive covariance. The empty list has price zero. The price $F$ is finite by the coordinate lower bound and (1) for $P_*$, taking for example all $z_i=1$ for an upper bound.

We need a uniform estimate in **every** context. For each $X$ there exist a fixed elementary $E_X$ and a finite $c_X$ with
$$
              P_*(R\oplus X)\le P_*(R\oplus E_X)+c_X                 \tag{9}
$$
for all $R$. To see this, write a generated object as $B(D_0\cap\ker A)$ with $D_0$ elementary and $A,B$ integral. Such a presentation is obtained by naming all intermediate variables, giving unconstrained variables full rows and clearing denominators. To obtain the kernel or image of $g$ on a state $S$ first include empty output rows. Send $S\oplus0$ to its graph by a lower block shear with entry $g$. This integral automorphism has integral inverse, zero index and zero log determinant. To have any desired block diagonal covariance on the graph take a sufficiently large scalar covariance on both inputs, then use monotonicity. Apply the contextual cut of Section 3 and dispose of the unwanted piece at its coordinate lower bound. This bounds the continuation of the selected output in terms of the inputs and a fixed finite constant. Use this operation for the kernel of $A$ and then the image under $B$, including the necessary empty rows from the start. All inequalities are oriented as in (9), without subtraction of two infinite values.

Applying (9) with $R=E$ and using exact additivity of $F$ across separate blocks shows
$$
 P_*(X)\le Q(X)\le F(E_X)+c_X,\qquad
 Q(0_{\rm list})=0,\qquad Q(R\oplus E)\le Q(R)+F(E).
$$
The last inequality uses (8), grouping the two elementary inputs. Every contextual comparison of Section 3, including (9), holds for $Q$ by keeping the same extra elementary input on both sides. Thus the marginal
$$
                     b_X(R)=Q(R\oplus X)-Q(R)
$$
is bounded uniformly in $R$ between the coordinate lower bound of $X$ and $F(E_X)+c_X$.

Fix a positive normalized translation-invariant mean $\mathfrak m$ on bounded real functions of this commutative monoid of lists. For existence, average over the sums of $0,\ldots,N-1$ copies of each of finitely many lists, independently with multiplicity. Translation by a listed summand changes the average by at most $2/N$ times the supremum norm. Take a cluster point over increasing finite sets and $N$, by compactness on bounded coordinates. This works even without cancellation. Define
$$
                         h(X)=\mathfrak m_R\, b_X(R).                  \tag{10}
$$
The identities $b_{X\oplus Y}(R)=b_X(R)+b_Y(R\oplus X)$ and translation invariance give exact additivity. All the contextual inequalities with their rewards now hold for $h$. In particular we have (1), (2), (3) and (4) for block diagonal covariance. There is no choice of presentation in (8) or (10). We make no assertion of uniqueness as the mean varies.

The coordinate lower bound gives $h(S;I)\ge0$. At a full state the lower bound is zero, and $F=0$ by taking all $z_i$ to infinity. Scalar rational dilations give the stated scaling laws by (3), since $I(aI,S)=r(S)\log a$ for rational $a>0$. Squeezing between scalar dilations using monotonicity of $h$ gives the laws for all real dilations and norm continuity at every positive invertible covariance.

## 5. Empty rows and change of metric

By (1), $h(0;G)\le L(G)$, with equality at the identity. To prove equality everywhere we cannot simply assume that rational group ring units are dense. For $A=G^{1/2}$ use
$$
 \begin{pmatrix}I&A\\0&I\end{pmatrix}
 \begin{pmatrix}I&0\\-A^{-1}&I\end{pmatrix}
 \begin{pmatrix}I&A\\0&I\end{pmatrix}
 =\begin{pmatrix}0&A\\-A^{-1}&0\end{pmatrix}.
$$
Approximate the entries of the shears independently by rational group ring entries. Each product remains invertible over that ring. Apply (3) to the zero subspace and the doubled identity covariance. By continuity $f(0;G)+f(0;G^{-1})=0$. Each term is nonpositive, proving the normalization.

For (4) first take $V=CJ^{-1}$ rational over the group ring. The shear $B=\left(\begin{smallmatrix}I&-V\\0&I\end{smallmatrix}\right)$ makes the covariance block diagonal while preserving the kernel and projected image. We have
$$
                   I(B,S)+D(\pi_Y,BS)=D(\pi_Y,S).                   \tag{11}
$$
Indeed, for $b$ clearing denominators, compare $bB\Lambda S$ with $\Lambda(BS)$ first on the kernel and then on the projection. On the kernel the charge is $r(K)\log b$. On the projection it is $D(\pi_Y,S)+r(T)\log b-D(\pi_Y,BS)$, by the inclusion of $b\pi_Y\Lambda S$ in $\pi_Y\Lambda(BS)$ inside $\Lambda T$. Adding proves (11). Use (3), (7) and the block diagonal cut. For general $C$, take $C_j=V_j J$ with rational group ring $V_j\to CJ^{-1}$. Strict positivity holds eventually. The final inequality involves the original $S$ and its fixed kernel and image only, so continuity proves (4).

Take $0\oplus S$ with covariance $\operatorname{diag}(I,G)$. The lower shear with rational group ring entry $V$ fixes this subspace pointwise, with $I(B,0\oplus S)=0$. Cut its new covariance by (4). Since empty log covolumes vanish,
$$
                        f(S;G)\ge f(S;G+VV^*).
$$
Approximate a square root of any positive difference by such $V$. This proves the opposite monotonicity of $f$.

Two useful exact formulas follow. An upper shear with entry $-CJ^{-1}$ fixes $S\oplus0$ pointwise. By approximation as above,
$$
       f(S\oplus0;H)=f(S;G-CJ^{-1}C^*).
$$
Consequently an integral graph has the **induced metric**. More generally, if $A$ comprises the first columns of an integral matrix with integral inverse, then
$$
            f(AS;G)=f\big(S;(A^*G^{-1}A)^{-1}\big).                  \tag{12}
$$
Use (3) for the completion, the preceding formula and the inverse block identity. In particular for ordinary scalar primitive basis columns $A$ and an entire input power,
$f(AM^k;G)=L(A^*G^{-1}A)$, by integer basis completion. For a scalar real metric this is exactly the log Euclidean covolume.

## 6. The map estimate

Take $S\oplus0$ with covariance $\operatorname{diag}(G,tJ)$, $t>0$. The integral lower shear with entry $g$ gives the graph of $g$ on $S$, with the same $f$. Cut by the second coordinate. The kernel covariance is at most $G$ in positive order. The projection index is $D(g,S)$, since the shear and its inverse are integral. Hence
$$
                 f(S;G)\ge f(K;G)+D(g,S)+ f(T;tJ+gGg^*).
$$
For $a>0$ the last covariance is dominated by
$$
                 J^{1/2}\max(a^2 I,tI+ZZ^*)J^{1/2}.
$$
Here the maximum with a scalar uses functional calculus. By decreasing monotonicity of $f$, increasing monotonicity of $h$ relative to $a^2J$, and (7),
$$
 f(T;tJ+gGg^*)\ge f(T;J)-r(T)\log a
                   -\tfrac12\tau_l\log_+\big((tI+ZZ^*)/a^2\big).
$$
Let $t\downarrow0$ and take the best $a$. This proves (5).

For ordinary integer matrices at unit metrics take $a=\max_{ij}|g_{ij}|$ if nonzero. The positive-log term is at most $\tfrac12\log\det(I+gg^t/a^2)$ and hence at most $\tfrac12\sum_i\log(1+\#\operatorname{supp}(\mathrm{row}_i(g)))$ by applying Hadamard to $I+gg^t/a^2$. The analogous column bound follows by the determinant identity and Hadamard on $I+g^tg/a^2$. Zero maps and empty rows are immediate. Thus at unit metric (1), (3)–(5) imply the numerical degree inequalities in [M33392, `v622112`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M33392.lean#L44-L60) on the generated family with the specified actions. This includes the stated sign of the degree and removes the additive projection error. Equation (5) controls image and kernel together even for maps that fail to be injective.

For an integral group matrix $g$ on the whole input, $r(gM^n)$ equals the spectral mass of $(0,\infty)$ for $gg^*$ with the given trace. Indeed the finite regular ranks divided by the group orders have ultralimit $r(gM^n)$ by the construction and scalar Smith form. The polynomial trace limit in [AP-006.4b, (3)](permutation-arrows-and-arithmetic-volume.md#3-ordered-comparison-in-the-enlargement) implies convergence of the spectral measures against continuous functions on a common compact interval. Approximate the indicator of $(0,\infty)$ from below. This gives spectral mass at most the arithmetic rank. If strictly smaller, the infimum in (5) is $-\infty$ as $a\downarrow0$, a contradiction. In particular
$$
 f(\ker g;I)+f(gM^n;I)+D(g,M^n)
                 \le \tfrac12\int_{(0,\infty)}\log x\,d\mu_{gg^*}(x).
$$
This follows by monotone convergence on the positive spectrum and implies finiteness of this logarithmic integral. No uniform integrability of the finite-stage logarithms has been assumed. The coordinate-change identity (3) does not extend to an arbitrary unit of the reduced real group algebra, or to every reconstructed integral isomorphism: the [fixed positive-gap example](group-determinant-prime-escape.md) distinguishes those cases from rational group-ring isogenies.

## 7. Geodesic convexity and exact slopes

For $G,J>0$ the two equal marked copies $S\oplus S$ are preserved by any scalar rational rotation. The index correction for an invertible rational two by two mixing $B$ of the copies is $r(S)\log|\det B|$ by Smith form. Apply (3) and (4) after such a rotation and approach angle $\pi/4$. The projected image and kernel are both $S$, the projection index is zero and the two covariances in the cut are the arithmetic and harmonic means. Thus
$$
 f(S;G)+f(S;J)
 \ \ge\ f\left(S;\tfrac{G+J}2\right)
           + f\left(S;2(G^{-1}+J^{-1})^{-1}\right).
$$
Iterate. Both matrix means are equivariant under simultaneous congruence, so their iteration reduces to the identity and $G^{-1/2}JG^{-1/2}$. In the scalar iteration on its compact spectral interval, the product stays fixed and the gap at least halves each time. This gives midpoint convexity for the geometric mean $G\#J=G^{1/2}(G^{-1/2}JG^{-1/2})^{1/2}G^{1/2}$. Continuity gives convexity on the full geodesic obtained by replacing the middle exponent by $t\in[0,1]$. The same holds for $h$ since $L$ is affine there.

Here is an exact description of the recession on every coordinate apartment. Fix row blocks $1,\ldots,k$ with initial positive block diagonal covariance $G_0=\bigoplus G_i$. Put
$$
 G_s=\bigoplus e^{-2s_i}G_i,\qquad
 \rho(A)=r(\pi_A S),\qquad
 \mathcal B=\{x\ge0:x(A)\le\rho(A),\ x([k])=r(S)\},
$$
where $x(A)=\sum_{i\in A}x_i$ and $A$ ranges over block subsets. Use $p(s)=\max_{x\in\mathcal B}x\cdot s$. Then
$$
             \lim_{t\to\infty}t^{-1}f(S;G_{ts})=p(s),
       \qquad f(S;G_s)\le f(S;G_0)+p(s).                            \tag{13}
$$
If $G_0=I$ we also have $f(S;G_s)\ge p(s)$, so the error is between zero and the initial log covolume, uniformly in every direction and scale.

To prove this, order blocks by decreasing $s$. The projected rank is a polymatroid by rank-nullity and modularity applied to kernels of coordinate projections. Its successive increments on these prefixes give a point of $\mathcal B$ by diminishing returns. Summation by parts shows it maximizes $x\cdot s$. In (4) project first onto the largest-weight block, then repeat on its kernel with the next block. The ranks in the projected outputs are exactly those increments. The lower bound is $tp(s)$ plus the sum of the fixed output log covolumes in their original metrics and the nonnegative indices. This proves the claimed lower bound at $G_0=I$.

For an upper bound up to $O(1)$ we use the following inclusion estimate. For $S\subset U$ and $J\le G$,
$$
 f(S;J)\le f(S;G)+f(U;J)-f(U;G)+\tfrac12 r(U)\log2.                 \tag{14}
$$
Indeed apply (5) to subtraction on $(S;G)\oplus(U;J)$ with output metric given by covariance $G$. Its squared operator norm is at most two. The kernel is the diagonal copy of $S$, whose log covolume by (12) is that for $(G^{-1}+J^{-1})^{-1}\le J$. This proves (14).

Subtract the least weight from every $s_i$ by the scalar law. Take $X$ a block of weight zero and $Y$ the remaining blocks. Put $U=X\oplus\pi_Y S$ in (14) with $J=G_{ts}$ and $G=G_0$. The $X$ terms cancel. We have reduced the upper bound to the corresponding one on $\pi_Y S$, up to constants independent of $t$. Induction now gives $tp(s)+O(1)$ since the last block had weight zero. This proves the limit. The function $t\mapsto f(S;G_{ts})$ is convex, hence its chord slope from zero at one is bounded above by the limiting slope. This removes the constant and proves (13).

In particular for $G_0=I$ the convex conjugate of $s\mapsto f(S;G_s)$ has effective domain **exactly** $\mathcal B$, with values in $[-f(S;I),0]$ there, by separation and (13). Every projected rank is read off as the slope for a zero-one weight. The same recession calculation holds after any rational group ring change of basis by (3). Thus the metric degree records the rank data of all such flags even though its bounded part may depend on the mean.

A useful related inequality concerns two arbitrary generated $S,T$ in the same ambient with the same covariance $G$. Put $U=S\cap T$, $a=r(S)-r(U)$, $b=r(T)-r(U)$ and let $q(S,T)$ be the prime sum for the inclusion $\Lambda S+\Lambda T\subset\Lambda(S+T)$. Then
$$
 f(U;G)+f(S+T;G)+q(S,T)
 \le f(S;G)+f(T;G)+\tfrac12(a+b)H_{\rm bin}\!\left(\frac a{a+b}\right).
                                                                    \tag{15}
$$
The last term is zero at $a+b=0$. Apply (5) to subtraction with input covariances $\lambda G,(1-\lambda)G$, output covariance $G$ and $0<\lambda<1$. The normalized operator is a coisometry and the index is $q(S,T)$. The diagonal kernel has induced covariance $\lambda(1-\lambda)G$ by (12). Optimize in $\lambda$, allowing endpoint limits. In particular (15) is a bounded error per fixed ambient for rescalings of the log covolume. We have not assumed exact submodularity at this scale.

## 8. Recovering the full ordered comparison

Assume only (1), (2) and $h(M^n;G)=0$ on this arithmetic system. From an elementary product add a filling list of full columns $v_i$ with prices $\sqrt{z_i}$. Start at covariance $V\operatorname{diag}(z)V^*+\epsilon I$ and end at $\epsilon I$. Iteration of (2) and (1) gives the bound for $[I\mid V]$ with independent prices on both sets of columns. Decrease $\epsilon$ to zero after fixing the positive identity prices. This recovers the first ordered comparison.

Now add $v_i U_i$ in any order starting from zero and ending at full rank. Set $u_i=r(U_i)$, $d_i=r(S_i)-r(S_{i-1})$. Start instead with $D_0\oplus0$ where $D_0=\bigoplus U_i$. Add the **full** graph columns $(e_i,v_i)^t$ in order. The increment is $1-u_i+d_i$, with prime index exactly that of the filtered addition. Indeed subtract the processed columns times their upper coordinates from the bottom rows by an integral shear. After step $i$ the first $i$ upper rows are free, the remaining upper rows unchanged, and the bottom state is $S_i$. In computing the new denominator the new graph column supplies the whole $i$th row and the old $U_i$ contributes $-v_i\Lambda U_i$ on the bottom. This proves both assertions including the integral one.

Take diagonal identity prices squared $x$ on the upper rows and $Y$ on the empty lower rows. Use squared graph prices $z$. The log determinant term by (7) is
$$
 \tfrac12\sum_i\log(x_i+z_i)+
      L\!\left(Y+V\operatorname{diag}\left(\frac{x_i z_i}{x_i+z_i}\right)V^*\right).
$$
Let $Y\downarrow0$, interpreting the log by a decreasing limit when necessary. Change variables to $w=xz/(x+z)>0$ and $\alpha=x/(x+z)\in(0,1)$ componentwise. The remaining scalar terms before the factor $1/2$ are
$$
 \log(x+z)-u\log x-(1-u+d)\log z
       =-d\log w-(1-u)\log(1-\alpha)-(u-d)\log\alpha.
$$
The independent infima give
$$
 \sum_i q_{v_i,U_i}(S_{i-1})
 \le \inf_{w>0}\left[L(V\operatorname{diag}(w)V^*)-\tfrac12\sum_i d_i\log w_i\right]
    +\tfrac12\sum_{d_i<1}(1-d_i)H_{\rm bin}\left(\frac{u_i-d_i}{1-d_i}\right).
$$
Here $q_{v_i,U_i}$ uses $v_i\Lambda U_i$ in the denominator. This is the entire [ordered allowance of AP-006.4b](permutation-arrows-and-arithmetic-volume.md#3-ordered-comparison-in-the-enlargement), including its scalar specialization [AP-003.1](ordered-determinant-and-filtered-columns.md). The single weighted deficits are bounded in turn by the sum of these successive charges, as in AP-006.2.

The argument proves an equivalence on the given arithmetic data, including the free isogeny law as an input to the forward construction. It neither removes the choice of covariance and mean nor proves compatibility with a given external height normalization. It neither proves feasibility of the initial balanced tests from scratch nor asserts a height on arbitrary extra subobjects. In particular the ordinary primitive diagonal in two free rows has log covolume $\tfrac12\log2$ by (12). A theory requiring zero height there needs a change of normalization or scale.

[Finite checks](../../computations/check_metric_degree.py) use exact rational arithmetic and SymPy on 72 lattices with varying metrics, a noncommuting regular representation of $S_3$ and the scalar price change including its endpoint cases. They test the finite formulas. The construction of the simultaneous degree is a paper proof.

For arithmetic quotients, the [Euler correction](invariant-scalar-quotient-index.md) is necessary when an invariant denominator is not pure. The [carried-family example](finite-orbit-family-index.md) separately distinguishes the index on an external sum from its index on the actual join. Neither formula selects a metric on that quotient.

## Consequences on the generated system

An [exact covariance criterion](metric-covariance-index-defect.md) bounds the transport defect by the difference between the full trace log and arithmetic index. The [quarter relation](quarter-projected-degree-slopes.md) turns a literal signed split defect into a width between coordinate rank slopes. The [copy-size comparison](metric-height-copy-growth.md) explains why matching a zero-height convention requires checking the allowed size of the actual graph presentation.

The [refinement enlargement](integral-refinements-and-fields-of-flags.md) respects the degree laws when one degree is chosen on it. The [scaled arithmetic construction](elliptic-arithmetic-system-and-moving-primes.md) then gives the zero-diagonal height interface without identifying the unscaled metric degree with the released height.
