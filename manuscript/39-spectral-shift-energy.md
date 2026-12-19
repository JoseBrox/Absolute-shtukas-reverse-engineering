# 39 — A physical-space spectral energy and sharp individual shift bounds

**Status:** exact positive Archimedean increment representation, sharp compressed-translation bound, and explicit structural lower bound for each window. One new exact rational example is executed. No unrestricted sign or absolute geometric trace is proved. Track F0.8. Independent review pending. This uses the classical signed explicit formula of RS3–4.

## SE1. The Archimedean term as an increment energy

For $f\in C_c^\infty(\mathbb R)$, use the Fourier and autocorrelation conventions of Chapters 22 and 28, so $g(u)=\int f(t+u)\overline{f(t)}dt$. Write $d_\pm,b,N_\rho,A_\rho$ for the finite-image Artin data of RS3–5; in particular
$$A_\rho=d_+(\log\pi-\Psi(1/4))+d_-(\log\pi-\Psi(3/4)).$$

Define the positive kernel on $u>0$ by
$$
k_\rho(u)=\frac{d_+e^{-u/2}+d_-e^{-3u/2}}{1-e^{-2u}}.
$$

**Theorem SE1.** The entire gamma contribution to the signed form is
$$
-A_\rho\|f\|_2^2+
\int_0^\infty k_\rho(u)\,\|f(\cdot+u)-f\|_2^2\,du.
$$

**Proof.** For $a>0$, termwise integration of the nonnegative digamma difference series of SP1 gives
$$
\Re\Psi(a+iy/2)-\Psi(a)
=\int_0^\infty\frac{e^{-as}(1-\cos(ys/2))}{1-e^{-s}}\,ds .
$$
Indeed expand the denominator geometrically and integrate each exponential, giving $(y/2)^2/((n+a)((n+a)^2+(y/2)^2))$. Put $s=2u$ and apply Plancherel, with
$$
\frac1{2\pi}\int(1-\cos(yu))|\widehat f(y)|^2\,dy
=\tfrac12\|f(\cdot+u)-f\|_2^2 .
$$
The change of order of integration uses nonnegative integrands. Near zero the increment norm is $O_f(u)$, making the squared-increment integral finite; at infinity the kernel decays exponentially. Sum the two gamma parities, including the constant terms, to obtain the formula. ∎

The full signed form is therefore exactly
$$
\begin{aligned}
Q_\rho(f)={}&(\log N_\rho-A_\rho)\|f\|_2^2+
\int_0^\infty k_\rho(u)\|f(\cdot+u)-f\|_2^2du\\
&-2\sum_{p,j\ge1}\frac{\log p}{p^{j/2}}
\Re\left(\operatorname{tr}(F_p^j)g(j\log p)\right)
+2b\Re(H_f(0)\overline{H_f(1)}).
\end{aligned}
$$
This is a physical-space form of the same classical trace identity, with the exact gamma kernels and ramified inertia traces. The positive Archimedean energy is not a new absolute cohomological realization. In particular it does not say that the signed atomic prime part has a fixed favorable sign.

## SE2. The exact numerical radius of a single compressed shift

Let $f$ be supported on an interval of length $L>0$. For $u>0$, put
$$
n_L(u)=\lceil L/u\rceil,\qquad
\kappa_L(u)=\cos\frac{\pi}{n_L(u)+1}.
$$
For $u\ge L$ this is zero.

**Theorem SE2.** One has
$$
|g(u)|\le \kappa_L(u)\|f\|_2^2.
$$
The constant is optimal for the individual shift on $L^2$ of that interval, with the zero-extension convention. The result holds for complex-valued functions and does not require the traces to be real.

**Proof.** Translate the support to $(0,L)$. Decompose the interval into residue classes modulo the *real* shift $u$, writing $t=x+ju$ with $0\le x<u$. For almost every $x$ the nonzero samples form a vector of length $n_x\le n_L(u)$ (zero if there are none). The autocorrelation is the integral over $x$ of the sum of neighboring products of that vector. For a complex vector $z$ of length $n$, the numerical radius of the nilpotent shift with superdiagonal ones is $\cos(\pi/(n+1))$: for any phase take the real part of its phased quadratic form, and conjugate by a diagonal unitary with consecutive powers of that phase. The resulting Hermitian tridiagonal matrix has off-diagonal entries $1/2$ and largest eigenvalue $\cos(\pi/(n+1))$, using the eigenvectors with coordinates $\sin(k\pi j/(n+1))$ for $j=1,\ldots,n$. Taking the best phase proves the bound for each vector. Integrating gives the assertion.

For optimality, for $u<L$ the set of residues with $n_x=n_L(u)$ has positive measure (for integral $L/u$ it has full measure, up to endpoints). On a positive-measure compact subinterval of those residues take the samples proportional to the positive maximizing sine vector, with zero elsewhere. The autocorrelation ratio is exactly the claimed largest eigenvalue. The case $u\ge L$ has identically zero autocorrelation. Smooth compact tests can approximate the $L^2$ examples because the shift is bounded; optimality is meant for this individual shift, not simultaneous optimization of every term of $Q_\rho$. ∎

The improvement over the rough $|g(u)|\le\|f\|^2$ is large for shifts just below $L$, where the exact factor is $1/2$.

