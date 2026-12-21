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

## Four points in residue characteristic two

Now take \(D=\mathbb Z_2\), \(q\in\mathbb Z_2^\times\setminus\{1,-1\}\), and the ordered roots \(1,q,q^2,q^3\). Put \(a=v_2(q-1)\) and \(b=v_2(q+1)\). A difference across the parity of the exponents has valuation \(a\); a difference within one parity has valuation \(a+b\). The rescaled roots therefore still collide.

The four-point evaluation has Smith valuations \((0,a,2a+b,3a+b)\); each triple has \((0,a,2a+b)\), and a pair has \((0,v_2(z_i-z_j))\). In the four-point Newton matrix, use the displayed order of nodes: each pivot divides the lower entries in its column, since the valuation of such an entry is the sum of the corresponding root-difference valuations. Clearing these columns gives the list without changing the domain. For a triple, start with a pair of valuation \(a\); the last node shares parity with exactly one of these two roots, giving the last pivot \(2a+b\).

In the window modulo \(2^h\), a tuple passing all triples has an actual polynomial lift on its first three entries. Subtract that polynomial; let \(w\) be the residual value at the last root. For a subset \(S\) not containing that root \(x\), write \(L_h(S)\) for the length of the ambient evaluation cokernel on \(S\). Projection of the actual image on \(S\cup\{x\}\) onto the image on \(S\) is surjective, so its one-coordinate kernel is the ideal of order \(L_h(S\cup\{x\})-L_h(S)\) in \(\mathbb Z/2^h\). Here each \(L_h\) is the sum of the clipped Smith valuations. Using all pairs from the first three roots, the most restrictive ideal for \(w\) has order \(\min(h,2a+b)\); a pair of valuation \(a\) attains it. The true common lift requires order \(\min(h,3a+b)\). Thus the quotient of the fresh triple-constrained image by the true image has length
\[
  \min(h,3a+b)-\min(h,2a+b),
\]
and the first detecting depth is \(2a+b+1\).

Integrally the same subtraction and ordinary monic division show that the extra direction is the last-coordinate ideal of order \(2a+b\) rather than \(3a+b\). With the first three Newton columns this gives a basis of the proper-face lattice. Its ambient reduced image agrees with the fresh solution by the calculation above. The marks still agree after specialization, but \(y^3=(z-1)^3\) vanishes in this proper-face lattice modulo 2. Indeed the constant coefficient in the first three Newton columns is zero, the next two coefficients are \((q-1)^2\) and \((q-1)+(q^2-1)\), both even, and the final native column has the extra factor of order \(a\). The native abstract special fiber retains \(y^3\).

For \(q=3\) the named residual \((0,0,0,16)\) modulo 32 passes all triples but not the common test; all ambient tests through depth four agree. A triple containing 27 and two other roots \(u,v\) uses \((X-u)(X-v)\) times a constant: the values at 27 are 624, 468, and 432, for the pairs \((1,3),(1,9),(3,9)\), respectively. The constants 1, 4, and 1 give 16 in each case. The [dyadic replay](check-dyadic-proper-subsets.js) checks 40 finite windows by enumerating the actual polynomial evaluation images on the original roots and independently testing the fresh triple conditions.

## A local recognition test for a proposed marked order

Let \(D\) be a discrete valuation ring and \(C\) a unital finite free \(D\)-algebra of rank \(n\), with a marked element \(z\). Suppose the generic characteristic polynomial \(Q(X)\) of multiplication by \(z\) has the prescribed roots in \(D\), all reducing to the same value \(c\bmod\varpi\). Then the marked map \(D[X]/Q\to C\) is an isomorphism if and only if \((z-c)^{n-1}\ne0\) in \(C/\varpi C\).

Indeed the characteristic polynomial over \(D\) agrees with \(Q\), by injection into the fraction field. Cayley–Hamilton, evaluated on the unit, gives \(Q(z)=0\), and the centered element \(\bar y\) in the special fiber satisfies \(\bar y^n=0\). A nontrivial relation on \(1,\bar y,\ldots,\bar y^{n-1}\) would, after multiplication by the power complementary to its lowest nonzero term, contradict \(\bar y^{n-1}\ne0\). These powers are therefore a residue basis. Nakayama gives surjectivity of the marked map and equal free rank gives injectivity. The converse follows directly from the monic model. This criterion does not construct \(C\): the candidate overlap must itself supply its lattice, its marked element, and the nonvanishing.
