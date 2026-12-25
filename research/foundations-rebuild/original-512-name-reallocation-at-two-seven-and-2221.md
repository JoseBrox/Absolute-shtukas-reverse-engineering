# AP27FJ. A genuine reallocation repairs all three original uncut blocks at 2, 7 and 2221

On the original AP26J.3 rank-one array of 512 ordered names, keep every name exactly once and use one ordinary primitive integer coefficient line per name. The physical block partition is
\[
                 \{0,1\}\mid\{2,3,4\}\mid\{5,6,7\}.
\]
A new allocation of the names to these actual whole blocks gives uncut equality with all three original raw targets at \(2,7,2221\), on one simultaneous integer graph. The original \(k\ge5\), all-\(M\) clip on \(\{0,1\}\) is still exactly its own independently admissible rank-two integral target. This changes 138 of the name-to-block assignments of the former FH/FI odd roster; it does not contradict FI's sharp first-2221 loss on that fixed roster. No uncut all-prime equality or real cost is claimed.

## 1. Original source, paired targets, and literal tensor order

Use the original AP26B.2 local raw lattices, AP26J.3 names and whole-block order, and AP26M.3b scalar score patch and retained marks, as in FH. An address \(i=a+8b+64c\) selects the three literal ordered names from \(LL,HL,LK,HK,MH,KH,MM,KM\); the position order in an offer tensor is \(a,b,c\). Let \(k(i)\) be the number of \(L,M\) letters among the six original letters. On physical sheet \(s\) use the local band \(B\) for each set bit of \(s\), otherwise \(A\). Let \(L=(1,0),\,M=(0,1),\,H=(7,2),\,K_A=(2,7),\,K_B=(2,-31087)\) be the original signed column data. The local physical pair \(xy\) gives \(x_A\otimes y_B\) on band \(A\), \(y_A\otimes x_B\) on band \(B\); this changes a tensor position, not the name. The whole ambient offer is \(C_{i,s}=q^{k(i)}v_{i,s}\), \(q=14\), with \(v_{i,s}\) the three ordered physical factors just specified. The two genuine target bases, in the physical local order \(00,01,10,11\), are
\[
 P_A=\begin{pmatrix}14&0&0&0\\0&14&0&4\\0&0&14&7\\0&0&0&14\end{pmatrix},
 \qquad
 P_B=\begin{pmatrix}196&56&98&0\\0&2&0&0\\0&0&7&0\\0&0&0&14\end{pmatrix}.
\tag{1}
\]
The replay checks both integer inclusions with the original AP26B diagonal generators and their extra \((14,4,49,14)^{\mathsf T}\), and checks the corresponding original reciprocal numerator formulas. The tensor product of the true three local bases gives the original sheet basis \(P_s\), of index \(q^{192}\), and their indicated direct sum gives the true whole block target. Let \(m_{i,s}\) be the least common denominator of the **whole** \(P_s^{-1}C_{i,s}\), formed by exact triangular inversions before any modular calculation. Then \(m_{i,s} P_s^{-1}C_{i,s}\) is an actual integral allowed pure target vector, and all its multiplier primes are in \(\{2,7\}\). The construction never treats three independently required local divisibilities as the true whole membership constraint.

## 2. A new complete reallocation and its one integer graph

The standard-library replay freezes three length-512 digit strings \(\sigma_2,\sigma_7,\sigma_{2221}\), in increasing original address order; digit \(s\) means use the original component on actual sheet \(s\) for that prime's certificate. Their SHA-256 values are respectively
\[
\begin{gathered}
 03434502c3f1438bf552ee2be4ecf42ce5b6f86e71783bc220c85f45e1136f30,\\
 c41649203df23d059c85c4bff1281b423e66c37bbc79236fd0f05f4a716b67cc,\\
 2fa1feaf0368efc9ca867f30fdb666e7ea899797d0645cc143689755f72f32a7 .
\end{gathered}
\]
All three digits of each name lie in the same whole block \(B(i)\). Each block of size \(b\) gets exactly \(64b\) original names and total grade \(192b\). Comparing \(B(i)\) with the actual previous FH/FI odd roster gives the exact old-by-new overlap table
\[
                      \begin{pmatrix}85&17&26\\21&147&24\\22&28&142\end{pmatrix}.
\tag{2}
\]
Its off-diagonal entries sum to 138; the physical partition did not change. The earlier exact FI fixed-roster obstruction therefore does not apply to this new allocation.

For \(s\in B(i)\) take the unique \(t_{i,s}\) in \([0,2\cdot7\cdot2221)\) with
\[
             t_{i,s}\equiv 1_{\{\sigma_p(i)=s\}}
                             \pmod p,\qquad p=2,7,2221.
\tag{3}
\]
Take coefficients initially \(m_{i,s}t_{i,s}\), then divide all coefficients of that **same one name** by their positive common gcd \(d_i\). Outside \(B(i)\) use zero. This explicit rule defines the actual one integer graph, not separate graph solutions at three places. The gcd is positive because each name has a selected component. At each of \(2,7\) the selected offer \(\sigma_p(i)\) has exact least whole relative valuation zero, so its multiplier is a \(p\)-unit. At \(2221\) every multiplier is a unit. Thus a selected coefficient remains a unit modulo its \(p\), and \(d_i\) is coprime to all three primes. Since every raw multiplier is supported on \(2,7\), the common division preserves each true raw membership at every sheet. It gives primitive integer coefficient vectors, and at our three primes only rescales each complete relative row by a unit. The emitted graph contains 334 mixed names. In the exact serialization of each original address followed by a colon and its eight comma-separated coefficients in order \(0,\ldots,7\), one line per address with a final newline, the complete literal graph has SHA-256
\[
                    \texttt{ce8ed15a8c57fc73c51d67399c4f5d02d8f1f291ac40d08a01e54f1c4f17db27}.
\]
The exact 512-line coefficient file is pinned as the sibling `ap27fj-original-512-name-reallocation-at-two-seven-and-2221-coefficients.txt`; it is also recovered directly from the three embedded strings and (3), or printed as the final 512 lines with the verifier's optional dump argument. The exact old FH odd role string is embedded solely for the check of (2), and never used to assign a new coefficient.

