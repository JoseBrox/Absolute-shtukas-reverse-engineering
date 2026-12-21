# What proper-subset evaluations miss at a Witt collision

The [three-point example](three-point-evaluation.md) has a higher-order form. At a collision where the centered, rescaled roots are distinct, even **all proper subsets** of the roots, with their labeled evaluation arrows and both Witt markings, can miss the full lattice. The first missing datum is one explicit divided difference, not a new scalar marking.

## Evaluation on all subsets of a fixed size

Let \(D\) be a discrete valuation ring with uniformizer \(\varpi\), and take a unit \(q\) with \(d=q-1\ne0\) in its maximal ideal. For \(n\ge2\), assume that \((n-1)!\) is a unit. Write
\[
 z_i=q^i,\qquad u_i=(q^i-1)/d,\qquad 0\le i<n .
\]
The \(u_i\) are elements of \(D\), reducing to \(i\) modulo the maximal ideal. Their pairwise differences are units. In \(D^n\) let \(A\) be the native evaluation image of polynomials in \(z\), and, for \(1\le r\le n\), let \(B_r\) be the tuples whose restriction to every \(r\)-element subset is a native polynomial evaluation on that subset. Both are subalgebras, and \(A=B_n\). Their projections on every subset of size at most \(r\) agree, with the same marked element \(z=(z_i)\). Equality on those subsets follows from the definition in one direction, and from restriction of a global polynomial in the other.

Every tuple has a unique interpolating polynomial \(F(U)\) of degree below \(n\) in the **rescaled** variable \(U\), because the corresponding Vandermonde determinant is a unit. Put \(N_j(U)=\prod_{i<j}(U-u_i)\), with \(N_0=1\). In this basis the lattice is
\[
 B_r=\bigoplus_{j=0}^{n-1} D\,d^{\min(j,r-1)}N_j,\qquad
 A=\bigoplus_{j=0}^{n-1}D\,d^jN_j.                 \tag{1}
\]
The expressions on the right denote evaluations. To prove this, use Newton interpolation on any chosen subset: its \(j\)-th coefficient must be divisible by \(d^j\) because the original Newton product \(\prod(z-z_i)\) is \(d^j\) times the rescaled one. This gives the \(A\) formula and also proves that any tuple on the right for \(B_r\) passes every \(r\)-point restriction. Indeed, the low terms of degree below \(r-1\) are already native, and the remainder is everywhere divisible by \(d^{r-1}\), so all its coefficients on a subset are divisible by \(d^{r-1}\).

Conversely put \(k=r-1\). The first \(k\) nodes force the first \(k\) Newton coefficients to have their respective divisibilities, since they extend to an \(r\)-element subset. Subtract those terms. For each later node, the resulting tuple restricted to that node and the first \(k\) has its first \(k\) values zero. Its only possibly nonzero Newton coefficient there is the \(k\)-th. The unit product of the rescaled differences shows that the remaining value is divisible by \(d^k\). This holds at all nodes, so unit interpolation gives the required divisibility for all remaining global coefficients. The case \(r=1\) is just unrestricted interpolation.

The same argument works inside \(D/\varpi^h\), using the same unit differences and the images of the divisibility ideals. Thus the image of \(B_r\) equals the result of solving the subset tests afresh. If \(a=v(d)>0\), the quotient of this image by the native image has factors of lengths
\[
 \min(h,ja)-\min\!\big(h,a\min(j,r-1)\big),
 \qquad 0\le j<n .
\]
This formula is for **images**, not for the abstract base changes of the two finite free orders.

## The last condition survives neither the markings nor proper subsets

For \(r=n-1\), the orders differ in only the highest column. Their quotient is \(D/(d)\), and the ambient reduced images first differ at depth \((n-2)a+1\). For example take \(n=4,\ q=6\) over \(\mathbb Z_5\). The vector \((0,0,0,25)\) modulo \(125\) passes every three-point test but cannot be a four-point evaluation: its highest rescaled Newton coefficient has order two, not three.

Over the fraction field all these orders are the same split algebra, with the same element \(z\). The trace of \(z\) and the norm of \(H(zt)\) therefore agree before and after arbitrary base change, by polynomial identities exactly as in the [three-point case](three-point-evaluation.md). But at \(d=0\), the centered element \(y=z-1=dU\) has \(y^j\ne0\) for \(j<r\) and \(y^r=0\) in \(B_r/dB_r\). To see this for \(r<n\), expand \(U^j\) in the rescaled Newton basis: it is monic for \(j<n\). For \(j<r\), the highest coefficient of \(d^jU^j\) is the unit coefficient of the marked generator of index \(j\). For \(j=r\), all coefficients have an additional factor \(d\) in the displayed basis. In \(A/dA\), one instead has \(y^{n-1}\ne0\) and \(y^n=0\), by the original monic polynomial of the roots. In particular, every proper face and both markings can be retained even while losing \(y^{n-1}\).

This does not cover the small-residue-characteristic case where the rescaled roots still collide. It is not a construction of the intrinsic overlap. It sharpens the test: a proposal cannot recover the lattice merely by checking all proper restrictions separately; it must produce the common interpolation condition for the entire set.

Run the [raw finite replay](check-proper-subsets.js) from the repository root. It compares the proposed lattices on the named evaluation rows against independent polynomial interpolation on each subset.
