# Integral word sums and real least lifts at the common grade

Use the [actual globally selective stages](tag-mixed-global-grade-record.md)
on the 168 pinned rows at their one absolute cutoff. Intersect any
of the selectively placed stages, and observe physical-word sums,
not descriptor labels. On each source site every target coordinate
is free, zero, or tied to that source. Simultaneously tying and
zeroing one coordinate anchors the source at zero. These choices
are made by actual carried quarter marks at the one grade, and
apply uniformly across all six ordered tags of the source.

## Exact image, and why literal unions differ from conjunctions

Write \(X_s\) for the aggregate source coordinate at site \(s\).
For a two-site word \(e=\{s,i\}\), let \(k_{e,s},k_{e,i}\)
be the numbers of tied target axes from its two origins
(each is 0, 1 or 2), and \(r_e\) the total number of free axes.
A source anchored at zero can be removed from \(X\).
The observed singleton word is \(X_s\), and the observed pair is
\[
        Y_e=k_{e,s}X_s+k_{e,i}X_i+
                        \sum_{\text{free axes on }e} T_{e}.
\]
Every free aggregate and every \(X_s\) can be supplied in one
actual ordered tag. Thus this displayed image is exact over every
coefficient ring. If an edge has a free axis, its observed row
has an independent unit pivot. An observed singleton also gives
a unit pivot. After eliminating both, the remaining matrix contains
the two nonnegative weights of each constrained pair on its hidden
sources, or a single remaining weight. A zero row is an exact
vanishing condition on the adjusted right-hand side after the
visible contributions are subtracted; it is not torsion.

For one **literal conjunction** with no prescribed positive bits,
every observed pair has its two singleton sources observed.
With one prescribed positive bit, the observed edges form a star
and the central singleton is observed; each hidden leaf enters at
most one equation. With two prescribed positive bits, one pair
remains, with no singleton sources. Three or more prescribed
positive bits retain none of these rows. Thus a single conjunction
has at worst independent factors of two, from a remaining
coefficient two or the gcd of two remaining coefficients.
A union of separate conjunctions can observe an actual cycle
of target words while seeing none of the singleton sources.
Such unions are a different observation and give new odd torsion.

## Sharp prime support for any observed word union

After unit pivots a square minor has rows with one or two
nonzero entries chosen from \(\{1,2\}\). For a nonzero minor,
the simple support graph on its selected source columns has two-entry
rows as edges and one-entry rows as anchors. In each connected
component a perfect row-to-column matching requires the number
of rows to equal the number of columns. Hence each component is
an anchored tree (one anchor) or a unicyclic component with no
anchor. Peeling leaves gives a product of the selected tree
coefficients. The remaining cycle of length \(\ell\) contributes
\(2^u+(-1)^{\ell-1}2^v\), with \(0\le u,v\le\ell\).
There is at most one cycle in a nonzero minor of the four-site
system. A triangle gives an odd part in \(\{1,3,5,9\}\);
a four-cycle gives an odd part in \(\{1,3,5,7,15\}\).
Over an odd-local ring, deleting a cycle row and an adjacent
column from a nonzero maximal minor leaves a unit minor of
size one less, after the tree pivots. Thus the odd part of the integer Smith torsion is
cyclic and can have only the primes 3, 5 and 7, with exponents
at most \(2,1,1\), respectively. The order divides one of
\(1,3,5,7,9,15\).

At two, the determinant of an invertible selected minor has
valuation at most four, except possibly for a four-row
triangle with both of its cycle products equal to \(8\)
and a peeled factor of two. In that case the valuation is five,
but its three entirely even rows force at least three positive
Smith valuations, so the largest is at most three. It follows
that the largest dyadic cyclic factor is at most \(16\).
The total dyadic torsion order is at most \(32\); the all-two
triangle with a sole weight-two leaf attains it (Smith
\((2,2,2,4)\)). These are different bounds.
These bounds for square minors give bounds for the rectangular
image as well: choose a nonzero maximal minor, restrict first
to its column lattice, then project its rational image
injectively onto the selected rows. The quotient of its
saturation by that column lattice embeds into the cokernel
of the minor. Reintroducing the other columns only takes a
further quotient of that torsion group.

