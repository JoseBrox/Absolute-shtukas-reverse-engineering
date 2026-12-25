# AP27FO. A marked old-block support lower bound for the new paid roster

Keep all 512 names on their exact new FJ/FM assigned blocks \(\{0,1\}\mid\{2,3,4\}\mid\{5,6,7\}\) and keep the three literal clipped-active rows \(436\mapsto1,\ 438\mapsto0,\ 439\mapsto1\) (unit coefficients on those sheets). Measure a change relative to the **old actual paid AP26J.3 assignment** \(\{1,3\}\mid\{2,5,6\}\mid\{0,4,7\}\): a name is counted once if any nonzero coefficient is on a sheet outside its own old assigned block. Every ordinary new graph with the true new raw units has at least \(42,71,51\) changed names in its three blocks, at least \(164\) altogether. In fact exact uncut equality at just \(2,7,2221\) suffices for this lower bound, even without requiring real payment. The actual paid FM graph gives a concrete upper \(75+147+103=325\). These inequalities do not assert that the lower bound is attained by a globally paid unit graph.

This is a marked support comparison between the two particular original paid charts, not a row-by-row comparison of their coefficient sizes, the number of changes relative to the earlier FH roster, a claimed linear transition isometry, or a singleton-block obstruction.

## 1. The two exact assignments and the unavoidable geometric floor

The stock is the immutable AP26J.3 exact literal verifier at commit d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e (SHA-256 `80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6`). The 512 names in each old whole-block row array are exactly the nondotted entries of its pure paying selector, in increasing original address order. Here this selector is used to locate the old assigned block; **its individual chosen sheet does not define the old allowance**. The allowed old support of name \(i\) is the entire old assigned block \(O(i)\), as in the actual old raw graph. The three old row lists parsed from the stock each have the genuine original pure reserve and signed raw relative determinant \(+1\), as checked by its immutable paid replay. The new block \(B(i)\) is read from the exact FL pinned reconstruction of FJ, also checked against the actual 512-line FJ graph digest. It agrees name-for-name with the new literal paid FM graph on its true assigned blocks.

Write \(A=\{1,3\},D=\{2,5,6\},E=\{0,4,7\}\) for the three old support marks. The counts in the nine intersections are
\[
\begin{array}{c|rrr|r}
 \text{new block}&O=A&O=D&O=E & B(i)\cap O(i)=\varnothing\\\hline
 \{0,1\}&54&13&61&13\\
 \{2,3,4\}&57&67&68&0\\
 \{5,6,7\}&17&112&63&17 .
\end{array}                                                       \tag{1}
\]
Any name in the last column must change, since its graph row is nonzero and the new support is hard. There is no extra forced move merely from the three fixed marks: \(436\) and \(439\) belong to old \(A\) and retain sheet 1, and \(438\) belongs to old \(E\) and retains sheet 0. Thus the empty-overlap plus fixed-mark geometric floor is \(30\). This floor does not yet invoke any raw rank.

For numerical auditing, use original \(i=a+8b+64c\) with the eight local names \(LL,HL,LK,HK,MH,KH,MM,KM\), with grade \(k_i\) the count of \(L,M\) among its original six letters. At a paired factor in band \(A\) the literal vector is \(x_A\otimes y_B\), and at band \(B\) it is \(y_A\otimes x_B\), keeping the original name. As in stock use \(q=14\) and \(C_{i,s}=q^{k_i}v_{i,s}\). The original raw bases and least whole multipliers are unchanged. Each sheet raw basis has determinant \(q^{192}\); each assigned new block has exactly \(64|B|\) names and exact grade sum \(192|B|\).

## 2. Necessary literal two-prime moves and the exact middle mask constraint

At \(p=2\) or \(7\), an exact new raw block has normalized ambient determinant a unit, because removing only the original row powers \(q^{k_i}\) cancels the determinant order of the actual raw basis. After reversing the physical output swaps only to index each residue coordinate, each original \(v_{i,s}\) has just one nonzero normalized coordinate, the same coordinate in a sheet group for all \(s\) (and the same nonzero scalar). This follows from the actual local \(L,M,H,K_A,K_B\), whose two original \(K\)'s agree at these two primes. On each new block there are exactly \(|B|\) names at each of its 64 residue seats. A unit determinant term therefore assigns these names bijectively to the \(|B|\) sheets. At an assigned occurrence its coefficient is a \(p\)-unit. Because the unchanged ordinary graph is contained in the actual raw target, the chosen pure offer is \(p\)-locally integral. The resulting signed pure-selector determinant has raw valuation zero, by the same normalized seat determinant and matched original grade sum. Hence every selected pure occurrence has **zero** least valuation in the true relative basis: otherwise factoring that positive valuation from its row would make the relative determinant divisible by \(p\). This justifies discarding nonzero-surplus occurrences as pivot candidates. It uses no local factorwise integrality restriction instead of the true whole-word one.

