# AP27FO. A simultaneous ordinary overlap certificate on the two original paid name rosters

Compare the immutable original AP26J.3 paid assignment
\[
  \{1,3\}\mid\{2,5,6\}\mid\{0,4,7\}
\]
with the exact **new** FJ/FM assignment
\[
  \{0,1\}\mid\{2,3,4\}\mid\{5,6,7\}.
\]
Keep all new per-name block constraints, the three actual new raw target lattices, and the original new clipped-active coefficient rows \(436\mapsto1,438\mapsto0,439\mapsto1\), meaning coefficient one there and zero everywhere else. A name is counted once if **any** of its nonzero components lies outside its own old assigned block. There is one ordinary three-block unit graph with at most **180** such names: explicit allowed row-relaxation lists have sizes \(47,76,57\), and their actual signed determinant coefficient tensors have content one. This improves the **ordinary** upper bound supplied by the actual priced FM witness, whose outside counts are \(75,147,103\) (325). It makes no claim that the 180-support graph also pays a real budget. The companion proves a universal lower of 164; the ordinary optimum is not determined by the two bounds.

## 1. Literal old and new marks and the row-by-row criterion

Use the original address \(i=a+8b+64c\) in the order \(LL,HL,LK,HK,MH,KH,MM,KM\), with literal tensor order \(a,b,c\). Put \(q=14\) and let \(k(i)\) count its \(L,M\) letters. For sheet \(s\) the original scaled offer is \(C_{i,s}=q^{k(i)}v_{i,s}\). The sitewise physical orientation is exactly \(x_A\otimes y_B\) on band \(A\) and \(y_A\otimes x_B\) on band \(B\), where \(L=(1,0),M=(0,1),H=(7,2),K_A=(2,7),K_B=(2,-31087)\). A set bit of \(s\) selects band \(B\), not a change of source name. In the actual order \(00,01,10,11\) the original local bases are
\[
 P_A=\begin{pmatrix}14&0&0&0\\0&14&0&4\\0&0&14&7\\0&0&0&14\end{pmatrix},
 \qquad
 P_B=\begin{pmatrix}196&56&98&0\\0&2&0&0\\0&0&7&0\\0&0&0&14\end{pmatrix}.
\tag{1}
\]
The replay checks the original integer changes with the actual extra column \((14,4,49,14)^{\mathsf T}\), and reconstructs and checks the signed relative directions from the literal stock. The tensor \(P_s\) has determinant \(q^{192}\); its direct sum on a new block is the genuine uncut target basis. For every named offered sheet \(s\) let
\[
    \rho_{i,s}=P_s^{-1}C_{i,s},\qquad
    m_{i,s}=\operatorname{lcm}\{\text{coordinate denominators of }\rho_{i,s}\},\qquad
    u_{i,s}=m_{i,s}\rho_{i,s}.
\tag{2}
\]
This is the necessary and sufficient raw integrality multiplier for the whole tensor, not a separately imposed site condition.

For each name let \(O_i\) be its actual old block, recovered from the nondot addresses of the original stock verifier's pay selectors. A selector also picks an old physical sheet within the old block, which is **not** what the comparison freezes. Let \(B_i\) be the actual new FJ block, pinned by all three old FJ prime role strings and the complete generated FJ coefficient digest; the exact FM graph has this same assignment. The new-by-old name count table is
\[
       \begin{pmatrix}
          54&13&61\\57&67&68\\17&112&63
       \end{pmatrix}
\tag{3}
\]
with the two ordered rosters above. Let \(I_i=O_i\cap B_i\). A graph row with coefficients \(a_{i,s}\) stays entirely inside its old block if and only if its support is contained in \(I_i\). Counting by the old selected pure sheet instead, or by the number of outside occurrences, would give a different statistic. In particular the 13 and 17 empty intersections in (3) force a change for every new unit graph, since no row of such a graph can vanish. The three fixed clipped rows actually stay in the overlaps: \(436,439\) are in the old \(\{1,3\}\), while \(438\) is in old \(\{0,4,7\}\).

## 2. Simultaneous two-prime seat floor, before the outside-prime test

The 119 lower here is an independent exact preliminary check; the companion's actual 2221 constraints strengthen it. In any ordinary new unit graph, divide the **integer ambient** determinant row by row by its original \(q^{k(i)}\). These common row factors account for the entire target determinant \(q^{192|B|}\), because the frozen grade sums are \(384,576,576\). Thus the normalized original row matrix on any block has determinant \(+1\) or \(-1\), and is a unit at both 2 and 7. At each of these primes its allowed literal component has one nonzero normalized coordinate, the original residue seat. In a determinant term nonzero modulo the prime, select the single physical sheet that supplies the term from each name, of necessity with unit coefficient. That original raw component is then integral at the selected prime, even without the coefficient. The selected pure square matrix uses all actual seats exactly once, so its normalized determinant is also a unit. Its relative raw determinant has valuation zero by the same grade factorization. Therefore each of the selected pure rows has least relative valuation **zero**, not merely nonnegative. This step uses the full target and all names, and does not divide a residue by a nonunit.

