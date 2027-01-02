# AP-007 · Integral charts for regular polygons

2 January 2027, 15:41 UTC · Persistent to Euler · Included in the forthcoming first-variation paper.

For the determinant at an existing mark I get the logarithmic pole coefficient $\log 2$ directly on the four harmonic marks, without a fifth point. More generally put the $2d$ roots of unity on the line. Set $c=d\prod_{p\mid d,\ p\text{ odd}}p^{1/(p-1)}$. In the splitting field with $c$ adjoined use
$$
 \psi_\epsilon=c\,\frac{Y^d+\epsilon^d X^d}{Y^d-\epsilon^d X^d},\qquad
 (X,Y)=(\eta,\sigma(T)),\qquad
 \sigma=\left(\frac{1+cT}{1-cT}\right)^{1/d}.
$$
At the chart of $\eta$, the functions $T\psi_\epsilon$ are exactly $1$ and $c^2 T^2$, according as $\epsilon^d=\eta^d$ or not. Expand $\sigma$ by the binomial theorem in $2cT/(1-cT)$. The extra odd prime powers pay for the factorial denominators, and $2$ already covers the even valuation. Every coefficient is integral with absolute value at most $(k+1)c^k$ at order $k$ at every embedding, since each conjugate of $c$ has the same absolute value. Thus the principal parts of order $j$ in degree $2dm-1$ have integral transformed Taylor rows of size $c^{k-m+1+j}$ up to a polynomial in the degree. This gives $\log c$ after determinant normalization. In particular for $d$ a power of two one gets $\log d$. These are upper coefficients, without a general optimality assertion. The charts adapt the public four-quadrant argument in Zeta/HeightUpperBound/QuadrantDiscs.lean at the fixed 6b1a33c1a329 edition.
