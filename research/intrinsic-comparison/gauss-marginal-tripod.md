# The finite Gauss price of a joint tripod is not a pair reading

We use three distinct sites and actual integral maps on separate legs.
The [pinned tensor functional rules](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L151-L184)
give scalar values, invariance under invertible integral maps, and
the width-dependent soft sum on disjoint coordinate blocks.
The [pinned Gauss extension](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1056-L1109)
gives the weighted coefficient valuation used below.
Here \(W\) is the half-perimeter of the hull of the three sites,
\(t\) is the weight of the formal variable, and the finite valuation
on constants is \(\lambda\log p\,v_p\), \(\lambda>0\).
Each displayed value follows directly by diagonalizing the *specified*
joint tensor. There is no three-site diagonalization assertion for
general tensors.

## Equal actual contracted pair tensors and equal real norm

At every output site use the integral unimodular basis consisting of
\(u_i=e_i\), \(w_i=e_{i+3}-e_i\), \(i=0,1,2\). Start with a common
diagonal of nine unit scalars on the three distinct sites. In the
three visible columns send the local basis vectors to the respective
\(u_i\). For each \(i\) use two further columns: on the second and
third sites send both to \(w_i\); on the first site send one to
\(w_i\), the other to \((c_i U-1)w_i\).
Every map is a split surjection over \(\mathbf Z[U]\).
The actual image is
\[
 T_c=\sum_{i=0}^2u_i^{\otimes3}
             + \sum_{i=0}^2 c_i U w_i^{\otimes3}.
\]
At each site fix the primitive covector with all physical coordinates
one. It sends \(u_i\) to one and \(w_i\) to zero. It pulls back
to the same covector on the common source for all \(c\).
Deleting any one site by this marked contraction gives precisely
\(\sum_i u_i\otimes u_i\); all downstream tests of these specified
pair tensors agree. We do not allow arbitrary contractions on the
omitted site: the complete collection of all contractions, including
the coordinate covectors, would determine the original tensor.

