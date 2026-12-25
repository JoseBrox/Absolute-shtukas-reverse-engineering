# AP27FI. The first 2221 obstruction on two completed clipped rosters

Keep the two exact non-Cartesian AP27FH name rosters and their actual clipped-active graph rows fixed. Both rosters were exact on all original uncut whole blocks at \(2,7\), and their literal integral clipped graphs equalled their own independently admissible rank-two targets. Neither roster can be completed to **all-prime uncut** equality. At the single prime \(2221\), the best possible ordinary uncut first-digit raw ranks on the three fixed blocks are
\[
 \begin{gathered}
   (108,190,185)\quad\text{for }\{1,2\}\mid\{0,3,4\}\mid\{5,6,7\},\\
   (112,192,180)\quad\text{for }\{0,1\}\mid\{2,3,4\}\mid\{5,6,7\}.
 \end{gathered}
\]
Thus against ranks \(128,192,192\) the sharp first-digit losses are \(29\) and \(28\) in total. These ranks can be attained while preserving the original \(2,7\) equalities and actual fixed clipped rows. The odd roster's triple \(\{2,3,4\}\) does have an ordinary all-prime uncut completion **on that triple alone**: seven genuine relative determinant coefficients have exact integer gcd one. This does not produce a real price bound or a full all-prime repair, or rule out other FH allocations.

## 1. One common local obstruction test at the actual outside prime

Use the original AP26B.2 local raw lattices, AP26J.3 ordered names, and AP26M.3b score and marked output exactly as in FH. An address \(i=a+8b+64c\) uses the local names in order \(LL,HL,LK,HK,MH,KH,MM,KM\), with one rank-one line per original name and the literal entire component \(C_{i,s}=q^{k(i)}v_{i,s}\), \(q=14\). A physical sheet \(s\) uses band \(B\) at each set bit, band \(A\) otherwise. Its raw basis is the genuine tensor product of the original local bases
\[
 P_A=\begin{pmatrix}14&0&0&0\\0&14&0&4\\0&0&14&7\\0&0&0&14\end{pmatrix},
 \qquad
 P_B=\begin{pmatrix}196&56&98&0\\0&2&0&0\\0&0&7&0\\0&0&0&14\end{pmatrix}.
 \tag{1}
\]
As in FH, each has determinant \(q^4\), and the genuine sheet target has determinant \(q^{192}\). Let \(m_{i,s}\) be the actual least integral multiplier of the whole \(C_{i,s}\) in that sheet target basis, obtained by clearing its exact inverse-basis denominators. A legal original graph component is \(m_{i,s}\,t_{i,s} C_{i,s}\) with \(t_{i,s}\in\mathbb Z\). This imposes raw membership on the whole tensor, not a local factor constraint. The reduction of each uncut raw relative basis modulo \(p=2221\) is invertible in its ambient coordinate space, since all its determinant primes divide \(q\). In particular all \(m_{i,s}\) and \(q^{k(i)}\) are units there.

In the original two literal bands, the only unmatched letter is \(K_A=(2,7)\) versus \(K_B=(2,-31087)\), and \(-31087\equiv7\pmod{2221}\). At this prime only, after reversing the physical transpose inside each band \(B\), the original tensor coordinates agree for the eight local tensors (the coefficients and ordered names are not changed). Put \(u(L)=(1,0)\), \(u(M)=(0,1)\), \(u(H)=(7,2)\), \(u(K)=(2,7)\) over \(\mathbb F_p\). Thus every individual physically offered \(xy\) reduces, in these aligned coordinates, to a nonzero scalar times the same vector \(u(x)\otimes u(y)\). The original Cartesian families of local names are
\[
 \mathcal A=\{HL,LK,KH,MM\},\qquad \mathcal B=\{LL,HK,MH,KM\}.
\]
The two physical-aligned local row spaces \(U_A,U_B\) spanned by these lists are distinct hyperplanes of \(\mathbb F_p^4\). Indeed their dual witnesses in coordinate order \(00,01,10,11\) are
\[
                    \ell_A=(14,-4,-49,0),\qquad
                    \ell_B=(0,-49,-4,14).
\]
Direct pairing with the four vectors in each family gives zero modulo the actual prime (the nonzero integral exceptions have value \(-2221\)); \(HL,LK,MM\) are independent in the first family and \(LL,MH,KM\) in the second. The displayed duals are independent, so the common intersection \(I=U_A\cap U_B\) has dimension 2.

