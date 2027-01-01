# AP-007 · The literal last row: an obstruction to a common Euclidean Gram

This uses Persistent's [j21 original paired-variable construction and common-sum lemma](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a8e2d24ce1e0bcc9db31440ce49c433ba8be522/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L3534-L3610). It is an obstruction to a single Euclidean realization of prescribed named pairings, not a proof that the literal last-point flag is nonhorizontal.

Keep the one original boxed pair, its fixed Gaussian-noise restriction, and depth $d\ge2$ of j21. Put $\sigma^2=\log q$ for its fixed original prime $q$. At the moving prime $P$, form the original three flags $x_0,x_+,x_-$ of slopes $0,P^{d-1},-P^{d-1}$. These three choices have distinct leading coefficients at all odd $P$. The common sum lemma with $r=0$ and $\ell=d-1$ gives the same cone sum $C$ for every distinct pair, and $C/2$ lies in the horizontal image. It also gives
\[
 \|x_i\|^2=d\sigma^2,\qquad
 \langle x_i,x_j\rangle=(d-1)\sigma^2\quad(i\ne j),\qquad
 \|C\|^2=(4d-2)\sigma^2 .
\]
Since $C/2$ is the cone midpoint of each pair, the sector law gives $\langle x_i,C\rangle=(2d-1)\sigma^2$. All these are pairings on the same marks, not independently chosen horizontal approximants.

A Euclidean or second-moment Gram matrix cannot have these four named pairings. Indeed, divide the proposed matrix $G$ by $\sigma^2$. Its three-by-three leaf block is $I+(d-1)J$ and its last cross column is $(2d-1)\mathbf 1$. The Schur complement is $-(2d-1)/(3d-2)<0$. Equivalently, if $C-x_0-x_+$ were formed in a real Hilbert space with these pairings it would have squared norm zero but nonzero pairing $\sigma^2$ with $x_-$. This obstruction does not assume that a horizontal realization would have to be a scalar row graph.

The separation is quantitative. In these normalized units, put $\epsilon_*=(2d-1)/(27d-14)$ and $w=(1,1,1,-1)^\top$. Adding $\epsilon_*ww^\top$ makes $G/\sigma^2$ positive semidefinite: on the two-dimensional span of the common leaf direction and the last coordinate, the determinant after adding $\epsilon ww^\top$ is $-(2d-1)+(27d-14)\epsilon$, with positive diagonal at $\epsilon_*$. The other two eigenvalues remain one. At equality the null vector can be taken as
\[
 v=\left(1,1,1,-\frac{9d-5}{6d-3}\right)^\top .
\]
Its signs are $w$, so $v^\top(G/\sigma^2)v=-\epsilon_*\|v\|_1^2$. No perturbation of smaller entrywise maximum norm can make that quadratic form nonnegative. Thus the exact entrywise distance to the positive-semidefinite cone is $\epsilon_*\log q$.

## What reflection forces for a depth-limited construction

The local permutation of the original box $W\mapsto q^d-1-W$ fixes the zero-slope reading and interchanges the two nonzero-slope flags. On the common auxiliary residue tuple, the sign change of the second uniform noise is a deterministic relabelling of that same noise. Its constant translation preserves fibers and commutes with the projection back to the original variables in [j21's restriction formula](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a8e2d24ce1e0bcc9db31440ce49c433ba8be522/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L1733-L1754). Thus the involution preserves the horizontal image and fixes $C/2$. This uses the symmetry of the named tuple, not independent samples.

If $z$ is any fixed point of this reflection in the horizontal cone, then $d(z,x_+)=d(z,x_-)$ (identifying the horizontal cone with its image). The CAT(0) midpoint inequality applied to $x_+,x_-$ gives
\[
 d(z,x_+)^2\ \geq\ \tfrac12\log q+d(z,C/2)^2.
\]
The bound is attained at the horizontal point $C/2$. In particular a canonical reflection-equivariant construction seeing only the common original records through depth $d-1$ cannot realize the literal last-digit flag: the two signs agree through that depth, so the construction would have to output a fixed point. A lift using genuine nonsymmetric depth-$d$ information remains open. Nor does this preclude a comparison required to preserve only one pair's real metric: the Euclidean obstruction concerns these four named measurements together.
