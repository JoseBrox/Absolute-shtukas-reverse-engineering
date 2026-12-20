# Natural degree-one graph charts do not evade the fixed W obstruction

**Result (F0.7a).** In the [fixed-core scalar tradeoff](sixteen-letter-fixed-W-scalar-I-tradeoff.md), allow unused original degree-one graph charts in either sign, keeping their literal natural chartwise companion retractions. Arbitrary strict carried arrows may couple new charts or return to the core, but the projected old \(W\)-map remains fixed. In this class the twelve named blind directions still factor, after subtracting literal identity axes, through the \(I\)-cokernel. When \(I\) is onto they give the same primitive graph copy of the old blind lattice in the \(W\)-kernel. This does not rule out changing or mixing companion gauges, nor gain on other \(W\) directions.

## Literal targets, not the whole natural image

The [six-mark computation](sixteen-letter-fixed-W-degree-two-graph-obstruction.md) places the old lifted solved-source components of the blind lattice in \(B_6=\{1,4,8,9,12,13\}\). The old scalar inputs belong to \(I\), and the OR3 tail vanishes. A primal degree-one receiver cannot read the solved components: it has at most one full mark, and its distinct active marks are distinct root lines. Thus its seven distinct labels \(B_6\cup\{2\}\) cut to zero. Scalar contributions from \(I\) must land in the \(I\)-target by literal carrying.

For a true-dual degree-one receiver define
\[
 Y=X_2\cap\bigcap_{l\in B_6}A_l,\qquad E_T=P_3\cap X_2\cap W,\qquad J_T=X_2\cap I.
\]
The exact result is that every allowed old-source output on the blind lattice belongs to \(E_T+J_T\). Here \(E_T\), not the generally larger natural image \(q_2(P_3\cap W)\), is a literal identity subspace. This difference is essential: the unused true-dual frame \((7,1,3,9)\) has an outside-\(I\) primitive natural \(W\)-output even though \(E_T=J_T=0\). The replay checks that this output coordinate receives zero, without declaring it an identity axis.

## Exhaustive exact certificate and consequence

The [pinned replay](sixteen-letter-fixed-W-degree-one-graph-obstruction.js) traverses the 20,160 physical frames, excluding the 288 already booked at the fixed allocation in each sign. Of 1,056 unused dual frames with \(Y\) not already in \(I\), 576 require the explicit Hom test after accounting for \(E_T+J_T\). For each source type and target it uses the four simultaneous companion eigenspaces of the two frozen natural projections, with the strict second-head condition. The mode counts equal the ranks of the corresponding commuting projectors (checked by their traces). Thus the tensor modes span the full rational space of strict intertwiners before marks. It imposes each actual carried mark pairing as an exact integer linear equation on these coupled modes. Fraction-free kernel elimination by independent variable components spans the rational solution space; integral vanishing follows because \(E_T+J_T\) is primitive by exact unit pivots. There are 4,608 such systems and 77,760 exact evaluations on the actual blind basis, all zero modulo this primitive sum. Run `node sixteen-letter-fixed-W-degree-one-graph-obstruction.js .` here.

Every allowed strict arrow kills elements of the literal \(X_2\) image, so each \(E_T\) vector is an unchanged identity output from its own source even in the presence of cross-chart and reverse arrows. Subtract these identity outputs. The fixed old projection leaves the remaining blind image in the \(I\)-target, so it factors through the \(I\)-cokernel as before. If \(I\) is onto, subtract actual integral \(I\)-preimages. Projection to the old \(W\)-source modulo its old \(I\)-source again recovers the primitive blind lattice. This argument is about that named source class, not the total rank after adding other \(W\) directions.

The [single-chart rigidity result](sixteen-letter-degree-one-local-companion-rigidity.md) shows that the literal image and all carries force these natural gauges locally. A different gauge preserving the data would need off-diagonal coupling.
