# IR30 — A power-small integral splitting on semistable Frey curves

BN-07, F0.7a-H. We use the [accepted integral and metric comparison AHE1–2](../arithmetic-hodge-extension/01-integral-weierstrass-lift-and-certified-size.md) for the actual truncated ordinary extension $U_E$ and the conventions of [AHE5](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fe71dd9a85feb4555cd7dfcdb8b4047f8706126f/research/arithmetic-hodge-extension/02-full-size-obstructions-and-frey-bridge.md) and [AHE14](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fe71dd9a85feb4555cd7dfcdb8b4047f8706126f/research/arithmetic-hodge-extension/07-frey-shadow-grid-and-certified-density.md). We check the model, every local node, and the period formula below.

**Theorem.** There are semistable Frey curves over $\mathbb Q$ of unbounded Faltings height with

$$
 \boxed{\,s(U_E)\le -\tfrac23 h_F(E)+O(1)\,}.
 \tag{1}
$$

The real shapes tend to $1/2$, the dyadic valuation of the even gap is exactly nine, and the numbers of prime divisors of **all three gaps** can tend to infinity on this same sequence. In particular every minimizing shadow then has denominator tending to infinity. The lift producing (1) is integral in $U_E$ with all its conductor conditions.

Thus the uniform lower bound for every $\varepsilon>0$ in [Hodge Milestone 3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fe71dd9a85feb4555cd7dfcdb8b4047f8706126f/research/arithmetic-hodge-extension/PROMOTION.md) fails on the full semistable rational Frey family. The same examples exclude every $\delta<2/3$ in Milestone 2 on that domain. No conductor lower bound is used. Neither the range $2/3\le\delta<2$ nor a sharp conductor-height inequality is excluded.

## 1. The curve and a splitting

Let $n\equiv4\pmod8$, $n\ge4$, and put

$$
 D=3^n,\qquad A=(D-1)/2,\qquad B=(D+1)/2,\qquad
 C=A^2-AB+B^2=(D^2+3)/4 .
$$

Then $D\equiv17\pmod{32}$, $v_2(A)=3$, $B\equiv1\pmod4$, and $A,B,C$ are pairwise coprime. We have $v_3(C)=1$. Set

$$
 L=B^3,\quad R=A^3,\quad H=L+R=DC,\qquad a=-L,\quad b=-R .
$$

The raw equation $y^2=x(x-a)(x+b)$ has ordered roots $-L,0,R$. With $x=4X$, $y=8Y+4X$ the equation becomes

$$
 Y^2+XY=X^3+\frac{L-R-1}{4}X^2-\frac{LR}{16}X .
$$

It is integral. Its invariants $c_4=L^2+LR+R^2$ and $\Delta=(LRH)^2/2^8$ are coprime. Indeed modulo an odd prime dividing any one of the gaps the first invariant reduces to a nonzero square, and it is odd. This is a global minimal semistable equation, with multiplicative reduction at every bad prime. Its conductor is

$$
 N=\operatorname{rad}(LRH)=\operatorname{rad}(ABC),
$$

including $2$ and $3$. Here the equality uses $\operatorname{rad}(D)\mid C$.

Use the raw splitting coefficient $m_0=L-BC=AB$, so the shadow numerator in the raw grid is $u=L-m_0=BC$. Its reduced fraction is

$$
 \frac uH=\frac BD,\qquad H-u=AC.
$$

In the minimal equation take $m=m_0/4$. We verify the congruence $m+X_{\rm node}=0\bmod p$ of AHE1 at **every** bad prime.

* At each odd prime dividing $AB$ the raw node abscissa is zero and $p\mid m_0$.
* At each odd prime dividing $H$ it is $-L$, and $m_0-L=-BC$ is divisible by $p$. In particular the single factor of three in $C$ suffices at the prime of depth $n+1$. The odd-prime abscissae and coefficient both scale by $1/4$.
* At two the minimal node is $(0,0)$ and $m$ is even.

Thus $(X+m)dX/(2Y+X)$ is an integral lift of the primitive quotient generator in the actual lattice. This uses the reduced conductor, including the dyadic condition. A congruence at the full discriminant depth would be a different lattice.

## 2. Metric calculation

For $0<t<1$ let $K(t),E(t)$ be the complete elliptic integrals, with integrands $(1-t\sin^2\theta)^{-1/2}$ and $(1-t\sin^2\theta)^{1/2}$ on $[0,\pi/2]$. Put

$$
 t=L/H,\quad g(t)=1-E(t)/K(t),\quad
 f(t)=\frac{g(t)+1-g(1-t)}2,\quad
 w(t)=\frac{\pi}{4K(t)K(1-t)} .
$$

Here is a direct normalization check. For $\omega=dx/(2y)$ on the raw model take the cycles around the consecutive real intervals. The substitutions $x=-L+L\sin^2\theta$ and $x=R-R\sin^2\theta$ give periods $2K(t)/\sqrt H$, $2iK(1-t)/\sqrt H$ with suitable orientations. The corresponding ratios of the periods of $x\omega$ to those of $\omega$ are $-L+Hg(t)$ and $-L+H(1-g(1-t))$. These cycles form a basis, since their lifts on the double cover meet once. Conjugation preserves the first period and negates the second. Hence the coefficient of $\omega$ in the Hodge projection of $x\omega$ is their average $-L+Hf(t)$. The raw squared norm is $4K(t)K(1-t)/H$.

In the minimal frame the invariant differential is $2\omega$ and the second-kind differential is $x\omega/2$. Therefore the projection coefficient and lift coefficient divide by four while the squared norm multiplies by four. By AHE2 the physical size of the specified lift, the minimum, and the height satisfy

