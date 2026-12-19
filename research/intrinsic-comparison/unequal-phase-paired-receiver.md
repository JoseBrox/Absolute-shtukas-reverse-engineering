# Unequal phases for one long reference and one short pair

Work at three in the [CP399 shifted scalar-lift setting](triadic-coherent-scalar-lift.md):
\(T=O[U]/(U^7-6)\), \(O=\mathbb Z_3[\zeta_{15}]\),
\(B=O[w]\subset T\), \(w=U^3\), and \(A=O/3\).
The actual relative map sends \(V^7=6^3,\ V\mapsto U^3\)
and keeps the declared action on the ramified coefficient.
Use the [actual \(F\) projection at the start of CP388](generated-retiming-master.md):
the long total on **af** and the full short pair **be**
on the union **def** with **abd**. Observe the long reference and
the short total at independently chosen physical caps.

Let \(C=I_7/J_5,\ D=I_7/J_4,\ K=J_4/J_5\), with
\(F_N\) denoting the physical tail starting at exponent \(N\).
The paired source of absolute tags is
\[
 P=C\times_D C=\{(\ell,S):S-\ell\in K\}.
\]
It is actual: use a common long total \(L\in I_7\) and a short
total \(L+\Delta\), with its independent \(\Delta\in J_4\),
and fill the other pairs with their prescribed totals.
The relative tag is \(\ell-S\). Two short words at equal cap
supply their total there. We do not infer it from one visible
word. In the named two-read tests all caps are at most 29,
before \(J_5\) starts, so retaining the first short word adds
only its independent physical coordinate.

## The exact round trip uses the shared coarse read

For \(q_{r,s}\) observe \(\ell\) at \(r\) and \(S\) at \(s\):
\[
 H_{r,s}=\ker q_{r,s}=P\cap(F_rC\oplus F_sC).
\]
The remaining relative ambiguity at cap \(N\) is the
image of \(F_{\min(r,s)}K\) there. Every such difference
can be put on the less precise side with zero on the
other and realized on the old physical pair.

Take two incomparable requests \((r_1,s_1),(r_2,s_2)\),
with \(r_1\ge r_2,\ s_1\le s_2\), and write \(H_i\)
for their kernels. Their actual common quotient is
\(P/(H_1+H_2)\). Two representatives \(p_1,p_2\) give
compatible observations exactly when
\(p_1-p_2=h_1+h_2\) with \(h_i\in H_i\); then
\(p=p_1-h_1=p_2+h_2\) gives the promised round trip.
All choices of \(p\) differ by \(H_1\cap H_2\).

The map from the true common quotient to the
coordinatewise meet \(P/H_{r_2,s_1}\) has canonical kernel
\[
 H_{r_2,s_1}/(H_1+H_2)\simeq F_{m_0}D/F_{m_1}D,\qquad
 m_0=\max(r_2,s_1),\quad
 m_1=\min(\max(r_1,s_1),\max(r_2,s_2)).
\]
Indeed the common coarse class of \(H_{r_2,s_1}\)
ranges over \(F_{m_0}D\), by diagonal lifting in the
more restrictive tail. The coarse images of \(H_1,H_2\)
sum to \(F_{m_1}D\). The coarse-zero part of the meet
kernel is \((F_{r_2}K,0)+(0,F_{s_1}K)\), with
its summands already in \(H_2,H_1\). This proves the
formula without splitting \(C\to D\). Comparable
requests simply use the smaller observation.

## Two opposite hostile comparisons

The actual coarse exponents in the three comparisons are
\[
 \begin{array}{c|c}
 \text{carrier}&D\text{ exponents}\\\hline
 \text{embedded source and tags} &21,28,35\\
 \text{genuine saturated source and tags}&21,22,23\\
 \text{embedded source, saturated absolute reads}&21,28.
 \end{array}
\]
For the last row, the images \(C_H,K_H\) of embedded
\(C_B,K_B\) in \(C_T\) have exponents
\(21,24,27,28\) and \(24,27\), respectively.
The hybrid paired image is \(C_H\times_{C_H/K_H}C_H\):
lift one reference and then one old allowed difference.
It does not adjoin a new saturated short difference.

