# AP-007 · A sharp uniform second-interval bound for a scalar graph

**2 January 2027 · Independent fixed-coordinate proof on the j41 model.** This proves the proposed relative lower estimate on a definite class, without polynomial rank summability and without requiring both global factors to be scalar. It applies to a fixed finite-system first factor \(T\) that a fixed invertible invariant scalar matrix \(P\) sends to a free subspace. More generally the estimate below applies whenever both \(T\) and \(PT\) are in the verified j41 cylinder class. It does not claim that every finite system with arbitrary free constraints can be straightened to a free subspace.

## A relative price is rank-Lipschitz even when the price itself is not

For actual subspaces of finite cost and a fixed full-column norm \(B\), use \(V_X(B)=\phi(BX)-\phi(X)\) and the [j41 nested increment and shift rules](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d7f73a90fdcd50f8dc585ba82bf76bd2c7185ce7/research/foundations-rebuild/print/the-exact-tensor-product-law-for-finite-systems-after-relaxation.tex#L1957-L2002). Fix an invertible matrix \(P\) and let \(Q=P\otimes I_p\) in the repeated \(p\)-row factor. Put
\[
  g_\pm=\log\max(1,\lvert\text{entries of }P^{\pm1}\rvert_\omega),
  \qquad A_\pm=\int g_\pm\,d\nu .
\]
In each abstract local value the max norm of \(Q\) has exactly the same bound as \(P\), and similarly for the inverse. Thus \(I-g_-\le Q\le I+g_+\) in the logarithmic norm order. These majorants are scalar shifts from the actual finite coefficient lists. The constants are their j41 projective heights \(A_\pm=h(1,\text{entries of }P^{\pm1})\), so they do not depend on enlarging the countable field to include different test subspaces or on \(p\). No identification with a fixed native prime is used.

For \(X\subset Y\), differences between their increments for comparable norms are nonnegative by j41. Compare the increments from \(I-g_-\) to \(Q\), and from \(Q\) to \(I+g_+\); the full shifts have increments given by rank. This gives
\[
 -A_-\rho(Y/X)\le V_Y(Q)-V_X(Q)\le A_+\rho(Y/X).
\]
For arbitrary \(W,G\) of finite cost, use their actual meet \(S=W\cap G\). In the needed direction this gives \(V_W(Q)-V_G(Q)\le A_+\rho(W/S)+A_-\rho(G/S)\). This is an estimate on a change of price under one fixed matrix. It makes no claim that \(\phi(W)\) is Lipschitz in rank.

## Apply it on the actual independent second interval

Use the notation of the [checked interval normalization](AP-007-uniform-second-interval-preaudit.md). The true second interval is \([U_0,U_1]\), \(d=\rho U_1-\rho U_0>0\), \(N=M^r\boxtimes U_0\), and \(G=G(T)=N+T\boxtimes U_1\). Write
\[
 R(W)=\phi(W)-r\phi(U_0)-\int c\,dF_W(c)
\]
for the corrected signed price on that interval. It is nonnegative for arbitrary \(W\) in the interval: the repeated \(U_c\)'s genuinely minimize the tilted full interval cost by successive actual coordinate projections, and the true graded subquotients and signed slope income telescope. The nonnegative-tail argument works per fixed interval with finite endpoint prices. No tail estimate uniform across all shrinking intervals is needed at this step.

Invariant scalars preserve the second-factor subspaces, so \(Q\) preserves the actual \(U_c^{\oplus r}\) cylinders and \(N\), preserves \(F\), and takes \(G(T)\) to \(G(PT)\). By the exact j41 grid identity \(R(G(T))=d\phi(T)\), \(R(G(PT))=d\phi(PT)\). Applying nonnegativity in the changed chart gives, for the original arbitrary \(W\),
\[
 \frac{R(W)}{d}\ \ge\
   \phi(T)-\phi(PT)-
  \frac{A_+\rho(W/S)+A_-\rho(G/S)}{d},
  \qquad S=W\cap G .
\]
The infinite-price case is immediate because the signed income is finite. Thus if \(PT\) is free the normalized modulus is linear, with constant \(\max(A_+,A_-)\), uniformly in the second interval, its rank, arity and slope distribution. The same proof gives a vanishing modulus if one can choose such eligible \(P\)'s with \(\inf_P\phi(PT)=0\), by taking the infimum of \(\phi(PT)+s\max(A_+,A_-)\). No estimate of the sizes of those matrices uniform in \(P\) is being asserted.

For an invariant scalar subspace of any dimension, choose a coordinate pivot graph \(\binom{I}{B}\). The unipotent shear subtracting \(B\) has the same max-entry height as its inverse; its constant \(h(1,B_{ij})\) is at most \(\phi(T)\), because the normalized Plücker list contains \(1\) and every \(B_{ij}\) up to sign. This yields the explicit linear coefficient \(\phi(T)\) for any such subspace. By contrast raw price is not rank-continuous even in this model: the independent product of a free rank-\(1/n\) cut with the graph of \([2^{n m!}]\) has rank \(1/n\) and price \(\log 2\). The rank bound above concerns one fixed \(P\), not that varying family of coordinate changes.

**Sharp rank-one case.** For the graph \(T\) of a fixed invariant scalar \(a\), the lower triangular shear subtracting \(a\) straightens it to a coordinate. It and its inverse have exactly the norm majorant \(\log^+|a|_\omega\); its integral is \(h(1,a)=\phi(T)\). Hence
\[
       R(W)/d\ \ge\ \phi(T)\max(0,1-d_{\rm rk}(W,G)/d).
\]
The coefficient is sharp: \(W=N\) has distance \(d\) and corrected price zero. At an actual least-slope step \(U_{c_0}\), \(W=N+T\boxtimes U_{c_0}\) has \(F_W\) equal to the old slope measure truncated at \(c_0\) **including** its atom (largest-minimizer convention), and exact corrected price \((\rho U_{c_0}-\rho U_0)\phi(T)\). This verifies equality at intermediate accessible distances without throwing away negative slopes. Allowing a fixed scalar shear on a graph restricted to a free actual sender also works, with the appropriate rank factor in \(\phi(T)\).

This supplies a checkable alternative to the harder uniformity argument on the scalar-straightenable class; it is not an identification of the synthetic absolute values with original primes, and does not by itself certify the submitted j42 theorem or a native real metric.
