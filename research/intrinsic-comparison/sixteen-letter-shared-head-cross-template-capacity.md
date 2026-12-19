# Capacity of the other templates in the two critical comb squares

Consider the two reciprocal pairs with common head \(1\), companions \(2,4\), and partners \(3,5\). Keep the [eight original calibrated templates](sixteen-letter-balanced-product.md) and their unchanged literal marks. We calculate which other templates can contribute to the two specified entries of each commutator in the [comb sign obstruction](sixteen-letter-shared-head-comb-obstruction.md). This restricts a repair confined to just one square that preserves the projected comb comparisons. It is not an obstruction to a comparison on the whole carrier.

## Which parts of the marked maps can contribute

Write a new retraction as \(q_i=e_i+N_i\), relative to the original natural projections. The correction raises its own head bit and never lowers any other literal head bit, since those heads lie in its carried hyperplane. The two selected source coordinates are in primal normal \(7\), word \(000\). The target is coordinate \(6\) in normal \(4\), word \(1\mathbin{\lor}2\), for the first square; for the second it is coordinate \(7\) in normal \(2\), word \(1\mathbin{\lor}4\). The full carried comb equations allow no direct correction between these geometries. A two-step path contributing to either selected output must go through the word consisting of its first head alone.

This specifies the entries needed in a product; it does **not** make a word projection of a marked map itself preserve every carried mark. An oblique carried cut can have cancellations across word pairs. The replays therefore first solve all marked equations in the entire strict support. Only then do they project the resulting kernels onto the entries that enter the critical product.

## Exact census on the original blocks

The [graph replay](sixteen-letter-shared-head-cross-template-capacity-graph.js) reconstructs the primitive graph marks and natural joint head bases. It tests the 840 distinct decorated degree-one charts and 1,680 degree-two charts, each in both actual signs. No degree-one chart can contribute. Exactly eight degree-two charts contribute to each square, all in the annihilator-dual sign. Each available output functional has span one on the relevant intermediate word space, although the available incoming span can be larger.

| Square | First head | Representative dual degree-two charts |
|---|---:|---|
| \((1,2)\) | 1 | \([4,15,9,7]\), \([4,15,13,7]\), \([7,13,8,6]\), \([7,13,14,6]\) |
| \((1,2)\) | 2 | \([13,6,8,7]\), \([13,6,14,7]\), \([13,7,8,6]\), \([13,7,14,6]\) |
| \((1,4)\) | 1 | \([4,9,15,7]\), \([4,13,15,7]\), \([7,8,13,6]\), \([7,13,14,5]\) |
| \((1,4)\) | 4 | \([13,4,10,11]\), \([13,4,11,10]\), \([13,14,6,7]\), \([13,14,7,6]\) |

The [tensor and exterior replay](sixteen-letter-shared-head-cross-template-capacity-tensor-exterior.js) finds exactly two additional possibilities per square, both with rank-one output functional. They are original primal tied tensor-square normal classes \(5\) and \(6\) for the first square and \(3\) and \(6\) for the second. Normal \(6\) belongs to both lists, but a joint allocation must use its single original budget. There is no contributing degree-three exterior path in either sign. The [coordinate replay](sixteen-letter-shared-head-cross-template-capacity-coordinates.js) checks every original coordinate support in both signs and finds no path. A true dual comb cannot contribute, since all marked dual-to-primal comb corrections vanish. The two remaining primal comb intermediates in each square are already in its internal equations.

For each listed chart the output factors through a fixed one-dimensional quotient of its intermediate word space. A chart type with \(r\) repeated copies therefore contributes at most \(r\) output dimensions even when the allowed coefficients mix copies. The bound applies to the joint output space of the two equations at the selected coordinate, not separately to the two source coordinates.

## A restriction on compensating in one square

The original per-sign copy multiplicities, with denominator \(u=145996992\), are
\[
  \lambda_C=37726/u,\qquad
  \lambda_{\mathrm{OR}}=7808/u,\qquad
  \gamma=2756/u
\]
for a comb geometry, a tied tensor-square geometry, and a degree-two decorated chart, respectively. They are the calibrated rank weights divided by both signs, the template rank, and its number of charts. Thus the joint external output space \(E_j\) in each critical square has capacity at most
\[
 8\gamma+2\lambda_{\mathrm{OR}}=
   \frac{18832}{18863}\lambda_C<\lambda_C .
\]

If every projected comb partner restriction is a unit, the mandatory comb deficiency blocks force the indicated coefficients \(A_1,B_1,V_1\) and their companion versions to be invertible. This conclusion also holds with the full lower three-dimensional native spaces: the extra modes vanish in the two named two-step coefficients, and the lower deficiency is block triangular with the required pivots. If the external output vanishes entirely in one square, its equations force \(A_2=-A_1\) or \(A_2=A_1\), according to the square. In the other square the opposite signed form then has full rank \(\lambda_C\), since it equals \(\pm2A_1\) over \(\mathbf Q\). Quotienting its equations by the joint external output forces that space to have dimension at least \(\lambda_C\), contrary to the individual bound.

The two upper bounds together exceed \(\lambda_C\). The argument does not exclude using both squares, or using other templates to supply partner ranks missing after projection to the comb. It gives a restriction on one allocation strategy, not an actual mixed repair or a whole-carrier impossibility theorem.
