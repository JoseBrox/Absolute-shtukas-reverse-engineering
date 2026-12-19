# A word-preserving presentation for several fixed quarter phases

Keep an actual ordered seven-row descriptor plane of the
[shared-source calibration](common-active-filtered-comparison.md).
Write \(x\) for its source and \(H_i,L_i\) for the two targets on
each of the three possible arms \(i\). We compare the three matching
charts for the common mark \(Q\) and for the four fixed old phases
\(U_{01}^{\epsilon_0,\epsilon_1}*B_2\), using the actual
[fixed-quarter incidence and selector](fixed-quarter-mark-three-matching.md).
The fixed physical phase is not relabelled separately in each chart.

## Recover every individual flag with three source copies

Replace \(x\) by three copies \(x_i\) on the same physical word,
keep the six target axes, and map each \(x_i\) to \(x\). In the
larger module use the coordinate basis consisting of the six
target axes and \(w_i=x_i+H_i+L_i\). It is a unit shear of the
literal basis. A coordinate lift of a flag is a span of part of this
basis mapping onto the old flag. In this construction the map is an
isomorphism on each lifted flag; one word-preserving section works
for all grades of a given mark in one given matching chart.

Indeed a grade space consists of admitted literal target axes \(T\)
and possibly a source line \(x+v\) modulo those axes. The section
\(x\mapsto x_i\) lifts it into a coordinate space exactly when
\(v-H_i-L_i\in T\), since the coefficient of \(w_i\) must then
be one and all other source-copy coefficients must be zero.
A section keeps source and target words separately. Consequently
it commutes with both strict support and coordinate projection
for each individual grade space and each further literal word cut.
This does not say that the resulting strict cuts are themselves
coordinate in the enlarged basis, or that different charts'
intersections can be recovered by intersecting their lifts.

For \(Q\) use the native mover \(n\). For the fixed phase write
\(E=\{0,1\}\) and \(\lambda=p+4q\) in the old score parameters.
The CP267 status of a native mover \(n\in E\) is one when the outer
label \(\epsilon_{1-n}\) equals the plus selector. The moving label
\(\epsilon_n\) times the actual native incidence determines which
target axis is high: it agrees with the old \(H_n\) when
\(\epsilon_n\) is plus for source \(s\in E\) or minus for \(s\notin E\).
In status one, use copy \(n\): the shear adds the actual low target,
and the actual high target has already arrived.
When \(n\notin E\) there is no singleton shear, but both native
targets are admitted by the source grade; again use \(n\).
When \(n\in E\) and status is zero the source is literal. If \(s\in E\),
arm \(2\) is wholly admitted before the source by the exact grade
difference \(2-2a>0\). Otherwise use \(j=1-n\): this arm's two
negative-compensation rows arrive before the source by
\(2\lambda-2p\epsilon_j-2a=2\lambda+2p-2a>0\).
No target or score is changed in this construction.
The two extra directions are differences of copies of the source
word. Transporting the entire typed configuration permutes the
names of copies and of marks, not the phases of one fixed mark.

## Sharp per-descriptor rank and the role of the literal carry

Over any field, the \(Q\)-flags alone force rank at least nine
for a coordinate presentation of the single descriptor. The three
high lines need three distinct basis images. The three source
planes \(B_i=\langle H_i,x+L_i\rangle\) need three further images
with a nonzero source coefficient. Each belongs to its own
compensation space \(C_i=\{\ell_i=x\}\) and to neither other \(C_j\).
Among these six images, only four belong to any given \(C_i\).
Each \(C_i\) has dimension six. If the presentation had rank at most
eight, both remaining images would have to belong to all three
\(C_i\); yet the common intersection modulo the three high axes
has only one dimension. This contradicts the required dimension
six. An integral presentation of smaller rank is ruled out by the
same argument after field base change (or over a fraction field).
Thus rank nine is sharp in this per-descriptor class; 24 independent
descriptor dictionaries have total rank 216. No minimality is
claimed for a larger model allowed to mix descriptor tags.

For a bare control remove \(B_2\). Take \(s,n\in E\) and signs minus
on \(s\), plus on its native mover \(n\). Its native source-level
space is exactly \(\langle H_n,x\rangle\): both foreign arms are
lower by \(2a\) and the native low is below the source. It needs one
further source-carrying image, in none of the \(C_i\). The rank-nine
lower-bound argument still needs both remaining common directions
if the candidate has rank at most nine, which is impossible.
A fourth, pure source copy gives rank ten for \(Q\) and the four
bare phases when \(s\in E\): use that copy in status zero with active
mover, and the previous native copies otherwise. The actual literal
carry thus saves one rank on these descriptors, not just a score shift.

