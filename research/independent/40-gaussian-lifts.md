# IR38 — Small integral Hodge lifts at every interior shape, with no deep prime

**BN-07.** We work on the semistable rational Frey family with the integral lattice and physical norm of [AHE1–2](../arithmetic-hodge-extension/01-integral-weierstrass-lift-and-certified-size.md), [AHE14](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fe71dd9a85feb4555cd7dfcdb8b4047f8706126f/research/arithmetic-hodge-extension/07-frey-shadow-grid-and-certified-density.md) and [IR30](32-cubic-hodge-obstruction.md). A Gaussian integer supplies both a Pythagorean triple and a lift. The two exponents in the construction control the prime divisors of the two legs and the hypotenuse separately. The direction of the Gaussian integer controls the real Hodge projection.

## Theorem

Fix any real number $0<t_*<1$ and any real function $\Psi(h)\to+\infty$. There are primitive positive gaps $L+R=H$ with semistable curves $E:y^2=x(x+L)(x-R)$ over $\mathbb Q$, Faltings heights $h=h_F(E)\to\infty$ and specified integral primitive lifts of the truncated ordinary extension $U_E$ with

$$
 \boxed{\quad L/H\longrightarrow t_*,\qquad
 s(U_E)\le \log S_{\rm lift}\le -h/\Psi(h),\qquad
 \max_p\frac{v_p(LRH)\log p}{\log H}\longrightarrow0 .\quad}
 \tag{1}
$$

The maximum includes primes varying with the curve. Simultaneously,

* $v_2(LRH)=8$, $v_3(LRH)=v_5(LRH)=2$. Every fixed prime $p\ge7$ is eventually a prime of good reduction.
* **Each** of the three disjoint prime supports grows in cardinality. The conductor satisfies $N_E\le H^{1+o(1)}$, and the specified reduced shadow denominator is $H^{1-o(1)}$.
* The pairs $(L/H,u/H)$ of shape and specified shadow eventually avoid every fixed proper algebraic subset of the plane. Section 5 gives an explicit bound for a polynomial relation of limited degree.

Thus for **any** proposed uniform loss $\rho(h)=o(h)$ we can arrange $s(U_E)+|\rho(h)|\to-\infty$ with all these restrictions. Take, for instance, $\Psi(h)=\sqrt{h/(1+|\rho(h)|)}$ for positive $h$. This concerns uniform bounds with a prescribed error depending on height. The displayed lifts themselves have $-\log S_{\rm lift}=o(h)$. We do not obtain a positive limiting linear loss under all the restrictions, determine the minimizing lifts, or contradict any proposed abc or Szpiro bound.

There is also a fixed-cap statement. For every fixed $\eta>0$, finite prime cutoff $J_0$ and open shape interval inside $(0,1)$, there is some $c>0$ and an unbounded family in the interval with $s(U_E)\le -c h$, the maximum in (1) at most $\eta$, the same valuations at $2,3,5$ and good reduction at all $7\le p\le J_0$.

## 1. The curve and lift

Take $J\ge5$ and a squarefree product $r$ of odd primes greater than $J$. Let $P$ be its largest prime factor. Put

$$
 k=2r,\quad a=P^n,\quad A=a^r,\quad B=b^r,\quad
 x=B/A,\quad D=(A^2+B^2)/2 ,
$$

where $b$ is a positive odd integer prime to $P$. Require $b\equiv17a\bmod32$. Write

$$
 W=\frac{(A+iB)^2}2=\frac{A^2-B^2}{2}+iAB,\qquad
 Y+iX=W^r,\qquad L=X^2,\quad R=Y^2,\quad H=D^k.
 \tag{2}
$$

The norm identity gives $L+R=H$. We have $v_2(B-A)=4$ and $v_2(B+A)=1$ since $r$ is odd. The real part of $W$ has valuation four, its imaginary part is odd, and $r$ is odd. Expanding $W^r$ gives $v_2(Y)=4$ and $X$ odd. In particular neither component is zero. At an odd prime dividing $D$, the two conjugates $A\pm iB$ reduce to one zero and one nonzero element at any prime above it, since $A,B$ are coprime. Thus such a prime divides neither $X$ nor $Y$. This proves primitivity.

