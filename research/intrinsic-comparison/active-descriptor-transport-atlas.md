# The active source and low target across the three matching charts

Use the active [CP389 source packet](carried-star-spectator-descent.md)
in the [CP283 mirrored ledger](full-six-disjoint-folded-rechart.md).
On the old matching \(01|23\) use the all-plus fill sheet,
ordinary selector and both outside orders from CP389.
Transport these actual indices and their scores to the other two
matchings by physical relabelling. The construction retains
the ordered descriptor and the transported score; it is not an
assertion that every relabelled compensation score is an old score.

## Ordered orbit and two coarser views

Write \(x^{kl}_{i\leftarrow j}\) for a source at the one-plus word
\(j\), with mover \(i\), low target at the two-plus word \(ij\),
and ordered outside list \((k,l)\). The descriptor determines its
matching \(ij|kl\). The matching stabilizer \(D_8\) acts regularly on
its eight descriptors, and the full physical orbit is all 24
ordered permutations. At the active source cutoff each packet
has the high target and the row \(s+t_H+t_L\); modulo the high
target the source and low target still have their literal word
labels. Thus these are actual source-quotient descriptors, not
neutral fictitious words.

Forgetting the outside order, then the mover, compresses the
labels in two stages: 24 to the 12 directed source-mover
pairs, then to the four source words. The respective primitive
fiber diagonals followed by the fiber sums give \(2I_{12}\)
and \(3I_4\), or \(6I_4\) directly. These factors are sharp for
equivariant sections: the stabilizer of an output label is
transitive on its original tags there, so the coefficients of a
section, on the same fiber as that label, must coincide. Mixing
different fibers cannot repair the coefficient in the given one.

An economical different observation records both words of the
class modulo the high step. Sum the original coefficients by
source word to get \(\alpha\in R^4\), and by low-target word to
get \(\beta\in R^6\). The exact receiver is
\[
 H=\{(\alpha,\beta):\textstyle\sum_j\alpha_j=\sum_E\beta_E\}.
\]
Each directed source incidence on an edge occurs twice, once per
outside order. The incidence graph between the four source words
and six target words is the subdivision graph of the complete
graph. Changing the sign on one side, a spanning tree gives
all difference columns of the connected graph; hence the
physical image is the displayed primitive rank-nine module.
This physical surjection splits integrally without imposing
symmetry. Its kernel is free of rank fifteen.

## The exact symmetry cost

The least positive integer scale allowing an integral
\(S_4\)-equivariant lift of \(H\) is **eight**. In fact define
\[
 S(\alpha,\beta)^{kl}_{i\leftarrow j}
   =\alpha_j-\alpha_i+2\beta_{ij}+\beta_{ik}-\beta_{jk}.
\]
Summing by source label gives
\(8\alpha_j-2\sum\alpha+2\sum\beta=8\alpha_j\);
summing by target cancels the odd terms under endpoint swap
and gives \(8\beta_{ij}\). The formula is equivariant on the
genuine ordered descriptors.

For minimality, evaluate an equivariant lift on a base descriptor.
Its linear functional extends to the ambient integral coordinates
because \(H\) is primitive. Let \(P,Q\) be its coefficients on
\(\beta_{ij},\beta_{kl}\), and \(C,D\) the sums of its two
coefficients incident to \(i,j\), respectively, going to the
outside sites. Testing \(\alpha=0,\sum\beta=0\) shows from the
target requirement for a scale \(m\) that
\(4P-(C+D)=m\) and \(4Q-(C+D)=0\).
The source requirement gives \(P+D=Q+C\), by evaluating its
incident and nonincident coefficients. Thus
\(m=4(P-Q)=4(C-D)\) and \(C+D=4Q\) is even, forcing
\(8\mid m\). Over a general ring in which two is a unit the
eight-lift gives a section. Conversely the stabilizer of edge
\(01\) acts transitively on its four source/order tags and fixes
the receiver vector \(\alpha=e_0+e_1,\beta=e_{01}+e_{23}\).
An equivariant section would need four identical coefficients
summing to one at that target. Therefore a section exists exactly
when two is a unit. The joint record removes the prime-three
obstruction of the source-only quotient; it does not do so by
claiming an equivariant unweighted integral averaging.

The same scalar ideal is exactly \(8R\) over any commutative
coefficient ring, including finite reductions. The source test
now gives \(2(P+D-Q-C)=0\), not cancellation of two. Put
\(\delta=P+D-Q-C\in\operatorname{Ann}(2)\).
Then \(m=4(C-D+\delta)=16Q-8D\in8R\).
Multiplying the explicit eight-lift by any scalar gives the
reverse inclusion. At dyadic depth \(h\) the largest scaled
image has length \(9(h-3)_+\); the unscaled physical receiver
itself remains primitive at every depth.

## Fixed and chartwise cuts are different

