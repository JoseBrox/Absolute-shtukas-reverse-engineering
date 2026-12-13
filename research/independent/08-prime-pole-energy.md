# IR7 — A first-prime energy criterion for signed positivity

BN-10, F0.8. Fix a nonzero finite-image complex representation $\rho$ of the absolute Galois group of $\mathbf Q$ as in RS3–4. Let $G$ be its image, $\chi$ its character, $b=\dim V^G$, and

$$
\nu=\frac{1}{|G|}\sum_{g\in G}\chi(g^2).
$$

This mean is real, since conjugation replaces $g^2$ by $g^{-2}$ and inversion permutes $G$. Write $\mathscr D_\rho=\sum_z m_z[z]$ for the corrected signed completed divisor of RS4, including every remaining pole with negative multiplicity. We use its polynomial absolute counting bound, support in $0\le\Re z\le1$, and invariance under $z\mapsto1-\bar z$. [RS3–4](../../manuscript/17-ramified-spectral.md#rs3-completed-artin-functions-and-the-signed-explicit-formula) · [AS1](../../manuscript/43-asymptotic-spectral-sign.md#as1-setup)

## The first-prime statistic

Fix a real even $W\in C_c^\infty(\mathbf R)$ supported in $[-1,1]$, with $W\ge0$, such that the centered transform

$$
w(s)=\int_{\mathbf R}W(x)e^{(s-1/2)x}\,dx
$$

has no zeros in the closed critical strip and is positive on the critical line. A construction is given below. For $t>0$ form the signed expression

$$
P(t)=b w(1)e^{t/2}
-\sum_{p\text{ unramified}}\frac{\log p}{\sqrt p}\,\chi(\operatorname{Frob}_p)W(\log p-t)
-\frac{\nu}{2} w(1/2).
$$

Use $P(-t)=\overline{P(t)}$ and the real part of the displayed expression at zero. Each value uses only first powers of unramified primes, the expected pole term, and the specified constant. For $T>0$ set $k_T(t)=(1-|t|/T)_+$, and define the real transform and its negative energy by

$$
Y_T(y)=\int_{\mathbf R} k_T(t)P(t)e^{-iyt}\,dt,
\qquad
E_T=\frac1T\int_{\mathbf R}[Y_T(y)]_-^2\,\frac{dy}{2\pi},
\qquad [x]_- =\max(0,-x).
$$

Let $\mathcal P_+$ consist of the trigonometric polynomials $\sum_{j=1}^n c_j e^{i\gamma_j t}$ with $\gamma_j\in\mathbf R$ and $c_j\ge0$, including the zero polynomial. Allow independent choices at each $T$ and put

$$
D_T=\inf_{S\in\mathcal P_+}\left(\frac1T\int_{-T}^T k_T(t)^2|P(t)-S(t)|^2\,dt\right)^{1/2}.
$$

**Theorem.** Let $B=\sup_{m_z\ne0}|\Re z-1/2|$, with $B=0$ for the empty corrected divisor. The two statistics have exact exponential rate

$$
\lim_{T\to\infty}\frac{\log(1+E_T)}{T}
=\lim_{T\to\infty}\frac{\log(1+D_T^2)}{T}=2B.
$$

If the corrected divisor lies on the critical line, write $m_\gamma=m_{1/2+i\gamma}$, joining contributions at each point. Then

$$
\lim_{T\to\infty}E_T=\lim_{T\to\infty}D_T^2
=\frac23\sum_{m_\gamma<0}m_\gamma^2\,w(1/2+i\gamma)^2.
$$

The line limit is zero when all multiplicities are nonnegative and strictly positive when a negative multiplicity is present. If a point lies off the line, $B>0$ and both statistics grow exponentially. Thus $\liminf E_T=0$ and $\liminf D_T^2=0$ are each equivalent to the full signed positivity in RS4 and AS1 for the fixed representation.

## The compact test and the square-prime term

For $j\ge1$, take the probability density proportional to $e^x1_{[0,2^{-j}]}(x)$. The infinite convolution is a probability measure supported in $[0,1]$, the law of the sum of independent variables with those densities. Its centered transform $h(s)$ is the product of the transforms of those densities. The $j$th factor differs from $1$ by $O_K(2^{-j})$ on any compact set $K$ of complex $s$. Its numerator is $e^{(s+1/2)2^{-j}}-1$ and its denominator is a nonzero normalization times $s+1/2$, so the factor has no zeros on $0\le\Re s\le1$. The product therefore has no zeros there. For each fixed number of initial factors, each of them is $O_j((1+|\Im s|)^{-1})$ in this strip, and the remaining product is bounded there by the sum-of-support-lengths bound on the exponential weights. This gives rapid Fourier decay, so the measure has a smooth density $\phi$. Set $W=\phi*\check\phi$ with $\check\phi(x)=\phi(-x)$. It is even and nonnegative, with $w(s)=h(s)h(1-s)$ and $w(1/2+iy)=|h(1/2+iy)|^2>0$. This also gives $w(1/2)=1$ for this particular choice.

The smoothed signed divisor transform

$$
C(t)=\sum_z m_z w(z)e^{(z-1/2)t}
$$

converges absolutely and locally uniformly, with $|C(t)|\ll_{\rho,W} e^{B|t|}$. The equality $w(1-\bar z)=\overline{w(z)}$ and divisor reflection imply $C(-t)=\overline{C(t)}$. Applying RS3 to $g(x)=W(x-t)$ gives $C(t)$ after adding the two expected-pole corrections in RS4. The conductor term is supported on $|t|\le1$. Shift both gamma integrals to the critical line. Rapid vertical decay of $w$ justifies the shift, and the resulting gamma multipliers times $w$ are integrable. The two oscillatory integrals tend to zero by the Riemann–Lebesgue lemma. Since $w(0)=w(1)$, the pole correction is $b w(1)(e^{t/2}+e^{-t/2})$. Its decaying term tends to zero as $t\to+\infty$. [RS3–4](../../manuscript/17-ramified-spectral.md#rs3-completed-artin-functions-and-the-signed-explicit-formula) · [SP1](../../manuscript/22-effective-spectral-reduction.md#sp1-a-quantitative-fourier-multiplier-bound)

For $t>1$, all negative shifts in RS3 vanish. The first powers at ramified primes eventually vanish, and the finitely many ramified square terms do as well. The contribution with powers $j\ge3$ is $O_\rho((1+t)^2e^{-t/6})$. Indeed $p^j$ is restricted to $[e^{t-1},e^{t+1}]$, so $p^{-j/2}\le e^{-(t-1)/2}$ and $\log p\le(t+1)/j$. There are at most $e^{(t+1)/j}$ primes for a given $j$ and $O(1+t)$ possible $j$. The unramified square-prime term is

$$
\sum_{p\text{ unramified}}\frac{\log p}{p}\,\chi(\operatorname{Frob}_p^2)W(2\log p-t).
$$

Classical Chebotarev in its natural-density form and the prime number theorem give

$$
\sum_{p\le x,\ p\text{ unramified}} (\log p)\chi(\operatorname{Frob}_p^2)=\nu x+o(x).
$$

Indeed, apply Chebotarev to each conjugacy class in the fixed splitting field of $\rho$, then partial summation to its prime count. For the square-prime term, integrate this weighted summatory function against the derivative of $x^{-1}W(2\log x-t)$. The derivative is $O_W(x^{-2})$ on $[e^{(t-1)/2},e^{(t+1)/2}]$ and the interval has fixed logarithmic length, so the $o(x)$ remainder contributes $o(1)$. The main term is $\nu\int W(2\log x-t)\,dx/x=\nu w(1/2)/2$. [Chebotarev in natural density, Sutherland, Lecture 25, Theorem 25.9 and Remark 25.12](https://math.mit.edu/classes/18.785/2015fa/LectureNotes25.pdf#page=7)

Together these identities give

$$
C(t)=P(t)+o(1)\quad(t\to+\infty),
$$

with locally bounded difference and the corresponding relation at negative times by Hermitian symmetry. The square-prime constant is essential when the zero-frequency component is tested. For the transform $F_T$ and energy $E_T(C)$ defined by using $C$ in place of $P$, Plancherel and the one-Lipschitz property of the negative part give

$$
\left|\sqrt{E_T}-\sqrt{E_T(C)}\right|
\le\left(\frac1T\int_{-T}^T k_T(t)^2|P(t)-C(t)|^2\,dt\right)^{1/2}=o(1).
$$

## The critical-line limit

Assume the divisor lies on the line. Set $a_\gamma=m_\gamma w(1/2+i\gamma)$, so $\sum_\gamma|a_\gamma|<\infty$ and $C(t)=\sum_\gamma a_\gamma e^{i\gamma t}$. The transform of $k_T$ is the nonnegative kernel

$$
K_T(y)=T\operatorname{sinc}^2(Ty/2),\qquad
\operatorname{sinc}(x)=\frac{\sin x}{x},\quad \operatorname{sinc}(0)=1.
$$

Its squared norm in $L^2(dy/(2\pi T))$ is $2/3$, by Plancherel and the integral of $k_T^2$. For any finite set of distinct ordinates, choose disjoint fixed neighborhoods of them. The scaled $L^2$ norm of $K_T(y-\gamma)$ outside the neighborhood of $\gamma$ tends to zero by rescaling and the integrability of $\operatorname{sinc}^4$. On replacing the finitely many kernels by their restrictions to those neighborhoods, the negative part of the sum consists precisely of the restricted kernels with negative coefficients. The Lipschitz bound for the negative part and the fixed kernel norm therefore give the energy limit $\frac23\sum_{a_\gamma<0}a_\gamma^2$ for the finite sum. For the infinite sum the scaled $L^2$ norm of any omitted tail is at most $\sqrt{2/3}\sum_{\gamma\text{ omitted}}|a_\gamma|$ uniformly in $T$. Approximation by finite sums proves the asserted limit for $E_T(C)$, and hence for $E_T$. The strict positivity of $w$ at every line ordinate preserves the sign of each multiplicity.

## The exact off-line rate

The bound on $C$ and the locally bounded difference $P-C=o(1)$ at infinity give $|P(t)|\ll_{\rho,W}1+e^{B|t|}$. By Plancherel, $E_T\le\|k_T P\|_2^2/T\ll_{\rho,W}e^{2BT}$. It follows that the upper logarithmic rate is at most $2B$. The same upper bound holds for $D_T^2$ by taking the zero polynomial.

The function $F_T$ is real by the Hermitian symmetry of $C$. Let $G(y)=(1+y^2)^{-1}$. Its inverse transform in our convention is $e^{-|t|}/2$. Consequently

$$
\left|\int_{\mathbf R}F_T(y)G(y)\,\frac{dy}{2\pi}\right|
\le \frac12\int_{\mathbf R}|C(t)|e^{-|t|}\,dt\ll_\rho 1.
$$

Since $|F_T|=F_T+2[F_T]_-$, Cauchy–Schwarz gives

$$
\int_{\mathbf R}|F_T(y)|G(y)\,\frac{dy}{2\pi}\ll_\rho 1+\sqrt{T E_T(C)}.
\tag{IR7.1}
$$

Fix $0<\varepsilon<1/2$. Take a smooth time test $q$ supported inside $(0,T)$ where $k_T\ge\varepsilon/2$, and set $\psi=q/k_T$ there, extended by zero. Bilinear Plancherel expresses $\int C(t)q(t)\,dt$ as $\int F_T(y)\widehat\psi(-y)\,dy/(2\pi)$. For $T\ge2$, two integrations by parts give

$$
|\widehat\psi(y)|\ll_\varepsilon G(y)\bigl(\|q\|_1+\|q'\|_1+\|q''\|_1\bigr).
$$

Here $k_T$ is affine on the support and its reciprocal and first two derivatives are bounded in terms of $\varepsilon$. Use the $L^1$ bound directly for $|y|\le1$. Thus (IR7.1) bounds the pairing with every such test whose indicated norms are bounded.

Choose a point $z_0=1/2+b_0+i\beta$ with $b_0>0$ and $m_{z_0}\ne0$, using reflection if needed. Set $a=1-\varepsilon$, $\delta=\varepsilon^2/1024$ and $u=\delta T$. Fix $R$ with $\delta R^2\ge2$ and let $A(s)$ be an interpolation polynomial taking value $1$ at $z_0$ and zero at all other divisor points with $|\Im z-\beta|\le R$. This finite set includes the reflected point. Choose a smooth real cutoff $\xi$ equal to one on $[-1,1]$ and compactly supported in $(-2,2)$. Define

$$
q_T(t)=\xi\left(\frac{t-aT}{\varepsilon T/4}\right) A(1/2-\partial_t)
\left((4\pi u)^{-1/2}e^{-(t-aT)^2/(4u)-i\beta(t-aT)}\right).
$$

Its support is inside $((1-3\varepsilon/2)T,(1-\varepsilon/2)T)$, so $k_T\ge\varepsilon/2$ there. For $u\ge1$ the $L^1$ norms up to two derivatives are bounded uniformly in $T$, by differentiating the normalized Gaussian and the cutoff with $\varepsilon,\beta,A$ fixed. The uncut centered transform is

$$
A(s)\exp\left(aT(s-1/2)+u(s-1/2-i\beta)^2\right).
$$

The Gaussian makes the pairing with $C$ absolutely convergent, and the transform gives the weighted divisor sum. At $z_0$ it contributes $m_{z_0}w(z_0)e^{aT(b_0+i\beta)+\delta T b_0^2}$. The other points in the band vanish by interpolation. Outside the band the real part of the exponent is at most $T(1/2+\delta/4-\delta R^2)<-T$. The rapid decay of $w$ absorbs the fixed polynomial and divisor count, so this tail is $O(e^{-T})$.

Write $x=t-aT$. The cutoff changes the pairing only at $|x|\ge\varepsilon T/4$. There $|x|\ge8u$ and $x^2/(16u)\ge4T$, so

$$
-\frac{x^2}{4u}+\frac{|x|}{2}+\frac{aT}{2}
\le -\frac{x^2}{8u}-4T+\frac{aT}{2}
\le -\frac{x^2}{8u}-T.
$$

With $|C(t)|\ll_{\rho,W}e^{|t|/2}$, this bounds the omitted pairing by $o(1)$ after integrating the Gaussian and its fixed polynomial factors. Hence

$$
\int_{\mathbf R} C(t)q_T(t)\,dt
=m_{z_0}w(z_0)e^{aT(b_0+i\beta)+\delta T b_0^2}+o(1).
$$

The coefficient is nonzero by the construction of $W$. Apply the test bound from (IR7.1) to obtain $E_T(C)\gg_{\rho,W,z_0,\varepsilon}e^{2T(a b_0+\delta b_0^2)}/T$ for all sufficiently large $T$. The $o(1)$ difference of square roots transfers this bound to $E_T$ after adjusting its positive constant. In particular

$$
\liminf_{T\to\infty}\frac{\log(1+E_T)}{T}\ge2(1-\varepsilon)b_0.
$$

Let $\varepsilon\downarrow0$ for each chosen point and then take the supremum of $b_0$. Attainment of the supremum is unnecessary. This proves the matching rate $2B$ whenever $B>0$. The line limit already proves rate zero when $B=0$. [AS3, compact Gaussian localization](../../manuscript/43-asymptotic-spectral-sign.md#as3-an-off-line-point-forces-exponential-instability-on-actual-compact-windows)

## An equivalent approximation target

For every $S\in\mathcal P_+$ the transform $\widehat{k_TS}$ is a nonnegative sum of translates of $K_T$. The pointwise negative-part bound and Plancherel show $D_T^2\ge E_T$. This gives the matching lower logarithmic rate for $D_T^2$ when combined with the upper bound proved above.

In the line case, approximate the sum over positive coefficients $\sum_{a_\gamma>0}a_\gamma e^{i\gamma t}$ by finite truncations. The normalized tapered time norm of the omitted positive tail is at most $\sqrt{2/3}$ times its absolute coefficient sum. The sum over negative coefficients $\sum_{a_\gamma<0}a_\gamma e^{i\gamma t}$ has limiting squared tapered norm $\frac23\sum_{a_\gamma<0}a_\gamma^2$. For finite sums this follows from rescaling $t=T v$ and the Riemann–Lebesgue lemma on the weighted cross terms at distinct frequencies. The same absolute-tail bound proves the limit for the full series. The tapered norm of $P-C$ is $o(1)$, so the positive truncations give the matching upper bound on the limit of $D_T^2$. In particular, a mean-square approximation of $P$ by such polynomials with $\|P-S\|_{L^2(-T,T)}=o(\sqrt T)$ along unbounded $T$ would suffice for the complete signed positivity of $\rho$.

The expected pole term of the trivial summands remains explicit in $P$, and the negative-energy calculation detects any remaining pole on the line. PL1–3 conditionally exclude off-line Artin singularities from a one-sided estimate for the regular representation of a splitting field. The criterion here also includes critical-line polar mass. MA1 estimates a modulation average of the complete form. Here the representation and $W$ are held fixed, and the negative part is taken before the energy integral. Establishing $\liminf E_T=0$ from the prime data, or identifying the genuine geometric trace, remains open. [PL1–3](../../manuscript/61-prime-sum-landau-transfer.md) · [MA1](../../manuscript/60-fixed-representation-modulation-average.md)

**Status.** Proved here as an unconditional equivalence for one fixed representation, with independent review pending. The analytic inputs are the classical signed explicit formula and qualitative Chebotarev for a fixed field. The exact line mass and off-line exponential rate describe the possible outcomes of the proposed estimate.