Use the same change of variables as in IR30 §1. The global minimal equation and its invariants are

$$
 \begin{split}
 \mathcal Y^2+\mathcal X\mathcal Y&=\mathcal X^3+
       \frac{L-R-1}{4}\mathcal X^2-\frac{LR}{16}\mathcal X,\\
 c_4&=L^2+LR+R^2,\qquad
 \Delta_{\min}=(LRH)^2/2^8,\qquad N_E=\operatorname{rad}(LRH).
 \end{split}
$$

Indeed $L\equiv1\bmod4$, $v_2(R)=8$ and $c_4$ is a unit at every prime of the discriminant. All bad primes are multiplicative.

Take raw splitting coefficient and shadow numerator

$$
          m_0=x XY,\qquad u=L-m_0=X(X-xY).
 \tag{3}
$$

The binomial expansion gives $AB\mid X$. More precisely,

$$
                  v_P(X)=v_P(A)+1.
 \tag{4}
$$

In $2^{-r}\operatorname{Im}((A+iB)^k)$ the term linear in $A$ has this valuation since $k=2r$, and all higher odd powers have larger valuation. Consequently $m_0\in\mathbb Z$, every odd prime dividing $XY$ divides $m_0$, and $v_2(m_0)=4$. At each odd prime of $D$ use

$$
 AX-BY=\operatorname{Im}((A-iB)(Y+iX))
       =2^{1-r}D\operatorname{Im}((A+iB)^{k-1}),
$$

where the last imaginary part is a unit there by the same two-conjugate argument. Hence $\gcd(u,H)=D$ exactly. We obtain the reduced denominator

$$
                            Q=D^{k-1}=H^{1-1/k}.
 \tag{5}
$$

These checks give an actual integral primitive lift. In the minimal chart its coefficient is $m_0/4$. The raw node has abscissa zero at odd primes of $XY$ and $-L$ at odd primes of $D$. Thus $m_0$ plus the raw abscissa vanishes modulo every such prime. At two the minimal node is $(0,0)$ and the minimal coefficient is even. This verifies the reduced nodal conditions of AHE1 including the dyadic factor.

There is a useful saving in the conductor estimate. Since $P\mid X/(AB)$ by (4), all primes of $A$ are still present in that quotient. Thus

$$
 N_E\le\frac{|XY|D}{AB}\operatorname{rad}(b)
       \ \le\ \frac{H}4 (x+x^{-1})\,b .
 \tag{6}
$$

## 2. Bounded valuations at the fixed primes

All the following conditions define one progression for $b$ with modulus $M$ independent of $n$. We can use $b\equiv1\bmod P$, the congruence modulo $32$ already prescribed and $b\equiv a+q\bmod q^2$ for $q=3,5$. For those two primes $v_q(A-B)=1$ and $A+B$ is a unit. Thus $v_q(\operatorname{Re} W)=1$, while $q\nmid rAB$. Expanding the real part of $W^r$ gives $v_q(Y)=1$ and hence $v_q(LRH)=2$.

For each prime $7\le q\le J$, the norm-one group of $\mathbb F_q[i]$ has order $q-\chi_q(-1)$ and is cyclic. Here $i^2=-1$, $\chi_q$ is the quadratic character, and the algebra is a product of two fields in the split case. The order follows from the kernel of the norm in the nonsplit case and from the two reciprocal coordinates in the split case. It is at least eight and prime to $r$, since every prime factor of $q\pm1$ is at most $q$. Choose a generator $\xi$. Then

$$
 y=\frac{\xi-1}{i(\xi+1)}\in\mathbb F_q^\times,\qquad
 \frac{1+iy}{1-iy}=\xi .
$$

Indeed conjugation fixes $y$, and both $1\pm iy$ are invertible. Impose $b/a\equiv y^{1/r}\bmod q$, possible since $\gcd(r,q-1)=1$. This gives $q\nmid D$ and $q\nmid XY$, since the latter divisibility would imply $\xi^{2k}=1$, impossible as $2k=4r$. The Chinese remainder theorem proves the claim on a single progression.

## 3. No prime carries a fixed fraction

