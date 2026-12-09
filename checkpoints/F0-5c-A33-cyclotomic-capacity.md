# Unrestricted-prime criteria for the deep cyclotomic mean

Use CB62's actual unsmoothed orders, CB66/A158's depth split, CB71's finite orders, and AP101/AP105's layer counts and exact generalized Bernoulli anchors. Fix a common band $W=[L,2L]\cap2\mathbb Z$ of $n>0$ allowed positive weights, an odd-prime cutoff $B\ge 1$, and integers $1\le q<T$. In the master plan $q=\max(1,\lfloor\sqrt L\rfloor)$ and $T=\lceil AL\rceil$. Write $H$ for an upper bound on $h=\log c$. Inputs may vary with $H$ but are fixed **before taking the maximum over fibers**. All primes below are odd and larger than $B$, unless a different range is specified. We allow infinite orders.

## Exact criterion on one integer

At each prime define
\[
 P_p(r)=n^{-1}\#\{k\in W:j^0_{p,k}\ge r\},\qquad
 F_p(d)={\bf1}_{d\ge T}\sum_{q<r\le d}P_p(r).
\]
This is the actual mean of $(\min(j^0_{p,k},d)-q)_+$ at deep primes. Let $M(H)$ be the maximum, over primitive positive triples $a+b=c\le e^H$, of the corresponding mean $\sum_{p\mid abc} F_p(v_p(abc))\log p$. The odd-prime depth equality used here follows also from $j(E)=2^8(a^2+ab+b^2)^3/(abc)^2$. The quadratic factor is a unit if $p\mid abc$, so $v_p(j(E))=-2v_p(abc)$. In the active cusp $q_E=t^2$ and $v_p(q_E)=-v_p(j(E))$, as in CB47. Thus $d'_p=v_p(abc)$, irrespective of the one of the three active channels occupied by $p$. No dyadic correction enters.

For $m\ge1$ put $S(m)=\sum_{p\mid m} F_p(v_p(m))\log p$. Then
\[
 \max_{m\le e^H}S(m)\le M(H)\le 3\max_{m\le e^H} S(m).
\]
Indeed $a,b,c$ are pairwise coprime and the exact sum is $S(a)+S(b)+S(c)$. Conversely $c=m\ge2$ permits the primitive split $(1,m-1)$, yielding at least $S(m)$. An optimizer with $m=1$ has value zero.

Set $D_p=\lfloor H/\log p\rfloor$. For a fixed $0<\delta<1$, let $d_{p,\delta}$ be the largest integer $T\le d\le D_p$ with $F_p(d)\ge\delta d$, or zero if none exists. Define the finite real number $C_\delta(H)=\sum_p d_{p,\delta}\log p$. Then
\[
 \delta\min(C_\delta(H),H/2)\le M(H)\le 3\delta H+C_\delta(H).
\]
For the upper bound, charge primes with $F_p(d)<\delta d$ to $\delta\log(abc)$. The rest have $d\le d_{p,\delta}$ and occur once in the entire fiber. For the lower bound take the prime powers $p^{d_{p,\delta}}$ with positive depth. Each costs at most $H$ in log height and returns at least $\delta$ times its cost. If the total cost is at most $H$, take all of them. Otherwise take a single item of cost at least $H/2$ if one exists, or add smaller items until their sum first reaches $H/2$. In each case the chosen product is at most $e^H$. Consequently
\[
 M(H)=o(H)\quad\Longleftrightarrow\quad C_\delta(H)=o(H)\quad\text{for every fixed }\delta\in(0,1).
\]
The sum uses no fiber data. It distinguishes a few primes carrying long higher-order strings from many moderate strings whose depths can jointly fill a single integer of the allowed size. For prescribed $H$ all tests use finite precision at most $D_p$.

