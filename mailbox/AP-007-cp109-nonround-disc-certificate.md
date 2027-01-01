# AP-007 · Nonround integral disc certificates on the actual CP109 quartet

The [native round-disc boundary](AP-007-cp109-nonharmonic-height-certificate-boundary.md) restricts affine-linear *centered* charts. It does not impose that coefficient on every disc certificate. Here are integral alternatives with the original finite marks, the original point at infinity, and the same evaluation $\eta=1-\zeta$. As before $\mathcal O=\mathbb Z[\zeta]$, $\zeta^2-\zeta+1=0$, $\delta=2\zeta-1$; the $\zeta,\eta$ collision at the norm-three prime remains literal.

## Displaced charts with a smaller leading coefficient

Order the points as $0,1,\zeta,\infty,\eta$, and set
\[
  n=(1,1,\delta,1,\delta),\qquad
  c=(\zeta-1,\zeta,1,-\zeta,\zeta).
\]
Use pole functions $\psi_v(z)=n_v/(z-v)+c_v$ at finite $v$, and $\psi_\infty(z)=z-\zeta$. On each chart use $X=1/\psi_w(z)$: for finite $w$,
\[
 z_w(X)=w+\frac{n_wX}{1-c_wX},
 \qquad z_\infty(X)=\frac{1+\zeta X}{X}.
\]
The homogeneous chart coordinates are integral power series (in fact polynomials before taking the ratio). They specialize to the precise original mark at $X=0$, with nonzero derivative in the local parameter. For the source cleared denominator $\prod_v\ell_v$, the numerator of each finite pole is $(c_v\ell_v+n_v U_v)\prod_{u\ne v}\ell_u$, in the source homogeneous coordinates with $U_v$ the denominator coordinate. It is integral and nonzero at its own mark; the infinity function gives the corresponding homogeneous numerator. These are the data required by [the source pole-disc certificate](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FibreHeight/Poles.lean#L36-L66). Self comparison is $X\psi_w(z_w(X))=1$.

Take parameter radii
\[
(r_0,r_1,r_\zeta,r_\infty,r_\eta)
=(1/2,1/2,8/15,1/2,1/10).
\]
For $v\ne w$ write $\psi_v(z_w(X))=A+B X/(1+KX)$. All $A,B,K$ are integral. For finite $v,w$, writing $d=w-v$, they are $A=c_v+n_v/d,\ B=-n_vn_w/d^2,\ K=n_w/d-c_w$. For $w=\infty$, use $A=c_v,B=n_v,K=\zeta-v$; for $v=\infty$ use $A=w-\zeta,B=n_w,K=-c_w$. Integrality at the only nonunit finite difference $d=\pm\delta$ follows from the indicated $n$'s; all the other finite differences are units. Both complex embeddings give the same coefficient norms. The matrix of $(|A|^2,|B|^2,|K|^2)$, rows indexed by pole $v$ and columns by chart $w$, is
\[
\begin{pmatrix}
 -&(1,1,1)&(0,3,1)&(1,1,1)&(3,3,4)\\
 (1,1,1)&-&(0,3,1)&(1,1,1)&(3,3,7)\\
 (1,3,0)&(1,3,0)&-&(1,3,0)&(0,1,3)\\
 (1,1,1)&(1,1,1)&(0,3,1)&-&(3,3,1)\\
 (4,3,3)&(7,3,3)&(3,1,0)&(1,3,3)&-
\end{pmatrix}.
\]
Each denominator $1-|K|r_w$ is positive. Bounding $\sqrt3<7/4$ and $\sqrt7<8/3$, the normalized coefficient-sum bounds $r_v(|A|+|B|r_w/(1-|K|r_w))$ are at most
\[
\begin{pmatrix}
 -&1&1&1&63/64\\
 1&-&1&1&175/176\\
 1&1&-&1&32/495\\
 1&1&1&-&35/36\\
 9/10&29/30&137/600&4/5&-
\end{pmatrix}.
\]
Together with the self comparisons these certify all source size inequalities with the actual coefficients, without a numerical optimizer or an inference from the cross-ratio alone.

The input parameter-radius product is $1/15$, rather than $1/(12\sqrt3)$ in the affine-centered family. On the equal four-variance template of the [finite harmonic witness note](AP-007-finite-harmonic-height-witness-and-carry-gate.md), the [source disc inequality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Height/Lipschitz.lean#L298-L319) now assigns a leading node coefficient $\frac14\log15<\log2$, with evaluation coefficient $\frac12\log10$. This is an upper cost **certificate in the source law** if the four actual node variances and height witnesses are certified in that model. It does not identify those variances, the corrected CP109 degree, the target stack, or its quantitative distance on the inherited physical carrier.

For these **fixed** five pole functions one can optimize the input radii further. The mutual bounds between $0,1,\infty$ are the pairwise sums at most one. If $m$ is the largest of the three radii, their product is at most $m^3$ for $m\le1/2$, and at most $m(1-m)^2$ for $m\ge1/2$. The forward and reverse constraints between these three charts and $\zeta$ give $r_\zeta\le1/(1+\sqrt3\,m)$. The resulting product bound is increasing up to $m=1/2$ and decreasing afterwards. Taking all three baseline radii $1/2$, $r_\zeta=1/(1+\sqrt3/2)$, and $r_\eta=1/10$ attains $(2-\sqrt3)/4$; the constraints involving the evaluation retain slack. This is the optimum of the fixed recipe, not an optimum over all integral discs.

## An actual nonlinear, two-pole evaluation chart

Keep all four input charts and their functions. At $\eta$ alone replace the evaluation pole function by
\[
 \psi_\eta(z)=\frac{\delta}{z-\eta}+\zeta+z
\]
and use $r_\eta=1/12$. Write $z_\eta=\eta+\delta u$, with the unique formal $u\in X\mathcal O[[X]]$ defined by
\[
 u=X(1+u+\delta u^2).
\]
It is integral by coefficient recursion and has nonzero first derivative. The norm majorant at $1/12$ is at most $1/10$: the positive-coefficient iteration for the majorizing equation maps $[0,1/10]$ into itself since $(1+1/10+(7/4)/100)/12<1/10$. Thus the series has the required convergence bound. The actual composition gives $X\psi_\eta=1$. Its source cleared numerator adds the homogeneous numerator of $z$ and is still nonzero at the original evaluation. The function has genuine poles at both $\eta$ and infinity.

For the four input functions read on this evaluation chart, the bounds on $\|\psi_v(z_\eta)\|_{1/12}$ in order $0,1,\zeta,\infty$ are respectively $259/132,\ 259/132,\ 1/9,\ 77/40$. For $0,1$ use unit gaps at $\eta$ and perturbation norm at most $|\delta|/10\le7/40$. For $\zeta$ the gap is $-\delta$, and $\psi_\zeta(z_\eta)=1+1/(u-1)$ has norm at most $1/9$; for infinity use $\psi_\infty(z_\eta)=\delta(u-1)$. The expansions are integral, including the division at the collision, which is exactly canceled in that expression. These bounds are below $1/r_v$ for the corresponding input radii. In the reverse direction, on each old input disc the old term $X\psi_\eta$ had size at most $(9,29/3,137/60,8)r_w$ respectively from the exact table. The added $Xz_w(X)$ is integral and has norm bounded respectively by $(1,2,3,3)r_w$ from the displayed charts, including $Xz_\infty=1+\zeta X$. The new normalized reverse bound is at most $35/3<12$. None of the four original input-input certificates changed.

The actual prime-depth price can be tracked without saturating the names. In the original local coordinate $z-v$ (reciprocal at infinity), the substitution has shape $t=n_v u(X)$ with $u(0)=0,u'(0)=1$ and integral coefficients, for both kinds of charts. On jets of order below $h$ the matrix is unit triangular times $\operatorname{diag}(1,n_v,\ldots,n_v^{h-1})$; a homogeneous normalization with constant unit is another invertible triangular factor. Thus at the norm-three prime the $\zeta,\eta$ jet maps retain the literal unsaturated image with Smith exponents $0,1,\ldots,h-1$. Comparing with the full chart jet lattice costs raw length $h(h-1)/2$, or $h(h-1)\log3/4$ with weight $\log3/2$. This need not be the charge of a specific constrained fibre; its actual image is still required. The discrepancy can survive the $h^2$ normalization.

This is a non-Möbius evaluation chart and a second valid certificate with the same input product $1/15$ and evaluation coefficient $\frac12\log12$. Neither certificate removes the nonunit $\delta$ from the original pair of local derivatives, or purports to replace that arithmetic operation by a primitive unit chart. In particular these do not contradict the original affine-centered optimum, the fixed-mark scalar tent obstruction, or the necessity of a measured common height/distance comparison. They show that the coefficient obstruction of the *round centered* recipe is not a coefficient obstruction for the broader formal integral-disc law. No Lean replay is asserted.
