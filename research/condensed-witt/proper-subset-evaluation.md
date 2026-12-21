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

## All indices on the geometric progression, including wild collisions

The consecutive roots \(z_i=q^i\) have additional structure. Let \(D\) be any discrete valuation ring, with normalized valuation \(v\) and uniformizer \(\varpi\), and let \(q\in D^\times\) have distinct powers \(1,q,\ldots,q^{n-1}\). Let \(B\) be the ring of tuples passing every \((n-1)\)-point test on these roots. Put
\[
 \sigma_j=\sum_{k=1}^j v(q^k-1),\qquad
 A_*=\sigma_{n-1},\qquad B_*=\sigma_{n-1}-v(q-1).
\]
The native four-point calculation above is a special case of the following formula:
\[
 B/A\simeq D/(\varpi^{v(q-1)}),\qquad
 B_h^{\mathrm{fresh}}/A_h\simeq
 D/\bigl(\varpi^{\,\min(h,A_*)-\min(h,B_*)}\bigr).
\]
Here \(A_h\) is the actual polynomial evaluation image in \((D/\varpi^h)^n\); the fresh test \(B_h^{\mathrm{fresh}}\) is also the image of \(B\). If \(q\equiv1\bmod\varpi\), the ambient defect first appears at \(h=B_*+1\); when \(v(q-1)=0\) there is no defect. This covers arbitrary residue characteristic, not just the case of distinct rescaled roots.

For \(j\ge0\), every interval of \(j\) consecutive positive integers contains at least as many multiples of any fixed positive integer as \([1,j]\). At each depth \(e\ge1\), the integers \(k\) with \(v(q^k-1)\ge e\) form a subgroup of \(\mathbb Z\): they are the kernel of the homomorphism sending \(k\) to \(q^k\bmod\varpi^e\). If the subgroup is zero there are no positive multiples to count. Summing the resulting inequalities over depths shows that the sum of \(v(q^k-1)\) over any such interval is at least \(\sigma_j\).

Evaluate the original monic Newton polynomials successively on consecutive powers of \(q\). The pivot of column \(j\) is of order \(\sigma_j\); each later row in that column has order at least \(\sigma_j\) by the interval inequality, even if the last node has a gap. Earlier rows in the column are zero. Consequently the matrix is a lower unitriangular integral matrix times its diagonal pivot matrix. For the full list, projection to the first \(n-1\) nodes therefore has one-coordinate kernel in the window precisely the ideal of order \(\min(h,A_*)\). The same argument on the face omitting \(q^{n-2}\) gives the kernel at the final root of order \(\min(h,B_*)\): the initial nodes are \(1,\ldots,q^{n-3}\), and the difference indices at the last pivot are \(2,\ldots,n-1\). For \(n=2\) the prefix is empty and the one-point kernel has order zero.

Given a tuple passing every face test, subtract a single polynomial that lifts its first \(n-1\) values, leaving only a last-coordinate residual. The face omitting \(q^{n-2}\) forces the residual into the ideal of order \(\min(h,B_*)\). Conversely that ideal suffices for **every** face: for a face containing the last root, take the product of \(X-z_i\) over its other nodes, and multiply by a scalar. Its last value has order at most \(B_*\), since dropping any one difference removes at least \(v(q-1)\). A face not containing the last root sees zero. Over \(D\) itself the last-coordinate ideals are similarly of orders \(A_*,B_*\) by monic division. This proves the claims, including equality of the integral image and the fresh face solution after reduction.

At a common collision \(q\equiv1\bmod\varpi\), the lattice \(B\) loses the top centered power. In the native Newton expansion of \((X-1)^{n-1}\) all earlier coefficients vanish modulo \(\varpi\), because every Newton polynomial of degree \(j\) reduces to \((X-1)^j\). The last native column becomes a multiple of \(\varpi^{v(q-1)}\) of the corresponding last-coordinate generator in \(B\). Thus \((z-1)^{n-1}=0\) in \(B/\varpi B\) but not in \(A/\varpi A\). As before, both marks agree after base change since the two generic split algebras and their marked elements agree. The theorem gives an obstruction on the supplied geometric progression; it does not derive that progression, the coherent section, or the overlap.

