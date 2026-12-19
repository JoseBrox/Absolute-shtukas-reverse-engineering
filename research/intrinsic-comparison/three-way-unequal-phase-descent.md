# Three-way descent for raw reads and relative comparisons

Use the [actual CP374 short arrow](unsplit-long-residue-repair.md)
\(\texttt{0123}\to\texttt{0213}\), with full short \(cd\),
left incident long \(be\) and right incident long \(af\).
As in [CP400](unequal-phase-paired-receiver.md), denote
their absolute tags by \(X,\ell,r\). The short read here
is the full pair total or its separately supplied label,
never the one visible \(d\)-word. The actual old \(G\)
allows all triples with one common coarse class, while
old \(F\) further gives \(\ell=r\) in the absolute tag.
Write
\[
  C=I_7/J_5,\qquad D=I_7/J_4,\qquad K=J_4/J_5,\qquad
  \pi:C\longrightarrow D .
\]
Each physical cap \(N\) retains exponents strictly less
than \(N\). Use the actual CP399 relative map
\(V^7=6^3,\ V\mapsto U^3\), not a same-ring lift.

## Any finite family of rectangular raw requests glues

A raw request observes \(X,\ell,r\) at three declared caps.
Observing none of one component is allowed. Use the **true**
common quotient for each pair: if the request kernels are
\(H_i,H_j\), this is the quotient by \(H_i+H_j\).
Equality there is equivalent to an actual simultaneous
two-request lift.

Pairwise compatible raw requests have a common old \(G\)
lift, and the same assertion holds with \(F\) throughout.
Choose a request of highest cap separately for each component.
Pairwise compatibility makes each chosen value agree with all
other reads of that component. It also checks the coarse
equality of any two chosen values through their common cap,
since the two choices come from requests which lift together.
In \(F\) it checks absolute equality of the two long reads
through their common cap. Now use the highest-anchor
construction of CP400: choose a highest-cap absolute lift
and fill the other differences in the actual clipped \(K\).
In \(F\) first combine the two agreeing long reads into the
higher one. The resulting tuple realizes every request.
The proof applies to any finite number of rectangular raw
requests and uses the actual old lifting of the first words
and complements.

At exponent 28 the word **true** is essential. Take three
raw requests with distinct high cap 29 on \(X,\ell,r\)
and cap 28 on the remaining components. In the embedded
order the proposed high values \((0,0,3V^7)\) agree on the
coordinatewise meets, which miss exponent 28. They do not
agree on the true pair overlaps: that exponent is old
coarse data and must be shared. In genuine saturation,
it is relative instead, and those raw values admit an
actual \(G\) lift. The hybrid embedded input with saturated
absolute labels has not acquired this independent relative
edit. This check is not a raw counterexample to the theorem.

## Three relative comparisons give a different problem

The named arrow has the actual comparisons
\[
  \delta_L=\ell-X,\qquad \eta=\ell-r,\qquad
  \delta_R=r-X.
\]
The right relative read is the old right long reference
minus the same short total. The three comparisons obey
\(\delta_L-\eta-\delta_R=0\) in \(K\).

Keep one common actual raw base: observe all \(X,\ell,r\)
through cap \(N_0\). Make three requests, each retaining
that base and just one of \(\delta_L,\eta,\delta_R\)
through its own cap \(a,b,c\ge N_0\).
On any fiber of the base, choose an old \(G\) lift and
subtract its three comparisons. The remaining possible
changes are
\[
   (\delta,\eta,\delta-\eta),\qquad
                    \delta,\eta\in F_{N_0}K.
\]
Indeed \(X,\ell,r\) may each change by an independent
\(K\)-tail with the raw base unchanged; any common coarse
change cancels in the displayed differences. Thus **each
pair** of individually attainable requests with the same actual raw base lifts. Their
true pair common quotient is just that common raw base.
But three requested comparisons glue only if their signed
sum vanishes through \(m=\min(a,b,c)\).
For sufficiency choose lifts of the three differences and
correct the one with lowest cap by the resulting discrepancy
in \(F_mK\). The corrected differences are actual old \(G\)
differences. The precise pairwise-to-global obstruction,
with that common raw base, is
\[
                        F_{N_0}K/F_mK .
\]
This is a subquotient of the actual tag module; it need
not be a direct sum of residue coefficients across several
coefficient depths.

For a concrete one-lane failure set \(N_0=41\) and all
three comparison caps to 42 in the shifted embedded
order. Let \(t\) be a nonzero coefficient multiple of
\(9V^9\), of exponent 41, and request \((0,0,t)\) with
zero raw base. These data are on the existing highest
\(9K\) tag, not a rescaled arbitrary input. The first
two requests lift with all three raw references zero.
The first and third lift with \(X=\ell=0,\ r=t\);
the second and third lift with \(X=0,\ \ell=r=t\).
All three choices are old \(G\) sections because \(t\in K\)
and the actual complementary words can be filled.
No single tuple gives the three specified comparisons.
One can take a nonzero nilpotent coefficient in \(A=O/3\).
Dropping any of the comparisons loses this obstruction.
In old \(F\), \(\eta=0\) and \(\delta_L=\delta_R\), so
the first and third requests already detect the failure.

