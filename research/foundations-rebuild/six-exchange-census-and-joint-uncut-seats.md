# AP27FF. The six-exchange census and joint uncut seats on the original marked block

The paired FF result on the exact rank-one AP26J.3 ordered-name array and AP26M.3b marked clipping is **no exact repair by any reallocation** within the same three fixed pattern blocks using all 512 names exactly once. This companion gives an independent verification of its seven-name parity reduction, and an exact diagnostic of the earlier, weaker filters: at size six, the complete literal exponent and two-prime cycle screen with necessary projected matching still leaves 339 allocations, and all 339 fail simultaneous uncut mod-7 coefficient seats. Fourteen pass separate pure-generator rank at every one of six checked primes, illustrating where a marginal test loses the constraint. Neither proof concerns a different partition, a different target rank, or an external form.

Keep the blocks \(\{1,3\},\{2,5,6\},\{0,4,7\}\), the original additional score test and marked all-M row on sheets 1 and 3. Throughout, "repair" means **both** uncut equality on all required raw blocks and equality on the clipped rank-two independent target **for the proposed allocation**. The strong result need not assume a price constraint; it excludes a repair before that issue arises.

## 1. Literal stock, integer coefficient obligation, and the balanced shapes

Use the original eight local names in exact address order \(LL,HL,LK,HK,MH,KH,MM,KM\); an ordered three-pair name has address \(i=a+8b+64c\). Each one of the 512 names is used exactly once. Set \(q=14\) and let \(k(i)\) count its six L/M letters. Its actual column on sheet \(s\) is \(q^{k(i)}v_{i,s}\). The primitive normalized entries of the literal letters are
\[
 L=(1,0),\quad M=(0,1),\quad H=(7,2),\quad
             K_{\mathsf A}=(2,7),\ K_{\mathsf B}=(2,-31087).
\]
In each true local \(\mathsf B\)-factor the physical output swap acts on the two letters of the same original ordered name, exactly as in AP26B and AP26J.3. We use the word and sheet orders of the old selector, not reoptimized name prices or newly relabelled columns. The three original ordered-name lists are the nondotted entries of the exact paired allocation in the AP26J.3 verifier.

