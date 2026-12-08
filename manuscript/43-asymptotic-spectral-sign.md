# 43 — Asymptotic window instability and a weaker equivalent sign criterion

**Status:** unconditional structural characterization of unrestricted signed Weil positivity in terms of the asymptotic lower edge of the complete window forms, including quantitative necessary instability in its failure cases. No proof of the required lower bound or geometric trace is supplied. Track F0.8. Independent review pending. Strengthens the conditional strictness result of SC4.

## AS1. Setup

Fix a nonzero finite-image representation $\rho$ as in Chapters 17, 22 and 33. Its corrected signed completed divisor is $\mathscr D_\rho=\sum_z m_z[z]$, with discrete support in the closed critical strip $0\le\Re z\le1$, signed real integer multiplicities, reflection invariance under $\tau z=1-\bar z$, and polynomial absolute counting bound. These properties come from the classical meromorphic Artin theory used in RS3, not from Artin holomorphy or GRH.

For $f\in C_c^\infty(\mathbb R)$ put
$$F_f(s)=\int_{\mathbb R} f(t)e^{(s-1/2)t}\,dt,\qquad
Q(f)=\sum_z m_z F_f(z)\overline{F_f(\tau z)}.$$
This is exactly the corrected signed explicit form of RS4. Let $\lambda(L)$ be its lowest self-adjoint window eigenvalue on the interval $(-L/2,L/2)$ from SP3, equivalently the infimum of $Q(f)/\|f\|_2^2$ over nonzero smooth compactly supported tests in that interval. Translation in $t$ leaves the quadratic form unchanged, and $\lambda(L)$ is nonincreasing with $L$.

**Theorem AS1.** If the corrected divisor has nonnegative multiplicities and is supported on the critical line, then
$$
\lambda(L)>0\quad(0<L<\infty),\qquad \lim_{L\to\infty}\lambda(L)=0.
$$
If the divisor has any off-line point $z_0=1/2+b+i\beta$, $b\ne0$, of nonzero signed multiplicity, then for all sufficiently large $L$
$$\lambda(L)\le-C\sqrt L\,\exp(b^2L/16)$$
for some $C>0$ depending on the divisor and chosen point. If all points lie on the critical line but some multiplicity is negative, then $\lambda(L)\le-C L$ for all sufficiently large $L$, for some $C>0$.

In particular the following are equivalent:
1. unrestricted signed positivity (the divisor property in RS4);
2. a uniform finite lower bound on $\lambda(L)$ for all $L$;
3. a sublinear lower bound $\lambda(L)\ge-o(L)$ along some unbounded sequence of positive window lengths.

This equivalence is a new way to formulate the outstanding estimate; it does not establish it.

## AS2. Positive case and negative on-line multiplicity

The strictness on every fixed window in the positive case is SC4. Choose a real $\beta$ not an ordinate of the discrete divisor and a fixed nonzero $\chi\in C_c^\infty(-1/2,1/2)$. For the tests $L^{-1/2}\chi(t/L)e^{-i\beta t}$ the norm is fixed and
$$Q(f_L)=L\sum_\gamma m_\gamma|\widehat\chi(L(\gamma-\beta))|^2,$$
where the line ordinates are denoted by $\gamma$. This tends to zero: discreteness gives a positive distance from $\beta$ to the support, the counting bound is polynomial, and the Fourier transform is Schwartz, so a sufficiently high decay power gives a summable majorant and a factor tending to zero. This proves the limit.

If all points lie on the line and $m_\beta<0$ at one ordinate, take instead $f_L(t)=L^{-1}\chi(t/L)e^{-i\beta t}$ with $\int\chi=1$. The target contribution to the signed sum is exactly $m_\beta$ and all the other terms tend to zero by the same separation and Schwartz bound. The norm squared is $\|\chi\|_2^2/L$. For sufficiently large $L$ the quotient is therefore at most $m_\beta L/(2\|\chi\|_2^2)$, proving the linear instability.

## AS3. An off-line point forces exponential instability on actual compact windows

Replace $z_0$ by its reflection if needed, so $0<b\le1/2$. Let $m=m_{z_0}=m_{\tau z_0}\ne0$. Use finite Lagrange interpolation to choose a polynomial $P(s)$ assigning value one at $z_0$, value $-\operatorname{sign}(m)$ at $\tau z_0$, and zero at all other support points with $|\Im z-\beta|\le1$. This is a finite set by discreteness of the support in the bounded strip.