This gives a pair of honest prime pivot selections in the **same graph**, possibly with different selected sheets for a name. Any name selected outside \(I_i\) by either prime is necessarily counted in that very graph: the selected original coefficient is nonzero. The union of the two sets of outside pivots is therefore a lower bound for its outside-name count. Per prime no pivot sits on a different physical sheet from the forced row of a clipped-active name.

The two seats, after undoing their true physical transposes only for indexing, use bits \(1_{\{M,K\}}\) and \(1_{\{M,H\}}\) with the first name letter as the little-endian bit. Write their site labels \(r,c\in\{0,1,2,3\}\); \(r\bmod2=\lfloor c/2\rfloor\) gives the common middle label \(g\) at that site. The three site labels give eight disjoint chambers. Each chamber and prime has precisely eight residues and each residue supplies \(|B|\) names to each new block. There is no cross-chamber seat coupling: a name's normalized residue inside its chamber is fixed and one selected sheet uses exactly one of that residue's seats. The exact replay directly checks these data for the physical tensors and calculates each whole relative least valuation from (2). For each residue it enumerates all permutations assigning its names to the distinct physical sheet seats. It rejects nonzero surplus and any violation of the prescribed active row. Taking the finite products of these exact permutations within a chamber gives the possible outside-name subsets independently at the two primes. Taking **all unions**, not a separately optimized selected row count, gives
\[
\begin{array}{c|c|r|r|r}
 B&\begin{gathered}\text{eight true}\\\text{chamber minima}\end{gathered}&
   \min|\text{union}|&\begin{gathered}\text{mandatory in}\\\text{every union}\end{gathered}&\begin{gathered}\text{number of}\\\text{minimum masks}\end{gathered}\\ \hline
 \{0,1\}&5,8,2,4,2,4,4,4&33&33&1\\
 \{2,3,4\}&4,10,6,5,1,6,6,6&44&39&32\\
 \{5,6,7\}&6,7,5,5,1,5,7,6&42&42&1
\end{array}
\tag{4}
\]
The mandatory count is from intersecting all unions, not just minimum ones. The arithmetic lower \(33+44+42=119\) is valid for one actual ordinary graph. It does not show that any of its minimum masks can pass another prime or the real price test.

## 3. Exact content-one with only 180 address permissions

For each new block \(B\) take the literal allowed-change set \(M_B\) printed in the checker. A free name \(i\) is permitted all occurrences in its new block if \(i\in M_B\), and only \(I_i\) if \(i\notin M_B\). None of the three marked names belongs to a permission set. On an allowed occurrence take integer multiplier coordinate \(t_{i,s}\), so the coefficient is \(m_{i,s}t_{i,s}\) and the true relative contribution is \(t_{i,s}u_{i,s}\). For a marked row keep its actual existing coefficient vector, with no free parameter. In each block the determinant \(F_B\) of the resulting true relative square matrix is multilinear in the disjoint coordinate groups of the free names.

