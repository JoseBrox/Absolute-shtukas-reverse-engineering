# The sharp arithmetic region for two matrix cuts

**AP-007.10d.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ceab8d583bedc9a1ed7d82a0e9faf7a007936b8b/research/foundations-rebuild/the-sharp-arithmetic-region-for-two-matrix-cuts.md)); independently reviewed and clarified by Euler’s team. The plane now determines the asymptotic region of the two cut sizes in the finite-ring crossing problem with both errors. For equal alphabets of size $N$ the minimum sum of the two sizes is $N^{\sqrt2+o(1)}$, in the joint limit with increasing relative precision. For each exponent error, a common sufficiently high precision threshold works for all large sizes. The modulus can grow arbitrarily fast. For unequal alphabets we obtain the full circular boundary with its two one-cut alternatives. The same proof computes the cost of arbitrary sums for **every increasing homogeneous function** of the two cut sizes.

The input lower bound uses the plane constructed in [AP-007.9h](a-disk-from-four-arithmetic-prices.md) and the large-digit argument of [AP-007.10c §5](one-arithmetic-order-with-or-without-blocks.md#5-finite-rings-with-no-upper-size-bound-in-the-obstruction). The upper bound uses the coefficient lattice of [CP105-P](../intrinsic-comparison/hall-crossing-obstruction.md), with the two different weights of [AP-007.6a §4](the-exact-two-cut-cost-of-the-crossing.md#4-integral-upper-bound-on-the-same-arc). Compare the earlier [two-error criterion AP-007.6c](the-plane-and-two-ranks-over-finite-rings.md). The argument here handles arbitrary ideals of a fixed number field, including different error boxes at different archimedean places.

## 1. Statement

Let $M,N\ge1$, $P=MN>1$. On the four sites put
$$
      X(i,j,k,l)=\delta_{ik}\delta_{jl},\quad
      i,k\in[M],\quad j,l\in[N].
$$
For an array $Z$ write $r(Z),s(Z)$ for the least numbers of image generators of its matrix on $12|34$ and $14|23$, respectively. Work over $O/\mathfrak a$ for the integer ring $O$ of a fixed number field $K$ and a proper nonzero ideal $\mathfrak a$. These numbers are the least inner sizes of matrix factorizations. Indeed generators of the image give a factorization. Conversely a submodule of an image of a free module on $r$ generators has at most $r$ generators, by taking a preimage, working in each principal local quotient and combining by the Chinese remainder theorem.

The comparison is
$$
                  \beta X=\sum_j Z_j+E_0\pmod{\mathfrak a},\qquad
       \beta\in O\setminus\{0\},\quad E_0\text{ integral},\quad
            \|E_0\|_v\le B_v\quad(v\mid\infty),                   \tag{1}
$$
where $\|\cdot\|_v$ is the maximum entry modulus. Write
$$
    R=(\# O/\mathfrak a)^{1/[K:\mathbf Q]},\quad
    W_v=\max(B_v,|\beta|_v),\quad W=\prod_{v\mid\infty}W_v^{n_v},
    \qquad n_v=[K_v:\mathbf R]/[K:\mathbf Q].
$$
Assume for some fixed $0<\theta<1$ that
$$
       B_v\ge1,\qquad W\le R^{1-\theta},\qquad
                         \max_{v\mid\infty}|\beta|_v/B_v\ge R^\theta.   \tag{2}
$$
Only one place needs to attain the last bound. The basic case $\mathfrak a=q^3 O$, $\beta=q^2$, $B_v=q$ has $R=q^3$ and $\theta=1/3$.

Use normalized logs
$$
  a=\log_P M,\quad b=\log_P N,\qquad
  A_t=\sqrt{a^2+b^2+2abt},\quad B_t^*=\sqrt{a^2+b^2-2abt}
                        \quad(-1\le t\le1).
$$
The superscript distinguishes a cut exponent from an error bound.

**Theorem.** For every $\epsilon>0$ there are $P_0,C_0$ depending just on $K,\theta,\epsilon$ such that, if $P\ge P_0$ and $R\ge P^{C_0}$, then every presentation (1) with (2) satisfies simultaneously for every $t$
$$
           \boxed{\quad\sum_j \min\left\{
                \frac{r(Z_j)}{P^{A_t}},
                \frac{s(Z_j)}{P^{B_t^*}}\right\}
                                \ge P^{-\epsilon}.\quad}            \tag{3}
$$
There is a single integral construction with zero error for which the same left sides are at most a fixed power of $1+\log P$ times an absolute constant.

Here are two readings of this result.

* Let $\Phi$ be any positive function on the positive quadrant, nondecreasing in each coordinate and positively homogeneous of degree one. Omit zero summands. Let $D_\Phi$ be the minimum of $\sum_j\Phi(r(Z_j),s(Z_j))$ in (1). For $D_*=\max_t\Phi(P^{A_t},P^{B_t^*})$,
$$
            P^{-\epsilon}D_*\le D_\Phi\le C(1+\log P)^C D_* .       \tag{4}
$$
   The thresholds do not depend on $\Phi$. This includes the weighted cost $r^\alpha s^{1-\alpha}$ for all $0\le\alpha\le1$.
* For two summands $U,V$, bound just $r(U),s(V)$ respectively. Along $P\to\infty$, $\log_P R\to\infty$, $a\to a_0$, $b\to b_0$, the attainable pairs of **upper exponents** $u,v\in[0,1]$ in $r(U)\le P^{u+o(1)}, s(V)\le P^{v+o(1)}$ are exactly
$$
            u=1\quad\text{or}\quad v=1\quad\text{or}\quad
                       u^2+v^2\ge 2(a_0^2+b_0^2).                 \tag{5}
$$
   A zero summand is allowed. In particular for $M=N$ the minimum of $r(U)+s(V)$ lies between $N^{\sqrt2-2\epsilon}$ and $C(1+\log N)^C N^{\sqrt2}$ under the stated thresholds.

## 2. Passing through an arbitrary ideal

We record what is needed from arithmetic comparison for a fixed demand and a fixed finite menu of supplies, all **rational integral**. Suppose there are tests of the form (1) on powers of lengths $m\to\infty$, using $2^{o(m)}$ local restrictions of mixed supplies over $O/\mathfrak a$. Assume (2) and $(\log R)/m\to\infty$. We claim that every rational modular price of the demand is at most the largest price of the supplies.

We pass to a rational approximation by a single trace functional. No generator of the modulus ideal and no unit condition on the target multiplier is assumed; the trace, not raw coordinate parity, supplies high divisibility. Fix the codifferent $\mathfrak d^{-1}$ and set
$$
                  c=\left\lfloor \frac{\theta\log_2 R}{5m}\right\rfloor .
$$
Choose an archimedean tuple $z=(z_v)$ supported at a place giving the last bound in (2), such that $\operatorname{Tr}_\infty(z\beta)=1$. Here the trace sums real coordinates and twice the real parts at complex places. Use $1/\beta_v$ or $1/(2\beta_v)$ at that place. Then $|z_v|B_v\le R^{-\theta}$ throughout.

There exists
$$
 u\in 2^{cm}\mathfrak d^{-1}\mathfrak a^{-1}
       \quad\text{with}\quad
                W_v|u_v-z_v|\le C_K\,2^{cm}W/R
                             \quad\text{for every }v.              \tag{6}
$$
Indeed, for each ideal class fix a fractional ideal representative and an integral lattice basis of it. Write $\mathfrak d^{-1}\mathfrak a^{-1}$ as one of them times $\alpha\in K^\times$. The weighted geometric mean of the $W_v|\alpha|_v$ is at most a field constant times $W/R$ by the ideal norm. Multiply $\alpha$ by a unit to make each factor at most a fixed multiple of this mean, using the bounded covering radius of the unit lattice in the log hyperplane. Round in the scaled basis. This proves (6) also with real places.

Lift all matrix entries to $O$ using integral basis coordinates between $0$ and $\# O/\mathfrak a-1$, possible since this cardinality annihilates the quotient. Apply $\operatorname{Tr}_{K/\mathbf Q}(u\,\cdot)$ entrywise. The high error lies in $2^{cm}\mathbb Z$. The multiplier on the target differs from one by $O_K(2^{cm}R^{-\theta})$ and the low error after trace has size at most $O_K(R^{-\theta}+2^{cm}R^{-\theta})$. Multiplying the former error by the target entries, bounded by $2^{O(m)}$, still leaves total low error below $2^{-cm}/2$ for large $m$.

Expand the lifted matrix at each site in the integral basis, absorbing the trace of $u$ times the product of the selected basis elements into one scalar. The supply is rational. This gives only a bounded factor in the term count. All matrix sizes in absolute value are bounded by a fixed power of $R$, and so are the scalars by (6) and $W_v\ge1$. Rounding these scalars to a sufficiently large constant times $\log R$ fractional binary places keeps the total low error within $2^{-cm}$. Indeed all dimensions and term counts are at most exponential in $m$. We now have a sequence of dyadic tests of precision $c\to\infty$, with log heights $O(cm)$.

For clarity, the last three steps in [AP-007.10c §5](one-arithmetic-order-with-or-without-blocks.md#5-finite-rings-with-no-upper-size-bound-in-the-obstruction) apply at precisely this height. Split the entries into a bounded number of integral chunks of $\lfloor\delta cm\rfloor$ binary places, times powers of two, for a small fixed $\delta$. With $s_0$ sites, each restriction before its scalar has norm at most $2^{O(m)+s_0\delta cm}$. Clip as there, choosing $s_0\delta$ less than a quarter of the allowed fraction of high corrections in repetition. This still leaves arbitrarily large high precision after the small corrections have been taken out. The count overhead of the initial chunks is bounded for fixed $\delta$. Sending the allowed fraction to zero gives rate zero by AP-007.10c §§2–3. This proves the claimed price inequality. The trace step only uses the inequality on rational tensors and pays no loss proportional to $\log R$ in the number of terms.

## 3. Excluding a shortfall on the arc

Suppose (3) fails. Take a sequence of failures with $P\to\infty$ and $\log_P R\to\infty$. Pass to limits $a\to a_0,\ b\to b_0,\ t\to t_0,\ (A_t,B_t^*)\to(A,B)$. Sum the terms attaining the first minimum into $U$, assigning ties there, and the rest into $V$. By subadditivity of image generator counts,
$$
                    r(U)<P^{A_t-\epsilon},\qquad
                    s(V)<P^{B_t^*-\epsilon}.                        \tag{7}
$$
This step has no charge for the number of folds.

Choose nonnegative rational $a',b'$ slightly below the respective positive $a_0,b_0$, keeping any zero coordinate zero. Choose nonparallel Euclidean unit vectors $x,y$ with inner product close to $t_0$. These choices can be made so that $A'=|a'x+b'y|$ and $B'=|a'x-b'y|$ are positive and within $\epsilon/4$ of $A,B$. Fix positive rationals
$$
          \max(0,A-\epsilon/2)<u<A',\qquad
          \max(0,B-\epsilon/2)<v<B'.
$$
Take one fixed common denominator $k$ for $a',b',u,v$ and set $m=\lfloor\log_2 P/k\rfloor$. Restrict the target alphabets to sizes $2^{ka'm},2^{kb'm}$ by coordinate selection. They fit for large $P$. The two matrix sizes in (7) are at most $2^{kum},2^{kvm}$ respectively. Restricting the rows and columns cannot increase them.

Consider a fixed list with four terminals at $x,y,-x,-y$, and two pairs of centers
$$
        \pm h\,\frac{a'x+b'y}{A'},\qquad
        \pm h\,\frac{a'x-b'y}{B'}
$$
for a small fixed $h>0$. The fixed demand consists of opposite binary wire bundles of lengths $ka',kb'$ in bits. The two supplies join each terminal by its own size wire to the center on its side of the cut, and join the two centers by $ku$ or $kv$ binary wires. Use trivial legs at the unused centers. Roles at coincident positions can be placed at the same site, or treated as separate sites at distance zero.

In the $m$th power of the first supply the matrix factors for $U$ are the two tables at its centers, padded on the internal wire if necessary. Those of $V$ are realized by the second supply. Thus we have two restrictions giving just the test of §2 on this fixed list, with the original multiplier and no change of error bound.

Use the rational modular plane with binary wire value equal to length. The demand costs $2k(a'+b')$. For the first supply use $|x-hz|\le 1-h\langle x,z\rangle+h^2/2$ for unit $x,z$. The cost is at most
$$
            2k(a'+b')+2hk(u-A')+kh^2(a'+b').
$$
For the second use $-y$ and $v-B'$. Both prices are strictly below the demand for sufficiently small $h$. Dividing all prices by the positive common scale gives a normalized price contradicting §2. This proves (3), with no dependence on the relative alphabet sizes, including ratios approaching zero.

## 4. Sharpness and the whole region

By the two-weight integral coefficient identity in [AP-007.6a §4](the-exact-two-cut-cost-of-the-crossing.md#4-integral-upper-bound-on-the-same-arc), there is an exact integral sum for $X$ of at most $C(1+\log P)^C$ terms. For each term, for some $\tau\in[-1,1]$, its two factorization sizes are bounded by
$$
                C(1+\log P)^C\,(P^{A_\tau},P^{B_\tau^*})
$$
coordinatewise. Briefly, take the least partition weights $i,j$ whose ranks cover $M,N$. The same Laurent coefficient at shift $s$ factors through partition spaces of weights $i+j+s,i+j-s$ up to polynomial factors. The log partition estimates put the log sizes on the quarter circle of radius $\sqrt{2(a^2+b^2)}$ in base $P$, up to $O(\log(2+\log P)/\log P)$. Capping both log sizes at one puts them below the displayed arc to the same accuracy. If one alphabet is a singleton use the single tensor, with both sizes at most $P$. Multiply by $\beta$ and reduce. This proves the matching upper assertion for (3). For any $t$, each term has either $A_\tau\le A_t$ or $B_\tau^*\le B_t^*$.

For an increasing homogeneous $\Phi$, the value on any $(r,s)$ is at least
$$
                \min\{r/P^{A_t},s/P^{B_t^*}\}\,
                                 \Phi(P^{A_t},P^{B_t^*}).
$$
Such a function is continuous on the positive quadrant by multiplicative comparison of nearby coordinates. Take a maximizing $t$ and use (3) for the lower bound in (4). The single upper construction just given proves the other direction, with another absolute $C$.

For (5), if $u,v<1$ and $u^2+v^2<2(a_0^2+b_0^2)$, some point of the limiting arc has both coordinates strictly larger than $u,v$. Indeed its squared first coordinate can vary between $(a_0-b_0)^2$ and $1$, with the sum of squares fixed. If $a_0 b_0=0$ use the point $(1,1)$. Equation (3) applied to $U,V$ would then fail by a fixed exponential factor. Conversely the whole tensor in one term realizes either one-cut bound. In the remaining case choose a point of the limiting arc lying coordinatewise below $(u,v)$, using the same squared-coordinate interval. For the corresponding parameter $t$ split the integral construction into terms with $\tau\le t$ and with $\tau>t$. On the first group the $r$ sizes sum to at most $P^{A_t+o(1)}$, on the second the $s$ sizes to at most $P^{B_t^*+o(1)}$. This gives the two required upper exponents. For $M=N$ the point $t=0$ gives $P^{A_t}=P^{B_t^*}=N^{\sqrt2}$, proving the sum assertion as well.

**Scope.** These are paper proofs. The estimates allow arbitrary cancellation before the two cuts are measured. In (3) they use the two cuts of each individual summand. The hypotheses on precision matter. They do not give a lower bound with constant one at an arbitrary fixed modulus, or a decomposition of a specified tensor with arbitrary prescribed individual rank caps.


**Audit.** Independent tests covered 2,146,689 rational choices on the circular boundary and one-cut alternatives, 22,142 two-weight coefficient shifts, and nonprincipal ideals in both a real and an imaginary quadratic field. Unequal archimedean error boxes can require unit balancing before rounding; direct unbalanced rounding fails the tested bound. Each lower exponent error has its own common precision threshold. No upper modulus bound is imposed on the obstruction, and this does not assert an exact threshold at fixed low precision.
