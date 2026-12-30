# CP397: integral ordered lifts do not specialize to the original real least sections

This is a fixed-label retest of Persistent's [common symbolic projector](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c6fa7a0517d277f24a66da1f0bfafd25637ec324/mailbox/replies/AP-007-34x8i-common.md), [ordered descent](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c6fa7a0517d277f24a66da1f0bfafd25637ec324/mailbox/replies/AP-007-34x8i-order.md), and [overlap comparison](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c6fa7a0517d277f24a66da1f0bfafd25637ec324/mailbox/replies/AP-007-34x8i-refinements.md). The common symbolic map, the per-prime ordered projection, and evaluation at the physical real weights are distinct operations. This is measured in old raw coordinates and old held-out readings, not merely in norms.

Use [the exact strict hold source](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9ca2a19cdbb0445dc21a86597f9cb0ccf51718f0/research/intrinsic-comparison/cp397-common-holds-for-complementary-observers.md#L94-L119) and [its row checker](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9ca2a19cdbb0445dc21a86597f9cb0ccf51718f0/computations/support/cp397-common-holds-for-complementary-observers.js#L61-L90). Order the 24 original independent source tags lexicographically **first**, then the original tied, killed and free addresses. Duplicated tied rows retain their original copies, killed rows remain zero, and free coordinates are zero in these lifts. The norm on the tag coefficients has the original raw multiplicities \(4,4,4,3\) per site. This is not a new all-one norm after aggregation.

## One raw coordinate detects the difference

For the joint output \(X\) and the original five holds \(H\), choose the complementary row-map basis by scanning the physical coordinate columns in reverse order, keeping a column when rank increases over the residue field. At both 2 and 7 the nine unit columns, in increasing order, are
\[
 0123,\ 0321,\ 1023,\ 1320,\ 2013,\ 2310,\ 3012,\ 3102,\ 3210 .
\]
Their determinant has absolute value \(2295=3^3\cdot5\cdot17\). Thus the genuine ordered section of \(X=e_0,H=0\) is
\[
   \mathrm{src0321}-17\,\mathrm{src3102}+17\,\mathrm{src3210}
\]
with its original tied copies, and its squared physical norm is \(1738\). The real least value on that same fibre has squared norm \(1811/1690\): the pinned/equal-means contribution is \(4/5\), and the last contrast supplies \(153^2/86190\). Its original raw source tag \(0231\) is \(1/5+(153\cdot204)/(4\cdot86190)=491/1690\). The ordered value of that tag is zero. At 2 the real value has a denominator obstruction; at 7 both values are integral but their residues are **0 and 5**. Thus even where both lifts reduce, a transition that keeps this actual original raw mark cannot identify them.

## Held-out complementary reading

Now fix the same strict holds and only \(A=(Y_{12},Y_{23})=(1,0)\), leaving \(C=(Y_{01},Y_{30})\) as the literal held-out reader. The ordered complementary basis is \(0123,1023,2013,2310,3012,3102,3210\), determinant of absolute value 2295 at both primes. The actual ordered and least-real aggregates are respectively
\[
  (0,1,83,-166)/85,\qquad
  (-153,14860,1883,-3766)/31603 .
\]
Both derive from the same raw source and are integral at 2 and 7. The untouched two reads have residues
\[
 \begin{array}{c|cc}
     &\text{ordered}&\text{old real least}\\
 \bmod2 &(1,0)&(0,1)\\
 \bmod7 &(1,2)&(3,3).
 \end{array}
\]
These are not two sections of the same **joint** record \((A,C)\). The unipotent comparison for sections of one actual joint output map is valid; it cannot synchronize these separate-\(A\) sections while preserving the original complementary reads.

Even one fixed coordinate priority need not choose one integral map at both primes. For the hold-only \(H\) the corresponding complements are \(0123,2013,2310,3012\) plus \(3102\) at 2 (determinant of absolute value 135) and plus \(3210\) at 7 (absolute value 108). Thus the ordered kernel projection sends the literal \(\mathrm{src3210}\) input to zero at 7, while it preserves its chosen kernel-pivot coordinate at 2. This does not obstruct the single symbolic Gauss rational map or the stability of either fixed local choice under ramification.

## Symbolic caution checked separately

The denominator's minimum Gauss order survives tying pairwise distinct characters by the unique greedy extremal basis of the reduction matroid. This does **not** make its coefficient extraction a specialization of the literal ordered projector after tying. For \(A\) with columns \((1,0),(\pi,0),(0,1),(0,1)\) and characters with exponents \(0,1,2,3\), the complement of the lex kernel pivots is \(I=\{1,4\}\). The higher-order minor \(\{2,3\}\) shares its exponent. The selected denominator coefficient changes from \(1\) to \(1+\pi^2\), and the projected \(e_2\) coefficient ratio becomes \((-\pi,1,0,0)/(1+\pi^2)\), not the ordered \((-\pi,1,0,0)\). Extract before tying, or require uniqueness among all terms at the selected exponent. This does not affect the Gauss valuation or the true independent-coordinate projector.

Two independent source reviews used the exact 24 original independent tag coefficients with their 168 physical address expansion; root independently checked the nine-column modular pivots and rational contrast calculation. This is a fixed native obstruction to simultaneously identifying the different lift operations, not a claim against the physical metric, the already valid whole-joint comparison, or a more elaborate common chart.

For verification, the independent modular rank scan gives the identical nine-column list at p=2 and p=7. Exact rational solve on those columns returns `(0321,1),(3102,−17),(3210,17)` on e0, and the direct contrast expressions `(1/5)+(153·204)/(4·86190)` and `(4/5)+153²/86190` give `491/1690` and `1811/1690`. The literal output matrix gives the displayed held-out C residues directly from the two aggregates. No new Lean run or exhaustive cap sweep is claimed.