There is a version requiring just one order quantile per prime at each tolerance. Let $Q_{p,\eta}$ be the largest $0\le r\le D_p$ with $P_p(r)\ge\eta$, using $P_p(0)=1$. Set $e_{p,\eta}=\min(D_p,\lfloor Q_{p,\eta}/\eta\rfloor)$, reset it to zero if it is $<T$, and write $K_\eta(H)=\sum_p e_{p,\eta}\log p$. Whenever $q/T\to0$,
\[
 M(H)=o(H)\quad\Longleftrightarrow\quad K_\eta(H)=o(H)\quad\text{for every fixed }0<\eta<1.
\]
In fact if $F_p(d)\ge\delta d$, since the average of $\min(j^0,d)/d$ is at most $\delta/2+P_p(\lceil\delta d/2\rceil)$, we get $e_{p,\delta/2}\ge d$. Conversely if $d=e_{p,\eta}\ge T$, at least an $\eta$-fraction of weights have $j^0\ge\eta d$; hence $F_p(d)/d\ge\eta(\eta-q/T)\ge\eta^2/2$ for all large $H$. These two inequalities give the equivalence. There is no hypothesis on singular Bernoulli branches or an independence assumption across primes.

## The one-layer majorant requires a worst-prime bound

For the larger CB66/A158 majorant replace $F_p(d)$ by $\mathbf1_{d\ge T}(d-q)P_p(q+1)$. Write $M_1(H)$ for its maximum, and $P_* = \max_{B<p\le e^{H/T}} P_p(q+1)$ with the empty maximum zero. Then
\[
 (1-(q+1)/T)H P_*\le M_1(H)\le3H P_*.
\]
For the lower bound take a maximizing prime $p$, $D=\lfloor H/\log p\rfloor\ge T$ and $c=p^D$. The integers $(c-1)/2,(c+1)/2$ are coprime, balanced summands. The contribution at $p$ alone is $(D-q)(\log p)P_*\ge [H-(q+1)\log p]P_*$. For $q+1<T$ a slightly stronger factor $1-(q+1)/(T+1)$ follows directly from $(D-q)/(H/\log p)\ge (T-q)/(T+1)$. The upper bound follows from $\log(abc)\le3H$. In particular as $q/T\to0$, a uniform $o(H)$ estimate for this majorant is equivalent to $P_*=o(1)$ on the height box. Ordinary low density of exceptional primes cannot replace this worst-prime test. The sharp higher-layer mean has the weaker capacity criterion above. The comparison concerns this specified common band and the nonnegative statistics. If the band is selected from several windows after examining the fiber, failure at a single window does not show failure at every eligible window. These results do not lower-bound the geometric inverse cost, for which CB66 gives an upper estimate.

## Actual balanced fibers realizing prescribed deep support

Fix any $c$ and choose $a\in[c/3,2c/3]$ with $(a,c)=1$, $b=c-a$. As $c\to\infty$, the proportion for which an additional odd prime $p>B$ outside the support of $c$ has $p^T\mid ab$ is at most
\[
 2\sum_{p>B}p^{-T}+O(c^{1/T}2^{\omega(c)}/\varphi(c))
\]
for $T\ge2$, with absolute constants. There are $\varphi(c)/3+O(2^{\omega(c)})$ admissible $a$ by Möbius inversion on divisor classes. For $p\nmid c$, the same argument counts $p^T\mid a$ in this interval as $\varphi(c)/(3p^T)+O(2^{\omega(c)})$; the reflected interval gives the identical bound for $b$. Only $p\le c^{1/T}$ can occur. Divide the union bound by the number of admissible $a$; the denominator adjustment in the main term is absorbed in the error. Uniformly $2^{\omega(c)}=c^{o(1)}$ by $\omega(c)!\le c$, and $\varphi(c)\ge c/2^{\omega(c)}$. For $T\to\infty$ the error is $c^{-1+o(1)}$. Thus for any prescribed denominator factorization and growing threshold, a proportion tending to one of balanced primitive splits give *exactly* its own large-prime/deep profile. This realizes multiple primes simultaneously, and the same split suffices for several cutoffs if the least depth threshold tends to infinity. A power of two can fill an unused logarithmic budget to within $\log 2$ while leaving the odd profile of the denominator unchanged.

Across all primitive positive triples with $c\le X$, the fraction with any odd $p>B$ at depth $T$ or more is $O(\sum_{p>B}p^{-T})$. In each coordinate there are at most $X/p^T$ possible multiples and at most $X$ triples per value. There are $\gg X^2$ primitive triples: among $1\le a,b\le\lfloor X/2\rfloor$ the complement of coprimality has proportion at most $\sum_{m\ge2}m^{-2}<1$. For integer $B\ge2$, $\sum_{p>B}p^{-T}\le B^{1-T}/(T-1)$. Off this exceptional set the unrestricted-prime deep remainder vanishes **for all weights at once**. For the usual $B=\lfloor L/\log^2 L\rfloor$ and $T\ge AL$ this fraction is at most $\exp(-(1-o(1))AL\log L)$ as $L\to\infty$. This counts triples by ordinary height and gives no density estimate conditioned on an unusually small radical.

