# A shared record for the rotating carried quarters

Keep an actual CP391 descriptor with source \(x\) at site \(s\)
and arm targets \(H_i,L_i\) for the three \(i\ne s\). In each
matching the native arm is the partner of \(s\). The marks now
range over the physical orbit of the [carried quarters](multiphase-active-atlas.md):
choose any pair \(E\), any carried site \(k\notin E\), and any of
the four fixed signed phases. All of these marks are evaluated on
the **same** descriptor plane; rotations transport the ordered
tags, quarter, phase labels and carried bit. This is not a
renaming of a different axis in each term of an intersection.

## A joint cyclic family needs three source copies

Put the three native arms in cyclic order. For native mover \(n\)
choose quarter \(E=\{s,n\}\) and carry the next arm \(k\). Give
the source endpoint of the quarter outer sign plus so the
source is shifted (status one), and use both moving signs.
At their actual source stages the two flags have the form
\[
  \langle H_k,L_k,H_n,x+L_n\rangle,\qquad
  \langle H_k,L_k,L_n,x+H_n\rangle .
\]
The preceding arm does not occur. To see the precise grade order,
subtract the source-word baseline in each phase. The native high,
carried arm, source, preceding arm and native low are respectively
\(6p+8q-a,\ 2,\ 2a,\ 0,\ -2p+8q-a\), in strictly decreasing order.
Only the orientation of the native high changes with the moving
sign. The source selector comes from the fixed outer sign on
the actual ordinary packet.

For a coordinate presentation of these flags, the six separate
native high lines force six basis images. The three early
source stages using \(x+L_n\) each require a further source-bearing
basis image, and none can serve two of them: in the cyclic list
one of the two flags omits the other's forced native target.
This proves rank at least nine over every field without using \(Q\).
The three source copies and six target axes of CP393 suffice for
the whole orbit: the same word-labelled basis is permuted by
physical transport, with the individual choice of section made as
in CP393. In status one use the native copy; an inactive native
arm is already wholly admitted at the literal source stage. For
active status zero with \(s\in E\), the carry arm is full by the
margin \(2-2a>0\). If \(s\notin E\), use the other quarter
endpoint, whose foreign grade is higher by \(2\lambda+2p-2a\),
where \(\lambda=p+4q\). Thus rank nine is exact per descriptor in the declared
coordinate-presentation class, not a rank bound for tag-mixing.

This orbit also forces both primitive **source-copy** differences
for a uniform seam in that presentation, even allowing adaptive
choice of native/foreign copy. Use \(E=\{s,n\}\) with any carry
\(k\ne s,n\). At the source cutoff, the all-plus phase must use
the native copy \(n\). The all-minus phase is literal and has
only arm \(k\) wholly present, so it must use copy \(k\).
Their true common stage includes \(x+L_n\). Thus every
difference \(x_n-x_k\) is forced, and both are sufficient by
the [source-coset criterion](multiphase-mixed-intersection.md).
This differs from one fixed physical quarter, which admits a
one-difference solution after adaptive choices.

## Independent masks can lose the entire six-target record

For each of the six cyclic stages above use its own actual positive
bit cut at \(n\). It removes the source and retains the native
pair \(H_n,L_n\); both phases project onto that full pair.
The local patches after projection are all six target coordinates
freely and independently. In a true common extension, the two
phases at each \(n\) force both native target coefficients to
equal \(x\). The preceding arm is absent from another stage,
so \(x=0\). Hence the full intersection projects to zero and
the free rank-six defect is sharp (all source-deleting masks
together can observe at most the six target coordinates).
This says nothing about six lost directions on one common
mask, for which the rank-two bound from CP394 still applies.

## Even a linear mixture of the hidden rows cannot replace them

For every target coordinate \(t\), the actual orbit contains
full hyperplane stages \(F_t=\{t=x\}\) and \(G_t=\{t=0\}\).
Choose any quarter containing the native mover, move its sign
so \(t\) is low, and take outer signs plus and minus in the same
moving orientation on that chart. At the source-word baseline
(before the incidence surcharge), the native low is below by
\(2p-8q+a>0\). All foreign arms and the source are admitted,
including when the source is outside the chosen quarter.
The threshold can differ by a phase's constant fill; it is a
threshold of the actual flag, not a single prescribed numeric
grade for different phases. For any one descriptor two
complementary quarter names with their signed phases and one
allowed carry per name already suffice for all these stages.

Let \(\pi_W\) be coordinate projection to a nonempty common
literal support \(W\). Suppose a shared \(R\)-linear map
\(\rho:V\to P\) and a map \(f:P\to R^W\) factor the projection
and recover it after intersecting any of the named stage images:
\[
         \pi_W=f\rho,\qquad
         f\bigl(\bigcap_j\rho(F_j)\bigr)=\pi_W\bigl(\bigcap_j F_j\bigr).
\]
Here \(P\) need not be free. Write \(k\in\ker\rho\); its visible
coordinates are zero. If \(x\) is visible and \(t\) is hidden,
put \(v=k_t(x+t)\) in \(F_t\). Then \(v-k\in G_t\), so
their common record sees the visible source coefficient \(k_t\);
the true pair forces that coefficient to vanish. Thus every
hidden target coefficient of \(k\) is zero.

