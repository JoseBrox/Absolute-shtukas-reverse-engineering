# Two exact repairs for mixed intersections of the carried phases

Work on one actual seven-row descriptor of the
[rank-nine multiphase presentation](multiphase-active-atlas.md),
with source \(x\) and target axes \(H_i,L_i\) for the three arms.
We use its four fixed carried phases and \(Q\); real grades select
upper stages first, and all comparisons below then work over any
commutative coefficient ring.

## Align the labelled source copies

Let \(q\) identify the source copies and \(K=\ker q\), generated
by their differences. Use the section \(\sigma_i\) taking
\(x\mapsto x_i\) and keeping all literal target coordinates.
For stages \(F_b\) with chosen sections \(\sigma_{i_b}\), add one
common submodule \(L\subset K\) to each lifted stage. A physical
common vector \(h\) has a common lift precisely when
\[
             x(h)(x_{i_b}-x_{i_c})\in L\quad\text{for all }b,c .
\]
Indeed the possible lifts are the cosets \(\sigma_{i_b}(h)+L\)
and their only differences are those displayed. This applies also
to stages individually restricted strictly or individually projected.
It then repairs intersection of those **individual** readings, not
necessarily the projection of the original intersection.

For the four carried phases alone one can choose two source copies
per descriptor, indexed by \(\{1-s,2\}\) if \(s\in\{0,1\}\) and
\(\{0,1\}\) otherwise. Use the previous native or foreign section
in an active chart; at an inactive chart's first source stage
all targets are already admitted, so choose either allowed copy.
Their single primitive difference suffices. It is necessary on every
descriptor: for any active mover \(n\), the actual ++ and --
source stages have the same source cutoff. The ++ source graph
is \(x+t\) for its own low target \(t\), and the -- stage contains
\(x+t\) because its source is literal and \(t\) is now high. The
++ graph forces native copy \(n\), but the -- stage does not
contain the other native axis and cannot use copy \(n\).
The common row has source coefficient one. With the **original
pinned** inactive-own sections instead of making this choice, two
independent differences are forced: the inactive full source
stages meet the active graph, and the two active movers if present
already give the opposite-phase difference. Including all three
\(Q\)-flags also forces both differences. A source-only strict cut
can erase the graph; its coordinate projection keeps its source,
so one should not infer necessity on every strict mask.

## Latent endpoint equations under projection

At a given stage each target coordinate is free, forced to zero,
or equated to \(x\); at most one target is equated to \(x\).
For different masks on the different stages, take one local source
node per stage, nodes for the shared physical targets and one zero
anchor. Locally add the equations on that stage's observed targets
and identify its source with the observed source only if visible.
A grade stage that forbids the source anchors its local node to
zero. A merely unseen source is latent, not zero. For true common
extension instead identify all sources to the physical \(x\) and
include every inherited target equation, even on omitted words.
Finally read the union of the masks. In either graph a component
not anchored to zero and meeting that union gives one free
coordinate. The true extension is obtained from the local data by
identifying or zeroing such coordinates. Its quotient defect is
split free of rank the difference of the component counts, with a
forest of unit-difference equations attaining the minimum number of
independent linear conditions. No minimality for arbitrary encodings
is claimed.

For example, at \(s=2\), mover 0, the actual fixed ++ source stage is
\(F=\langle L_0,x+H_0\rangle\) and the fixed -- high stage is
\(\langle H_0\rangle\). Both use the literal positive bit at site 0,
retaining just arm 0. Their projected overlap is \(RH_0\), but their
true overlap is zero. The grade of the latter stage, not the mask,
anchors \(x=0\). As a separate example, the actual fixed ++ stages
at cutoff \(f+1-2p\) for movers 0 and 1 impose \(H_0=x\) and
\(H_1=x\), respectively. Observe them on the positive bits at 0 and 1
separately. The observations have no shared visible word, but the
full extension imposes \(H_0=H_1\) on their four target axes.

On a common mask retaining the source, losing the hidden
conditions can at most lose one equation on \(x\). When omitting
the source, restrict to target coordinates allowed by every
projected stage. Those free in all stages remain free. Of the
others let \(P\) consist of the coordinates pinned to the latent
source by at least one stage. The defect is \(R^P\) if the full
equations force \(x=0\), and \(R^P/R\mathbf 1_P\) otherwise
(with zero defect if \(P\) is empty). A literal conjunction
omitting the source retains at most one arm, so this defect has
rank at most two. Two stages cannot attain two: each would have
to pin a different visible axis, allowing both, and then neither
has a latent conflicting pin, so the common diagonal survives.

The rank-two maximum is attained by three actual stages on the
positive bit at 0, still at \(s=2\). Use \(Q\)'s source stage
\(\langle H_0,x+L_0\rangle\), \(F\) above, and \(Q\)'s chart-1
compensation stage \(L_1=x\). All separate projections give
the full arm 0. The first two share the line \(x+H_0+L_0\);
the third kills it as its \(L_1\) coefficient is zero. Thus
the actual projected intersection is zero. The physical swap
\((01)\) carries the same rank-two example to the positive bit
at 1. Keeping the old bit at 0 **fixed** after transporting the
flags instead gives zero defect there.

## The exact retained-coordinate record on a common mask

Consider the specific class of repairs which retain selected old
coordinates in every projected stage, intersect, and only then
forget the added coordinates. For a nonempty mask, retain the
source if hidden, every hidden \(L_i\) and every hidden \(H_i\)
on an arm in the quarter \(\{0,1\}\). These suffice: only these
target axes can ever be pinned to \(x\). Every other hidden
target can be zero-filled without creating a conflict.

Each of the named coordinates is independently necessary.
For a forgotten \(L_i\), compare \(Q\)'s \(C_i\) requiring
\(L_i=x\) with \(Q\)'s \(B_j\) for \(j\ne i\) (use the visible
arm for \(j\) if the source is omitted). The one conflict is
at \(L_i\); omitting it reintroduces the visible source or its
visible low target. For a forgotten quarter \(H_i\), fix the
native moving sign so \(L_i\) is high, and use the two outer
signs at their respective source stages. One requires
\(H_i=x\), the other \(H_i=0\). When the source is hidden and
arm \(m\) remains, lower each threshold to the minimum of its
source score and foreign arm-\(m\) score. Both arm-\(m\)
targets are then admitted, but the native low \(H_i\) is still
below both thresholds: its increment from baseline is
\(-2p+8q-a<0\), whereas the foreign increment is nonnegative.
Add \(Q\)'s \(C_m\) linking \(L_m=x\). Forgetting just \(H_i\)
again reintroduces a visible coordinate. Finally, if the
source itself is omitted on a nonempty arm, just compare
\(Q\)'s source stage on that arm with a foreign compensation
stage: even keeping all other targets cannot recover the
latent link without the source. On the empty visible mask
no coordinates are necessary. This minimum is for retaining
literal coordinate rows, not for compressed linear summaries.

The [seam and patch replay](../../computations/check_multiphase_mixed_intersection.py)
uses the verified physical pins, 36 opposite-phase pairs and
192 mask cases, including exact comparisons over
\(\mathbf Z/2,\mathbf Z/3,\mathbf Z/4\). It distinguishes
per-flag source-copy alignment from discarded endpoint information.
The [retained-coordinate replay](../../computations/check_multiphase_projection_records.py)
checks 8,980 finite-family states, 20,772 pair controls and 120
indispensable-coordinate witnesses, with independent row reduction at 2, 3 and 5.