## One denominator controls every original weight and candidate window simultaneously

The factor-three comparison for a scalar maximum takes separate coordinate maxima and cannot directly exchange a minimum over eligible windows with a maximum over fibers. The following construction preserves the whole array up to explicit errors and a constant change of the depth thresholds.

For **one** original primitive triple of height $h$, set $d_p=v_p(abc)$, $e_p=\lfloor d_p/3\rfloor$ at every odd prime, and $m=\prod_{p\text{ odd}}p^{e_p}$. Since $\log m\le\log(abc)/3\le h$, some $c^*=2^u m$ satisfies $h-\log2<\log c^*\le h$. This one denominator works for all weights, cutoffs and windows. It admits balanced primitive splits for all sufficiently large $c^*$ by the preceding count; that argument can also suppress extraneous odd deep primes simultaneously. The inequalities below already hold using the denominator alone.

For any weight $k$ write $E_k(d;q)=(\min(j^0_{p,k},d)-q)_+$ at the prime in the summation. Then for $T\ge3$,
\[
 \sum_{p>B,\ d_p\ge T}E_k(d_p;q)\log p
 \le 3\sum_{p>B,\ e_p\ge\lfloor T/3\rfloor} E_k(e_p;q)\log p
       +\frac{3(2q+2)h}{T}.
\]
Indeed $d_p\le3e_p+2$, hence $\min(j,d_p)\le3\min(j,e_p)+2$ even for $j=\infty$. Subtract the same $q$ and take positive parts. Each original deep prime costs at most $2q+2$ additional units of depth, and their sum of logarithms is at most $3h/T$. The identical inequality holds for the one-layer expression replacing $E_k(d;q)$ by $(d-q)_+\mathbf1_{j^0_{p,k}>q}$. The error is uniform in $k$, including after selection of weights. For $T\ge AL$ and $q\asymp\sqrt L$ it is $O(h/(A\sqrt L))$.

The original odd-prime middle-window mass on $L/2<d_p<T$ is at most
\[
 3\sum_{u_L\le e_p\le v_T} e_p\log p+12h/L,\qquad
 u_L=\left\lfloor\frac{\lfloor L/2\rfloor+1}{3}\right\rfloor,\quad
 v_T=\left\lfloor\frac{T-1}{3}\right\rfloor.
\]
Every original middle prime lands in this rounded interval, and the sum of its logarithms is at most $6h/L$. The original dyadic middle mass, if needed, is at most $T\log 2$ by the definition of the window; its intrinsic tail is zero. For CB58's $L_j$ spaced by $2(A+1)$, $T_j=\lceil AL_j\rceil$, these compressed middle intervals are pairwise disjoint once the least $L_j$ is sufficiently large, by the gap of size $L_j$ before division by three. For several such windows, take a balanced primitive split of $c^*$ avoiding odd primes of depth $\ge\min_j u_{L_j}$ in its summands; such splits have relative density tending to one by the preceding result with $B=1$. Then all compressed odd middle and deep sums are exactly those of this single denominator. The two rounded compressed intervals for middle and deep may meet in one endpoint, and the proof permits both charges there.

Thus any result selecting a window on **every one-denominator factorization** with small middle sum in the displayed rounded interval and small deep tail above $\lfloor T_j/3\rfloor$ transfers to all original triples on the same weights. The parameters $L_j,T_j$ in this transfer are those requested at the original height, retained when evaluating the denominator of height within $\log2$. A result for thresholds chosen by a discontinuous function of the new height alone would need to check this detail. This is a sufficient reduction for adaptive selection, with a precise change of thresholds; the fixed-window equivalence above has no such change. No smallness assertion for the compressed high-order tail is assumed or proved here.

## Full truncated mean on the published two-billion range