We use Euler's totient $\varphi$. For ordinary integers or Gaussian integers $U,V$, an odd rational prime $p$ and a prime of the corresponding ring above $p$ where $U,V$ are units, let $d$ be the order of $U/V$ in the residue field. If $d\mid m$ and $U^m\ne V^m$, then with $v(p)=1$

$$
 v(U^m-V^m)\log p
 \le 2\varphi(m)\log(|U|+|V|)+\log m .
 \tag{7}
$$

The power $U^d-V^d$ has the same valuation as its homogeneous cyclotomic factor $\Phi_d(U,V)$, since no smaller divisor of $d$ contributes. This factor has complex absolute value at most $(|U|+|V|)^{\varphi(d)}$. Taking its norm costs at most a factor two in the logarithm. Odd primes are unramified in $\mathbb Z[i]$. The binomial expansion for lifting the exponent adds $v_p(m/d)$, and $\varphi(d)\le\varphi(m)$ for $d\mid m$.

For odd $p\mid XY$, both $A\pm iB$ are units at primes over $p$, and

$$
             (A+iB)^{2k}-(A-iB)^{2k}=2^{2r}\,4i XY .
$$

Formula (7) for $m=2k$ bounds the contribution to $\log(LR)$ at any such $p$ by $4\varphi(2k)\log(2\sqrt{2D})+2\log(2k)$. For every odd $p\mid D$, use $a^{4r}-b^{4r}$, divisible by $D$ and nonzero since $a\ne b$. Formula (7) gives

$$
     v_p(H)\log p\le k\big(2\varphi(4r)\log(a+b)+\log(4r)\big).
$$

Choose the product defining $r$ for each $J$ sufficiently long that $\varphi(r)/r\le1/J$. This is possible by divergence of the sum of the reciprocals of the primes. Since $\varphi(2k)=\varphi(4r)=2\varphi(r)$, both bounds are $o(\log H)$ as $J\to\infty$ and $n$ tends to infinity sufficiently rapidly, provided $b/a$ stays bounded above and below by positive constants. Section 4 ensures this last condition. The contribution at two is constant.

## 4. Finding a small lift at an arbitrary real shape

Use the functions $K,E,g,f,w$ of IR30 §2, with the squared-modulus parameter. In particular $g=1-E/K$, $w=\pi/(4K(t)K(1-t))$, $f=g+w$, and $f(1-t)=1-f(t)$. AHE14 and the Legendre relation give

$$
 f'(t)=\frac12+\frac{(f(t)-t)^2+w(t)^2}{2t(1-t)},\qquad
                   0<w(t)<\min(f(t),1-f(t)).
$$

The strict inequalities follow from $g>0$ and reflection. In particular

$$
 b_0(t)=\frac{f(t)-t}{\sqrt{t(1-t)}},\qquad
 b_0'(t)=\frac{w(t)^2-f(t)(1-f(t))}{2(t(1-t))^{3/2}}<0 .
 \tag{8}
$$

The signed ratio $b_0$ vanishes at $1/2$. This gives a simple real solution in every requested shape range.

Indeed, set $\theta=\arctan x$. In the notation of (2)–(3),

$$
 t(x)=L/H=\sin^2(k\theta),\qquad
 z(x)=u/H=t(x)-x\sin(k\theta)\cos(k\theta).
 \tag{9}
$$

The physical norm and height in IR30 (2) are

$$
 S_{\rm lift}=\frac{|f(t(x))-z(x)|}{w(t(x))},\qquad
 h=\tfrac12\log H+O(1)
 \tag{10}
$$

on compact interior shape intervals. Let $\sigma=-1$ if $t_*\le1/2$ and $\sigma=1$ otherwise, and put $x_*=-\sigma b_0(t_*)\ge0$. There is an analytic function $T(x)$ near $x_*$ with $T(x_*)=t_*$ and $b_0(T(x))=-\sigma x$, by (8). For large $k$ choose $x_k>0$ with

$$
               k\arctan x_k-\sigma\arcsin\sqrt{T(x_k)}
                              \ \in\ \pi\mathbb Z .
 \tag{11}
$$

