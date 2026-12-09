# AP122. Cyclotomic tails on the positive-deficit logistic benchmark

The original CB55 modulus, real proximity, height bound and $4\sqrt e$ deficit constant can be retained while ensuring that no sparse set of smooth primes carries a significant fraction of the contact mass. The set may be chosen after the triple and the weight band are known. A separate exact identity bounds all the nonprescribed difference-channel depths by the excess of the actual deficit over its construction certificate. These assertions concern actual positive-deficit triples; generic-height density results do not imply them.

## What the actual deficit pays on every original witness

Use the CB55 construction with fixed $2\in S_0$, $t=\sqrt e$, $0<\lambda<t$, and fixed positive proportions $\alpha_p$ summing to one on $S_0$. Write $H$ for the auxiliary upper height, $h=\log c$, $S=\{p\le t\sqrt H:p\notin S_0\}$, $r=|S|$, $A=\prod_{p\in S}p$. The smooth channels are $a,c$; $b=c-a$ is the original difference. The source's exact modulus is $Q=\prod_{p\in S_0}p^{k_p}$, with $k_p>0$ for sufficiently large $H$. Thus $Q\mid b$, $\operatorname{rad}(ac)\mid A$, and $b/c\le e^{-\lambda\sqrt H}$. Put

$$
 \delta=h-\log\operatorname{rad}(abc),\qquad
 \delta_0=\lambda\sqrt H+\log Q-\log A-\log\operatorname{rad}(Q).
$$

On every such witness the exact excess is

$$
 \delta-\delta_0=
 [\log(c/b)-\lambda\sqrt H]+\log\frac{A}{\operatorname{rad}(ac)}
 +\sum_{p\in S_0}(v_p(b)-k_p)\log p
 +\sum_{p\mid b,\ p\notin S_0}(v_p(b)-1)\log p.                 \tag{1}
$$

Each term is nonnegative. Expand $\log b-\log\operatorname{rad}(b)$ by unique factorization, use $\operatorname{rad}(Q)=\prod_{p\in S_0}p$, and use primitivity to split the radical. At every odd prime of $abc$, $d'_p=v_p(abc)$. For every $q\ge1$, every weight, and any large-prime/depth cutoffs, the entire AP101 higher-layer contribution of the difference channel outside $S_0$ is bounded by the last sum in (1), even at a zero specialization. In particular every prime above $t\sqrt H$ outside $S_0$ is covered. The same contribution is at most $\log(b/Q)$. On any sequence with $\delta-\delta_0=o(h)$ it is $o(h)$ uniformly in the weight. On a sequence of positive-deficit witnesses attaining $\delta_0+o(\sqrt H/\log H)$, the bound holds on that smaller scale as well. Neither hypothesis on the actual deficit is automatic.

## Selecting spread smooth-channel exponents at the exact original modulus

For all sufficiently large $H$, an original near-collision with all the stated CB55 arithmetic specifications can be chosen to satisfy, simultaneously for every $J\subseteq S$,

$$
 \sum_{p\in J} v_p(ac)\log p \ \le C h\min\left(1,\sqrt{|J|/s}\right),
 \qquad
 s=\left\lfloor\frac{r^{3/4}}{(\log H)^3}\right\rfloor.        \tag{2}
$$

Here and below constants may depend on the fixed construction parameters. As $r\asymp\sqrt H/\log H$, $s=H^{3/8-o(1)}$. Any $O(K_*)$ primes have negligible smooth-channel mass, since the *actual* weight cutoff $K_*\ll H^{1/5}$. This conclusion applies even to different post-selected prime sets at different weights. Assertion (2) is existential for each $H$; (1) holds for every original witness. There is no assumption that $h$ is comparable to $H$.

**A finite matrix lemma.** For $1\le s\le r/2$ there is an $M\times r$ matrix $D$ with entries in $\{-1,1\}$ and $M\le C s\log(er/s)$ such that

$$
 D x=0\quad\Longrightarrow\quad
       \|x\|_2\le C\|x\|_1/\sqrt{s},\qquad x\in\mathbb R^r.    \tag{3}
$$

