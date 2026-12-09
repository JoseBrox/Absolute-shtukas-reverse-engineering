# Full dyadic marked orders when the valuation divides the unit exponent

Use $t=(-1)^\delta 2^d5^v$, $q=t^2$, even $d\ge4$, $v\in d\mathbb Z_2$, $n=v_2(k)\ge d-1$, $a=v_2(d)$. Let $\epsilon_k=1$ for powers of two and zero otherwise. In the notation of A32 §2.4 set
$$
 A_d(v)=2\sum_{m\ge1}\log_5(1+2^{2dm}5^{2mv}),\qquad h=v_2(A_d(v)-v/d),\qquad
 b'=\min\{n+1-a,h+\epsilon_k\},
$$
where $v_2(0)=\infty$. The normalized orders are
$$
 s'=d-2,\qquad
 \operatorname{ord}_{L/H'_{\rm sat}}\bar Z'=b',\qquad
 c_{\rm pl}=\min(a,b'+1),\qquad b'_{\rm mix}=\max(b',a-1).
$$
Hence in the original marking
$$
 s=d+1,\quad b=1+b',\quad w_2=d+1+\min(a,b'+1),
 \quad b_{\rm mix}=1+\max(b',a-1),\quad w_3=d+2+a+b'.
$$
The single-class order in A32 was already $\min(n+1-a,h)$ on this chamber. The new quotient and plane formulas accommodate the critical case $A_d(v)=v/d$.

## Normalized norm data

Write $x=(e_0-\delta e_1)/e_1$ and suppress the common monomial $e_1^k$ and its final Tate twist. The actual radical generators are described by A146 with $(\chi,c_2,c_5)$ equal to $(-1,0,0),(5,1,0),(1,2,0),(1,0,1)$, denoted $S,F,U,D_5$. In this polynomial basis the action on degree-at-most-$k$ polynomials is
$$
 gQ(x)=\chi^{k+1}Q((x+2d c_2+2v c_5)/\chi).
$$
Through precision $2^{n+1}$, the A32 norm computation gives $Z'(g)=(c_2+A_d c_5)$ as a constant polynomial. The signed odd rows give $X^*(g)=c_5 X(x)$ at that precision, every coefficient of $X$ being in $2^{d-2}\mathbb Z_2$. Each root-index shift of 2 in a $k$-th power has all nonconstant binomial terms divisible by $2^{n+1}$; projection therefore gives the signed Kummer norms $1\mp t^l$ at index $l$, of log-base-5 depth $ld-2$. In particular the class $X_0=X^*/2^{d-2}$ is integral. Modulo 4 it has representative $c_5 P(x)$, since $d\le n+1$, where
$$
 P(x)=2^{2-d}\big[\log_5(1-t)(x+\delta)^k
                     -\log_5(1+t)(x+\delta+1)^k\big].
$$
The higher odd $l\ge3$ vanish at this precision. These assertions about divided classes follow by first changing the raw representative by an integral coboundary to the indicated norm residue, and then dividing. For nonintegral $v$ the formulas follow by compatible continuous powering, as in A32.

Here $P(0)$ is odd, the leading coefficient has valuation one and every interior even coefficient has parity equal to that of the corresponding binomial coefficient. Indeed the two logarithms divided by $2^{d-2}$ are odd, and of the two consecutive constants in the powers exactly one is odd. For a power-of-two $k$ all nonconstant coefficients are even, with the exact valuation one attained by the leading coefficient. Otherwise an interior positive even exponent given by a binary digit has odd coefficient. Thus the minimum valuation over nonconstant coefficients, also attained among the even positive exponents, is $\epsilon_k$.

If $v/d$ is even, $G=(1,-v/d,1)$ belongs to the actual radical image and acts trivially. It evaluates $X_0$ to a polynomial with odd constant. If $v/d$ is a unit, use $S$ and $G=(5,1,-d/v)$, which are both diagonal on $x$. At $S$ the zero target on the even powers forces $2Q_j\in2\mathbb Z_2$ in a hypothetical divisibility-by-two test. Thus the $G$-coboundary on the constant, with multiplier $5^{k+1}-1$, is even; its target $-(d/v)P(0)$ is odd. In both cases $X_0$ is primitive. Since $v_2(\rho)=d+2$ and $H'=X^*-\rho Z'$, $H'/2^{d-2}$ is also primitive. Its exterior with $Z'$ is identical to that of $X_0$ with $Z'$. This proves $s'=d-2$ and allows us to compute the quotient order with $X_0$.

## Divisibility in the quotient

Write $W=A_d-v/d$ and $N=n+1-a$. For every $B\le N$, the coboundary of $x/(2d)$ is $(c_2+(v/d)c_5)\bmod 2^B$ on all group elements, because $v_2(\chi^k-1)\ge n+2$ and $v/d$ is integral. Thus if $h\ge B$ we have a witness for $Z'$ by itself. If $h<B\le h+\epsilon_k$, necessarily $B=h+1$ and $\epsilon_k=1$. Subtract $\lambda X_0$ with $\lambda=W/P(0)$. Since $X_0=c_5P\bmod4$, and all the nonconstant coefficients of $P$ are even, the same coboundary works. This proves the claimed lower bound.

To disprove the next level it is enough to test $B=\min(N,h+\epsilon_k)+1\le n+1$. Suppose $Z'-\lambda X_0$ has a rational coboundary modulo $2^B$, with $\lambda\in\mathbb Z_2$. When $v/d$ is even, evaluating at the trivial-action $G$ and taking the constant coefficient implies $v_2(\lambda)\ge\min(h,B)$ because the actual $X_0(G)$ has unit constant. Here one may choose the integral representative obtained in the previous paragraph's norm calculation; only its residue modulo 2 matters at this step. Since $B\le h+2$ whenever $h<\infty$, the bound suffices to replace $\lambda X_0$ by $\lambda c_5 P$ at precision $2^B$; when $h=\infty$ the bound is $B$. The same $G$ now forces $W-\lambda P=0\bmod2^B$ coefficientwise. The constant and the positive even coefficient attaining $\epsilon_k$ force $B\le h+\epsilon_k$ if $h$ is finite.

When $v/d$ is a unit, $h=0$ since $A_d$ is even, so $B\le2$. Thus the precision-four polynomial $P$ suffices immediately. At $S$ the even powers force $2Q_j\in2^B\mathbb Z_2$ on a rational witness $Q$. At $G=(5,1,-d/v)$ their coboundaries vanish modulo $2^B$, because the diagonal multipliers $5^{k+1-j}-1$ are even. The result is the same coefficient condition $W-\lambda P=0$ on all even powers after multiplication by the unit $-v/d$. Again it forces $B\le h+\epsilon_k$.

Finally suppose the cap is the active obstruction, so $B=N+1=n+2-a$. At $U$ and $F$ the $c_5$-coordinate is zero. The already justified replacement of $\lambda X_0$ by $\lambda c_5P$ therefore eliminates its contribution on both. The A32 derivative obstruction may now be applied without any further precision on $X_0$. Explicitly, at $U$ translation by $4d$ gives $(T_{4d}-1)Q=2+2^B V$ with integral $V$. The finite operator $\log(T_{4d})/(T_{4d}-1)$ preserves integral polynomials, as $(T_{4d}-1)^j\mathbb Z_2[x]\subseteq(4d)^j\mathbb Z_2[x]$. The log identity on rational polynomials gives $Q'(d/2)\in (2d)^{-1}+2^B(4d)^{-1}\mathbb Z_2$, of valuation $-1-a$ since $B\ge2$. The affine transformation at $F$ fixes $x=d/2$, and the target there is constant. Differentiating requires $(5^k-1)Q'(d/2)\in2^B\mathbb Z_2$; the exact valuation is $n+1-a$. This proves the claimed cap.

## The full plane

The A140/A141 reference decomposition gives $\eta=R+u c'_k+$ integral multiples of the normalized positive moment rows, with $v_2(u)=v_2(k+2)=1$. All positive rows vanish modulo $2^a$ by the same norm calculation, since $d-2\ge a$ and $n+1\ge d$. The positive part of $Z'$ vanishes there as well. The reference formula is $R_j=2^j\binom{k}{j}c_t^{j+1}/(j+1)$, so its $j>0$ terms are divisible by $2^n$. The only remaining term is $c_t b_0$: since $v\in d\mathbb Z_2$,
$$
 c_t=d c_2+v c_5+\delta(\chi-1)/2\equiv\delta(\chi-1)/2\pmod{2^a}.
$$
This residue times $b_0=e_0^k$ is the rational coboundary of $\delta b_0/2$ modulo $2^a$, by the same shift-of-2 binomial estimate on the original basis. Consequently $\eta-u Z'\in2^a\Lambda$ in the full free cohomology image. Put $Y=(\eta-u Z')/2^a$. Its valuation $d/2^a$ is a unit. In the quotient by the saturated $H'$-line this splits the valuation coordinate. There $\bar Z'$ is $2^{b'}$ times a primitive vector in the saturated valuation kernel. These two vectors form a primitive pair. The coordinates of $\bar\eta$ in that pair have orders $a,1+b'$; the two-column exterior with $\bar Z'$ has order $a+b'$. Their difference is the asserted mixed order. The original scaling is A146.2.

The scalar obstruction can also be evaluated by a unique critical unit. The map $F(v)=d A_d(v)$ takes $\mathbb Z_2$ into itself. For the $m$-th logarithm, the valuation of its difference at $v,v'$ is at least $2dm+v_2(2m)+v_2(v-v')$, using the quotient of the principal units and $v_2(5^z-1)=2+v_2(z)$. Multiplication by $2d$ improves this by $1+a$. Thus $F$ is strictly contracting. Its fixed point $v_*$ has $v_2(v_*)=a+2d-1$ from the first norm term, and $h=v_2(v-v_*)-a$ on $d\mathbb Z_2$. This includes the infinite value at $v_*$.

**Finite verification.** The accompanying `check_divisible_unit_mixed.py` reuses A32’s modular solver and its primal and dual certificate checks. It tested both signs and five unit exponents at each sampled weight, at depths 4, 6 and 8. On 110 chart inputs it verified 110 obstructions to divisibility of the normalized relation, 260 successful joint quotient witnesses and 110 next-level quotient obstructions. It uses only the independently forced scalar bound at high precision, and compares against the formula after solving. Run from the repository root with `python3 computations/A33/check_divisible_unit_mixed.py` when installed beside the other A33 checks.
