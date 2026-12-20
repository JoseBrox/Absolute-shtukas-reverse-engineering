# Twelve primitive returns after opening one charged K line

**Result (outstanding, scoped).** The [frozen normal-1/normal-3 family](sixteen-letter-max11-or3-or1-full-defect.md) has exactly ten primitive return directions, even with all six charged normal-3 pairs. On the first quarter, keep those arrows and open one charged K line. A new strict K-to-normal-3 arrow and its true negative transpose give an exact twelve-unit Smith profile on the old 297 directions plus that one line. This does not bound the full K defect or the full sixteen-letter comparison.

Use the first charged K coset with representative \((1,7,8,2)\) in the published allocation, and the second charged normal-3 copy (raw receiver slot 5, distinct from slot 4 used by the earlier direct arrow). Neither adds stock. In the zero-based raw coordinates put
\[
 \alpha=e_{67}^*-e_{75}^*,\qquad
 b=-e_9-e_{10}+e_{11}-e_{17}-e_{18}+e_{19}+e_{25}+e_{26}-e_{27}.
\]
Define \(D:K^+\to\mathrm{OR3}^-\) by \(D(x)=\alpha(x)b\) and install \(-D^\mathsf T:\mathrm{OR3}^+\to K^-\). These have entries in \(\{0,\pm1\}\). The [exact replay](sixteen-letter-max11-k-or3-twelve-unit-returns.js) checks strictness at the second head, both unchanged companion heads, and all 12,288 pairings for the required literal carries across the two arrows.

The unit pair uses \(x=e_{67}\) in the K natural kernel and \(w=e_{19}\) in the normal-3 natural kernel. Both are legitimate opposite-cokernel reads and annihilate the opposite literal \(W\) cut. The normal-3 read need not annihilate \(U\); the claim is about the natural defect, not simultaneous \(U,W\) returns. The new pair evaluates to \(+1,-1\). The live old mediated input from slot 5 factors through \(e_{28}^*-e_{12}^*-e_{20}^*\), which kills \(w\). The previous direct arrow uses slot 4, so it also contributes nothing on \(w\). Thus the old ten-direction block is unchanged, and the cross columns against \(x,w\) have form \(E=(c,0)\), with no restriction needed on \(c\).

Write \(F\) for the frozen unimodular alternating ten-block. Integral elimination splits off \(F\) and replaces the new block \(J\) by \(J+E^\mathsf T F^{-1}E\). Since \(F^{-1}\) is alternating and the second column of \(E\) is zero, this correction vanishes. The resulting block \(J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\) is a unit plane over \(\mathbf Z\), hence survives at every prime and depth.

For the upper bound, restrict to the original 297-dimensional natural defect plus \(\mathbf Z x\). The new arrow vanishes on the old submodule, where the full profile was ten units and 287 zeros. One new row and column can raise rational rank by at most two. The primitive twelve-block just exhibited attains that bound, so the exact Smith profile is twelve ones and 286 zeros on this specified submodule. No claim follows about adding the other K lines or all complementary directions.

Run `node research/intrinsic-comparison/sixteen-letter-max11-k-or3-twelve-unit-returns.js research/intrinsic-comparison` from the repository root. The checker also replays the prior 58,772 raw carries, 12,416 old direct carries, and the 105 reduced generators for the frozen rank-ten upper bound.
