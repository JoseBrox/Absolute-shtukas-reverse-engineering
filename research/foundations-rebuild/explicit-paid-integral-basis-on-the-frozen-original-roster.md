# AP27FM. An explicit paid integral basis on the frozen original reallocation

On the exact AP27FJ assignment of all 512 names to the three original blocks \(\{0,1\}\mid\{2,3,4\}\mid\{5,6,7\}\), one ordinary primitive integer graph has signed relative determinant \(+1\) on each block and retains the three original clipped-active coefficient rows literally. Its original score and all-\(M\) output therefore still give the same independently admissible rank-two integral clip. In the actual orthogonal occurrence metric of AP26J.3, the product of its three squared source volumes is strictly below the product of three explicit true pure comparison minors squared, using the same assigned original names. The reserve-to-cost ratio is greater than \(10^{1735}\). This is a joint real payment, not a simultaneous separate price claim: both triples pay individually against the displayed reserves, while the observed pair does not pay its displayed reserve. No all-roster or minimum-volume claim is implied. FL supplied all-prime **existence** on this exact assignment; the new assertion supplies a concrete integer graph and a certified original real comparison.

## 1. The original source, raw targets and exact 512 rows

Use the original address \(i=a+8b+64c\) in the order \(LL,HL,LK,HK,MH,KH,MM,KM\), with actual tensor factors ordered \(a,b,c\). Let \(k(i)\) be the number of \(L,M\) letters among the six original letters and \(q=14\). A physical sheet \(s\) uses band \(B\) at its set bits. The ordered pair \(xy\) gives \(x_A\otimes y_B\) on band \(A\) and \(y_A\otimes x_B\) on band \(B\), where \(L=(1,0),M=(0,1),H=(7,2),K_A=(2,7),K_B=(2,-31087)\). Write \(C_{i,s}=q^{k(i)}v_{i,s}\) for the actual scaled original offer. The two local raw bases, in the physical coordinate order \(00,01,10,11\), are
\[
 P_A=\begin{pmatrix}14&0&0&0\\0&14&0&4\\0&0&14&7\\0&0&0&14\end{pmatrix},
 \qquad
 P_B=\begin{pmatrix}196&56&98&0\\0&2&0&0\\0&0&7&0\\0&0&0&14\end{pmatrix}.
\tag{1}
\]
Thus the ordered tensor \(P_s\) has determinant \(q^{192}\), and the actual raw target for a block \(B\) is \(\bigoplus_{s\in B}P_s\mathbb Z^{64}\). Reconstruct it from the pinned stock, including the original extra column \((14,4,49,14)^{\mathsf T}\), as in FJ and FL. For each offered name set \(\rho_{i,s}=P_s^{-1}C_{i,s}\), and compute the least whole multiplier \(m_{i,s}\) by clearing its exact coordinate denominators. Then \(u_{i,s}=m_{i,s}\rho_{i,s}\) is the corresponding least-multiplier allowed relative vector. The use of a whole denominator after tensoring is essential: we do not impose a separate membership condition on each of the three factors.

The original FJ assignment is frozen by its three full role strings. The verifier reconstructs the exact earlier 512-line FJ coefficient hash from those strings to pin the assignment rather than substitute the fixed FH/FI roster, but uses that old graph only as input provenance. Each original address occurs once. The exact new literal integer coefficients \(a_{i,s}\) are in the sibling FM 512-line coefficient file, in original address order as the address, a colon, and eight comma-separated integers in sheet order, with a final newline. Its length is 15,115 UTF-8 bytes and SHA-256 is
\[
 \texttt{ef16d32ed4aff7b7bc73b7025740701ad1e3395364fa4f26c955ef629ab123c4}.
\tag{2}
\]
In each block the replay forms the actual row \((a_{i,s}\rho_{i,s})_{s\in B}\) for each address assigned there. It checks every relative entry is an integer, all other components are zero, and every full physical coefficient vector has gcd one. The rows \(436,438,439\) are quite literally \(1\) on sheet \(1,0,1\) respectively and \(0\) elsewhere. Fraction-free exact determinant evaluation in the true relative basis gives:
\[
\begin{array}{c|r|r|r|r|r}
 B&\#\text{ names}&\sum k(i)&\det_{\rm rel}&
  \text{one large-row address}&\text{largest coefficient digits}\\ \hline
 \{0,1\}&128&384&1&407&697\\
 \{2,3,4\}&192&576&1&101&577\\
 \{5,6,7\}&192&576&1&80&552
\end{array}
\tag{3}
\]
Every other row has integer coefficients of at most three digits in absolute value. No modular success is substituted for these exact signed determinants. They prove simultaneous equality of the ordinary integral lattices in all three blocks, hence equality in the original ambient reductions at every prime and every depth. They do not prove equality of any freshly solved congruence kernel.