## 3. Exact whole uncut rank controls and the retained rank-two clip

At \(2,7\) the replay verifies separately that every selected component is an actual zero-surplus whole offer and that the 512 native normalized seats are filled once at that prime. It computes the normalized prime coordinate by the original physical transpose at each \(B\) bit in the literal tensor order. At \(2221\) it tests the **actual ambient signed vectors** on each of the eight selected name sets, an independent set of 64 on each true physical sheet. A certificate of this form chooses at most one original vector per name at each prime, not the rank of the sum of all possible offers. The construction search used zero-seat and block consistency, FI's cylinder inequalities as necessary pruning, and vector matroid partition for the last selected sets. None of those capacity inequalities is used as a sufficiency claim; the following exact matrices are the certificate.

Build the full actual ordered relative matrix of each block by using the genuine \(P_s^{-1}C_{i,s}\) from (1), multiplying by the integer coefficient just prescribed, and concatenating in increasing physical sheet order. Sort its rows by original address. The replay verifies integer entrywise containment, and exact modular elimination gives the following **relative** determinants:
\[
\begin{array}{c|r|r|rrr}
 B&\text{rows}&\sum k(i)&\bmod 2&\bmod7&\bmod2221\\ \hline
 \{0,1\}&128&384&1&1&878\\
 \{2,3,4\}&192&576&1&1&780\\
 \{5,6,7\}&192&576&1&1&1877
\end{array}
\tag{4}
\]
Thus all three relative matrices are square and units at each of the three named primes. This is equality on the actual ordinary local lattices; reducing that equality in their original ambient coordinates gives equality at every ambient \(p^h\) at each named prime. No assertion identifies ordinary reductions with a new fresh modular solve. The proof does not divide a raw class by \(q^{k(i)}\) at a depth where it is nonunit.

The observed \(\{0,1\}\) block's original threshold \(k\ge5\) and its literal two all-\(M\) coefficients have exactly three nonzero contributing names. They are \(436=MH\,MM\,MM\), \(438=MM\,MM\,MM\), and \(439=KM\,MM\,MM\) in the address order above. Each was pinned purely, to sheet \(1,0,1\) respectively, with coefficient one; (3) and the gcd rule reproduce them exactly. In units \(q^5\) the full actual clipped vectors are, in that name order,
\[
                         (0,2),\quad (14,0),\quad (0,-31087).
\tag{5}
\]
The independently admissible integral pure target of this new exact block roster is obtained by taking the coordinatewise gcd of all its actual pure readings **with the corresponding least raw multiplier**. On sheet 0 these three admissible minimum readings have magnitudes \(14,14,14\), and on sheet 1 they are \(2,14,31087\). Their gcds are \(14\) and \(1\), not a newly imposed common normalized row. Formula (5) generates precisely \(14\mathbb Z\oplus\mathbb Z\) in the original \(q^5\) units, because \(\gcd(2,31087)=1\); the replay also verifies relative two-minor gcd one after division by those exact independent axis factors. Thus the original complete clipped graph equals its own independent pure target integrally, and its ordinary ambient reductions agree at every prime and depth there. This is distinct from the three-prime **uncut** claim. Uncut determinant content at other primes and a real source price for the new allocation are not asserted.

**Exact sources and replay.** Immutable stock d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e: [AP26B.2 actual paired raw targets](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md), [AP26J.3 original order and whole blocks](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/three-whole-original-pattern-blocks.md), [original stock verifier](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/computations/three-original-pattern-blocks/verify.js) (SHA-256 80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6) and [AP26M.3b score and all-M mark](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-score-cut-and-marked-row-after-a-paid-section.md). Exact private FH main 3db300a9621913e97d2ccdbcdcedf31ea63927ee37e61471f5839a22e847fd47, FH companion da7ada878e0a36b1fa5003cb2c054ae05b1108bb6ceae7dad7c971386868a0d8, and FH checker a399561f4cf00ad62f21b5220ac24661d52c98c09b8ef228be5f6332e0bac381 fix the old odd baseline used in (2). FI primary 91ba2db569b71d19d40a4551002aa2e50edc310ff5876783a06d28a459a5843d gives the sharp loss for that unchanged roster, not the present reallocation. The replay accepts a read-only stock checkout path and checks the true bases, exact whole inversions, literal graph, original 512-name move table, selected actual per-sheet ranks and all nine determinants. It does not need the optimization or a numerical library.

## Navigation and verification

The **uncut** conclusion concerns only the declared three primes on the actual three whole blocks. The score-cut rank-two result is a separate **integral** equality with the new roster's own independently admissible target. Neither implies an all-prime uncut completion or an estimate of real cost. FI's different fixed-roster obstruction is not contradicted by reallocating names.

See [the parity and mixed-line companion](parity-capacity-and-mixed-lines-on-the-original-physical-sheets.md) and [the exact replay package](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-three-prime-name-reallocation/README.md), which also includes all 512 ordinary integer coefficient rows.
