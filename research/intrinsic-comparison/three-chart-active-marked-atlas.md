# A minimal three-chart cover of the active six-slot comparison

The [six-slot comparison of CP-356](frozen-m-active-cyclotomic-total-fold.md)
has four one-minus source slots and two distinct marked targets. Its
selective rank-five quotient cannot faithfully keep all reverse cuts.
Here the full *linear marked subdiagram* is recovered instead by gluing
three proper rank-five charts. The construction is simultaneous for the
actual split coordinate cuts and all Walsh/literal restrictions, over
every base ring. It is not a rank-five realization of the union, and
does not reconstruct the hidden real grades or carry algebra of the
full sixteen-letter atlas.

## Charts and the one relation

Write $E=R\{z_0,z_1,z_2,z_3,t_+,t_-\}$, let $x_i$ be the coordinate
of $z_i$, and keep $T=R\{t_+,t_-\}$ primitive. Use the actual moving
cut chart $P_0=\{x_0=0\}$, the reverse cut $H_1=\{x_1=0\}$, and the
old Walsh high chart $W_{01}=\{x_0=x_1\}$. All meet pairwise along
$B=R\{z_2,z_3,t_+,t_-\}$. The pairwise amalgam is
$$
 A=B\oplus Ru_0\oplus Ru_1\oplus Ru_{01},\qquad
 (u_0,u_1,u_{01})\longmapsto(z_0,z_1,z_0+z_1).
$$
Here $u_0$ lies in $H_1$, $u_1$ in $P_0$, and $u_{01}$ in $W_{01}$.
The map $A\to E$ is onto, and its kernel is the primitive line
$Rr$, where $r=u_{01}-u_0-u_1$. Thus compatible chart maps to any
$R$-module agree on $B$ and extend uniquely to $E$ precisely when
their images satisfy this one relation. In particular the old total
additive fold respects it: the image of the bridge is twice the image
of a coordinate singleton.

## All marks and restrictions

Choose any graph $G$ of old Walsh equalities on the source sites,
and any literal subset $S$ of the six slots. Let $D$ be its module of
equal-coordinate vectors supported inside $S$. Components of $G$
meeting the complement of $S$ are pinned to zero. Every other
component $C$ contributes the primitive vector
$q_C=\sum_{i\in C}z_i$ and a free coefficient. The surviving targets
are separate free basis columns. This basis works over all rings
because it uses equality and zero equations, with no division.

A component omitting anchor 0 or 1 lies in the corresponding coordinate
chart. A component containing both lies in the Walsh chart. So the
three literal chart intersections generate precisely $D$. Their
pairwise intersection is $D\cap B$. The map from their pairwise
amalgam onto $D$ is an isomorphism except when the anchors are in
different components and both components survive. In that case the
coordinate charts supply the two individual component indicators,
and the Walsh chart supplies their sum. The sole relation is the
bridge indicator minus the two individual indicators; in $A$ it is
exactly $r$. If both anchors are in one surviving component, only the
Walsh chart supplies it. If just one anchor component survives, only
the other coordinate chart supplies that component. When neither
survives, the pairwise diagram has no extra generator. Thus each local
presentation is split and commutes with coefficient base change.
Inclusions of nested literal restrictions commute with the presentation
maps, and the descriptions apply without assumptions on characteristic
or on nilpotents. Taking a graph with no edges gives all split coordinate
cuts, including the actual moving and reverse cuts from CP-356.

Do not replace a mark's chartwise amalgam by the entire ambient inverse
image. If $A(D)$ denotes its natural submodule of $A$, then
$\varphi^{-1}(D)=A(D)+Rr$, regardless of whether that mark has an
intrinsic relation. For example $A(W_{02})$ and $A(W_{12})$ each
contain $r$, but $A(W_{02}\cap W_{12})$ does not, since their two
anchors now lie in the same component. After the global relation is
imposed, their images recover the literal intersection in $E$.

## Minimality and scope under alphabet changes

Every nonempty subset of source sites occurs as an indicator line:
take a connected component on exactly that subset and restrict to it
literally. Over a field, two proper linear charts containing $T$ cannot
recover all such lines by the sums of their chart intersections. A
nonzero normal on the four-dimensional source space vanishes on each
chart. If the normals are $a,b$, singleton tests require $a_i b_i=0$
for all $i$. Pick $i,j$ with $a_i,b_j\ne0$; then $i\ne j$ and the
indicator of the pair $\{i,j\}$ is in neither hyperplane, a
contradiction. The argument applies on every residue field to a
uniform proper-rank, base-change-compatible cover. Over an arbitrary
nonzero ring, literal containment of every indicator line in one
or both proper charts is also impossible for two charts: if all
singletons are covered, choose a singleton in each not in the other,
and their sum belongs to neither. Pure generation by unrestricted
proper submodules over rings is weaker. Over $\mathbb Z$, asking the
$z_0$ coefficient to lie in $2\mathbb Z$ or $3\mathbb Z$ gives two
proper submodules whose intersections with each indicator line sum
to that line. These are not uniform proper-rank charts.

With $P_0,H_1$ fixed and a third embedded chart of rank five with its
usual split base-change behavior, literal containment forces it to
contain every indicator on a subset having both anchors. Those
indicators together with $T$ generate $W_{01}$. Over a field this
uniquely determines the third chart; the same holds over general
rings if the third chart is locally free rank five and the containment
is exact (the split rank-five $W_{01}$ then exhausts the chart).

This atlas is covariant under transported labels on its declared
subdiagram, not under arbitrary additive changes of alphabet. For
example merge the two anchors into an output $u$. Both coordinate
charts map onto $B\oplus Ru$, and their old intersection maps only
onto $B$. The bridge image is $B\oplus 2Ru$, nonprimitive at dyadic
depths greater than one; at the first dyadic layer its $u$-component
vanishes. When 2 is a unit the bridge image fills that coordinate, but
the original Walsh chart is still not an inverse-image mark: the
kernel vector $z_0-z_1$ violates $x_0=x_1$. The first dyadic layer is
exceptional, since that kernel vector does lie in the Walsh chart.
Even over odd primes the two individual coordinate images do not
preserve their specified intersection.

There is a separate defect for the **total cyclotomic rank-five
quotient** of CP-356. Its kernel generator has all six entries units,
so that quotient is injective on any proper literal coordinate
restriction. Without such a restriction $P_0,H_1$ both map
isomorphically to the quotient, while $W_{01}$ maps to the image of
$B$: the kernel is the bridge generator plus an element of $B$.
Only the $P_0$–$H_1$ edge acquires a free extra line. Restricting to
a full-support graph mark gives this same one-line defect precisely
when its anchor components are distinct. These facts distinguish
linear gluing on the six-slot diagram from its smaller quotient or
from ordinary word merging.

Run the [integer unit-pivot checker](../../computations/check_three_chart_active_marks.py) for all 24,576 physical graph, restriction and anchor choices. It detects the primitive bridge relation in exactly 624 cases.