All bounds are attained by actual choices of tied and killed
axes, with no added free ports. On a directed triangle the
chosen matrix has one cyclic product 1, and the other 8 or 4,
giving Smith last entries 9 and 5. On a directed four-cycle
the analogous products 1 and 8 give last entry 7 (and 1 and
16 give 15). These are unions of the two-positive literal
conjunctions on exactly the chosen cycle edges. For the dyadic
bound keep the words \(01,12,23,03\), with observed equations
\(2X_0+X_1,\ 2X_1+X_2,\ 2X_2+X_3,\ 2X_3\) (kill the
contribution of \(X_0\) on the last word). The matrix has Smith
\((1,1,1,16)\). In each of these examples the smaller unit
minors verify the stated invariants directly.

## Exact least size for the declared metric

Give the 168 original coefficient axes the orthonormal metric;
this is a declared measurement, not an identification with an
old or universal adelic metric. Put
\(\omega_s=1+\sum_e k_{e,s}\), counting even the tied axes not
visible at the end. An unobserved free target can be zero.
For an observed word let
\(b_e=Y_e-\sum_s k_{e,s}X_s\). At fixed aggregate source
\(X\) satisfying singleton reads and the equations with \(r_e=0\),
the real least full energy is
\[
 \frac16\left(\sum_s \omega_s X_s^2+
                         \sum_{e:\,r_e>0} b_e^2/r_e\right).
\]
For the integral minimum replace \(X_s^2/6\) and
\(b_e^2/(6r_e)\) by \(D_6(X_s)\) and \(D_{6r_e}(b_e)\), where
\[
        D_m(z)=z^2/m+j(m-j)/m,\quad j=z\bmod m,\quad 0\le j<m .
\]
This follows by equal splitting over the reals and nearest-integer
balancing over the integers: if two integer entries differ by at
least two, move a unit from the larger to the smaller to lower
the sum of squares. All the source copies have the same weight
and free-axis copies the same weight, and the uniform actual stages
admit these splits. Minimize over the still hidden source
totals to obtain the overall quotient norm. If measuring only
the Euclidean norm of the retained original coordinates (not
of the aggregated word-sum vector), count only the visible
tied/source axes in \(\omega_s\) and omit the same invisible free targets.
A strict support cut instead kills a source if its word or any
linked word is absent; it is not this minimization after projection.

For the literal two-positive cut keeping just one pair, tie **all**
six target axes at each of its two origins to its own source,
then observe that pair word and hide both singleton sources.
The least full energy for real data \(Y\) is \(7Y^2/48\).
An integral lift exists exactly when \(Y\) is even; then its
least full energy is \(7D_{12}(Y/2)\). The sharp additive
difference is 21, at \(Y/2\equiv6\bmod12\).
Thus the full measured lift and the displayed lift must not be
conflated, even in a single literal cut.

For the actual triangle union put two tied axes at each directed
tail and one at each directed head, kill the omitted target
axes, and anchor the unused site's source. The observed data
is \(Y_i=2X_i+X_{i+1}\) cyclically. The condition over any
coefficient ring is
\(Y_2-2Y_1+4Y_0\in9R\), and the kernel is
\(\operatorname{Ann}_R(9)(1,-2,4)\).
For instance \(Y=(0,0,3)\) has a real lift with
\(X=(1/3,-2/3,4/3)\), passes the mod-3 test and fails the mod-9
test. The real squared norm on triangle data is
\((2/27)\|Y_{\rm const}\|^2+(2/9)\|Y_\perp\|^2\), where \(Y_\perp\)
in this expression denotes the zero-sum component. For integral
data in the image the difference from the real optimum is
\((2/3)\sum_i j_i(6-j_i)\le18\), with equality for \(X_i=3\)
and \(Y_i=9\). The real lift itself is integral exactly when
all \(X_i\) are multiples of six. In the strict cut there is
no source-supported lift and the displayed nonzero triangle
data cannot come from strict support.

Two further sharp comparisons help separate the losses.

* **One visible edge, full lift.** Among integral feasible nonzero
  edge values the ratio of least integral squared energy to
  least real squared energy is at most 54, and it can equal 54.
  If there is a free axis, putting the entire integer value in one
  such coordinate gives ratio at most
  \(6(r_e+\sum_s k_{e,s}^2/\omega_s)\le24\).
  If the edge is rigid and its two nonzero weights coincide,
  using the cheaper of its endpoints gives ratio at most 12
  (one nonzero weight gives at most six). For unequal weights
  \(2,1\), use the weight-one endpoint to get the upper bound
  \(6+24\omega_1/\omega_2\le54\): the weight-two endpoint has
  \(\omega_2\ge3\), and the weight-one endpoint has
  \(\omega_1\le6\), since one visible axis is killed.
  Equality uses \((k,\omega)=(2,3),(1,6)\), all four hidden
  axes of the second site tied, and visible value 1.
  The actual integer minimum is 6, because the weight-one
  source total must be odd; the real minimum is \(1/9\).
  This is a relative energy ratio, not a prime-depth claim.

