# Coupled carried-mark equations and a binary map into the lower summand

Consider the ordered frame and the actual primal groups $L=\{3,2,1\}$, $U=\{7,6,5,4\}$ of the [two-axis construction](sixteen-letter-two-complete-axes.md), and the [eight complementary geometries](sixteen-letter-fourth-axis-complement.md) giving the group $D$. Take the primal comb sum $L\oplus U$ and its full tensor square, with marks given by sums of the two one-factor cuts. Also take the primal $D$ and its tensor square, and the actual annihilator duals of these two packets. Retain the old three retractions $q_0,q_1,q_3$, including their induced tensor and dual maps. We test a retraction onto the literal $X_2$ for the physical partner $P=A_{a_2+a_0}$. These are very particular fixed maps and summands.

**Result.** Over $\mathbf Q$, no map from any of the other indicated summands can contribute to the pure lower $L$ output as a correction to the literal third retraction. This leaves at least six dimensions of cokernel there. The complete coupled calculation below also excludes rational input to the lower tensor-square output from outside the lower group, giving a total rational corank of at least 186. Over $\mathbf F_2$ the corresponding no-map statement is false: an explicit carried map from $U$ fills all six missing pure lower dimensions. Its tensor square also supplies a nonzero binary map into the lower tensor output. We do not obtain an integral lift, a full binary repair, or a zero-map theorem for arbitrary other tensor outputs.

## Why the physical rows must be coupled

Subtract the literal retraction $p_2$ from a proposed $q_2$. The difference kills $X_2$, takes values in $X_2$, and, if both commute with the other three retained retractions, preserves every joint word for the other three axes. Thus it can be written as blocks $N_w$ from the negative axis-2 word to the positive axis-2 word with the same remaining signs. This decomposition of the **operator** does not imply a decomposition of every marked subspace.

For each actual generator $u$ of a carried source mark and each annihilator $\ell$ of its target mark the required equation is
\[
  \sum_w \ell|_{w\cup\{2\}}\,N_w\pi_w(u)=0 .
\]
It is not the vanishing of every summand separately. For instance the actual marks with coefficient masks $3,9,10,11$ fail preservation by some of the retained word projections, as witnessed by unit generator–annihilator evaluations. One may split a row by a retained idempotent that preserves this particular mark in both source and target. In particular this is valid for an axis omitted by that label. The replays impose the full equations with only these justified splittings.

## The exact lower-output calculation

The [coupled rational replay](../../computations/coupled-lower-marks/rational-target.js) tests the twelve exterior source types into pure $L$; tensor-factor exchange accounts for the opposite ordered tensors. Eleven systems have full column rank already modulo two. For $U$ pure to $L$ pure, the 56-variable system has rational rank 56 but binary rank 55. The [internal tensor-to-pure replay](../../computations/coupled-lower-marks/internal-tensor-to-pure.js) separately tests $L\otimes L$ as a source into the pure $L$ output. Its 271 actual coupled rows have full column rank on 160 variables modulo two, and therefore also over $\mathbf Q$. Consequently over $\mathbf Q$ the only possible input to the lower pure output is its own $P$ of dimension 6, whereas its literal $X_2$ has rank 12. This gives the stated cokernel lower bound six in the entire rational restriction.

The [explicit binary witness](../../computations/coupled-lower-marks/binary-witness.js) directly verifies the remaining map against every actual carried mark and each retained retraction. It has rank nine on the entire source, and on the true partner input in $U$ it gives a six-dimensional complement to the literal partner image from $L$. Thus it is not merely an extra binary solution that vanishes on the partner. Its tensor square preserves the actual sum-of-cuts marks, commutes with the retained tensor retractions, kills the positive third-axis cut in the source, and lands in the positive third-axis cut of the target. On the quotient of the pure lower $X_2$ by its old six-dimensional partner image, the tensor output includes a $6\times6$ independent product of dimensions, which the old lower tensor image misses. This comparison concerns the specific binary map; it gives no rational tensor lift.

The separate [preserved-mark obstruction](sixteen-letter-third-axis-preserved-mark.md) concerns a different, smaller menu. Its proof uses actual intersections and sums, not a split of a carried mark into words. The rational conclusion here does not extend to an arbitrary positively calibrated carrier or to replacement of the retained retractions.


## The lower tensor square over the rationals

The same shared-row calculation applies to the actual tensor square of $L$, without assuming that composite marks split by signed words. Eliminate a single-word term individually only if the input is an actual marked intersection with that word, or the output test is an actual annihilator supported in that word. The retained projections for axes omitted by a label can split that label's remaining equations. For the other projections, keep one coupled row per actual generator and annihilator.

| External source into the lower tensor square | Witness prime | Variable count at the final full-rank stage |
|---|---:|---:|
| Upper primal comb | 3 | 1,274 |
| Upper tensor square | 3 | 19,938 |
| Lower–upper tensor | 3 | 8,906 |
| Dual old lower primal / dual old upper primal | 2 | 20 / 0 |
| Dual old lower / upper / lower–upper tensors | 2 | 1,896 / 896 / 2,152 |
| Complementary fourth-axis group: primal / tensor square | 2 | 1,206 / 20,926 |
| Dual complementary group: primal / tensor square | 2 | 100 / 43,768 |

The complementary group here is $D$ (the eight omitted geometry signatures), not a new graph type. Tensor exchange gives the remaining ordered cross orientations. All counts in the last column are ranks as well as widths. In particular the last system starts with 162,096 coordinates and reduces to 43,768 by licensed local equations. Its remaining coupled ranks after the four composite labels are 32,837, 40,606, 42,800 and 43,768. The upper-tensor and lower–upper-tensor systems need the ternary tests: their nonzero binary kernels are not evidence of rational maps. Integral equations with full rank at the displayed prime have zero rational kernel.

The lower output (pure $L$ and its tensor square together) has dimension 444. Its only rational input comes from that same lower group's literal partner source, of dimension 258. Thus the rational cokernel of any admissible restriction on this fixed menu has dimension at least $444-258=186$. No actual literal or signed cut precondition is used to infer this arithmetic-channel statement. It does not give a characteristic-two bound: the two explicit binary maps described above invalidate that no-channel argument. Nor do the mixed witness primes imply uniform vanishing in all odd characteristics.

Portable separate replays: [eight binary channels](../../computations/coupled-lower-marks/eight-binary-tensor-channels.js), [the dual complementary tensor](../../computations/coupled-lower-marks/donor-dual-tensor-channel.js), [the upper tensor](../../computations/coupled-lower-marks/upper-tensor-ternary.js), and [the upper primal and both ordered cross tensors](../../computations/coupled-lower-marks/upper-pure-and-cross-ternary.js). These use the actual coupled mark equations; an independent elimination and a separate binary counteraudit checked the distinction.
