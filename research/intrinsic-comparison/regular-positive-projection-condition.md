# Regular positive charts need a separate projection certificate

This is a local comparison at supplied points, using the
[positive logarithmic chart](glazer-positive-logarithmic-witnesses-and-winding-lattice.md)
and Glazer's pinned [regular-real numerical step](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L4192-L4265).
It does not prove a global choice of a chart, the full Schanuel
estimate, or any result in Peano arithmetic.

## Change of regular coordinate projection

Let \(w_i=e^{z_i}>0\) at a supplied algebraic point in a field of
degree \(d\), on a real logarithmic chart \(H(w)=0\) of rank \(1\le m<n\).
The chart rows are polynomials or integer linear combinations of
logarithms of positive rational functions. Put \(J=D_zH\) and
let \(\Delta_I^{(z)}\) be its minor on a set \(I\) of \(m\)
dependent coordinates. Since \(D_zH=D_wH\operatorname{diag}(w_i)\),
\(\Delta_I^{(z)}=(\prod_{i\in I}w_i)\Delta_I^{(w)}\).
When \(\Delta_I^{(z)},\Delta_J^{(z)}\ne0\), the coordinate transition
from \(z_{I^c}\) to \(z_{J^c}\) has entries 0, 1 or signed
Cramer minor ratios. Its determinant is
\(\pm\Delta_J^{(z)}/\Delta_I^{(z)}\), by the complementary
coordinate minors of the kernel of \(D_zH\).
Thus clearing logarithmic denominators by arbitrary nonzero
row rescalings cancels in every such ratio.

For \(H_*=\sum_{r=1}^m h_{\rm pr}([J_r])+(m/2)\log m\),
Hadamard's inequality at the archimedean places and the
ultrametric determinant bound at the finite places show that the
projective height of the full minor list is at most \(H_*\).
A nonzero minor ratio therefore has absolute value between
\(e^{-dH_*}\) and \(e^{dH_*}\) at the real place. Each transition
and its inverse have infinity operator norm at most
\((n-m)e^{dH_*}\) at the supplied point. This is a tangent-space
bound invariant under row scaling; it does not assert a global
inverse or keep a neighborhood unchanged under variable rescalings.

For a concrete guard take
\(H=\log w_2-\log((M-1+w_1)/M)\), \(M\ge2\).
At \((1,1)\) the extra selector \(w_1-1=0\) gives a square
logarithmic derivative determinant of absolute value 1, but the
regular transition slope \({dz_2}/{dz_1}=1/M\) and its inverse
\(M\) saturate the row height \(h_{\rm pr}=\log M\).
At \(w_1=1/M,\ w_2=(M^2-M+1)/M^2\), use selector \(Mw_1-1=0\)
to keep that same square determinant. The positive-coordinate
slope is still \(1/M\); the logarithmic slope is instead
\(1/(M^2-M+1)\). A bounded square determinant by itself does not
give a uniform bound for all regular projections.

The size of an inverse neighborhood is yet another quantity.
Replace the positive map by \(R_M(w)=1+(w-1)/M-(w-1)^2\),
positive on \(1/2<w<3/2\), and again use the selector \(w_1-1=0\)
at \((1,1)\). Completing the square gives the first critical
point at \(w_c=1+1/(2M)\) and its value \(1+1/(4M^2)\).
The maximal symmetric source-parameter log interval of
injectivity around zero has radius \(\log(1+1/(2M))\):
any larger interval contains two points symmetric in \(w\)
around \(w_c\). The inverse branch from \(w=1\) has maximal
symmetric target log radius \(\log(1+1/(4M^2))\), since a
larger interval contains values above the quadratic maximum,
and the lower root within that interval stays in \((1/2,3/2)\).
These radii differ by a full power of \(M\), still with the
same anchored determinant.

## A native physical projection can be critical to any order

Use the join of the three actual early source stages \(B_i\)
on one [CP391 descriptor](common-active-filtered-comparison.md).
With the high coordinates zero, its three low graph vectors
have physical coordinates
\[
           (s,\ell_1,\ell_2,\ell_3)
               =(z_1+z_2+z_3,z_1,z_2,z_3).
\]
The two literal **coordinate projections** retaining respectively
the singleton source and the actual arm-1 word keep \(s\) and
\(\ell_1\) on this graph. The corresponding strict restrictions of
the low graph are zero. This uses the join at the actual source
grade, not an assertion that the full graph belongs to a single
matching stage.

