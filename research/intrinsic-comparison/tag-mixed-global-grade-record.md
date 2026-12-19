# A global grade separates labelled packets from physical word sums

Work on the actual [168 ordered rows](common-active-filtered-comparison.md).
For each source site \(s\) there are six ordered descriptor planes,
each with a source \(x_d\) and two target coordinates on each of
the three arms. Use the actual rotated fixed carried quarters of
[CP395](rotating-quarter-common-record.md). This comparison allows
one linear record mixing all tags; it does not prescribe one
coordinate system in each tag or separate numeric thresholds there.

## A single absolute threshold isolates one complete source sector

Use the old parameters \(p,q,a,f\), with \(\lambda=p+4q\) and
signed fill \(\pm f\). Fix the **same**
\(\tau_*=-2\lambda-1-f\) for the entire construction. To select a
source \(s\) and its target pair at \(n\), use matching \(sn|jk\),
cross quarter \(E=\{n,j\}\) and carry site \(k\). The source \(s\)
is outside the quarter and is not carried. For either chosen low
axis \(t\) of arm \(n\), choose the actual moving sign to make
\(t\) low (the old H/L interpretation reverses for an outside
source), and choose each outer sign. The resulting two global
stages at \(\tau_*\) have exactly the equations
\[
  F_{s,t}: t_d=x_d\ \text{for all } d \text{ with source }s,\qquad
  G_{s,t}: t_d=0\ \text{for all } d \text{ with source }s.
\]
Every other source sector is full in both. The eight pin types
used in each comparison are those of CP395, with six actual
order tags per source; the grades do not depend on the ordering
of those tags.

Here is the grade check. Let \(b=-2\lambda-1\) be the literal
uncarried outside source baseline before signed fill. The active
native low is \(b-D\) plus signed fill, where \(D=2p-8q+a\).
The old parameter bounds imply \(2f<D<2-8q\): \(p>2/5\)
and \(f^2=2p-4p^2-2G\) with \(G\ge0\) give \(f<2/5\);
\(a>8q\) and \(2p+a<2\) give the asserted bounds on \(D\).
In the selected source sector the foreign quarter arm rises
by at least \(8q\), and the carried arm by two. The other
active source is \(k\), for which the baseline is \(b+2\),
and even its native low is above \(b+8q\) before fill.
The two quarter sites have inactive native packets (the matching
is crossed), and their lowest grade before fill is at least
\(b+2\lambda\). Status one adds the actual low target to the
source column and status zero leaves it literal.

Indeed the whole selective family has the exact common interval
\[
               b+f-D<\tau\le b+8q-f .
\]
The high-fill native low attains the omitted endpoint and a
low-fill foreign quarter compensation row attains the included
endpoint. In particular \(\tau_* = b-f\) lies in this interval.
For arbitrary carried marks at \(\tau_*\) the same lower grade
check admits all sources, native highs and foreign coordinates:
only a native low can be omitted. These tests are not a way to
calibrate all mixed marks at all grades.

## Exact tag-sensitive linear record

Fix any labelled literal masks on the descriptor planes. Let \(B\)
be the direct sum of the planes for which the mask sees nothing,
and \(\pi\) the resulting labelled projection. Suppose
\(\pi=g\rho\) where \(\rho\) is one linear record; require
\[
       g(\bigcap_j \rho(F_j))=\pi(\bigcap_j F_j)
\]
for the named common-cutoff stages. The exact condition is
\(\ker\rho\subseteq B\). Sufficiency holds on any list of the
actual block-diagonal stages: equal-record representatives
agree in every observed descriptor plane. Keep those coordinates
and set entirely invisible planes to zero. This supplies a common
physical representative with the same labelled view.

For necessity let \(k\in\ker\rho\). Its labelled visible coordinates
are zero. In an observed plane of source \(s\) where \(x\) is visible,
apply \(F_{s,t},G_{s,t}\) to a hidden target \(t\).
Choose \(v\) in each source-\(s\) descriptor with
\(x_d=t_d=k_{t_d}\), and zero remaining entries. Then \(v\in F_{s,t}\)
and \(v-k\in G_{s,t}\), regardless of the other components of \(k\).
The true pair forces \(x_d=0\) in the observed descriptor, so its
\(k_{t_d}=0\). If its source is hidden but some arm is observed,
choose a visible target \(u\). For any hidden target \(t\),
do the same test using \(v\in F_{s,t}\cap F_{s,u}\) with
\(x_d=t_d=u_d=k_{t_d}\) in each source-\(s\) tag.
The true triple forces \(u_d=0\), hence \(k_{t_d}=0\) there.
For the source, choose \(v\in G_{s,t}\cap F_{s,u}\)
with \(x_d=u_d=k_{x_d}-k_{t_d}\) and \(t_d=0\);
then \(v-k\in F_{s,t}\). In the observed descriptor this
detects \(k_{x_d}\). Other source sites are full in the named
stages and can absorb arbitrary components. No argument assumes
that a kernel vector is supported in only one descriptor.

