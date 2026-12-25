# AP27FH. Exactly six choices of the two original marked sheets admit an exact clip

Keep the original AP26J.3 rank-one array of all 512 names exactly once, their true physical sheets and raw lattices, and whole blocks of sizes \(2,3,3\). On the two-sheet block impose the unchanged AP26M.3b score cut \(k\ge5\) and its two literal all-\(M\) reads. The comparison target is the **newly assigned independently admissible pure target**, not a prescribed \(q^5\mathbb Z^2\) on every observation. With uncut exactness at \(2,7\) on the whole allocation and a rank-two independently admissible clip, the feasible unordered observed pairs are exactly the six pairs in \(\{0,1,2,4\}\). A single pure integral allocation of the 512 names provides all six successes, and its clipped output is the literal integral pure target. The all-prime uncut and real-payment comparisons are not asserted.

## 1. Literal names, unit terms, and the active roster

Use the original AP26B.2 local raw lattices, \(q=14\) and local name order \(LL,HL,LK,HK,MH,KH,MM,KM\) of AP26J.3. An address \(i=a+8b+64c\) uses three ordered local names. Its graph coefficient on sheet \(s\) multiplies the actual column \(q^{k(i)}v_{i,s}\); \(k(i)\) is the original number of \(L,M\) letters. Sheet \(s\) uses the literal band \(\mathsf B\) at each set bit, \(\mathsf A\) otherwise. With \(L=(1,0),M=(0,1),H=(7,2),K_A=(2,7),K_B=(2,-31087)\), a local name \(xy\) reads \(x_A\otimes y_B\) on \(\mathsf A\), \(y_A\otimes x_B\) on \(\mathsf B\). This permutes physical positions, not the ordered name. The local Hermite bases reconstructed from the old diagonal raw lattices and \((14,4,49,14)^{\mathsf T}\) are
\[
 P_A=\begin{pmatrix}14&0&0&0\\0&14&0&4\\0&0&14&7\\0&0&0&14\end{pmatrix},
 \qquad
 P_B=\begin{pmatrix}196&56&98&0\\0&2&0&0\\0&0&7&0\\0&0&0&14\end{pmatrix}.
\]
Their indices are \(q^4\), so the genuine tensor raw lattice on each sheet has index \(q^{192}\).