* **Equal tags on the triangle.** The real least-energy lift
  repeats \(X_s/6\) in the six tags of every source. Requiring that
  exact repeated lift to be integral gives the image of \(6M\),
  where \(M=2I+P\) is the triangle matrix. Its Smith invariants are
  \((6,6,54)\), versus \((1,1,9)\) for ordinary attainable sums.
  Thus 54 is also the least integer scale making every displayed
  triangular integer vector have an integral **real optimum**;
  a basis target reads a coefficient with denominator 54.
  These are arithmetic reductions of a repeated linear lift,
  not minimization in a finite residue ring. Over \(\mathbf Z/p^h\mathbf Z\),
  lengths at 2 are \(3h\) and \(3(h-1)_+\); at 3 they are
  \(2h+(h-2)_+\) and \(2(h-1)_++(h-3)_+\), for ordinary and
  equal-tag images respectively (units at that prime removed).
  Hence even when an integral fill exists, the canonical real
  optimum can require further prime-depth information.

When all singleton sums and target words are visible, the
squared-energy excess of an integral optimum over the real one
has sharp additive bound one quarter of the number of live raw
coordinates. Indeed each balancing contribution is at most one
quarter per coordinate. Choose \(X_s=3\) for each unanchored
source and each free residual \(b_e=3r_e\). All live real
coefficients are then \(1/2\), with simultaneous integer balances,
so the bound is attained (42 with all 168 coordinates live).

The real norm itself does not recognize all these congruences.
On the directed tail-two/head-one triangle, \(Y=(4,5,6)\) and \(Y'=(6,5,4)\)
have source totals \((4,4,7)/3\) and \((2,2,1)\) respectively.
Both give squared full norm 6 and squared projected raw norm
\(9/2\), yet the first fails the depth-two triadic test and the
second has an integral lift. On the directed square with the same tail-two/head-one
convention, \(Y=(5,4,3,3)\), \(Y'=(5,3,3,4)\)
likewise have source totals \((9,7,6,3)/5\), \((2,1,1,1)\).
Both give squared full norm \(14/3\), but only the second is
attainable; the first has a mod-5 defect. These are equalities
of the declared least real norms, not equalities of the physical
word vectors and not a general claim of metric blindness.

A primitive free coordinate on a formerly rigid cycle word can
repair the named arithmetic obstruction. In the triangle,
free one formerly pinned target on the third edge; the other two
rows have a unit two-by-two minor. For the same formerly
nonliftable \(Y=(0,0,3)\), free a tied tail at source 2
on the third edge. The first two equations give
\(X=(t,-2t,4t)\), and the free residual at the closing word
is \(3-5t\). The real energy is
\((93t^2-30t+9)/6\), minimized at \(t=5/31\) with value
\(34/31\). For any nonzero integral \(t\), the first source
alone has integer energy at least 4; \(t=0\) gives the
minimum 3. Thus a primitive repair does not eliminate the
metric difference. In the dyadic order-16
example, free one target on the last unary word; the remaining
bidiagonal path has a unit three-by-three minor. Zero releases
do not suffice in those fixtures. Exposing one source coordinate
on the named directed cycle instead creates a primitive graph
receiver, but projection back to just the old target words still
has the original arithmetic defect.

[Exact controls](../../computations/check_global_projected_word_metric.py)
replay the actual common-grade marks behind the edge weights and
verify the Smith and metric fixtures.

[Lean certificates](../../computations/formal/cp397/Triangle.lean) check the triangle recurrence and the ordinary/equal-tag diagonalizations. A [separate square certificate](../../computations/formal/cp397/WeightedSquare.lean) checks its image, kernel, anchored graph and literal-cut condition. [The integer balancing certificate](../../computations/formal/cp397/IntegerBalance.lean) checks the fixed-sum integer lower bound and the residue cost identity. The physical pins and the real norm claims are checked separately.