* **Late, caps \((29,28)\) and \((28,29)\).**
  In the embedded pair both requests see the same coarse
  position 28 on opposite reads. The representative
  takes both totals equal to \(3V^7\). The meet misses
  it, so the common quotient adds one \(A\)-lane.
  In genuine saturation, position 28 is relative.
  Taking \(L=U^{28},\ \Delta=-U^{28}\) and
  \(L=0,\ \Delta=U^{28}\) gives independent
  observations on the opposite high sides. There is
  no extra overlap. The hybrid still has one lane:
  it has not acquired those independent short edits.

* **Early, caps \((24,22)\) and \((22,24)\).**
  The old embedded image lacks positions 22 and 23.
  Genuine saturation adds both as coarse positions
  and therefore adds two overlap lanes. Either
  \(U^{22}\) or \(U^{23}\) can be taken as both
  totals in the saturated equalizer. The hybrid
  still gives the old zero overlap.

Thus the same saturation can enlarge the overlap or
remove it. The late effect first needs the opposite
cap 29, not CP399's common-cap-28 tensor seam.

## Exact fixed-linear extra reads

The conditional extra alphabet is the fiber size in
the displayed overlap formula. For a fixed linear
supplement let \(f\) be its map on the paired source.
The lower bounds here do not assume that \(f\)
factors through the common quotient.