The derivative of the left side in a fixed small neighborhood is bounded above and below by positive multiples of $k$. For $x_*>0$ choose the closest multiple of $\pi$ to the value at $x_*$. This gives $x_k=x_*+O(1/k)$. For $x_*=0$ the left side at zero is $\pi/4$. Choose $\pi$ as the target to get $x_k\asymp1/k$. In either case $t(x_k)=T(x_k)\to t_*$ and the product of the sine and cosine at $x_k$ has sign $\sigma$. Consequently $f(t(x_k))=z(x_k)$.

For $|x-x_k|=o(1/k)$ the sign stays fixed, and

$$
 f(t(x))-z(x)=\sqrt{t(x)(1-t(x))}\,(b_0(t(x))+\sigma x).
$$

The derivative of the parenthesis has absolute value comparable to $k$ by (8) and $t'(x)=2k\sin(k\theta)\cos(k\theta)/(1+x^2)$. The sign is constant there for large $k$. Hence

$$
                         S_{\rm lift}\asymp k |x-x_k| .
 \tag{12}
$$

For fixed $J,r$ increase $n$ and choose $b$ in the progression of §2 with

$$
                      M\le b-a x_k^{1/r}<2M .
$$

Since $x_k^{1/r}$ stays bounded above and below, the mean value theorem gives $|x-x_k|\asymp r x_k M/a$ when $r M/a$ is small enough. We can make $n$ so large at each step that $k r M/a\to0$, $\log(k r M)=o(\log a)$ and $\Psi(h)\ge 2kr$. Indeed $h\to\infty$ for fixed $J,r$ and the estimates give

$$
 \log H=2kr\log a+O(k),\qquad
 -\log S_{\rm lift}=(1+o(1))\log a=(1+o(1))\frac h{kr}.
 \tag{13}
$$

Equations (5)–(7) and (10)–(13) prove (1) and the additional arithmetic assertions. Each gap has logarithm $(1+o(1))\log H$, so (1) forces every support to grow. For the fixed-cap assertion choose $t_*$ strictly inside the given interval, take $J\ge J_0$ sufficiently large and then take a sufficiently long product $r$. Now **fix** these choices and let $n$ tend to infinity. The shape approaches $T(x_k)$ in the interval, the bounds of §3 give the prescribed cap, and (13) gives the asserted estimate with $c=1/(2kr)$.

## 5. Escape from fixed algebraic relations

Put $v=x^2$ and write $(1+i x)^k=C(v)+ix\,D_1(v)$ with integral polynomials. Formula (9) gives

$$
 t=\frac{vD_1^2}{(1+v)^k},\qquad
 z=\frac{vD_1^2-vC D_1}{(1+v)^k},\qquad
 v=\frac{(z-t)^2}{t(1-t)}.
 \tag{14}
$$

The first rational function has degree $k$, since $D_1(-1)=2^{k-1}$. A general value of $t$ therefore has $k$ distinct preimages giving $k$ distinct values of $z$ by the last equality. Consequently a nonzero polynomial $F(t,z)\in\mathbb Z[t,z]$ of total degree $d<k$ does not vanish identically on this parametrization.

Substitute (14) and multiply by $(1+v)^{kd}$. The resulting nonzero integral polynomial has coefficient sum in absolute values at most $\|F\|_1\,2^{(2k+1)d}$, by the binomial theorem and submultiplicativity. If the proposed relation holds at the constructed point, its rational root $v=B^2/A^2$ forces

$$
                    2\log A\le\log\|F\|_1+(2k+1)d\log 2 .
 \tag{15}
$$

Indeed $A^2$ divides the leading coefficient by coprimality. But $2\log A=k\log a$, so (15) is impossible eventually for each fixed $F$. For a complex polynomial, expanding its finitely many coefficients in a basis of their rational span reduces vanishing at a rational point to rational polynomial equations. This proves the claimed escape even along the individual sequence in (1).

The [checkpoint](../../checkpoints/CP-IR38-gaussian-lifts.md) records exact model and interval tests. The conclusion concerns the size of the actual integral extension on this family. Uniform separation on a smaller family selected by a stringent conductor condition, and the independent arithmetic degree bound, remain open.