## Sharp repairs at one layer, and with an already read head

At one layer write the two free comparison values
\((\delta,\eta)\in A^2\). Adding the \(\eta\)-value to
the third request suffices: together with \(\delta_R\)
it recovers \(\delta_L\), and the true pair overlaps now
check both required values. This needs one extra
\(A\)-lane and is sharp even for an arbitrary refinement
of **one** request. For example, a refined right request
which identifies two distinct points \((\delta,\eta)\)
and \((\delta+u,\eta+u)\) of the same right fiber still
allows an impossible triple: combine the first request
from the latter with the second request from the former.
Both pairings with the refined right label lift, but
their required right difference has changed by \(u\).

For **distributed fixed-linear** refinements at one
layer, the remaining kernels of the three requests have
the form
\[
  H_1'=\{(0,v):v\in I_1\},\quad
  H_2'=\{(v,0):v\in I_2\},\quad
  H_3'=\{(v,v):v\in I_3\}
\]
for ideals \(I_j\subset A\). Pairwise compatibility leaves
defect \((H_1'+H_3')\cap(H_2'+H_3')\) modulo \(H_3'\),
since \(H_1'\cap H_2'=0\). Taking the difference of the
two coordinates identifies that defect with
\(I_1\cap I_2\cap I_3\). Here
\(A\simeq\mathbb F_{81}[\epsilon]/(\epsilon^2)\);
every nonzero ideal contains the socle \((\epsilon)\).
Thus no distribution of partial linear refinements
suffices unless at least one request is fully refined.
This does not assert a distributed nonlinear lower bound.

There is a further distinction for a fixed \(B\)-linear
**standalone** refinement on the two highest \(9K\) lanes.
At raw cap 41 the head at 38 is already observed and the
tip at 41 is hidden from the raw base. The conditional
repair still adds only one tip lane. But a fixed
\(B\)-linear refinement over the full highest context needs
two lanes in its image on at least one repaired request.
For the right request the hidden tip direction is realized
by \(X=r=0,\ \ell=9V^9\), with head lift \(\ell=9V^8\).
The auxiliary must distinguish every coefficient of that
tip. Its restriction to the actual head chain
\(A[w]/(w^2)\) is therefore injective: any nonzero kernel
element either already is a tip or becomes a nonzero tip
after multiplying by \(w=V\). The same proof applies to
either other request using its own hidden comparison
direction. Recording one whole comparison in \(9K\) in
the repaired request attains the two-lane bound. The
argument uses the declared highest context with relative
differences in \(9K\), not a linear splitting of the full
old \(K\) onto its highest layer.

## Saturation moves the defect in opposite directions

The embedded and saturated relative supports, and the hybrid image of the original relative module with its original coarse constraint, are
\[
 \{24,27,31,34,38,41\},\qquad
 \{24,25,26,27,28,29\},\qquad
 \{24,27\},
\]
respectively. The first unscaled embedded one-layer
failure occurs with raw cap 24 and comparison cap 25.
On \(9K\) it first occurs at raw cap 38 and comparison
cap 39; the e41 example tests the already-read head.
At e28 there is no embedded or hybrid relative defect:
old coarse agreement forces the comparisons there to
vanish. Genuine saturation makes e28 relative, and
the same comparison-triangle failure is witnessed by
\(t=U^{28}\) using the actual saturated corrections.
Conversely e41 loses the defect after saturation.
These are finite changes of the typed comparisons,
not a new scalar extension of the raw source or a
general completion assertion.

[Exact controls](../../computations/check_three_way_unequal_phase_descent.py)
verify the raw finite round trips, comparison-cap law,
nonreduced refinement tests, and named saturation witnesses.
## Graphic classification of three retained observation types

This fragment concerns the two **actual highest** relative lanes of
the independently marked CP400 arrow \(\texttt{0123}\to\texttt{0213}\).
Here \(X\) is the old short \(cd\) total, \(\ell\) the left old
long \(be\) absolute tag, and \(r\) the right independent long
\(af\) reference. They have one coarse value in old \(G\); on
either of the highest \(9K_B\) coefficient lanes at 38 and 41,
their relative coefficients are three independently variable
potentials in \(A=O/3\). A full short read is required to read
\(X\) in this sense; a literal retained \(d\) alone is not that
read. We make no assumed product on this observation graph.

At one such coefficient lane use four vertices
\(0,X,\ell,r\), where \(0\) is the anchor. The raw coefficients
are the three edges to \(0\); the three actual typed differences
\(\ell-X,\ r-X,\ \ell-r\) are the other three edges. Orient them
once. A request at given physical caps retains a subset of
these edges on that lane. No independent relative coordinate
is asserted on a coarse rather than relative layer.

Let \(E_i\) be the retained edge set of request \(i\), and
\(Z(E)\) the integer cycle lattice of that graph. After the
duplicate edges agree, each observed value is part of a single
edge cochain. It lifts to actual coefficients on a request if
and only if it annihilates its cycle lattice: integrate along a
spanning tree with unit signed pivots, choosing one free origin
on each unanchored component. The same test applies to the
union of two requests, so it is exactly pairwise agreement
on the **true** common quotient, not just checking literal
edge overlap. For three requests the remaining obstruction
quotient is
\[
 \operatorname{Hom}_{\mathbb Z}\left(
   Z(E_1\cup E_2\cup E_3)/
      \sum_{i<j}Z(E_i\cup E_j),\ A\right).
\]
Indeed restriction of edge cochains to the total cycle lattice
is onto, using fundamental cycles and their chord coordinates.
Its kernel is precisely the globally liftable cochain. This
argument applies to the actual nonreduced coefficient ring \(A\);
no division by a nonunit occurs.

The quotient has free rank at most one. For a graph with at most
four edges the whole cycle rank is at most one. With five edges
some two requests already contain at least four edges and
hence a cycle. With all six edges, assign each edge to one
request retaining it, which can only decrease the bicolour
cycle span. If one class has size at most one, the other two
give at least five edges and rank at least two. Otherwise the
three classes are of size two; cycles from two of the pair
unions are independent since their supports cannot both lie in
the two-edge overlap. This also gives local cycle rank at
least two, as required.

In chord coordinates \(12,13,23\) for the star based at vertex
0, the four triangles give
\((1,0,0),(0,1,0),(0,0,1),(1,-1,1)\);
the three quadrilaterals give
\((1,0,1),(0,1,-1),(-1,1,0)\), with harmless orientation choices.
Any independent pair has a unit minor. The only possible
nonunit determinant of a full-rank triple has absolute value
two, from the three quadrilaterals. The abstract index-two
case occurs when the requests are the three perfect matchings.
It contributes **no** obstruction in this actual triadic
coefficient ring, since two is a unit. It is not a statement
about transporting this comparison to a dyadic rail.
Consequently the finite linear obstruction on any one highest
lane is zero or exactly one \(A\)-coefficient. Comparing its
signed cycle value is a sharp conditional repair if the
entire obstruction is to be retained; this is not a
cardinality lower bound for arbitrary binary predicates.

For a concrete actual unequal example, take all raw short,
long and reference caps in \(\{39,40,41\}\), permuted between
the three requests, so the raw coefficient at degree 38 is
zero and the degree-41 coefficient is not read. At cap 42 let
the three retained tags be respectively
\(\delta_L=\ell-X,\ \eta=\ell-r,\ \delta_R=r-X\).
Prescribe \(0,0,\varepsilon\) at 41, where the nonzero
nilpotent \(\varepsilon\in A\) is the residue of \(\zeta_3-1\).
Each pair has a lift by choosing actual changes on the old
totals in \(9J_4\); for the pairs involving the last request use
\((X,\ell,r)=(0,0,\varepsilon)\) or \((0,\varepsilon,\varepsilon)\)
in coefficient-lane notation. All three are impossible since
\(\delta_L-\eta-\delta_R=0\) on any shared old section.
Equivalently the three individual kernels add pairwise to
the whole relative plane, but the intersection of the first
two lies in the third, giving a non-distributive kernel
comparison. This witness survives in a faithful coherent
tag lift, whereas actual natural saturation kills these
highest old relative marks. In old \(F\), where \(\ell=r\),
one can instead use the three requests retaining only the
top short value, the top common reference, and their
difference. No contradiction is asserted for raw-only
observations.

At the two highest phases simultaneously, each request's
tip edge set is contained in its head edge set. The exact
finite enumeration in the companion checks all nested
patterns with nonzero obstruction at both levels: the
tip cycle space is not contained in the head local cycle
space. Thus the restriction of the head obstruction to the
tip is a unit map whenever both are present. On both lanes
the obstruction is a single \(A[w]/w^2\) chain, not two
unlinked \(A\)-summands. One can realize both using just the
three difference requests through 42 and lower raw caps
at most 38. The preceding unequal example is tip-only.
This statement concerns the actual two retained highest
phases, where coefficient columns are independent as
\(A\)-lanes; it does not split unscaled \(3\)-power
extensions into independent additive columns.

[Graphic phase controls](../../computations/check_three_way_graphic_descent.py).

[Lean signed-triple check](../../computations/formal/cp401/ComparisonTriangle.lean) and [two-lane check](../../computations/formal/cp401/HighestChain.lean) certify abstract additive caps and the shift-compatible nilpotent model. They do not formalize the physical placement of the coefficient lanes.