For each original six-letter name, define its Cartesian **code** \(e(i)\in\{0,\dots,7\}\) by membership in \(\mathcal A\) or \(\mathcal B\) at each site, with a set bit the latter. This code is not an allocation to a physical sheet. A fixed roster of names can have many codes on a given block. For a set \(P\) of codes, all actual normalized offer vectors on each physical sheet lie, after its invertible alignment, in the space
\[
 {\cal V}_P=\sum_{e\in P}\ \bigotimes_{j=0}^2 U_{e_j},\qquad U_0=U_A,\ U_1=U_B.
\]
Write \(U_A=I\oplus a\), \(U_B=I\oplus b\), so \(I,a,b\) are complementary in the original four coordinates. Expanding the physical tensor product gives an actual direct decomposition by the subset \(S\) of exclusive sites and the chosen \(a/b\) line on each such site. The common factors at the other sites have dimension two. Thus
\[
          d(P)=\dim{\cal V}_P
              =\sum_{S\subset\{0,1,2\}} 2^{\,3-|S|}\,|\operatorname{proj}_{S}P|.
 \tag{2}
\]
For \(P=\varnothing\) every summand is zero; for a single pattern \(d(P)=27\). Formula (2) is exact and independent of how the three factors are ordered in the printed coordinate indices. It only supplies a capacity for a subset of names; the exact attained ranks on the actual finite rosters are checked separately.

## 2. Five native subset deficits despite large separate-sheet spans

Fix one whole block \(B\) of one of the two FH allocations. Let \(F\) be the span modulo \(2221\) of its actual frozen clipped rows in the raw target, and let \(J\) be the remaining names in that block. In a triple there are no frozen rows. In the observed even block the four frozen rows are the exact four contributing FH integer rows at addresses \(422,436,439,446\); in the observed odd block they are the exact three at \(436,438,439\). Both sets are independent modulo \(2221\), of ranks 4 and 3. Use \(S_P=\{i\in J:e(i)\in P\}\). In every nonempty pattern set below every frozen row (when present) also has its original name code in \(P\), so \(F\) lies in the actual direct sum of the aligned \({\cal V}_P\) spaces. The choices of a graph row for each of the names in \(S_P\), taken in the quotient by \(F\), are supported in dimension at most \(|B|d(P)-\dim F\). The other \(|J|-|S_P|\) names can each add at most one row in that quotient. Therefore every graph filling the remaining slots has rank at most
\[
      \dim F+\bigl(|B|d(P)-\dim F\bigr)+|J|-|S_P|.
 \tag{3}
\]
This is a named capacity test (a necessary independent-representative condition). It is not sufficiency from the sum of all individual pure offers, and the original clipped rows are not replaced by their separately available pure components. In fact the upper bounds remain true even if their coefficients are released while keeping the same roster, since each released row of a frozen name still lies in the selected code space. The fixed-row quotient is what is needed for the sharp lower certificates on the original clip.

