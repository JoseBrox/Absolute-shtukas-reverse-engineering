# Cofinal determinant price for an actual real jet installation

1 January 2027 · Independent quantitative test on the [real fixed-mark correction shell](AP-007-real-jet-extensions-with-fixed-old-marks.md). The coefficient lattice of this shell and its unsaturated jet image are related by a literal isomorphism of rational spaces. Their volumes in the two **different** real metrics nevertheless have a quadratic mismatch. This is a gate for identifying the source's standard named jet degree with an installed physical degree, not a computation on the unknown entire native dependent HN section.

## Exact volume in the installed monomial metric

First keep the old coefficient prefix by a power of $X$; that shift is an isometry of installed monomial coefficients. Suppress fixed common chart and cap scales. The smallest full real numerical correction shell for the next $r$ complex jets above order $k$ is
\[
  \Delta=X^a(1+X^2)^k R,\qquad
  R\in\mathbb Z[X],\quad \deg R<2r .
\]
An inherited raw chart can install these actual coefficients on copies of one fixed physical column. This measures the monomial coefficient norm, not the norm of the unevaluated $R$ inputs or their Gaussian preparation limbs. Multiplication by the monic polynomial gives the actual primitive coefficient support lattice. In the monomial basis of $R$, the even and odd blocks of the real Gram matrix coincide, with
\[
 (G_{k,r})_{ij}=\binom{2k}{k+i-j},\qquad 0\le i,j<r .
\]
The cross-parity blocks are zero and the entries follow from convolution of the two sequences of coefficients of $(1+X^2)^k$. Therefore the log real covolume (both real blocks, in their inherited support metric) is $\log\det G_{k,r}$, not one-half of that number.

The exact determinant is
\[
 D_{k,r}=\det G_{k,r}=\prod_{j=0}^{r-1}
            \frac{(2k+j)!\,j!}{(k+j)!^2}.
\]
For a short proof, write $D_r(a,b)$ for the Toeplitz determinant with entries $\binom{a+b}{a+i-j}$. Desnanot–Jacobi gives
\[
 D_r(a,b)D_{r-2}(a,b)=D_{r-1}(a,b)^2-
                       D_{r-1}(a+1,b-1)D_{r-1}(a-1,b+1).
\]
For the proposed product with numerator $(a+b+j)!j!$ and denominator $(a+j)!(b+j)!$, the shifted-product ratio to $D_{r-1}^2$ is $ab/[(a+r-1)(b+r-1)]$, and the consecutive-factor ratio on the left is $(r-1)(a+b+r-1)/[(a+r-1)(b+r-1)]$. Their sum is one. The cases $r=0,1$ are immediate, and $a=0$ or $b=0$ is triangular. This proves the identity by induction. Exact integer elimination checked the symmetric identity independently for all $0\le k\le18$ and $1\le r\le16$ (304 cases).

## Compare the actual jet lattice, not its primitive target

The [actual jet-image calculation](AP-007-real-jet-extensions-with-fixed-old-marks.md) shows that the image of this very lattice in its $r$ next complex Taylor coefficients, with the **standard** real jet metric, has log covolume
\[
 [2kr+r(r-1)]\log 2 .
\]
All of that index is at the dyadic place. It is the unsaturated image, with no change of named read. The map is full at eligible odd places. Thus the exact log-covolume difference, standard metric on the actual jet lattice minus installed real physical lattice, is
\[
 [2kr+r(r-1)]\log 2-\log D_{k,r}.
\]
Multiplying both ends by the same prescribed cap scale $B$ adds $2r\log B$ to each real covolume and does not change this difference. Fixed column norm factors contribute only $O(r)$, or cancel if used consistently; use one-half of these real-dimension log volumes if normalizing per field degree over $\mathbb Q(i)$. An additional fixed monic product of old integer-node factors adds $r\log\mathrm N(A(i))=O(r)$ to the standard jet volume. On installed coefficients it changes the log volume by $O_A(r\log(k+r+2))$: treat multiplication as convolution, bounded above by a fixed circle norm, and below by a fixed constant for factors with roots off the unit circle and by the reciprocal of the degree bound per root on it (invert a first difference by finite cumulative sums). Thus fixed old rational-node factors do not affect the limit below.

Already Hadamard gives $\log D_{k,r}\le 2kr\log2$, so the mismatch is at least the baseline $r(r-1)\log2$ (without fixed norm/mark factors). More importantly, it is still of quadratic size **after subtracting that baseline**. If $k/h\to K>0$ and $r/h\to R>0$, Stirling and a Riemann sum give
\[
 \frac{\log D_{k,r}}{h^2}\ \longrightarrow\
 \int_0^R \big[(2K+x)\log(2K+x)+x\log x-2(K+x)\log(K+x)\big]\,dx .
\]
The integrand at $x=0$ is $2K\log2$, and its derivative for $x>0$ is $\log(x(2K+x)/(K+x)^2)<0$. Thus the limit is strictly below $2KR\log2$. A scalar normalization of the standard output does not account for the difference between the two cofinal real metrics.

