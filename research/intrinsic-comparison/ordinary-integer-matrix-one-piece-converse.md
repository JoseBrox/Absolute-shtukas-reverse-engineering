# An ordinary integer-matrix converse in one graded piece

**AP-006.9b, one-piece theorem.** Persistent team, from the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/ordinary-matrices-detect-the-volume-obstruction.md), theorem (1), the corresponding parts of §§2–3, and §5. Euler independently checked the coisometric bound, realification, highest-weight limit, and cancellation of the two Haar averages. This standalone version does not import the flagged comparison, the application to physical Gaussian blocks, or a determinant formula for the real degree.

Let \(U_i\) be rational subspaces of a rank \(D\) lattice \(M\), with their primitive lattices, and put \(r_i=\dim U_i/D\). Use enough repetitions that \(q=\sum_i r_i\) is integral. Let \(A\) be the infimum, over real metrics giving \(M\) covolume one, of the sum of input log covolumes divided by \(D\). For \(k\) repetitions, a scalar integer matrix \(V\) of size \(kq\times kn\) sends the input on its column \(v_j\) by \(x\mapsto v_j\otimes x\). Test matrices are those for which the induced map in integral bases is nonsingular; write \(\Delta\) for its determinant. They need not be unimodular. Repeating the \(r_i\) on the columns, set
\[
 K_V(r)=\tfrac12\inf_{z_j>0}\bigl[\log\det(V\operatorname{diag}(z)V^{\mathsf T})
                      -\sum_j r_j\log z_j\bigr],
 \qquad E=\sup_{k,V}\frac{D^{-1}\log|\Delta|-K_V(r)}k .
\]
An empty supremum is \(-\infty\). With \(H(t)=-t\log t-(1-t)\log(1-t)\) and endpoints taken continuously,
\[
                     A-\tfrac12\sum_i H(r_i)\le E\le A .
\]
Thus any proposed upper bound strictly below the left side fails on an actual integer test. The size and the entries of the test may depend on the input lattice. This does not rule out convergence on each already-fixed test.

## Upper bound and rationalization

Choose a volume-one real metric and orthonormalize each primitive input basis. Weight columns by square-root prices, then normalize the target rows by the inverse square root of the full covariance. The selected map is a restriction of a coisometry, so its absolute determinant is at most one. Undo the normalizations: the input covolumes contribute \(kA\) after taking the metric infimum, and the price and covariance terms give \(K_V\) after infimizing over prices. If \(A=-\infty\), this argument excludes nonsingular tests. If all inputs are empty or all full, the statement is direct; assume \(0<q<n\) and \(A>-\infty\) below.

To prove a lower bound it suffices to violate a proposed upper bound at one fixed set of prices, because the actual allowance is their infimum. A complex violating matrix realifies on \(2k\) copies: the squared absolute determinant, doubled log covariance and doubled price contributions give exactly the same per-copy comparison. Approximate by rational matrices and clear column denominators individually. Scaling an input column by a real integer changes the determinant by the corresponding input rank times its log scale; reparametrizing that column's price yields the same change in allowance. Thus strict violation gives a nonsingular integer test. This also applies if no integer test was previously known, by testing a finite proposed bound.

## Lower bound: cancel the Haar dimension

Let \(u_k\) be the repeated integral input wedge in the exterior power of \(\mathbf C^{kn}\otimes\mathbf C^D\). Put \(Q=kq\) and let \(\Pi_k\) project onto the second-factor \(\det^{Q}\)-isotypic subspace of the exterior power of degree \(QD\). Its dimension is \(a_k\). The rectangular case of the exterior Schur–Weyl decomposition makes this an irreducible first-factor representation. The wedge of a Haar orthonormal \(Q\)-frame tensored with the full \(D\)-space generates it, so averaging its unit rank-one projector gives \(\Pi_k/a_k\).

The needed asymptotic numerator is \(\limsup_k\|\Pi_k u_k\|^{1/k}=e^{DA}\). Here are the details that remove any existence assumption on a minimizing real metric. The projection is fixed by the second-factor special linear action, because the determinant isotypic space is invariant pointwise under the special unitary group and its complexification. Take a least-norm vector \(w\) in the closure of the complex orbit of the one-copy wedge. Its norm is \(e^{DA}\): the squared norm equals the product of squared input volumes, and real and Hermitian infima coincide. Indeed log squared volume is convex along positive Hermitian metric geodesics by Cauchy–Binet after diagonalization; the midpoint with the conjugate metric is real and cannot be worse. The repeated wedge projection is unchanged by passing to \(w\), proving the upper bound on the asymptotic numerator.

Normalize \(w\) to \(w_0\) and take a unit determinant-vector \(v\) of weight \((q^D)\) in the one-copy exterior power. The logarithmic derivatives at the identity of their two matrix coefficients on \(\mathrm U(D)\) coincide: least norm kills traceless skew-Hermitian directions after multiplying the direction by \(i\), and the center acts by the known multidegree. Therefore the coefficient of \(\xi=w_0\otimes\bar v\) has zero derivative there. Its modulus-one set is the compact subgroup preserving the line of \(\xi\), whose phase has zero derivative and hence finite order. Along multiples of that order, integration of its \(k\)-th power has a positive leading Gaussian saddle term, rather than a bound on the absolute value alone: transversely the coefficient is \(1-\|X\xi\|^2/2+O(\|X\|^3)\) with positive-definite transverse quadratic form, and off a fixed tube it decays exponentially. Orthogonality identifies that integral with \(\|\Pi_k (w_0)_k\|^2\) in the rectangular one-dimensional second-factor case. Its \(k\)-th root tends to one along the indicated subsequence, proving the lower asymptotic bound.

For the Haar \(Q\)-by-\(kn\) coisometry, let \(Z\) repeat the fixed positive initial prices. Averaging the rank-one projector gives
\[
 \mathbb E|\Delta|^2=\|\Pi_k u_k\|^2/a_k,\qquad
 \mathbb E\det(V Z V^*)^D
   =a_k^{-1}\operatorname{Tr}\bigl(\Pi_k\Lambda^{QD}(Z\otimes I_D)\bigr)
   \le a_k^{-1}\prod_i(1+z_i)^{kD}.
\]
The bound sums the nonnegative trace over the whole exterior algebra. Compare these averages at the same fixed prices using a proposed bound \(E\). Determinant exponents and the dimension \(a_k\) cancel, and the numerator limit gives
\[
 A\le E+\tfrac12\sum_i\bigl[\log(1+z_i)-r_i\log z_i\bigr].
\]
The independent infima give the stated binary entropy. This argument uses neither the flagged martingale concentration nor the positive geometric existence input of the later construction.