We need the all-block charge, not just independently available clipped columns. For any allocation exact at \(2,7\), generic rank and the use of all 512 names give exactly \(64|B|\) names to each physical block \(B\). Factoring \(q^{k(i)}\) out of every actual row of the graph gives an integral normalized ambient matrix \(G_B\), with
\[
 v_p(\det G_B)=192|B|-\sum_{i\text{ assigned }B}k(i)\ge0
                       \quad(p=2,7).
\]
The right sides sum to zero (the eight local \(k\)'s sum to \(8\)). Thus every block has the forced charge, and every normalized \(G_B\) is a unit at both primes. Undoing only the physical swaps in the **indexing** of residues gives each original name one row \(r(i)\) mod \(2\) and one column \(c(i)\) mod \(7\) on every sheet. Their little-endian letter bits are \(1_{M,K}\) and \(1_{M,H}\), respectively. A normalized basis on an observed pair must therefore fill exactly the two seats for each residue, one per sheet; in particular each residue in either test has exactly two assigned names. In any unit term at \(p\), a selected component has unit coefficient and nonnegative raw surplus. The sum of the actual residue weights over each sheet is \(192\) (sum \(4\) on four local coordinates, tensored three times); the forced block charge makes the total selected surplus zero. Thus every selected component has surplus zero at its pivot prime. This is the actual determinant argument of FF, and does not assume factorwise membership, an unmixed graph, or a uniquely chosen pivot term.

The literal local surplus table \((\delta_2,\delta_7)\) is
\[
\begin{array}{c|c|c|c|c}
 &r&c&A&B\\ \hline
 LL&0&0&(1,1)&(0,0)\\
 HL&0&1&(0,0)&(-1,1)\\
 LK&2&0&(0,0)&(1,-1)\\
 HK&2&1&(-1,-1)&(0,0)\\
 MH&1&3&(1,-1)&(0,0)\\
 KH&1&2&(0,0)&(-1,-1)\\
 MM&3&3&(0,0)&(1,1)\\
 KM&3&2&(-1,1)&(0,0)
\end{array}
\]
It follows by applying \(P_A^{-1},P_B^{-1}\) to the literal local \(q^k\) tensors. For each physical whole tensor the surpluses add. Hence the least pure multiplier is \(m_{i,s}=2^{(-\delta_2)_+}7^{(-\delta_7)_+}\), verified below also independently from denominators on the full scored columns. There are no other multiplier primes in the target bases. Every actual graph coefficient on that sheet is divisible by this \(m_{i,s}\).

The unchanged AP26M.3b scalar patch and physical swaps give \(k\ge5\) on all original sheets. The all-\(M\) reading is literal coefficient 63; a letter \(L\) kills it and a surviving \(KH\) has too few low letters. The seven possible nonzero names are therefore
\[
 \begin{array}{c|c|c}
   \text{type}&\text{active site }j=0,1,2&\text{address}\\\hline
   \mathsf H& MH\text{ at }j,\ MM\text{ elsewhere}&436,422,310\\
   \mathsf K& KM\text{ at }j,\ MM\text{ elsewhere}&439,446,502\\
   \mathsf T& MM\text{ everywhere}&438 .
 \end{array}
\]
For \(w\) the Hamming weight of \(s\) and \(\chi=1\) if site \(j\) is set in \(s\), their exact whole surpluses and unmultiplied scores in units of \(q^5\) are
\[
 \begin{array}{c|c|c}
 &(\delta_2,\delta_7)&\text{read}\\\hline
 \mathsf T&(w,w)&14\\
 \mathsf H_j&(w+1-2\chi,\ w-1)&2\\
 \mathsf K_j&(w-1,\ w+1-2\chi)&7 \text{ if }\chi=0,\quad -31087 \text{ if }\chi=1 .
 \end{array}                                                    \tag{1}
\]
The extra \(q\) on \(\mathsf T\) is retained. Thus \(\mathsf T\) can be assigned only when sheet 0 belongs to the observed pair; \(\mathsf H_j\) needs its own singleton \(2^j\) already at \(2\), and \(\mathsf K_j\) needs it at \(7\). Even when the other prime could pivot elsewhere, no nonspecial sheet can substitute for the required one. On sheet 0 the independently admissible read of every assigned active name is \(14q^5\) in magnitude: \(\mathsf T\) needs no multiplier, \(\mathsf H_j\) needs \(7\), \(\mathsf K_j\) needs \(2\). On each nonzero sheet all three kinds have multiplier one. These statements concern the seven scored names; they do not assign unrelated names a pivot.

## 2. Necessity and the exact local marked consequences

Put \(\mathcal S=\{0,1,2,4\}\). A pair outside \(\binom{\mathcal S}{2}\) either has no member of \(\mathcal S\), only 0 from \(\mathcal S\), or only one singleton from \(\mathcal S\). Their counts are \(6,4,12\).
* With neither special sheet there is no nonzero marked name and no rank-two target.
* With only 0 there can be only \(\mathsf T\). Its two admissible pure occurrences have independent axes and multiplier one. If it is assigned, its sole graph line cannot fill them. If none is assigned the independent target is not rank two. In the actual uncut-exact case the sheet-0 seat would force \(\mathsf T\), as verified below.
* With only singleton \(2^j\) there can be only \(\mathsf H_j,\mathsf K_j\). With one present, its two independent occurrences again outnumber its one line. With both, the independent target is \(q^5\mathbb Z^2\), since the multipliers are one on **both** nonzero sheets and each has a 2 and an odd \(K\)-read. One actual graph row has both coordinates even, the other both divisible by 7. Their determinant is a multiple of \(2\cdot7\) (or they are rank-deficient); at either prime they cannot fill the genuine target. This deficit is visible at ambient \(p^6\) for \(p=2,7\). The rank-one \(\mathsf T\) obstruction when it is the only name has its initial ambient detection at \(p^7\). Normalizing by the genuine powers here is just shifting the ambient depth.

There are sixteen odd-distance pairs: exactly the three \(0\)–singleton pairs can succeed. Of the twelve even-distance pairs, exactly the three pairs of distinct singletons can succeed. The parity obstruction is not an all-odd statement. It is the true seat and multiplier obstruction just proved for the pairs with insufficient special sheets.

We can also recover the exact scored-roster necessity on the feasible pairs, and the relation between their uncut seat tests and clipped tests. The residue \(r=63\) can use only \(MM,KM\) at every factor. For such a tuple its \(2\)-surplus is \(w-\#KM\). Similarly the residue \(c=63\) can use only \(MM,MH\), with \(7\)-surplus \(w-\#MH\). These identities follow from the literal table on each site, including the swap. Thus \(r=63\) on sheet 0 forces \(\mathsf T\), and \(r=63\) on a singleton needs exactly one \(\mathsf K\). Likewise \(c=63\) on 0 forces \(\mathsf T\), and on a singleton needs exactly one \(\mathsf H\). Combining with (1) gives the following, regardless of other extra geometric seats or allowable companion coefficients.

For \(\{0,2^j\}\), all three \(\mathsf T,\mathsf H_j,\mathsf K_j\) are forced. Each has only its true common zero-surplus sheet for unit pivots at both primes (sheet 0 for \(\mathsf T\), singleton for \(\mathsf H_j,\mathsf K_j\)). Thus the actual graph coefficients \(\alpha_T\) on 0 and \(\beta_H,\beta_K\) on the singleton are units at \(2,7\). The true independent target is \(q^5(14\mathbb Z\oplus\mathbb Z)\) in sheet order \(0,2^j\). In this target's coordinates the three graph columns are
\[
  (\alpha_T,14\beta_T),\quad(\alpha_H/7,2\beta_H),\quad
                    (\alpha_K/2,-31087\beta_K).
\]
The two quotients are integers by actual raw multipliers. At \(2\), use the first and third columns of this list; at \(7\), use the first and second. This proves automatic clipped equality at \(2,7\) for every genuine uncut-exact graph on this odd pair. It does not claim that every such graph is integrally exact after clipping at other primes.

For two distinct singletons \(\{2^i,2^j\}\), both \(\mathsf K_i,\mathsf K_j\) are forced to fill the two \(r=63\) seats; both \(\mathsf H_i,\mathsf H_j\) are forced by the two \(c=63\) seats. No other active name can be assigned. The true independent target is \(q^5\mathbb Z^2\). After factoring \(q^5\), at \(2\) only the \(\mathsf K\) columns can contribute and their \(2\times2\) matrix is exactly the normalized uncut \(r=63\) block. At \(7\) only the \(\mathsf H\) columns can contribute and their matrix is exactly the normalized uncut \(c=63\) block. Indeed both physical bands leave the all-\(M\) coordinate fixed, and on the corresponding rows it is their unique nonzero coordinate modulo the relevant prime. The raw scalar reductions are of these literal matrices, not of chosen independent offers. Thus full clipped rank at the effective first digit at \(2\) and \(7\) is **equivalent** to invertibility of the corresponding normalized seat block, and follows from uncut exactness. All actual higher depths at those primes follow by a \(p\)-unit determinant, using the same ambient injection by \(q^5\). This does not insist on pure \(\mathsf K\) or \(\mathsf H\) pivots for an arbitrary graph at both primes.

## 3. One complete integral allocation supplies all six successes

Here no global fit is deduced from a local clipped check. In \(\mathsf A\) put the four actual local names
\[
           \{HL,LK,KH,MM\};
 \qquad\text{in }\mathsf B\text{ put }\{LL,HK,MH,KM\}.
\]
The two lists partition the eight original names. Each list has actual zero surplus at both primes and gives its four literal residue seats exactly once at both primes, as is visible in the table. On sheet \(s\) take the Cartesian product of the three named lists selected by its **physical** bits, and place all its 64 ordered names purely there with coefficient \(1\). These eight rosters partition the exact 512 names once. Each true local graph is raw-contained and spans with unit relative determinant at \(2,7\); its actual integral tensor sheet map has exactly the same property. Equivalently, on each sheet its normalized ambient \(64\)-matrix is a permutation of leading unit entries at both primes and the actual total \(k\) is \(192\), since each four-name local list has total \(4\). Thus every sheet reaches its true uncut raw target at both primes separately, before any grouping. Consequently any choice of the observed pair from \(\mathcal S\), and **any partition of the remaining six physical sheets into two triples**, gives the required complete block allocation. It has one integral line per original ordered name, supported in its assigned whole block. The scalar two-endpoint cuts still agree on the transported occurrences as in AP26B/26M: only the named row read is being moved to another actual sheet pair.

In this allocation the active names on sheet 0 are just \(\mathsf T\), and on a singleton \(2^j\) just \(\mathsf H_j,\mathsf K_j\). Hence for \(\{0,2^j\}\) the pure graph reads \((14,0),(0,2),(0,-31087)\) in units of \(q^5\), and gives exactly the independent pure subgroup \(14\mathbb Z\oplus\mathbb Z\). For two singletons it reads two independent pairs \(2,-31087\) on the two axes and gives exactly \(\mathbb Z^2\) in those units. The cross-sheet independent \(K\)-reads on the other singleton are \(7\), with true multiplier one, and do not change either gcd. These are exact **integral clipped** equalities, hence all ordinary reductions of the clip agree. The **uncut** claim is only at \(2,7\); no all-prime uncut or real budget result is deduced.

**Exact sources and check scope.** Immutable stock \(d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e\): AP26B.2 `an-all-prime-section-and-a-source-projection-obstruction.md` blob `d3a3cbd4ea24442d41150b1c4bb25a86b048d51e` §§1–3 (literal physical bands, raw bases, signed normalized targets); AP26J.3 `three-whole-original-pattern-blocks.md` blob `fe1ed7439364d72ce999888a911966b888101cc3` (ordering, three actual block sizes); AP26M.3b `a-score-cut-and-marked-row-after-a-paid-section.md` blob `5f42256355311fb1d961c181117e733cfce37af9` (literal independently available target after the original score and physical all-\(M\) read). FF primary `7413931917b96cf60ca7bf6416162628987feba0590daec2c125ced64f34605b` §§1–3 provides the whole tensor charge and zero-unit pivot argument, on the old observed adjacent pair; here that argument uses only the other blocks' exactness, not their old name assignments. The independent exact controls reconstruct the original generators’ Hermite bases, whole tensor seats, required scored multipliers, full eight sheet maps and all pair classes; no new model, threshold, principal norm or prime-wise chosen source rows.


## Scope of the classification

The six pairs are the unordered pairs of distinct sheets from \(\{0,1,2,4\}\). The independent clipped target is formed **after assigning the names** from the actual raw multipliers of their separate occurrences. In particular a pair containing sheet \(0\) and a singleton has target \(q^5(14\mathbb Z\oplus\mathbb Z)\) in that order; two singleton sheets have target \(q^5\mathbb Z^2\). The pure Cartesian graph realizes the actual clipped lattice over the integers. Its **uncut** claim is only at \(2\) and \(7\), not at all primes and not under a real budget. This does not revise the no-go for the distinct observed pair \(\{1,3\}\).

[Companion: two complete original graph rosters](two-complete-original-graph-rosters-for-permitted-clipped-pairs.md).


## Navigation and verification

- [AP26B.2: literal paired raw lattices](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md#1-the-actual-two-physical-bands), [AP26J.3: the complete physical block and exact arrays](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/three-whole-original-pattern-blocks.md#exact-integral-witnesses-and-common-real-budget), and [AP26M.3b: the original score and all-M read](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-score-cut-and-marked-row-after-a-paid-section.md#the-two-literal-restrictions).
- [Exact replay instructions and transcripts](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-clipped-sheet-pair-classification/README.md).