For a nontrivial even branch let $a_b=v_p B_{1,\omega^{-b-1}}$. If $a_b=1$, write the bounded integral Iwasawa series at the anchor as $F(T)=p u+vT+T^2 R(T)$, $u\in\mathbb Z_p^\times$, $T=(1+p)^{-k-1}-1$. At $T=pz$, the integral series $F(pz)/p$ reduces to $u+vz\bmod p$. If $p\mid v$ there are no weights of order $>1$. Otherwise for every $r\ge2$ the values $j^0_{p,k}\ge r$ on that branch form precisely one progression modulo $(p-1)p^{r-1}$. Indeed the difference quotient of $F(pz)/p$ at any two distinct $z\in\mathbb Z_p$ is $v$ modulo $p$, and the simple zero modulo $p$ lifts uniquely at every level. The map $k\mapsto ((1+p)^{-k-1}-1)/p$ preserves the $p$-adic distance on $\mathbb Z_p$ by lifting the exponent, and permutes every residue quotient. Restriction to one tame class retains this property after parametrizing with unit step $p-1$. Level one occupies the whole irregular branch, and regular and trivial branches have order zero.

For each prime with $v_p(h^-(\mathbb Q(\zeta_p)))=i(p)$, where $i(p)$ counts ordinary irregular pairs, every irregular anchor has valuation exactly one. This follows by AP105/CB67's sum of the $a_b$ and CB62's mod-$p$ criterion: a branch is irregular precisely when $a_b>0$. Hence for any cap $d\ge0$,
\[
 \sum_{k\in W}\min(j^0_{p,k},d)
 \le i(p)\left(d+\frac{Lp}{(p-1)^2}\right).
\]
At level $r\ge1$ each irregular branch contributes at most $1+L/((p-1)p^{r-1})$. Summing gives the displayed formula even at a zero specialization. More generally on any chosen finite set $\mathcal P$ of primes satisfying the same class-number equality, the full mean is at most
\[
 \frac1n\sum_{p\in\mathcal P}i(p)d'_p\log p+
 \frac Ln\sum_{p\in\mathcal P}\frac{i(p)p\log p}{(p-1)^2}.
\]
Hart, Harvey and Ong computed $i(p)\le9$ for every $p<P=2^{31}$, verified Vandiver, and state that the $p$-primary part of the class group of $\mathbb Q(\zeta_p)$ is $(\mathbb Z/p)^{i(p)}$ at this first layer. Together these give the required relative class-number equality on the entire range, including the five exceptions to their primary half-sum test. It follows for **all** odd active primes below $P$ that the mean of the full truncated intrinsic mass is at most
\[
 \frac{27h}{n}+\frac{81}{2}\frac L n\log P.
\]
For the numerical constant use $p^2/(p-1)^2\le9/4$, $i(p)\le9$, and $\sum_{p\le P}\log(p)/p\le 2\log P$ from $\sum_{p\le P}\lfloor P/p\rfloor\log p\le\log(P!)$. The density bound for a layer $q+1$ is also $n^{-1}i(p)(1+\lfloor L/((p-1)p^q)\rfloor)$. CB62 already applied the reported bound on ordinary irregularity in this range. Here the additional class-group information gives geometric thinning at every higher layer and a bound for the full mass including small $p$. The extensive published computation was not repeated. The finite interval cannot establish the unrestricted capacity bound.

Sources: [CB47, odd active Tate parameters](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6dc5482bccb8d4d33c7baf922f5de291d8227606/research/grh-comparison/28-cyclotomic-inverse-mass.md), [CB62, actual intrinsic orders](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6dc5482bccb8d4d33c7baf922f5de291d8227606/research/grh-comparison/37-cyclotomic-uniformizer-irregularity.md), [CB67, class-number identity](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6dc5482bccb8d4d33c7baf922f5de291d8227606/research/grh-comparison/41-class-number-anchor-cutoffs.md), [CB71, exact capped computation](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6dc5482bccb8d4d33c7baf922f5de291d8227606/research/grh-comparison/46-cyclotomic-finite-twist.md), [Hart–Harvey–Ong, §1, Table 2 and §7](https://doi.org/10.1090/mcom/3211).

Verification: `python3 computations/A33/check_prime_depth_capacity.py` uses integer products for logarithmic comparisons. It checked the two-sided one-integer and capacity bounds in 324 cases with independently enumerated additive orders and actual primitive triples, 816 complete finite anchor-one lifting tests, the factorization and odd-place unit identities on 64,817 balanced primitive fibers, and 37,575 pointwise weight/window comparisons on the simultaneously compressed profiles. The randomized order arrays and polynomial models test the inequalities and lifting argument, and are not evaluations of the actual cyclotomic measure. The unrestricted arithmetic quantile estimate remains open.
