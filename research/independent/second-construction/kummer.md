# SC2 — A one-third loss for the full Kummer fiber

Fix a number field $F$, $x\in F\setminus\{0,1\}$, $y=1-x$, and $N\ge1$. Use [SC1](finite.md) for all degrees, metrics and integral structures. Take

$$
A_N=F[u,v]/(u^N-x,v^N-y),\qquad n=N^2.
$$

Use the normalization $M_N$ and its trace-dual. No irreducibility assumption is needed. The boundary radical $R_F(x)$ is $d_F^{-1}\sum_w\log Nw$ over finite places where $x$ or $y$ has nonzero valuation, counted once. Define

$$
t_{ij}=u^iv^j,\quad s_{ij}(w)=\frac{i\operatorname{ord}_w x+j\operatorname{ord}_w y}{N},\quad
 b(s)=\lceil s\rceil-s,\quad D_{ij}=d_F^{-1}\sum_w b(s_{ij}(w))\log Nw ,
$$

where $0\le i,j<N$. In particular $D_{ij}\le R_F(x)$.

## 1. All lines, including mixed characters

Write $\mu_1(V)$ for the supremum of the degrees of saturated $F$-lines in a bundle $V$.

**Theorem SC2.1.** One has

$$
\max D_{ij}-\log N\le\mu_1(M_N^\vee)\le\max D_{ij}+\log N.
 \tag{1}
$$

Every line with several nonzero monomial coefficients has degree at most the **minimum** of $D_{ij}+\log N$ over its support. In the primal lattice

$$
\deg(Ft_{ij}\cap M_N)=-\log N-d_F^{-1}\sum_w\{s_{ij}(w)\}\log Nw.
$$

**Proof.** The monomials form a basis, orthogonal at infinity by summing roots of unity, with lengths $N|x|^{i/N}|y|^{j/N}$. At a factor $E$ over $w$ of ramification $e$, the order of the monomial is $es$, $s=s_{ij}(w)$. Its primal line lattice has generator $\pi_w^{-\lfloor s\rfloor}t_{ij}$. The product formula gives the displayed primal degree. By (1) of SC1, $\pi_w^{-\lceil s\rceil}t_{ij}$ lies in the trace-dual since $e b(s)$ is an integer less than $e$. This gives the lower bound of (1).

For $f=\sum c_{kl}t_{kl}$ and $c_{ij}\ne0$, pair $f$ with the integral test function $\pi_w^{\lceil s\rceil}t_{ij}^{-1}$. The trace is $nc_{ij}\pi_w^{\lceil s\rceil}$. Thus the dual gauge of $f$ is at least $|nc_{ij}|_w|\pi_w|_w^{\lceil s\rceil}$. The length at infinity is at least $N|c_{ij}|\,|x|^{i/N}|y|^{j/N}$. Sum and use the product formula for $c_{ij},x,y$. The upper bound is $D_{ij}+\log(n/N)$ for every nonzero coefficient. $\square$

Away from primes over $N$ the two finite estimates for a monomial coincide. For a single radical $u^N=a$ the error in (1) is $(\log N)/2$ by the same proof. Taking $F=\mathbb Q$, $a$ positive squarefree and $i=1$ gives a dual line of degree at least $(1-1/N)\log a-(\log N)/2$. Thus the coefficient one of the tame conductor in the general line bound is sharp.

## 2. Iterating one rational function

Consider

$$
f(z)=\frac{(z-1)(z+1)^3}{(2z-1)^3},\qquad
 f(z)-1=\frac{z(z-2)^3}{(2z-1)^3}.
$$

Fix $r\ge1$, $d=4^r$ and $x=f^{\circ r}(t)$ for an integer $t\ge2$ whose orbit avoids $0,1,\infty$ through step $r$. For fixed $r$ only finitely many $t$ are excluded.

**Theorem SC2.2.** Uniformly in the prime factorizations and in $N$,

