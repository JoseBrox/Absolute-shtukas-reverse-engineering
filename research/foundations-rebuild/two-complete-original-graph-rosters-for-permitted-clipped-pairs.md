# AP27FH. Complete original graph rosters for the even and odd permitted clipped pairs

On the exact AP26J.3 rank-one array, keep all 512 names exactly once, one integral line per name, and a partition into whole physical sheet blocks of sizes 2, 3, 3. Require all three uncropped raw blocks to be exact at \(2\) and \(7\). On the two-sheet block keep the AP26M.3b literal \(k\ge5\) score and its original all-\(M\) coefficient on both sheets. Compare with the **independently admissible clipped target of the chosen block roster**, which must have rank two. This companion supplies two full independent selectors and literal integer graphs: the even-distance pair \(\{1,2\}\) and the odd-distance pair \(\{0,1\}\). Their unclipped graphs are exact at the two asserted primes on all three original targets, and their clipped graphs are exact **over the integers**, with respective independent targets \(q^5\mathbb Z^2\) and \(q^5(14\mathbb Z\oplus\mathbb Z)\), \(q=14\). A separate direct check of the pure Cartesian allocation and all 28 observed pairs corroborates the main classification: precisely the six pairs contained in \(\{0,1,2,4\}\) permit this two-prime uncut and integral clipped comparison. No uncut all-prime guarantee or real price is asserted.

## 1. Physical targets and the zero-surplus necessity

Use the original address \(i=a+8b+64c\) in the exact local order \(LL,HL,LK,HK,MH,KH,MM,KM\). Every sheet has the literal original ambient vector \(C_{i,s}=q^{k(i)}v_{i,s}\), where \(k(i)\) counts the \(L,M\) letters among the six original letters. On local band \(A\), in the physical coordinate order \(00,01,10,11\), the vector of the ordered local pair \(xy\) is \(x_A\otimes y_B\); on band \(B\), it is \(y_A\otimes x_B\). These are the AP26B letters
\[
 L=(1,0),\qquad M=(0,1),\qquad H=(7,2),\qquad K_A=(2,7),\quad K_B=(2,-31087).
\]
The three bit positions of the physical sheet number select the corresponding bands. There is no swap of source names. The local raw bases, in the same ambient coordinates, are
\[
 P_A=\begin{pmatrix}14&0&0&0\\0&14&0&4\\0&0&14&7\\0&0&0&14\end{pmatrix},
 \qquad
 P_B=\begin{pmatrix}196&56&98&0\\0&2&0&0\\0&0&7&0\\0&0&0&14\end{pmatrix}.
 \tag{1}
\]
The checker uses integer identities with \(u=(14,4,49,14)^{\mathsf T}\), the original extra raw column, to verify both inclusions of the two literal raw lattices in (1). Tensor three coordinates of (1) to obtain the original \(64\)-dimensional physical lattice on each sheet; direct-sum the appropriate sheets for each actual whole block. The determinant power of that sheet basis is \(q^{192}\). Let \(m_{i,s}\) be the actual least integral multiplier of the whole offer \(C_{i,s}\) in this basis. It is the least common denominator of its full tensor target coordinates, not a separately imposed factorwise raw condition.

If all three blocks are exact at \(2,7\), then each has \(64|B|\) assigned names by the rank count and the use of every one of the 512 names. In the corresponding square graph, divide each ambient graph row by its original \(q^{k(i)}\), leaving an integral matrix \(G_B\). At either \(p=2\) or \(7\),
\[
 v_p(\det G_B)=192|B|-\sum_{i\text{ assigned to }B}k(i)\ \ge0 .
 \tag{2}
\]
The sum of all 512 grades is \(1536=192\cdot8\), so equality holds in (2) on every block and \(\det G_B\) is a unit at both primes. For either prime every \(v_{i,s}\) has just one nonzero normalized residue coordinate, computed in its true physical orientation. A nonzero determinant term modulo that prime selects exactly one sheet per name and fills all its actual residue seats (one for each coordinate of each sheet). The selected coefficient is a unit; thus \(C_{i,s}\) itself is integral in the \(p\)-local target. Keeping only those selected pure normalized vectors still gives a unit ambient determinant. For the actual \(q^{k(i)}v_{i,s}\), its relative determinant valuation is zero by (2). Factoring out the least \(p\)-valuation of each pure relative column now shows every selected column must have least valuation zero. This argument makes the necessity independently at each prime, with **no assumption of a common pivot sheet**.

