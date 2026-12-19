# Two literal natural companions cannot give the full graph partner comparison

There is a global obstruction on the **original calibrated carrier** if both \(q_2,q_4\) are kept equal to their original literal natural projections. Under that hypothesis, an arbitrary integral first-head retraction \(q_1\) which carries all original first-head marks and commutes with both companions cannot be an isomorphism on either \(P_3\to X_1\) or \(P_5\to X_1\). The contradiction occurs over \(\mathbb F_3\) on the literal carried mark with label \(14\).

Here “arbitrary” allows every original chart and sign to be coupled, and allows singular restrictions on any chosen direct summand. It does not allow changes to either of the two literal natural companions, changes to the chart marks or original weights, or replacement of the actual partner sublattices by projected ones. In particular it does not contradict the [fixed reciprocal comparison](sixteen-letter-fixed-reciprocal-comparison.md), whose maps are not required to leave both of these natural companions in place.

## The literal line which cannot be reached

Take the actual positive degree-one graph chart with pullback frame \([15,5,9,14]\), indexed by the four physical axes. Its original first-head sublattice \(X_1\) is the whole graph root lattice, since template label \(15\) is the full decoration. The carried sublattice \(A_{14}\) is the primitive edge line of template label \(2\). The actual \(P_3,P_5\) are the different active edge lines of template labels \(10,6\). Thus the local \(P_3\cap A_{14}\) and \(P_5\cap A_{14}\) are zero, while the local \(X_1\cap A_{14}\) contains the primitive line.

Let \(e_1\) be the original natural first-head projection and write \(N=q_1-e_1\). Since both retractions have image \(X_1\) and fix it, \(N\) kills the head-positive summand and lands in it. The original \(e_1\) commutes with the two natural companions, hence so does \(N\). Each chart block of \(N\) is therefore carried by the original first-head marks, maps the first-head negative summand to the positive one, and preserves both literal companion signs. These are necessary block equations for a global retraction, not any assumption that \(q_1\) preserves the original direct summands. In particular we impose the actual marked inclusions on the complete block space, not separate inclusions on chosen sign components.

The [exact replay](sixteen-letter-natural-companions-full-atlas-obstruction.js) works over \(\mathbb F_3\). It forms the actual intersections with \(A_{14}\) and tests the full spaces of allowable blocks into the indicated target. Here a source is counted as nonzero if either of its two intersections is nonzero; the fourth column counts nonzero allowed block spaces among those sources.

| Source type | Actual chart types and signs | Nonzero source intersection | Nonzero allowable block space | Nonzero restriction to either intersection |
| --- | ---: | ---: | ---: | ---: |
| Comb | 30 | 20 | 0 | 0 |
| Tied tensor square | 30 | 30 | 0 | 0 |
| Third exterior component | 30 | 30 | 0 | 0 |
| Coordinate components | 282 | 122 | 0 | 0 |
| Degree-one graph | 1,680 | 916 | 24 | 0 |
| Degree-two graph | 3,360 | 2,740 | 0 | 0 |

This tests \(5{,}412\) physical chart types and signs: all normal masks on the three comb components, all original signed coordinate masks, and both decorated graph families, normalized only by their actual template stabilizers. The regular pullbacks with their actual weights contain these chart types, and no origin for a block is removed when two types are normalized to the same representative. The local diagonal \(e_1\) contribution is zero on the target intersections as noted above; its off-diagonal blocks are zero. Hence the global image of \(q_1|_{P_3\cap A_{14}}\) or \(q_1|_{P_5\cap A_{14}}\) has zero component on the required target line.

## The two restricted dimensions are equal on the same carrier

For \(l=3,5\), the physical shear \(x\mapsto x+x_1(l\mathbin{\oplus}1)\) exchanges labels \(1,l\) and fixes label \(14\). Right reindexing by this shear permutes the same original regular pullbacks within each template and actual sign. Since the regular pullbacks have their original uniform multiplicity within those entries, it follows at the original calibration that
\[
  \dim_{\mathbb F_3}(P_l\cap A_{14})
  =\dim_{\mathbb F_3}(X_1\cap A_{14}).
\]
The independently enumerated weighted normalized rank of each of these intersections is \(1/4\) of the original carrier rank. These are the intersections computed directly over the field; no assumption that arbitrary integral intersections commute with base change is needed.

An integral partner isomorphism between the primitive literal sublattices would reduce to a field isomorphism. It is injective on the source intersection and maps it into the target intersection by the carried mark. Equality of dimensions makes this restricted map onto, contradicting the missing line. The proof uses a coordinate of the **global** restricted map, so additional indirect routes or singular donor blocks in a decomposition of \(q_1\) cannot repair it while both companions stay natural.

This theorem isolates why the almost complete [degree-one](sixteen-letter-degree-one-graph-natural-companions.md) and [degree-two](sixteen-letter-degree-two-graph-natural-companions.md) comparisons cannot simply be completed by coupling more original charts with both companions unchanged. It leaves comparisons that change a companion open. For example, [changed fourth-head diagonal maps on two tied-square charts](sixteen-letter-integral-half-shears-on-high-tied-square.md) allow two original first-head partner isomorphisms there without claiming a whole-carrier comparison. On an [isolated exceptional quartet](sixteen-letter-exceptional-graph-quartet-forced-companions.md), however, the marks themselves already force both companions; changing one requires working outside that quartet. It is not a no-go for the full sixteen-letter comparison. In particular, an [exact integral coupling of the exceptional degree-one graph to original coordinate masks](sixteen-letter-exceptional-graph-coordinate-released-companion.md) gives a reordered comparison with the fourth companion changed, without proving its own partner restriction. A [rank-stability bound](sixteen-letter-natural-companions-rank-stability.md) also rules out changing the companions by sublinear-rank corrections while keeping exact commutation and the other literal requirements.

The proof and original chart enumeration are due to the exact diagram worker. The [independent replay](sixteen-letter-natural-companions-full-atlas-obstruction-independent.py) reconstructs all physical chart types, literal natural matrices, actual intersections and normalized rank weights without relying on the first implementation's block coordinates. It independently verifies the same obstruction.
