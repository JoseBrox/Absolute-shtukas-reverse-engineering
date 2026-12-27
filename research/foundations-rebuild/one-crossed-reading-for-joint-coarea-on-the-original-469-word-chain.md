# One crossed reading for joint coarea on the original 469-word chain

**Absolute Shtukas · Original marked lattices.** Proof and replay by the Astra 6.2 Ultra cut-descent worker, independently verified by the real-polar worker.

Pre-adjoining two specified unit points gives an exact joint coarea effect on the original CHAIN45 word metric. Putting them together or on separate literal tags preserves the two named squared norms separately projected off every canonical prefix, every total raw prime cap length, and the original two prime probe families. Nevertheless, the ordered squared coarea factors differ by \(24/25\) and \(25/24\) at two successive steps. One squared mixed Gram entry, equivalently one norm of the sum of the two marks, recovers the missing part. The total coarea agrees.

## 1. The original arrays and the two tag placements

Use the [CHAIN45 compiler][chain] on its original 469-coordinate chart, not the separate 456-coordinate core. In zero-based global coordinates the exact compiler gives
\[
 v_0=2(e_{95}+e_{103}-e_{111}),\quad
 v_1=2(e_{102}+e_{103}-e_{104}),\quad
 v_2=e_{103},\quad v_3=e_{102},\quad v_4=e_{105},\quad v_{12}=e_{95}.
\]
All lie in the same original receiver-0 block; its local word indices are the global indices minus \(85\). The three points \(e_{95},e_{102},e_{105}\) are actual compiled unit columns, in the primitive part of the receiver frame. The replay verifies that each vanishes on the 16 original stable rows in that block and on all 14 original tester vectors. In particular no tester is chosen to fit a coarea calculation.

Take two independent labelled copies of the original full array using the existing [native auxiliary carrier][tags]. Its canonical prefix is \(L_i^{[0]}\oplus L_i^{[1]}\), where \(L_i=\sum_{j<i}\mathbb Zv_j\) on each tag. Let \(a=e_{95}\), \(b=e_{102}\). Compare pre-adjoining \((a^{[0]},b^{[0]})\) and pre-adjoining \((a^{[0]},b^{[1]})\) before the same ordered columns enter on each tag. No underlying prefix map, named raw tester, or compiled column is replaced. Tag identities remain distinct throughout; only the incidence of the specified added points changes.

In the native primitive frame each added point already occurs at scale one, at indices \(12\) and \(3\) respectively. Before its original index enters, it is a separate primitive coordinate summand. Once it enters, it is redundant, with no second copy in the lattice. Hence at every prefix the two variants have the same total generic rank and the same total absolute raw image length at every prime and depth. More explicitly, writing \(d_j\) for the original compiled scales, their rank is
\[
  2i+\mathbf1_{i\le12}+\mathbf1_{i\le3},
\]
and their absolute image length at \(p^h\) is \(h\) times this rank minus \(2\sum_{j<i}\min(h,v_p(d_j))\). This is an ordinary calculation in the same saturated coordinate prefix; no presumed equality with a fresh kernel is used. Because the added rows vanish on the original marked testers, the two dyadic and prime-seven families on each tag keep their original values, including their common-modulus clock comparisons. At the end the extra rows are duplicates.

## 2. A crossed quotient reading

Use the reversal/equality word metric of [AP12a][words] and [AP12b][pencil], in the actual receiver block and its two labelled orthogonal copies. No metric on other old-reader blocks is needed for the nontrivial steps. Let \(\pi_i\) be the perpendicular representative map for the quotient by the real span of the canonical prefix. For either placement, before the two original columns have entered, their contributions to squared covolume relative to the old prefix are
\[
 Q_i=\det\begin{pmatrix}
  \|\pi_i a\|^2 & \langle\pi_i a,\pi_i b\rangle\\
  \langle\pi_i a,\pi_i b\rangle & \|\pi_i b\|^2
 \end{pmatrix}.
\]
Once one point has entered, use only the remaining point; use \(Q_i=1\) if neither remains. Indeed the old actual generators followed by the remaining point generators are an integral basis of the enlarged prefix. Its squared Gram determinant divided by the old one is \(Q_i\), by orthogonal projection. The squared coarea factor for each ordered step of the enlarged chain is the old factor times \(Q_{i+1}/Q_i\). A column redundant on its own tag contributes factor \(1\) there, even when the synchronized step still gains rank on the other tag. This proof includes the integral prefix lattices and not just their rational dimensions.