The [exact replay](check-all-index-faces.js) computes the evaluation cokernel by minimum-valuation elimination on raw polynomial columns, with a separate computation for each deleted node.

## Several residue clusters and the Laurent base

The local recognition criterion extends to several clusters. Retain the hypotheses on \(D,C,z,Q\), but allow the residue polynomial \(\bar Q=\prod_c(X-c)^{m_c}\) to have several distinct roots \(c\) in the residue field. The marked map is an isomorphism if and only if all the elements
\[
  \left(\frac{\bar Q(X)}{X-c}\right)\!(\bar z)
\]
are nonzero in \(C/\varpi C\). A simple cluster, with \(m_c=1\), needs no separate test. Indeed the residue Chinese remainder theorem splits the source into the blocks \(k[Y]/(Y^{m_c})\). Every nonzero ideal in one block contains its highest power \(Y^{m_c-1}\), which is precisely the indicated polynomial up to multiplication by a unit of that block; the polynomial vanishes in every other block. Thus the residue kernel is zero exactly when these powers survive, and equal dimension and Nakayama finish. For a simple root the corresponding idempotent acts on a nonzero eigenspace: the characteristic polynomial of multiplication by the mark on the residue algebra is \(\bar Q\), so the eigenspace occurs.

Now suppose the candidate supplies a finite torsion-free marked algebra \(C\) of rank \(n\) **on the actual Laurent base** \(R=\mathbb Z[q,q^{-1}]\), with generic characteristic polynomial \(Q(X)=\prod_{i=0}^{n-1}(X-q^i)\). The full marked order is certified by checking the repeated clusters only at the height-one prime ideals \((\Phi_e(q))\), \(1\le e<n\), where \(\Phi_e\) is the \(e\)-th cyclotomic polynomial. Indeed Cayley–Hamilton over the fraction field gives \(Q(z)=0\) in \(C\) by torsion-freeness. The generic minimal polynomial of multiplication by \(z\) equals \(Q\), since the eigenvalues are distinct. Hence \(A=R[X]/Q\) injects as a subalgebra and the two generic fibers identify. At every height-one prime the candidate is free over the localized discrete valuation ring. The only possible collisions are along the displayed divisors: the differences are units times \(q^j-1\) for \(1\le j<n\), and no integer prime divides any such Laurent polynomial. At all other height-one primes the simple-root case gives equality. At \((\Phi_e(q))\) the residue field is \(\mathbb Q(\zeta_e)\), and the clusters are exponents modulo \(e\). If the repeated-cluster tests pass, every element of \(C\) lies in every height-one localization of \(A\). Their intersection in the common generic algebra is \(A\): use the free monic basis coordinate by coordinate and the fact that a fraction over the unique factorization domain \(R\) lying in every height-one localization has no nonunit denominator. Equivalently, see the [height-one intersection criterion](https://stacks.math.columbia.edu/tag/0AVB). Thus \(C=A\), without assuming \(C\) is globally free or reflexive.

In particular, once these hypotheses are established, the two orders cannot differ only at mixed-characteristic intersections. This does **not** glue independently supplied complete local objects, construct the Laurent overlap or the marked element, or certify independently defined structural maps on that overlap.

The identity divisor alone does not suffice, even on this same global base. On the three ordered roots \(1,q,q^2\), write \(y=z-1\), \(E=(z-1)(z-q)\). In the coordinatewise evaluation algebra enlarge the native basis \(1,y,E\) to \(1,y,U\), with \(U=E/(q+1)\). This vector is integral: its only nonzero coordinate is \(q(q-1)^2\) in the \(q^2\) slot. The enlargement is an algebra, since \(y^2=(q-1)y+(q+1)U\), \(yU=(q^2-1)U\), and \(U^2=q(q-1)^2 U\). The marked inclusion has determinant \(q+1\), so it agrees at the identity divisor and on odd-prime formal identity neighborhoods, but need not agree on the dyadic identity disc. At \(q=-1\), the \(+1\) cluster's witness \((z-1)(z+1)=E+(q+1)y\) vanishes in the enlarged residue algebra and not in the native one. The two generic marked elements still give the same trace and norm, which descend as polynomial identities. Thus nontrivial torsion divisors really are needed for this conditional recognition.
