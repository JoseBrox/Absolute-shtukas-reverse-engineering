# AP-007 · Marked osculating joins with their actual tensor metric

1 January 2027 · Original-carrier review pair. This transports a bounded part of the [modular multicentre diagram](AP-007-derived-modular-witt-many-centres.md) to derived tensors of the [literal Gaussian cap](AP-007-native-witt-cap-metric-obstruction.md), not to the source Gaussian highSpan.

## Actual carriers and restricted primitive program

Fix an eligible split \(p\), the actual lower fibre \(\Lambda_H=B\mathfrak p\), and any prescribed finite raw depth \(p^\ell\) on the divided \(X\)-read and \(V\)-read. Fix simultaneous integral representatives \(A,W\) of those named covectors in \(L=\Lambda_H^\vee\) using an integer lift of the Hensel root to sufficient precision. They form a basis over \(\mathbf Z_{(p)}\), since their labelled determinant is a unit. The real metric is the one induced by the original third leg, dualized on \(L\). Give \(\mathrm{Sym}^m L\) the real quotient metric from the tensor product; for \(m<p\) it also identifies \(p\)-integrally with the symmetrizer image. The raw read depth is fixed before lifting. The resulting **fixed** integral tensor arrows commute with reduction at all depths and match the original data through the prescribed depth, not generally through every deeper raw read. The exact \(p\)-adic Hensel coefficient is not one rational coefficient in a fixed \(\mathbf Z_{(p)}\) real-rank chart.

Let \(\ell_i=A+iW\) for scalar labels distinct modulo \(p\). Use \(U_i=\ell_i^{a_i}\mathrm{Sym}^{m-a_i}L\) and a tail \(U_\infty=W^b\mathrm{Sym}^{m-b}L\). For \(m<p\) the dual map \(f\mapsto f((A+tW)^m)\) is an integral isomorphism to polynomials of degree at most \(m\), since \(\binom m j\) are units. The annihilator of \(U_i\) is divisibility by \((t-i)^{m-a_i+1}\) and the tail annihilator imposes degree \(<b\). Distinct labels give coprime monic powers. For every named join, its rank over the fraction field equals its rank modulo \(p\), namely the minimum of \(m+1\) and the sum of participating cut ranks; the actual integral image is therefore primitive, and the same join commutes with every cap reduction and ramified extension. Intersections of named cuts themselves are the submodules divisible by the product of their linear powers (including the \(W\)-power, read as the dehomogenized degree cap). This holds over \(\mathbf Z/p^n\) by monic division and coprimality. An intersection of **two named joins** also commutes: their sum is the primitive join of their union, so there is no reduction kernel in the sum exact sequence. This is a restricted set of diagram operations, not a distributivity assertion.

