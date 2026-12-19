# The four-site pure parity graph receiver

**Scope.** This is an integral calculation on the sixteen labelled words and the
native pure flags, including their literal upper joint steps. It neither places
all 207 calibrated mixed marks on this module nor gives a mixed price formula.
For the named row indexing and unit graph recipe use the
[actual disjoint placements](full-six-two-disjoint-standalone-parities.md),
[disjoint products](full-six-disjoint-parity-products.md) and
[incident placement](incident-third-color-fixed-depth.md).
The [separate overlapping placement](full-six-overlapping-parity-triangle.md)
gives the native triangle control with its tested marks; the
[fixed-ledger audit](full-six-fixed-ledger-parity-audit.md) does not say all
the standalones can coexist with the unchanged full ledger. This note uses
one synchronized row index: place the three matchings by relabelling the
sites on the same word slate, without independently permuting row registers
along the different edges. Each register has the calculation below.

## 1. Actual columns and raw sums

Let \(R\) be a commutative ring, \(V=\{1,2,3,4\}\), and
\(M=\bigoplus_{S\subset V}Rx_S\), where \(S\) is the set of plus sites.
For a pair \(e=ij\), its zero upper parity step \(H_e\) has the following
disjoint supports:
- the literal joint top \(x_S\) if \(i,j\in S\);
- the unit graph column \(x_S+x_{S\triangle e}\) if precisely one of
  \(i,j\) is in \(S\), counting each unordered pair of words once;
- no column if both sites are minus.

Write \(J_e^+\subset H_e\subset J_e^0\) for the corresponding joint top
and joint nonnegative steps. The first is spanned by the both-plus words, the
last by all words except the both-minus ones. An ordinary coordinate projection
of a sum always commutes with the sum; the strict operation in §3 is instead
intersection with the retained coordinates.

Take a simple graph \(G\) on \(V\) of selected pairs. In weight \(k=|S|\),
the token graph has one vertex per \(k\)-subset; moves exchange the
membership of the two ends of an edge of \(G\). Mark a vertex if it contains
a selected pair (so an actual joint top is in the sum). On a connected component
\(C\), put \(L_C=\sum_{e\in G}H_e\) in that component. Then:

- If marked, \(L_C=R^C\).
- If unmarked and bipartite, \(L_C\) is the kernel of the signed total
  for a bipartition, including a one-vertex component.
- Otherwise \(L_C\) is the inverse image of \(2R\) under the unsigned total.

For proof, a spanning tree gives a free primitive signed-total kernel,
by induction deleting leaves. Each literal basis vector has signed total a
unit, while an extra same-side edge has signed total \(\pm2\). The signed
and unsigned totals agree modulo \(2R\). This proof works before or
after any base change, and distinguishes the image from tensoring an
abstract index-two lattice.

Let \(c\) be the number of connected components of \(G\), including
isolated sites, and \(b\) the number of those which are bipartite. Token graph
components are indexed by counts in the original site components. On a
spanning tree move a nearest token or vacancy to match the desired status
of a leaf, then fix that leaf and induct. This connects any two placements
with the same counts. An occupancy of at least two in a site component is
marked: some such placement occupies the two ends of an edge. Otherwise a
token component is a product of the selected one-token site graphs, and
is bipartite exactly when each factor is. Therefore the weight-\(k\)
integral sum has rank \(\binom4k-\binom bk\) and exactly
\(\binom ck-\binom bk\) Smith factors equal to two, with all other
nonzero factors one. In particular at \(p^h\) its physical image length
is the rank times \(h\) minus that count at \(p=2\).
The complete graph has only one nonunit factor, in weight one; a triangle
and an isolated site have one each in weights one and two. The common
intersection has one scalar per token component not hit by a both-minus
condition. Its surviving components have count at least \(|C|-1\) in
each site component \(C\), so its rank is \(2^c\); a spanning forest
already determines that intersection.

For a fixed literal projection to words \(X\), intersecting first and
then dropping coordinates retains one common scalar for each old
unanchored token component meeting \(X\). Dropping first and then
intersecting uses only the induced token graph on \(X\) and the
surviving zero anchors. Literal joint steps may also be included by
adding their omitted words as zero anchors. The difference is free,
with rank the difference of these two numbers of components: a
surviving old unanchored component gives a unit diagonal among the
new free components it meets. This compares projected intersections;
it is not the strict-support sum operation in §3.


The same spanning tree argument works when literal columns are added or
removed and the surviving positive graph columns have different supports: use
the actual surviving graph and its literal seeds. In particular, if only the
literal middle of each input is retained before summing, its top seed is
absent; this is not passing to one common quotient. A triangle \(123\)
with the tail \(14\) has a connected weight-two token graph and the odd
cycle \(14,24,34\). Its middle-before-sum Smith list is \((1^5,2)\),
but the raw high sum is all six coordinates.

## 2. Two sharp simultaneous-basis tests

