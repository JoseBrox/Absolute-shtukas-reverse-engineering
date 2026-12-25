# AP27FM. Exact original Gram reserves on the frozen FJ reallocation

On the exact AP27FJ assignment of the original 512 names, keep the same three whole physical blocks \(\{0,1\}\mid\{2,3,4\}\mid\{5,6,7\}\), all target bases, and the original three literal clipped rows \(436\mapsto1,\ 438\mapsto0,\ 439\mapsto1\) (unit coefficients on those sheets). In the original copied Euclidean form, there are genuine unscaled pure normalized minors with squared reserves of 1,411, 2,304, and 2,200 digits, respectively. Their terms occur in the actual original Gram for **every** positive set of name weights; a six-term reserve per block has the same proof and is computed exactly. The companion supplies an ordinary unit graph on the very same assignment and shows that its global squared source volume is paid in this form. Global payment is distinct from paying each block separately. None of these comparisons asserts an optimized real price, another clipped target, or a new metric.

The previous explicit FJ graph itself is not a unit and is not the graph being paid. Its exact original normalized and true raw relative determinants agree, are nonzero, and have respective valuations \(3,2,1\) at prime 5. Evaluating the literal determinant-times-source-volume inequality on its **actual nonunit determinant** fails at one genuine set of shared name weights, even against a larger all-names Gram. That is a diagnostic about this specified old graph, not a canonical cost assigned to arbitrary nonunit graphs or an obstruction to the ordinary unit graph of the companion.

## 1. Matched determinants on actual original named coordinates

Use \(q=14\) and the original name address \(i=a+8b+64c\) in order \(LL,HL,LK,HK,MH,KH,MM,KM\), with grade \(k_i\) the count of \(L,M\) among its six original letters. On each sheet use the actual AP26B.2 order of physical coordinates, with local tensor factors \(x_A\otimes y_B\) or \(y_A\otimes x_B\) and with the signed \(K_A=(2,7)\), \(K_B=(2,-31087)\) kept distinct. Write \(v_{i,s}\) for the corresponding normalized row and \(C_{i,s}=q^{k_i}v_{i,s}\) for the original true offer. Here \(P_s\) is the original tensor raw basis, of determinant \(q^{192}\); its direct sum on block \(B\) is \(P_B\). For the exact FJ assigned names \(I_B\), the actual grade sums are
\[
          K_B=\sum_{i\in I_B}k_i=192|B|=384,576,576
\]
in block order. The true least multipliers govern containment on every ordinary graph component. They are checked on each whole tensor after clearing its exact relative coordinates. They do not rescale an unscaled Gram offer.

For a graph with original coefficients \(a_{i,s}\), let \(N_B\) have rows \((a_{i,s}v_{i,s})_{s\in B}\) in original sheet groups and name order. Let \(M_B\) have rows \((a_{i,s}C_{i,s})_{s\in B}\). The actual relative matrix in the raw target has determinant \(\det M_B/\det P_B\); with the oriented physical basis above,
\[
  \det M_B=q^{K_B}\det N_B,\qquad
  d_B:=\det(M_BP_B^{-\mathsf T})=\det N_B.                           \tag{1}
\]
This is an integer factorization before reduction, not division by a nonunit in a residue ring. Once raw containment is checked, equality of the ordinary uncut lattices is equivalent to \(d_B=\pm1\). That certifies all ambient reductions at every prime and depth, with no fresh congruence solve. A graph merely invertible in the raw target at 2, 7 and 2221 need not be such a unit.

Let \(z_i>0\) be an arbitrary name price shared across its genuine physical occurrences, as in AP25x, AP26B.2 and AP26J.3. In their original copied Euclidean source geometry the named graph lines are orthogonal; the squared volume factor after dividing their common name-price product is
\[
   V_B=\prod_{i\in I_B}\sum_{s\in B}a_{i,s}^2 .
\]
Thus the square of the absolute actual graph determinant times its Euclidean squared source volume factor with prices is
\[
  (\det M_B)^2 V_B\prod_{i\in I_B}z_i
       =q^{2K_B}d_B^2 V_B\prod_{i\in I_B}z_i.                        \tag{2}
\]
The real budget used by AP26J.3 is the raw-unit case \(d_B^2=1\) of this literal comparison to the full Gram; using \(V_B\) alone for the old FJ graph would drop its original determinant factor. Expression (2) in the nonunit case is just a well-defined test of the same displayed product, not a statement that it defines a canonical source cost of a new target quotient.

## 2. A real reserve with exactly the same entire name monomial

