# Higher marked lattices from a cyclic quadratic object

An independently constructed Laurent overlap would not have to supply the full geometric progression or any higher Witt marking. It would suffice to find on it the series functor and a cyclic rank-two object \((M,T,v)\), with \(T\) an endomorphism, \(v,Tv\) a basis, and characteristic polynomial \((z-1)(z-q)\) for the invertible parameter \(q\). In fact \(q=\det T\). This is a smaller sufficient input, not a construction of the quadratic object from absolute shtukas.

## The construction

Set \(R=\mathbb Z[q,q^{-1}]\) and \(w=(T-1)v\). By Cayley–Hamilton, \(Tv=v+w\) and \(Tw=qw\); \(v,w\) is a basis. For every \(n\ge1\) take the homogeneous degree-\(n-1\) part \(D=\Gamma^{n-1}M\) of the divided-power algebra, \(U=\Gamma^{n-1}T\) and \(u=\gamma_{n-1}(v)\). The construction is functorial in the quadratic object. In the basis
\[
 b_i=\gamma_{n-1-i}(v)\gamma_i(w)\qquad(0\le i<n)
\]
the divided-power sum identity makes \(U\) triangular with diagonal \(q^i\). For example, the coefficient of \(b_{i+k}\) in \(U b_i\) is \(q^i\binom{i+k}{i}\). Consequently the monic quotient \(C=R[z]/(\operatorname{char}_U(z))\) is the original finite free algebra. Its marked element is \(z\); trace dilation and determinant norm on the series functor give both Witt maps by the [split-overlap comparison](trace-norm-overlap.md), hence satisfy their composition laws. The polynomials and maps commute with arbitrary base change. Neither higher-index maps nor a progression of elements of the base ring was a separate input.

The algebra \(C\) has an actual integral realization on the overlap by \(f\mapsto f(U)u\). Put \(c_j=[j]_q\), \(c_0=0\). Since \(T^jv=v+c_jw\), the \(j\)-th orbit column is \((1,c_j,\ldots,c_j^{n-1})^{\mathsf T}\). Its determinant is nonzero over \(R\), so the orbit identifies \(C\) with an integral submodule of \(D\) there. It is not in general a saturated submodule.

## Comparison factors and specialization

Because \(c_i-c_j=q^j[i-j]_q\) for \(i>j\), a monic Newton change of basis on the transpose Vandermonde matrix makes it lower triangular. Each entry below the diagonal is that column's diagonal entry times the Gaussian binomial polynomial \({i\brack j}_q\); this follows by taking the products of the differences and using the recurrence in the [split evaluation proof](trace-norm-overlap.md). Thus the orbit comparison, up to invertible row and column changes, has diagonal entries
\[
 d_j=\prod_{b=1}^{j}[b]_q,\qquad 0\le j<n .
\]
This is a universal integral equivalence, so the factors survive every base change. Over a discrete valuation ring they are in divisibility order. They are **not** the split-evaluation factors: the latter include an additional \((q-1)^j\).

Over a field, let \(e\) be the multiplicative order of \(q\ne1\), or infinity if it has no finite order. The orbit image has dimension \(\min(n,e)\), since \([j]_q=0\) first at \(j=e\). When \(q=1\) in characteristic \(p>0\), its rank is \(\min(n,p)\) by the factorial diagonal; in characteristic zero it is \(n\). The algebra \(C\), specialized abstractly before taking the orbit image, always retains rank \(n\). Over fields its split or thickened components are obtained by grouping the eigenvalues with their actual multiplicities. In particular at \(q=1\) in characteristic \(p\) it retains the entire \((z-1)^n\) thickening, and at \(q=-1\ne1\) it retains both eigenvalues with their multiplicities. Thus replacing the specialized lattice by the fiberwise orbit image gives the wrong answer.

There is also a reason to use divided powers for this particular comparison into the ambient module. In the monomial basis of \(\operatorname{Sym}^{n-1}M\), the orbit coordinates would be \(\binom{n-1}{i}c_j^i\). If the field has characteristic \(p\) and \(n-1=p\), the ordinary symmetric-power orbit has only its two endpoint coordinates, even for an indeterminate \(q\) where the divided-power comparison is invertible. This does not affect the characteristic polynomial, but it does affect recovery of the integral lattice by the orbit.

The [exact replay](check-quadratic-orbit.js) verifies the orbit columns from iteration in the divided-power basis, and checks the comparison entries in Newton coordinates. The remaining geometric task is to produce the series functor and this cyclic quadratic object on an actual condensed overlap independently of the original Witt tower.

The [projective model](projective-k-theory.md) produces the needed quadratic object in equivariant K-theory and realizes the higher algebra comparisons by Segre pullback; the comparison with absolute shtukas is still open.
