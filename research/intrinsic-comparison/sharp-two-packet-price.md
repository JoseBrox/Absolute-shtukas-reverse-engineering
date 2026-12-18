# CP123-P. A sharper ordered price for two packets

Main/D · D-019 · F0.7a / F0.7b · Base a1f3f5c73c7434c8e8534b1435222e2f887a1ea6 · [CP121-T](product-prices.md)

**Status.** Paper proof of a quantitative refinement on the two-packet labels of CP121-T. The sharpness proved below is for the scalar domination step, not for the final arithmetic price. This does not address crossed-frame gluing, the quadratic coefficient for mixed columns, or finite prime-depth support.

Let $X,Y$ be independent standard logistic variables, with $X$ realized by $\log((1-U)/U)$ for uniform $U$. The least $a>0$ such that $X+Y$ is dominated by $aX$ in convex order is
$$
a=\frac1{\log 2}.
$$
In particular, on exactly the ordered two-packet system of CP121-T, with the same hypotheses, notation and one transport for all primes, the second line of (1) strengthens to
$$
L_B(d)\le C_{2\log 2}(B,w).
$$

## Scalar proof

Both variables are symmetric and centered, so it suffices to compare their stop-loss expectations at strikes $z\ge0$. For $aX$ this is $a\log(1+e^{-z/a})$; for $X+Y$ it is $z/(e^z-1)$, with value 1 at zero. Indeed, condition on $U=u$ and integrate $\log(1+e^{-z}(1-u)/u)$ from zero to one. For $q=e^{-z}\in(0,1)$ the result is $-q\log q/(1-q)$. Strike zero forces $a\ge 1/\log 2$.

Take equality in this necessary condition. On writing $x=z/2$, the difference is
$$
g(x)=1+a\log\cosh(x/a)-x\coth x .
$$
For $t>0$ set $B=e^t-1-t$, $D=e^{-t}-1+t$, and $\phi(t)=\log(B/D)$. Direct differentiation gives
$$
(x\coth x)'=\frac{B-D}{B+D}=\tanh(\phi(2x)/2),
\qquad
\phi''(t)=e^{-t}B/D^2-e^t D/B^2 .
$$
Positivity of the second derivative is equivalent to $B/D>e^{2t/3}$. With $u=t/3$, this is exactly $\sinh(2u)+\sinh u>3u\cosh u$. In the difference the coefficients of $u^{2n+1}/(2n+1)!$ are $2^{2n+1}+1-3(2n+1)$, zero for $n=0,1$ and positive for $n\ge2$.

Therefore $\phi(t)/t$ strictly increases, from $2/3$ by Taylor expansion to $1$ by the large-$t$ asymptotics. Since $2/3<\log 2<1$ (integrate the strictly convex function $1/s$ on $[1,2]$ and use the midpoint bound), the sign of $g'(x)$ switches exactly once from positive to negative. Also $g(0+)=g(+\infty)=0$, using $a\log 2=1$. This proves the claimed domination.

## Arithmetic consequence

In CP121-T §5, let $A=\sum_j h(s_j)$, $A'=\sum_j h(1-s_j)$, with $h(s)=-s\log s$. For any selection density $0\le f\le1$ of mass $s$, its integral against $X+Y$ is at most $s z+\mathbb E(X+Y-z)_+$ at every real $z$. Optimizing using the dominating logistic gives $a[-s\log s-(1-s)\log(1-s)]$, including endpoints by limits. Thus the average extra term is at most $a(A+A')/4$. The complementary determinant argument of §6 subtracts $\max(A,A')/2$, leaving at most $(a-1)(A+A')/4$. For the transport selected there, both $A$ and $A'$ are bounded by its total row entropy. Adding the quadratic row-entropy term already in $C_2$ now gives coefficient $a/2$. The same allocation and approximation arguments in §6 apply; no interchange of an all-prime sum with an increasing depth limit is needed.

The earlier mixed coefficient $3/4$ is thus reduced to $1/(2\log 2)$. The one-packet-per-column coefficient $1/2$ and the ordinary comparison are unchanged.

**Provenance.** The arithmetic reduction and normalization are from CP121-T §§5–6; the optimal stop-loss estimate above is derived directly here. No claim of priority for the scalar inequality is made.
