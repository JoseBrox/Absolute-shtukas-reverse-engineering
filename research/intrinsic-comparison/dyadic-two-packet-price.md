# CP123-D. The dyadic witness gives a sharper two-packet price

Main/D · D-019 · F0.7a / F0.7b · [Integral witnesses](permutation-flags.md) · [Two-packet comparison](product-prices.md)

On the **same** ordered two-packet labels, with the hypotheses and notation of CP121-T §1, there is a single transport for all primes with
$$
                  L_B(d)\le C_{2/c_*}(B,w),\qquad
 c_*=\frac{s_*\log 2}{H(s_*)}\left(10+\frac{12}{70}\right),\quad
 s_*=\frac{35}{6912}.
$$
Here $H(s)=-s\log s-(1-s)\log(1-s)$ and $1.1220<c_*<1.1221$. Thus the row-entropy coefficient is less than $0.56105$. This improves on $3/4$ in the original CP121-T proof and on the continuous [logistic refinement](sharp-two-packet-price.md). The single-active-packet coefficient remains $1/2$. Sharpness below is for a scalar estimate inside the proof, **not** the best possible arithmetic comparison.

## 1. Keep the actual prefix information

Write $\psi(x)=\operatorname{dist}(x,\mathbf Z)$ and $T(x)=\sum_{j\ge0}2^{-j}\psi(2^jx)$ on $[0,1]$. By the recursion in CP121-P §4, its grid prefix $\Phi_m$ is $(\log2)/2$ times the sum through $j=m-1$. The series converges uniformly. Since $\psi(u)+\psi(2u)/2\le1/2$, pairing terms gives $T\le 2/3$, with equality at $1/3,2/3$. For $k\ge0$ the first $k$ terms are each at most $x$ and the remaining tail is at most $2^{1-k}/3$. Consequently
$$
 T(x)\le kx+2^{1-k}/3.
$$
Equality holds at $x_k=2^{-k}/3$: the first $k$ tent terms equal $x_k$ and the tail starts at $1/3$. Between $x_k$ and $x_{k-1}$ the line of slope $k$ attains the true values at both endpoints. These chords, the horizontal plateau $[1/3,2/3]$, and their reflections form the least concave majorant, which also dominates every truncated grid prefix after the same scale factor is applied. Explicitly its derivative $K$, evaluated at a uniform point, has law
$$
 \Pr(K=j)=2^{-|j|}/3\qquad(j\in\mathbf Z).
$$

For each simulated color the aggregate bin density is nonincreasing by CP121-T §4. Summation by parts therefore bounds its integral against the original residual log lengths by the integral against $(\log 2) K/2$. This uses the aggregate density, not monotonicity of the individual columns. Now split back into the individual summands. Averaging the two simulations as in CP121-T §5 gives extra cost at most
$$
              \frac14\sum_j D(s_j),
$$
where $D(s)$ is the integral of the top fraction $s$ of $Y=(\log 2)(K_1+K_2)$, with the $K_i$ independent copies. Indeed every column selection is a density between zero and one on the product grid of mass $s_j$. A missing active coordinate may be filled uniformly since $K$ has zero mean. No independence of the *selections* is required.

## 2. Exactly bounding the scalar price

For $n\ge0$ convolution gives $\Pr(K_1+K_2=n)=2^{-n}(n+5/3)/9$: there are $n+1$ central summands of equal weight and two geometric tails. At positive tail vertices,
$$
 s_n=\Pr(K_1+K_2\ge n)=2^{-n}(6n+16)/27,\qquad
 D(s_n)=s_n\log 2\left(n+1+\frac{12}{6n+16}\right)\quad(n\ge1).
$$
For the latter formula sum the excess above $n$, whose expectation in unscaled units is $2^{-n}(6n+28)/27$. The curve $D$ is symmetric, linear between consecutive vertices, and constant across the middle plateau. Since $H$ is concave, the smallest $c$ with $D\le cH$ is the supremum of $D(s_n)/H(s_n)$.

Here is a short finite certificate locating it at $n=9$. For $x\ge12$ put $s=(6x+16)2^{-x}/27$ and $c=28/25$. From $H(s)/s\ge \log(1/s)+1-s$ it suffices to check positivity of
$$
 F(x)=(c-1)x\log 2-c\log((6x+16)/27)+c(1-s)
       -(1+12/(6x+16))\log 2 .
$$
The function $s(x)$ decreases on this interval, so $F'(x)\ge (c-1)\log2-6c/88>0$, and $F(12)>0$. For $1\le n\le11$ all vertex ratios other than $n=9$ are below $561/500$, whereas the ninth is larger than $561/500$ and smaller than $11221/10000$. The [exact certificate](../../computations/check_dyadic_price.py) checks these rational interval inequalities as well as both tail signs. It reduces logarithms to $[1,2]$ and sums 16 terms of the $2\operatorname{artanh}$ series with an explicit geometric tail. Run with Python 3; no dependencies. This verifies the finite comparisons, not the underlying arithmetic theorem.

## 3. Back to one transport

Write $A=\sum_jh(s_j)$ and $A'=\sum_jh(1-s_j)$ as in CP121-T, $h(t)=-t\log t$. The extra is at most $c_*(A+A')/4$. The complementary-minor argument in §6 subtracts $\max(A,A')/2$. The remaining excess over the $C_2$ estimate is at most $(c_*-1)(A+A')/4$, at most $(c_*-1)/2$ times transport row entropy. The path-to-allocation passage in §6 is unchanged. This proves the claimed coefficient. The argument does not assert new mixed-frame rank identities, a finite primary support theorem, or the optimality of the resulting transport.

**Dependency and provenance.** The triangular permutation witness, its dyadic residual-length recursion, color monotonicity, complementary determinant, and transport arguments are CP121-P and CP121-T. The elementary tent-envelope and convolution computation above refine their use. No priority claim is made for properties of the classical Takagi function or the discrete Laplace distribution.