As a smaller control, take \(s=2\) and the literal minus cut at
site 3. It retains arms 0 and 1. Their two source copies give a
rank-six presentation for the retained flags. For a chart with
native mover 3, its source when admitted on this strict support
has both retained arms fully available; either retained copy can
serve. For either active old mover outside that cut's forgotten
arm, the same native/foreign copy argument applies. The four axis
lines each occur as a grade space: \(Q\) supplies the two \(H_i\)
and a carried phase with exchanged high supplies each \(L_i\).
The two \(Q\) source planes need distinct source-carrying basis
images. This proves sharpness over any field. These are strict
cut lifts on the smaller support; coordinate projection from the
original plane is a separate operation.

## Literal support alone cannot always replace the presentation

Here there is no enlargement: use the original flags of \(Q\)
and all four fixed carried phases on all three matching charts.
A literal bit conjunction either deletes the source, or retains it
with a set \(J\) of arms. If the source is removed the flags are
coordinate. If \(J=\varnothing\) there is just the source line.

If two arms \(i,j\) and the source are retained, the third arm \(k\)
is absent. The strict compensation space of chart \(k\) is the
whole target plane \(T\); the early spaces \(B_i,B_j\) on this same
support contain their source graphs. The intersection
\(T\cap(B_i+B_j)\) contains the primitive line \(R(L_i-L_j)\) in
addition to the sum of the separate intersections. For projection
instead, the early space of chart \(k\) gives \(Rx\).
Then \(C_i\cap(B_j+Rx)\) contains the additional \(RL_j\), because
\(C_i\cap Rx=0\). Both failures contradict a common coordinate
basis. With all three arms the full original \(Q\) obstruction
applies.

With exactly one retained arm \(i\), the inactive \(Q\)-charts
give the literal target plane in strict support and the literal
source line after projection. In a native quarter arm \(i\in E\),
choose phases with the same high axis \(X\) but different outer
status: they give \(\langle X,x+Y\rangle\) and
\(\langle X,x\rangle\), where \(Y\) is the other target. A phase with
opposite moving sign supplies \(RY\). Intersecting it with the sum
of those two planes gives \(RY\), although both separate
intersections are zero. This also covers a source in the quarter;
comparing only the two equal-sign phases would not suffice there.

For arm \(2\), the inactive fixed charts have both retained
targets at least \(2-2a\) above their strict source threshold.
In the native chart the two fixed target axes enter together
before the source, and the \(Q\) flag is the usual graph.
The basis \((H_2,L_2,x+L_2)\) works for all strict flags.
For arm \(3\), an inactive status-zero fixed chart supplies
\(Rx\) before the targets (choose an inactive quarter mover).
The \(Q\) graph then gives the same primitive distributivity failure
against the separate source and target axes. Thus strict
compatibility with one retained arm holds exactly for arm \(2\).

After projection, for \(i\in E\) or \(i=2\) an inactive fixed
minus chart admits the full target plane before \(x\), by the
foreign-arm increments \(4p+8q\) and \(2\), respectively.
The pure source from the inactive \(Q\) chart together with this
target plane obstructs the native \(Q\) graph. For arm \(3\) the
fixed foreign-arm increment is zero, so inactive fixed charts
give the source first or tie, and the native fixed arms tie with
the source. The basis \((H_3,x,x+L_3)\) then works for all projected
flags. Hence with one retained arm projection is compatible
exactly for arm \(3\), and no literal support retaining the source
and at least one arm works for both kinds of restriction.
All displayed obstructions have unit coefficients. They do not
contradict the enlarged presentation, whose individual sections
do not reflect mixed intersections.

The [exact replay](../../computations/check_multiphase_active_atlas.py)
checks the ordered pins, grade choices and source-copy lifts across
2,796 chart stages. The [independent literal-cut replay](../../computations/check_multiphase_literal_support.py) checks 288 mask and restriction cases across \(\mathbf F_2,\mathbf F_3,\mathbf F_5\). The three late \(Q\) lifts themselves illustrate
the limit of the proposal: their intersection has only the high
axes, while the actual old intersection also contains
\(x+L_0+L_1+L_2\) in local arm numbering.
