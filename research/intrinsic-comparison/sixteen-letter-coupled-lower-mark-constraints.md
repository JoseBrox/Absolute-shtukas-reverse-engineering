# Coupled carried-mark equations and a binary map into the lower summand

Consider the ordered frame and the actual primal groups $L=\{3,2,1\}$, $U=\{7,6,5,4\}$ of the [two-axis construction](sixteen-letter-two-complete-axes.md), and the [eight complementary geometries](sixteen-letter-fourth-axis-complement.md) giving the group $D$. Take the primal comb sum $L\oplus U$ and its full tensor square, with marks given by sums of the two one-factor cuts. Also take the primal $D$ and its tensor square, and the actual annihilator duals of these two packets. Retain the old three retractions $q_0,q_1,q_3$, including their induced tensor and dual maps. We test a retraction onto the literal $X_2$ for the physical partner $P=A_{a_2+a_0}$. These are very particular fixed maps and summands.

**Result.** Over $\mathbf Q$, no map from any of the other indicated summands can contribute to the pure lower $L$ output as a correction to the literal third retraction. This leaves at least six dimensions of cokernel there. Over $\mathbf F_2$ the corresponding no-map statement is false: an explicit carried map from $U$ fills all six missing pure lower dimensions. Its tensor square also supplies a nonzero binary map into the lower tensor output. We do not obtain an integral lift, a full binary repair, or a zero-map theorem for the other rational tensor outputs.

## Why the physical rows must be coupled

Subtract the literal retraction $p_2$ from a proposed $q_2$. The difference kills $X_2$, takes values in $X_2$, and, if both commute with the other three retained retractions, preserves every joint word for the other three axes. Thus it can be written as blocks $N_w$ from the negative axis-2 word to the positive axis-2 word with the same remaining signs. This decomposition of the **operator** does not imply a decomposition of every marked subspace.

For each actual generator $u$ of a carried source mark and each annihilator $\ell$ of its target mark the required equation is
\[
  \sum_w \ell|_{w\cup\{2\}}\,N_w\pi_w(u)=0 .
\]
It is not the vanishing of every summand separately. For instance the actual marks with coefficient masks $3,9,10,11$ fail preservation by some of the retained word projections, as witnessed by unit generator–annihilator evaluations. One may split a row by a retained idempotent that preserves this particular mark in both source and target. In particular this is valid for an axis omitted by that label. The replays impose the full equations with only these justified splittings.

## The exact lower-output calculation

The [coupled rational replay](../../computations/coupled-lower-marks/rational-target.js) tests the twelve exterior source types into pure $L$; tensor-factor exchange accounts for the opposite ordered tensors. Eleven systems have full column rank already modulo two. For $U$ pure to $L$ pure, the 56-variable system has rational rank 56 but binary rank 55. Consequently over $\mathbf Q$ the only possible input to the lower pure output is its own $P$ of dimension 6, whereas its literal $X_2$ has rank 12. This gives the stated cokernel lower bound six in the entire rational restriction.

The [explicit binary witness](../../computations/coupled-lower-marks/binary-witness.js) directly verifies the remaining map against every actual carried mark and each retained retraction. It has rank nine on the entire source, and on the true partner input in $U$ it gives a six-dimensional complement to the literal partner image from $L$. Thus it is not merely an extra binary solution that vanishes on the partner. Its tensor square preserves the actual sum-of-cuts marks, commutes with the retained tensor retractions, kills the positive third-axis cut in the source, and lands in the positive third-axis cut of the target. On the quotient of the pure lower $X_2$ by its old six-dimensional partner image, the tensor output includes a $6\times6$ independent product of dimensions, which the old lower tensor image misses. This comparison concerns the specific binary map; it gives no rational tensor lift.

The separate [preserved-mark obstruction](sixteen-letter-third-axis-preserved-mark.md) concerns a different, smaller menu. Its proof uses actual intersections and sums, not a split of a carried mark into words. The rational conclusion here does not extend to an arbitrary positively calibrated carrier or to replacement of the retained retractions.