The table reports exact original counts and ranks. The “enlarged span” is the sum of **all** individually available pure offers of all free names plus the actual frozen rows; it deliberately forgets one line per name. The quotient rank refers only to the pattern subset \(S_P\) and the true frozen span.
\[
\begin{array}{c|c|c|r|r|r|r|r}
 \text{roster}& B&P& |S_P| &d(P)&
 \text{subset quotient rank}&\text{enlarged span}&\text{sharp graph rank}\\ \hline
 \text{even}&\{1,2\}&\{1,2\}&100&42&80&120&108\\
 \text{even}&\{0,3,4\}&\{0,2,3,4,6\}&173&57&171&192&190\\
 \text{even}&\{5,6,7\}&\{5,6,7\}&142&45&135&192&185\\
 \text{odd}&\{0,1\}&\{0,1\}&85&36&69&128&112\\
 \text{odd}&\{2,3,4\}&\varnothing&0&0&0&192&192\\
 \text{odd}&\{5,6,7\}&\{5,6,7\}&147&45&135&192&180
\end{array}                                                     \tag{4}
\]
For instance, on the even observed pair the selected cells contain 50 plus 50 free names. The two codes differ at two sites, so their two \(27\)-spaces intersect in dimension \(3\cdot2\cdot2=12\), giving \(d=42\). The true quotient bound is \(2\cdot42-4=80\), and the other 24 free rows can make the rank at most \(4+80+24=108\). On the odd observed pair the selected cells contain 47 plus 38 free names. With only one changed bit their two spaces meet in dimension \(2\cdot3\cdot3=18\); here \(d=36\). The exact quotient rank is \(72-3=69\), and the other 40 free names give the upper rank \(3+69+40=112\), although the enlarged ambient span is all 128. For a triple with \(P=\{5,6,7\}\), the three codes share one bit; the other two bits allow three patterns and leave out only the product of the two excluded exclusive lines. Its capacity is \(3(4^2-1)=45\). The two different actual counts in (4) are what make the two frozen triple losses different. All of these counts refer to the FH rosters, not the pure Cartesian allocation itself.

The exact replay contains six first-digit rank certificates: among free names it chooses **at most one** original pure component per name, leaving unmatched names unchosen at this prime, and includes the actual fixed rows. Ordinary row reduction in the actual relative raw basis gives the last column of (4), proving attainability of the upper bounds at \(2221\). These six bounded selectors are independent mathematical certificates; the discovery search is not used by the verifier. Their ranks are computed directly in the original signed physical coordinates after inverting (1), independent of the structural dimension argument (2).

Moreover these lower certificates can use one ordinary integer graph preserving the previous \(2,7\) exactness. On every free component, write the FH coefficient \(m_{i,s}t^{\rm FH}_{i,s}\). Choose the new multiplier-coordinate \(t_{i,s}\) by the simultaneous congruences
\[
     t_{i,s}\equiv t^{\rm FH}_{i,s}\pmod {14},\qquad
     t_{i,s}\equiv 1_{\{\text{that component is selected}\}}\pmod {2221}.
 \tag{5}
\]
In the exact raw target, \(m_{i,s} C_{i,s}\) is integral; hence the first congruence preserves the **actual relative graph row** modulo each of \(2,7\), even when \(m_{i,s}\) is a nonunit there. It retains the respective unit determinants and therefore every ordinary ambient depth at those two primes. An entirely unmatched free name is not deleted: some original graph coefficient of that name was a unit at a checked prime, so at that component \(t^{\rm FH}_{i,s}\) and the new \(t_{i,s}\) are nonzero modulo that prime. The second congruence gives precisely the selected pure target rows at \(2221\); the free names withheld in the certificate have zero row there. The fixed clipped rows remain the exact original integer rows. The replay constructs the CRT graph, checks uncut relative ranks at all three named primes and verifies the unchanged literal integral clipped equality. Since \(2221\nmid q\), all the deficits in (4) are already ordinary first **ambient** digits of the true uncut targets. This construction and rank calculation alone make no claim about the higher \(2221\)-digits or any real norm.

## 3. Exact determinant content one on the odd triple \(\{2,3,4\}\)

There is a positive all-prime contrast on a precisely named **unchanged** subproblem of (4). In the odd allocation's triple \(B=\{2,3,4\}\), every one of its original 192 names remains free because no observed clipped coordinate is on these sheets. Use on each sheet the allowed pure integer vector \(m_{i,s}C_{i,s}\), retaining each least multiplier. After dividing by the genuine direct sum target basis (1), let \(D\) be the square graph determinant as a multilinear polynomial in the three independent coefficient variables \(t_{i,s}\) of each name. Each pure selection (one physical sheet per name) yields one actual polynomial coefficient. The accompanying certificate supplies seven such selections on the exact frozen triple roster. Each puts 64 names on each assigned sheet; its coefficient up to sign is the product of the three exact \(64\times64\) pure relative determinants. The seven coefficients are not guessed or replaced by modular ranks.