There is an exact inherited real coarea for a full direct join. Write \(d_i=m-a_i+1\) for the finite widths, \(d_\infty=m-b+1\), and require \(\sum_i d_i+d_\infty=m+1\). With the literal generators \(\ell_i^{m-k}W^k,\ k<d_i\), and last \(d_\infty\) monomials as the tail, the (absolute) determinant relative to the \(A,W\) monomials is
\[
 \left|\frac{\prod_{j<b}\binom m j}{\prod_i\prod_{k<d_i}\binom m k}
         \prod_{i<i'}(i'-i)^{d_i d_{i'}}\right|.
\]
Indeed the \(k\)-th Hasse evaluation is \(\binom m k\,f(\ell_i^{m-k}W^k)\); eliminate the tail, then the remaining monic Newton/Hermite basis yields the confluent Vandermonde determinant. If \(G\) is the original dual Gram on \(A,W\), the ambient monomial Gram determinant is \((\det G)^{m(m+1)/2}\prod_{j=0}^m\binom m j^{-1}\), by the tensor quotient metric. The joint generator Gram determinant is its product with the **square** of the displayed actual determinant. In particular no inner product was imposed on the modular rank space after the fact. For pure powers the real pairing is the literal \(\langle\ell_i,\ell_{i'}\rangle^m\).

## The metric sees the difference even in the good rank range

For a single cut of form \(A^a\mathrm{Sym}^{m-a}L\), let \(\alpha=\langle A,A\rangle\) and \(d=m-a+1\). Its exact real Gram determinant in the indicated monomial basis is
\[
 \alpha^{ad}\,(\det G)^{d(d-1)/2}
                       \prod_{j=0}^{d-1}\binom m j^{-1}.
\]
In the fraction field of the real Gram calculation replace \(W\) by \(W_\perp=W-\langle A,W\rangle A/\alpha\); the monomial change is triangular with determinant one. The orthogonal monomials have squared norms \(\binom m j^{-1}\alpha^{m-j}(\det G/\alpha)^j\). This proves the formula without asserting an integral orthogonal change.

Scale out the old factor so the Cartesian dual Gram is unit at \(p\). The named pair is hyperbolic modulo the requested depth, as in the direct cap calculation. Thus the original zero-labelled cut has Gram determinant divisible by \(p^{\ell ad}\) in every **structured** lift matching that read, whereas for a nonzero-labelled cut the determinant is a unit at \(p\). The divisible order can be attained by changing the representative \(A\) by \(p^\ell\) times a dual vector pairing to a unit with \(A\). Since \(p\) is odd, this adjusts the \(\ell\)-th norm digit without changing any prescribed read. Consequently there is no \(p\)-integral isometry of these named subspaces (even up to change of basis inside the cut) for \(a>0\). For an arbitrary primitive lift of just the subspace label, the general lower bound is instead \(\ell\min(a,d)\): exactly that many anti-diagonal partners are missing from the modular Gram. This weaker arbitrary-cut exponent is sharp: begin with a sufficiently deeper reference lift and add a p^ℓ multiple of the missing-partner monomial to each radical basis vector. The first divided radical Gram becomes diagonal with unit entries, since p is odd, while the nonradical block stays perfect. This operation need not retain the osculating shape or any further marked bits. Do not equate it with the structured determinant.

## A nontrivial intersection that really descends at every raw depth

A single fixed rational covector cannot equal the literal \(A_p=X_p/p\) at all depths: its value on \(Bp\,i\) would be \(Bu_p\), with \(u_p^2=-1\) and \(u_p\notin\mathbf Q\). For genuinely integer-valued approximate rows \(A_\ell\), that same point gives \(t=A_\ell(Bp\,i)\in\mathbf Z\) with \(p^\ell\mid t^2+B^2\). Thus the inherited real dual norm is at least \(\sqrt{p^\ell-B^2}/(\sqrt g Bp)\) when the radicand is positive. This numerical lower bound does not apply to representatives with varying rational denominators prime to \(p\).

There is nonetheless an all-depth intersection descending without either covector individually: in the exact local Gaussian chart
\[
 A_p W_p=(x^2+y^2)/p=B^2(a^2+b^2),\qquad z=B\pi(a+bi).
\]
Consequently the intersection of the equal-power zero and infinity cuts is the fixed rational submodule \((A_pW_p)^a\mathrm{Sym}^{m-2a}L\), for \(2a\le m\). Its multiplication image is \(p\)-primitive (its reduction is a nonzero polynomial times the lower-degree space), and the monic intersection proof gives the literal original reductions at every depth. For \(m=2,a=1\) its fixed real generator has norm \(\sqrt2/(gp)\) in the inherited symmetric tensor metric. More generally, for a nonzero proper pure intersection, the common polynomial divisor records all slopes with multiplicities. Galois conjugation swaps \(A_p,W_p\) up to factors \(p^{\pm1}\), and sends an integer slope \(i\ne0\) to \(1/(p^2i)\), outside the named integer slopes. Hence among just these named directions and infinity such an intersection descends exactly when its divisor uses only zero and infinity with equal powers. This descent does not supply independent real rank-one Hensel covectors.

## Where the primitive program stops

Even \(m=2\) does not give arbitrary words in sums and intersections. For any \(p\ge5\), keep the actual integer slopes \(0,1,p-1,2,p-2\). The join of \(U_0\) of width one and the two pair-intersections of width-two cuts, for slopes \(1,p-1\) and \(2,p-2\), has literal generators
\[
 A^2,\quad A^2+pAW+(p-1)W^2,\quad
 A^2+pAW+(2p-4)W^2 .
\]
Its determinant is \(p(p-3)\), with local Smith exponents \(0,0,1\), though its named pair joins and the two cut intersections are primitive. So reduction of this derived image loses a direction. The defect is stable under same-label slope changes modulo \(p^2\). If only slope residues modulo \(p\) are fixed, those stronger labels are absent and different lifts can change the defect. A second check uses only four distinct nonzero slopes at split p=13: the span of the two squares of slopes a,b meets the span of A²,W² in the primitive line A²−ab W² (since b−a is a unit). The pairs (1,2) and (3,5) give primitive lines of products 2 and 15; their sum has index 13 in that plane although their reductions coincide. Thus the failure is not specific to a repeated chosen slope or to a nonprimitive input cut.

At \(m=p\), use the symmetric **quotient** of the tensor lattice with its real quotient metric, not an integral \(1/p!\) symmetrizer. Modulo the primitive pair \(A^p,W^p\), each additional named pure power \((A+iW)^p\) gives the mixed column \(p(\binom p k i^k/p)_{1\le k<p}\). For \(r\) distinct nonzero labels these divided columns are independent and primitive by the consecutive-row Vandermonde matrix. The actual joined image has Smith exponents \(0,0\) and \(r\) copies of \(v_\varpi(p)\) after ramified extension, not just the two directions predicted by the characteristic-\(p\) identity. Its length modulo \(\varpi^n\) is \(2n+r(n-v_\varpi(p))_+\). An extension of the modular two-dimensional plane as a primitive plane keeping all those actual arrows is therefore impossible beyond the first base \(p\)-layer. This and the earlier nonprimitive word keep the actual unsaturated image rather than declaring it equal to its saturation.

The construction carries original named finite reads, a restricted set of joins and their induced tensor Gram. It does not identify this derived module with a fixed unaugmented Gaussian roster, preserve every arbitrary word, or provide the global defining height.
