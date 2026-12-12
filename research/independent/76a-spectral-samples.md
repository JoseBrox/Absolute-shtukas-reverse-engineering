# IR74a — The exponential rate of failure of sampled Weil positivity

**F0.8, BN-10.** This note uses the classical meromorphic Artin formula and signed divisor of [RS3–4](../../manuscript/17-ramified-spectral.md), the window conventions of [SP3](../../manuscript/22-effective-spectral-reduction.md) and the [oriented q-Witt degrees](76-oriented-degrees.md). It sharpens the instability conclusion of [AS1](../../manuscript/43-asymptotic-spectral-sign.md) and replaces the unrestricted family of tests in the criterion by a fixed shape and a finite list of frequencies at each integer scale. There is no proof of the required lower bound.

## 1. The test

Fix a nonzero finite-image representation $\rho$ of $G_{\mathbf Q}$, with trivial multiplicity $b$. Write its corrected signed completed divisor in centered coordinates as

$$
\mathscr D_\rho=\sum_z m_z[1/2+z],\qquad
  |\Re z|\le1/2,\qquad m_{-\bar z}=m_z.
$$

Use only the support with nonzero net multiplicity. By RS3,

$$
\sum_z |m_z|(1+|z|)^{-2}<\infty .                                \tag{1}
$$

The two expected poles per trivial summand have already been corrected. All other poles still have negative multiplicity.

Let $h=\log 2$ and set

$$
\begin{aligned}
a(t)&=\sqrt 2 e^{-t}\mathbf 1_{[0,h]}(t),\\
w(t)&=(a*\widetilde a)(t)
          =(e^{-|t|}-e^{|t|-2h})_+,\\
W(z)&=\int_{\mathbf R} w(t)e^{zt}\,dt
   =2\frac{(1-e^{-h+hz})(1-e^{-h-hz})}{1-z^2}.
\end{aligned}                                                      \tag{2}
$$

In particular $W$ has **no zero on the closed strip** $|\Re z|\le1/2$, and $W(i\gamma)>0$ for every real $\gamma$. Write $\Lambda_\rho(n)$ here for the finite logarithmic derivative coefficients, zero outside prime powers and equal to $\log p\,\operatorname{tr}(\operatorname{Frob}_v^k\mid V_\rho^{I_v})$ at $p^k$. To express the test exclusively in terms of normalized degree losses and $b$, use (17) of the oriented note,

$$
\Lambda_\rho(n)=n\big(D_\rho(M(n))-D_\rho(M(n-1))\big),\qquad n\ge2 .
$$

For $u\ge0$ put

$$
T_\rho(u)
 = b W(1/2)(e^{u/2}+e^{-u/2})-
    \sum_{n\ge2}\frac{\Lambda_\rho(n)}{\sqrt n}\,w(u-\log n).
                                                                    \tag{3}
$$

This only samples $e^u/2\le n\le2e^u$. Choose any real sequence $R_N\ge1$ tending to infinity, for example $R_N=\sqrt{\log(2+N)}$. For each integer $N\ge2$ take

$$
\theta_{N,m}=\frac{m}{N R_N},\qquad |m|\le N R_N^2,\quad m\in\mathbf Z,
\qquad
H_{N,m}=\frac2N\Re\int_0^N(1-u/N)e^{-i\theta_{N,m}u}T_\rho(u)\,du.
                                                                    \tag{4}
$$

In particular the number of frequencies can be $O(N\log N)$ or grow more slowly relative to $N\log N$. This counts frequencies only. Each scalar can involve prime powers up to $2e^N$. All the integrals in (4) are elementary, by splitting at the translates of $0,\pm h$ by $\log n$. No zero search enters their definition.

## 2. Result

Let $h_N=\min_m H_{N,m}$ over the indicated finite set, and put

$$
\sigma=\sup\big(\{0\}\cup\{\Re z:m_z\ne0\}\big).
$$

**Theorem.** For every choice of $R_N$ as above,

$$
\lim_{N\to\infty}\frac1N\log\big(1+(-h_N)_+\big)=\sigma.           \tag{5}
$$

If $\sigma=0$, the unscaled limit is

$$
\lim_{N\to\infty} h_N
 = \min\big(\{0\}\cup\{m_{i\gamma}W(i\gamma):m_{i\gamma}\ne0\}\big).
                                                                    \tag{6}
$$

The same statements hold with $H_{N,m}$ replaced by

$$
\frac1N Q_\rho(f_{N,m}),\qquad
 f_{N,m}=a*\left(N^{-1/2} e^{-i\theta_{N,m} t}\mathbf 1_{[0,N]}(t)\right).
                                                                    \tag{7}
