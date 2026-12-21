# Both Witt maps from one finite free algebra

The two marked operations can be constructed without first choosing a polynomial lattice or a Smith presentation for either map. The input is still the given parameter \(q\) and the ordered progression \(1,q,\ldots,q^{n-1}\). The construction does not derive those data from absolute shtukas.

## The construction and the split overlap

Over \(R=\mathbb Z[q,q^{-1}]\), set
\[
 A_n=R[x]/\Bigl(\prod_{i=0}^{n-1}(x-q^i)\Bigr).
\]
It is finite free over \(R\). For an \(R\)-algebra \(S\), consider the group of series \(H(t)\in 1+tS[[t]]\) under multiplication, with one copy per label. On this functor define two operations using the **same** distinguished element \(x\):
\[
 H(t)\longmapsto H\bigl(\operatorname{Tr}_{A_n/R}(x)t\bigr),\qquad
 H(t)\longmapsto \operatorname{Nm}_{A_n/R}(H(xt)).
\]
Trace is the trace of multiplication; norm is the determinant of multiplication over \(S[[t]]\). Both preserve the constant term \(1\), respect all finite weight cutoffs, and commute with arbitrary base change. Represent the series functor by taking its coefficients as coordinates; this gives the polynomial complete-symmetric-function lattice and its usual coproduct. These functorial formulas therefore define maps on the integral lattice without introducing any rational ghosts. Use the original source parameter \(q^n\), so over the parameter torus these are maps from the pullback along \(q\mapsto q^n\).

On the open set where all the \(q^i-q^j\) for \(i\ne j\) are units, evaluation identifies \(A_n\) with the product of \(n\) copies of \(R\). There trace and norm give \(H([n]_qt)\) and \(\prod_{i<n}H(q^it)\), respectively. Each coefficient of each map is an integral polynomial in the universal coefficients of \(H\). Localization on the indicated open set is injective on that polynomial ring, so the equalities hold over \(R\) and after **every** base change, even when evaluation no longer splits the algebra. This proves equality of the actual marked maps on the common integral object, not just of their numerical invariants. The two composition laws follow from \([mn]_q=[m]_q[n]_{q^m}\) and the index identity \(i+mj\) for the product. The [algebra-level comparison](algebra-composition.md) gives an associative marked homomorphism, which need not be an isomorphism.

## The exact defect of the split presentation

The evaluation map \(E_n:A_n\to R^n\) has a monic Newton basis in its source: \(P_j(x)=\prod_{a<j}(x-q^a)\) for \(0\le j<n\). In row \(i\) and column \(j\), evaluation is zero for \(i<j\); for \(i\ge j\),
\[
 P_j(q^i)=q^{j(j-1)/2}\prod_{b=i-j+1}^{i}(q^b-1).
\]
The ratio of this product to its diagonal value \(P_j(q^j)\) is the Gaussian binomial polynomial \({i\brack j}_q\). For completeness, the quotient identity holds in the rational function field and the recurrence \({i\brack j}_q={i-1\brack j-1}_q+q^j{i-1\brack j}_q\), with boundary values \(1\), proves polynomial integrality. Thus the evaluation matrix factors integrally as a lower unitriangular matrix times a diagonal, and the diagonal entries up to units are
\[
 1,\quad (q-1),\quad (q-1)(q^2-1),\quad\ldots,\quad \prod_{b=1}^{n-1}(q^b-1).
\]
This equivalence survives arbitrary base change, including zero divisors. Over a discrete valuation ring this is the Smith list in divisibility order, with literal zero factors retained; modulo any uniformizer power the same clipped valuations give the cyclic kernel and cokernel lengths. This is the defect of **evaluation**, not the Smith list of either marked Witt map.

For example, at \(n=2,q=-1\) over \(\mathbb Z_2\), evaluation has factors \(1,2\). After reduction modulo \(2\), the monogenic algebra is the dual numbers, not a product of two copies of the field. Nevertheless the trace and norm give the same two integral marked maps there, and in weight two the dilation is zero but the forward map has a unit factor. Thus agreement of the marked operations does not require an integral splitting of the auxiliary algebra. Conversely, the construction does not identify the auxiliary algebra from the marked operations alone, construct an arithmetic square, or recover the real metric.

The [exact replay](check-trace-norm.js) computes norms by determinants in the monomial basis, checks traces and weight dilation, and independently verifies the evaluation factors after reduction. It includes parameters at which evaluation fails to be invertible.

The [intrinsic-overlap test](intrinsic-overlap-test.md) exhibits distinct integral orders with the same trace and norm operations, and a cyclicity criterion that distinguishes the intended order in rank two.
