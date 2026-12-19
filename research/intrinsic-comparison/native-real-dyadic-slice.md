# A literal dyadic source slice on a supplied positive branch

**Scope and sources.** We reproduce the local dyadic slicing step, not the global choice of a curve or the induction in [Glazer, *Primitive Recursive Schanuel*, L4302–4309](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L4302-L4309). The source also requires the [connected strict sign component, L4280–4283](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L4280-L4283), not merely two endpoint sign tests. The pinned TeX SHA-256 is `7c1efc131171eb39159f5b874516e597a1581bb73b8d4954b64fa7f533b403d7`. All branch, range and endpoint data here are supplied. Nothing below is a Schanuel or Peano-arithmetic theorem.

## The coordinate being sliced

On the [actual CP396 positive sheet](regular-positive-projection-condition.md) of the CP391 join, the four physical coordinates are $(s,t,s-t,0)$ where
$$
 t=\log w,\qquad s=\log G_r(w),\qquad
 G_r(w)=\frac{N_r(w)}{D_r(w)}
 =1+\frac12\left(\frac{w-1}{w+1}\right)^r,
 \quad D_r=2(w+1)^r.
$$
This is a rational-polynomial system in the original coordinates and their exponential graph values: with $W_i=e^{z_i}$, use $W_1W_2D_r(W_1)-N_r(W_1)=0$, $z_3=0$, and the linear coordinate $s=z_1+z_2+z_3$. Thus choosing a dyadic $s$ does not silently choose a dyadic exponential. The selected source read is literally $s$; rational $G_r(w)$ and rational $w$ are different tests. On either attached open side of $w=1$ the source read is strictly monotone and has no critical point. For even $r$ the reciprocal sides share exactly the same range, so that forgetting the side does not produce a unique lift.

Choose a supplied rational bracket in $[1,2]$ on the increasing branch, and two distinct source values at its endpoints. A grid spacing strictly less than their difference gives an interior dyadic level. A positive rational lower bound for the difference is
$(G_r(w_b)-G_r(w_a))/G_r(w_b)$; this follows by integrating $1/x$. The dyadic level can therefore be chosen by a bounded search. For nonzero dyadics, the comparison of $e^\tau$ with each rational $G_r(q)$ is a nonempty two-frequency sum after clearing denominators. The [prescribed real Hermite gap](prescribed-coordinate-finite-separation.md) makes these comparisons primitive recursive via rational Taylor bounds; at zero compare with $1$ directly. Bisection in $w$ with the same exact sign decisions gives a primitive-recursive bracket of any prescribed dyadic width around the unique $w_\tau$ with $G_r(w_\tau)=e^\tau$. No algebraic root algorithm at transcendental $e^\tau$ is assumed.

For $r=2$, the endpoints and interior anchor $w=4/3,3/2,2$ give $G_2=99/98,51/50,19/18$. The inequalities $x/(1+x)<\log(1+x)<x$ (for $x>0$) give the first strictly interior logarithmic grid points $1/64$ on the left of the anchor and $1/32$ on the right, with no lower-denominator dyadic on the respective intervals. The arm read $\log w$ instead has both gaps bounded away from zero independently of $r$ on these three points.

## Sharp bit cost near the central source value

Take $r\ge2$, $h=2^{-m}$ with $rh\le 1/2$, and the supplied reciprocal endpoints $w_\pm=(1+h)^{\pm1}$. Put $p=r(m+1)+1$ and $\delta=2^{-p}(1+h/2)^{-r}$. For odd $r$, $G_r(w_\pm)=1\pm\delta$. Both nonzero source distances are strictly between $2^{-(p+1)}$ and $2^{-p}$: for the lower bound,
$(1+h/2)^r\le e^{1/4}<4/3$ and $\delta\le1/8$ give $\delta/(1+\delta)>2^{-(p+1)}$; for the upper bound, $(1+h/2)^r>1+2^{-p}$ gives $\delta/(1-\delta)<2^{-p}$. The arm distances $\log(1+h)$ are strictly between $2^{-(m+1)}$ and $2^{-m}$. Thus the minimum dyadic denominator exponents from the central value zero are respectively **$r(m+1)+2$ and $m+1$**. For even $r$ the two source endpoint values agree exactly; each attached branch still has the same positive first level, but there is no pair of opposite source levels. The arm retains the side.

