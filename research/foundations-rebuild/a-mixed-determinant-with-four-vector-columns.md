# A mixed determinant with four vector columns

AP-007.23a · Persistent · Paper proof

## 1. The array and the answers

On the **same four-letter word** use the three partitions $x,y,x+y$ over $\mathbf F_2$. Write $D_i$ for the contrast with weights $(1,-1)$ in the frame consisting of partition $i$ and either other partition. The signed path only depends on the first partition. Each $D_i$ has variance $2\log 2$. Any two distinct $D_i$ are opposite in a common frame. Follow [11l (1)](separation-on-one-word-before-raising.md#1-statement) for the actual test with its hub off the horizontal line.

Choose $q$ a positive integer and $a=(a_R,a_L)$, $b=(b_R,b_L)$ strictly positive and nonproportional. Use
$$
 M_q=\begin{pmatrix}1&0&1&1\\0&1&1&1+q\end{pmatrix},
 \qquad
 \begin{array}{c|cc}
     &\text{right}&\text{left}\\ \hline
  1&a_R D_x&a_L D_x\\
  2&b_R D_{x+y}&b_L D_{x+y}\\
  3&a_R D_y&a_L D_y\\
  4&0&0
 \end{array}                                                        \tag{1}
$$
In the word array the same column is read at the anchor and on both rays. At the hub it supplies the **vector** in (1) together with the original word. For example, column 3 supplies $e_1+e_2$. One can add the maximum weight in each direction to both bits of every frame in that direction and use the ordinary centered array. This also specifies the actual taps of column 4. Every two columns are independent as rational vectors. All four occur with positive multiplicity in the calculation.

Let $J,\phi_p,f_p$ denote geometric volume, a local sample with scalar price $-v_p$, and its expectation. These are total volumes in two rows. Use natural logarithms and the conjugate in all four real shifts with convention $V^\star(d)=\sup_\beta(d\cdot\beta-V(\beta))$. Set
$$
 d=(1/2,1/2,1/2,1/2),\quad
 \sigma=\sqrt{2\log2}\,|a|,\quad \tau=\sqrt{2\log2}\,|b|,
 \quad \rho=-\frac{a\cdot b}{|a|\,|b|}.
$$
Use a centered Gaussian **pair** $(X,Y)$ with these standard deviations and correlation $\rho$. Write
$$
 F(u)=\int_0^u \Pr(X>t,\ Y>t)\,dt,\qquad
 k_p=v_p(q(q+1)).
$$

**Theorem.** For (1) we have
$$
 \begin{aligned}
 J(0)&=(2\sigma+\tau)/\sqrt{2\pi},& \nabla J(0)&=d,\\
 J(0)-f_p(0)&=F(k_p),&
 \mathbf E\phi_p^\star(d)-J^\star(d)&=2F(k_p/2).                  \tag{2}
 \end{aligned}
$$
Both local answers hold almost surely before the expectation. For $k_p>0$ the two losses are strictly positive. The minimum weighted valuation of the rational minors at $d$ is **zero** at every prime. In particular a scalar content calculation misses the modification.

The real determinant at the very same multiplicities is
$$
 C_{M_q}(d)=\inf_{z_i>0}
   \big(\log\det(M_q\operatorname{diag}(z)M_q^t)-d\cdot\log z\big)
           =\log(4(q+1)).
$$
The sharp comparison with no added error holds, including the stronger conjugate test
$$
 2\sum_p\log p\ \mathbf E(\phi_p^\star(d)-J^\star(d))
       < \tfrac12\log(q(q+1))< C_{M_q}(d).                           \tag{3}
$$
The limiting formula holds for every fixed choice of the weights, without a size restriction. It makes no claim of a uniform finite-stage convergence rate as the weights or $q$ vary.

## 2. Which scalar computations are legitimate

Write $A,B,C,O$ for the one-row inputs of columns $1,2,3,4$ before shifts. Here $O$ is the unit. Use join, meet, real shifts $[s]$, volume $v$ and the projection rule in [AP-006.14c §3](../intrinsic-comparison/volumes-of-linear-systems.md#3-equations-and-witnesses), also with trivial valuation. Equality of lattice points means distance zero for $v(S\vee T)-v(S\wedge T)$.

There are three valid charts for scalar calculations.

* In $A,C,O$ the values are $X,-X,0$.
* In $A,B,O$ the values are $X,Y,0$.
* In $C,B,O$ the values are again $X,Y,0$, now with $X$ representing $C$.

In each chart shifts, joins, meets and volumes use translation, maximum, minimum and expectation. Indeed, the passage from one word to the two supports in [11l](separation-on-one-word-before-raising.md) is a theorem for the **whole matrix**, including augmented tests with equations. In each indicated pair use a common frame on each side, then [11d §5](two-sided-prime-volumes-and-the-ordered-estimate.md#5-the-two-geometries-on-a-word) and [11e §§1,5](scalar-disintegration-from-residue-ranks.md#1-criterion). In the second chart, for example, the scalar pair has the law of
$$
     \sqrt{2\log 2}\,(a\cdot Z,-b\cdot Z),
        \qquad Z\sim N(0,I_2).
$$
Only that pair uses these coordinates. In particular there is no prescription here to add the two separate prime losses.

For the sample assertion one can use [22n §1](scalar-factors-with-vertical-observations.md#1-scalar-factors). More explicitly every finite join of shifted generators in one chart has local mean equal to its geometric value. It uses a row of ones, hence integral domination on the retained samples forces the same value almost surely. Distributive identities within that chart have distance zero in the mean, so also almost surely. Values of meets of generators now follow by inclusion-exclusion from joins, and the same holds for any finite expression by distributivity and modularity. Use countably many rational shifts and continuity. This argument uses joint samples as in [22b §2](a-uniform-radius-for-the-sharp-mixed-determinant.md#2-a-comparison-with-one-moving-cut).

A single classical law on the three inputs is impossible. It would have $C=-A$ almost surely but both covariances with $B$ would be strictly negative. Also, on either ray separately the three half cuts are pairwise complementary. This rules out scalar disintegration of that entire ray by [11e §1](scalar-disintegration-from-residue-ranks.md#1-criterion).

## 3. Projection and clipping

Put $U=A[\beta_1]$, $V=C[\beta_3]$, $D=O[\beta_4]$. Projection to the first row gives $P=U\vee V\vee D$. In the second row over zero we have $B[\beta_2]\vee K$, where
$$
 K=\{v+(1+q)w:\ u+v+w=0,\ u\in U,\ v\in V,\ w\in D\}.
$$
Consequently the value of the original array is exactly
$$
                   v(P)+v(B[\beta_2]\vee K).                         \tag{4}
$$
This has kept the common coefficient of each column. The second summand is where the two readings of that coefficient interact.

In the $A,C,O$ chart,
$$
       K=(U\wedge V)\vee (1+q)(U\wedge D)\vee q(V\wedge D).           \tag{5}
$$
Indeed the three subgroups on the right arise from the three two-input relations, up to signs. If $D\wedge(U\vee V)=(D\wedge U)\vee(D\wedge V)$ holds literally, every relation is a sum of such relations by first decomposing $w$ and then taking the remaining relation between $U,V$. For equality in distance, the change in the kernel image from restricting $w$ to the smaller group costs at most the volume difference of those two groups. This follows by projection of the relation space to $w$, which has the same kernel for both choices, then by projection to the desired image, whose kernel can only decrease on restriction. Equivalently use (4) of AP-006.14c in coordinates on the equation space. The discrepancy is zero by §2. Multiplication by a nonzero integer $c$ in (5) means a shift by $-v_p(c)$, or zero shift geometrically.

For $k=k_p>0$, take $H=A$ if $p\mid q$, $H=C$ if $p\mid q+1$. Let $\alpha$ be its shift and $\gamma$ that of the other of $A,C$. Put $\delta=\beta_4$, $\eta=\beta_2$. In the first chart read $H$ as $X$ and its opposite as $-X$. Thus in (5) the meet of $H[\alpha]$ with $D$ has unit coefficient and the other meet with $D$ has shift $-k$. On the closed region
$$
                      2\delta-k\le\alpha+\gamma\le 2\delta          \tag{6}
$$
one gets
$$
 \begin{aligned}
 P&\ \longleftrightarrow\
     \delta+(X+\alpha-\delta)_++(-X+\gamma-\delta)_+,\\
 K&=(H[\alpha]\wedge O[\delta])\vee O[\delta-k].
 \end{aligned}                                                       \tag{7}
$$
To check the second line, put $s=X+\alpha$, $t=-X+\gamma$. The term $\min(s,t)$ is dominated by $\min(s,\delta)$ because $s+t\le2\delta$. When $t\ge\delta$ the remaining term $\min(t,\delta)-k$ is $\delta-k$. When $t<\delta$, $s\ge\delta-k$ by (6), and that term is redundant. These are pointwise operations on the first chart, giving equality of lattice points before adjoining $B$.

Now (4) is the explicit formula
$$
 \delta+\mathbf E(X+\alpha-\delta)_+
       +\mathbf E(-X+\gamma-\delta)_+
       +\mathbf E\max\{Y+\eta,[X+\alpha]_{\delta-k}^{\delta}\}.       \tag{8}
$$
Here $[x]_r^s=\max(r,\min(x,s))$. The last expectation uses just the chart on $H,B,O$. Changing chart is justified by (7). Replacing $X$ by the negative of the variable in the other chart while keeping $Y$ fixed would give a different answer.

## 4. The two evaluations and the optimizing shifts

First work geometrically, or with $k_p=0$. In (5) all coefficients are units. In the first chart $K$ is the median of $X+\beta_1,-X+\beta_3,\delta$. At zero shifts this is zero and $P$ reads $|X|$. This proves the claimed $J(0)$. For $\epsilon=\max_i|\beta_i|$ the median agrees with $\delta$ except where $|X|\le2\epsilon$, and their difference is at most $2\epsilon$ there. Thus the distance between $K$ and $O[\delta]$ is $O(\epsilon^2)$. This also bounds the error after joining with $B[\eta]$. The first volume is the expected maximum of $X+\beta_1,-X+\beta_3,\delta$. The unique maximizing symbol at zero is the first or the second with probability $1/2$ each. The second volume to first order is $\mathbf E\max(Y+\eta,\delta)$. The Gaussian marginals are continuous, proving differentiability with gradient $d$, also locally for $k_p=0$.

For $k>0$ take zero shifts in (8). Replacing the zero in $\max(Y,0)$ by $[X]_{-k}^0$ loses exactly $\min(k,(-X)_+,(-Y)_+)$. Central symmetry yields $F(k)$.

For the conjugate set $u=k/2$ and use the shifts
$$
                 \alpha=\eta=-u,\qquad \gamma=\delta=0 .              \tag{9}
$$
This is interior to (6). In the last maximum of (8), after adding $u$ to both arguments, compare $Y$ with $T=[X]_{-u}^u$. No equality event has positive mass since $|\rho|<1$. The derivative in $\eta$ is $1/2$ by joint sign symmetry, and the derivative in $\gamma$ is $\Pr(X<0)=1/2$. The derivative in $\alpha$ is
$$
           \Pr(X>u)+\Pr(|X|<u,\ Y<X)=1/2
$$
by the same symmetry. The four derivatives add to two by common translation. Convexity now proves that (9) attains the full local conjugate at $d$.

The first term $v(P)$ in (4) has decreased from its value at zero by $\tfrac12\mathbf E|T|$. The second at (9) is $-u+\tfrac12\mathbf E|Y-T|$. Since $d\cdot\beta=-u$, the conjugate difference is
$$
 \tfrac12\mathbf E\big(|T|+|Y|-|Y-T|\big)
     =\mathbf E\big[\mathbf 1_{XY>0}\min(|X|,|Y|,u)\big]=2F(u).
$$
This proves (2). The sign test in this formula is the joint event in the **surviving pair**.

## 5. Real determinant and the failed shortcut

Let $\Delta_{ij}$ be the minor in columns $i,j$. The absolute products for the three partitions $12|34,13|24,14|23$ are $q,1,q+1$. Thus at $d$ putting half mass on each of $13,24$ gives valuation zero everywhere, which is minimal by integrality. By Cauchy–Binet, after dividing the determinant by $\sqrt{z_1z_2z_3z_4}$, pairing complementary terms gives the lower bound $2(q+1+q+1)$. Equality is possible. In logarithmic coordinates the three equations equating the paired terms have independent normals $(1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1)$. This proves the asserted infimum.

For positive $u$ we have $0<F(u)<u/4$ since the bivariate Gaussian is nonsingular and the quadrant probability at zero is $\tfrac14+\arcsin(\rho)/(2\pi)<1/4$. This gives (3) by summing $k_p\log p$. The comparison at zero shifts follows also from $F(k)\le 2F(k/2)$.

If only the right or only the left weights in (1) are kept, the pair in (8) is perfectly opposite up to positive rescaling. The unshifted loss is zero. At (9) the derivative calculation still works since $Y$ is a strictly negative multiple of $X$ and ties with $T$ are null. Thus the conjugate loss is zero too. Adding the two answers therefore gives zero for both tests, although (2) is strictly positive at every prime dividing $q(q+1)$. The valid separation of the two words preserves a **joint maximum after elimination**. It does not separate that maximum into two expectations of maxima.

## 6. A numerical instance on two rays

Take $q=7$, $a=(4,1)$, $b=(1,4)$. Here $\sigma=\tau=\sqrt{34\log2}$, $\rho=-8/17$. The marks can be used with the common raise four on both ends. The signs in either single direction of the test would give neither of the positive corrections below.

| prime | surviving input $H$ | $k_p$ | unshifted loss | conjugate loss |
|---|---|---:|---:|---:|
| $2$ | column 3 | $3$ | $0.248773870$ | $0.357262346$ |
| $7$ | column 1 | $1$ | $0.134782694$ | $0.152429494$ |

The other primes contribute zero. $J(0)=5.810098693\ldots$. The twice-weighted sums are approximately $0.869423837$ and $1.088498975$ respectively, with real determinant $\log32=3.465735903\ldots$. To reproduce the quadrature with standard normal density $\varphi$ and distribution $\Phi$, use
$$
 F(u)=\frac{u}{\pi}\arctan(3/5)
      -2\int_0^u \frac{u-t}{\sigma}\,
                    \varphi(t/\sigma)\Phi(-5t/(3\sigma))\,dt .
$$
Indeed the quadrant probability at zero is the displayed initial slope and differentiation in the common threshold gives the two equal boundary integrals.

There is also a [finite check](check-four-vector-columns.py) independent of the quadrature. Run `python3 research/foundations-rebuild/check-four-vector-columns.py` from the repository root. It realizes the three directions by the integral high lines $e_1,e_2,e_1+e_2$ in each of two factors, with weight pairs of opposite sign. It computes all maximal minors of the resulting $8$ by $16$ array and compares with (8) on 7,440 choices, using exact integers. These finite checks illustrate the joint elimination. The passage to the physical words uses §2.

**Scope.** These computations use one noncollinear word array, including its finite-prime readings at their original scale. They concern the four-letter test (1), distinct from the 469-column probe. No replacement of its vectors by independent basis tags is used. This calculation proves neither the universal vector-transfer bound of [22j](the-cost-of-sending-a-column-vector.md) nor a counterexample to that bound. The mixed correction and the failure of the separate-loss shortcut occur even though the determinant inequality holds.