$$

Write $D=\dim\rho$ and $\mathfrak f_\rho$ for the Artin conductor. There is also an exact criterion with a finite threshold,

$$
Q_\rho\ge0\ \text{on all tests}
\quad\Longleftrightarrow\quad
 N h_N\ge-\frac12\log\mathfrak f_\rho-\frac{9D}{8\pi}
                       \quad\text{for every integer }N\ge2 .
                                                                    \tag{8}
$$

The conductor can itself be evaluated by the graph ideals of [IR68a](70a-qwitt-graphs.md). A single strict failure of the displayed arithmetic bound is a negative certificate, with no numerical gamma integration. The theorem does not establish that the inequalities hold.

Consequently unrestricted signed positivity is equivalent to $h_N\ge-o(1)$ along **some unbounded subsequence**. Any failure is detected at every sufficiently large integer scale. A pole on the critical line is detected even if all other divisor points are on the same line. No passage to an average over representations is made.

For the infimum $\lambda(L)$ of the complete window form as in AS1, if $\sigma>0$ then for every $0<\delta<\sigma$ one has

$$
\lambda(L)\le-\exp((\sigma-\delta)L)
          \quad\text{for all sufficiently large real }L.           \tag{8a}
$$

If $\sigma=0$ and some $m_{i\gamma}<0$, one has $\lambda(L)\le-cL$ for some $c>0$ and all sufficiently large $L$. Formula (5) gives the exact rate for the sampled minima. The statement about the whole window in (8a) is one-sided.

## 3. Classical formula and the signed exponential sum

Set $c_z=m_z W(z)$ and

$$
S(u)=\sum_z c_z e^{zu}.
$$

By (1)–(2) this series converges absolutely and locally uniformly, $\sum_z|c_z|<\infty$, $S(-u)=\overline{S(u)}$ and $|S(u)|\ll_\rho e^{\sigma|u|}$.

Write $\theta=\theta_{N,m}$ and

$$
Y_N(u)=(1-|u|/N)_+ S(u),\qquad
J_{N,m}=\frac1N\int_{\mathbf R}Y_N(u)e^{-i\theta u}\,du .
                                                                    \tag{9}
$$

These numbers are real by reflection. We have $J_{N,m}=Q_\rho(f_{N,m})/N$ by the autocorrelation of the two interval functions in (7) and absolute convergence. The functions in (7) are continuous compactly supported $H^1$ functions. The divisor expression and RS3 apply by convolving the functions with a smooth compact approximate identity. The multipliers are uniformly bounded on the closed strip and tend to one. The $W$ factor gives a summable majorant by (1), and the gamma integral converges by the logarithmic growth of its symbol and the $H^1$ bound. The supports of the original functions have length $N+h$ and their $L^2$ norms are at most $\|a\|_1$.

We compare (4) and (9) quantitatively. Let $A_\rho$ be the digamma constant of [SP1](../../manuscript/22-effective-spectral-reduction.md) and $G_\rho(s)$ the logarithmic derivative of its archimedean factor. We claim

$$
-\frac12 A_\rho\ \le
 Q_\rho(f_{N,m})-N H_{N,m}
 \ \le\ \frac12\log\mathfrak f_\rho+\frac{9D}{8\pi}.              \tag{10}
$$

In fact the autocorrelation of (7) is
$w*((1-|u|/N)_+e^{-i\theta u})$. At every positive prime shift $\log n\ge\log2=h$, the convolution integral has only $u\ge0$ since $w$ is supported on $[-h,h]$. Negative shifts give the conjugates. The two corrected pole terms give the exponential pair of (3) by (2). Thus $N H_{N,m}$ consists exactly of the prime and pole terms of the form. By RS5 or the same contour shift, the remaining terms are

$$
\frac1{2\pi}\int_{\mathbf R}
  |\widehat b_{N,m}(y)|^2 W(iy)
  \big(\log\mathfrak f_\rho+2\Re G_\rho(1/2+iy)\big)\,dy,
\qquad b_{N,m}(t)=N^{-1/2} e^{-i\theta t}\mathbf 1_{[0,N]}(t).
$$

The integral of $|\widehat b_{N,m}|^2/(2\pi)$ is one. We have $0\le W(iy)\le \min(1/2,9/(2(1+y^2)))$ by (2) and $W(0)=1/2$. The lower bound of (10) follows from RS5.

For the upper bound, if $\Re z>0$, comparison of the defining digamma sum with the integral of $1/(z+t)$ gives