If \(m\) descriptor planes have any visible coordinates, keeping
those entire planes gives free rank \(7m\). No smaller free
record can be injective on their direct sum over a nonzero
commutative ring, by the maximal-minor argument in CP395.
For an ordinary common bit mask, each represented source site
has all six descriptor planes observed: the exact rank is
42 per such site. A positive single bit, a negative single bit,
two positive bits, and a single literal source word give ranks
168,126,84,42 respectively.

## Pairs have a smaller optimum than triples

At \(\tau_*\) every actual carried stage in a source sector
is full or singly constrained (\(t=x\) or \(t=0\)); the other
six axes are admitted. For **pair** comparisons only, where one
literal mask keeps a whole arm but hides its source, a shared
record must retain the visible targets and that source, but can
discard all hidden targets. Where the source is visible, the
selective pairs from above still force the full descriptor.
Entirely unobserved descriptors can be discarded. To see the
source requirement when two visible targets \(u,v\) from one arm
are retained, compare \(F_{s,u}\) and \(F_{s,v}\). A kernel vector
has zero visible coordinates. Choose a representative with
\(x_d=u_d=0,\ v_d=-k_{x_d}\) in each source-\(s\) descriptor
for the first stage; subtracting the kernel vector gives the
second stage. Their true intersection requires the two targets
equal, so the observed \(k_{x_d}\) must vanish.

For sufficiency, representatives of a common pair record agree on
the visible coordinates and source of each partly observed plane
in which the source is hidden. Match the hidden target equations
directly. Opposite equations \(t=x\) and \(t=0\) on the same hidden
axis are the sole possible conflict. They consume the only
equation of **both** stages on that plane, so reset its unobserved
source to zero in the common representative without changing
any visible target. The pair rank on a partly observed plane is
three for an arm with source hidden, seven with source visible,
and zero if nothing is observed. In particular a positive bit
cut has sharp pair rank \(42+3\cdot18=96\) versus triple rank 168;
the projection to one two-site word has sharp pair rank 36
versus triple rank 84. These pair counts use literal masks,
not partial observations of just one of an arm's two coordinates.

## If only physical word sums are observed, rank 28 is exact

Define \(\alpha\) by summing the six full seven-coordinate
descriptor vectors separately at each source site. The
word-sum observation factors through this rank-28 map:
a singleton word reads its source sum, and a two-site word
\(\{s,i\}\) reads both H/L sums from source \(s\) and both
from source \(i\). This last overlap is allowed; it is taken
only after preserving the four source-resolved aggregates.
The old carried stage is identical in each of the six
descriptor planes at a fixed source site. Therefore
\[
       \alpha(\bigcap_j F_j)=\bigcap_j\alpha(F_j)
\]
over every coefficient ring: place each common source aggregate
in any one actual descriptor of that site. More generally
\(\ker\rho\subseteq\ker\alpha\) suffices for reflecting the
word-sum observation; equal \(\rho\)-representatives have a
common \(\alpha\)-image, which lifts by the same construction.

Conversely, factoring the full physical word sum makes the
source coordinate of \(\alpha(k)\) zero for \(k\in\ker\rho\).
The common-threshold \(F_{s,t},G_{s,t}\) test above exposes
\(\sum_{d:\,s(d)=s}k_{t_d}\) as a false visible singleton
reading unless this aggregate target coordinate is zero.
Thus \(\ker\rho\subseteq\ker\alpha\) is also necessary.
The lower bound already uses only the four observed singleton
sums, and rank 28 is optimal whenever they all remain visible:
choose a single descriptor per site for a rank-28 section.
This does not classify aggregated masks deleting some source
words. In particular rank 168 for the full labelled record and
rank 28 for the full word sum are different requirements, not
competing sizes for the same observation.

[Exact controls](../../computations/check_tag_mixed_global_grade_record.py)
check the common-cutoff stages on the original placed pins.