Here are details of the usual random-sign argument. For independent symmetric signs and any fixed unit vector on a support of size at most $s$, a row product $Z=\sum_j\epsilon_jx_j$ has $\mathbb EZ^2=1,\ \mathbb EZ^4\le3$, and $\mathbb E e^{vZ}\le e^{v^2/2}$ since $\cosh u\le e^{u^2/2}$. Thus $\Pr(Z^2\ge1/2)\ge1/12$ by Cauchy–Schwarz (Paley–Zygmund), while $\mathbb E e^{Z^2/4}\le\sqrt2$ by integrating the last moment-generating estimate against a standard real Gaussian. Independence gives $\sum_{i=1}^M Z_i^2\in[M/48,8M]$ except with probability $O(e^{-cM})$: use the elementary Bernoulli lower-tail bound for at least $M/24$ successes, and exponential Markov for the upper tail. A $1/100$-net of each $s$-dimensional unit sphere has cardinality at most $201^s$ by disjoint balls. Union bounding over at most $(er/s)^s$ supports yields such bounds on every net if $M$ is a sufficiently large constant times $s\log(er/s)$. Approximation first bounds the restricted operator norm of $D/\sqrt M$ by $\sqrt8/(1-1/100)<3$. Its restricted lower norm is then at least $1/\sqrt{48}-3/100>1/10$. For arbitrary $x$ in the kernel, sort coordinates by decreasing absolute value into successive blocks $J_0,J_1,\ldots$ of size $s$, allowing a shorter last block. Then
$\sum_{i\ge1}\|x_{J_i}\|_2\le\|x\|_1/\sqrt s$. Apply both restricted bounds to $D x_{J_0}=-\sum_{i\ge1}D x_{J_i}$ and add the remaining block norms. This proves (3).

**Imposing the equations at negligible determinant cost.** For $p\in S$ let $w_p=\lceil\log p\rceil$; for $H>1$ let $M_0=\lceil6H\rceil+1$. On the original exponent lattice of the map $m\mapsto\prod_{p\in S}p^{m_p}\pmod Q$, impose

$$
 D\,(w_pm_p)_{p\in S}=0\pmod{M_0}.
$$

The extra index is at most $M_0^M$, with no independence assumption on these congruences. For a difference vector of original length at most $2H$, $\sum |m_p|\log p\le2H$ and $w_p\le(1+1/\log2)\log p$. Every row has absolute value $<M_0$ and so vanishes over the integers. With $a,c$ the two coprime monomials of this vector,
$\sum |m_p|\log p=\log a+\log c\le2h$. Applying (3) and Cauchy–Schwarz to $x_p=w_pm_p$ proves (2). In particular $\|(|m_p|\log p)_p\|_2\le C h/\sqrt s$.

**Keeping the exact $Q$.** Let $B,\ n=r+1,\ \tau=n^{-1/4},\ \eta=e^{-\lambda\sqrt H}$ be the original logistic body and parameters. Its energy bound states that the mean pairwise $\ell_1$ distance for any probability law on a translate of $B$ is at most $2H(1-\tau)$. In the lattice argument use the body $B'=\gamma B,\ \gamma=1+\tau/2$. The mean is at most $2H(1-\tau/2)$ there. Thus more than $2/\tau$ distinct points in one translate force a pair at distance at most $2H$: otherwise their mean distance would exceed $2H(1-1/N)$ for $N>2/\tau$.

The centered slab $|z_n|\le\eta/2$ in $B'$ has volume at least $\eta\,\gamma^{r-1}\operatorname{vol}(B)/(6H)$, by the source's even nonincreasing section-area argument, now with full width $6\gamma H$. The original choice of $Q$ gives
$$
 Q\sqrt n\prod_{p\in S}\log p
 \le \frac{\tau\eta\,\operatorname{vol}(B)}{12H}.
$$
The new lattice determinant is at most the left side multiplied by $M_0^M$. Since $M\log M_0=O(s\log(er/s)\log H)=o(\tau r)$, for large $H$ we have $M_0^M<\gamma^{r-1}$. The new determinant is strictly less than $(\tau/2)$ times the slab volume. Fundamental-domain averaging produces the required two points: their nonzero difference has length at most $2H$, last coordinate of magnitude at most $\eta$, and satisfies the original congruence and all the added ones. This proves existence with the exact source $Q$ and the original height and real bounds. The enlarged body is used only to find witnesses for the stated arithmetic conditions. CB55's transfer gives the same $\delta\ge(4\sqrt e-o(1))\sqrt H/\log H$, finite prescribed lower bounds and archimedean cusp. No original witness was assumed to satisfy the extra equations.

