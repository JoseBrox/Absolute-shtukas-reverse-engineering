# CP119-P. Which rank losses persist through every depth?

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-119-rational-and-primary-ranks.md) · [Phase theorem](primary-phases.md) · [Rational area](two-scale-rank.md)

## 1. An exact separation of the rational and arithmetic questions

Use any of the fixed presentations in [CP119-H](primary-phases.md) for which the phase law has a limit at each prime, in particular the harmonic law. Set $r_{p,h}=\lim R_{p,h}$, $r_0$ equal to the normalized rational kernel in a common subsequential or ultralimit, and $T$ equal at each stage to the torsion of the cokernel. Use expectations before limits for random packets. The Smith identities give
$$
 \begin{split}
 \lim b^{-1}\mathbf E\log_p|T/p^hT|&=h(r_{p,h}-r_0),\\
 t_{p,h}&=h r_{p,h}-(h-1)r_{p,h-1},\qquad t_{p,1}=r_{p,1},\\
 t_{p,h}-r_0&=\lim b^{-1}\mathbf E\#\{\text{nonzero Smith entries divisible by }p^h\}.
 \end{split}                                                     \tag{1}
$$
In the last line the count includes multiplicities. In particular $t_{p,h}$ decreases weakly to a number $r_{p,\infty}\ge r_0$ and $r_{p,h}$ has the same limit by Cesàro averaging. These limiting readings are defined without first deciding the rational kernel.

Put $r_*=\inf_{p,h}r_{p,h}$. For the ordinary price of [CP111-D](column-degree.md) one has the exact test
$$
 D(T)=
 \begin{cases}
  +\infty & r_0<r_*,\\
  \displaystyle\sum_p\log p\sum_{h\ge1}(t_{p,h}-r_*) & r_0=r_*.
 \end{cases}                                                     \tag{2}
$$
Indeed the finite readings sum by the Chinese remainder theorem and all terms after subtraction are nonnegative. Taking the supremum last gives the series. In particular **any two different values of $r_{p,\infty}$ force infinite price independently of the rational rank**. Even one finite witness $r_{q,k}$ strictly below a certified lower bound for $r_{p,\infty}$ suffices. If all the depth limits agree, their common value must still be attained by the rational kernel, and the remaining nonnegative series must fit the actual allowance. Equivalently, if every rational subsequential limit gives finite price then the rational kernel converges to $r_*$. A fixed positive residue excess can be affordable only if it decays through the layers.

These statements include the projected four-cut presentation of [CP117-P](harmonic-projection.md). Indeed the integral two-row map
$$
                (x,y,z,u')\longmapsto(x-y-z,\ y-u')
$$
on $U,Y,Z,U'$ eliminates the first row using $Y\oplus Z=E$, then eliminates $U'$ in the second. Its remaining map is $P:U\to E/U'$ with the same kernel and cokernel at every precision. The numerical estimates below are for three cuts only.

## 2. A lower bound uniform in depth on the harmonic packet

Take three finite thresholds $a_i$, with $\sum F(a_i)\le1$. For $p=2,3$ the whole [CP118-R](collective-loss.md) lower bound holds with $r_{p,\infty}$ in place of $r_{p,1}$. In particular, at $a_i=a=F^{-1}(1/3)$,
$$
            r_{2,\infty}>0.014,\qquad r_{3,\infty}>3\cdot10^{-21}.            \tag{3}
$$
This strengthens both the order of quantifiers and the constants. Consequently if the rational mass is at most $0.014$, a **single prime** already violates every finite allowance. If the ordinary price is finite the rational mass must be strictly larger than $0.014$. In particular the characteristic-zero conclusion of [CP117-R](harmonic-rank.md) at this point would disprove the ordinary inequality on these integral labels.

**Proof.** The argument actually works at every fixed depth on every infinitesimal normalized array, using lower limits if necessary. Round to one progression as in [CP118-V §3](prime-balance.md). The limit correlation along a further subsequence satisfies
$$
 r\ge\rho_p=\sqrt{2(p-1)/((p+1)\log p)},\qquad d=\sqrt{1-r^2}.
