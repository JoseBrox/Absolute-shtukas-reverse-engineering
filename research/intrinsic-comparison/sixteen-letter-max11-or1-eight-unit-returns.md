# Exact Smith profile of the frozen normal-1 Schur return

**Result (F0.7a).** The [fixed rank-six return](sixteen-letter-max11-or1-six-unit-returns.md) extends to rank eight without changing any arrow or adding stock. On the full 99-dimensional natural defect for the three charged normal-1 pairs in one quarter, the **fixed S-mediated** return has exactly eight unit Smith factors and 91 zeros. This is a sharp profile for the specified frozen arrows, not a whole Schur comparison or an upper bound after changing the maps.

Write \(r=e_{13}+e_{37}+e_{43}-e_{11}-e_{35}-e_{45}\) and \(s=e_5+e_{29}-e_1-e_4-e_{25}-e_{28}\). Take the earlier row \(v_1\) in the second rather than the third negative pair as the seventh axis. The eighth is
\[
 -172s^{(1)}+171r^{(2)}+9r^{(3)}-329s^{(3)}.
\]
The superscripts refer to the three actual pairs. The rows lie in the relevant natural kernels and annihilate the positive natural images and \(W\)-targets as reads. After clearing the earlier six axes, the seventh read on the four unscaled terms \(s^{(1)},r^{(2)},r^{(3)},s^{(3)}\) is, respectively,
\[
 78183194,\quad -2539585293,\quad 1685066376,\quad -1314744672.
\]
Their stated linear combination is exactly 1. In the actual alternating return matrix the six-by-two cross block has columns \((0,34,0,10,0,9517)\) and \((103,-4305,-708,-2030,219,1474737)\). Clearing with the inverse of the frozen six-by-six block leaves the last two axes with the standard determinant-one alternating block. The eight-axis determinant is 1.

## Why this is the full fixed return

On one negative pair the natural kernel is the annihilator of the sum of the positive source and the kernel of its second-head projection. In the ambient paired bases, the positive second image and that projection kernel split integrally. The natural image in the second image has the previously checked 15 unit factors. Hence this negative kernel is the full integral dual of the 33-dimensional positive natural cokernel. Take its complete integral kernel basis on each of the three pairs, making 99 rows in all. For every row solve the actual old comparison equation \(p_i A=y_i\), with \(y_i=u_i C\) from the signed opposite arrows, and read \(+\langle p_i,y_j\rangle=-\langle p_i B_j,u_j\rangle\).

Let \(F_8\) be the unit alternating eight-axis block, \(E\) the eight-by-99 cross block and \(G\) the full 99-by-99 return. The replay verifies the entrywise integral identity \(G+E^{\mathsf T}F_8^{-1}E=0\). Thus the full form has rank at most eight. Conversely the eight axes are integral combinations of the complete basis and have a unit pairing, so the form has eight unit factors. Together, this proves the exact profile integrally and on every residue base change. No asserted residual rank depends on floating point. The [exact replay](sixteen-letter-max11-or1-eight-unit-returns.js) checks all 107 old row solves, the earlier 58,772 carried products and the integral zero residual. Run `node sixteen-letter-max11-or1-eight-unit-returns.js .` here.

The [separate direct native opposite-sign test](sixteen-letter-normal1-native-opposite-sign-obstruction.md) has zero Hom already from the single carried label 13. It does not exclude other direct arrow families.

A [new direct cross-template arrow](sixteen-letter-max11-or3-or1-direct-unit-return.md) gives ten split directions after enlarging the arrow family. The frozen eight-factor profile above is unchanged.