The highs \(H_e\) have a simultaneous integral coordinate basis if and
only if \(G\) is a forest. To also make all the \(J_e^+,J_e^0\) coordinate
submodules, \(G\) must be a star forest (each connected component a star
or a singleton).

For the first sufficiency view \(M\) as the squarefree ring
\(R[x_1,\ldots,x_4]/(x_i^2)\). Here \(H_{ij}\) is the ideal
\((x_i+x_j)\). Within every rooted tree take \(z_i=x_i\) at the root and
\(z_j=x_j+x_i\) when \(i\) is the parent of \(j\).
The squarefree \(z\)-monomials are unitriangular in the old squarefree
monomials (replace a child by its earlier parent). Those containing
\(z_j\) are in the desired ideal. They span it integrally: over the
integers they span a primitive sublattice of the same rank, and the same
split then base changes. For a star with centre \(i\), the joint top
is the ideal \((z_i z_j)\), and the upper nonnegative joint is
\((z_i,z_j)\). The same monomials give their coordinate subsets.

For necessity, coordinate submodules in one basis satisfy distributivity.
On a triangle in its weight-two sector the three parity planes are, after
naming its three coordinates \(a,b,c\),
\(\langle a,b+c\rangle,\langle b,a+c\rangle,\langle c,a+b\rangle\).
Every pair meets in the same line and sums to the full sector. This gives
a distributivity defect over every field, not just at two. For a chordless
four-cycle the four weight-one graph columns have an alternating sum
relation and distinct lines have zero pairwise intersection; this gives
the same obstruction. These cover every four-site cycle.

If the graph contains a component which is not a star, there is an edge
\(e=uv\) with further incident edges \(f=ua\), \(g=vb\); the two
spectators can coincide in a triangle. Let \(U=J_e^0\cap J_f^0\) and
\(W=J_e^0\cap J_g^0\). For a fixed spectator word, the two middle arms of
\(H_e\) lie separately in \(U,W\). The middle graph line belongs to
\(U\) iff \(a\) is plus and to \(W\) iff \(b\) is plus. When both
spectators are minus, its class in
\[
 (H_e\cap(U+W))/((H_e\cap U)+(H_e\cap W))
\]
is free of rank one. The top word contributes no defect. This proves
necessity with the joint steps even for the three-edge chain, whose pure
highs do split.

## 3. Strict support and its finite image

Keep an arbitrary set \(D\) of literal words and restrict to its coordinate
summand. Strict-then-sum retains just the induced token edges and the
retained top seeds, since each single parity has disjoint supports.
Sum-then-strict intersects the old component lattice with \(R^D\).
Their difference on an old component is the kernel of the natural map
`(retained coordinate space)/(strict-then-sum) → (old coordinate space)/(raw sum)`.
The source is computed by the three rules of §1 on the induced graph.
If the old component was marked, its cokernel is zero. If it was
unmarked bipartite, the map is signed total and the defect is free of
rank one less than the number of nonempty induced components (zero on
an empty restriction). For an old unmarked odd component, let \(b',o'\)
be the numbers of retained bipartite and odd components. The map
\(R^{b'}\oplus(R/2R)^{o'}\to R/2R\) adds their totals modulo two.
The kernel is \(R^{b'}\oplus(R/2R)^{o'-1}\) if \(o'>0\), and
\(R^{b'-1}\oplus2R\) if \(o'=0<b'\). Here \(2R\) means the
physical ideal even after finite reduction.

For example, restrict the old weight-two triangle-with-isolated-4 component
\(\{14,24,34\}\) by the old \(J_{23}^0\). The two retained coordinates
must have total in \(2R\); the strict-first image is the line \((1,1)\).
Their difference maps isomorphically to \(2R\) via the coordinate
difference, so it first appears at dyadic depth two.

In a connected four-site graph the weight-two and higher raw sums are
full. In weight two a bipartite site graph gives a bipartite token graph
(by token count on one side). If the site graph is not bipartite it has
at least four edges, hence at most two nonseed vertices. Therefore the
strict-support defect is free and has rank at most three. It is attained
on the star \(\{12,13,14\}\) retaining the three leaf pairs
\(\{23,24,34\}\), which are exactly the weight-two words in
\(J_{23}^0\cap J_{24}^0\cap J_{34}^0\). Each strict parity intersection
there is zero. In weight three an unmarked vertex is an independent triple;
there is at most one, attained on the same star by retaining only its three
leaves using \(J_{23}^+\cap J_{24}^+\). There is no weight-four defect.

These are restrictions of the named integral word support. A free defect on
a star means that a common splitting is not in general a splitting by the
old physical cuts. Conversely even an ordinary dyadic Smith factor may
depend on the synchronized row indexing. Neither result licenses replacing
marked site transport by an arbitrary identification of registers.

The [exact replay](../../computations/check_four_site_parity_graph_receiver.py) checks all 64 labelled graphs, 3,116 connected bulk restrictions, the 192 noncentral joint obstructions at the stated finite depths, and the explicit squarefree bases.