## 2. How the explicit exact rows were found

The discovery method is not needed by the literal checker, but explains how the numbers are bounded in practice for this case. Start from small genuine allowed rows in the frozen roster. Use certified unit role data at \(2,7\) and the original \(2221\) target, then adjust small multiplier coordinates using ordinary modular row rank, keeping the three observed marked rows fixed. These preliminary ranks are only search aids. The last large row in each block is found by an exact integral contraction with all the other integer rows held fixed.

For a proposed large row \(i\), let \(w_i\) be the ordinary integer cofactor functional in the actual relative block coordinates, computed from the \((64|B|-1)\) held rows with signs from their literal order. The coefficient on sheet \(s\) is \(m_{i,s}t_s\). Inserting this row gives determinant
\[
          \sum_{s\in B} c_s t_s,\qquad
          c_s=w_i(e_s u_{i,s}),
\tag{4}
\]
where \(e_s\) includes the indicated relative sheet. This contraction retains only one original name's free coefficients; it does not combine complete graphs. In discovery a single rectangular fraction-free elimination and exact back substitution computed \(w_i\). For the selected rows the displayed \(c_s\) have gcd \(1\); a choice of \(t\) then gives value \(1\) in (4). The signed exact replay of (3) checks that identity from the final literal rows independently of the discovery method.

For a pair, the integer affine solution is a Bézout vector plus the multiples of \((c_1,-c_0)\). Center it in the true weighted norm \(\sum_s m_{i,s}^2t_s^2\) by nearest-integer rounding on that one-dimensional lattice. For a triple, writing \(g=\gcd(c_0,c_1)>0\) and \(c_0x+c_1y=g\), the two genuine kernel generators are \((c_1/g,-c_0/g,0)\), \((-c_2x,-c_2y,g)\). Indeed the homogeneous equation forces its third coordinate to be divisible by \(g\) since \(\gcd(g,c_2)=1\), and subtracting the second generator reduces to the usual two-coordinate kernel. A Bézout identity for \((g,c_2)\) gives a particular solution, and a two-dimensional integer Gauss reduction in the same weighted norm, followed by checking a short set of nearby affine candidates, gives the installed row. This is a finite constructive path to the printed data, not a guaranteed small-coefficient algorithm for another roster or even an optimum over the free rows of this one.

## 3. Exact whole-allocation real payment

Use the unchanged original AP26J.3 occurrence form: different original names and different physical occurrences of a name are orthogonal with the original Euclidean coefficient norm. There is exactly one supported source line per name. The actual unweighted squared source volume of the block is consequently
\[
        V_B=\prod_{i\text{ assigned }B}\left(\sum_{s\in B}a_{i,s}^2\right).
\tag{5}
\]
For each block take the literal pure selector in the verifier and the companion. Each picks one actual occurrence of each same original name, 64 per physical sheet, without changing any of the three fixed marks. Let \(D_B\) be the absolute Cauchy–Binet minor of the **original unscaled** ambient coefficient vectors \(v_{i,s}\) on that selector. The squaring comparison uses \(D_B^2\), **not** the determinant coefficient with least multipliers inserted. The latter is a different arithmetic object. The selector need not itself be a raw-contained section or an all-prime basis; it is a true existing comparison minor in the original priced offer array, using the same ordered names and the same three actual blocks. Its value is recomputed as the product of three or two 64-square physical determinants. The exact integer comparison gives:
\[
\begin{array}{c|r|r|c}
 B&\text{decimal digits of }V_B&\text{decimal digits of }D_B^2&V_B<D_B^2\\ \hline
 \{0,1\}&1466&1411&\text{no}\\
 \{2,3,4\}&1389&2304&\text{yes}\\
 \{5,6,7\}&1324&2200&\text{yes}
\end{array}
\tag{6}
\]
The printed comparisons are checked on exact products, not inferred from decimal approximations. The products \(V=\prod_B V_B\) and \(D^2=\prod_B D_B^2\) have 4179 and 5914 digits respectively, and the checker directly verifies
\[
                   10^{1735}V < D^2 \le 10^{1736}V.
\tag{7}
\]
AP26J.3's exact price comparison uses precisely this product test, allowing a first-block shortfall with a whole-section reserve; its stock discusses that possibility separately from a later better standalone paying minor. All original tuple-price weights multiply both sides by the same named monomial because every original name appears once on each side. The original powers \(q^{k(i)}\) are also the same; factoring them uses the unchanged actual block grade sums in (3) and never divides a prime residue. Thus (7) certifies one simultaneous ordinary graph with a strict whole-section real price comparison in the original supplied form, for the arbitrary positive original named weights as in stock. It neither asserts this observed pair cannot be individually paid by other data nor constructs a canonical metric on other equation windows.

