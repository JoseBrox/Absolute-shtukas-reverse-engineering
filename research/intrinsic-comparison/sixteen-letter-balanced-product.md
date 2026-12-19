# The balanced zero-cut products on the sixteen letters

**Result.** There is one finite free integral model on all fifteen nonzero binary linear observations of the sixteen physical letters. It realizes the complete balanced positive zero-cut diagram for every triangle with two independent spectators and for every pair of complementary triangles. In particular every independent four-form frame has the uniform sixteen-word zero-cut diagram. The two named discrete quotients also have the required product refinement on any fixed rational grid. This theorem concerns these balanced positive zero-cut lists and their discrete quotient refinements. It does not construct the full signed or unbalanced sixteen-letter comparison.

## Integral blocks

Use the binary labels $1,\ldots,15$ with XOR addition. The first three bits give $H=\{0,\ldots,7\}$. In a rank-eight lattice $W$ with basis $v,f_y$ ($0\ne y\in H^*$), the inside mark is $A_l=\langle f_y:y(l)=1\rangle$; the outside mark $(x,1)$ is the line of $q_x=v-\sum_{y(x)=1} f_y$. The [character-basis construction](sixteen-letter-character-basis.md) gives simultaneous primitive splittings of the selected lists. In every such split it is a direct sum of scalar coordinates and, for each mixed triangle in the list, one plane with three marked lines. Each of the latter planes carries only its own triangle.

We use two operations on these marks. In $W\otimes W$ set
\[
  B_l=A_l\otimes W+W\otimes A_l
\]
for **all** labels, including outside labels. Tensoring the primitive decompositions gives a scalar or one-plane calculation unless both tensor factors carry a plane. If they belong to different triangles, the two sets of lines act on different tensor factors. If both carry the same triangle, normalize the three lines to $x,y,x+y$. The three new hyperplanes have annihilators the three squares of the dual lines. Those squares extend to a unit basis: $x\otimes x,y\otimes y,(x+y)\otimes(x+y),x\otimes y$ has determinant a unit, and the same holds in the dual. Thus the hyperplane triple splits into three distinct double-occupancy scalar patterns and one full scalar. This also proves primitivity in the repeated-triangle case.

In $\bigwedge^3 W$, the mark of $l$ is
\[
  \big(\bigwedge^{r_l} A_l\big)\wedge\bigwedge^{3-r_l}W,\qquad
  r_l=2\text{ inside }H,\quad r_l=1\text{ outside }H .
\]
Split the exterior algebra by degrees in the scalar and plane summands of the compatible list. In a scalar the degree contributes a fixed occupation. In a marked plane, degree zero contributes none, degree two contributes exactly one unit of occupation to each of its three lines, and degree one permits the original line cut. Thus each threshold gives zero, the full factor, or the original line on its own plane. One or two surviving lines split into basis directions; three retain the primitive plane. Separate triangles still act on separate factors. These arguments use actual integral decompositions and are valid over every residue field and at every finite depth.

For the other geometric blocks use the [five-vertex root lattice](sixteen-letter-plane-product.md) on points $0,1,2,4,8$, with the indicated homogeneous exterior degree. Its ten edge labels are the pairwise differences. On each compatible test list the graph dependencies are exactly the active graphic triangles, so the forest bases give the same integral product decompositions. Remaining inactive marks are zero or full as specified. Coordinate blocks have a single scalar sign record. A mask is read with bit $l-1$ for label $l$; in a root block it only controls inactive marks.

## Exact mixture

In each row, average over the actual binary-linear relabeling action and take equal mass of the block and its annihilator dual. The action permutes copies and carries the named subspaces and maps; dual averaging is a construction operation, not a physical relabeling of all signs. The weights below are normalized **rank** weights; repeat free blocks to realize them with a common denominator.

| Block before the two averages | Rank | Weight numerator |
| --- | ---: | ---: |
| Character basis $W$ | 8 | 754520 |
| Five-vertex exterior degree two; mask 28672 | 6 | 4630080 |
| Scalar; mask 32760 | 1 | 36120 |
| Scalar; all empty | 1 | 325551 |
| Tensor square of $W$, upper sum on all marks | 64 | 1249280 |
| Exterior degree three of $W$, thresholds (2,1) above | 56 | 920500 |
| Five-vertex exterior degree one; mask 16384 | 4 | 3995740 |
| Scalar; mask 32764 | 1 | 254625 |
| **Common denominator** | | **12166416** |

The [standalone exact replay](../../computations/check_sixteen_letter_balanced_product.js) reconstructs the scalar and plane outcomes in each of the 1,680 named triangle/spectator tests and the 280 unordered complementary pairs. It sums the rank weights with integer arithmetic. In order empty, singleton, double, full, plane, the aggregate single-triangle vector is
\[
  (1/6,\ 1/4,\ 1/4,\ 1/6,\ 1/6).
\]
The replay verifies the full $5\times3$ table for a triangle and the number of positive spectators, equal to this vector times $(1/4,1/2,1/4)$. It also verifies the $5\times5$ ordered complementary-triangle table is the outer product of the triangle vector with itself, using both orders of each pair. The sums are over explicit actual labels, not arbitrary synthetic cuts.

These compressed checks determine all the labelled entries. The stabilizer of the physical triangle permutes its three labels and interchanges the two independent spectators, and the stabilizer of complementary planes acts independently as $\mathrm{GL}_2(\mathbf F_2)$ on each. Thus the three singleton patterns and the three double patterns have equal weights within each of the stated cells, as do the two ordered spectator cells with exactly one positive bit. The triangular plane always uses the same labelled primitive three-line diagram. The primitive decompositions then realize the full labelled type tables, not just averages of individual ranks.

In a triangle the two named line cuts have each of their four sign patterns with weight $1/4$: the empty and full pair cells each get $1/6+1/12$, and each of the remaining pair cells gets two singleton/double scalar contributions of $1/12$ plus half of the plane rank $1/6$. Add the two independent spectators and the resulting four independent bits give all sixteen patterns with weight $1/16$. This checks the uniform zero-cut overlap on every four-form basis. One may identify a reference basis with its sixteen literal word cells; the model does not make every relabeling permute those same fixed sixteen lattice cells. If it did, all fifteen positive cuts would be coordinate in that one splitting and the triangle defect would vanish. The physical linear maps carry the named cuts, including oblique cuts in other descriptions. This also says nothing about the complete fine bit-score lists.

## Discrete refinements and boundary

Apply the [intrinsic five-step filtration](sixteen-letter-discrete-refinement.md) to each physical triangle, with one replica quantile parameter per triangle and independent parameters for two different triangles. The full primitive product multiplicities just verified are exactly the hypothesis of that refinement. Thus the discrete flag of each triangle is carried on the same integral diagram with both independent spectators, and both discrete flags of two complementary triangles have the prescribed joint law on every fixed rational grid. Rational subdivision of the replica intervals gives common padding on refinements.

This closes the stated balanced positive zero-cut product and discrete-grid tests. It does not identify the refined flags with sums of complete signed score lists or prove full signed or unbalanced transport. [Carried signed projections](sixteen-letter-carried-signed-pairs.md) supply additional tests on chosen pairings and a fixed actual complementary partition, not a simultaneous signed atlas. The total arithmetic and real comparison also remains open. [Fixed positive maps](sixteen-letter-balanced-arithmetic.md) have uniform arithmetic and finite real bounds over the covered grids. Arbitrary mixed words on a product of marked planes do not: the same note constructs every positive integer as an index, already on this one fixed carrier. These are separate requirements of the original sixteen-letter route.
