# 28 — Certified finite-matrix reductions of the complete window form

**Status:** unconditional computability and convergent lower/upper certificates for the lowest eigenvalue on each fixed bounded support interval; an exact example for a Dirichlet character. Unrestricted positivity and an absolute geometric trace remain open. Track F0.8.

We extend the bounded-support operator of Chapter 22. Finite reductions of Weil positivity on compact windows have also been studied in the literature (Connes–Consani; the August 2026 preprint of Chuk). We give a self-contained clipped-symbol construction for the general signed finite-image Artin form, including complex traces and the indefinite expected-pole correction. No novelty claim for finite-window reductions as such is made.

**Sources and attribution.** The finite-window approach to Weil positivity has substantial precedents in Connes–Consani and the 2026 preprint of Chuk, cited in [formal coefficient covers and window certificates](../references.md#formal-coefficient-covers-and-window-certificates). The form and spectral operator used here build on RS3–4 and SP1–SP4, with classical Fourier/digamma estimates and Kato's representation theorem ([spectral references](../references.md#bounded-support-spectral-forms)). WC1–WC4 give certificates for the specified signed finite-image Artin form. No claim is made to originate compact-window spectral reductions or prove unrestricted Weil positivity.

## WC1. The exact window symbol

Fix a nonzero finite-image representation $\rho$ of $G_\mathbb Q$ of degree $d$ and conductor $N_\rho$, with $b=\dim V^G$. Let $J=(-L/2,L/2)$ and extend functions by zero to the real line. Use the Fourier convention $\widehat f(y)=\int f(t)e^{iyt}dt$, so that

$$g(u)=\int f(t+u)\overline{f(t)}dt
=\frac1{2\pi}\int |\widehat f(y)|^2e^{-iyu}\,dy.$$

By RS3–4 and the contour shift of SP2, the entire prime and gamma contribution on this window is the real symbol

$$
S(y)=\log N_\rho+M_\rho(y)
-2\sum_{p^j\le e^L}\frac{\log p}{p^{j/2}}
\Re\bigl(\operatorname{tr}(F_p^j)e^{-iyj\log p}\bigr).
$$

The form is exactly

$$
Q(f)=\frac1{2\pi}\int S(y)|\widehat f(y)|^2\,dy+\langle Pf,f\rangle,
$$

where $P$ is the rank-at-most-two Hermitian form
$$\langle Pf,f\rangle=2b\Re\left(\int_J f(t)e^{-t/2}dt\ \overline{\int_J f(t)e^{t/2}dt}\right).$$

Here $F_p$ acts on inertia invariants. Endpoints of the prime cutoff do not matter because the autocorrelation is zero at $|u|=L$ for functions supported in $J$. For complex representations $S$ need not be even; the real part in the formula retains the correct phase.

By SP1 there are explicitly computable constants $C,c>0$ (depending on $\rho,L$) with

$$S(y)\ge c\log(2+|y|)-C,\qquad
|S(y)|\le C(1+\log(2+|y|)).$$

One can take $c=d/2$ and enlarge $C$ by explicit bounds from SP1 and the finite prime mass. These inequalities are independent of any hypothesis on the zeros.

## WC2. Clipped multipliers give convergent lower bounds

Let $\lambda$ be the infimum of $Q(f)/\|f\|_2^2$ on the form domain of SP3, and for $\beta>0$ put

$$
S_\beta(y)=\min(S(y),\beta),\qquad
w_\beta(y)=(\beta-S(y))_+.
$$

Then the bounded form $Q_\beta$ obtained by replacing $S$ by $S_\beta$ on all of $L^2(J)$ is

$$Q_\beta(f)=\beta\|f\|_2^2-\langle K_\beta f,f\rangle+\langle Pf,f\rangle,$$

with
$$\langle K_\beta f,f\rangle=\frac1{2\pi}\int w_\beta(y)|\widehat f(y)|^2\,dy.$$

The nonnegative continuous weight $w_\beta$ has compact support, contained in $[-Y,Y]$ for any explicitly chosen $Y$ with $c\log(2+Y)-C>\beta$. Hence $K_\beta$ is a positive compact integral operator, an integral of rank-one operators.

**Theorem.** Writing $\lambda_\beta=\inf_{\|f\|_2=1}Q_\beta(f)$, one has

$$\lambda_\beta\uparrow\lambda\qquad(\beta\to+\infty).$$

**Proof.** Monotonicity and $\lambda_\beta\le\lambda$ are immediate. For a sequence $\beta_n\to\infty$ increasing, choose unit vectors $f_n$ with $Q_{\beta_n}(f_n)\le\lambda_{\beta_n}+1/n$. Their clipped energies are uniformly bounded. After adding $C$ to the symbols, the lower estimate gives

$$S_{\beta_n}(y)+C\ge\min(c\log(2+|y|),\beta_n+C).$$

Enlarge $C$ if needed so that all terms on the right are positive. Since the pole correction is bounded, for each fixed $Y>0$ and all sufficiently large $n$ the Fourier tail beyond $Y$ is bounded in squared $L^2$ norm by a fixed constant divided by $c\log(2+Y)$. Fourier restriction to a bounded frequency interval is a compact map from $L^2(J)$, by the Hilbert–Schmidt integral kernel $e^{iyt}$ on a finite rectangle. A diagonal subsequence argument with the tail estimate gives convergence of a subsequence in $L^2(J)$ to a unit vector $f$.

For each fixed $\beta_0$, the bounded form $Q_{\beta_0}$ is continuous under this convergence, and
$$Q_{\beta_0}(f)\le\lim_n\lambda_{\beta_n}.$$
Letting $\beta_0\to\infty$ and using monotone convergence after adding $C\|f\|_2^2$ shows that the logarithmically weighted Fourier integral of $f$ is finite, and $Q(f)\le\lim_n\lambda_{\beta_n}$.

For completeness this $f$ belongs to the form domain used in SP3, not just to a possibly larger weighted space. Any function supported in the closure of $J$ with finite logarithmic Fourier norm is approximable in that norm by smooth compactly supported functions in $J$. First replace $f(t)$ by $s^{-1/2}f(t/s)$ for $s<1$ tending to one. Dilation is strongly continuous in the weighted Fourier norm: its operators are uniformly bounded for $s\in[1/2,1]$ by comparability of the logarithmic weights under this scaling, and convergence follows first for continuous compactly supported Fourier transforms and then by density in the weighted space. The dilated function has support strictly inside $J$. Convolve it with a sufficiently small smooth compactly supported approximate identity. The resulting Fourier multipliers tend to one, are uniformly bounded, and preserve the strict support containment for small radii; dominated convergence gives approximation in the weighted norm. Thus $f$ lies in the prescribed completion. Since it is a unit vector, $\lambda\le Q(f)$, proving the reverse limit inequality. ∎

This resolves the issue of high-frequency tails and cross terms for a fixed interval; the positive part is not merely omitted from a finite Rayleigh quotient.

## WC3. A fully certified finite-matrix approximation

For $|y|\le Y$ define the polynomial vector

$$v_{y,m}(t)=\sum_{j=0}^{m-1}\frac{(-iyt)^j}{j!},\qquad
\epsilon_m=\frac{(YL/2)^m}{m!}.$$

The vector representing evaluation of $\widehat f(y)$ in $L^2(J)$ is $v_y(t)=e^{-iyt}$. The real-variable Taylor remainder gives $\|v_y-v_{y,m}\|_2\le\sqrt L\,\epsilon_m$ and $\|v_{y,m}\|_2\le\sqrt L(1+\epsilon_m)$.

Let $K_{\beta,m}$ be defined by replacing $v_y$ by $v_{y,m}$ in the rank-one integral for $K_\beta$. Set
$$A_\beta=\frac1{2\pi}\int_{-Y}^Y w_\beta(y)\,dy.$$
The rank-one operator norm estimate yields

$$
\boxed{\|K_\beta-K_{\beta,m}\|\le A_\beta L\,\epsilon_m(2+\epsilon_m).}
$$

Indeed the difference of the two rank-one operators has norm at most $\|v_y-v_{y,m}\|_2(\|v_y\|_2+\|v_{y,m}\|_2)$, and one integrates the estimate against the nonnegative weight.

The bounded operator
$$B_{\beta,m}=\beta I-K_{\beta,m}+P$$
acts as the scalar $\beta$ on the orthogonal complement of
$$V_m=\operatorname{span}(1,t,\ldots,t^{m-1},e^{t/2},e^{-t/2})\subset L^2(J).$$
The polynomial vectors and the two exponentials are linearly independent on every nonempty interval, so their Gram matrix is positive definite. Independence follows, for instance, by differentiating a putative identity sufficiently many times to eliminate the polynomial and then using independence of the two exponentials. If $b=0$, the exponentials may be omitted.

Consequently, a lower bound for the smallest generalized Hermitian eigenvalue of $B_{\beta,m}$ on $V_m$, together with the scalar eigenvalue $\beta$, gives a lower bound for $Q_\beta$ after subtracting the displayed norm error. In particular for any rational $u$ the following is a sufficient certificate that $\lambda>u$:

- Choose rational $\beta,Y$ as above with $\beta>u$ and a certified rational $E>A_\beta L\epsilon_m(2+\epsilon_m)$.
- Check $\beta>u+E$ and strict positive definiteness on $V_m$ of the matrix of the form $B_{\beta,m}-(u+E)I$ in the given basis.

All matrix entries are computable real or complex numbers for effectively specified Artin data and rational $L,\beta,Y$. The prime sum is finite (use a rational upper bound on $e^L$ and include a boundary term only if its shift is inside the interval; alternatively compute the bounded-form contribution with a certified vanishing estimate near the boundary). For rational $L>0$, equality $\log(p^j)=L$ is impossible by Lindemann's theorem, and the cutoff can be determined by refining rational enclosures. Gamma values on a finite frequency interval are computable from SP1's digamma series with explicit tails. The weight $\max(\beta-S,0)$ is computable with uniform error on that interval; using the Lipschitz property of the maximum and effective continuous integration gives certified enclosures of its polynomial moments. Gram and pole matrix entries use only polynomial and exponential integrals on $J$. Strict positive definiteness is certified, for example, by interval enclosures of leading principal minors with positive lower endpoints, or by a rigorous spectral error bound.

**Corollary.** For every rational $u<\lambda$ some such certificate exists. Indeed choose $\beta$ so that $\lambda_\beta>u$ by WC2. The compact approximation error tends to zero as $m\to\infty$. The operator $B_{\beta,m}$ then has a strict positive margin above $u+E$ for large $m$ with small enough $E$, so finite matrix certification eventually succeeds. Enumerating rational parameters and finite precisions gives a one-sided effective strict lower-bound test.

An upper-bound test for $\lambda<v$ follows from a trial function with that Rayleigh quotient and the certified integral approximation of SP4. The trial family of rational compactly supported piecewise-linear functions is dense for this purpose: approximate a smooth core element in $H^1$ and hence in the logarithmic form norm. Thus dovetailing the upper and lower tests gives arbitrarily tight rational bounds on $\lambda$ for every fixed rational window length $L>0$. This is computability of the *number* $\lambda$, not an algorithm that always decides whether $\lambda\ge0$ (equality can obstruct termination). If $\lambda>0$, strict positivity on that entire window is eventually certifiable; if $\lambda<0$, a negative witness is eventually certifiable.

No convergence rate in the window length or nonnegative lower bound as $L\to\infty$ follows. The global signed positivity question remains exactly the one in RS4.

## WC4. An exact elementary certificate: the odd character modulo four

Let $\chi_4$ be the nontrivial Dirichlet character of conductor four. It has $d_+=0,d_-=1,b=0$, and its local inertia-invariant trace at two is zero. For $L\le4/5$, all prime-power terms vanish: the first unramified prime is three, and $\log3>4/5$. Hence

$$S(y)=\log(4/\pi)+\Re\Psi(3/4+iy/2).$$

Use $\beta=1$. The digamma reflection and duplication identities give

$$S(0)=\pi/2-\gamma-\log(2\pi)>-17/20.$$

Here one may use $157/50<\pi<22/7$, $\gamma<29/50$ and $\log(2\pi)<46/25$. The companion script verifies these elementary rational bounds using Machin's formula and the alternating arctangent series, a lower series bound for $\log200=7\log2+\log(25/16)$ and $H_{200}-\log200>\gamma$, and a finite positive exponential series.

By the nonnegative digamma difference series of SP1,
$$
S(y)\ge s(y):=-17/20+
\sum_{n=0}^{9}\frac{(y/2)^2}{(n+3/4)((n+3/4)^2+(y/2)^2)}.
$$
This explicit even lower symbol increases on $y\ge0$. Exact rational arithmetic gives $s(5)>1$, so $w_1$ is supported in $[-5,5]$. An upper bound for its mass is the left Riemann sum for the decreasing nonnegative function $(1-s(y))_+$:
$$
A_1\le\frac{1}{20\,(157/50)}\sum_{j=0}^{99}(1-s(j/20))_+
<23/20.
$$

The script checks the final strict rational inequality without floating-point computations. By Cauchy–Schwarz, $|\widehat f(y)|^2\le L\|f\|_2^2$. Therefore the original form satisfies, for every nonzero test on this window,
$$
\boxed{Q_{\chi_4}(f)\ge(1-L A_1)\|f\|_2^2>\frac{2}{25}\|f\|_2^2.}
$$

This simple certificate only uses the mass bound (no matrix diagonalization). It provides a reproducible unconditional example where the uniform gamma minimum bound of RS5 is negative but the full-window form is strictly positive. It is not a new unconditional proof of positivity for all support lengths or all representations, and is not claimed to be an improvement on the best known results for this character. The general finite-matrix scheme above has been proved but not implemented here.

**Independent verification and elementary extension.** [The contribution by xaviercallens / SocrateAI Lab](../research/independent/wc4-independent-verification/README.md) independently checks the WC4 numerical inputs. A [separate exact-rational refinement](../research/independent/wc4-independent-verification/elementary-extension.md) certifies the scalar mass bound at length $0.93230$ and locates the best length for that specific argument. Chapter 33 already reaches length one by a different method.

## Remaining spectral problem

The finite-window infimum is now a well-defined computable spectral quantity; a negative witness or strictly positive fixed-window lower certificate can be verified without using the zeros. This does not imply that every window is positive, does not address all field extensions uniformly, and does not construct an absolute geometric trace. An independent positive pairing or a genuinely global analytic estimate remains necessary.

**Subsequent implementation:** [Chapter 33](33-spectral-implementation-and-strictness.md) implements the finite lower and trial-upper certificate routines, with a rational step-weight construction and three executed tests. It also proves conditional strictness of each bounded window under global signed positivity. The general automatic search driver and unrestricted positivity are still open.