Place the declared positive sheet
\(z_1=t,\ z_2=\log(G_r(e^t)/e^t),\ z_3=0\), with
\[
 G_r(w)=\frac{2(w+1)^r+(w-1)^r}{2(w+1)^r}
       =1+\tfrac12\left(\frac{w-1}{w+1}\right)^r .
\]
Both polynomials have strictly positive coefficients. At \(w_0=1\)
anchor by \(w-1=0\). For all \(r\ge2\) the entire mixed Jacobian
of the anchored logarithmic system is the same, with rows
\((1,0,0),(1,1,0),(0,0,1)\) in the \(z\) variables.
The source-only read, however, is
\(\log(1+\tfrac12\tanh(t/2)^r)\), which has exact order \(r\)
at zero. For even \(r\) there is a fold, with two distinct
nearby arguments giving the same source. For odd \(r\) the
map is strictly monotone and its inverse has sharp local
Hölder exponent \(1/r\). The arm-1 read retains \(t\) exactly.
An arbitrarily small *regular* source derivative while the
anchor determinant remains 1 is obtained with
\(G(w)=(w+1+\epsilon)/(w+1)\), \(\epsilon>0\);
its absolute value at \(t=0\) is
\(\epsilon/[2(2+\epsilon)]\).

## A certified local inverse modulus for a rational read

For this last one-dimensional type, let \(G=P/Q\) be positive
on the positive axis with positive-coefficient Laurent polynomials
over the rationals. A common shift of exponents and positive
scale make them integer polynomials without changing \(G\).
Put \(D=\max(\deg P,\deg Q)\ge1\),
\(B=\max(1,\|P\|_1,\|Q\|_1)\), and let \(w_0>0\) have degree
at most \(d\) and height at most the integer \(H\).
If \(G\) is constant there is no recovery. Otherwise set
\[
 W(w)=Q(w_0)P(w)-P(w_0)Q(w),\quad
 r=\operatorname{ord}_{w_0}W\le D .
\]
The coefficients \(c_j\) in the Taylor expansion of \(W\) are
values \(A_j(w_0)\), with \(A_j=QP^{[j]}-PQ^{[j]}\), where
\(P^{[j]},Q^{[j]}\) are Hasse derivatives.
Their degrees are at most \(2D\) and their coefficient norms
at most \(C_0=2^{D+1}B^2\). The height estimate gives
\[
 |c_r|\ge\epsilon=(C_0 2^{4DH})^{-d}.
\]
Put \(L=2^{-2dH}\le w_0,\ K=2+2^{2dH}\),
\(C=C_0K^{2D}\), and
\(\rho=\min(1,L/(12D),\epsilon/(4D^2C))\).
For \(y=w-w_0\) with \(|y|\le\rho\),
\[
 |W-c_r y^r|\le\tfrac14|c_r|\,|y|^r,\qquad
 |W'-r c_r y^{r-1}|\le\tfrac14|c_r|\,|y|^{r-1}.
\]
These follow by summing the remaining Taylor terms and their
derivatives. Positivity gives \(0\le Q'/Q\le D/w\le2D/w_0\).
The exact derivative
\[
  (\log G)'=\frac{W'-WQ'/Q}{P(w)Q(w_0)}
\]
therefore has sign \(c_r y^{r-1}\) and absolute value at least
\(r\epsilon |y|^{r-1}/(2B^2K^{2D})\) off the center.
Integrating on one side of the anchor, or across it when \(r\)
is odd, gives
\[
 |\log G(w)-\log G(w')|\ge
       \frac{2^{-r}\epsilon}{B^2K^{2D}}|w-w'|^r .
\]
In logarithmic argument use the additional factor \((L/2)^r\).
The anchored Taylor upper bound proves sharpness of the
inverse exponent. The constants are rational and their
construction is primitive recursive in the finite stated
data. This is a supplied-point, declared one-variable modulus.
It does not substitute for the source's higher-dimensional
isolated-value theorem.

[Exact controls](../../computations/check_regular_positive_projection_condition.py)
check the physical projected words, derivative examples, and
finite rational families realizing the conditioning obstruction.