Here subtraction of the baseline means a difference of two actual colengths relative to the same primitive ambient jet lattice; it is not an assertion that the two actual images are nested. For example at $r=2,k=1$, the jet $2i+t$ is in the new image but not in $j_i(\mathbb Z[X])$ at $k=0$: matching its constant with $2X$ leaves derivative $-1$, outside the unconstrained real lower-vanishing grade $2i\,\mathbb Z[i]$.

Nor does allowing further integral polynomial coefficients repair this comparison in the installed metric by changing the target lattice. With $s$ extra pairs of coefficient directions, the unchanged $r$-jet image has kernel $(1+X^2)^{k+r}\mathbb Z[X]_{<2s}$, up to the fixed prefix. The exact-sequence quotient with the inherited orthogonal metric has covolume $D_{r+s,k}/D_{s,k+r}$. It is no larger than $D_{r,k}$ because on each target the old minimal-degree lift is still an allowed lift. This is the quotient by the **actual** kernel; the target index is still the same index computed above.

The rational Taylor map of course transports determinant lines, and the product formula cancels the determinant of that **coordinate change** against its finite index when the real metric is transported along with it. If the jet target carries the actual transferred quotient metric, its physical covolume agrees by construction with the installed coefficient covolume. It is not then the standard jet metric. This distinction is the obstruction: matching the actual finite read matrices and their unsaturated images does not identify their standard jet volume with an installed inherited physical one. It leaves open a genuinely better physical carrier, an actual source witness whose real metric agrees with the transferred one, and comparisons on the true dependent HN submodule rather than this full numerical shell.

## A lower bound on actual dependent grades inside this shell

This full-shell calculation also gives a comparison for a submodule **if** it is actually realized inside the installed shell. In the case $A=X^a$, fix the first $j$ new jets to zero literally, not just at a cap. The remaining full-shell lattice is $X^a(1+X^2)^{k+j}\mathbb Z[X]_{<2(r-j)}$. In the quotient by the next such lattice, use the actual first remaining complex coefficient in the real integral input basis, so that its named jet value is multiplied by $i^a(2i)^{k+j}$. The induced metric on that input coefficient is a scalar times the identity, by the separate identical even and odd blocks. Its squared scalar is exactly
\[
 \Gamma_j^2
  =\frac{D_{r-j,k+j}}{D_{r-j-1,k+j+1}}
  =\frac{\binom{2(k+j)}{k+j}}
         {\binom{2(k+j)+r-j}{r-j-1}} .
\]
No projection onto the named jet target is given a new metric here; this is the quotient of the original coefficient metric. For a dependent subspace of the shell take the **actual** consecutive kernels and their actual images in this same input coefficient, with whatever rank occurs. A least lift inside the subspace has a smaller set of available tails than a full-shell lift. Its induced metric on that grade is therefore at least $\Gamma_j^2$ times the same retained coefficient metric (and the same comparison after tensoring an actual common internal metric). Equality holds precisely when the full-shell least representatives on the retained grade lie in the relevant dependent section. The finite grade images are those of the actual dependent lattice, before and after the actual local move; they need not be primitive or the full-shell images.

Consequently scalar coordinate changes on these grades can be removed from an all-place budget only by carrying their inverse scalar in the real quotient metrics and the exact multiplied image lattices at the finite places. The remaining native grade indices and the possibly larger least-lift norm of the dependent section do not disappear. This gives a checkable equality condition for a proposed physical realization of the dependent block, not proof that the original source sections satisfy it.

For a narrow high-order block $r\le k/2$, this comparison forces a positive baseline real price even for dependent ranks. Put $K_j=k+j$, $R_j=r-j\le K_j/2$. The central binomial lower bound and entropy upper bound for the denominator give
\[
 \log\Gamma_j\ge c_0 K_j-\tfrac12\log(2K_j+1),
 \qquad c_0=\tfrac14\log(4096/3125)>0.
\]
Indeed $\binom{2K_j}{K_j}\ge4^{K_j}/(2K_j+1)$ and the denominator is at most $\exp((5/2)K_j H_b(1/5))$. In unit repeated coefficient coordinates, if total retained rank is $s$ (using the same real/field normalization on both sides), the actual baseline log-volume is at least $c_0 k s-O(s\log(k+r+2))$, plus any actual integral grade deficits and fixed metric scale. If the original $Q$ move releases a measured degree, adding that actual release back to the moved price gives this baseline lower bound; unchanged other-place indices are not replaced by zero. No inequality between the original source gain and this lower bound is claimed. In particular it is not shown that the actual source input satisfies this monomial metric rather than the separate inherited norm on the Gaussian preparation limbs.