$$
|\Psi(z)-\log z|\le \int_0^\infty |z+t|^{-2}\,dt\le1/\Re z .
$$

Indeed the difference between each left endpoint value and the integral over the following unit interval is bounded by the integral of the absolute derivative there. Using the recurrence at $z=c+iy/2$, for $c=1/4$ or $3/4$, gives

$$
\Re\Psi(z)-\log\pi
 \le 1+\log\!\left(\frac{|1+z|}{\pi}\right)
 \le \frac{\sqrt{49/16+y^2/4}}{\pi}.
$$

Multiply by the above bound for $W(iy)$. The resulting right side increases up to $y^2=8$ and decreases afterwards, with maximum $9/(8\pi)$. Summing over the $D$ gamma factors proves (10).

In particular, uniformly in the frequency,

$$
H_{N,m}=J_{N,m}+O_\rho(1/N).                                       \tag{11}
$$

Nonnegativity of the form implies the inequalities of (8) by (10). The converse follows from (5)–(6), proved next.

## 4. The on-line case

For $\sigma=0$, formula (9) is exactly

$$
J_{N,m}=\sum_\gamma c_{i\gamma}
        \operatorname{sinc}^2\big(N(\gamma-\theta_{N,m})/2\big),
\qquad \operatorname{sinc}(x)=\sin(x)/x,\quad \operatorname{sinc}(0)=1.
                                                                    \tag{12}
$$

The coefficients are real and absolutely summable. On any fixed finite sublist of distinct ordinates, at most one squared sinc factor need be retained up to $o(1)$ uniformly in $\theta$, by their positive minimum separation. The others are $O(N^{-2})$ with constant depending on the list. The discarded infinite tail has uniformly small total absolute weight. Thus the limit inferior of the minimum is at least the right side of (6).

If that right side is negative, the minimum coefficient is attained by absolute summability. Choose the grid point nearest its ordinate. Its sinc factor tends to one since $R_N\to\infty$, and all the others give $o(1)$ by dominated convergence. If all coefficients are nonnegative, use the grid point nearest any fixed real number outside the discrete support. The sum tends to zero. This proves (6) and (5) when $\sigma=0$, also for (4) by (11).

## 5. A filter to isolate one off-line point

Assume $\sigma>0$ and choose a support point $z_0=b_0+i\gamma_0$ with $b_0>0$. We prove an estimate at every sufficiently large $N$ for this one point. No rightmost point is required.

Choose $0<\varepsilon<1/4$ so small that

$$
\sigma\varepsilon < b_0(1-2\varepsilon).
                                                                    \tag{13}
$$

Put $n=\lfloor\varepsilon N\rfloor$ and $x=(1-2\varepsilon)N$. For use as a filter, choose a real nonnegative smooth function of integral one supported in $(-1/2,1/2)$, and let $\psi$ be its autocorrelation. Then $\psi$ is nonnegative, even, supported in $[-1,1]$ and of integral one. Its bilateral transform

$$
g(z)=\int\psi(t)e^{-zt}\,dt
$$

is nonnegative at $z=iy$ for real $y$. It is rapidly decreasing in $|\Im z|$ on the closed strip, as is its derivative. Moreover $g(b_0)\ge1$ by evenness and $|g'(b_0)|\le g(b_0)$ by the support bound.

Write $G(z)=g(z-i\gamma_0)$. Choose $0<\eta<1$ so that $\eta^\varepsilon e^{1/2}<1$, and choose $A>|\gamma_0|$ with $|G(z)|\le\eta$ for $|\Im z|>A$ on the strip. Let $\mathcal E$ be the finite set of support points with $|\Im z|\le A$, excluding $z_0$ and $-\bar z_0$. Define

$$
P_0(z)=\prod_{\xi\in\mathcal E}(z-\xi)^2,\qquad
P(z)=P_0(z)\overline{P_0(-\bar z)} .
$$

Then $P(i y)\ge0$, $P(z_0)\ne0$, and $P$ has at least double zeros at every member of $\mathcal E$. Use the compact smooth kernel

$$
K_N=P(\partial_t)\big((e^{i\gamma_0 t}\psi(t))^{*n}\big),\qquad
L_N(z)=\int K_N(t)e^{-zt}\,dt=P(z)G(z)^n .
                                                                    \tag{14}
$$

Its $L^1$ norm is bounded independently of $N$, by putting all derivatives on the first factor and using norm one on the rest. Its support is contained in $[-n,n]$, and $L_N(i y)\ge0$ for every real $y$. At $x$ all arguments $x-t$ stay strictly between $0$ and $N$, so

