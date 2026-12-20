# Six original scalar types balance fourth-head ranks but fail a literal mark

**Result (F0.7a/F0.7b).** Keep the [completed max-11 boundary allocation](sixteen-letter-adjoint-compatible-full-boundary.md) and its frozen first/fourth projections. In the [fourth-head census](sixteen-letter-max11-complement-q4-sector-obstruction.md), the whole comparison lacks \(276\) net source-minus-target units in sector zero across four quarters. The previously unused sparse natural scalar pairs with positive masks \(\{3,x\}\), \(x\in\{5,7,8,10,11,15\}\), and their actual true complements, can balance those ranks. But **no balanced allocation using only these six pair types can carry all original marks and be an isomorphism**. The obstruction already occurs on \(A_5\cap\ker q_1\cap\ker q_4\), before computing the Schur expression.

## Inventory and compulsory label 5

On each proposed pair the sparse positive line lies in \(P=A_3\) but not \(X=A_2\), with \(q_1=q_4=0\). Its true complementary line lies in \(X\) but not \(P\), with \(q_1=q_4=1\). So it contributes \((1,0)\) to the source sector ranks and \((0,1)\) to the target sector ranks. The original signed scalar reserve per sparse mask is \(1396800b/28541\) in the published calibration, where \(b\) is the original degree-one coordinate unit. The old exceptional pair inventory for sparse masks containing 3 has other endpoint \(14,2,4,6,12\); the outer scalar stock also uses \(\{3,9\},\{1,3\},\{3,13\}\). The six named pairs do not overlap this inventory or the separately tagged graph/OR stock.

For example, 9 units of \(\{3,5\}\) and 12 of each of the other five types per quarter give \(69\) units per quarter, as needed, and stay below each mask's global reserve. This example only balances the two numbers. In any balanced allocation, if \(\nu_x\) denotes the total mass in units of \(b\), then
\[
  \sum_x\nu_x=276,\qquad
  \nu_5\ \ge\ 276-5\frac{1396800}{28541}
       =\frac{893316}{28541}>0 .
\]
This holds with fractional calibration; clearing denominators preserves strict positivity. For allocations in whole \(b\) units each mask supplies at most 48, so \(\nu_5\ge36\), attained in the displayed numerical balance.

## The old simultaneous cut is zero

For the uncut **ambient** space of each old block, build the horizontal constraint matrix \([q_1\mid q_4\mid\operatorname{ann}(A_5)^{\mathsf T}]\), using row action and the literal raw basis. Its kernel is precisely \(A_5\cap\ker q_1\cap\ker q_4\). Exact integer elimination has a unit pivot for every ambient row, with the following census at the pinned [boundary construction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/16f4f432afaca3a84fb0d10848fb2c8fb291c213):

| Raw old types | Number of types | Unit pivots per ambient block |
| --- | ---: | ---: |
| Solved exceptional \(E_0,E_1\), both signs | 4 | 44 |
| Solved clean \(A,J\) and outgoing \(K\), both signs | 6 | 96 |
| Tied OR normals 3 and 12, both signs | 4 | 64 |
| Existing underlying sparse/dense scalar lines | 18 | 1 |

The physical transports preserve the literal labels and intertwine both frozen maps. Thus the vanishing holds on the whole old stock, and at every residue depth. The accompanying rank check intersects the marks with the two kernels directly and gives the same zero source and target cuts on all 32 types. The unit-pivot statement is stronger than rational rank alone.

The added positive \(\{3,5\}\) lines are exactly the new source lines on the indicated cut, since they carry label 5 and have both companion eigenvalues zero. They lack label 2, so they contribute no target line there. No other new line contributes to either marked cut: the other positive lines lack label 5, and their complements have fourth eigenvalue one. A map commuting with \(q_1,q_4\) and carrying label 5 must therefore send the nonzero compulsory source cut to zero. Since a Schur unit together with the existing solved unit would make the full comparison an isomorphism, such a repair cannot be a marked Schur unit. The argument does **not** presume that the Schur expression itself carries label 5, and it does not exclude other unused original scalar or non-scalar stock.

[Original normal-1 tied-square stock](sixteen-letter-normal1-stock-fourth-sector-balance.md) avoids this particular scalar obstruction and balances the sector ranks, but is not a full Schur unit.