$$
 S_{\rm lift}=\frac{|f(t)-u/H|}{w(t)},\qquad
 e^{s(U_E)}\le S_{\rm lift},\qquad
 h_F(E)=-\frac12\log \frac{16K(t)K(1-t)}H .
 \tag{2}
$$

Set $z=1/D$. Then

$$
 t=\frac12+\frac{3z+z^3}{2(1+3z^2)},\qquad
 \frac uH=\frac12+\frac z2.
$$

The functions $f(t)-1/2$ and $w(t)$ are analytic and respectively odd and even about $1/2$. Write $w_*=w(1/2)$. Differentiation gives

$$
 g'(t)=\frac12+\frac{(g(t)-t)^2}{2t(1-t)},\qquad
 f'(1/2)=g'(1/2)>\frac12 .
$$

Indeed $E'=(E-K)/(2t)$ and $K'=E/(2t(1-t))-K/(2t)$ follow by differentiation and integration by parts. Also $g(t)$ is $t$ times the weighted mean of $\sin^2\theta$, strictly less than $t$. Consequently

$$
 S_{\rm lift}=\frac{\kappa}{D}+O(D^{-3}),\qquad
 \kappa=\frac{3f'(1/2)-1}{2w_*}>0,\qquad
 h_F(E)=\tfrac32\log D+O(1).
 \tag{3}
$$

This proves (1). The asymptotic equality is for the given lift. An even smaller minimum would strengthen the obstruction.

## 3. Simultaneous growth of the supports

For each $j\ge1$ choose increasing $n$ by the Chinese remainder theorem with

$$
 n\equiv4\pmod8,\qquad 5^j\mid n,\qquad 7^j\mid 2n-1 .
$$

For every $1\le i\le j$ consider the three integer ratios

$$
 \frac{3^{5^i}-1}{3^{5^{i-1}}-1},\qquad
 \frac{3^{4\cdot5^i}+1}{3^{4\cdot5^{i-1}}+1},\qquad
 \frac{3^{7^i}+1}{3^{7^{i-1}}+1}.
$$

Each exceeds one and is odd. The first two are prime to five, the third to seven, by reducing numerator and denominator separately. Thus any prime divisor gives order of $3$ equal to $5^i$, $8\cdot5^i$, $2\cdot7^i$ respectively. Indeed a smaller order dividing the one required would already give the same sign at the preceding exponent, in which case the ratio reduces to five or seven. The factors therefore give $j$ distinct primes in each of $A,B,C$, since $n/(4\cdot5^i)$ and $(2n-1)/7^i$ are odd and $C=3(3^{2n-1}+1)/4$. Equation (3) is unchanged. For every fixed prime other than three the depth in the three gaps is $O_p(1+\log n)$, by the lifting-the-exponent formula at the fixed order of $3$, and by the explicit dyadic value.

For large $n$ a minimizing lift has size less than one by (3). It is interior because $f(t)>w(t)$ and $1-f(t)>w(t)$ by Legendre's identity $K(t)E(1-t)+E(t)K(1-t)-K(t)K(1-t)=\pi/2$. If the shadow reduces to $P/Q$ then the odd radical of $B$ divides $P$ and that of $A$ divides $Q-P$, by the same nodal congruences and coprimality with $H$. This proves the assertion on every minimizing denominator.

## 4. Removing any prescribed finite list of deep primes

For any odd prime $\ell$ take $D=\ell^n$ with $n$ a growing multiple of four. Then $D\equiv1\bmod16$, so the definitions $A=(D-1)/2,\ B=(D+1)/2$ give $8\mid A$ and $B\equiv1\bmod4$. Replace $L,R,C$ by

$$
 L=B^\ell,\quad R=A^\ell,\quad C=(A^\ell+B^\ell)/D .
$$

Here $v_\ell(C)=1$ by lifting the exponent. The same proof applies with $m_0=B^\ell-BC$. In fact $B^{\ell-1}-C$ is divisible by $A$, from the alternating expansion for $C$. Thus $AB\mid m_0$ and all the node checks hold. The expansion of $t$ is $1/2+\ell/(2D)+O_\ell(D^{-3})$. It follows that

$$
 s(U_E)\le -\frac{2}{\ell} h_F(E)+O_\ell(1).
$$

To impose bounded depths at **any given finite set** of primes avoiding $\ell$, fix one initial $n_0=4$ and require $n\equiv n_0$ modulo the multiplicative orders of $\ell$ modulo $p^{2+v_p(A_0B_0H_0)}$ for each of those primes, including two if necessary. Here subscript zero means evaluation at $n_0$. The extra power allows for dividing by two in the definitions of $A$ and $B$. This fixes all the indicated valuations exactly. Intersect with $4\mid n$. Taking $\ell$ outside the given finite set still contradicts a uniform estimate for every $\varepsilon>0$ on this restricted sequence. This argument makes no assertion for a sequence in which **every** fixed prime has sublinear depth.

**Scope.** The obstruction concerns the full arithmetic size and permits all three supports to grow. It leaves comparisons allowing a conductor-dependent correction or a restriction to a critical small-conductor subfamily open. See [CP-IR30](../../checkpoints/CP-IR30-cubic-hodge-obstruction.md) for exact arithmetic checks.


## Integration audit

Credited to the independent research contribution in [PR #21](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/21), exact head [328e4725](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/328e472550620b4750ca10b53ce7845e4556503f). The nodal lift is in the actual ordinary truncated extension, not only its dualizing enlargement. The bound is an upper bound from one integral witness; it does not determine the minimum. The exact Python replay reproduced 200 model checks, 20 CRT systems and all five period enclosures. Adopting IR30 does not assert the conditional all-number-fields theorem or close the remainder of #21.