## 4. The integral clip is still literal

The fixed observed block \(\{0,1\}\) takes the exact original threshold \(k\ge5\) and the two literal all-\(M\) coefficients. By the frozen FJ names and their unchanged literal physical reads, the only nonzero possible contributors are \(436,438,439\). Their coefficients in (2) give \((0,2),(14,0),(0,-31087)\) in units \(q^5\). Allowing every eligible offer independently after applying its true least multiplier gives axis gcds \((14,1)\). Because \(\gcd(2,31087)=1\), the actual three clipped graph rows generate exactly \(q^5(14\mathbb Z\oplus\mathbb Z)\), the independent integral target of this new roster. This calculation is ordinary before reducing and retains the exact unchanged marks.

**Exact sources and replay.** Immutable stock d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e, with AP26B.2 *An all-prime section and a source projection obstruction* blob d3a3cbd4ea24442d41150b1c4bb25a86b048d51e; AP26J.3 *Three whole original pattern blocks* blob fe1ed7439364d72ce999888a911966b888101cc3 and its literal stock checker SHA-256 80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6; AP26M.3b *A score cut and marked row after a paid section* blob 5f42256355311fb1d961c181117e733cfce37af9. FJ primary a1093ab7fff559bbc87ee7269f2672a7e595765f15ca2893ffb5c2bca69797b6 and its literal prior coefficient file ce8ed15a8c57fc73c51d67399c4f5d02d8f1f291ac40d08a01e54f1c4f17db27 fix the exact original assignment and marks. FL's same-roster existence checker SHA-256 17b3ff903571c1628cbb37b94a00a7a8f1ce4b5dd58f01ffe3f54b2cdb57db19 supplies prior existence but no printed ordinary unit graph or real payment. The standard-library FM checker takes a stock checkout path and the exact new coefficient file (or a hyphen for stdin), reconstructs the true relative rows, evaluates the signed unit determinants and the unscaled pure minors, checks the exact prices and literal clipped equality, and does not run a solver, a search, a build or a repository write.

## Editorial scope

One explicit primitive graph uses the identical 512 names on the identical three FJ blocks, gives signed relative determinant +1 in each of their actual integral targets, and keeps the original fixed all-M clip. The weighted comparison pays the whole three-block product in the original Euclidean occurrence form using the same positive name prices on both sides. The displayed observed pair does not pay its selected comparison separately. No general, optimal or unrelated real bound is claimed.

## Navigation and verification

See the [independent Gram certificate](exact-original-gram-reserves-on-the-frozen-roster.md), the [original FJ allocation and clip](original-512-name-reallocation-at-two-seven-and-2221.md#3-exact-whole-uncut-rank-controls-and-the-retained-rank-two-clip), the [FL finite existence proof](one-integral-basis-on-the-frozen-original-reallocation.md#3-from-content-one-to-a-single-actual-integer-graph), and the [exact computation README](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-paid-all-prime-name-reallocation/README.md). The immutable originals are [AP26B.2 actual raw bases](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md#1-the-actual-two-physical-bands), [AP26J.3 original whole-block real budget](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/three-whole-original-pattern-blocks.md#exact-integral-witnesses-and-common-real-budget), [AP26M.3b literal restrictions](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-score-cut-and-marked-row-after-a-paid-section.md#the-two-literal-restrictions), [original signed stock verifier](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/computations/three-original-pattern-blocks/verify.js).