At one fixed literal bit \(a\) plus, retain both source and target
words of the descriptor. If \(j=a\), the whole source class is
retained. If \(i=a\), \(j\ne a\), then the target alone is visible;
the actual strict source class is absent but coordinate projection
keeps the low target. Thus on the strict cut the receiver is
\(\alpha_a=\sum_{i\ne a}\beta_{ia}\), rank three, whereas
the projected-after carrier records the rank-four module with
\(\alpha_a\) and the three low target entries independent.
Its free one-dimensional difference is not dyadic torsion.
Each strict matching line can be lifted by averaging its two
order tags after inverting two; the source-only label would still
collapse the three different matchings.

In the full receiver the image of chart \(M\) is the rank-four
submodule with \(\beta\) supported on \(M\) and
\(\beta_{ij}=\alpha_i+\alpha_j\) there. Two distinct matching
images meet in the primitive alternating source line on their
four-cycle, with \(\beta=0\). A simultaneous chart-preserving
section is impossible over any nonzero coefficient ring: a
nonzero vector in that intersection cannot lift into both
distinct matching summands. Fresh three-chart intersection has
\(\beta=0\) and \(\alpha\) constant in \(\operatorname{Ann}(2)\);
it is zero integrally. After coordinate projection at the
literal bit, the three local images instead meet in the whole
line \(R\alpha_a\). Projection of the fresh full intersection
only supplies \(\operatorname{Ann}(2)\alpha_a\). The difference
is exactly \(R/\operatorname{Ann}(2)\). These distinctions persist
under physical prime-power restriction, not by comparing only ranks.

For all tagged literal bit cylinders the rule is the same:
strict support keeps only arcs with both word endpoints, whereas
projection also leaves a basis seed at any retained endpoint
whose other end is omitted. Each seeded component replaces the
one signed-total relation by a free coordinate. A nontrivial
bit prescription retaining any word in weights one or two
has exactly one seeded component. With no fixed plus bit it
is the subdivision graph on the free sites, seeded by any
omitted site; with one fixed plus it is the star of its
visible source and target words; with two fixed plus it is
an isolated target. This accounts for 70 rank-one, ten empty
and one full exact case among the 81 bit prescriptions.
This is the tagged direct sum, not a census for the packed
physical model with shared sources below.

## Putting the active rows in the old physical fibres

Fix the original matching \(01|23\) and write \(\bar j\)
for the old mate. A descriptor with \(i=\bar j\) keeps
its exact old ordinal-zero source and target labels. For a
crossing descriptor place its source on the old source of
mover \(\bar j\), with outside order \((i,\bar i)\), and
ordinal 1 if \(k=\bar j\), 2 otherwise (there are 16 copies).
Place its two targets on old negative compensation rows with mover
\(i\) in the word \(ij\), at ordinal
\(2[k\ne\bar i]+[\text{side}=L]\). These old both-middle
compensation tags have 468 copies each. The 24 sources and
48 targets are distinct, and the coordinate inclusion is
primitive. These prescriptions commute with the old actual
\(D_8\) label maps. Relabel each actual chart to its matching,
then extend the prescribed injections on its word fibres to
bijections. Calibration moves with that chart, and is not
identified with the old compensation values. The permutation
of descriptors gives \(S_4\) on this packed carrier with the
old \(D_8\) restriction, not an automorphism of the entire
calibrated ledger. The crossing word has only six old neutral
rows for eight desired target tags; moreover its stabilizing
double transposition fixes those neutral indices but freely
permutes the target tags. They cannot be supplied by an
equivariant embedding in neutral rows alone.

For a crossing descriptor let \(i_0=\bar j\). The packed
source is an actual old ordinary source of mover \(i_0\) at
ordinal one or two. Keep the two genuine old targets
\(H_0,L_0\) of that packet in word \(ji_0\), and denote its
transported crossing targets by \(H_1,L_1\) in word \(ji\).
In the imported matching choose the inverse images of
\(H_0,L_0\) in the negative compensation of mover \(i_0\) at
\(ji_0\), with distinct ordinals \(2[k\ne i_0]+[L]\).
They are disjoint from that chart's selected rows and the
prescription extends bijectively. The two foreign target
rows in each chart have negative compensation score
\(F-2p\), below the actual source cutoff
\(F-2(p+4q)+2a_0\) since \(2a_0-8q>0\).
Thus on the five shared physical coordinates the two actual
upper cutoffs are precisely
\(\langle H_
u,s+H_
u+L_
u\rangle\), \(\nu=0,1\).
Their intersection is zero, their source projections agree,
and their sum is primitive by the target minor on the four
target rows. The old literal joint upper cut on \(i_0,i\)
rejects the source word but retains both target words.
Strictly cutting first and then adding gives only
\(H_0,H_1\). Adding first and then cutting also retains
the independent mixed row \(L_0-L_1\).
This is an exact free rank-one difference at every base
change on the named common physical comparison. In particular
one must not infer the result from a direct sum where the two
charts have independent source coordinates.

[Exact controls](../../computations/check_active_descriptor_transport_atlas.py)
check the physical label action, the incidence image, and the
equivariant lift.
