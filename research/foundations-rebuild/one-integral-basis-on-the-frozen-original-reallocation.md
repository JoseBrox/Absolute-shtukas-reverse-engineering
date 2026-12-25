# AP27FL. The frozen original reallocation has one integral basis at every prime

Keep the exact AP27FJ assignment of all 512 names to the three original whole physical blocks \(\{0,1\}\mid\{2,3,4\}\mid\{5,6,7\}\). Keep the entire three original clipped-active coefficient rows \(436,438,439\) literally as in FJ. There are integer choices of the other per-name coefficients, each supported in its original assigned block, which give a basis of the **ordinary integer target** in every block simultaneously. In particular a single graph has exact uncut equality in original ambient coordinates at every prime and every depth, and still has the independent integral rank-two \(k\ge5\), all-\(M\) clipped target on the two observed sheets. This is not a claim about the explicit small FJ graph's other primes, recovery on the old FH/FI assignments, directly fresh kernels, or a matched real cost.

The result uses five exact signed determinant coefficients per block and a finite integral construction by consecutive Smith reductions. The coefficient gcd certificate covers every prime, rather than a list of modular tests. The construction is an existence algorithm, not a practical size or real-price bound; the replay certifies the exact input to it, not a printed 512-row output of its successive large Smith computations.

## 1. The raw domains and exact frozen marks

The geometry uses the original AP26J.3 ordered names \(i=a+8b+64c\), with tensor factors in literal position order \(a,b,c\). Each pair is a letter of the ordered alphabet \(LL,HL,LK,HK,MH,KH,MM,KM\); let \(k(i)\) be the number of \(L,M\) letters among the six original letters. Set \(q=14\) and use the signed local columns \(L=(1,0),\,M=(0,1),\,H=(7,2),\,K_A=(2,7),\,K_B=(2,-31087)\). For a named pair \(xy\), band \(A\) uses \(x_A\otimes y_B\), band \(B\) uses \(y_A\otimes x_B\); the latter is the actual physical swap. The ambient offer on sheet \(s\) is \(C_{i,s}=q^{k(i)}v_{i,s}\), where \(v_{i,s}\) is the corresponding tensor of three pairs. No column is resorted globally.

Use the actual AP26B.2 local raw bases, in the order \(00,01,10,11\),
\[
 P_A=\begin{pmatrix}14&0&0&0\\0&14&0&4\\0&0&14&7\\0&0&0&14\end{pmatrix},
 \qquad
 P_B=\begin{pmatrix}196&56&98&0\\0&2&0&0\\0&0&7&0\\0&0&0&14\end{pmatrix}.
 \tag{1}
\]
The replay checks ordinary integer changes against the original scaled diagonal generators and their extra \((14,4,49,14)^{\mathsf T}\), and checks the actual local reciprocal formulas. The sheet basis \(P_s\) is their ordered product, with \(\det P_s=q^{192}\); the raw target on \(B\) is \(\bigoplus_{s\in B}P_s\mathbb Z^{64}\). Write
\[
  \rho_{i,s}=P_s^{-1}C_{i,s},\qquad
  m_{i,s}=\operatorname{lcm}\{\text{denominators of }\rho_{i,s}\},\qquad
  u_{i,s}=m_{i,s}\rho_{i,s}\in\mathbb Z^{64}.
  \tag{2}
\]
Computing \(m_{i,s}\) after the full rational tensor and \(q^{k(i)}\) factor is essential. It is the **least whole multiplier**, not a product of stronger separately imposed conditions. A coefficient on sheet \(s\) has genuine raw containment if and only if it is \(m_{i,s}t_{i,s}\) with \(t_{i,s}\in\mathbb Z\). Because the sheets are a direct sum, the allowed variables for a free name in \(B\) are the independent integer coordinates \((t_{i,s})_{s\in B}\). No coefficient in another block is introduced.

Freeze the assignment using the same three length-512 FJ role strings. All three send a given name to the same whole block, and the replay reconstructs the complete small FJ coefficient file with SHA-256 \(\texttt{ce8ed15a8c57fc73c51d67399c4f5d02d8f1f291ac40d08a01e54f1c4f17db27}\). Thus the roster is not chosen afresh here. The blocks contain exactly \(128,192,192\) names with grade sums \(384,576,576\), in the order above. For \(i=436,438,439\) fix the coefficient to \(1\) on sheet \(1,0,1\) respectively, and to \(0\) on all seven other sheets. The three selected \(m_{i,s}\) are actually \(1\). These are fixed **ordinary integer rows**, not just reductions. All other parameters are free on their frozen block. The old small FJ graph itself has relative ranks \(126,191,191\) modulo \(5\), against \(128,192,192\); that check distinguishes the new all-prime conclusion from a stronger claim about the old coefficients.

## 2. Five determinant coefficients suffice in each block