The original score and marked row are those of AP26M.3b on its fixed rank-one scalar patch. In particular both of its readings use the literal original all-\(M\) row, index 63; the physical swaps leave that index unchanged. In its \(q^5\) units, write \(T=438\) for the all-\(MM\) name, and \(M_j,K_j\) for the names with \(MH,KM\) at the site whose singleton sheet is \(j\in\{1,2,4\}\) and \(MM\) elsewhere. The subscript \(j\) in these labels is the **physical bit value**, not an address. The original addresses are
\[
       (M_1,K_1)=(436,439),\quad
       (M_2,K_2)=(422,446),\quad
       (M_4,K_4)=(310,502).
\]
The genuine pure readings without the least raw multiplier are \(14\) for \(T\), \(2\) for each \(M_j\), and \(-31087\) or \(7\) for \(K_j\) according as \(s\) has or does not have bit \(j\). There are no other nonzero readings under the original \(k\ge5\) cut. Direct inversion of (1), including the exact \(q^{k(i)}\), gives the following eight-sheet zero-surplus lists:
\[
\begin{array}{c|c|c}
 \text{scored name}&p=2&p=7\\ \hline
 T&\{0\}&\{0\}\\
 M_j&\{j\}&\{1,2,4\}\\
 K_j&\{1,2,4\}&\{j\}
\end{array}                                                    \tag{3}
\]
On every sheet of weight at least two, each of these seven pure offers has actual \(m_{i,s}=1\). On sheet 0, the actual multipliers of \(T,M_j,K_j\) are respectively \(1,7,2\); at sheet \(j\), their multipliers are all 1. These assertions can also be found by adding the local minimum valuations: \(MM\) adds \((0,0)\) on \(A\) and \((1,1)\) on \(B\), \(MH\) adds \((1,-1)\) on \(A\) and \((0,0)\) on \(B\), and \(KM\) adds \((-1,1)\) on \(A\) and \((0,0)\) on \(B\). The rank-two target in a pair of physical sheets is calculated by taking the coordinatewise gcd of **actual independently admissible** pure readings: each listed raw reading must first be multiplied by the correct \(m_{i,s}\).

As a hostile check on (3), a pair of two sheets of weight at least two has no scored nonzero contributor under (2); adding sheet 0 to a sheet of weight at least two permits only \(T\), whose one line cannot fill rank two. For a singleton \(j\) paired with a sheet of weight at least two, only \(M_j,K_j\) can be present. If \(K_j\) is absent there is at most one graph line. If present, both independently admissible axis gcds in \(q^5\) units are odd, because \(K_j\) is raw-primitive on both sheets and both its values are odd. At most its one line can contribute modulo 2 after normalization by those actual gcds; \(M_j\) has even readings on both sheets. Thus the whole graph cannot generate the independent clipped target. This checks all 22 excluded pairs without identifying unlike target normalizations. In particular the odd pair \(\{0,j\}\) is **not** in the parity obstruction: its alternates \(M_j,K_j\) on sheet 0 have minimum pure readings \(14,14\), not \(2,7\).

## 2. Two full literal rosters and their graph coefficients

The checker contains four exact length-512 digit strings, in increasing original address order. Each pair of strings prescribes the sheets carrying the unit graph role at primes \(2\) and \(7\) respectively. The two partitions (ordered by displayed block) are
\[
 \{1,2\}\mid\{0,3,4\}\mid\{5,6,7\},
 \qquad
 \{0,1\}\mid\{2,3,4\}\mid\{5,6,7\}.
 \tag{4}
\]
For each name the two roles are in the same assigned block; within that block let an unused component be zero. On a used component \(s\), use the first integer \(m_{i,s}t\), tested at \(t=1,\ldots,14\), whose two ordinary residues are 1 for the selected prime role and 0 otherwise. Such a choice exists in these rosters: a required unit role has least valuation zero at its prime and the other congruence is compatible with the exact multiplier. If the role is the same at both primes, \(m_{i,s}=1\) and this rule gives its coefficient 1. The two explicit exceptions in the even pair are \(K_1=(8,7)\) and \(K_2=(7,8)\) in sheet order \(1,2\), which have exactly the selected ordinary residues and are independently raw-contained. This rule and the four embedded strings determine the **actual integer graph coefficients of all 512 names** in either witness, not merely a modular matrix or a separate graph ranked at each prime.

For every block and both primes the replay checks actual normalized residue seats, exact \(K_B=192|B|\), and raw membership of each literal component via (1). It separately inverts the true paired target bases at rational precision before reducing the completed integer relative matrices and verifies full ranks \(128,192,192\) at both primes in both witnesses. Thus each one ordinary integer graph has the promised **uncut** equality on the two actual localized raw lattices at \(2,7\); its ordinary ambient images agree at every fixed depth at those primes. The assertions do not concern a fresh modular solve. The exact enumeration only needed to discover the four arrays; the verification uses neither a solver nor a search limit.

