# IR74b — A finite algebraic matrix test for signed Artin positivity

**F0.8, BN-10.** This is an unconditional equivalence. The sign of the matrices remains open. The proof uses the classical meromorphic theory and explicit formula of [RS3–4](../../manuscript/17-ramified-spectral.md) and the localization argument of [IR74a](76a-spectral-samples.md). It uses neither the December tensor comparison nor a zero or pole conjecture.

The input at each prime consists of **lengths** in the [oriented q-Witt orders](76-oriented-degrees.md) and character values. The test at stage $N$ consists of one Hermitian matrix of size $N+2$ over a cyclotomic field. It needs no real logarithms, integration, modulation parameters or approximation of zeros. The amount of prime data still grows exponentially in $N$. The least eigenvalue distinguishes exponential failure off the line from linear failure due to poles on it, with an exact limit in both cases.

## 1. The matrix

Let $\rho$ be a nonzero finite-image representation over $\mathbf Q$ in the sense of RS3, i.e. a complex representation of the absolute Galois group of $\mathbf Q$ with finite image. Write $D$ for its dimension, $b$ for the dimension of its invariants, $\chi$ for its character and $\mathfrak f$ for its conductor. Let $K/\mathbf Q$ be a finite Galois splitting extension with group $G$. For each prime power $n=p^k$, $k\ge1$, take

$$
 c(n)=\frac{1}{|G|}\sum_{h\in G}\chi(h)
       \sum_{v\mid p}\ell_{\mathbf Z_p}\big(L_v(1;h)/L_v(1;0)\big)
      =\operatorname{tr}(\mathrm{Frob}_v^k\mid V_\rho^{I_v}).
                                                               \tag{1}
$$