At a selected literal level $\tau=\pm2^{-(p+1)}$ of an available sign, put $x=2|e^\tau-1|$. Then $2^{-(p+1)}\le x\le 2^{-(p-1)}$. Recover $\theta=(w-1)/(w+1)$ as the attached signed $r$th root of $x$. To bracket it and then $w$ to $2^{-k}$, it suffices to approximate $x$ to $n=\max(p+4,k+(r-1)(m+1)+10)$ bits, with additional dyadic root bisection. Indeed on a sufficiently narrow enclosure of $x$ its lower endpoint is at least $2^{-(p+2)}$, so the root derivative is at most $2^{(r-1)(m+1)+3}/r$; on $|\theta|\le1/2$, the fractional-linear recovery has derivative at most eight. This gives linear dependence on requested precision once the nonzero slice avoids the critical point. By contrast, the nearby slice $G_r(w)=1\pm2^{-(p+1)}$ is algebraic, described by $2^p(w-1)^r\mp(w+1)^r=0$, and its logarithm is not the selected dyadic coordinate.

## A prescribed nonzero test, and the extra sign requirement

Let $F\in\mathbb Z[w]$ be nonzero of degree $d\ge1$, let $m_1=d+r$ and $B=\max(1,\|F\|_1,\|N_r\|_1+\|D_r\|_1)$. Set
$R(Y)=\operatorname{Res}_w(F,N_r-YD_r)$.
It is nonzero: $N_r,D_r$ are coprime (the only root of $D_r$ is $-1$), so no root of $F$ makes the second factor identically zero in $Y$. The product formula gives $\deg R\le d$. The Sylvester matrix for $(a,b)\mapsto aF+b(N_r-YD_r)$ on degrees $<r,<d$ has size $m_1$, with every entry of coefficient norm at most $B$. Its determinant and the adjugate applied to the constant-output basis vector give
$$
 \|R\|_1\le m_1!B^{m_1},\quad R=AF+B_1(N_r-YD_r),\quad
 \|A\|_1\le m_1!B^{m_1-1}
$$
up to a common harmless sign. The last norm sums all coefficients in $w,Y$; each separate degree is less than $m_1$. With $1\le w_\tau\le2$, $Y=e^\tau\le2$, substituting into the identity obtains
$$
 |F(w_\tau)|\ge
 \frac{\lambda(\tau,d,m_1!B^{m_1})}{m_1!B^{m_1-1}2^{2m_1}}>0
$$
for $\tau\ne0$, using the linked Hermite bound $\lambda$ for an integer polynomial of degree at most $d$. A nonzero constant test needs no estimate. On the other attached reciprocal bracket the same argument applies, with $0<w\le1$ and the same norm bound. Clearing denominators and taking a coefficient-field norm extends this to algebraic coefficients with supplied conjugate bounds: divide the norm bound by upper bounds for the other conjugate evaluations. Polynomial tests of the positive chart entries reduce to a numerator using $e^{s-t}=G_r(w)/w$ with controlled nonzero denominators on the supplied rational bracket. One may substitute the selected rational coordinate $s=\tau$ before the test; if the resulting numerator is identically zero, that is an exact collision. Arbitrary polynomials in the *other* logarithmic coordinates are not covered.

Nonvanishing of the test on the slice is not the connected-sign test. In the $r=2$ example, $F=(5w-7)(20w-29)$ is positive at all three supplied rational points. But the left cut $1/64$ has $71/50<w_\tau<36/25$ by the rational logarithm bounds above, so $F(w_\tau)<0$ and $|F(w_\tau)|>1/50$. On the right cut $1/32$, $5/3<w_\tau<7/4$ and $F(w_\tau)>52/9$. Exact univariate root isolation on the supplied rational bracket can certify a genuinely connected strict-sign guard, as it does immediately for $F=w-1$ on $[4/3,2]$; the reciprocal branch then has the opposite sign. These opposite outcomes show why the branch label and the connected sign condition are part of the transfer.

[Exact controls](../../computations/check_native_real_dyadic_slice.py).

[Lean arithmetic check](../../computations/formal/cp400/DyadicSliceBounds.lean) proves the minimum dyadic depth from strict bounds and the rational inequalities. It does not formalize the logarithm estimates or the source induction.