For $T\ge1$ define the Gaussian transforms
$$
F_T(s)=P(s)\exp\left(T\big((s-1/2-i\beta)^2-b^2\big)\right).
$$
At the two target points the exponential factor is one, so their combined signed contribution is $-2|m|$. Every other point in the indicated horizontal band is killed exactly by the polynomial. Outside the band the squared exponential modulus is at most
$$\exp\left(2T(1/4-(\Im z-\beta)^2-b^2)\right).$$
Using the polynomial growth of the divisor count and of $P$, the absolute signed tail tends to zero exponentially in $T$. In fact the squared norm $\sum_z |m_z||F_T(z)|^2$ in the absolute divisor measure is uniformly bounded in $T$: the target values are fixed and the other terms in the band vanish, while the indicated Gaussian majorant bounds the tail. The reflection preserves this measure. Hence the quadratic sum for $F_T$ tends to $-2|m|$.

We now pass to genuine compactly supported tests with controlled length, not an unspecified cutoff that may grow too fast. The inverse Gaussian formula and integration by parts identify the transform $F_T$ with the smooth function
$$
u_T(t)=e^{-Tb^2}P(1/2-\partial_t)
\left((4\pi T)^{-1/2}e^{-t^2/(4T)-i\beta t}\right).
$$
Plancherel on the critical line gives
$$\|u_T\|_2^2\le C_P T^{-1/2}e^{-2Tb^2},$$
because the line transform equals a fixed polynomial in the frequency times $e^{-T(y-\beta)^2-Tb^2}$; the Gaussian integral after rescaling gives the stated bound for all $T\ge1$. Direct differentiation also gives, for each fixed $j$, a bound
$$
|u_T^{(j)}(t)|\le C_j T^{-1/2}e^{-Tb^2}(1+|t|/T)^{\deg P+j}
e^{-t^2/(4T)}.
$$
The constants may depend on the fixed polynomial and $\beta$, but not on $T$.

Choose a fixed real smooth cutoff $\xi$ equal to one on $[-1,1]$, supported in $(-2,2)$, with $0\le\xi\le1$. Set
$$v_T(t)=\xi(t/(8T))u_T(t).$$
It is supported in the window of length $32T$, and its squared norm is at most the preceding norm bound.

We verify that the cutoff changes the signed quadratic sum by $o(1)$. The omitted function and all its derivatives are supported on $|t|\ge8T$. In the closed critical strip the absolute exponential weight in the transform is at most $e^{|t|/2}$. On this tail
$$-t^2/(4T)+|t|/2\le-t^2/(8T).$$
Together with the explicit derivative bounds and the scaled derivatives of the cutoff, this gives an exponentially small $L^1$ norm for every fixed derivative of the omitted function after weighting by $e^{|t|/2}$. For example absorb any fixed power of $1+|t|/T$ in half the Gaussian bound and integrate the remaining Gaussian tail; its lower limit $8T$ gives $O_j(e^{-cT})$ after increasing constants. When applying derivatives to the weighted function for Fourier integration by parts, the extra factors $\Re s-1/2$ are bounded by $1/2$. Hence the transform difference $F_{v_T}-F_T$ is uniformly $O_j(e^{-cT}(1+|\Im s|)^{-j})$ throughout the strip for any fixed $j$ (the positive constant $c$ can be reduced if necessary). Taking $j$ larger than the polynomial count exponent shows that its squared norm in the absolute divisor measure tends to zero. Cauchy–Schwarz and reflection invariance, with the bounded squared norm of $F_T$ already proved, give convergence of the signed quadratic sums.

For all sufficiently large $T$ we therefore have $Q(v_T)\le-|m|$ and $v_T\ne0$. Its Rayleigh quotient on length $32T$ is at most
$$-\frac{|m|}{C_P}\sqrt T\,e^{2Tb^2}.$$
Putting $T=L/32$ proves the exponential bound of AS1 for all sufficiently large real $L$. This proof does not assume that the chosen point has maximal distance from the critical line; the interpolation and Gaussian frequency localization control every other point, including points farther from the line.

## AS4. Consequence and limitation

The three cases exhaust the corrected signed divisor possibilities. The positive case gives a nonnegative (indeed strictly positive finite-window) lower bound. Either failure case contradicts any lower bound sublinear in $L$ on an unbounded sequence. This proves the equivalences in AS1. In particular an independent estimate uniform in support length, even one with a fixed negative additive constant times $\|f\|^2$, would suffice for the analytic cornerstone. An exact finite-window sign test is not necessary for such a structural proof.

The constant in the instability bound depends on the unknown bad point and divisor data, so it is not an explicit uniform height bound on hypothetical first failures. The classical formula and the signed divisor hypotheses remain essential. Nothing in this theorem provides the required sublinear lower bound: the existing absolute prime penalties in Chapters 22 and 39 can grow exponentially with the window length. An independently proved joint cancellation or geometric pairing is still necessary. No proof of Artin holomorphy or ERH is claimed.