In the late embedded comparison the conditional cost
is \(|A|\), but the least fixed \(B\)-linear image
has size \(|A|^2\). The common coarse record through
cap 29 is \(O/9\), with positions 21 and 28.
It attains the bound. For necessity, let \(q\)
be the diagonal at \(a=V^7\). The image of the
meet kernel already needs \(|A|\) values. If
\(f(cq)\) and \(f(c'q)\) coincide modulo that image,
subtract a kernel representative and multiply by 3.
Kernel contributions now vanish in the desired
common quotient, but \(3(c-c')q\) is its extra
position 28. Thus distinct coefficients modulo 3
give \(|A|\) additional cosets. This also applies
to the hybrid.

If an auxiliary on the old or hybrid **input** is
required to take values in a filtered ambient
\(T\)-module at physical cap 29, it is still only
\(B\)-linear on the input. Its least possible image
is larger. Write \(x=f(q)\) at phase 21.
Faithfulness on \(3q\) forces the full \(A\)-line
\(U^7x=2f(3q)\) to survive. Also \(U^8x\) is
clipped. Any nonzero kernel in \(T/U^8\) would
have a leading monic coefficient that a power of
\(U\) carries to a nonzero last coefficient.
This works for nilpotent coefficients in \(A\)
as well. The ambient cyclic span therefore has
eight \(A\)-lanes. Its \(B\)-span in the auxiliary
**image** already has the four actual positions
\(21,24,27,28\). Reading the embedded absolute
long value into \(C_T(29)=T/U^8\) attains this
image size \(|A|^4\). It does not factor through
the old coarse tag alone. Neither this cost nor
this requirement applies after genuinely
saturating the input, where the extra is zero.

In the early saturated comparison, the conditional
cost is \(|A|^2\), and the least fixed \(T\)-linear
cost is \(|A|^3\), attained by the full saturated
coarse tag. Take the diagonal \(q\) at \(U^{21}\).
Multiplication by \(U^2\) kills all meet-kernel
contributions at cap 24 but detects the last
missing coefficient at 23 for each nonzero head
discrepancy. Thus the known head costs one extra
lane, even for an auxiliary not factoring through
the tag.

## A translated phase window

For \(t=\lceil7\theta\rceil\), \(0<\theta\le1\),
take \((r,s)=(t+22,t+21)\) and its transpose.
The extra overlap is exactly the coarse position
\(t+21\). It occurs at tick 7 in the embedded and
hybrid cases and at ticks 1 and 2 in genuine
saturation. In base-\(|A|\) logarithms the
conditional averages are \(1/7\) and \(2/7\).
The corresponding standalone fixed \(B\)-linear
and saturated \(T\)-linear averages are \(2/7\)
and \(5/7\): the saturated active ticks need
respectively two and three lanes.

As in [CP386](ulam-fractional-primitive-graph.md),
translate all the selected lattices by 3 and both
physical caps by seven on each period. These are
relative phase profiles on declared lattices, not
an unwrapped periodicity of a fixed torsion
observer. The digit index, native \(3^h\)-quotient,
and inherited exponent cap are separate.

## Independent short, long and reference phases on one actual arrow

Use CP374's actual short arrow \(\texttt{0123}\to\texttt{0213}\).
Here \(X\) is the class of the full short \(cd\) total on the common
short pair, \(\ell\) is the left incident long \(be\) absolute tag,
and \(r\) is the right incident long \(af\) absolute reference.
Thus \(\delta=\ell-X\) is the left actual relative mark and
\(\eta=\ell-r\) is the actual long comparison on this short arrow.
A named reference read may be carried separately. The short read
\(X\) is of the full actual pair, or its separately supplied total;
a literal mask retaining only \(d\) does not give \(X\). On that
mask a hidden \(c\)-word change by any element of \(J_4\) keeps the
coarse class and can change the relative tag while the visible
word and both long references stay unchanged. These are old
arithmetic auxiliary rails, not a reconstruction from anonymous
physical values.

Write \(C=I_7/J_5,\ D=I_7/J_4,\ K=\ker(C\to D)\) in the actual
embedded triadic order, and \(C_{\ge N},D_{\ge N},K_{\ge N}\)
for their monic physical tails (so exponents strictly less than
\(N\) are read). In old \(G\) the triples are exactly the ones
with \(\pi X=\pi\ell=\pi r\); old \(F\) further gives \(\ell=r\).
The old constraints on first entries remain freely fillable.
Indeed for each old pair its required total in \(I_7\) can be
placed on one word, or fill the complementary word after choosing a
first entry, and the other long reference can be completed in
the prescribed coarse or absolute class. No same-ring lift or
phasewise division is used.

Observe \(X,\ell,r\) at caps \(S,L,R\), respectively.
The exact image in old \(G\) requires coarse equality only
on the pairwise overlaps. Choose a highest-cap coordinate
\(g=\max(S,L,R)\) and lift it to the old absolute module.
The differences from it on both smaller caps now lift in \(K\)
because \(K\to\ker(C_N\to D_N)\) is onto by the actual monic masks.
Thus the receiver is, in this choice of coordinates,
\(C_g\oplus K_h\oplus K_j\) for the descending three caps
\(g,h,j\). On \(F\) the two observers of the same absolute long
reference combine to \(H=\max(L,R)\), and the analogous
receiver is \(C_{\max(S,H)}\oplus K_{\min(S,H)}\).
Changing the chosen anchor only changes the difference coordinates
by the corresponding triangular shear.

The exact invisible difference in \(G\) before reading the two
relative outputs has the following form:
\[
 \Delta C_{\ge g}+
     (K_{\ge S}\oplus K_{\ge L}\oplus K_{\ge R})
       \quad\text{in }(X,\ell,r).
\]
Here \(\Delta C_{\ge g}\) means simultaneous identical changes.
An invisible change has common coarse class in \(D_{\ge g}\),
and it lifts to \(C_{\ge g}\). Subtract it in all three
components and the remaining changes lie in the three
independent tails of \(K\); all such changes are attained.
In particular, on each retained coefficient layer the missing
short component gives direction \((1,0)\) in \((\delta,\eta)\),
the missing long component gives \((1,1)\), and the missing
reference gives \((0,1)\), up to signs, deleting any coordinate
above its own output cap. This is a graded statement for
unscaled \(K\); it does not split a coefficient module
of exponent larger than three into independent additive
mod-three groups. For highest \(9K\) the two actual lanes at
38,41 are full independent \(A=O/3\) coefficient slots.
In \(F\) one has \(\eta=0\) and \(\delta\) is blind precisely
where a kept relative layer has \(e\ge\min(S,\max(L,R))\).

For example use the true highest layer at exponent 41 and
\(S=42,L=41,R=42\), reading both tags to 42.
Changing just the short arrow's left incident **long \(be\)**
total by \(9V^9\) keeps all three raw observations unchanged
and changes \(\delta,\eta\) together by its nonzero tip.
In \(F\) the fixed independently read long \(af\) reference
rules that change out. A different hostile choice is
\(S=29,L=28,R=30\) with short and left long reads zero and
\(r=3V^7\). The short coarse read at 29 is then incompatible
with the actual old reference (the degree-28 coarse coefficient).
In the natural saturated comparison that reference
coefficient is still absolute but now relative, so ambient
coarse equality incorrectly accepts the combination, even
allowing a same-reference long completion. This uses the
actual shifted source and does not infer a comparison by
ignoring the old reference label.

### Fixed \(B\)-linear cost on the two highest paired marks

For \(9K\), let \(W_0=A^{L_0}\) and \(W_1=A^{L_1}\)
be the live relative-output coordinates at 38 and 41,
with \(L_1\subseteq L_0\) for the two output caps.
Multiplication by \(w=U^3\) gives the projection
\(J:W_0\to W_1\) and kills the tip.
Let \(D_0,D_1\) be the two blind-direction submodules
described above. They are direct coefficient submodules
generated by a subset of the two axes and the diagonal;
\(J D_0\subseteq D_1\). All ranks here count free
\(A\)-lanes; these possible submodules and their coordinate
projections have unit pivots even though \(A\) is nonreduced.

The conditional paired read costs \(\lvert A\rvert^{d_0+d_1}\)
for \(d_i=\operatorname{rk}_A D_i\). A fixed
\(B\)-linear supplement, measured by its standalone image
size and combined with the named raw observations, has sharp
size
\[
             \lvert A\rvert^{d_0+2d_1-\operatorname{rk}_A(J D_0)}.
\]
For sufficiency choose a complement \(E_1\) to \(D_1\)
on the tip, then choose a complement to \(D_0\cap\ker J\)
in \(J^{-1}E_1\) on the head. These are genuine split
choices: \(J\) is coordinate projection and the possible
diagonal or axis constraints have unit pivots.
Kill these two complementary modules in the paired tag
receiver. The killed part is stable under \(w\) and meets
the blind directions trivially, so its quotient attains
the displayed size. For necessity the auxiliary must first
distinguish every blind tag. For additional head cosets,
choose independent directions complementary to \(J D_0\)
in \(D_1\). Their head representatives can be realized by
varying the actual totals in those components whose **tip**
raw inputs are missing. Multiplying each by \(w\) thus
lands in the actual raw kernel, with the selected tip
direction. If two such head combinations coincide in
auxiliary image modulo the image of the raw kernel, subtract
an actual raw-kernel representative and multiply by \(w\).
The resulting element is raw- and auxiliary-blind, but
its tip coefficient is nonzero modulo \(J D_0\); the blind
head shifts lie in \(J D_0\) and the blind tip is killed.
This contradicts recovery. This lower bound does not
require the candidate auxiliary to factor through the tag map.

In the diagonal-tip example \(S=42,L=41,R=42\) the
conditional cost is one \(A\)-lane, the fixed standalone
\(B\)-linear cost two, and the same-reference \(F\)
cost zero. This statement concerns fixed linear image size,
not arbitrary nonlinear tests or a claim that one must ask
for two independent hidden coefficients in a conditional
fiber.

[Exact controls](../../computations/check_unequal_phase_paired_receiver.py)
verify the finite overlap, both hostile phase directions,
and the independent-reference and minimal-read witnesses.
