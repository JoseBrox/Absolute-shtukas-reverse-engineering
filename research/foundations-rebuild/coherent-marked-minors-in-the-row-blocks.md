# A single marked basis for the real and prime comparisons in row blocks

The [assembly theorem](assembling-the-blocks-of-an-actual-power-cut.md)
bounds the cost of joining the actual projected images. It does not choose
the columns that pay the determinant *inside* each block. This note gives
one such allocation on certified scalar cells and on the independent
four-letter half-cut charts of [AP-007.20d](rational-projective-heights-inside-one-row.md).
It does not realize a common scalar law for arbitrary incompatible cuts.

## 1. One basis, before projection

Let \(C\) be an integral coefficient matrix of height \(M\), and let \(L\)
be the lattice spanned by the actual active columns on one scalar cell.
Partition the original rows into sets \(T\). Starting from a preferred
independent set of active columns, extend it to an active basis of
\(L_{\mathbf Q}\), then complete to an \(M\)-element basis by \(k=M-\operatorname{rank}L\)
coordinate unit vectors. Expand its nonzero determinant along the row
sets \(T\). A nonzero summand assigns each chosen column to exactly one
row set; the projected lists are independent and span those row sets.
In each block retain the assigned active columns, enlarge to the rank
of \(L_T=\pi_T L\) using actual projected active columns, then complete
using a subset of the padding axes assigned to that block. This is
possible because the original active list and assigned axes already
spanned it. In total at most \(k\) actual columns were inserted locally
and at most \(k\) padding axes survive. In particular no block chooses
its entire profile independently.

Let \(K_T\) be the resulting square integer matrix, with \(k_T\) of
the axes surviving and \(A_T\) its multiset of actual column labels.
For \(h\ge1\) set \(e_{p,h}(L_T)=h\operatorname{rank}L_T-
\operatorname{length}((L_T)_h)\), using the raw reduced image. The
integer \([\operatorname{sat} L_T:L_T]\) divides \(\det K_T\): take
an ambient unimodular basis adapted to the saturated lattice,
then put the actual active columns before the remaining axes.
The resulting block triangular determinant has the selected
active sublattice index as a factor. Thus the same determinant
bounds the clipped Smith loss at every \(p,h\). No change of
basis is used in the real computation.

Give each original column a positive price \(z_i\), and put
\(G=C\operatorname{diag}(z_i)C^{\mathsf T}\). Applying Cauchy–Binet
after adding the axes with price \(\varepsilon\) gives, for any
finite set of primes \(S\),
\[
 2\sum_{p\in S}\log p\, e_{p,h}(L_T)
   + \sum_{i\in A_T}\log z_i
 \le \log\det(G[T,T]+\varepsilon I)+k_T\log(1/\varepsilon).
\]
Indeed the Cauchy–Binet sum contains the single term
\((\det K_T)^2\prod_{i\in A_T}z_i\,\varepsilon^{k_T}\).
At this finite stage the sum may include all primes, because
they are supported on the integer determinant being used.

For powers of a certified scalar cut, the actual raw images are
the cellwise reductions of these same named lists, as in
[the primitive-grid comparison](raw-images-on-a-primitive-cut-grid.md).
A reference basis comes by taking one score-maximizing basis at
each independent slot and multiplying the choices. At a differentiable
supporting direction the expected incidence and endpoint scores of a
uniformly drawn chosen column are the stated derivatives of the
normalized rank volume: differentiate the maximum of the finitely
many basis scores, with difference quotients dominated by their
integrable coordinate maxima. The resulting product basis has
\(M=m^N\) elements and contains on average all but \(O(M/\sqrt N)\)
that pass the actual rectangular thresholds and, if imposed, their
frequency windows. For the thresholds in
[AP-007.24c](rectangular-cuts-at-one-supporting-direction.md), this follows
by the variance bound for the independent scores and finite-alphabet
counts. Use the passing columns as the preferred independent set.
The total change of price from deletions and insertions is
\(O(N)\) per changed column. With product prices and
\(\varepsilon=e^{-cN}\) smaller than the minimum eigenvalue of
the product Gram matrix by an exponential factor, padding and
the real perturbation therefore cost \(o(NM)\) in expectation.
Summing the finite estimate over the prescribed blocks gives the
same aggregate profile as the original basis up to \(o(NM)\) in
price, not a simultaneous realization of the optimizer of every block.
The real block estimate and the fixed-prime assembly theorem then
apply in their existing regimes. This passage uses a certified
joint scalar law on the actual marks (for example the two-frame
laws on independent ends); no such law is asserted for three
unrelated flags on one support.

## 2. A finite comparison without a common scalar cell