Put
\[
   G_B(z)=\bigoplus_{s\in B}\ \sum_{i\in I_B}
                        z_i\,C_{i,s}^{\mathsf T}C_{i,s}.
\]
It is the original assigned offer Gram in the true physical ambient slots, before a raw-basis change or a projection on an output metric. A pure selector \(\sigma:I_B\to B\) with \(64\) names on each assigned sheet uses exactly one actual unscaled offer of each name. For \(D_B(\sigma)\), take the signed determinant of its normalized rows, with the original name order and physical output sheet order. It is the product of its exact 64-square sheet determinants times the ordinary row-shuffle sign. The entire coefficient of the squarefree original name monomial in \(\det G_B(z)\) is
\[
 \left[\prod_{i\in I_B}z_i\right]\det G_B(z)
        = q^{2K_B}\!
         \sum_{\substack{\sigma:I_B\to B\\|\sigma^{-1}s|=64\ (s\in B)}}
                         D_B(\sigma)^2.                             \tag{3}
\]
Indeed Cauchy–Binet runs over occurrences, not merely labels. Its summands with this price monomial select exactly one occurrence of every original name, and a nonzero such minor must fill every original sheet. The true \(q^{k_i}\) appear once per name, so their total is \(q^{K_B}\) in every one of these minors. Other price monomials have nonnegative coefficients. For any explicitly found set of distinct such selectors \(\mathcal S_B\), put \(R_B=\sum_{\sigma\in\mathcal S_B}D_B(\sigma)^2\). Then
\[
       \det G_B(z)\ \ge\ q^{2K_B} R_B\prod_{i\in I_B}z_i              \tag{4}
\]
for every positive choice of **shared original** \(z_i\). This need not be the best uniform bound or the whole coefficient (3).

The replay prints the signed old-graph determinant hashes, absolute pure-minor hashes and the reserve digits; the improved roles are three actual selectors (one per block) on the literal \(I_B\), holding even the three chosen original clipped roles on the observed pair. They are printed below in original address order within each block:
```
(0, 1): 01010011101100101011001001000111101101011110101101000111000100000111110010101110000101100010101000100100100110101011011110011010
(2, 3, 4): 333232443323223242424242443224432234344444233323432232233223232443242234223244343444443323434423232322222333223223344443244444334342434244322343232223332223234324234332232323444344434423424444
(5, 6, 7): 755656566776555765756557556556767767756766777766566767656767755765555576667775576567675655756776657756656677556675757575756666765777575667756565766555656767757556567755676767675756555567676767
```
For these three unscaled absolute normalized determinants, the decimal digit counts are \(706,1152,1100\); their exact squares have counts \(1411,2304,2200\). The replay also adds the five genuine FL selectors in each block to make \(\mathcal S_B\) of size six. Every new displayed minor is larger in absolute value than each of those five normalized minors in its block, but no claim of maximality among all selectors is made. For the five older selectors the identity with their FL integers is checked exactly: the FL determinant coefficient is \(D_B(\sigma)\prod_{i\in I_B}m_{i,\sigma(i)}\). The multiplier factor is necessary in the **raw** polynomial but must be removed for the **unscaled Gram** reserve. In particular a paid minor need not of itself consist of raw-primitive rows or generate the raw target; it is a term from the unchanged actual original offers, as required in the original AP26J.3 comparison.

For a graph that really has \(d_B=\pm1\) in every block, \(V_B<R_B\) is a sufficient individual block payment. Independently, the single exposure to arbitrary positive original name prices permits the weaker global sufficient test \(\prod_B V_B<\prod_B R_B\). Multiply (4) over the disjoint blocks and compare to (2) with \(d_B^2=1\); the same entire \(\prod_{i=0}^{511}z_i\) and the same \(q^{2\sum K_B}\) occur on both sides. No relative price reweighting, target coarea, or residual correction is hidden in this multiplication. The companion exhibits the ordinary unit coefficients and certifies their volume; the Gram reserve supplies the reference budget, not the unit condition.

## 3. Exact nonunit control and a larger-inventory upper at legitimate common prices

The frozen FJ 512-line coefficient file is reread exactly and compared with the accepted FL reconstruction. Its actual signed normalized determinants have \(913,1680,1704\) decimal digits in absolute value, signs \(+,-,-\), and 5-adic valuations \(3,2,1\), with nonzero residues at 2, 7 and 2221. Formula (1) identifies these quantities with the actual raw relative determinants. For this same old graph the exact integer price factors \(V_B\) have \(503,1269,1398\) digits; their hashes and the signed determinant hashes are in the replay. None of these \(V_B\) alone proves payment of a raw unit graph.