$$
\begin{split}
 h(x)&\ge d\log t-\frac{d-1}{3}\log(27\cdot256),\\
 \mu_1(M_N^\vee)&\le\frac{2d+4}{3}\log t+
              \frac{2(d-1)}3\log 3+\log N .
 \end{split}
 \tag{2}
$$

The assertion holds also after recomputing the normalization over any number field containing the rational point.

**Proof.** Start with $A_0=t,B_0=1$ and keep unreduced forms

$$
A'=(A-B)(A+B)^3,\quad B'=B(2A-B)^3,\quad A'-B'=A(A-2B)^3.
$$

Then $A_r,A_r-B_r$ are $t,t-1$ in some order times cubes $U_r^3,V_r^3$, and $B_r=W_r^3$. At each step the old cube roots are permuted and multiplied by $A+B,A-2B,2A-B$. Since $H_k=\max(|A_k|,|B_k|)$ satisfies $H_{k+1}\le27H_k^4$, one has $3H_k\le(3t)^{4^k}$, giving

$$
\max(|U_r|,|V_r|,|W_r|)\le\prod_{0\le k<r}3H_k\le (3t)^{(d-1)/3}.
$$

For the reduced height calculation, if $A,B$ are coprime the new gcd divides $27$. Indeed $A-B$ is coprime to both denominator factors and $\gcd(A+B,2A-B)\mid3$. With $H=\max(|A|,|B|)$, when both $|A-B|,|A+B|\ge H/4$ the numerator has magnitude at least $H^4/256$. Otherwise $|B|\ge3H/4$ and $|2A-B|\ge H/2$. Iterating $h(f(z))\ge4h(z)-\log(27\cdot256)$ proves the first bound.

Use $b(a+c)\le b(a)+b(c)$, $b(ma)\le m b(a)$ for integers $m\ge0$, and $0\le b<1$. For the unreduced triple the two initial factors together cost at most $2\log t$ in $D_{ij}$. The three cubes cost at most

$$
b(3i/N)\log|U_r|+b(3j/N)\log|V_r|+
 b(-3(i+j)/N)\log|W_r|.
$$

The sum of the three coefficients is an integer strictly less than three since the arguments sum to zero. The same estimate works over any number field by summing local valuations with the normalized weights. Common factors introduce no error because the unreduced valuations already give the ratios defining $s_{ij}$. Apply (1). $\square$

## 3. Consequence for global maps

Every nonzero map from the logarithmic canonical line at $x$, of degree $h(x)$, to this dual has aggregate log operator norm at least

$$
\frac{d-4}{3}\log t-\frac{d-1}{3}\log(27\cdot256)
             -\frac{2(d-1)}3\log 3-\log N.
$$

This follows from the saturated image formula of SC1. For an orthogonal direct sum of any finite number of such targets use the maximum of the $\log N$'s and project to any nonzero component. If that maximum is $o(h(x))$, then the forced loss as a fraction of height is at least $1/4-o(1)$ for $r=2$, and approaches $1/3$ from below by first taking $t$ large and then $r$ large. Here the corresponding upper height estimate follows already from $3H_r\le(3t)^d$. Mixed characters cannot avoid the loss.

There is also a geometric limitation. Let $\pi:Y\to X$ be finite between smooth proper connected curves over an algebraically closed characteristic-zero field. An algebraic map from a positive-degree line $H$ into the trace-dual of $\pi_*\mathcal O_Y$ corresponds to a meromorphic section of $\pi^*H^{-1}$ with poles bounded by the ramification divisor. This is the local inverse-different calculation. If one also requires boundedness on every branch in the normalized permutation coordinates, all these poles disappear and negative degree forces the map to vanish. Without that regularity hypothesis there is no such vanishing argument. For instance $\pi(t)=t^m$ on the projective line and $H=\mathcal O(1)$ give total degree $m-2$ after allowing ramification, so sections exist for $m\ge2$.

The arithmetic obstruction in (2) pertains specifically to the Kummer target. [SC3](central.md) uses a central extension over a genus-one cover to realize the reduced conductor at all three boundary points. A comparison from height to that conductor is a further requirement.
