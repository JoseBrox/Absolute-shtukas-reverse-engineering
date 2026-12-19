# Incident pure-color paths: a common primitive basis and a fixed-drop obstruction

This is a fixed-depth comparison on specified native *pure*
paths, not a simultaneous realization of the full
[CP123 bit atlas](common-bit-atlas.md) with all third colors.
We use the unit graph recipe on the actual word-labelled slate of
[CP276](full-six-two-disjoint-standalone-parities.md), and separately its
neutral [CP308 packet slice](full-six-disjoint-quarter-products.md)
for the named port comparison. The
[one-chain result](mixed-bit-chains.md) and
[mixed price ambiguity](mixed-price-gauge.md) do not by themselves
give this joint comparison.

Number the incident sites \(1,2,3\) and retain site \(4\) as a
literal spectator. On each matched row index and each fixed bit
of site \(4\), the graph color of a pair \(ij\) has top coordinate
on \(++\), the unit graph line on its two middle words, and no
upper zero cut on \(--\). Its joint color grades the two extreme
words oppositely and the middle two equally. Choose the indexing
of each old word fibre so the actual old \(12\) middle
bijection has equal indices; its pairs are disjoint, so this is
an indexing, not changing a row. Now place the second pure path
by exchanging sites \(2,3\) on literal words while keeping the
row index fixed. This is an integral placement of the named
graph line and joint bit flags. It is not asserted to preserve
the new incident color's unrelated old nonpure calibrations or
to be an automorphism of the entire original list.

## The two ordered paths split in one basis

On the sites-\(123\) weight-one sector let \(e_i\) mean the
word with sole plus at \(i\). A common unimodular basis is
\((e_1+e_2,e_1,e_1+e_3)\). The \(12\) path is initial in this
order and \(13\) initial in reverse order. On the weight-two
sector let \(e_i\) instead denote the sole minus at \(i\);
a common unimodular basis is \((e_3,e_1+e_2+e_3,e_2)\),
with the same orders. Indeed the first two vectors in the
weight-two sector span \(\langle e_3,e_1+e_2\rangle\),
the last two span \(\langle e_2,e_1+e_3\rangle\).
The remaining two sectors are single coordinates.
For nonnegative parity and joint increments \(a,b\), the
weight-one grades in the \(12\) order are
\(a,-a,-a-2b\), and the weight-two grades are
\(a+2b,a,-a\); for \(13\) the orders reverse with its own
increments. Ties are retained whole. A signed terminal full
scalar shifts all positions equally in a block.
One can also keep any independent spectator/private scalar
factor constant on the paired indices, and choose thresholds
conditional on that factor.

Consequently any fixed integer scalar row stack on these retained
profile flags has a joint physical image obtained by the **active
column submatrix on each common basis lane**. Reduced modulo
\(p^h\), a nonzero Smith factor \(s\) contributes exactly
\((h-v_p(s))_+\) to its length. This follows by the actual
unimodular bases before reduction, rather than saturating images.
Only the finitely many active scalar matrices can contribute
prime or depth exceptions, independently of how many row indices
repeat them. In particular identity-source sums of the two flags
are primitive. This says nothing about every unrelated pair of
third-color CP123 shift-packet profiles. Also a *signed interior*
joint increment can expose additional different lines (e.g.
\(e_2,e_3\) on weight one), so the assertion of one basis for
the whole positive family must not be extended to arbitrary
signed interior profiles.

## A fixed physical drop still does not commute

In the actual weight-three word lane of the four-site packet,
let \(a,b,c,d\) be \(0111,1011,1101,1110\).
Choose an unchanged common neutral row index in all four cells:
in the old 60,000-row slate each word has 3,750 rows, at most
468 source indices per such cell, and at most 132 further
individual fill indices in each of two cells. The union of these
excluded indices is smaller than the available set.
Keep the common positive scalar-fill sheet. Under the genuine
zero-based swap \((12)\) the old \(01|23\) matching becomes
\(02|13\) and \(b,c\) interchange. On this lane the actual high
pure parity conditions from the old and transported matching
are respectively
\[
  x_a=x_b,\quad x_c=x_d,\qquad
  x_a=x_c,\quad x_b=x_d .
\]
They form the labelled cycle \(b-a-c-d-b\), not four
unlabelled copies of a single flag. The old and carried
\(Q_{++,++}\) grade is scalar on this neutral slice; no claim
is made to its equality on the whole active census.

