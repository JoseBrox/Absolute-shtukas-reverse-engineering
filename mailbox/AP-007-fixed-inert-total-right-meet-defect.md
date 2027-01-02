# Fixed inert reduction does not preserve the named total/right meet

**AP-007, 2 January 2027.** Local paired derivation and independent check on the actual named cuts in the j20/j26/j27 measured model. This is a depth-one subdiagram result, not a physical lattice construction.

Let \(A=(T_1)_\Omega\) be the actual first total step and \(B=u_r\) the old high right step. Use the same thresholds \(\Omega=c+c'+6\kappa<0\), \(r=d_u/2>0\) as in the [original residual and its named cuts](AP-007-positive-moving-last-point-residual.md) and [symmetric denominator](AP-007-symmetric-measured-residual-two-old-rights.md). Take an admitted old inert parameter \(S>20\) with the full residue depth of j26; let \(v\) be its place. Restrict both positions to the same central event \(1/\sqrt2\le s\le512\), where \(s^2=\Lambda\) is the common variance. In the following, ranks and inclusions are restricted by that common event.

**Claim.** \((A\cap B)[v,1]\subsetneq A[v,1]\cap B[v,1]\), with strictly positive normalized-rank excess.

**Proof.** In [the j27 compatible low/high law](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0bd4a0f588df4d65dc4fff5d4062069bee924aed/research/foundations-rebuild/print/the-measured-witt-quotient-in-the-arithmetic-determinant.tex#L1090-L1163), the low block \(T_1\) uses the first identity-sheet digit and the first two conjugate-sheet digits on the interval \((1/2,3/2]\), with weight \(x\) there. Each digit has squared norm \(1\), by the [low weight normalization](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0bd4a0f588df4d65dc4fff5d4062069bee924aed/research/foundations-rebuild/print/the-measured-witt-quotient-in-the-arithmetic-determinant.tex#L921-L931). Thus the conditional standard deviations of \(T_1\) and \(u\) are \(s\sqrt3\) and \(s d_u\). They are independent given the central data in the generic joint flat, because their spectral supports are disjoint.

At the fixed place take the common representatives in \((10S^2,10S^3]\). The actual [orbit sorting rule](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7851a783339356f2c38845abcb914af14fa6e11/research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L274-L317) shifts the above low interval by \(S^3\) and swaps the two sheets. Its identity digit is then on the conjugate orbit that supports the [old right suffix](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7851a783339356f2c38845abcb914af14fa6e11/research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L368-L405); the two low conjugate digits on the opposite orbit do not pair with this suffix. On \(1<x\le3/2\) the first right weight is \(x(S^2+S+1)f_n(x)\); outside the overlap the product is zero. Consequently the dot product of the reduced profiles is
\[
  C=(S^2+S+1)\int_1^{3/2} x f_n(x)\,dx>0 .
\]
These two sorted separated readings are diagonal on the same recorded tuple and give the ordinary compatible Gaussian pair, with the old marginal norms and covariance \(s^2C\). In particular \(\theta=C/(\sqrt3\,d_u)\) lies in \((0,1)\); the unused low digits make Cauchy–Schwarz strict.

For every fixed \(s\) in the common slab and standardized high value \(z\ge r/(s d_u)>0\), the conditional standardized first total has mean \(\theta z>0\) and variance \(1-\theta^2<1\). Its upper probability at the negative threshold \(\Omega/(s\sqrt3)\) strictly exceeds the generic upper probability at that threshold. The high marginal is unchanged. Integrating over the high event and then the common positive-mass slab gives strictly larger rank of the fixed meet. Here [the common variance theorem and primitive ray rules](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-joint-law-of-arithmetic-filtrations.tex#L2720-L2753) identify the very same central event and preserve the rank of the generic meet after reduction. Monotonicity puts that reduction inside both separately reduced steps. The rank comparison is therefore a strict inclusion of the stated subobjects, not a comparison of unrelated marginal curves.

**Primitive consequence, conditional on a faithful finite stage.** If the two steps and their generic meet are faithfully represented by primitive intersections of subspaces with the same finite lattice over a DVR, the excess at depth one is the dimension of the uniformizer-torsion space in the lattice modulo the sum of those two intersections. Indeed tensor the kernel–sum sequence of the two intersections with the residue field and compare the two image embeddings into the ambient residue lattice. Equivalently a positive excess requires nonzero Smith exponents, not any bound on their individual size. It rules out a stage preserving all the named marked meets by treating fixed reduction as intersection-commuting.

The proof concerns the named total component \(A\), not the full \(H_J\) denominator with its mixed trace. It does not construct a faithful finite CP397 stage, identify either physical channel with the fixed-S quotient, show growth of the Smith exponents with depth, or supply an inherited real metric or a height bound. A genuinely nonsplit lift can in principle retain the defect.

## Three total steps, still without the trace

The same defect is strict for the sum \(H_T=(T_1)_\Omega+(T_1^\sigma)_\Omega+(T_2)_\Omega\) against \(B=u_r\) on the same slab. This is the three-total subdiagram in the [symmetric setup](AP-007-symmetric-measured-residual-two-old-rights.md), not all of \(H_J\).

In the original first block the first two totals use respectively \(X_0,V_0,V_1\) and \(X_0,X_1,V_0\); the last total uses both depth-two sheets in the second block. Since a low digit has squared norm one, the low Gram is
\[
  M=\begin{pmatrix}3&2&0\\2&3&0\\0&0&4\end{pmatrix}.
\]
It is unchanged by the fixed sorting: the entire low band enters the common window after the same \(S^3\) shift and sheet swap, each original low height occurs at most once per oriented orbit, and its two-digit profiles are already decreasing. Alongside the right profile the calculation uses at most \(N+2\le2N\) digits per orbit (\(N=9n\)), within the actual full law specified by j26. These four sorted profiles are on common separated orbit flags, so their conditional covariance is the ordinary compatible Gram times \(s^2\). The three cross entries with \(u\) vanish generically. Each is nonnegative after sorting, and the first is the strictly positive \(C\) computed above. The generic and fixed joint covariance matrices are positive definite: \(M\) is positive definite, and the high right has a nonzero component disjoint from the low profiles (for instance the shifted orbit piece \(2<x\le5\)). Linear interpolation of the covariance matrices remains positive definite.

First compare the low sum alone. Its conditional rank is the probability of the union of the three upper cuts. The low Gram and the central slab are unchanged, so rank preservation plus the monotone inclusion of the sum of the three reduced steps into the reduction of their sum makes that inclusion an equality. No general assertion that reduction preserves sums is used.

For the meet of this sum with \(B\), fix \(s>0\). Its conditional rank is
\[
  \Pr(u\ge r)-\Pr(T_1<\Omega,\ T_1^\sigma<\Omega,\ T_2<\Omega)
       +\Pr(T_1<\Omega,\ T_1^\sigma<\Omega,\ T_2<\Omega,\ u<r).
\]
The first two terms are unchanged. In the last term the derivative with respect to a symmetric cross-covariance entry between total \(i\) and \(u\) is the integral of the strictly positive Gaussian density on the corresponding two boundary planes with the other two coordinates integrated up to \(\Omega\). Indeed differentiating the positive-definite Gaussian density with respect to that symmetric entry yields the mixed spatial derivative, then integrating twice gives the boundary term. At least one of the varying cross entries increases strictly, and none decreases. The conditional rank is therefore strictly larger after reduction; integration on the same slab and the earlier monotone inclusion give \((H_T\cap B)[v,1]\subsetneq H_T[v,1]\cap B[v,1]\). The mixed trace cut is not a separated sheet, so it cannot be appended to this Gaussian calculation by the argument above.

## Count the depths that actually lift

For a candidate faithful finite primitive stage let \(W\) be its common free DVR lattice, \(\pi\) its uniformizer, and \(A,B\subset W\) the two primitive sublattices. Here the letters denote represented sublattices. Put \(C=W/(A+B)\) without saturation. At depth \(d\), use the actual images \(\bar A,\bar B\) in \(W/\pi^dW\). There is a canonical isomorphism
\[
  \frac{\bar A\cap\bar B}{\mathrm{im}(A\cap B)}\ \cong\ C[\pi^d],\qquad
  \bar z\ \longmapsto\ (a-b)/\pi^d\bmod(A+B),
\]
where \(a,b\) are separate lifts of \(\bar z\). Primitivity makes a change of lift in \(A\) or \(B\) a \(\pi^d\)-multiple of a member of that same sublattice, so the map is well defined. A zero image allows one to write \(a-b=\pi^d(a_0+b_0)\), and \(a-\pi^d a_0=b+\pi^d b_0\) is then a common lift. Conversely a torsion class \(w\) satisfies \(\pi^d w=a-b\), giving the required cap class. These arguments prove both exactness and surjectivity.

From depth \(d+t\) to \(d\) the same lifts show the map corresponds to **multiplication by \(\pi^t\)**, not inclusion. If the positive Smith exponents of \(C\) are \(e_i\), the depth-\(d\) excess length and its part inherited from depth \(d+t\) are, respectively,
\[
   \sum_i\min(d,e_i),\qquad \sum_i\min\bigl(d,(e_i-t)_+\bigr).
\]
In particular only exponents \(e_i\ge d\) contribute to the first-cap image coming from depth \(d\). For \(A=Re_1,\ B=R(e_1+\pi^e e_2)\) in \(R^2\), the actual meet is zero and the nonzero first-cap class lifts through depth \(e\) but not through \(e+1\).

A fixed finite stage cannot have a nonzero such class surviving all depths. This does not control survival for a varying family of stages: the Smith exponents may grow. For the three-total test apply the formula only if the represented unsaturated sum of total cuts is itself primitive in \(W\). No finite representation of the measured defect or primitivity of that sum is inferred. This is a follow-up test for a proposed stage on the original marks, not a result about the mixed trace.
