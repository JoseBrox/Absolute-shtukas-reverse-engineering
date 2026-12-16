# CP118-A. Four refinements to the arithmetic applications in CP-S18

Main/D · A1 / A2 / D5 · [Audit and provenance](../../checkpoints/CP-118-small-primes-and-crossings.md) · [Serious Integers](https://github.com/artuskg/serious-integers-public/tree/409f91fc2a2aef60c1a58abe2122811afc4a897c)

These are consequences of separate arguments. None enters the definition of the common arithmetic objects.

## 1. Keeping the allowed part of each product fibre

Use [CP-S18-SP3–5](serious-sum-product.md), following the Serious Integers trimmed decoder. Put $L=\lfloor5N^{1/b}/8\rfloor\ge1$. Work in any abelian multiplicative group. Suppose a proportion $1-\eta$ of one input is partitioned into $U_j$, let $D$ be the other input, and let $P$ denote the number of ordered pairs in the full rectangle. Choose arbitrary $h_j\ge2$ for individual pieces. Define
$$
     E_*=\left(\sum_j\sqrt{|U_j||D|
                   (|D|\mathcal E^\times_{h_j}(U_j))^{1/h_j}}\right)^2 .
$$
Then the entire trimmed certificate with $V=A$ holds if
$$
          \eta P+\frac{E_*-(1-\eta)P}{2(2L-1)}\le P/8.           \tag{1}
$$
Indeed delete the uncovered pairs. The remaining convolution has squared norm at most $E_*$ by the triangle inequality and SP (2). For an integer fibre size $n$ keep $\min(n,L)$ pairs. The sharp bound
$$
          (n-L)_+\le \frac{n(n-1)}{2(2L-1)}
$$
follows for $n\ge L$ by $(n-2L)(n-2L+1)\ge0$, with equality at $2L-1,2L$. Summing gives (1). The coefficient is optimal using only this pointwise factorial-moment comparison.

In particular under the hypotheses of SP4, $\eta\le1/16$, and with $m$ pieces at the same $h$ it suffices that
$$
          m\le\left(\frac{15}{16}+\frac{2L-1}{8}\right)N^{-3/(2h)} .
$$
This follows from $E_*\le mPN^{3/(2h)}$. It increases the leading coefficient of $N^{1/b-3/(2h)}$ from $5/128$ to $5/32$. The previous stronger obstruction to additive and multiplicative moments in SP4 keeps its original smaller piece count. No small-sumset decomposition is assumed available on arbitrary inputs.

## 2. Enlarging the class-field contribution without new primes

Use [CP-S18-CF §§1, 3, 4](serious-embedded-fields.md) and its Kummer and class-field inputs. Fix all primes of $K$ over $M$ as the set $B$, including the primes of residue characteristic $p$. Replace ordinary unramified elementary extensions by **all** elementary abelian $p$-extensions with this finite ramification support, allowing ramification at infinity. Denote the dimension of their compositum group $P_K$ by $t_B$. This is finite by the valuation, unit and class group argument over $F=K(\mu_p)$ and injectivity under the prime-to-$p$ base change. It is at least the old $t$.

With $m_B=\dim V_B$, the exact count in degree $p^r$ over $K$ for composita with radicals from $V_B$ becomes
$$
 \begin{cases}
 G_p(m_B,r), & \mu_p\subset K,\\
 \displaystyle\sum_{a+b=r}p^a G_p(m_B,a)G_p(t_B,b),&\mu_p\not\subset K .
 \end{cases}                                                     \tag{2}
$$
When the roots of unity are present, $t_B=m_B$ by the local Kummer test away from $B$. Otherwise over $F$ the group of the radical part has nontrivial scalar cyclotomic action, while the group of the new abelian part still has trivial action. A common quotient would carry both actions and be zero. Thus both subspaces are recovered separately, and the argument counting the $p^a$ choices of roots in CF3 applies unchanged. In particular at $r=1$ the gain when $\mu_p\not\subset K$ is $(p^{t_B}-p^t)/(p-1)$ embedded fields without increasing $M$. The old unramified discriminant refinement cannot simply be passed to these ramified directions. Evaluating $t_B$ still requires arithmetic input.

## 3. Simultaneous signed cancellation beyond unit inputs

Assume precisely the EffectiveSubspace input and normalization in [CP-S18-R1](serious-recurrence-and-values.md). Take any nonzero coordinates $x_i$ and a fixed set $S$ of finite places. Let $S'$ add every finite place where the coordinate valuations are not all equal. Put
$$
                 \Delta=\sum_{v\in S'\setminus S}\log Nv .
$$
The conclusion of R1 holds with its separation threshold $H+b_n(A+\Delta)$, even with arbitrary choices of frames on the enlarged list. Divide every coordinate by $x_1$. This leaves the four quantities $h_*,h(x),D_v$ and the vanishing tests unchanged, and makes every coordinate a unit outside $S'$. Now apply R1. In particular a common variable factor of arbitrarily large height and support is free. Only the support of ratios matters.

More generally for a list of $m$ fixed bases of **linear forms** with coefficients in $K$, write $L$ for the archive list height and $R'$ for the number of forms including all coordinate vectors. Let $C'=4^r(r+1)^2(1+L)$, $H'=rC'$, $b'_n=\text{singleBound}(r,\max(R',r+1),d,n)$. Replace $A+\Delta$ by
$$
       1+L+\log|\operatorname{Disc}K|+
               \sum_{v\in S'}\log Nv+2d(r-1)H' .
$$
Use $H'$ and $b'_n$ in the threshold. Maximize $D_v$ over the allowed bases and the coordinate frame. The R1 shortening proof excludes relations of height $\le C'$ because each subsequent frame uses only coordinates and their negative sum and each shortening costs at most $C'$. Thus every nonzero listed form evaluates nontrivially. The final frame product is still $\exp(-rdh(x)-\sum d_vD_v)$ by the product formula for the coordinates. The archive input now has exactly the stated list-height surcharge, giving the same strict conclusion (1) of R1. All choices of frame can be made after observing $x$. This is conditional and supplies no solver for the underlying effective subspace problem.

## 4. Recovering a measure of pole orders

Use [CP-S18-E §3](serious-erh-and-poles.md), in particular the top-field ERH and explicit formula hypotheses, with its $q,h,\epsilon_T,H_T,B_T$ and $C_{g,q,h}$. For any continuous compactly supported real test $w$,
$$
 \lim_T\frac{1}{C_{g,q,h}}\sum_{|hk|\le TH_T}
 w(hk/T)\big(B_T(hk/T)-\epsilon_T\big)_+^q
      =\sum_a w(a)(-n_a)_+^q.                                   \tag{3}
$$
In particular this recovers the locally finite measure even if the global count diverges. To prove it, enlarge a compact interval containing the support by one on each side. The ordinates inside the enlargement form a finite list. Those outside contribute $O_M(T^{-M})$ uniformly on the support for every $M$ by the rapid decay and polynomial count. In the case $q=1$ the clipping eventually absorbs both this tail and the explicit formula error away from the pole terms. For $q>1$ their grid $\ell^q$ norm tends to zero. On each bounded packet $|hk-Ta|\le R$ the test converges uniformly to $w(a)$ and the packets separate for large $T$. The tails after $R$ have uniformly vanishing mass by the periodization argument of E, proving (3) first for nonnegative tests, then by subtraction. This needs no uniform lower bound on spacing.

The same argument applied to $-B_T$ gives the corresponding positive-order measure. The grid for $q=1$ thus recovers the two signs separately. This does not resolve holomorphy, since excluding the pole measure requires a new arithmetic upper estimate on the centered statistic.