For any selected subset of these four conditions let \(G\) be
its edge graph and \(X\) a chosen set of retained physical words.
Dropping after imposing the conditions requires equality on \(X\)
within each full connected component; imposing after the separate
drops only requires equality within components of \(G|_X\).
The exact quotient is free of rank
\[
 \#\pi_0(G|_X)-\#\{\text{components of }G\text{ meeting }X\}.
\]
One independent coordinate per component proves the formula over
every coefficient ring. In particular the incident \(a-b,a-c\)
pair loses one direction when the fixed positive site-0 cut
forgets \(a\); its two individual images permit \(b,c\) freely,
but the joint image requires equality. Keeping both genuine
spectator conditions restores the path \(b-d-c\) for this drop.
Dropping both \(a,d\) (the actual two-positive-bit cut retaining
only \(b,c\) on this lane) loses the same direction again.
For the full four flags all one-positive cuts have zero defect,
while of the six two-positive cuts the two opposite retained
pairs have defect one and the four adjacent pairs are exact.
All these subsets are physical: a weight-three word is excluded
by precisely its zero-site positive test. This is compatible
with the integral two-path basis theorem; a fixed *coordinate
drop* is not one of its abstract simultaneous splittings.

Finally, adding the third incident graph color to the same
positive placement makes the weight-one upper sum generated by
\(e_1+e_2,e_1+e_3,e_2+e_3\). Its Smith factors are \(1,1,2\).
Weight two already fills by the union of the literal top words;
weight three fills and weight zero is empty at this chosen cut.
Thus the three-color upper sum has rank seven per eight-word
block, with length \(7h-1\) at 2 and \(7h\) at other primes.
Adding a literal upper restriction of a different path forces
a coordinate of odd total and hence the saturation of the
triangle lane. This is a scope boundary in the specified
positive-graph placement, not a nonexistence result for all
possible sixteen-letter gauges.

## A four-bit anchored-star split, with the old joint grades

There is a closed form for the preceding pure construction,
including all three incident edges with anchor 1. On a given
word-fibre row, write \(a_S\) for the anchor-plus word with
other plus set \(S\subseteq\{2,3,4\}\) and \(b_S\) for the same
word with anchor minus. Define the integral shear
\[
  \mathcal S a_S=a_S,\qquad
  \mathcal S b_S=b_S+\sum_{j\in S}a_{S\setminus\{j\}} .
\]
Its nilpotent part squares to zero, so it is unimodular.
For a leaf \(j\), the old literal \(j\)-positive coordinate
subspace has \(a_S,b_S\) with \(j\in S\).
Its image has the native middle graph
\(b_S+a_{S\setminus\{j\}}\); all the other added terms still
have \(j\) plus and lie in the literal \(++\) high part.
Therefore \(\mathcal S\) takes this coordinate subspace **onto**
the actual \(P_{1j}\) upper subspace simultaneously for all
three leaves. It fixes the anchor upper subspace and preserves
the literal joint \(J_{1j}\) filtration: extra terms have either
equal or higher joint grade. Each new joint grade on the basis
is the sum of the anchor and new leaf sign grades. Hence the
four coordinates \(B_1,P_{12},P_{13},P_{14}\) give all sixteen
sign choices once, in one integral basis, with the actual old
joint filtration on each edge. This provides a common split pure
star and the same fixed-depth primitive scalar tests. It is not
a physical CNOT on anonymous words: the shear terms are
essential, and it does not automatically preserve the chosen
old lower complements or all old nonpure marks. The two-leaf
version leaves the fourth literal bit unchanged.

On the neutral weight-three slice the same fixed-drop formula can
also include actual **strict** joint marks. On the specified edge
the strict joint sets the two endpoint coordinates to zero,
the parity high ties them, and the nonstrict joint is full on
that slice. For any chosen stages, label each equality component
by its common coordinate and set it to zero if it meets a
strict-joint anchor. Restriction retains the unanchored components
meeting the visible set. Drop-first instead anchors only the
anchors that remain visible and uses the induced visible graph.
The difference of the two unanchored component counts is the
exact free defect, by the same coordinate basis proof.
For example \(P_{01}^+=\langle a+b,c,d\rangle\) and
\(J_{02}^{>0}=\langle b,d\rangle\) intersect in \(Rd\);
after the literal drop of \(a\) their images intersect in
\(\langle b,d\rangle\), exposing a free \(b\)-defect even with
the strict joint mark retained.

## A distinct obstruction in the actual limiting CP123 placement

The preceding finite positive-graph results do not give
compatibility with the **literal** coordinate projector of
the common bit atlas. On the actual CP123 placement let
\(P=P_{12}^{\ge0}\) be the native third-color upper cut at zero.
Let \(\Pi\) be the canonical projector onto the literal upper
bit-sum \(J_{13}^{\ge0}\) in the shared bit basis, along its
literal lower span. The normalized rational rank of
\(P\to E/P,\ x\mapsto\Pi x\bmod P\), and its limit rank over
each fixed residue field, are exactly \(1/8\).
For \(A=P\cap J_{12}^{\ge0}\), the analogous map to
\(J_{12}^{\ge0}/A\) has exact limit rank \(1/16\); \(\Pi\)
preserves \(J_{12}^{\ge0}\) since both bit projectors are diagonal.
Both claims concern the actual chosen projector, not all other
possible complements.