For a diagnostic of the actual old product (2), choose the explicit allowed shared weights \(z_i=q^{-2k_i}\) on all original 512 names. In \(G_B(z)\) these weights cancel the true column powers; the product \(q^{2K_B}\prod_{i\in I_B}z_i\) in (2) becomes one, so its value is \(d_B^2 V_B\). For an upper bound on the Gram, allow all 512 original unscaled row offers on **each** sheet, even the names allocated to another block. This only adds positive semidefinite terms, so the determinant of the wholly enlarged Gram is an upper bound for the fixed-roster Gram at these weights. The exact local Gram determinants of all eight normalized named pair offers are
\[
       g_A=424709663692686821155984,\qquad
       g_B=5606330786276888634789904.
\]
The larger-inventory Gram for one actual sheet is the tensor of the three local Grams: summing over all actual ordered original names distributes over the sites. Its determinant is \(\prod_j g_{s_j}^{16}\), since each other two factor dimension is four. Thus the enlarged cap on a whole block is \(U_B=\prod_{s\in B}\prod_j g_{s_j}^{16}\). In particular no arbitrarily favorable Gram minor can beat this cap at these actual positive weights. The exact comparisons give
\[
      d_B^2 V_B>10^{e_B}U_B,\qquad
      (e_{\{0,1\}},e_{\{2,3,4\}},e_{\{5,6,7\}})=(40,1152,1277) .
\]
Their global product also exceeds the enlarged Gram of all eight original sheets by more than \(10^{2471}\). Here the powers only report verified strict integer inequalities; they are not asymptotic or metric invariants. The exact Gram determinant on the narrower assigned stock at these same weights has its own smaller pinned value for each block. This upper argument gives a whole-inventory failure of this particular extended old-graph inequality, not a failure inferred from one nonpaying pure minor. It poses no obstruction to the paid ordinary unit in the companion, which uses different free coefficients while keeping the same names, blocks, and clipped rows.

## Sources and exact replay

Use the original immutable stock d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e for AP26B.2 (actual local raw bases), AP26J.3 (whole blocks, original Euclidean occurrence price and its unnormalized determinant test), AP26M.3b (literal clipped read), and AP25x §4 (the original determinant-times-source-volume inequality with arbitrary common name prices). The immutable original AP26J.3 verifier has SHA-256 `80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6`. The two exact private stock inputs to this replay are the accepted FL verifier of 11,567 bytes, SHA-256 `17b3ff903571c1628cbb37b94a00a7a8f1ce4b5dd58f01ffe3f54b2cdb57db19`, and the FJ coefficient file of 12,862 bytes, SHA-256 `ce8ed15a8c57fc73c51d67399c4f5d02d8f1f291ac40d08a01e54f1c4f17db27`. Both versions are checked before use. Replay under standard-library Python as `python3 -I verify.py REPO FL-verify.py FJ-coefficients.txt`, or with `REPO -` and a JSON array containing the two exact texts on stdin. The replay performs exact integer determinant and Gram operations, not selector discovery, a manuscript build or a repository write.

## Editorial scope

The original Gram reserve supports the explicit new primitive unit graph in the other article. The nonunit diagnostic instead uses the previous explicit FJ graph, its actual determinant factors and one allowed common set of name weights. Failure of that extended test, even against a larger Gram, is a statement only about that old graph and test. It is not a canonical nonunit price, a universal price obstruction, or a claim that the observed pair now pays on its own.

## Navigation and verification

See the [explicit paid integral graph](explicit-paid-integral-basis-on-the-frozen-original-roster.md), the [FJ original allocation and exact clipped roles](original-512-name-reallocation-at-two-seven-and-2221.md#3-exact-whole-uncut-rank-controls-and-the-retained-rank-two-clip), the [FL exact determinant content](one-integral-basis-on-the-frozen-original-reallocation.md#2-five-determinant-coefficients-suffice-in-each-block), and the [exact computation README](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-paid-all-prime-name-reallocation/README.md). The immutable originals are [AP26B.2 actual raw bases](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md#1-the-actual-two-physical-bands), [AP26J.3 original whole-block real budget](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/three-whole-original-pattern-blocks.md#exact-integral-witnesses-and-common-real-budget), [AP26M.3b literal restrictions](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-score-cut-and-marked-row-after-a-paid-section.md#the-two-literal-restrictions), [original signed stock verifier](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/computations/three-original-pattern-blocks/verify.js), [AP25X original common weighted determinant budget](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-two-word-section-across-opposite-tied-bands.md#4-one-common-real-determinant-budget-with-arbitrary-word-prices).
