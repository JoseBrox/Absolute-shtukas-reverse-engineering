# The explicit cyclotomic cores do not nest as full flags from thirds to sixths

The [cyclic-opposition construction](cyclotomic-three-color-core.md) gives exact integral block-projection readings on each grid. Coarsening retains those readings: a union of coarse blocks is a union of fine blocks and the third prefix at a coarse boundary is one of the fine prefixes. **Full flag restriction is stronger.** Coarsening the displayed size-six core to thirds does not give the displayed size-three triple, even after any positive amplification on either side and rational restriction of scalars. A fixed scalar-array test distinguishes them. This does not preclude other nested constructions, nor contradict agreement of the tested block projections.

## A monodromy readable by scalar arrays

Use the cyclotomic core on \(3m\) nodes \(x_i=q^i\) and group consecutive \(m\) nodes into coordinate blocks \(E_1,E_2,E_3\). Its three first steps at mass \(1/3\) are \(P_1=E_1,P_2=C_m,P_3=E_3\), which split the ambient module: \(C_m\) projects isomorphically onto the middle block. The steps at mass \(2/3\) are \(H_A=E_1\oplus E_2,\ H_B=E_2\oplus E_3,\ H_C=C_{2m}\).

For \(u\in P_1\), the equations
$$
 u+p\in H_B,\qquad p+z\in H_A,\qquad z+u'\in H_C,
 \quad p\in P_2,\ z\in P_3,\ u'\in P_1
$$
determine \(p,z,u'\) uniquely. Write \(u'=Tu\). Each containment can be encoded by adjoining a variable in the indicated \(H\)-step and equating it to the sum, so this is an ordinary raw scalar array on the named cuts. Repeating \(k\) cycles to get \(u_j=T^j u_0\), then imposing \(\sum_{j=0}^k f_j u_j=0\), yields exactly \(\ker f(T)\) for any given integral polynomial \(f\).

Let \(\operatorname{ev}_i\) evaluate degree \(<m\) polynomials at the \(i\)-th block. Put \(W=\operatorname{ev}_1\operatorname{ev}_3^{-1}\), and let \(D_i\) be the diagonal of values at block \(i\) of \(Q_2(X)=\prod_{j=m+1}^{2m}(X-q^j)\). The first two equations give \(p=-\operatorname{ev}_1^{-1}u\) in polynomial coordinates and \(z=W^{-1}u\). In the third equation the degree \(<2m\) polynomial vanishes on the middle block, so it is \(Q_2\) times a polynomial of degree \(<m\). Therefore
$$
 T=D_1WD_3^{-1}W^{-1}.
$$
All the displayed inverses are integral over the cyclotomic order by the unit-difference property. Reversing the indices (which interchanges end blocks and preserves the middle block) shows
$$
 \det T=\frac{\det D_1}{\det D_3}=(-1)^{m^2}q^{-m^3}.
$$
Indeed the reflected denominator factor at \((i,j)\) is \(-(q^i-q^j)q^{3m+1-i-j}\); sum the exponents over first-block \(i\) and middle-block \(j\).

For any \(m\ge2\), this \(T\) is nonscalar over the cyclotomic coefficient field. Every entry of \(W\) is a unit by its explicit Lagrange formula with disjoint nodes and unit differences. The identity \(D_1W=tWD_3\) would force \(D_1,D_3\) each to be constant. If \(Q_2\) is constant on the first block, it differs by a constant from the monic first-block polynomial \(Q_1\); their \(X^{m-1}\) coefficients instead differ by \((1-q^m)\sum_{i=1}^m q^i\) up to sign, a unit since \(\sum_{i=1}^m q^i=q(1-q^m)/(1-q)\). Thus coefficient-linear amplification already cannot identify these coarsenings with a size-three core.

## A stronger rational obstruction at \(m=2\)

For \(m=1\), the operator is \(T=-q^{-1}\), of finite order. For \(m=2\), direct substitution in the two-by-two formula gives
$$
 \det T=q^{-8},\qquad
 \operatorname{tr}T=-\frac{(q^2+q+1)(q^4+2q^3+2q+1)}{q^7}.
$$
For a reproducible verification without a symbolic algebra package, see [the integer-polynomial checker](../../computations/check_cyclotomic_refinement.py). In the standard embedding \(q=e^{i\theta}\) with \(\theta=2\pi/(PQ)\), the rescaled matrix \(q^4T\) has determinant one and real trace
$$
 -(1+2\cos\theta)(2\cos2\theta+4\cos\theta)<-2,
$$
since \(P,Q>6\) imply \(\theta<\pi/6\). Consequently at least one eigenvalue has absolute value greater than one, also before rescaling. After restricting scalars to the rationals and then extending to \(\mathbf C\), the chosen embedding contributes a direct summand of the rational monodromy, so it retains this eigenvalue. The size-six coarsening never has finite-order monodromy. By contrast all eigenvalues of every size-three monodromy, from any permitted conductor, have finite order, which amplification preserves.

More concretely, fix a size-three core and let \(M\) be the order of its monodromy. The raw array above with \(f(t)=t^M-1\) has kernel equal to the full first step in that core, but misses a nonzero part of the first step in the size-six coarsening. Amplification multiplies domain dimension and kernel dimension by the same factor, so their normalized ranks differ. Thus the obstruction is visible to ordinary scalar-array restriction tests, not just to an abstract choice of common adapted basis.
