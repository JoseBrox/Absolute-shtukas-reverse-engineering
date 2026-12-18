# Exact small-scale height budget for polynomial Gauss rows

This extends the [column-tag budget](gauss-tagged-rows.md) to arbitrary polynomial columns on the scope of the [common integral polynomial atlas](polynomial-gauss-atlas.md). It is a two-site estimate and not the full Newton-cut deformation theorem of [OpenAI's A5](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1402-L1414).

Fix an integral Laurent-polynomial matrix $T(U)$ of formal rank $q>0$ at distance $w>0$ and geometric Gauss weight vector $t$. For $1\le k\le q$, let $A_k$ be the least $t\cdot e$ of a nonzero coefficient in a $k$-minor, and let $C_k>0$ be the gcd of **all** integer coefficients on that minimum-weight face, taken across all $k$-minors. Set $A_0=0$ and $s_k=A_k-A_{k-1}$. These are increasing geometric Gauss pivot valuations. Define
$$
 \omega_k=\frac{e^{-s_k/w}}{\sum_i e^{-s_i/w}},\qquad \omega_{q+1}=0 .
$$
Write $H$ for the geometric two-site value and $P_p(\lambda)$ for its finite-place Gauss counterpart with coefficient valuation $\lambda\log(p)\,v_p$. Then
$$
 0\le \sum_p(H-P_p(\lambda))
   \le \lambda\sum_{k=1}^q(\omega_k-\omega_{k+1})\log C_k.
$$
The right-hand coefficient is the **exact right derivative at zero**, so it is the least possible slope of a linear upper bound through zero. On a common exact witness the coefficient, read from the normalized values, is independent of the choice of witness.

Indeed, if $B_k$ are the cumulative local orders, integrality gives $B_k\ge A_k$; the least $p$-valuation of a coefficient on the exposed face gives $B_k-A_k\le\lambda\log(p)v_p(C_k)$. The convex function
$$
 \Phi(B)=w\log\sum_i e^{-(B_i-B_{i-1})/w}
$$
has derivative at $A$ in component $k$ equal to $-(\omega_k-\omega_{k+1})$. Its tangent bound gives the claimed upper bound. The segment between two cumulative order vectors has increasing consecutive differences, on which every component of the gradient has nonpositive sign. This also proves the nonnegative loss. Outside primes dividing the product of the $C_k$, the loss is zero at every scale. For sufficiently small positive $\lambda$ no strictly higher-weight term can win: there are finitely many positive weight gaps, and the exposed face pays extra at most $\lambda\log C_k$, uniformly over primes. Therefore the bound on each $B_k-A_k$ is exact there, and differentiating at zero proves the slope. If the matrix is a packet realization, subtracting the common wire log term leaves these losses unchanged.

Let $K_k=\sup_{|U_i|=1}\|\bigwedge^k T(U)\|_{\rm op}$. Fourier extraction bounds each coefficient of a minor by $K_k$, so $\log C_k\le\log K_k$. In particular the slope is at most $\log\sup_{|U_i|=1}\|T(U)\|_{\rm op}$, since $K_k\le(\sup\|T\|_{\rm op})^k$ and $\sum_k k(\omega_k-\omega_{k+1})=1$. This gives the unit-torus Frobenius upper bound as well. For $T=\left(\begin{smallmatrix}2&1+3U\\0&4U\end{smallmatrix}\right)$ and $t>0$, the face contents are $1$ and $8$. The loss at $2$ is exactly
$$
 w\log\frac{1+e^{-t/w}}{1+e^{-t/w}2^{-3\lambda/w}},
$$
and all other primes contribute zero. This is a polynomial-column estimate, not a comparison for arbitrary moving Newton cuts or their archimedean deformations.