Choose \(c=(3,6,6)\) and \(c'=(4,4,7)\). Their joint raw support
is the same, and measured in the physical orthonormal basis the
squared Frobenius norm is in both cases
\[
 3-30\operatorname{Re}U+648|U|^2.
\]
Indeed each block has cross term \(-2c_i\operatorname{Re}U\),
and squared hidden norm \(8c_i^2|U|^2\); the respective sums and sums
of squares are 15 and 81. This norm comparison is independent of the
source geometric Gauss value.

Both tensors have geometric Gauss value \(W\log(3+3e^{-t/W})\).
At two put \(z=2^{-\lambda/W}\); the exact finite values are
\[
 W\log(3+e^{-t/W}(1+2z)),\qquad
 W\log(3+e^{-t/W}(1+2z^2)).
\]
They are different for every positive scale. The displayed integral
basis and its inverse are valid over both coefficient fields, and
hence the scalar soft sum is not merely an upper bound from the
original compression. More generally on this fixed common-exponent
family the unordered valuation histogram of the nonzero \(c_i\)
determines the entire curve at \(p\) and is forced by it: after
undoing the logarithm and the visible term, one obtains the polynomial
\(\sum_i z^{v_p(c_i)}\) on an interval. This is a sharp receiver for
this family, not a reconstruction theorem for arbitrary tensors. One exact well-chosen scale suffices:
if there are \(r\) hidden branches, take \(\lambda=kW\) with
\(2^k>r\). The recovered sum at \(z=p^{-k}\) then has
valuation multiplicities as digits in base \(p^k\), so there is
no carrying or ambiguity in its finite expansion. This is not a
finite-precision assertion. For raw recovery under the three
specified split covectors, decomposing each leg into its split
line and kernel shows that their joint kernel is the tensor product
of the three kernels.

The sum of finite losses of the first two tensors even reverses
its ordering with scale. With \(A=e^{-t/W}\), the derivative at zero
of loss for \(c'\) minus loss for \(c\) is
\(A\log(28/27)/(3+3A)>0\), by their coefficient products
112 and 108. Only primes 2, 3 and 7 appear. At large scale the
number of unit hidden blocks contributes: the counts at these
primes are \((1,0,3)\) and \((1,3,2)\) respectively.
Hence the difference tends to \(W\log(3/(3+2A))<0\).
This proves reversal, not a unique crossing.

Four hidden blocks give a stronger endpoint comparison. Take
\(c=(2,9,9,28)\) and \(c'=(3,4,14,27)\) in the same construction
with four visible and eight hidden source columns. The sums, sums
of squares and products are 48, 950 and 4536, respectively, in
both cases. At two and seven their valuation histograms coincide.
At three they have valuations \((0,0,2,2)\) and \((0,0,1,3)\)
in sorted order: the first derivatives and the numbers of unit
blocks agree there too, but the difference of the two hidden sums
is \(z(1-z)^2>0\). Thus neither the full marked pair data, nor
these two endpoint statistics at every prime, recover the finite
curve. The actual sum of finite losses differs at every positive scale.

For the common-exponent family the source coefficient formula
can also be replayed directly. In the \(n\)-th tensor power the
coefficient of \(U^j\) is the disjoint sum over strings of
\(j\) hidden and \(n-j\) visible blocks, giving
\(W\log(\binom nj r^{n-j} S_p(z)^j)\) for \(r\) visible
blocks and the hidden valuation polynomial \(S_p\).
Applying the formal weight and replacing the maximum of the
\(n+1\) positive terms by their sum gives exactly the binomial
power of the joint expression, with error at most
\(W\log(n+1)/n\) in the normalized value.

There is also a full-rank marked-pair control using just two
coordinates per site. Fix any integer \(M>1\), put \(q=2M^2U\),
\(t_m=M^m\) for \(m=1,2\), \(C_m=2M^{2+2m}\), and
\(D=(1-C_1U)(1-C_2U)\).
Take the joint tensor with coefficient \(D\) on \(000\),
\(qD\) on each of \(011,101,110\), and
\[
 M^{2-m}U(1-C_{3-m}U)(1-6C_mU+C_m^2U^2)
\]
on \(111\), zero elsewhere. Contraction by \(e_0^*\) on any site
gives exactly \(\operatorname{diag}(D,qD)\), of generic full rank two.
For \(a=(1-qt_m^2)/(1+qt_m^2)\) and
\(b=2t_m/(1+qt_m^2)\), the determinant of the local basis
with columns \((a,-qb),(b,a)\) is one since \(a^2+qb^2=1\).
In this basis the diagonal coefficients are \(D/a,Dq/b\):
expansion gives the stated entries and the other coefficients zero.
The basis and inverse are integral at every prime and in the geometric
Gauss valuation at every weight \(t\ge0\), and \(D,a\) are units.
The geometric value is \(W\log(1+e^{-t/W})\); the finite values are
\[
 W\log(1+e^{-(t+(2-m)\lambda v_p(M)\log p)/W}).
\]
Thus this smaller example separates zero loss from positive loss
at exactly the primes dividing \(M\), despite identical full-rank
marked pair polynomials at all primes. Taking \(M\) to be the product
of a specified nonempty finite set realizes that support.

## A distinct test: complete clustered cut values

Put \(a=(1,pU)\) and \(x=t+\lambda\log p>0\), and take the sites
noncollinear with pair distances \(\ell_e\).
Compare a product of the three independent pair diagonals \(a\)
with one triple diagonal on four labelled blocks with coefficients
\(a\otimes a\). Each leg has dimension four. In any collapse to
two sites, the wire internal to the collapsed side is a primitive
local vector (it contains a unit entry). It splits off by an
integral change of basis, leaving the two actual cross wires, with
two-site diagonal \(a\otimes a\). The triple model has precisely
that diagonal under the same collapse. Thus their complete
two-site Smith data coincide after the respective local identifications.
These are clustered cuts, not the fixed primitive contractions
of the previous example; the separate integral identifications do
not assert equality of the raw flattened matrices in one global gauge.

At \(t=0\) the two geometric values agree and are
\(2W\log2\). At a general weight the geometric values are the
following expressions evaluated at \(x=t\); the finite values
before collapse use \(x=t+\lambda\log p\):
\[
 \sum_{e}\ell_e\log(1+e^{-x/\ell_e})
 \quad\hbox{and}\quad
 2W\log(1+e^{-x/W}).
\]
Each \(\ell_e<W\) and \(\sum_e\ell_e=2W\); the second exceeds
the first strictly. Thus at weight zero there is also a strict loss gap. At other weights the loss is the difference of the corresponding geometric and finite expressions. This uses the genuine independent point product
and the actual triple soft sum, not a sum of hypothetical pair losses
for a generic tensor. If desired, their physical dimensions and
Frobenius norms can both be matched by adding a local two-coordinate
factor at one site: use \((1,0)\) on the wire product and
\((1,pU)\) on the triple diagonal. Both factors split by integral
local maps, have scalar value zero at the declared weights, and
do not change the cut comparisons at nonnegative formal weight. The common Frobenius norm then
is \((1+|pU|^2)^{3/2}\).

The two types of observation can be required together. On an
equilateral triangle of side one, let each site be a visible line plus
the four hidden indices of the preceding two examples, now with \(p=2\)
and no norm-padding. To each hidden tensor adjoin the same visible
unit scalar \(e_{000}\). Add to each resulting tensor the same
12-entry correction \(2^7U^5\) times the sum of the three tensors
with \(e_0\) on one site and the identity two-site matrix on the
other two hidden spaces. The marked contraction \(e_0^*\) on any site
is now the identical full-rank matrix
\(\operatorname{diag}(1,2^7U^5 I_4)\).
For every clustered cut the unperturbed valuations are
\((0,0,s,s,2s)\), \(s=v(2U)\).
If \(s>0\), every entry of the perturbation has value at least
\(7v(2)+5t>4s\), the maximum cumulative minor valuation, so the
same five cumulative minima hold. If \(s=0\), all entries have
nonnegative valuation and the selected five-row minor has an
unchanged lowest monomial (choose a unit coordinate of the internal
wire when present). Thus all clustered Smith data still agree.

At weight \(t\ge0\) and the two-adic scale \(\lambda=W\), set \(\eta=e^{-t/W}\) and
\(z=\eta/2\). The unperturbed hidden soft masses are
\((1+z)^2\) and \((1+z^{3/2})^2\), respectively; the unit
visible block adds one. The correction has soft mass at most
\(12\cdot2^{-7}\eta^5\), by expressing it as the sum of its
scalar word entries and using integral site maps. The same bound
applies to its negative, hence the perturbed larger mass is bounded
below by the original minus this error, and the perturbed smaller
mass above by the original plus the error.
Their unperturbed gap is at least
\((1-1/\sqrt2)\eta>\tfrac3{16}\eta^5\), more than twice that error.
The certified joint price separation therefore persists together
with both stronger pair observations, without asserting an exact
formula for either perturbed price.

[Exact controls](../../computations/check_gauss_marginal_tripod.py)
check the integral maps, contracted tensors, norm coefficients and
the valuation histograms. These are counterexamples to specified
recovery of the joint price, not to the source inequalities.
