# A balanced mixed contraction reads the split tripod price

Use the actual [CP389 three-site compressions](gauss-marginal-tripod.md)
and the pinned source's [integral and soft-sum rules](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L151-L184)
and [Gauss extension](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1056-L1109).
Let \(W\) be the actual half-perimeter and \(d\) the distance between
the two retained sites; \(d>0\). Work with the integral split family
\[
 T=\sum_{i=1}^{r}u_i^{\otimes3}+
                  \sum_{i=1}^{r}F_i(U) w_i^{\otimes3},
 \qquad u_i=e_i,\quad w_i=e_{i+r}-e_i .
\]
Here the hidden \(F_i\) are nonzero integer polynomials. To realize
this from the actual shared source, replace the original hidden
first-site column \((c_iU-1)w_i\) by \((F_i(U)-1)w_i\).
The other first-site column and both other-site hidden images are
\(w_i\). The maps are still split surjections, even if a redundant
column vanishes. The old primitive all-ones contraction annihilates
all hidden branches, regardless of their coefficients.

## What one mixed observation can recover

Add a single primitive covector at any one site with coordinate
entries 1 in its first \(r\) rows and 2 in the remaining rows.
On the actual basis it takes value 1 on each \(u_i,w_i\), including
at two. Its two-site tensor is the diagonal of
\(1,\ldots,1,F_1,\ldots,F_r\). Thus at weight \(t\) and scale
\(\lambda\) the joint price is exactly \(W/d\) times the two-site
price at weight \((d/W)t\), scale \((d/W)\lambda\).
This follows term by term in the soft mass: its normalization is
by \(d\) rather than by \(W\). It is one actual local contraction,
not merging the remaining sites. It recovers the geometric Gauss
value and each finite-place value on this split family.

There is a sharp qualifier for a **price-only** probe. Given a
fixed integral covector \(\ell\), set \(\beta_i=\ell(w_i)\).
Suppose the old pair data and the known visible contributions are
given, and the extra observation is the numerical two-site curve,
not the labelled raw contraction. Universal recovery at a fixed
prime holds iff every \(\beta_i\) is nonzero and their valuations
are equal. In that case subtract the known visible soft mass and
undo the common valuation shift. A zero \(\beta_i\) hides a branch
completely. For two different nonzero valuations, put in the two
hidden slots \((\beta_2 A,\beta_1 B)\), versus
\((\beta_2 B,\beta_1 A)\), with \(A\) a unit and
\(B=Ap^N\) with \(N\) larger than the valuation difference.
The numerical contracted coefficients just swap, even at other
primes, but the original hidden valuation multiset differs at
\(p\). This uses constant polynomials within the declared family.
A labelled raw contraction distinguishes the swapped values and
is a different receiver. At all primes the price-only criterion
requires the absolute values of the nonzero integer \(\beta_i\)
to agree. The balanced covector has unit values and needs no
division or saturation of the actual pair.

One contraction is an entire pair record, not one linear
scalar read. For this family fewer than \(r\) fixed
\(\mathbf Z[U]\)-linear scalar reads of the raw hidden rows
cannot always recover the price given only the old marked pair
data. Clear the denominators of a nonzero kernel vector
\((k_i)\) of the row map. Keep both inputs equal to \(p\) on
zero coordinates, and elsewhere compare \(pk_i\) to
\((p+1)k_i\). The raw reads coincide, with identical hidden
polynomial supports, but the valuation on each nonzero kernel
coordinate drops by \(\lambda\log p\), changing the price.
Exactly \(r\) labelled coordinates of the balanced pair suffice.
This lower bound is not for nonlinear encodings or for receivers
which already include all the clustered Smith information.

## Varying coefficient exponents

At prime \(p\), in a slope chamber \(s=t/(\lambda\log p)\) with
\(\lambda>0\), choose the minimizing pair
\((a,v_p(c_{ia}))\) for each hidden polynomial. Its contribution
to the soft mass is \(\exp(-(ta+\lambda\log p\,v_p(c_{ia}))/W)\).
An active histogram on the chamber lists these pairs with
multiplicity, without labelling the hidden slots. It determines
the joint price there. Conversely, along a generic ray within
that chamber the distinct pairs give distinct exponents of the
scale; uniqueness of a finite exponential sum forces that histogram
from the curve. At a wall every branch contributes just once,
not once for each tied monomial. Values on the wall follow by
continuity. Each actual positive slope wall is visible: a switching
branch goes to strictly smaller degree, so the one-sided derivative
of the positive hidden mass in the slope direction jumps upwards.
There is no cancellation between these jumps. The number of walls
is at most the sum of the degree ranges of the hidden polynomials.

