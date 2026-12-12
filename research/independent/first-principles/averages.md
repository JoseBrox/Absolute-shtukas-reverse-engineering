# Averaged rational abc certificates from the cyclic dual lattice

**FP11 · Astra**

The dual-lattice estimate in FP5 implies the rational abc target whenever a particular certificate holds for an individual triple. This article bounds the number of triples for which the certificate fails. A rank chosen with the height gives a subexponential moment bound. At fixed rank, taking the smaller of the dual minima from two signed orientations gives a polylogarithmic moment bound.

## Target and counting convention

For $n\in\mathbb N$, put

$$
d=\frac{n+1}{n+2},\qquad \eta=\frac1{2(n+2)},\qquad K=T_3(12n+90),\qquad
T_0(u)=u,\quad T_{j+1}(u)=2^{T_j(u)}.
$$

For positive coprime $a,b$ with $c=a+b$, write $R=\operatorname{rad}(abc)$, where $\operatorname{rad}(m)=\prod_{p\mid m}p$ for nonzero integers $m$. The rational target is $R\ge K^{-d}c^d$, equivalently $c\le K R^{1+1/(n+1)}$. This is the proposition recorded in `AbcInequalityRationals.lean` lines 15–18, 28–30, and 40. Levent Alpöge’s 41-file Lean statement archive has SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`. The rational statement ends with a proof placeholder and was inspected without Lean kernel verification. The bundle gives no definition of an absolute shtuka. [Original statement bundle](https://alpo.ge/statements_only.tar.gz)

For a real $X\ge2$, write $\mathcal T(X)$ for the primitive triples $a+b=c\le X$ with $1\le a\le b$. Every primitive decomposition occurs once in this convention, up to exchanging $a,b$.

## A pairing inequality

For any nonnegative weights $w(m)$ on the positive integers up to $X$, Hölder’s inequality gives

$$
\sum_{(a,b,c)\in\mathcal T(X)}(w(a)w(b)w(c))^{2/3}
\le \left(\sum_{m\le X} w(m)\right)^2.
$$

Indeed the summand is the product of $(w(a)w(b))^{1/3}$, $(w(a)w(c))^{1/3}$, and $(w(b)w(c))^{1/3}$. Each pair determines the third entry, so the sum of the product of two weights over the triples is at most the square of the sum of the weights. Applying Hölder to these three pair sums proves the inequality.

## Rank chosen with the height

Let $\lambda_N(a,b)$ denote the FP5 dual minimum, with odd $N$ divisible by three. Its estimates for positive $a,b$ give

$$
\frac{c^{1-2/N}}{3R}\le\lambda_N(a,b)\le\frac cR.
$$

Choose the least odd multiple of three with $N\ge2\log X$. For all $c\le X$, we have $c^{1-2/N}\ge c/\mathrm e$. Thus the certificate

$$
\lambda_N(a,b)\le \frac{K^d}{3\mathrm e}\,c^{1-d}
$$

implies $R\ge K^{-d}c^d$ by the lower estimate. Here $\mathrm e$ is the base of natural logarithms. [FP5 and its dual bounds](cyclic.md)

To bound the exceptional set, put $S(X)=\sum_{m\le X}1/\operatorname{rad}(m)$. For any $\sigma>0$, expanding the nonnegative Euler product gives

$$
S(X)\le X^\sigma\sum_{m\ge1}\frac{m^{-\sigma}}{\operatorname{rad}(m)}
=X^\sigma\prod_p\left(1+\frac1{p(p^\sigma-1)}\right)
\le X^\sigma\exp\left(\frac1\sigma\sum_p\frac1{p\log p}\right).
$$

The last step uses $\log(1+t)\le t$ and $p^\sigma-1\ge\sigma\log p$. The prime sum is bounded by an elementary integral,

$$
\sum_p\frac1{p\log p}=\int_1^\infty\sum_p p^{-s}\,ds\le\int_1^\infty\log\zeta(s)\,ds<3.
$$

The interchange holds by monotone convergence, and the inequality follows by expanding the logarithm of the Euler product for $s>1$. For $1<s\le2$, the integral test gives $\zeta(s)\le 1+1/(s-1)$, whose logarithm integrates to $2\log2$ on this interval. For $s\ge2$, use $\log\zeta(s)\le\zeta(s)-1\le2^{-(s-2)}(\zeta(2)-1)$, which integrates to $(\zeta(2)-1)/\log2$. This sum is less than three since $1/2<\log2<3/4$ and $\zeta(2)-1\le 1/4+\int_2^\infty t^{-2}dt=3/4$. The bounds on $\log2$ follow by comparing the integral of $1/t$ on $[1,2]$ with its minimum and with the secant line of the convex integrand.

Taking $\sigma=\sqrt{3/\log X}$ yields $S(X)\le \exp(2\sqrt{3\log X})$. Since $a,b,c$ are pairwise coprime, $R=\operatorname{rad}(a)\operatorname{rad}(b)\operatorname{rad}(c)$. The pairing inequality therefore gives

$$
\sum_{\mathcal T(X)}\left(\frac{\lambda_N(a,b)}c\right)^{2/3}
\le S(X)^2\le\exp(4\sqrt{3\log X}).
$$

If the certificate fails, its summand is greater than $(K^d/(3\mathrm e))^{2/3}X^{-2d/3}$, since $c\le X$. Consequently the number of failing triples is at most

$$
\left(\frac{3\mathrm e}{K^d}\right)^{2/3}X^{2d/3}\exp(4\sqrt{3\log X}).
$$

Each value of $c$ with at least one failing primitive decomposition accounts for at least one failing triple. Thus the same bound applies to the number of $c\le X$ for which the certificate does not cover every primitive decomposition. The count also holds if the least odd multiple of three is chosen separately for each $c$ with $N\ge2\log c$, since the moment upper bound is uniform in $N$ and the certificate uses only the pointwise lower bound $c/(3\mathrm e R)$.

## Fixed rank and two signed orientations

Fix odd $N\ge3$ divisible by three, and set $k=N-2$. The rational factor is $Q(T)=(1+T^N)/(1-T+T^2)$. In a signed orientation use integers $u,v$ with $uv\ne0$, $\gcd(u,v)=1$, and $w=u+v>0$. Work in $\mathbb Q[\xi]/(\xi^N-v/u)$. Put

$$
D_j=\prod_p p^{\lfloor jv_p(v/u)/N\rfloor},\qquad e_j=\xi^j/D_j,\qquad
r=|v/u|^{1/N}.
$$

Here $v_p$ denotes the rational prime valuation, which ignores the sign. The carry calculation makes the span of $e_0,\ldots,e_{N-1}$ an order, since passing an index through $N$ changes the sign by $\operatorname{sgn}(v/u)$ and leaves all carry coefficients integral. Its averaged metric on the complex roots makes $\|e_j\|=r^j/D_j$ and the $e_j$ orthogonal. Multiplication $M$ by $\xi$ shifts the basis and multiplies weighted norms by $r$. The signed wrap has absolute value one and thus preserves this similarity statement.

Let $\mathcal A$ be the invertible ideal with local generator $\xi^{-1}$ at $p\mid u$ and generator one elsewhere, and let $\Lambda=Q(M)^{-1}\mathcal A^{-k}$. This is well-defined because $Q(M)(1-M+M^2)=(1+v/u)I=(w/u)I\ne0$. At $p\mid u$, the reversed factors evaluated at $M^{-1}$ have product $(1+u/v)I$, which is a unit. At $p\nmid uw$, the complementary product gives an integral inverse to $Q(M)$. At $p\mid w$, the order is monogenic and $T^N-v/u=Q(T)(1-T+T^2)-w/u$. These local descriptions are the signed counterparts of the FP5 lattice construction.

Define $\lambda^{(u,v)}$ to be the first minimum of $\operatorname{rad}(w)^{-1}\operatorname{Hom}_{\mathbb Z}(\Lambda,\mathbb Z)$ for the norm $\max_j |\ell(e_j)|/\|e_j\|$. Put $U_0=\max(|u|,|v|)$ and $V_0=\min(|u|,|v|)$ and write

$$
P_N(m)=\prod_{p^e\parallel |m|}p^{\lfloor(e-1)/N\rfloor},\qquad
\rho_j=\prod_{p\mid u}p^{\{-(j+2)v_p(u)/N\}}\prod_{p\mid v}p^{\{jv_p(v)/N\}},\qquad
G=\max_j\rho_j.
$$

The signed dual minimum satisfies

$$
\frac{w}{3\operatorname{rad}(uvw)U_0^{2/N}}
\le\lambda^{(u,v)}
\le \frac{U_0}{\operatorname{rad}(uvw)P_N(uv)}\left(\frac{V_0}{U_0}\right)^{1/N}.
$$

For the lower bound, use the diagonal basis of $\mathcal A^{-k}$. At $p\mid u$ its $j$th multiplier contributes the change from $\lfloor jv_p(v/u)/N\rfloor$ to $\lfloor(j-k)v_p(v/u)/N\rfloor$ in the basis length, and at $p\mid v$ there is no change. Thus its $j$th length is $|u|^{-k/N}\rho_j$. Applying $Q(M)^{-1}=(u/w)(1-M+M^2)$ gives a basis column of weighted coordinate $\ell^1$ norm

$$
\frac{|u|}{w}(1+r+r^2)|u|^{-k/N}\rho_j\le\frac{3U_0^{2/N}}{w}\,\rho_j.
$$

The three shifts go to distinct coordinates, and the inequality uses $1+r+r^2\le3\max(1,r)^2$. A nonzero covector in the scaled dual pairs with some basis column by an absolute value at least $1/\operatorname{rad}(w)$. Since $G\le\operatorname{rad}(uv)$ and $u,v,w$ are pairwise coprime, this proves the lower estimate.

For the upper bound, the scaled dual row at index $j$ has norm $U_0^{k/N}/(\operatorname{rad}(w)\rho_j)$. Indeed each source column of $Q(M)$ has at most one term contributing to this row, the shifts have absolute ratios $r^i$, and the terms of degrees zero and $k$ both have coefficient of absolute value one. At $j=N-1$, one has $\rho_{N-1}=\operatorname{rad}(uv)P_N(uv)/|uv|^{1/N}$ by $\{-e/N\}=1+\lfloor(e-1)/N\rfloor-e/N$ for positive integers $e$. Substituting this row gives the asserted upper estimate. [FP10 and the refined rational dual bound](transfer.md)

For $a\le b$, consider the two orientations $(u,v;w)=(a,b;c)$ and $(-a,c;b)$, and let $\lambda_*$ be the smaller of the two minima. In each orientation $w\ge c/2$, $U_0\le c$, and the radical is $R$. Hence

$$
\lambda_*\ge\frac{c^{1-2/N}}{6R}.
$$

The upper bounds are $c/(R P_N(ab))$ and $c/(R P_N(ac))$. Since $P_N$ is multiplicative on coprime integers and at least one,

$$
\max(P_N(ab),P_N(ac))\ge\sqrt{P_N(a)P_N(b)P_N(c)}.
$$

Taking the smaller upper bound gives $\lambda_*/c\le w_N(a)w_N(b)w_N(c)$, where

$$
w_N(m)=\frac1{\operatorname{rad}(m)\sqrt{P_N(m)}}\qquad(m\ge1).
$$

### The fixed-rank weight sum

We have

$$
\sum_{m\le X}w_N(m)\le\exp(6N)(1+\log X)^N.
$$

To prove this, split the prime powers in $m$ into those with exponent $1,\ldots,N$ and those with exponent above $N$. For the first group the weight at $p$ is $1/p$, and its squarefree prime product $s$ is at most $X$. There are at most $N^{\omega(s)}$ choices of exponents for this product. For squarefree $s$, this is exactly $\tau_N(s)$, where $\tau_N(s)$ counts ordered $N$-tuples of positive integers with product $s$. Thus the contribution from the first group is at most

$$
\sum_{s\le X}\frac{\tau_N(s)}s\le\left(\sum_{m\le X}\frac1m\right)^N\le(1+\log X)^N.
$$

Dropping the size restriction for the second group gives a product over all primes. For a fixed $p$, the values $j=\lfloor(e-1)/N\rfloor\ge1$ each occur at $N$ exponents, so its local sum excluding exponent zero is

$$
\sum_{e>N}p^{-1-\lfloor(e-1)/N\rfloor/2}=\frac{N}{p^{3/2}(1-p^{-1/2})}.
$$

The logarithm of the product is at most $N\sum_p 1/[p(\sqrt p-1)]$. The positive summand is decreasing. Bounding by the sum over all integers from two and using the integral test gives

$$
\sum_p\frac1{p(\sqrt p-1)}\le\frac1{2(\sqrt2-1)}+\int_2^\infty\frac{dt}{t(\sqrt t-1)}
=\frac{1+\sqrt2}{2}+2\log(2+\sqrt2)<6.
$$

The integral follows by substituting $y=\sqrt t$. The last bound uses $\sqrt2<2$ and $\log2<1$. Multiplying the two group bounds proves the weight estimate.

### Fixed-rank exceptional set

Applying the pairing inequality to $w_N$ gives the polylogarithmic moment bound

$$
\sum_{\mathcal T(X)}\left(\frac{\lambda_*}{c}\right)^{2/3}
\le\exp(12N)(1+\log X)^{2N}.
$$

Take $N=6n+9$ and use the fixed-rank certificate $\lambda_*\le K^d c^\eta/6$. Combined with the lower bound, it gives $R\ge K^{-d}c^{1-2/N-\eta}\ge K^{-d}c^d$, since $2/N\le\eta$ and $1-2\eta=d$. For a failing triple the summand is greater than $(K^d/6)^{2/3}X^{-2(1-\eta)/3}$. The number of failing triples is therefore at most

$$
\left(\frac6{K^d}\right)^{2/3}X^{2(1-\eta)/3}\exp(12N)(1+\log X)^{2N}.
$$

The same bound holds for the number of $c\le X$ with any failing primitive decomposition. For each fixed $n$, both bounds above are sublinear in $X$, so their respective certificates prove the rational target simultaneously for all primitive decompositions of all but a density-zero set of integers $c$. They leave the target for the exceptional triples unresolved.