The local two-end lattices have depth $k$ in [IR74 (8)](76-oriented-degrees.md#3-oriented-graphs). Equivalently take differences of the lengths in IR74 (11) at consecutive depths, subtracting $p$ times the preceding length at each step. This gives (1) without prime logarithms. We use $|c(n)|\le D$. The conductor is obtainable from [IR68a](70a-qwitt-graphs.md).

We first give explicit dyadic weights. Put $k_p=\lfloor\log_2 p\rfloor$ (the binary length minus one),
$y_p=(p-2^{k_p})/(p+2^{k_p})$ and $U_m(y)=2\sum_{j=0}^{m-1}y^{2j+1}/(2j+1)$. Put $m=k_p+2$ and set

$$
 l_p=2^{-m}\left\lfloor 2^m\big(k_p U_m(1/3)+U_m(y_p)\big)\right\rfloor .
                                                               \tag{2}
$$

The proof only needs $0\le\log p-l_p\le1/p$. Indeed $2\operatorname{arctanh}y$ has truncation error at most $3\cdot 3^{-2m-1}$ for $0\le y\le1/3$. Thus the total error is at most $2^{-m}+(k_p+1)9^{-m}\le 2^{1-m}<1/p$.

For rational $r\ge1$, define

$$
\begin{split}
 B(r)&=\frac9{16}b(r+r^{-1})
       -\sum_{r^2/2\le n=p^k\le2r^2}l_p c(n)\,u_n(r),\\
 u_n(r)&=
 \begin{cases}
 n/r^3-r^3/(8n^2)& n\le r^2,\\
 r^3/n^2-n/(8r^3)& n>r^2 .
 \end{cases}
\end{split}                                                     \tag{3}
$$

For $0<r<1$, use $B(r)=\overline{B(1/r)}$. Note $B(1)=9b/8$.

For each integer $N\ge1$ put

$$
 r_j=2^{j-\lfloor\sqrt j\rfloor}3^{\lfloor\sqrt j\rfloor}
                    \quad(0\le j\le N).
$$

Append **one** further index $r_{N+1}$, the least positive integer $m\le 2^N$ maximizing $|B(m)|^2$. A repeated index is allowed. Form

$$
 C=128D+3\lceil\log_2\mathfrak f\rceil,\qquad
 A_N=C I_{N+2}+\big(B(r_i/r_j)\big)_{0\le i,j\le N+1},\qquad
 \lambda_N=\lambda_{\min}(A_N).                                 \tag{4}
$$

All comparisons in this construction are between real algebraic numbers in the fixed embedding of the character field. For example, one can test positivity by exact Hermitian elimination, including zero pivots. It suffices to know (1) through $2r_N^2$.

## 2. Result

Use centered coordinates for the corrected signed completed divisor of RS3,

$$
 \sum_z m_z[1/2+z],\qquad
 \sigma=\sup\big(\{0\}\cup\{\Re z:m_z\ne0\}\big).
$$

As in [AS1](../../manuscript/43-asymptotic-spectral-sign.md), the expected poles of the trivial summands are removed, and every other pole has negative multiplicity. For reducible representations the divisor is the **net** divisor.

**Theorem.** The following three conditions are equivalent.

1. The signed Weil form of $\rho$ is nonnegative on all smooth compact tests.
2. $A_N$ is positive semidefinite for every $N\ge1$.
3. Along some unbounded sequence of $N$, one has $\lambda_N\ge-o(N)$.

More precisely,

$$
 \lim_{N\to\infty}\frac{\log(1+(-\lambda_N)_+)}{2N\log2}=\sigma .
                                                               \tag{5}
$$

If $\sigma=0$, then with $W$ as in (7) below,

$$
 \lim_{N\to\infty}\frac{\lambda_N}{N}
 =\min\big(\{0\}\cup\{m_{i\gamma}W(i\gamma):m_{i\gamma}\ne0\}\big).
                                                               \tag{6}
$$

In particular a single negative algebraic principal minor gives a finite certificate against the sign. For an irreducible nontrivial representation, condition 1 entails both Artin holomorphy and the critical-line assertion. For a permutation representation it is the corresponding Dedekind critical-line assertion. Applying the test just to a regular representation cannot detect a pole canceled by a zero of a different constituent.

## 3. Uniform control of the removed terms

Use $h=\log2$, $a(t)=\sqrt3 e^{-3t/2}\mathbf 1_{[0,h]}(t)$ and the autocorrelation $w=a*\widetilde a$ with $\widetilde a(t)=\overline{a(-t)}$. Direct integration gives

$$
 w(t)=(e^{-3|t|/2}-e^{3|t|/2}/8)_+,\qquad
 W(z)=\int w(t)e^{zt}dt
      =\frac{3(1-2^{z-3/2})(1-2^{-z-3/2})}{9/4-z^2}.            \tag{7}
$$

Thus $W(1/2)=9/16$, $W$ is zero-free in $|\Re z|\le1/2$, and $W(i\gamma)>0$. The kernel

$$
 S(t)=\sum_z m_z W(z)e^{zt}
$$

is absolutely locally uniformly convergent, with $|S(t)|\ll_\rho e^{\sigma|t|}$ and $S(-t)=\overline{S(t)}$. These follow from the order bound of RS3, $\sum_z |m_z|/(1+|z|^2)<\infty$.

The explicit formula applied to the translate of $w$ by $t\ge0$ gives

$$
 S(t)=b W(1/2)(e^{t/2}+e^{-t/2})
     -\sum_{n=p^k}\frac{\log p}{\sqrt n}c(n)w(t-\log n)
     +G(t).                                                     \tag{8}
$$

The negative prime translates have no contribution since $w$ vanishes for $|t|\ge h$. The gamma and conductor term $G$ is real and even. The formula follows also by first smoothing $a$ by a compact smooth approximate identity. The spectral bound above and the integrable majorant $O_\rho(\log(2+|y|)/(1+y^2))$ for the gamma integrand justify passage to the limit. At $t=2\log r$, $r\ge1$, the factor $w(t-\log n)/\sqrt n$ in the support interval is exactly $u_n(r)$. This is the reason for using the exponent $3/2$.

Here is a bound uniform in $N$. Write $t_i=2\log r_i$ and put $\mathcal S_N=(S(t_i-t_j))_{i,j}$. Then

$$
       \big\|\mathcal S_N-(A_N-CI)\big\|_{\rm op}\le C.            \tag{9}
$$

Indeed the first $N+1$ sites have gaps at least $2h$, and the added site is arbitrary. Every translate of $w$ has sum of absolute values over these sites at most three. The two orientations of a prime shift together contribute to the row error from (2) at most $6D/(p\sqrt n)$. The total is at most $48D$, using
$\sum_{m\ge2}m^{-3/2}\le2$ and $(1-2^{-1/2})^{-1}<4$. The conductor contributes at most $3\log\mathfrak f$.

For each real gamma factor use $c=1/4$ or $3/4$ according to parity. Its contribution is

$$
 (\Psi(c)-\log\pi) w(t)+
 \int_0^\infty \frac{e^{-cv}}{1-e^{-v}}
 \left(w(t)-\frac{w(t+v/2)+w(t-v/2)}2\right)\,dv .              \tag{10}
$$

This is Fourier inversion of $\Re\Psi(c+iy/2)-\log\pi$, using the digamma difference integral. For justification the frequency multiplier in the difference is $1-\cos(yv/2)$, whose integral against $e^{-cv}/(1-e^{-v})$ is $O(\log(2+|y|))$. The bound follows by splitting at $1/(1+|y|)$ and $1$. Thus Fubini applies after multiplication by $W(iy)$. The constant in (10) has absolute value below seven by the values at $1/4,3/4$ or the digamma recurrence and monotonicity on $[1,2]$.

For $0<v\le1$ the parenthesis has absolute value at most $v$ since $w$ is $2$-Lipschitz. Its support is contained in an interval of length $2h+v<4h$, containing at most three sites including the extra one. The small-$v$ row sum is at most six, by $1/(1-e^{-v})\le2/v$. For $v\ge1$ the three translates give row sum at most six and the density is at most $2e^{-v/4}$. This part is at most $48$. Thus (10) costs at most $21+6+48=75$ per dimension. Summing and using the row norm of the Hermitian difference gives (9). The same calculation gives $|S(2\log r)-B(r)|\le C$ for **any** positive rational $r$, by taking a single pair.

Nonnegative on-line multiplicities give $\mathcal S_N\ge0$ by an absolutely convergent sum of positive rank-one kernels. This proves $1\Rightarrow2$ by RS4 and (9). Clearly $2\Rightarrow3$.

## 4. Why these particular integers separate all line ordinates

Assume $\sigma=0$. For fixed distinct real $\gamma,\gamma'$ put $\alpha=\gamma-\gamma'$. Then

$$
 \frac1{N+2}\sum_{j=0}^{N+1}e^{i\alpha t_j}\longrightarrow0.       \tag{11}
$$

The single extra site has no effect on the limit. In the block $u^2\le j<(u+1)^2$, the phases have the form $z^j v^u$, with $z=2^{2i\alpha}$, $v=(3/2)^{2i\alpha}$. If $z\ne1$, the geometric sum on each block is bounded and there are $O(\sqrt N)$ blocks. If $z=1$, then $v\ne1$ by multiplicative independence of $2,3$ and $\alpha\ne0$. Now sum $(2u+1)v^u$ by parts, with at most $O(\sqrt N)$ terms in the last incomplete block of sites. Again the full sum is $O_\alpha(\sqrt N)$.

For any finite set of ordinates the vectors $(e^{i\gamma t_j})_j/\sqrt{N+2}$ consequently have Gram matrix tending to the identity. The least eigenvalue of the corresponding finite part of $\mathcal S_N/(N+2)$ tends to the least of zero and the included coefficients $m_{i\gamma}W(i\gamma)$. Indeed on the span take the matrix of the coefficients conjugated by the positive square root of the Gram matrix. The orthogonal complement is nonzero for large $N$. The omitted tail has operator norm bounded by the sum of absolute omitted coefficients. This proves (6) by (9) and absolute convergence. It proves (5) for $\sigma=0$ as well.

## 5. Why one further site detects off-line support

Let $\sigma>0$ and fix a point $z_0=b_0+i\gamma_0$ of nonzero multiplicity with $b_0>0$. For every sufficiently small fixed $\epsilon>0$ and all sufficiently large $L$ one has

$$
 \max_{(1-3\epsilon)L\le t\le (1-\epsilon)L}|S(t)|
              \gg_{\rho,z_0,\epsilon} \exp(b_0(1-2\epsilon)L).     \tag{12}
$$

For completeness take a smooth nonnegative even function $\psi$ of integral one supported in $[-1,1]$. Write
$g(z)=\int\psi(t)e^{-(z-i\gamma_0)t}dt$, so $g(z_0)\ge1$. Choose $0<\eta<1$ with $e^{1/2}\eta^\epsilon<1$ and a fixed strip height beyond which $|g(z)|\le\eta$. Choose it large enough to include $z_0$. Let $P$ be the polynomial with simple roots at all the *other* divisor support points within that height, with $P=1$ for an empty list. Convolve $S$ with the compact kernel
$P(\partial_t)(e^{i\gamma_0t}\psi(t))^{*\lfloor\epsilon L\rfloor}$,
where the derivative operator is applied to the convolution power. This kernel has bounded $L^1$ norm by putting all derivatives on one factor. At $(1-2\epsilon)L$ the contribution of the chosen point is
$m_{z_0}W(z_0)e^{z_0(1-2\epsilon)L}P(z_0)g(z_0)^{\lfloor\epsilon L\rfloor}$.
All other terms within the height vanish. The rest are $O(e^{L/2}\eta^{\lfloor\epsilon L\rfloor-1})=o(1)$ in total, since $P g$ is bounded by rapid decay in the strip. Taking account of the support and norm proves (12).

Use $L=2N\log2$. A real $t$ in (12) can be replaced by $t'=2\log m$ with $1\le m\le 2^N$ and $|t-t'|\ll e^{-t/2}$. The prime and pole part of (8) changes by $O_\rho(1+t)$: there are $O(e^t)$ possible integers in the union of the supports, each prime coefficient has absolute value $O_\rho((1+t)e^{-t/2})$, and $w$ is Lipschitz. The pole part changes by $O_\rho(1)$. The omitted $G$ is uniformly bounded by (10), and the dyadic weight errors are uniformly bounded as well. Hence the selected site satisfies

$$
 |B(r_{N+1})|\gg_{\rho,z_0,\epsilon}\exp(b_0(1-2\epsilon)L).
$$

The principal two-by-two matrix in (4) at $0,N+1$ has least eigenvalue $C+9b/8-|B(r_{N+1})|$. This gives the lower rate in (5), taking $\epsilon$ arbitrarily small and then the supremum over $b_0$. Conversely all separations are $\le 2\log r_N=L+O(\sqrt N)$, so (9) and the uniform exponential bound on $S$ give the upper rate. This proves (5). By (5)–(6), condition 3 forces every divisor point onto the line with nonnegative multiplicity. RS4 gives condition 1.

## 6. Scope and verification

The arithmetic work at each stage involves just finite lengths, rational operations and ordered real algebraic comparisons. Multiplying by a common denominator gives a Hermitian matrix of cyclotomic integers with the same sign. The estimates (5)–(6) refer to the displayed normalization, before clearing denominators. The [checker](../../computations/CP-IR74/check_algebraic_sign.py) uses exact arithmetic for the trivial character and an order-four character, including its ramified prime. This tests the finite formulas. A uniform estimate on the negative part of the least eigenvalue cannot be inferred from those runs.
