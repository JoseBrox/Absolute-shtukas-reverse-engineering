# Primal tied-square receivers cannot detect the fixed W blind lattice while U is absent

**Result (F0.7a/F0.7b).** Keep the [entry-bound-nine solved diagonal and degree-two completion of \(U\)](sixteen-letter-integral-relative-U-with-degree-two-donors.md), with the original first and fourth projections. The [fixed \(W\) calculation](sixteen-letter-fixed-W-scalar-obstruction.md) leaves a saturated 12-dimensional kernel invisible to the eligible natural scalar receivers. No original **primal** tied tensor-square receiver with both its relative \(U\) source and target zero detects any of these 12 directions, even with unlimited copies. This concerns the full old \(W\) kernel under the stated allocation, not the outgoing \(U\) quotient and not the different max-11 diagonal.

## Exact carried maps, not just ranks of receiver spaces

Use the original cuts \(U=A_1\cap A_5\cap A_{13}\), \(W=A_4\cap A_9\cap A_{12}\), and \(I=U\cap W\). Rebuild all 15 physical normal types from the old primal combs. Of those with both \(U\) sides zero, only normals \(1,9,13\) have a nonzero \(W\) target. Each is \(0\to2\) on \(W\) and \(0\to0\) on \(I\). The representative comb frames are \((8,1,2,4),(8,1,2,12),(8,1,10,12)\). In their raw targets the pairs of coordinate selectors \((3,24),(7,56),(5,40)\), respectively (zero-based), are integral coordinates on the two-dimensional \(W\) target: the corresponding basis minors are units. The transport to every same-normal physical chart is the existing integral comb conjugacy, preserving the original labels and frozen operators.

For each of the eight old solved signed source types in published order, compute the **coupled** space of maps to each representative. Require the map to kill the natural second-head image on input, have image in the natural second-head target, intertwine both first and fourth heads, and carry the seven original marked rows. The simultaneous idempotents split the raw source and target integrally; the ranks from their projector traces agree with the enumerated mode bases. Imposing all carry equations then gives the full rational space of allowed maps. The resulting dimensions are
\[
\begin{array}{c|rrrrrrrr}
1&40&16&40&16&282&0&0&0\\
9&45&16&45&16&264&0&32&0\\
13&319&92&319&92&972&0&256&0 .
\end{array}
\]
On each actual solved source slot, evaluate both output selectors for every allowed basis mode on the exact \(W\)-blind generators, lifted through the original inverse coordinates. All evaluations vanish. The replay performs 119,376 integer evaluations and checks the projector ranks, receiver census and unit coordinate selectors. Vanishing on a rational basis of the full allowed space implies it for every integral map.

The non-solved inputs cannot recover these directions: the old scalar \(W\) inputs lie in \(I\) and map to zero since the target \(U\) vanishes; the degree-two and OR12 additions have no relative \(W\) input; and the blind generators have zero coefficient on the six OR3 \(v\)-inputs. The physical receiver stock of the three named normals is disjoint from the installed normal-3/12 stock. Additional copies cannot recover a direction that vanishes for every allowed block. True-dual receivers, nonzero-\(U\) receivers, changed companions or changed diagonal are outside the claim.

## Deterministic replay

Run `node sixteen-letter-fixed-W-primal-OR-obstruction.js .` (Node 18 or later) from this directory. The script tests the Git blob IDs of all inputs before rebuilding the pinned constructions. Use the named files at [d71e5ad5](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/d71e5ad5236d6da8576579a8b846858c11c848cc), except for the relative-\(U\) graph engine pinned at [1f9bd143](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/1f9bd143eea1573de5f421f2506e09b386d5c079). The expected output has `fixedWBlind:12`, `tested:119376` and `allZero:true`.

The [independent true-dual test](sixteen-letter-fixed-W-dual-OR-obstruction.md) also excludes the individually U-balanced natural true-dual receivers, with a different receiver census.