$$
(Y_N*K_N)(x)
 = \sum_z c_z e^{zx}
    \left[(1-x/N)L_N(z)-N^{-1}L'_N(z)\right].                     \tag{15}
$$

This explains the double zeros. The terms from $\mathcal E$ vanish. At $z_0$ the bracket is

$$
P(z_0)g(b_0)^n
\left(2\varepsilon-\frac{n}{N}\frac{g'(b_0)}{g(b_0)}
                       -\frac{1}{N}\frac{P'(z_0)}{P(z_0)}\right),
$$

of modulus at least $|P(z_0)|g(b_0)^n\varepsilon/2$ for large $N$. The reflected term has modulus $O(g(b_0)^n e^{-b_0x})$ by evenness. Outside the finite band both $|L_N(z)|$ and $N^{-1}|L'_N(z)|$ are $O(\eta^{n-2})$. For this estimate keep one rapidly decreasing factor to absorb the fixed polynomial and use the bounded derivative of $G$. The tail of (15) is therefore $O(e^{N/2}\eta^{n-2})=o(1)$ by absolute summability. Since $c_{z_0}\ne0$, we have

$$
|(Y_N*K_N)(x)|\gg e^{b_0(1-2\varepsilon)N},\qquad
|(Y_N*K_N)(0)|\ll e^{\sigma n}.
                                                                    \tag{16}
$$

The second estimate is the support and norm bound for $K_N$. Constants can depend on the chosen point and $\varepsilon$.

## 6. The sampled lower bound controls every such translate

Use $\theta_{N,m}=m/(N R_N)$ for all integers temporarily. Periodize $Y_N*K_N$ with period $2\pi N R_N$. At $0,x$ this does not change it since the support lies in $[-N-n,N+n]$ and $R_N\ge1$. Its absolutely convergent Fourier series is

$$
(Y_N*K_N)(u)=\frac{1}{2\pi R_N}\sum_{m\in\mathbf Z}
     J_{N,m} L_N(i\theta_{N,m}) e^{i\theta_{N,m}u}
                   \quad (u=0,x).                                 \tag{17}
$$

For real numbers $a_m$ one has $\sum|a_m|\le|\sum a_m|+2\sum(-a_m)_+$. Apply this to (17) using $L_N(i\theta)\ge0$ to obtain

$$
|(Y_N*K_N)(x)|
 \le |(Y_N*K_N)(0)|
    +\frac1{\pi R_N}\sum_m(-J_{N,m})_+ L_N(i\theta_{N,m}).
                                                                    \tag{18}
$$

For $n\ge1$, the bound $|G(i\theta)|\le1$ and rapid decay give $0\le L_N(i\theta)\ll (1+|\theta|)^{-2}$ uniformly. The sum of this majorant over the grid is $O(NR_N)$. Outside $|m|\le N R_N^2$, hence $|\theta|>R_N$, the same estimate includes the additional factor $\eta^{n-1}$ for all sufficiently large $N$. As $|J_{N,m}|\ll e^{\sigma N}$ at every frequency, the omitted part of (18) is $O(N e^{\sigma N}\eta^{n-1})=o(1)$. Write

$$
d_N=\max_{|m|\le NR_N^2}(-J_{N,m})_+ .
$$

Combining (13), (16) and (18) gives for all sufficiently large $N$

$$
N d_N\gg e^{b_0(1-2\varepsilon)N}.
                                                                    \tag{19}
$$

Thus $\liminf N^{-1}\log(1+d_N)\ge b_0$ by taking $\varepsilon$ arbitrarily small. Taking the supremum over all such points gives the lower bound in (5). The upper bound follows from (9) and $|S(u)|\ll e^{\sigma|u|}$. Equation (11) transfers the result to (4).

Finally, choose $N=\lfloor L-h\rfloor-1$ and translate (7) inside the open window. Smooth approximation within that window is possible, and the norm is bounded above independently of $N$. The negative value $-N d_N$ and (5) yield (8a), allowing an arbitrary loss $\delta$ in the exponent. The linear conclusion follows in the same way from (6). This proves the theorem.

The mechanism in §§5–6 uses nonnegative Fourier weights to convert a one-sided estimate into a bound for one selected translate. It does not deduce individual signs from an average of unknown sign over twists. The filter depends on hypothetical bad divisor data only in the proof of necessity. The arithmetic tests (3)–(4) are fixed in advance. Establishing their asymptotic lower bound independently remains a global problem.