Sort the names in each block by original address and sort its sheet-coordinate groups by physical sheet. For a free row \(i\), let \(e_su_{i,s}\) denote the embedded relative row on sheet \(s\). Its row is \(\sum_{s\in B}t_{i,s}e_su_{i,s}\), with the fixed rows left alone. In true relative coordinates the square block determinant is the multilinear polynomial
\[
 F_B(t)=\det\bigl(\text{fixed rows and the rows }{\textstyle\sum_{s\in B}}t_{i,s}e_su_{i,s}\bigr).
 \tag{3}
\]
Its coefficients are literal integers. Each is the determinant obtained by using exactly one pure row per free name and the already fixed rows on the marked names; a pure selector labels the corresponding monomial, since variable groups of distinct original names are distinct. A nonzero coefficient must assign precisely 64 names to each physical sheet. If \(\sigma\) is such a selector, including the three forced roles, its signed coefficient is
\[
 d_B(\sigma)=(-1)^{\#\{i<j:\sigma(i)>\sigma(j)\}}
    \prod_{s\in B}\det\bigl[\,u_{i,s}\,\bigr]_{i:\,\sigma(i)=s}.
 \tag{4}
\]
Rows within each factor remain in original address order. Formula (4) only permutes complete rows to evaluate an actual original square determinant; it does not change marks, allowed coefficients or the raw lattice.

In each block restrict the FJ pure role strings at \(2,7,2221\) to its frozen address list. The first two restrictions coincide on \(\{0,1\}\) and are counted once. Add the selectors printed literally in the verification source: three on \(\{0,1\}\), two on each triple. Thus there are five distinct coefficients in each block. All fifteen are computed as **signed integers** by fraction-free exact elimination of their original \(64\)-square factors. These are the coefficient sizes in decimal and the successive gcds after the original FJ seed selectors:
 
| Whole block | Number of digits of the five absolute coefficients |
|---|---|
| \(\{0,1\}\) | 674, 569, 609, 584, 554 |
| \(\{2,3,4\}\) | 1035, 909, 917, 948, 867 |
| \(\{5,6,7\}\) | 1039, 873, 815, 891, 760 |

Gcd after the FJ seeds, then after each added selector:

For whole block \(\{0,1\}\):
\[
 \begin{gathered}
  80587898640790233205238055,\\
  51525772634826985,\\
  10305154526965397,\\
  1
 \end{gathered}
\]

For whole block \(\{2,3,4\}\):
\[
 \begin{gathered}
  15360422551693024314916527218412306028616831933611499243088763969436653625390625,\\
  11277634981117991483806202125754979661921198823800014488566376881,\\
  1
 \end{gathered}
\]

For whole block \(\{5,6,7\}\):
\[
 \begin{gathered}
  37287208893569206700423105504050902035054513633437939453125,\\
  23109675808568386608963368729251497317,\\
  1
 \end{gathered}
\]

The replay recomputes each signed integer, checks the SHA-256 of its decimal string, recomputes these gcds, and explicitly verifies a Bézout identity of value \(1\) for the five coefficients of each block. No unsampled coefficient can reintroduce a common divisor, since the gcd of the whole coefficient set divides the gcd of this exhibited subset. This is an exact certificate of **content one** of (3) on each block. The search used independent-per-name augmentations in the actual coordinate vector matroid to find new candidate selectors; those modular discovery steps play no role in the certificate. No capacity bound is elevated to independence. No gcd of unrelated local ranks is used.

## 3. From content one to a single actual integer graph

The following elementary integral step is what changes content into one graph. For a multilinear scalar form \(f(x_1,\ldots,x_\ell)\) on finite free integer coordinate groups, suppose its coefficient tensor has content one. Flatten it on the next coordinate group \(x_1\): form the integer matrix \(A\) with columns indexed by the basis of that group, and rows indexed by basis tensor slots in the remaining groups. Its entries are exactly the current tensor coefficients. Its first Smith invariant is \(1\) because the ideal of \(1\)-minors is generated by those entries. Obtain unimodular matrices \(U,V\) with \(UAV=D\) Smith diagonal, first diagonal entry \(1\). Choose the literal integer vector \(x_1=Ve_1\). Then
\[
                      A x_1=U^{-1}e_1 .
 \tag{5}
\]
The right side is a primitive integer vector: applying the first row of \(U\) gives \(1\). It is exactly the coefficient vector of the form on the remaining groups after inserting the chosen \(x_1\). Thus the next flattening again has first Smith invariant \(1\). At the final group the flattening has one row. Choose its left Smith change \(U=(1)\): if a computation used \(U=(-1)\), move that sign into the first column of \(V\) to retain the same Smith row \((1,0,\ldots,0)\). The final insertion then yields the scalar \(+1\).

Concretely, in each block enumerate the coefficient tensor by (4), also using zero for unbalanced selectors. Take the free names in increasing original address order; at each step form the flattening of the **current** contracted tensor at that name, do integer Smith operations with the left and right changes recorded, select \(Ve_1\) as in (5), and replace the tensor by the contraction. This gives an explicit finite procedure with no future choice of prime and no test of unproved termination. Enumeration is finite, and every Smith computation is an ordinary finite Euclidean integer matrix algorithm. Every inserted vector supplies only the \(t_{i,s}\) of its own original name; no marked row is touched, and there is no patching of separately chosen local witnesses. In particular, a Bézout combination of the five whole determinants is **not** interpreted as a graph. Its sole role is to certify the first invariant; the successive contractions do the construction.

Apply this to each of the three (3). They have disjoint free row variables, so the resulting choices coexist. The true relative determinant in every block is \(+1\), hence the ordinary rows are a basis of the actual integral target. Moreover the physical coefficient vector at each name is primitive as a vector of integers. In fact, in a block \(B\), the actual determinant with physical coordinates has absolute value \(q^{192|B|}\), because that is the raw target's covolume and the relative determinant is \(1\). Removing \(q^{k(i)}\) from each physical row by ordinary **integer factorization of the determinant**, using the frozen grade sum, gives an integral matrix with determinant of absolute value \(1\). Each coordinate of its row \(i\) is a component of \(a_{i,s}v_{i,s}\), where \(a_{i,s}=m_{i,s}t_{i,s}\), or zero outside the block. A common divisor of the actual sheet coefficients would divide the entire stripped row and then the determinant. Thus they have gcd one. This argument does not divide a residue by a nonunit.

Consequently the single ordinary graph has the same image as the original ordinary target after reduction **in the original ambient lattice**, at every \(p^h\) (in fact at every positive integer modulus). It is stronger than pointwise separate \(p\)-local existence. It neither identifies ambient-reduced ordinary subgroups with kernels of new congruence equations nor supplies a uniform bound on the size of the chosen integers.

## 4. The integral clip is unchanged

For the fixed observed \(\{0,1\}\) sheets, retain exactly the original \(k\ge5\) names and read their two original all-\(M\) coefficients as in AP26M.3b. The only possible contributing names in the frozen roster are \(436,438,439\), regardless of the free coefficients. Their fixed rows therefore give exactly the same three \(q^5\)-scaled output rows as FJ:
\[
                  (0,2),\quad (14,0),\quad (0,-31087).
 \tag{6}
\]
Allowing each eligible named offer independently in its own sheet at the true least multiplier (2) gives axis gcds \((14,1)\). The rows in (6) generate that integral target, since the second coordinates \(2,-31087\) have gcd \(1\), and the first coordinate \(14\) is literal. Equivalently their relative minor gcd is one. Equality is ordinary before reducing and hence holds in the original clipped output at every ambient depth as well. This conclusion requires neither redefining the independent target nor switching the active words to other sheets.

There is no equality claimed for another allocation, cut or metric. In particular the Smith procedure is allowed to change the free integer coefficients and its size is uncontrolled. The raw conclusion does not provide a matching real least cost, a small simultaneous graph, or a transfer to the full equation-system family.

## Sources and exact replay

* Original raw bases and AP26J.3 stock are fixed at repository commit `d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e`: [AP26B.2 raw lattices](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md), [AP26J.3 original whole blocks](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/three-whole-original-pattern-blocks.md), [literal stock verifier](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/computations/three-original-pattern-blocks/verify.js), and [AP26M.3b original score and retained rows](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-score-cut-and-marked-row-after-a-paid-section.md). The replay reads the pinned verifier with Git and checks source SHA-256 `80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6`.
* AP27FJ, “A genuine reallocation repairs all three original uncut blocks at 2, 7 and 2221,” §§1–3, original proofs and literal coefficient file. This is the frozen assignment and mark input; the earlier AP27FH and FI examples refer to a different fixed name allocation.
* Run the attached standard-library checker as `python3 verify.py /path/to/stock-checkout`. It reads the pinned stock, reconstructs the full FJ input hash/marks, checks the old mod-5 control, computes fifteen exact signed coefficients, checks their hashes and Bézout identities, and checks the clipped target. It does not write the repository, select a new allocation, compute large Smith flattenings, or run a discovery solver.

## Editorial scope

The all-prime conclusion is equality of an ordinary integral graph with the actual raw target on all three original whole blocks, and hence equality in the original ambient reductions. Only the free coefficients may change. The same 512 names, their exact FJ block assignment, and the complete original integral rows 436, 438 and 439 remain fixed. The exact coefficient-content certificate and finite Smith-contraction algorithm establish existence of one graph; neither produces a reported small coefficient table or a matched real-price bound. In particular the previously printed FJ graph itself loses rank at 5.

## Navigation and verification

The hard geometric input is the [original FJ reallocation and its clipped marks](original-512-name-reallocation-at-two-seven-and-2221.md#3-exact-whole-uncut-rank-controls-and-the-retained-rank-two-clip). See the [independent marked-block certificate](three-primitive-relative-tensors-with-fj-clip-fixed.md) and the [exact computation README](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-all-prime-name-reallocation/README.md).