At each actual seat enumerate the zero-surplus sheet permutations, holding the three literal marked sheets when present. If every authorized permutation sends a name outside its old block, the ordinary graph must have some nonzero coefficient there. This is a per-name necessary condition, not the minimum number of outside assignments in the seat. The individually forced counts at the two primes are respectively \((33,33,42)\) and \((33,33,42)\) by new block, with different sets in the middle. Combining them, the empty-overlap floor and the fixed marks yields the forced move sets \(F_B\) with these exact counts by old support bin:
\[
\begin{array}{c|rrr|r}
 B& O=A&O=D&O=E & |F_B|\\\hline
 \{0,1\}&6&13&14&33\\
 \{2,3,4\}&10&15&14&39\\
 \{5,6,7\}&17&10&15&42 .
\end{array}                                                       \tag{2}
\]
In particular this distinguishes forced named moves from a mere total pivots count. A selected pure pivot is not a proposed whole integral graph.

One also obtains an exact additional mask condition in the middle. After passing to \(F_B\), the remaining requirements from **all** the native two-prime permutations are precisely the following disjoint either/or pairs:
\[
 (3,17),\quad (41,185),\quad (42,98),\quad (269,413),\quad (295,302).
                                                                    \tag{3}
\]
In each pair at least one of the displayed names has to be allowed to change. To see the quantifier, for each seat and prime take the set of old-outside names in every authorized permutation, and delete names already in \(F_B\). If any result is empty there is no extra requirement. Otherwise take inclusion-minimal results; these are the two singletons in exactly the five seats of (3). Thus any actual permissible mask contains one of the 32 combinations. We do not infer this from only an arbitrary choice of a minimum-cardinality mask. Conversely, for the two primes **alone**, such a mask suffices: for each prime independently choose an authorized seat permutation within the allowed support. Set the actual multiplier-coordinate to be 0 at the other occurrences and a unit on its selected sheet modulo that prime and lift by ordinary CRT on each original free occurrence. A selected zero-surplus offer has \(p\)-unit true multiplier at that prime; all fixed rows stay fixed, and a component selected at neither prime can remain exactly zero. The same graph then has the true relative determinants prime-to-\(2,7\). This does not claim that those 32 masks support raw equality at 2221.

## 3. Exact safe-space ranks and the one-name terminal cut at 2221

Now use the actual uncut equality at \(p=2221\). Since the original raw target index is a \(14\)-power, its reduction is isomorphic to the true ambient coordinate target here. In an ordinary unit graph every subset of graph rows is independent in that reduction. If a row is **unchanged** for our measurement, its name is outside \(F_B\) and its support is confined to \(B\cap O(i)\). Each of its allowed components is a scalar multiple of its own original pure offer modulo \(p\), with the actual raw conversion unchanged. For a fixed old support bin, the rank of the direct sum of these pure-offer spans bounds the rank of its unshifted graph rows. We may also use one dimension per original name, even if it is allowed on more than one sheet. Different old bins within the new block have disjoint allowed safe sheet sets. We shall add upper bounds on their dimensions, not treat sum of pure-offer ranks as the number of usable names.

Over the actual safe names \(i\notin F_B\), respecting the fixed marks, exact reduction of the true original raw rows gives the following pure ranks in physical sheet order:
\[
 \begin{array}{c|c|c}
 B &\text{safe pure ranks per sheet}&\text{upper bound on number of unchanged names}\\\hline
 \{0,1\}&(41,45)&86\\
 \{2,3,4\}&(39,42,40)&121\\
 \{5,6,7\}&(57,57,41)&141 .
 \end{array}                                                       \tag{4}
\]
The first two count bounds follow immediately: every nonempty old/new intersection there is a singleton. The last uses a genuinely different one-name constraint.

On the last block, old \(A\) has no support overlap at all. The safe old \(E\) part has 48 original names and can only use sheet 7; its rank bound is 41. The safe old \(D\) part has 102 original names and can use sheets 5 and 6. Among these 102, exactly 86 have the original Cartesian types 5 and 6 (42 and 44). Type here is the bit number from the original local classes \(\mathcal A=(HL,LK,KH,MM)\) and \(\mathcal B=(LL,HK,MH,KM)\), first factor least significant, not the assigned sheet. At \(2221\), \(K_A\) and \(K_B\) agree after undoing the physical coordinate swap purely for rank. The two class spans \(H_A,H_B\) on their actual common residue factor have dimension three with intersection of dimension two: the independent covectors \((14,-4,-49,0),(0,-49,-4,14)\) annihilate their respective classes, and each class contains three independent original rows. Thus on each of the two allowed sheets the 86 selected original names have span in
\[
          (H_B\otimes H_A+H_A\otimes H_B)\otimes H_B
\]
of dimension \((9+9-4)\cdot3=42\). This is also the computed rank in each actual sheet. Whichever coefficients the corresponding **86 graph rows** have on sheets 5 and 6, at most 84 of those names can remain unchanged as independent rows. The other 16 names add at most 16. Hence the safe old \(D\) bin has the sharper cap \(84+16=100\), not 102 and not 114. The literal isolated-bin selector in the replay attains 100 independent safe rows (57 on sheet 5 and 43 on sheet 6), without implying extendability to a whole unit graph. Adding the safe old \(E\) ceiling gives the final 141 in (4).