If the source is deleted, the nonempty support consists of
one full arm \(m\). Use \(u=L_m\) and \(F_u=\{u=x\}\).
For any hidden target \(t\), the vector \(v=k_t(x+u+t)\)
belongs to \(F_t\) and \(F_u\), and \(v-k\in G_t\).
The true triple forces \(u=0\), hence \(k_t=0\). Then for
any hidden target \(t\), \(v=k_x(x+u)\) belongs to \(F_u\cap G_t\)
and \(v-k\) belongs to \(F_t\), forcing \(k_x=0\) in the same
way. All these witnesses use unit equations; no division and
no field hypothesis is needed. Therefore \(\rho\) must be
injective, even if it is allowed to mix hidden coordinates.
Two or three stages suffice to test each coordinate.

With the full rotating family, **two** stages always suffice
even when the source is omitted. First \(F_u\) and a true pure
high line \(Ru\) detect \(k_x\): for \(a=k_x\), the vector
\(a u+k\) belongs to \(F_u\), and \(a u\) belongs to \(Ru\).
Their true intersection is zero. Now \(k_x=0\). For any hidden
target \(t\) on arm \(i\), choose the actual source stage on
native arm \(m\), with quarter \(\{s,m\}\) and carrier on the
third arm (not \(i\)). Choose its signs so \(x+u\) is the
source graph. This stage omits both targets of arm \(i\).
The vector \(-k_t(x+u)\) belongs to it, and subtracting \(k\)
gives an element of \(F_t\), while their true intersection forces
\(u=0\). Thus every hidden \(k_t\) is detected by a pair. This
pair-only sharpening uses the freedom to choose the carried site;
the two complementary quarters already suffice with triples.

The identity record attains rank seven. Over any nonzero
commutative ring a free target of smaller rank cannot receive
an injection: choose a maximal nonzero matrix minor and add
one unused column to those rows. The cofactor vector has a
nonzero entry and the product with each row is zero by vanishing
of the larger minors (the zero matrix is immediate).
Injectivity alone does not assert a split map. The claim is for
one common record and a literal comparison, not for a family of
records with changing receivers. One fixed quarter is
insufficient to force this uniform result: a hidden high outside
that quarter can be dropped, as in CP394.

## Restricted spectators give an exact pair-versus-triple gap

Keep all four signs of each allowed quarter/carry name and assume
the names cover every native arm. Omit the source and observe arm
\(m\). If testing **only pairs** of stage images, the exact condition
is
\[
  \ker\rho\ \subset\
       \bigcap_{(E,c):\,m\in E}\langle H_c,L_c\rangle ,
\]
where the space for \(c=s\) means zero. The pure high line
argument still forces \(k_x=0\). For any hidden arm \(i\) that
is not a common spectator, choose a quarter containing \(m\) with
spectator other than \(i\), and its status-one source graph on
\(m\). Both targets of \(i\) are below the source: the increment
is zero for an uncarried outside arm and \(8q<2a\) for the other
endpoint of that active quarter. The same source-stage versus
\(F_t\) argument detects the \(t\)-coefficient on \(i\).
For sufficiency, any stage with a projected axis not present
literally must use a shear on native \(m\); if the spectator \(c\)
is not the source it has both its targets admitted before
that shear, by \(2>2a\). Hence if either stage has such a
projected axis, it contains the whole permitted kernel and
their image representatives can be aligned inside it. Otherwise
each projected axis of either stage already occurs literally,
so no compatible projected direction is lost on intersection.

For instance allow only quarter \(\{0,1\}\) carried by 2 and
quarter \(\{2,3\}\) carried by 0. Take source \(s=1\) and
the positive bit on arm \(m=0\). Quotienting the hidden arm 2
leaves every pair exact, but the three hyperplanes for
\(L_0=x,\ t=x,\ t=0\), \(t\) a target of arm 2, add a false visible
\(L_0\) after quotienting. The actual triple retains \(H_0\)
but not \(L_0\). Adding a second spectator for \(\{0,1\}\)
eliminates this pair-only loophole. This example does not need
\(Q\).

## Transporting the cut is essential

At \(s=0\) the literal minus bit at 3 permits source and arms 1,2.
For the original quarter \(\{0,1\}\) carried by 2, the hidden
\(H_3\) is harmless in the CP394 retained-coordinate record.
Carry that mark by the physical cycle \(1\mapsto3\mapsto2\mapsto1\).
The new quarter is \(\{0,3\}\), carried by 1. Its genuine native
arm 3 has near-low stages with \(H_3=x,H_3=0\); still holding the
old bit at 3 and omitting \(H_3\) gives a false visible source
line. Carrying the mask itself instead gives the literal minus
bit at 2; the harmless omission transports to \(H_2\), which is
outside the new quarter. This distinguishes a genuine transport
from keeping the old physical word cut fixed.

[Exact controls](../../computations/check_rotating_quarter_common_record.py)
replay the rotated grades and named literal witnesses on the
verified ordered pins. The same replay also gives a rank-two
common-mask witness using three rotated stages in just one
physical chart, without \(Q\); its transported mask retains the
defect and the frozen mask does not.