$$
For any fixed $h$ the rounded reading at equal cutoffs $b'>0$ tends to $F(3b')$. Apply CP119-H on a converging phase subsequence, comparing to equal weights on that progression with length rounded to give variance tending to one. Use the unit pivots of [CP114-G §2](flat-triples.md). Restricting the kernel modulo $p^h$ to the retained inputs loses at most $h$ units of length per deleted word, by projecting to the deleted coordinates. Adding inputs cannot shrink the kernel. Thus with $X,Y$ standard normals of correlation $r$,
$$
       \liminf R_{p,h}\ \ge\ F(3b')-\sum_i\Pr(Y\ge b',X<a_i),               \tag{4}
$$
using any limiting correlation on a minimizing subsequence. The right side needs no depth discount. As in CP118-R one gets strict positivity for $p=2,3$ by making $b'$ large since $3\sqrt{1-\rho_p^2}<1$. This bound is uniform over the possible correlations. No uniformity of the stage of convergence in $h$ is required.

For (3) at two choose $b'=0.528$ and $\theta=\arccos r<0.197$. The removed probability per color equals
$$
      \frac1{2\pi}\int_0^\theta
        \exp\left(-\frac{(b')^2}{2}
                  -\frac{(b'\cos t-a)^2}{2\sin^2t}\right)\,dt .
$$
Indeed on $Y\ge b'$ use the independent normal coordinate $Z$ with $X=Y\cos\theta-Z\sin\theta$. For fixed $Y=y$ the boundary $Z=(y\cos t-a)/\sin t$ decreases from infinity with speed $(y-a\cos t)/\sin^2 t$. Integrate the moving boundary density in $y$ using that this speed times the joint density there is its negative $y$ derivative. The integrand increases in this range. At three choose $b'=3.05$, $r'=0.95406$, $d'=0.29961$ and $t=(r'b'-0.43072729930)/d'>0$. The removed probability is at most
$$
              \frac{\phi(b')\phi(t)}{t(b'+r't/d')}.
$$
Condition on $Y\ge b'$ and integrate the density of $Y$ times the upper bound $\phi(z)/z$ for the conditional tail, with $z=t+(Y-b')r'/d'$. Drop the quadratic terms in $Y-b'$ in the exponents. The [rational checks](../../computations/CP-119/check.py) use a right-endpoint sum at two and $F(x)\ge x\phi(x)/(1+x^2)$ at three.

## 3. A strict rational improvement on every integer ratio

Take any integer $q\ge2$ and a packet with just two weights $qs,s$, with positive limiting variance shares, total variance tending to one and $s\to0$. For fixed positive cutoffs $a_1,a_2,a_3$ we prove
$$
             \limsup R_0 < F(a_1+a_2+a_3).                                  \tag{5}
$$
This applies even at ratios where the two-plane construction in [CP115-D §3](strict-tail.md) gives no improvement. It uses **one large plane and $q$ small planes**, over the rationals.

Work in units $s$. Project the small planes to the symmetric power of degree $q$ by the rational permutation average. This splits all three flags simultaneously, because it preserves every weight space in every adapted basis. On the complement take a complete flag from a common word-weight splitting of the first two colors, so their scores cancel. On the symmetric part tensored with the large plane put
$$
   X_j=e_0\otimes u^{q-j}v^j,\quad Y_j=e_1\otimes u^{q-j}v^j,\quad
   H=(e_0+e_1)\otimes(u+v)^q .
$$
Take successive spans in the following order.
$$
           X_0,\ldots,X_{q-1},\quad Y_q,\quad H,\quad
                        Y_{q-1},\ldots,Y_1,\quad X_q .
$$
The coefficient of $Y_0$ in $H$ is one, so this is a basis. The three induced quotient scores, **divided by two**, are as follows.

| Vector | First | Second | Third |
| --- | ---: | ---: | ---: |
| $X_j,\ 0\le j<q$ | $q-j$ | $j-q$ | $j-q$ |
| $Y_q$ | $-q$ | $q$ | $0$ |
| $H$ | $1-q$ | $0$ | $q$ |
| $Y_j,\ q>j\ge1$ | $1-j$ | $j$ | $q-j-1$ |
| $X_q$ | $0$ | $0$ | $q-1$ |

For the first block use opposition of each other color to the first. On $H$ and then $Y_j$, in the first color each new pivot cancels the last available $Y$ coordinate and exposes the preceding one, since consecutive binomial coefficients in $H$ are nonzero. In the second color $H$ has the unavoidable $X_q$ component and the $Y_j$ pivots retain their values. For the third, write a representative as $e_0 f+e_1 g$. A strictly positive score forces $f=g$, and then the half-score is the order of $u+v$ in $g$. Half-score at least zero requires $f-g$ divisible by $(u+v)^q$. At $Y_q$ take $f=v^q-(u+v)^q$, which is in the preceding $X$ span, and strict positivity is impossible. At $Y_j$ one can first subtract any multiple of the already available $H$ without lowering the attainable score. Equality $f=g$ then requires a polynomial divisible by $v^j$ with no $v^q$ term, hence divisible also by $u$. Its maximum order is $q-j-1$, attained with $uv^j(u+v)^{q-j-1}$. The final scores follow by the marginal lists.

Relative to the third marginal, the sum of the three half-scores replaces the two values $q,0$ by $q-1,1$ in the multiset. The saving in the sum of squares of the actual scores is $8(q-1)$. Thus on the **whole** template the ratio of sum variance to single-color variance is
$$
                1-\lambda_q,\qquad
             \lambda_q=\frac{8(q-1)}{2^{q+1}(q^2+q)}>0 .
$$
On the complement the sum is exactly the third score. All scores are centered on the whole template.

Use disjoint templates on a sufficiently small fixed variance fraction $t$ of the packet, possible by the two positive shares. The graded bound [CP115-D (2)](strict-tail.md) and the central limit theorem give Gaussian threshold shifts with marginal variances $t$, sum variance $(1-\lambda_q)t$ and pair-sum variances at most $4t$. For the remaining packet use [CP115-D §5](strict-tail.md). The bound is $F((\sum a_i)/\sqrt{1-\lambda_q t})+o(t)$ as $t\downarrow0$, since crossing any positive pair threshold has exponentially small probability. Its derivative at zero is negative. Fixing a small $t$ proves (5). The same proof works when the two weights are embedded in a larger infinitesimal packet with those two positive variance shares.

## 4. Infinite ordinary cost at a prescribed prime

Choose $q=p^j$, $j\ge1$. On **any** infinitesimal normalized array contained in one progression $s p^{\mathbf Z}$ with two weights of that ratio having positive limiting variance shares, every fixed $R_{p,h}$ tends to $F(\sum_i a_i)$ for positive thresholds, by the flat comparison of §2. By (5) its gap above the rational kernel has a common strictly positive lower bound independent of depth. From (1) the ordinary price is infinite at $p$ alone. The conclusion persists under vanishing squared weight discrepancy by the same word comparison. This gives a counterexample for each prescribed prime, with the packet chosen accordingly.

This is an actual failure of the ordinary inequality. Start with one row per color and use $(1,0,1)^t,(0,1,1)^t$, followed by the last coordinate column if needed. The first charge is zero by opposition. The next is exactly $T$ by the quotient $z-x-y$ as in [CP113-T §2](three-cut-cost.md). Every entropy and scalar transport allowance for this fixed unit-entry list is bounded. In the example of [CP119-Q](two-scale-rank.md) at the balanced point and equal variance shares, $h$ binary layers cost more than $0.0357 h\log 2$ in the normalized limit. All odd-primary costs there vanish.

**Scope.** The harmonic phase distribution is uniform, whereas the progression examples have one phase at the chosen prime. They rule out a comparison on all infinitesimal word models and any proof that uses just the one-dimensional Gaussian law. They do not decide whether the harmonic rational mass reaches its required lower bound, or whether the series in (2) is finite there. Nor does an arbitrary change of integral lattice preserve (1).
