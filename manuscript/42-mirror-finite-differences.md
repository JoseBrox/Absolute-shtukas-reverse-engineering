# 42 — Common integral mirror stencils and a uniform higher-order residue test

**Status:** an explicit family of nonalgebraic A-analytic germs, of arbitrary multiplicative finite-difference order; rigorous obstruction to continuation across two bad-prime boundary directions, independent of stencil order. Outer-boundary continuation and a positive net adelic capacity estimate remain open. Track F0.5c-B. Independent review pending. This develops the actual normalized geometric Frobenius and mirror-coordinate work in [B5](../checkpoints/F0-5c-B5-mirror-normalized-frobenius.md), without repeating its two-argument theorem.

## MS1. The new common germ

Use the Legendre period
$$F(s)=\sum_{n\ge0}\binom{2n}{n}^2(s/16)^n,\qquad G(s)=F(s)^2,$$
and the mirror coordinate $Q(s)=sJ(s)$ of B24/B29, with
$$J(0)=1,\quad J\in\mathbb Z[1/2][[s]],\qquad \frac{Q'}Q=\frac1{s(1-s)G(s)}.$$
The integrality follows from the Landen recursion proved in B24. All series converge on a positive complex and local $p$-adic radius; at odd primes $J$ and $F$ are analytic units on $|s|_p<1$.

For a positive primitive triple $a+b=c>2$ put
$$
f(t)=\frac{2abc\,t^3}{(1+at)(1+bt)(1-ct)},\qquad \delta(t)=-ct.
$$
For an arbitrary integer $r\ge1$ define the common multiplicative stencil
$$
\boxed{U_r(t)=\prod_{j=0}^r
\left(\frac{Q(f(t)(1+j\delta(t)))}{Q(f(t))}\right)^{(-1)^{r-j}\binom rj}.}
$$
This is a finite product for each $r$; it is not a family of different germs at different places. The ratios are understood formally at the common zero, by the formula
$$(1+j\delta)J(f(1+j\delta))/J(f).$$
They have constant term one and coefficients in $\mathbb Z[1/2]$. Thus $U_r$ has the same properties. Its graph is A-analytic (integral formal graph at all odd primes, positive convergence radius at the remaining places), by the sufficient graph criterion of Bost–Chambert-Loir used in B1–B5. Taking $r=1$ gives the earlier mirror quotient.

**Nonalgebraicity for every $r$.** Along the positive real axis, let $t_0\in(0,1/c)$ be the first point with $f(t_0)=1$; $f$ increases from zero to infinity there, since the logarithmic derivative is $3/t-a/(1+at)-b/(1+bt)+c/(1-ct)>0$. For $0<t<t_0$ all other arguments $(1-jct)f(t)$ with $j\ge1$ are real and strictly less than one. At $t_0$ they are finite and less than one. On the real interval $s<1$, the Legendre period is positive by its integral representation. The differential equation for $Q$ therefore extends it analytically and nonvanishingly there except for its simple zero at zero. The factors with $j\ge1$ continue meromorphically to a neighborhood of $t_0$, allowing zeros or poles arising from the simple zero of $Q$. The sum of the stencil weights is zero, so the common denominator powers cancel, and the factor $Q(f)$ has exponent $(-1)^r\ne0$.

The usual logarithmic asymptotic of $F(s)$ at $s=1$ (B8/B29) gives $F(s)\sim C\log(1/(1-s))$ for some $C>0$. Integrating $Q'/Q$ then gives a finite nonzero limit of $Q$ there, with first nonconstant correction a nonzero constant times $1/\log(1/(1-s))$. This inverse-logarithmic singularity is not a convergent Puiseux germ, and neither is any nonzero integral power of it. Multiplication by a nonzero meromorphic germ at $t_0$ cannot remove it. Hence $U_r$ is not algebraic over $\mathbb C(t)$.

This supplies a large family of genuine globally A-analytic nonalgebraic germs with higher-order cancellation. The question is whether increasing the stencil order can repair the local residue obstruction of B31.

## MS2. Exact normalized finite difference

Let $p$ be odd. Work with $|s|_p<1$ and a variable $z$ with $|z|_p\le |p|_p$. Write the same stencil with $f=s,\delta=z$; the ratios remain analytic units. For $n\ge1$ let $D^{[n-1]}$ be the Hasse derivative (coefficient of $X^{n-1}$ in substitution $s+X$), and put
$$
A_n(s)=s^nD^{[n-1]}\left(\frac{Q'}Q\right)(s)
=\frac{s^n}{(n-1)!}\left(\frac{d}{ds}\right)^{n-1}\frac{Q'}Q(s).
$$
This is in $\mathbb Z_p[[s]]$ and has constant term $(-1)^{n-1}$, since $Q'/Q=s^{-1}+\mathbb Z_p[[s]]$. In particular $A_n$ is an analytic unit on the open $s$-disk for every $n$.

**Theorem MS2.** On this domain, for every $r\ge1$ and $z\ne0$,
$$
\left|\frac{U_r(s,z)-1}{(r-1)!z^r}-A_r(s)\right|_p\le |p|_p.
$$
The estimate has no condition comparing $r$ to the contact depth, and holds for arbitrary finite $r$.

**Proof.** The log of each ratio is defined by the convergent $p$-adic logarithm near one. Its Taylor coefficient at degree $n$ in $z$ is $j^n A_n(s)/n$, by differentiating the ratio logarithm in the formal variable $z$. The finite-difference identity
$$\sum_{j=0}^r(-1)^{r-j}\binom rj j^n=r!\,S(n,r)$$
uses the Stirling numbers of the second kind, with $S(n,r)=0$ for $n<r$. Thus
$$\frac{\log U_r(s,z)}{(r-1)!z^r}
=A_r(s)+\sum_{n>r}\frac{rS(n,r)}n A_n(s)z^{n-r}.$$
There is a useful exact denominator identity:
$$
\frac{rS(n,r)}n=\sum_{i=1}^{n-r+1}
\frac1i\binom{n-1}{i-1}S(n-i,r-1).
$$
Indeed $r S(n,r)$ counts set partitions with a distinguished block; sum over its size $i$ and use $\binom ni/n=\binom{n-1}{i-1}/i$. The normalized coefficient has valuation at least $-\lfloor\log_p(n-r+1)\rfloor$. For $j=n-r\ge1$ and odd $p$, $j-\lfloor\log_p(j+1)\rfloor\ge1$, and tends to infinity. Therefore the tail of the displayed log series has norm at most $|p|$, uniformly for $|z|\le|p|$ and $|s|<1$. This also justifies the convergent series substitution.

The log has norm at most $|(r-1)!z^r|$, which is at most $|p|$. For odd $p$, exponential is inverse to logarithm on this small disk. After dividing the higher exponential terms by $(r-1)!z^r$, their norms are at most $|p|$: use $v_p(j!)\le(j-1)/(p-1)$ for $j\ge2$ and the fact the resulting integer valuation is at least one. This proves the claimed congruence for the actual product, not just its log. ∎

The block-count identity is decisive here: a crude bound by $v_p((r-1)!)$ would only give the result for very deep contacts compared with the stencil order. MS2 works even with orders larger than $p$ or growing with the triple.

## MS3. The residual obstruction persists at every order

For $p\ge5$ set $m=(p-1)/2$ and let $H_p(s)$ be the Hasse polynomial of B10/B30. Over the algebraic closure of the residue field, it is squarefree with no roots at 0 or 1. Lucas's congruence gives
$$\overline{G(s)^{-1}}=X(s),\qquad X(s)^m=\overline{H_p(s)},\quad X(0)=1.$$

**Lemma MS3.** For every $r\ge1$, $\bar A_r$ belongs to the nontrivial character line
$$X\cdot\overline{\mathbb F}_p(s)\subset\overline{\mathbb F}_p(s)(X)$$
and is nonzero. In particular it is not a rational function of $s$.

**Proof.** Reduction commutes with Hasse derivatives of the Laurent series, because these use integral binomial coefficients. The reduction of $Q'/Q$ is $X/(s(1-s))$. Taylor expansion $s\mapsto s+T$ in the Kummer field gives
$$X(s+T)=X(s)\left(\frac{H_p(s+T)}{H_p(s)}\right)^{1/m}.$$
The power series in parentheses with constant term one exists over the rational residue function field by recursive solution of the $m$-th power equation, since $m$ is invertible. Every Taylor coefficient is therefore a rational multiple of $X$, including after multiplication by the Taylor series of $1/[s(1-s)]$. This proves the character-line assertion for all orders, without dividing by factorials in characteristic $p$. Nonvanishing follows from the constant term $(-1)^{r-1}$ of $A_r$. At a simple Hasse root any nonzero rational multiple of $X$ has fractional valuation $1/m$ modulo integers, hence cannot be rational. ∎

**Theorem MS4.** For any $p\ge5$ dividing $c$ to depth $k>0$, none of the germs $U_r(t)$, for any finite $r\ge1$, can continue meromorphically across either of the two inner boundary Gauss points of B31:
$$|t+1/a|_p=p^{-k},\qquad |t+1/b|_p=p^{-k}.$$
In particular any connected adapted open domain about zero supporting the germ has capacitary radius at most $p^{k/2}$ in the $t$ frame.

**Proof.** For the first boundary use $t=-1/a+p^k z_0$, with $\eta$ the unit Gauss point of $z_0$; for the second interchange $a,b$. Exactly as in B31, $f$ has unit Gauss norm and reduction a nonconstant fractional linear function $C/z_0$, while $\delta=-ct$ has norm $p^{-k}$ there. On the incoming annular branch $1<|z_0|<p^k$ the period arguments are small and $|\delta|=p^{-k}$. MS2 applies to the actual analytic product.

By MS3 choose nonzero polynomials $A,B$ over the residue field with $\bar A_r=X A/B$. Lift them to integral polynomials (over an unramified coefficient extension if needed). The power series relation
$$B(s)^m A_r(s)^m-H_p(s)A(s)^m\equiv0\bmod p$$
holds after multiplying denominators, and hence is a norm inequality on the incoming branch. With $A_r(f)$ replaced by $(U_r-1)/[(r-1)!\delta^r]$, MS2 preserves the inequality. A purported meromorphic continuation to the Gauss point has a value in its completed residue field; the rational factors $A(f),B(f),H_p(f)$ there all have norm one, because the reduction of $f$ is transcendental. The inequality persists by continuity and forces the normalized quotient to have norm one. Its reduction would be rational in $\bar z_0$ with $m$-th power $H_p(C/\bar z_0)(A(C/\bar z_0)/B(C/\bar z_0))^m$. At a simple Hasse root the valuation of the right side is one modulo $m$, a contradiction. This does not assume that any individual period argument continues to the Gauss point.

Connected open subsets of the Berkovich projective line contain the arcs between their points. Thus every allowed domain is contained in the complement of the two indicated closed disks. That complement, allowing the entire outer direction including infinity, is the strict lemniscate
$$
\left|\frac{p^{-k}(t+1/a)(t+1/b)}{t^2}\right|_p>1 .
$$
The rational function has a sole pole of order two at zero and leading coefficient of absolute value $p^k$. Its exact capacitary radius at zero is $p^{k/2}$ by the rational-lemniscate formula of Bost–Chambert-Loir, as used in B3/B4. Capacity monotonicity proves the upper bound. ∎

For $r=1$ the additional outer boundary obstruction of B31 gives the stronger exact radius $p^{k/3}$. We have **not** proved that outer obstruction at all orders. For instance at $r=p$ the mod-$p$ logarithmic derivative of the stencil vanishes, since the intermediate binomial weights are divisible by $p$ and the arguments with labels 0 and $p$ have the same reduction. This is only a first-residue observation, not an actual continuation theorem. Higher divided residues at the outer boundary, or a genuinely different multiple-argument family, are the next concrete test. The uniform inner obstruction prevents escaping it by merely taking a higher multiplicative finite difference.

## Verification and remaining gap

[check_mirror_stencils.py](../computations/check_mirror_stencils.py) was executed in exact rational and modular arithmetic. It checked the Stirling denominator identity for all $1\le r\le n\le100$ at primes 3,5,7,11 (20,200 tests). It also computed the mirror coefficients from their differential equation and verified 23 actual normalized multiplicative-stencil congruences through degree 11, including orders exceeding $p$. These tests check algebraic identities, not analytic continuation.

No new adapted open domain beyond the original common pullbacks with a sufficient positive gain has been proved. The independent net capacity estimate required by B1 is still missing, as is the arithmetic lower slope bound. The new result eliminates arbitrary-order finite differences in the two inner directions, and identifies the distinct higher-residue problem at the outer direction. All references to the Legendre period, Landen and Hasse identities and capacity/graph-size theorems use the definitions and verified external inputs in B1–B5.
