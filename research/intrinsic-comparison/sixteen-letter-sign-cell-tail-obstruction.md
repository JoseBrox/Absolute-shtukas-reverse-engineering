# A tail obstruction to refining the quarter comparison by sign cells

The [conditional quarter comparison](sixteen-letter-quarter-conditional-comparison.md) preserves the actual positive quarter and its whole complement. A finer comparison would distinguish the four original sign cells. The following obstruction concerns trying to obtain that finer result by a reference probability law with conditionally monotone score tails. It uses no assumptions about arithmetic or direct sums beyond the stated rank laws, and it does not exclude an arbitrary signed comparison.

## The required sign-cell laws

Let $a,b$ be independent standard Gaussian site scores and let $S$ denote their ordered signs. Every cell has mass $1/4$. The two original controlled swaps fix the negative half of their own anchor. If each actual swap carries the quarter score and preserves the literal negative anchor and signed spectator cells, and the transported local tuple is independent of the disjoint signed spectator, the conditional law of the quarter score $U$ is the same on $--,-+,+-$. In fact the $a$-rooted product compares $--$ and $-+$, and the $b$-rooted product compares $--$ and $+-$. Mere independence of two separate pair marginals does not give the needed product of the local tuple with the spectator.

Suppose that an auxiliary sum $Y$ has the same joint law with $S$ as the literal sum $a+b$. This is a natural requirement on any attempt to transfer every single upper-cut column by sign cell while preserving the full marginal law of the sum: with a fixed unit column on the cell complement, the image-length inequality gives the corresponding one-sided inequality for the cut inside the cell. Summing over cells, the full marginal equality forces equality on every cell. Assume also the native Gaussian law for $(U,Y)$, with variances $2p,2$, covariance $2p$, and $2/5<p<5/12$. Thus
\[
 U\mid Y=y\ \sim\ N(py,\sigma^2),\qquad \sigma^2=2p(1-p).
\]
No Gaussian law of $U$ with an individual bit is assumed.

**Claim.** In at least one of the two opposite-sign cells, $U$ and $Y$ fail positive quadrant dependence after restricting to $Y>0$. In particular the conditional law of $U$ in the mixed cells cannot be stochastically nondecreasing throughout positive sums. The claim is not a failure of positive quadrant dependence on the entire mixed cell, including its negative sums.

## An explicit test

Set $r_0=\overline\Phi(3/\sigma)$. Write $\alpha=\Pr(U>3\mid S=--)$; by the shared law it is also the tail probability in either mixed cell. The double-negative cell is confined to $Y<0$. The Gaussian tail bound $\overline\Phi(z+w)\le e^{-zw}\overline\Phi(z)$ for $z,w\ge0$ follows by translating the normal integral. It gives
\[
 \alpha\le 4\Pr(U>3,Y\le0)
 \le \frac{4(1-p)}{3\sqrt\pi}r_0.
\]
Indeed the density of $Y$ is bounded by $1/(2\sqrt\pi)$ and the translated normal bound contributes $\exp(-3|y|/[2(1-p)])$ for negative $y$. Both mixed cells have identical $Y$ distributions with positive half mass, by reflection and exchange of the two literal scores. In their union $M$,
\[
 B:=\Pr(U>3\mid M,Y>0)\le 2\alpha<32r_0/35 ,
\]
using $1-p<3/5$ and $\sqrt\pi>7/4$.

Given $Y=y>0$, the literal positive-quarter probability is $q(y)=2\Phi(y/\sqrt2)-1$, and the negative quarter is absent. Thus $q(y)\le y/\sqrt\pi$. Set $d=1/4000000$. The lower Mills bound and $\sigma^2>12/25$ give $r_0>\overline\Phi(5\sqrt3/2)>1/200000$. For the last numerical inequality one may use $z/(1+z^2)>1/5$ at $z=5\sqrt3/2$, $\sqrt{2\pi}<13/5$, and $e^{75/8}<(11/4)^9(5/3)<15000$. Consequently $q(y)<r_0/35$ throughout $0<y\le d$. The unconditioned reference tail given such $y$ is at least $r_0$, so deleting the positive-quarter part of this conditional law gives
\[
 A:=\Pr(U>3\mid M,0<Y\le d)\ \ge\ 34r_0/35 .
\]
In particular $A-B>2r_0/35>1/3500000$. These are finitely many cell and cut masses, so a sequence converging to the stated laws has the same strict inequality eventually.

Within the positive part of $M$, the tail at $U>3$ is therefore larger in the bottom interval $(0,d]$ than in the entire positive part. Its conditional intersection with $Y>d$ is strictly smaller than the product of those two conditional marginal probabilities. Since the two mixed-cell $Y$ distributions are identical, the averaging weights in $A$ and $B$ are the same for the two mixed cells. At least one of them has the same strict failure when considered separately on its positive half.

The construction on the whole quarter complement evades this test because it does not preserve the sum marginal in each sign subcell. A refinement can no longer use stochastic monotonicity on all positive mixed-cell sums to obtain the old arithmetic transfer. It would have to prove a weaker comparison using both signs of the sum together, revise the carried product laws with a quantified loss, or build different comparison maps.

The distinction between the whole mixed cell and its positive half is substantive. For example, take $Y=-1,1,2$ with probabilities $1/2,1/4,1/4$, and a binary $U$ whose positive probabilities at those three values are $0,1,1/2$. This gives positive quadrant dependence on the whole cell, but not after conditioning on $Y>0$. This finite example illustrates the distinction; it is not a Gaussian solution of the sign-cell requirements.