In the even pair in (4), the four scored nonzero contributors \(M_2,M_1,K_1,K_2\) give the following true clipped vectors after dividing by \(q^5\):
\[
        (0,2),\quad (2,0),\quad (-248696,49),\quad (49,-248696).
 \tag{5}
\]
The two \(M\) names supply \(2\mathbb Z^2\) and the other two vectors supply distinct unit axes modulo 2, so the graph equals \(\mathbb Z^2\) in these units. The independent target is precisely that same \(\mathbb Z^2\), since the least pure multipliers here are all 1 and the per-axis gcds are 1.

In the odd pair in (4) the scored names \(M_1,T,K_1\) give
\[
                           (0,2),\quad(14,0),\quad(0,-31087).
 \tag{6}
\]
The independent axis gcds are \(14\) and \(1\), by the actual \(7,2\) sheet-zero multipliers on \(M_1,K_1\) mentioned after (3). The graph equals that target by \(\gcd(2,31087)=1\). This checks the observed pair on the literal **changed** allocation, not on the independent target of a previously assigned block or on a common rescaled row. As a secondary check the replay computes the gcd of every \(2\)-minor of (5) and of (6), relative to the correct independent axis bases; both results are 1.

## 3. Independent corroboration of the six positive pairs

The pure Cartesian construction assigns \(HL,LK,KH,MM\) to \(A\) and \(LL,HK,MH,KM\) to \(B\) at each site. This partitions the 512 addresses by physical sheets; each pure chosen direction has both surpluses zero, even before taking the product. Each band has four distinct seats at both primes, and its assigned local grades sum to \(4\). Thus each sheet has all \(64\) physical seats filled at both primes and aggregate grade \(192\); it is an actual pure localized basis at \(2,7\). Group those eight pure rosters into any desired whole blocks. On sheet 0 the only scored output is \(T\), with pure generator \(14q^5\), and on each singleton \(j\), its \(M_j,K_j\) generate \(q^5\mathbb Z\). Two singleton sheets have independent axis factors \((1,1)\), and a pair of sheet 0 and a singleton has independent factors \((14,1)\) by the true nonpreferred multipliers in (3). Thus this one rule verifies all six positive pairs. The two independently discovered mixed-partition witnesses in §2 corroborate the conclusion without relying on this rule or choosing new physical coordinates. The 22 exclusions in §1 and these six positive pairs are a classification only at the two asserted uncut primes, and with the original clipped **own-roster** target. In particular they neither claim an uncut all-prime repair nor inherit a real budget for the new allocations. The original FF block \(\{1,3\}\) remains in the excluded class.

**Pins and exact replay.** Use immutable source commit d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e for [original AP26B raw lattices](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md), [AP26J.3 actual selectors and three whole blocks](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/three-whole-original-pattern-blocks.md), [original stock verifier](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/computations/three-original-pattern-blocks/verify.js) (SHA-256 80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6), and [AP26M.3b's physical score and marked row](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-score-cut-and-marked-row-after-a-paid-section.md). AP27FF's independently verified private main has exact SHA-256 7413931917b96cf60ca7bf6416162628987feba0590daec2c125ced64f34605b. The accompanying Python standard-library exact verifier uses a read-only stock checkout path as its argument and reconstructs the physical tensor columns, four chosen role arrays' graphs, actual raw target blocks and all 28 scoped pair classifications. The two witnesses' complete sorted integer-coefficient data are individually hashed in the transcript. No projected or normalized matrix is silently substituted for the actual uncut equality test.


## Scope of the witnesses

Both selectors are complete 512-name ordinary integer graphs with fixed \(2,3,3\) whole physical blocks. The clipped lattices are computed from the independently admissible pure occurrences on **each newly assigned roster**. Sheet \(0\) has the extra factor \(14\) in its clipped axis. The ordinary clipped equalities do not assert uncut equality outside \(2,7\), nor a real-price comparison.

[Primary: the six-pair classification and the global pure allocation](six-marked-sheet-pairs-and-the-global-pure-roster.md).


## Navigation and verification

- [AP26B.2: literal paired raw lattices](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md#1-the-actual-two-physical-bands), [AP26J.3: the complete physical block and exact arrays](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/three-whole-original-pattern-blocks.md#exact-integral-witnesses-and-common-real-budget), and [AP26M.3b: the original score and all-M read](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-score-cut-and-marked-row-after-a-paid-section.md#the-two-literal-restrictions).
- [Exact replay instructions and transcripts](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-clipped-sheet-pair-classification/README.md).