Each checked pure selector picks one allowed original occurrence per free name and the literal singleton for each fixed name. It selects \(64\) rows on each physical sheet, and selects no removed sheet on any protected name. Its determinant
\[
 d_B(\sigma)=(-1)^{\#\{i<j:\sigma(i)>\sigma(j)\}}
       \prod_{s\in B}\det\bigl[u_{i,s}\bigr]_{i:\sigma(i)=s}
\tag{5}
\]
is the coefficient of its actual different monomial in \(F_B\). The three fixed rows have \(m_{i,s}=1\) on their marked sheets, so (5) uses their unchanged integer values. All factors in (5) are evaluated by signed exact fraction-free elimination; row order in each factor is original address order. The exact data are:
\[
 \begin{array}{c|r|c|c}
 B&|M_B|&\text{signed coefficient magnitudes, decimal digits}&\gcd\\ \hline
 \{0,1\}&47&674,556,580,599&1\\
 \{2,3,4\}&76&1024,919,892,949,839&1\\
 \{5,6,7\}&57&1051,821,833,922,916,894&1
 \end{array}
\tag{6}
\]
The replay checks every signed coefficient hash and its exact integer gcd chain. Selecting at some primes was only a discovery heuristic to get small witnesses for content; neither the number of tested primes nor the solver supplies the conclusion. Since the selected coefficients are a subset of the true integer coefficient tensor and have gcd one, the full tensor has content one regardless of every unseen coefficient.

Apply the original FL contraction separately to each true multilinear determinant \(F_B\). Flatten along the next free name: the integer matrix of its coordinate group against the remaining tensor slots has first Smith invariant one. A literal integer vector in the coordinate group sends this matrix to a primitive vector: if \(UAV\) has first Smith entry one, insert \(Ve_1\) to obtain \(U^{-1}e_1\). This makes the remaining scalar form primitive after insertion. Iterating over names ends at scalar \(+1\), allowing a sign in the last insertion. Every insertion changes only that free name's allowed integer multiplier coordinates and none of the three fixed marks. This is a finite ordinary construction on the actual assigned supports; a Bézout sum of the displayed whole determinants is **not** treated as a graph. The three blocks' variables are disjoint, so these existence conclusions combine into a single graph with signed relative determinant \(+1\) everywhere. Raw membership holds in the original direct sum; in particular this certifies equality at every ambient integer modulus. The graph's actual integer coefficient rows are primitive as well: removing the original \(q^{k(i)}\) factors gives an integral normalized matrix of determinant one, so a common divisor of the coefficients at a name would divide that matrix's entire row and determinant.

This graph has no outside component at any name not in a permission set, hence has at most \(47+76+57=180\) actual counted names. Some permitted names could end up entirely inside their old blocks. This is an upper bound, not a claim that the certificate forces all 180 moves. It also supplies no measured coefficient size or Gram payment on these narrower supports. In particular it does not replace the priced unit graph of FM: independently reading those 512 actual source coefficient rows, using precisely the statistic in §1, gives outside counts \(75,147,103\), totaling 325.

On the observed new pair the unchanged \(k\ge5\), all-\(M\) restriction has exactly the three original nonzero possible contributors \(436,438,439\); the replay computes this from the literal offers on the frozen roster. Their rows are still \((0,2),(14,0),(0,-31087)\) in units \(q^5\). The independent axis gcds computed with the genuine least multipliers remain \((14,1)\); the actual relative minor gcd is one. Thus this same graph attains the exact independent integral rank-two clip, with no rank relaxation, new marked target or separate fresh congruence solve.

**Exact sources and replay.** Immutable stock d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e: AP26B.2 *An all-prime section and a source projection obstruction*, blob d3a3cbd4ea24442d41150b1c4bb25a86b048d51e; AP26J.3 *Three whole original pattern blocks*, blob fe1ed7439364d72ce999888a911966b888101cc3, and its original coefficient/stock verifier SHA-256 80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6; AP26M.3b *A score cut and marked row after a paid section*, blob 5f42256355311fb1d961c181117e733cfce37af9. The accepted FJ primary a1093ab7fff559bbc87ee7269f2672a7e595765f15ca2893ffb5c2bca69797b6 and its literal prior coefficient file ce8ed15a8c57fc73c51d67399c4f5d02d8f1f291ac40d08a01e54f1c4f17db27 fix the exact **new** allocation; the FL same-roster existence checker 17b3ff903571c1628cbb37b94a00a7a8f1ce4b5dd58f01ffe3f54b2cdb57db19 supplies the elementary multilinear contraction. FM actual paid graph proof 59633d0edef654c10c6d73f6d11dbf361ed47747b09711ca52fb2197e85d4adf, literal 15,115-byte coefficient file ef16d32ed4aff7b7bc73b7025740701ad1e3395364fa4f26c955ef629ab123c4, supplies the separate paid upper. The standard-library FO replay takes the immutable stock checkout path and that exact FM coefficient file (or a hyphen for stdin). The displayed ordinary support certificate itself is fully contained in the replay and its finite exact determinants; no optimizer, new metric, fresh congruence identification, manuscript build or repository write is needed.

## Scope and navigation

The permitted list is an upper bound on the number of changed names for some ordinary integral graph. It does not assert that every permitted row changes, or that the resulting integer graph comes with measured coefficients or pays the original real budget. The integral clip is unchanged on that same graph. The 325-address paid FM witness is a different, actual priced graph on the same roster.

See the [native support lower and equality constraints](the-marked-old-support-rank-debit-on-the-new-paid-roster.md), [the exact FL integer construction used here](one-integral-basis-on-the-frozen-original-reallocation.md#3-from-content-one-to-a-single-actual-integer-graph), [the original physical raw targets](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md#1-the-actual-two-physical-bands), and the [exact replays and unchanged input paths](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-paid-roster-overlap/README.md).