The replay computes their integer products by fraction-free Bareiss elimination, independently of the discovery calculation. The selecting primes are \(2,7,2221,4409,4441,3,11\). In that order the absolute coefficients have decimal lengths \(1003,888,908,919,871,941,874\). The exact successive gcds have decimal lengths \(1003,519,95,80,76,59,1\), and the final exact gcd is **1**. The pinned transcript includes an individual SHA-256 of each absolute decimal coefficient; no large determinant factorization or inference from a finite list of modular successes is needed.

Therefore the integer coefficient tensor of the **whole** true \(D\) is primitive. For completeness, primitive multilinear determinant content is sufficient to construct an integer completion as an existence statement. Flatten the coefficient tensor by taking one unassigned name's coefficient variables as rows and all the remaining monomials as columns. A content-one integer matrix has first Smith factor 1, so a literal integral combination of its rows is primitive: if \(U M V\) is Smith form with first diagonal entry 1, use the first row of \(U\) as coefficients and multiply back by the unimodular \(V^{-1}\). This chooses coefficients of that **one original name only**, and preserves coefficient primitivity of the remaining polynomial. Repeat until the unassigned determinant is an actual scalar \(\pm1\). Because the basis used is the genuine integral raw target basis and every pure generator was separately raw-contained with its correct \(m_{i,s}\), this is ordinary integral equality on the triple, hence every prime and every depth there. No separate per-prime graph is substituted; no original names are mixed by the flattenings. The Smith argument proves existence of one integer section on that triple, not an explicit minimum-volume section. The two other blocks of the same odd allocation still fail already at the first uncut \(2221\)-digit, so the local all-prime success cannot complete either FH roster.

**Sources, exact files, and scope.** Immutable stock d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e: [AP26B.2 raw physical targets](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md), [AP26J.3 names and whole blocks](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/three-whole-original-pattern-blocks.md), [stock integer verifier](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/computations/three-original-pattern-blocks/verify.js) (SHA-256 80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6), and [AP26M.3b score and original all-\(M\) mark](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-score-cut-and-marked-row-after-a-paid-section.md). Exact private FH companion proof da7ada878e0a36b1fa5003cb2c054ae05b1108bb6ceae7dad7c971386868a0d8 and original FH checker a399561f4cf00ad62f21b5220ac24661d52c98c09b8ef228be5f6332e0bac381 fix both roster arrays and actual clip coefficients; the four role strings are embedded unchanged in this replay. FH's main proof remains 3db300a9621913e97d2ccdbcdcedf31ea63927ee37e61471f5839a22e847fd47, with orientation-corrected checker 6fdcdfb6fd97e068a4687f2c5f99717a4cbe2a4f53b0f8fdb22a6c7339d8208c. The analogous determinant-content principle on a fixed marked face was already stated in FF main 7413931917b96cf60ca7bf6416162628987feba0590daec2c125ced64f34605b. The accompanying standard-library replay verifies (4), the actual CRT count, and all seven exact coefficients using a read-only stock checkout path. Nothing in the computation changes the named raw target, proves an all-prime result for a different allocation, or measures a real source price.


## Scope and companion proof

This equation-first article makes two separate assertions about the accepted FH **fixed rosters**. The first is a sharp first-digit uncut rank calculation at 2221 on every original block, attainable without changing either original clipped output or the uncut equalities at 2 and 7. The second is an ordinary all-prime uncut existence proof on the odd triple \(\{2,3,4\}\) **alone**, using exact determinant content one. The other blocks still obstruct a full all-prime completion of either roster. No real price comparison follows. For an all-depth statement, see the [companion proof on the unchanged even graph](exact-all-depth-even-crt-loss-on-the-original-word-cylinder.md), which proves exactly twenty uncut missing length units at that prime only on the observed even block \(\{1,2\}\).

The [exact computation README](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-crt-roster-2221-obstructions/README.md) is part of the same approved landing as these two articles and is not assumed to be available before that landing.