For a proposed new integral section of the fixed whole blocks, let \(B'\) denote the assigned name set of a block of \(b\) sheets, and \(K_{B'}=\sum_{i\in B'} k(i)\). In the ambient paired coefficient coordinates, after removing each **original** column factor \(q^{k(i)}\), let \(G_{B'}\) be the corresponding square graph matrix. Its normalized row coordinates in each sheet come from one integral coefficient \(x_{i,s}\) times the literal tensor \(v_{i,s}\). The raw target of one sheet has index \(q^{192}\), since its three local four-dimensional triangular bases have determinant \(q^4\) and their tensor determinant is \(q^{4\cdot3\cdot4^2}\). Hence exactness first forces
\[
             q^{K_{B'}}|\det G_{B'}|=q^{192b}.                  \tag{1}
\]
In particular \(K_{B'}\le192b\), since the coefficient matrix on original normalized columns is integral. The exponent sum of **all** names is \(1536=192\cdot8\); summing the three inequalities forces equality on every block and \(\det G_{B'}=\pm1\). This is why the normalized mod-7 test below is a necessary statement about **full uncut integral equality**, not a comparison of rescaled raw images at their first depth. It relies on all blocks being uncut exact, although the final contradiction is confined to the marked one. Arbitrary redistribution between the other two blocks therefore cannot alter it.

The original normalized letter vectors have a unique nonzero coordinate modulo 2, at 1 for \(M,K\) and 0 for \(L,H\); modulo 7 it is at 1 for \(M,H\) and 0 for \(L,K\). Undo each literal physical output swap in its own sheet only for indexing; this is a row permutation in these tests and does not rename a source word. Write the resulting six-bit integers as \(r(i)\) at 2 and \(c(i)\) at 7, with the first original letter the least significant bit. The pair \((r(i),c(i))\) determines the name. The block \(\{1,3\}\) has two output seats for each residue coordinate, one per sheet. Each original name supplies one line, and its only possible nonzero residue seats have its own \(r(i)\) or \(c(i)\) across the two sheets. Full normalized rank in (1) therefore requires exactly two names of each \(r\)-value and each \(c\)-value. The old marked set \(B_0\) has these margins and exponent sum \(384\), checked from the literal mask.

For a size-six change direct removed edges from their \(r\)-node to their \(c\)-node and new edges in the opposite direction. Then all vertices balance. The directed graph is the union of edge-disjoint directed simple cycles: split a closed walk at repeated vertices and exhaust the balanced graph. A two-cycle is impossible because the incoming and outgoing name sets are disjoint and the address is determined by \((r,c)\). Twelve total edges have only the forms \(12,\ 4+8,\ 6+6,\ 4+4+4\). Different constituent cycles can share residue vertices. Balance of the **margins**, equality of the original exponent sum, and disjointness of **edges** are the required pruning tests; imposing disjointness of vertices across cycles would omit legitimate changes.

## 2. Prune with the actual raw multipliers and the new clipped target

Let \(P_s\) be the actual three-fold raw basis on sheet \(s\), with local factors \(P_{\mathsf A},P_{\mathsf B}\) from AP26B. The native direct-sum raw membership of a graph row is sheetwise: a vector on its sheet \(s\) is admissible only if \(x_{i,s} P_s^{-1}(q^{k(i)}v_{i,s})\) is integral. Put
\[
 m_{i,s}=\operatorname{lcm}\{\operatorname{denominator}(z):
                     z\text{ is a coordinate of }P_s^{-1}(q^{k(i)}v_{i,s})\}.
 \tag{2}
\]
Thus every allowed \(x_{i,s}\) is divisible by \(m_{i,s}\), without any assumption of line primitivity. Independently of the literal primitive-line convention, if \(\gcd(m_{i,1},m_{i,3})>1\), every entry of the associated normalized column is divisible by a common prime and (1) cannot be unimodular. Such incoming names may therefore be removed *before* cycle enumeration.

This filter eliminates all but 344 of the 512 names and leaves exactly 216 eligible outside the old 128. It uses both original sheets of the fixed block. The independent computation in the checker solves the two local triangular systems by rational back substitution and takes three tensor factors, not the scaled numerator shortcut. To verify the actual bases without a new choice of lattice, use the AP26B original local generator \(u=(14,4,49,14)^{\mathsf T}\), the other literal generators \(q e_0,q e_1,q e_2,q^2e_3\) in \(\mathsf A\) and \(q^2e_0,q e_1,q e_2,q e_3\) in \(\mathsf B\). The nontrivial final column of \(P_{\mathsf A}\) is \(u-q e_0-3q e_2\), from which \(q^2e_3\) is recovered by the indicated integer multiples of the other generators. For \(P_{\mathsf B}\), the two middle columns are \(4u-q e_1-14q e_2-4q e_3\) and \(7u-2q e_1-24q e_2-7q e_3\). Conversely, with zero-based columns \(p_j\), \(u=-4p_0+2p_1+7p_2+p_3\), \(q e_1=7p_1-2p_0\), \(q e_2=2p_2-p_0\). The alignment with the actual raw name factors and all \(1{,}024\) multipliers on sheets 1 and 3 is checked exactly, including the old assigned names.

The extra cut in AP26M.3b remains exactly \(k(i)\ge5\) on the same physical patch, because the two site output swaps preserve the original score total and no ordered name or physical sheet was changed. The true added \(b_M\)-row is the all-M index 63. After dividing its values by the displayed common \(q^5\) for the calculation only, the seven possible nonzero true rows are
\[
 \begin{array}{c|rrrrrrr}
 i&310&422&436&438&439&446&502\\ \hline
 \text{sheet }1&2&2&2&14&-31087&7&7\\
 \text{sheet }3&2&2&2&14&-31087&-31087&7 .
 \end{array}                                                    \tag{3}
\]
All these original occurrences have least multiplier one on both sheets in the actual raw lattice, verified along with (2). For each proposed allocation use the new two gcds \(g_1,g_3\) of the corresponding coordinate rows of (3). The required independent target is the rank-two image \(q^5g_1\mathbf Z\oplus q^5g_3\mathbf Z\), not prescribed to be the old \(q^5\mathbf Z^2\). If a coordinate gcd vanishes no exact rank-two repair is in scope. In the actual two target bases, at each tested prime \(2,7,4441\) at least two distinct legal names must between them support both coordinate residues (a name gives one line, not two independent occurrences). This matching in the true clipped target is a **necessary screen only**. All its survivors are then killed by a different necessary test on the uncut graph.

## 3. Bounded exact census and the obstruction in the uncut joint matrix

The primary exact traversal anchors a simple cycle at its least removed original address, forbids a repeated row or column before closure, and runs on precisely the incoming pool allowed by (2). To combine these cycles by the four shapes, it joins their seven-row masks and exponent sums and checks that old and new **addresses** are disjoint before counting each resulting allocation once. The second exact traversal physically recomputes the sole nonzero residue index of all normalized tensor columns on both sheets at 2 and 7, using the actual output-site swaps and then undoing them. It anchors a cycle at its least \(r\)-row, and combines the short cycles in an unbucketed sweep, allowing shared vertices. It checks equality of the resulting candidate sets, not just of their counts. No plot, modular approximation to an integer exponent, or non-finite search is used.

The counts of simple eligible directed cycles of half-length \(2,3,4,5,6\) are respectively \(181,424,781,977,572\). After retaining overall exponent balance and the new allocated rank-two row tests, the two complete sweeps give exactly
\[
   \begin{array}{c|rrrr}
   \text{decomposition shape}&12&4+8&6+6&4+4+4\\ \hline
   \text{distinct six-replacement candidates}&0&170&2&167 .
   \end{array}
 \tag{4}
\]
The candidate sets in the four bins happen to be disjoint after the filters (not assumed in the cycle-decomposition argument). The finite replay reconstructs the exact 339 allocations and their complete forced-seat witnesses from the pinned input rather than reading a precomputed survivor list.

Here is the exact uncut obstruction. In the normalized coefficient matrix \(G_{B'}\) of (1), the sheet-\(s\) residue seat at column label \(c_0\) can be supplied only by the two names \(i,i'\) of that \(c\)-value. For every candidate in (4), on sheet \(1\) there is such a \(c_0\) with both \(7\mid m_{i,1}\) and \(7\mid m_{i',1}\), and on sheet \(3\) there is also such a \(c_0'\) with both \(7\mid m_{i,3}\) and \(7\mid m_{i',3}\). This makes **two actual output rows** of \(G_{B'}\bmod 7\) zero, regardless of how all graph coefficients are chosen. No name of another \(c\)-value can supply those rows, by the original literal tensor residue calculation. This contradicts (1). In particular it is not the assertion that a promising independent rank screen implies an attainable graph.

For reproducible compact certificates, 335 of the 339 candidates already have the forced zero seats \((1,62)\) and \((3,59)\), where the pair is (sheet, little-endian residue column). Every remaining candidate has the seat \((3,58)\) and has a sheet-1 seat \(46\) or \(63\). The four exceptions are recorded here with one of each:
\[
\begin{array}{c|c|c}
\text{removed names}&\text{incoming names}&
          \text{verified zero seats}\\ \hline
316,366,375,430,436,447&308,319,359,444,446,494&(1,46),(3,58)\\
316,366,375,420,430,447&319,359,380,422,428,446&(1,46),(3,58)\\
316,366,375,430,436,447&294,319,380,444,446,487&(1,63),(3,58)\\
316,375,430,436,447,484&308,319,428,446,487,500&(1,63),(3,58)
\end{array}
\]
For example in the first two exceptions, names \(359,373\) occupy sheet-1 column 46 with multipliers \(7,14\), and \(319,431\) occupy sheet-3 column 58 with multipliers \(7,14\). In the last two the sheet-1 column 63 is occupied by \(294,420\) or \(308,420\), respectively, with multipliers \(7,7\); the same sheet-3 pair \(319,431\) supplies the other zero. The verifier computes every witness in the same actual addresses and prints a digest of the complete sorted certificate data. It separately verifies that 183 candidates force exactly two such zero seats, and 156 exactly three. That is a lower bound of two or three on the normalized column-matrix corank modulo 7, not a claim that the relative raw triangular matrix modulo 7 has that corank.

This distinction matters even in the actual finite sample. Enlarge the graph space by allowing each independently admissible pure occurrence separately, in the true triangular raw basis of each sheet. At 7, in sheet order \(1,3\), the two pure spans have the following ranks on the exact candidate census:
\[
 \begin{array}{c|rrrrr}
   \text{rank pair}&(63,63)&(63,64)&(64,62)&(64,63)&(64,64)\\ \hline
   \text{count}&24&6&30&262&17 .
 \end{array}
\]
Among the 17 of full separate rank at 7, 14 pass the separate full-rank tests at all of \(2,7,2221,4409,4441,4801\). Their existence explains why the proof uses the simultaneous normalized coefficient-seat obstruction rather than only the earlier pure-span test. Passing finitely many pure tests is not asserted to prove equality of either pure lattice over the integers. Conversely the joint zero seats are a definitive obstruction: the actual complete rank-one source graph would have to provide the two simultaneously through its fixed named lines.

For an optional ambient depth statement on those 339 blocked candidates, if the graph is full rational rank and contained in the actual raw lattice, its relative integral determinant at 7 has the same valuation as \(\det G_{B'}\) by the balanced powers \(K_{B'}=384\). The zero seats therefore force at least two missing 7-adic length units (three for the indicated 156); if the uncut graph has lower rational rank, its relative cokernel has a free summand contributing at least \(d\) units at relative depth \(d\). Since the literal \(P_s^{-1}\) denominators divide \(q^6\), one has \(7^{6+d}\) times the ambient \(7\)-local coefficient stock contained in \(7^d\) times the true raw lattice. The ambient comparison at depth \(8\) thus sees at least two missing length units for these candidates, and depth \(9\) at least three for those with three normalized zero seats, by mapping onto the relative depth-2 or depth-3 deficit. This is safe ambient detection, not a first-depth assertion or a way of reading normalized coefficient rows directly at the first raw digit.

Taken in isolation, the exact census and the native uncut seat obstruction exclude **every** size-six repair, and together with the prior verified smaller cases give the lower bound seven. The stronger no-allocation conclusion below supersedes that lower-bound phrasing for this fixed benchmark. The census remains useful because it exhausts and diagnoses the weaker tests rather than assuming a putative allocation is already preferred-prime compatible.

## 4. Independent zero-surplus check of the no-allocation obstruction

The simultaneous no-allocation conclusion needs only uncut equality at 2 and 7 on the three fixed blocks, not equality at other primes. Indeed applying the valuations of the actual uncut determinant to (1) at either prime still gives the inequalities \(K_{B'}\le192b\), since \(G_{B'}\) is integral. All original names are used exactly once, so equality follows as before and \(\det G_{B'}\) is a unit at both 2 and 7. These assumptions are essential; the argument does not vary the given three fixed whole patterns.

In the marked block, at each \(p=2,7\) choose a permutation term in \(\det G_{B'}\) which is nonzero modulo \(p\); there is one because the normalized determinant is a unit. It assigns each name to some physical sheet \(s_p(i)\) with a \(p\)-unit literal graph coefficient. The pure selection of just those same normalized original vectors has a \(p\)-unit determinant, since each chosen original residue vector has exactly its one nonzero coordinate in that sheet and the selected seats are distinct. Its **unscaled** column on that sheet is the genuine \(q^{k(i)}v_{i,s_p(i)}\). It is separately \(p\)-integral in the true relative basis: the original sheetwise graph membership is known and the chosen coefficient is a \(p\)-unit. Removing the raw basis on both sheets from this pure selection changes its determinant valuation by exactly \(K_{B'}-384=0\). Thus every per-name surplus
\[
  \delta_p(i,s_p(i))=
       \min_j v_p\!\left((P_{s_p(i)}^{-1}q^{k(i)}v_{i,s_p(i)})_j\right)
\]
is nonnegative and their sum is at most that determinant valuation zero (factor each column). Every selected surplus is therefore zero. This argument uses a different determinant term at the two primes if needed; it does not assume the preferred sheets agree before checking parity.

For each local ordered pair the exact two surplus pairs \((\delta_2,\delta_7)\) in band \(\mathsf A\) and band \(\mathsf B\), computed by the same literal inverse bases in (2), are
\[
\begin{array}{c|rrrrrrrr}
  &LL&HL&LK&HK&MH&KH&MM&KM\\ \hline
 \mathsf A&(1,1)&(0,0)&(0,0)&(-1,-1)&(1,-1)&(0,0)&(0,0)&(-1,1)\\
 \mathsf B&(0,0)&(-1,1)&(1,-1)&(0,0)&(0,0)&(-1,-1)&(1,1)&(0,0)
\end{array}
\]
Tensor minima add across the three genuine factors (there is a component attaining each local minimum, and the corresponding tensor coordinate realizes the sum). Thus the two surplus parities on one sheet are equal, and changing from sheet 1 to 3 flips both parities, because those patterns differ in exactly one original local factor. For a fixed name, its selected \(p=2\) zero-surplus sheet and its selected \(p=7\) zero-surplus sheet must therefore be the **same**, the only sheet at which the parity is even. Each allocated name must admit a sheet with both surpluses zero. The literal seven scored names in (3) have the following exact arrays:
\[
 \begin{array}{c|cc}
     &s=1&s=3\\ \hline
310&(2,0)&(3,1)\\
422&(2,0)&(1,1)\\
436&(0,0)&(1,1)\\
438&(1,1)&(2,2)\\
439&(0,0)&(1,1)\\
446&(0,2)&(1,1)\\
502&(0,2)&(1,3)
\end{array}
\]
Only 436 and 439 can occur as scored nonzero names in any uncut 2/7-exact allocation. Both have their both-zero sheet at 1. Keeping both gives independent clipped gcds \(g_1=g_3=1\), but every rank-two named graph image is spanned by one integral multiple-vector of \(2\) and one of \(-31087\) in the \(q^5\) coefficient units. Its index is a multiple of \(2\cdot31087=62174\), and cannot be one. If exactly one is kept, its two independent occurrences still give rank two, whereas one named graph line has rank at most one. If neither is kept, the required rank-two independent target is absent. This proves independently the stronger no-allocation obstruction on just the given fixed patterns, not on all mixed partitions. The old literal paid graph attains index 62174 in its original rank-two clipped comparison, so the same index is a sharp lower bound when one additionally asks for full clipped graph rank among these uncut exact allocations. It is not a classification of such allocations or a new real volume argument.

The census/checker also verifies quantitatively how much the earlier primitive-name test missed: each of the 339 candidates contains between two and five names with no both-zero sheet. This does not turn the six census into a second result or assume the stronger screen for its exact enumeration.

**Immutable source and replay.** Use stock commit d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e. [AP26J.3, the unchanged three original pattern blocks](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/three-whole-original-pattern-blocks.md), blob fe1ed7439364d72ce999888a911966b888101cc3; its exact full selector source [verify.js](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/computations/three-original-pattern-blocks/verify.js), blob 05132ba5596cae991f40b3216dde5b566ad11d12 and SHA-256 80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6, is read verbatim. [AP26M.3b's actual score cut and marked row](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-score-cut-and-marked-row-after-a-paid-section.md), blob 5f42256355311fb1d961c181117e733cfce37af9; [AP26B.2 literal raw generators](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md), blob d3a3cbd4ea24442d41150b1c4bb25a86b048d51e; [small changes](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/small-name-exchanges-after-a-paid-section.md), blob 8eb155815bcb78c1b2d3aff4853791a9eda3d4b5; [five-name obstruction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/five-name-exchange-obstruction.md), blob 3023e2caf4128a56e12278ca4a557112082cdbef, give the previous exact scope. The Python standard-library replay reads the immutable stock through a read-only Git checkout argument, computes exact local triangular multipliers and literal residues, performs the two bounded enumerations, verifies all forced seats, and independently checks the surplus parity and seven scored rows in the stronger argument. The check is an exact finite proof on the marked rank-one chart, not evidence for a general allocation theory or a higher-rank comparison.

## Scope and navigation

The bounded census concerns the original allocation and the exact six-name changes that remain after the true multiplier and clipped tests. The joint normalized mod-7 failures are not consequences of the separate sheet ranks. The separate all-allocation obstruction is not an exhaustive larger search; it comes from the actual common opposite-prime pivot rule. All arithmetic checks keep the assigned block dimensions, raw target, and original unsaturated marks. This text does not claim that seven changes suffice, or that any nearby changed allocation pays the original real budget.

See the [all-allocation proof and separate supplied source-volume bound](opposite-prime-pivots-exclude-every-original-clipped-reallocation.md), the earlier [two through four exchange screens](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/small-name-exchanges-after-a-paid-section.md#4-every-row-survivor-fails-the-full-uncut-raw-target), and the [exact replay and census input](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-three-block-opposite-prime-pivots/README.md).