## SE3. The exact worst pole correction and a window bound

On the centered interval $J=(-L/2,L/2)$ the two real vectors $v_\pm=e^{\pm t/2}$ have common squared norm $H=2\sinh(L/2)$ and inner product $L$. The Hermitian operator of the pole correction is
$$b(v_+\otimes v_-^*+v_-\otimes v_+^*).$$
Its eigenvectors on their span are $v_++v_-$ and $v_+-v_-$, of eigenvalues $b(L+H)$ and $b(L-H)$ respectively; on the orthogonal complement it is zero. Hence the lower bound is exactly $-b(2\sinh(L/2)-L)\|f\|^2$. This improves the rough SP2 bound and accounts for the fact that the negative pole direction is small on short intervals.

Combining SE1–2 and this calculation gives the following unconditional structural estimate for every fixed support length:
$$
\begin{aligned}
\frac{Q_\rho(f)}{\|f\|_2^2}\ge\ &\log N_\rho-A_\rho
+2\int_0^\infty k_\rho(u)(1-\kappa_L(u))\,du\\
&-2\sum_{p^j<e^L}\frac{\log p}{p^{j/2}}|\operatorname{tr}(F_p^j)|
  \kappa_L(j\log p)\\
&-b(2\sinh(L/2)-L).
\end{aligned}
$$
Use $\|f(\cdot+u)-f\|^2=2(\|f\|^2-\Re g(u))$ for the positive integral. The integral is finite: near zero, $1-\cos(\pi/(n_L(u)+1))\le\pi^2u^2/(2L^2)$ and $k_\rho(u)=O(u^{-1})$. At infinity the kernel is integrable. The bound extends from smooth tests to the log-weighted form domain of SP3 by continuity. The integral is computably bounded by splitting at $u=L/n$ and using exponential series; truncating the positive integral already gives rigorous lower estimates. It is a structural bound independent of any zero computation and need not be optimal because it uses separate shift inequalities.

### SE4. An exact example with nonzero prime terms

Let $\chi_{43}$ be the primitive quadratic Dirichlet character of conductor 43, which is odd since $43\equiv3\bmod4$. Its $d_-=1$, $d_+=b=0$, and $N_\rho=43$. On support length $L=3/2$, the only unramified prime powers inside the window are 2, 3 and 4, with absolute traces one. Their exact shift radii are respectively $\sqrt2/2,1/2,1/2$; this follows from $1/2<\log2<3/4$, $3/4<\log3<3/2$, and $\log5>3/2$. Consequently the entire absolute prime penalty in SE3 is at most
$$\tfrac32\log2+\frac{\log3}{\sqrt3}.$$
The baseline is $\log43-\log\pi-\gamma+\pi/2-3\log2$. In the positive gamma integral keep only the ranges $L/2<u<L$ and $u\ge L$, and lower-bound $k_\rho(u)$ by $e^{-3u/2}$. The first range has $\kappa_L=1/2$ and the second zero, so this gives
$$2\int_0^\infty k_\rho(u)(1-\kappa_L(u))du
\ge \frac23(e^{-9/8}+e^{-9/4}).$$
Using the rational bounds
$$
\begin{gathered}
\log43>94/25,\quad \log\pi<573/500,\quad\gamma<29/50,\quad
\pi/2>157/100,\\
\log2<347/500,\quad\log3<1099/1000,\quad\sqrt3>433/250,\\
e^{-9/8}>81/250,\quad e^{-9/4}>21/200
\end{gathered}
$$
in the lower expression gives the exact strict estimate
$$
\boxed{Q_{\chi_{43}}(f)>\frac{57361}{433000}\|f\|^2>\tfrac18\|f\|^2}
$$
for nonzero tests of support length at most $3/2$. The companion script verifies all the rational bounds (including the elementary log, Euler constant, pi, and exponential estimates) and the final rational inequality. The rough gamma-minimum and absolute prime-sum estimate would not yield this positivity certificate. No claim is made about best known window bounds.

## SE5. Limitation and the remaining spectral problem

SE1 exhibits a positive local gamma increment form, and SE2 gives an exact geometric bound from the truncated shift chains, not an arbitrary numerical estimate. It is tempting to hope that summing these lower bounds would prove global positivity, but that does not happen: as the support grows, the factors $\kappa_L(u)$ approach one for each fixed $u$, and the absolute prime penalty no longer has the cancellation required by the actual form. Nothing in the independent-shift estimates supplies an unrestricted lower bound. The sign of the full interacting prime and gamma form, including actual Artin phases, remains the problem. A genuine global geometric pairing must recover the prime traces with their phases and the exact gamma kernel, and supply their joint positivity rather than separate local positivity.

These results can be incorporated into the certified operator algorithm as sharper elementary a priori bounds, but neither an implementation for all support lengths nor the absolute trace realization has been achieved. No zeros, analytic continuation conjectures, or announced arithmetic inequalities are used in SE1–4 beyond the established classical meromorphic Artin explicit formula of RS3.

**Independent numerical check.** The [conductor-43 audit by xaviercallens / SocrateAI Lab](../research/independent/wc4-independent-verification/README.md) rechecked the twelve elementary numeric inequalities and the rational lower margin. It does not formalize the shift or analytic energy estimates.