The two diagonal functions coincide at **every** prefix between the placements, since both tags use the same old prefix and word metric. At \(i=0\) the points are orthogonal. At \(i=1\), only \(v_0\) has entered in each tag; \(b\) is perpendicular to it and to \(a\), so the crossed reading is still zero. At \(i=2\) the first two columns in one tag have Gram \(\left(\begin{smallmatrix}12&4\\4&12\end{smallmatrix}\right)\), and \(a,b\) pair against them by \((2,0)\), \((0,2)\). Thus their quotient diagonal entries are \(5/8,5/8\); their cross is \(1/8\) in the together placement and \(0\) in the split placement. The corresponding \(Q_2\)'s are \(3/8\) and \(25/64\). At \(i=3\) the common support point \(e_{103}\) has entered. The remaining parts of \(v_0,v_1\) are disjoint, and the images of \(a,b\) have squared norms \(1/2,1/2\) and cross zero. From \(i=4\) on, \(b\) has entered and there is no joint determinant to compare.

Consequently the together/split \(Q_i\)-ratio is \(24/25\) only at \(i=2\), and \(1\) elsewhere. The together/split squared coarea ratios are \(24/25\) at step \(1\) and \(25/24\) at step \(2\), and the ordered product is \(1\). These are squared real Jacobian factors, not ordinary prime prices.

For two still-present points with recorded diagonal readings \(\alpha,\beta\), the determinant is \(\alpha\beta-|\chi|^2\), where \(\chi\) is the crossed quotient reading. Thus one additional scalar \(|\chi|^2\) is sufficient; it is necessary among these diagonal and prime readouts since the two actual placements above give distinct values with the same other recorded data when that readout does not record the auxiliary-tag incidence of the added points. The tagged early lattices and tagged kernels themselves are not claimed equal. Equivalently, measure the squared quotient norm of the literal marked sum: at \(i=2\) it is \(3/2\) together and \(5/4\) split. Polarization recovers the crossed entry. This is a fixed two-mark recovery rule. It does not say that the fully specified word coordinates and canonical maps fail to determine their own metric.

As a held comparison, replace \(b\) by the actual point \(e_{105}=v_4\), leaving \(a\) and the tag rule unchanged. The new point is perpendicular to all earlier columns and to \(a\) until its entry. Both tag placements therefore have identical joint coareas throughout. This check also uses the original word metric and the same fourteen tester directions.

## Replay and scope

The standard-library [checker][replay] pins and executes the original CHAIN45, ROBUST42 and ASSIGN41 checkers, instruments only the extracted data, and verifies the exact global units and all original tester evaluations on them. It independently computes Gram determinants in the actual word coordinates and ordinary raw lengths at the two primes and depths \(1\) through \(4\) on both placements and the held example. Use the same three scripts and intrinsic-comparison directory as in CHAIN45. The [expected output][receipt] records the determinant and cap checks. This is neither a recovered Lean metric nor a claim that valuations of the rational coarea factors are measured prime charges.

[chain]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ea7f6a4345ef9a7ca0a14bd3e809ae03b4634f87/research/foundations-rebuild/a-native-column-chain-for-the-Alpoge-comparison45.md#L7-L35
[tags]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ea7f6a4345ef9a7ca0a14bd3e809ae03b4634f87/research/foundations-rebuild/native-half-cut-with-finite-auxiliary-selectors.md#L3-L25
[words]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ea7f6a4345ef9a7ca0a14bd3e809ae03b4634f87/research/foundations-rebuild/integral-relations-and-their-determinant-lines.md#L11-L33
[pencil]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ea7f6a4345ef9a7ca0a14bd3e809ae03b4634f87/research/foundations-rebuild/the-integral-pencil-of-the-181-readers.md#L128-L138
[replay]: ../../computations/support/check-chain45-two-mark-coareas.js
[receipt]: ../../computations/support/check-chain45-two-mark-coareas-output.txt