Here are the source dependencies and probability computation.
In the [CP120 shift-frame opposition](shift-flags.md),
two native different-color cuts of relative ranks \(v,u\)
have intersection rank \((v+u-1)_+\); apply separately to
the parity and first coordinate, and to parity and the
opposite coordinate of rank \(1-u\). In CP123's exact
two-coordinate split the upper \(T_1\) space \(X\) and
complement \(Y\) differ from these old opposite cuts by
vanishing normalized rank. On the native scalar \(G\) block,
the parity upper rank is \(v=F(-G)\) and the reference upper
coordinate rank is \(u=F(-G-b_3/c)\) for
\(c=\sqrt{\log2/2}\), with \(F\) the standard normal upper
tail. The CP123 histogram matching keeps the labelled split
\(G,T_1\) as diagonal labels in the transported basis.
Its coordinate score is \(b_1=c(G+T_1)+o(1)\) in probability,
and \(b_1+b_2=2cG+o(1)\) similarly. Hence the literal
\(J_{13}\) projector differs by \(o(N)\) rows from the
reference \(X\) with threshold \(-G-b_3/c\); the literal
\(J_{12}\) projector similarly compares to \(G\ge0\).
Use the event that the score error exceeds \(\varepsilon\) or
the reference is within \(\varepsilon\) of the threshold,
and the limiting continuous law. Conditioning on the copied
scalar blocks and independent \(b_3\) spectator, a fixed finite
mesh of thresholds, then vanishing mesh and controlled tails,
makes these comparisons uniform for the required normalized ranks.

Over each field the rank identity on the complementary split
\(X\oplus Y\) is
\(\dim P-\dim(P\cap X)-\dim(P\cap Y)\).
The conditional limit is
\(v-(v+u-1)_+-(v-u)_+=\min(u,1-u,v,1-v)\).
Integrate over independent standard \(G,H\) with
\(b_3/c=\sqrt2 H\). With independent standard \(Z\), the
result is
\(\Pr(Z\ge|G|,\ Z\ge|G+\sqrt2 H|)\).
Rotate to independent \(A_0=(Z+G)/\sqrt2,\ B_0=(Z-G)/\sqrt2\);
the region is \(A_0,B_0\ge0,\ -A_0\le H\le B_0\).
The positive and negative \(H\) halves each have probability
\(1/16\) by a 45-degree planar wedge and the independent half-line.
Restricting to \(G\ge0\) halves the full integral by
\((G,H)\mapsto(-G,-H)\) symmetry. Integral intersection with
the literal \(J_{12}\) and the reference diagonal cut has
a common primitive part with \(o(N)\) rank loss in the comparison;
we do not tensor an intersection with a residue field and
silently call it the intersection of reductions.

The actual maps have free integral targets, since \(P\) and
\(A\) are primitive in their respective ambient lattices. The
unsaturated image length modulo \(p^h\) lies between \(h\) times
its residue-field rank and \(h\) times its rational rank, by
Smith factors. Both endpoints converge to the same limit,
giving exactly \(h/8\) and \(h/16\) in the two cases.
This is a fixed-depth description of a literal projector
obstruction, not the simultaneous native parity/parity system,
and no all-prime sum is inferred.

Two small refinements follow in the same scope. In the star,
if \(E_j\) is the old literal leaf-positive projector and
\(N_j b_S=a_{S\setminus\{j\}}\) for \(j\in S\) (zero otherwise),
the native folded leaf read is \(E_j+N_j\). Since \(E_j\)
commutes with every \(N_k\) for \(k\ne j\) and all products
\(N_jN_k\) vanish, this read is exactly
\(\mathcal S E_j\mathcal S^{-1}\). Thus the specified native
leaf reads commute, even though the old literal anchor
projector and its various folded complement choices are not
the same operator.

On the neutral weight-three four-cycle, if every choice of parity
and strict-joint stages is allowed, **no** nonempty proper
retained subset is universally exact. Choose a boundary edge
\(h-x\) with \(h\) hidden and \(x\) visible. Use its parity tie
and use the other incident edge at \(h\) as strict-zero anchor.
Drop-first imposes neither a tie nor a zero at \(x\), but the
joint graph forces \(x=0\). With parity-only choices the
universally exact subsets are the empty set, singletons, and
the full four cells. Two or three retained vertices have a path
with retained endpoints and hidden internal vertices whose ties
give a counterexample. These statements refer to the old and
carried flags on the specified neutral lane, not to all
choices of atlas gauges.

The same star calculation gives a sharp limit on what is kept:
if \(E_1\) is the old literal anchor projector and \(q_j=E_j+N_j\)
is an actual preserved leaf read, then
\([E_1,q_j]=N_j\), with four unit pivots per sixteen-word lane.
The old anchor **flag** therefore survives the simultaneous basis,
but its literal projector does not commute even with one of
these leaf reads. The common conjugated anchor read is
\(E_1-\sum_jN_j\), not either of the separately chosen single-fold
anchor reads.

[Exact finite controls](../../computations/check_cp386.py) check the corresponding marked matrix and phase identities. The limit-rank and periodic specializations use the written proofs.