Take \(k\) independent AP-007.20d factors and set \(D=2^k\).
In each factor a given label uses a named half-line, the whole
factor, or zero. The literal half-line generators are
\(e_1,e_2,e_1+e_2\), and for a whole factor use \(e_1,e_2\).
A square nonsingular typed list has columns \(b_i\otimes u\),
where \(b_i\) is the original coefficient column and \(u\) is a
chosen product generator of its marked input. Split the rows by
coefficient coordinates only; keep all \(D\) physical coordinates
in each block. A nonzero block Laplace term assigns the *same*
typed columns to these blocks. Let \(B_T\) be the original
coefficient matrix projected to block \(T\), let \(m_T\) be its
number of rows and let \(k_{Ti}\) be the multiplicity of label \(i\)
in the allocated square minor \(L_T\). Put \(d_{Ti}=k_{Ti}/D\);
then \(\sum_i d_{Ti}=m_T\) and summing over \(T\) preserves the
original typed multiplicities exactly.

For positive prices, put \(G_T=B_T\operatorname{diag}(z_i)B_T^{\mathsf T}\).
Whitening the coefficient factor by \(G_T^{-1/2}\) gives leverage
\(\lambda_i=z_i b_{Ti}^{\mathsf T}G_T^{-1}b_{Ti}\), with
\(\sum_i\lambda_i=m_T\). In the Euclidean physical coordinates the
square norm of the whitened column is \(w_i\lambda_i/z_i\), with
\(w_i\le 2^{s_i}\) if \(s_i\) factors are half-lines. There are at
most \(D/2^{s_i}\) available typed columns of label \(i\).
Hadamard and the weighted inequality
\(\sum_{i:k_{Ti}>0}d_{Ti}\log(\lambda_i/d_{Ti})\le0\) give
\[
 \frac{2}{D}\log|\det L_T|
 \le \log\det G_T-\sum_i d_{Ti}\log z_i
       -\sum_{i:k_{Ti}>0}d_{Ti}\log\frac{D}{k_{Ti}w_i}.
\]
The last sum is a nonnegative saving. The primitive AP-007.20d
coordinates identify the raw prime loss of the selected square
minor with its clipped Smith loss divided by \(D\). Adding the
other original projected columns cannot increase this deficit,
since the selected square already has full rational rank. Thus
the same numerical bound pays the fixed rectangular losses,
not just abstract minors of a substitute coefficient matrix.

For a marked test with two independent four-letter factors, number
the vectors \(e_1,e_2,e_1+e_2\) by \(0,1,2\). Use eight columns
described by triples (coefficient, first half-line, second half-line):
\[
 (021,\ 111,\ 201,\ 012,\ 000,\ 122,\ 110,\ 220).
\]
The expanded \(8\times 8\) array has determinant \(-2\). With the
same two marked half-lines and the first coefficient changed to
\((a,b)^{\mathsf T}\), its determinant is \(b-2a\). The other seven
columns have a unit minor, so for any odd prime \(p\) choosing
\((a,b)=(1,2+p^j)\) gives raw loss \(\min(h,j)/4\).
The separate endpoints have unit minors using columns \(2345\)
and \(2346\), respectively, and the nonzero ordinary coefficient
minors remain units at \(p\). This exhibits a mixed loss invisible
to each marginal; it does not assert that this rectangle itself
is a Gaussian supporting cut.

## 3. The limitation on the physical wedge estimate

The same real proof works with a common determinant-one physical
metric \(H\) if the selected \(k_{Ti}\)-column matrix \(V_{Ti}\)
for each label satisfies
\(\det(V_{Ti}^{\mathsf T}HV_{Ti})\le (D/k_{Ti})^{k_{Ti}}\):
apply Hadamard–Fischer by labels, then the same leverage estimate.
It is not possible to impose this on every subset of every named
product basis in large powers. In one factor the covectors
\(e_1^*,e_2^*,e_1^*-e_2^*\) are omitted axes of inverses of named-pair
bases, up to signs. The covariance of the uniform law on these
three covectors is
\(Q_0=\tfrac13\begin{pmatrix}2&-1\\-1&2\end{pmatrix}\).
In \(k\) factors the mean squared dual norm of their products
is \(\operatorname{tr}(H^{-1} Q_0^{\otimes k})\ge(2/\sqrt3)^k\)
by the arithmetic–geometric mean inequality for eigenvalues.
Each such norm squared is the \((D-1)\)-column Gram determinant
obtained by omitting the corresponding axis of a unimodular
product basis, by the complementary minor identity. For \(k\ge7\)
some such determinant exceeds \(e\), whereas
 \((D/(D-1))^{D-1}<e\).
Thus the next estimate must use *which* subsets the actual
selection gives, not impose the inequality on all possible ones.
This does not disprove the general mixed determinant inequality.