A second choice increases $s$ to $\lfloor r/(\log H(\log\log H)^2)\rfloor=H^{1/2-o(1)}$ when the original prescribed exponents may be decreased by lower-order terms. Here $M\log M_0=o(r)$. In the source expression for $k_p$, replace $L_H=\log(T\eta/(12H))$ by $L_H-M\log M_0$ before taking the weighted floors. The new exponents remain positive, their logarithmic sum changes by at most $M\log M_0+O_{S_0}(1)=o(r)$, and their congruence determinant times $M_0^M$ satisfies the original bound with $B$. Both the leading individual contact guarantees and $4\sqrt e$ are unchanged; in this version the integer modulus can differ. The exact-modulus version above already suffices to control $O(K_*)$ exceptional primes.

## Consequence for the unresolved prime-weight incidence

For a selected witness from (2) take any common allowed band $W$, any depth threshold $T_d$, layer $q\ge1$, and cutoff $B_0>\max S_0$. Write $n_W=|W|$, $P_p=n_W^{-1}\#\{k\in W:j^0_{p,k}>q\}$, where infinite orders are included. Define
$\mathcal S_*=\{p\in S:p>B_0,\ v_p(ac)\ge T_d\}$.
The AP101 exact higher-layer mean satisfies, simultaneously in those choices,

$$
 T_q(W)\le
 \min\!\left(\delta-\delta_0,\ \log(b/Q)\right)
 + C h\min\!\left(1,\frac{\sqrt{\sum_{p\in\mathcal S_*}P_p^2}}{\sqrt s}\right).      \tag{4}
$$

For the first term use (1). For the smooth channels the exact truncated excess at each prime has mean at most $v_p(ac)P_p$. Apply Cauchy–Schwarz and the $\ell_2$ estimate following (3), or the total log mass bound $2h$. One may replace the second term by $2\theta h+C h\sqrt{\#\{p\in\mathcal S_*:P_p>\theta\}/s}$ for any $\theta>0$. In particular, if $T_q(W)\ge\epsilon h$ while the first term is at most $\epsilon h/2$, taking $\theta=\epsilon/8$ forces at least $c\epsilon^2s$ distinct actual smooth deep primes, each carrying more than an $\epsilon/8$ fraction of high-order weights on the same band. A one-prime obstruction of the type constructible on unrestricted triples cannot account for this case on these positive-deficit witnesses. This is a necessary arithmetic consequence of a large upper-bound statistic. It gives no lower bound for the actual mixed inverse cost. We have no unconditional estimate of the full incidence sum in (4), or of the unrestricted difference cofactor on every positive-deficit realization.

**Sources and scope.** The source's near-collision theorem, exact definition of $Q$, energy and slab estimates and two-point transfer were checked at the pinned [LogisticBounds.tex](https://github.com/ascendnoosphere/Stuff/blob/151aff3fdd08c14548ee192e51bea9e29ed6d2bb/Dec04/LogisticBounds.tex). The project application and depth normalization use [CB55–56](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6dc5482bccb8d4d33c7baf922f5de291d8227606/research/grh-comparison/32-logistic-exterior-benchmarks.md) and [AP101](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bc9ac8605ebba27c851a911944584b6e4ae51ebf/research/additive-period-geometry/56-filtered-endpoints-intrinsic-tail-dual-defect.md). A33 supplies unrestricted height-box capacity criteria, generic balanced splittings and a finite-range class-group estimate; E14/RA102 isolates generic imposed-depth populations. Neither density argument is invoked on the exceptional logistic set. The dimension bounds here are mathematical existence proofs. No cryptographic or constructive algorithm for finding near-optimal logistic witnesses at large $H$ is claimed.

The companion standard-library check `check_c26_logistic.py` executed 1,861 exact rational versions of (1) on coprime smooth pairs, 2,841 worst-order tail caps, and 12,425 bounded integer congruence-to-row checks including two nonzero weighted kernel vectors. The latter use a small Hadamard matrix. They do not sample the asymptotic logistic construction or verify cyclotomic specializations.