The histogram is strictly less information than the individual
Newton polygons. For example compare
\((U^3+p^2U,pU^2+p^3)\) with
\((U^3+p^3,pU^2+p^2U)\). The active pairs on the two sides
of slope one are \(\{(3,0),(2,1)\}\) and
\(\{(1,2),(0,3)\}\) in both cases; how the endpoints are joined
to the individual slots differs. At other primes their minimum
degrees have the same multiset \(\{0,1\}\).
Conversely the two pure parameter axes do not determine the mixed
surface: swap a positive \(p\)-valuation between two distinct
degrees of two monomial slots. The axis multisets agree but the
joint degree-valuation pairings do not.

For degree bound \(D\) and finite valuation bound \(H\), list the
finitely many candidate chamber walls. In each open chamber choose
a reduced rational \(s=x/y\) with \(y>D\). For integer base
\(B\ge\max(2,r)\), choose \(t=Wx\log B\) and
\(\lambda=Wy\log B/\log p\), so the hidden mass is
\(\sum n(a,v)B^{-(xa+yv)}\). The integer exponent is injective
for \(0\le a\le D\), by reduction modulo \(y\).
If \(B>r\) the multiplicities are the usual digits; at \(B=r\)
a carry can only come from all \(r\) entries on one exponent.
Its canonical one-term expansion cannot also come from a different
list of exactly \(r\) entries (the only allowed single carry
reverses uniquely). Smaller bases can alias at total size \(B+1\):
one exponent zero and \(B\) copies of exponent two have the same
mass as \(B+1\) copies of exponent one. This is a sharp algebraic
digit threshold for unrestricted exponent lists, not a
finite-precision recovery guarantee or an assertion of an alias
in every narrow bounded chamber.

With the stated bounds this coded mass lies on the exact grid
\(B^{-(xD+yH)}\mathbf Z\). A certified mass enclosure of radius
less than half the grid spacing therefore suffices by rounding,
before using the digits. Near a rounding boundary one needs an
enclosure guaranteed to meet just one grid value. The statement
does not claim that a numerical price-only oracle supplies that
enclosure. Also only primes dividing the lowest-degree coefficient
of a hidden branch can contribute a finite loss at nonnegative
weights. At any other prime that coefficient is already a unit
and minimizes in its branch. For strictly positive weight and scale
each of these primes contributes a loss: for the affected branch
every term has cost strictly above its geometric minimum.

Without coefficient or degree caps, finitely many exact
**numerical** probes can miss a chamber, even with access to
the marked pair on all those rays. In an unprobed positive
slope interval choose \(0<a/d<b/d\) inside and compare one
hidden polynomial \(U^{2d}+p^{a+b}\) to the same polynomial
plus \(p^aU^d\). The extra line changes the Gauss envelope
exactly on \((a/d,b/d)\), not at the endpoints or on either
axis. At other primes the constant is a unit. The old raw
marginals also agree. This is a finite numeric obstruction,
not an obstruction to retaining the actual balanced raw pair.

## Cutoff-sharp mixed repair for the other tripod

On the separate CP389 five-coordinate arm example, let
\(b=2U,\alpha=2^7U^5\), and isolate the old visible coordinate
\(e_0\) from the four hidden ordered pair indices.
With the actual primitive covector \(e_0^*+e_{00}^*\) on one site,
the two-site matrix has blocks \(1,\alpha e_{00}^T,
\alpha e_{00},\alpha I+G\), where \(G\) is
\(\operatorname{diag}(1,0,0,0)\) in the shared case and
\(\operatorname{diag}(1,b,0,0)\) in the wire case.
Eliminating the visible unit gives the respective valuation lists
\((0,0,\delta,\delta,\delta)\) and
\((0,0,s,\delta,\delta)\) when \(s=v(b)>0\), with
\(\delta=v(\alpha)>s\).
A single coordinate, the \(01,01\) entry, already reads
\(\alpha\) versus \(\alpha+b\). A cutoff killing valuations
\(\ge N\) distinguishes them iff \(N>s\). This is sharp:
the full joint tensor difference already belongs to that
valuation ideal at \(s\), so no congruence-preserving read
distinguishes at a weaker cutoff, even with the equal old cut
spectra. Under the promise of these two specific tensors this
one coordinate classifies the two certified price branches; it
does not determine the absolute joint price of arbitrary arm data.
Subtracting the already available old raw pair receiver simplifies
this further: the difference is the contraction by \(e_{00}^*\).
The common visible/hidden-\(00\) block is
\(\left(\begin{smallmatrix}0&\alpha\\\alpha&1\end{smallmatrix}\right)\),
with Smith values \((0,2\delta)\); only the triangle has the
independent \(b\) entry. Thus the compensated matrices have ranks
two and three and distinguish even when \(s=0\).
For other omitted sites the distinguished coordinate can be
off-diagonal; the one displayed test fixes the omitted first site.
An integer-depth Gauss cutoff has first distinction
\(h=\lfloor s/(\lambda\log p)\rfloor+1\); for plain
coefficientwise reduction set \(t=0\).


[Exact controls](../../computations/check_tripod_hidden_price_receiver.py)
verify the covectors, mixed matrix entries, diagram and digit fixtures.