Subtract (4) from the actual block sizes \(128,192,192\). This proves the unconditional lower \(42,71,51\), summing to \(164\). It already applies at the three specified primes and therefore also to every all-prime ordinary unit graph. It remains necessary when one requires real payment as well.

There is further exact rigidity should the middle count reach 71. It would have to retain 121 independent unchanged rows. Remove \(F_{\{2,3,4\}}\) and one chosen name from each pair in (3); explicitly recompute the safe 2221 ranks in the three true singleton sheets. Among the 32 choices the capacity histogram at \(116,117,118,119,120,121\) is \(1,5,10,10,5,1\), respectively. The unique choice with capacity 121 is
\[
                      \{17,\ 41,\ 42,\ 269,\ 302\}.                  \tag{5}
\]
So these five distinct original names must change in any solution hitting the middle lower bound, even if its changed set is larger than a minimum **two-prime** mask. If the last block attains 51, exactly two of the true 86 in its tight two-sheet cylinder must change, all its other 16 optional old \(D\) names must stay, and exactly seven of the 48 optional old \(E\) names must change. This is necessary at equality, not asserted sufficient to extend a graph or satisfy the real budget.

## 4. Actual paid upper and scope

Counting nonzero literal FM coefficients outside their old assigned blocks counts \(75,147,103\) distinct addresses. Thus \(325\) is attained by one actual **paid** ordinary integral graph on the frozen new assignment, with all three signed relative determinants \(+1\) and three literal clipped rows unchanged. Its exact own clipped target is \(q^5(14\mathbb Z\oplus\mathbb Z)\), as in FM. Its real payment is the strict whole-graph comparison already certified in FM in the inherited original copied occurrence form, with arbitrary positive common name weights and the same original Gram monomial. It is not a price bound per moved row, and it does not imply each observed block pays individually. Any improved ordinary arithmetic witness without a matched real certificate is an upper only for the arithmetic minimum, not for the paid minimum.

This primary gives a rigorous lower and an actual paid upper, not an unrestricted optimum. Both values use the same old-block allowance, same hard new name-rosters, same raw target and same clipped marks. The relation between the two charts is measured by supported original addresses, not by rescaling old or new rows. Directly fresh modular witnesses are not used in the definition or conclusions.

**Exact replay.** Under standard-library Python run the checker with the pinned stock checkout, the accepted FL checker (11,567 bytes, SHA-256 `17b3ff903571c1628cbb37b94a00a7a8f1ce4b5dd58f01ffe3f54b2cdb57db19`), and the actual paid FM coefficient file (15,115 bytes, SHA-256 `ef16d32ed4aff7b7bc73b7025740701ad1e3395364fa4f26c955ef629ab123c4`). Alternatively pass the stock checkout and `-`, supplying a JSON array with the two exact texts on stdin. The original source JS is read from its pinned Git object without writing the repository. The replay verifies the exact old and new assigned-name hashes, raw-normalized 2/7 seat data and true 2221 ranks, the isolated terminal selector, middle rigidity and actual FM outside-address counts. There is no search for a full graph or claimed new real normalization.

## Scope and navigation

This measures original addresses with any nonzero occurrence outside their own old assigned block. It is not a count of individual sheet occurrences. The lower bound applies to the actual new roster with the literal three retained clipped rows. The auxiliary two-prime CRT claim concerns raw containment and equality at the named primes, not an all-prime or real payment. The original FM graph is still the measured paid upper; the companion's smaller upper concerns ordinary exactness, not price.

Read the [ordinary support upper certificate](ordinary-overlap-certificate-on-the-two-paid-rosters.md), the actual [paid original FM graph](explicit-paid-integral-basis-on-the-frozen-original-roster.md#3-exact-whole-allocation-real-payment), [the immutable old paid comparison](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/three-whole-original-pattern-blocks.md#exact-integral-witnesses-and-common-real-budget), and [the clipped restriction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-score-cut-and-marked-row-after-a-paid-section.md#the-two-literal-restrictions). The [exact replays and unchanged input paths](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-paid-roster-overlap/README.md) verify both assignments, the native rank lower and the paid witness's moved-address count.
