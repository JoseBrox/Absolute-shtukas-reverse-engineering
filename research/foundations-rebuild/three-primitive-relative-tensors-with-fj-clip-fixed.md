# AP27FL. Three primitive relative determinant tensors with the literal FJ clip fixed

Freeze the exact latest AP27FJ assignment of all 512 original AP26J.3 rank-one names to the three whole physical blocks
\[
                       \{0,1\}\mid\{2,3,4\}\mid\{5,6,7\}.
\]
Freeze also the three complete FJ integral graph rows contributing to the original \(k\ge5\), all-\(M\) observation on \(\{0,1\}\). There exists a **single ordinary integral primitive-line graph** on this exact assignment whose uncut image equals the true raw lattice on each of the three blocks over \(\mathbb Z\), and hence at every prime and every ordinary ambient depth. The actual integral clipped image remains \(q^5(14\mathbb Z\oplus\mathbb Z)\), \(q=14\), the independently admissible rank-two target of precisely this roster. This is a relative determinant-content existence argument, not an explicit list of the newly assembled coefficients or an inherited real-price bound. In particular it does not repair either of the two older fixed FH/FI rosters.

## 1. Immutable physical input and parameters for one name

Use the original ordinary names \(LL,HL,LK,HK,MH,KH,MM,KM\), with address \(i=a+8b+64c\) in three original factors in order \(a,b,c\). Let \(C_{i,s}=q^{k(i)}v_{i,s}\) be the literal original coefficient column of name \(i\) on physical sheet \(s\); \(k(i)\) counts the \(L,M\) letters among its six original letters. On each factor a bit zero or one in \(s\) chooses the actual band \(A\) or \(B\). For local word \(xy\), the actual factor is \(x_A\otimes y_B\) or \(y_A\otimes x_B\), with
\[
 L=(1,0),\quad M=(0,1),\quad H=(7,2),\quad K_A=(2,7),\quad K_B=(2,-31087).
\]
The sign and the physical tensor position are kept on both bands, including the actual \(K_B\) at all primes. There is no ordinary substitution of its \(2221\) specialization.

Let the true block basis be the direct sum of the actual sheet bases \(P_s\), each the threefold tensor of its local raw Hermite bases in the original physical coordinates:
\[
 P_A=\begin{pmatrix}14&0&0&0\\0&14&0&4\\0&0&14&7\\0&0&0&14\end{pmatrix},
 \qquad
 P_B=\begin{pmatrix}196&56&98&0\\0&2&0&0\\0&0&7&0\\0&0&0&14\end{pmatrix}.
 \tag{1}
\]
The verifier uses the genuine original AP26B extra generator \(u=(14,4,49,14)^{\mathsf T}\), and the accompanying original diagonal generators of types \((14,14,14,196)\) and \((196,14,14,14)\). It verifies containment of all those generators in the two displayed bases, then independently computes the gcd of their maximal minors, which equals the respective \(q^4\) determinant in (1). Thus no saturation or replacement target enters. In consequence \(\det P_s=q^{192}\).

For a name in its assigned whole block \(B\), define the integral relative pure offer
\[
    U_{i,s}=m_{i,s} P_s^{-1} C_{i,s}\quad(s\in B),\qquad
    m_{i,s}=\operatorname{lcm}\{\text{coordinate denominators of }P_s^{-1}C_{i,s}\}.
 \tag{2}
\]
Here the entire signed tensor offer is inverted exactly before the multiplier is taken. Embed each \(U_{i,s}\) into its actual single summand of the true \(B\)-target. Every permitted coefficient row for an unfrozen name is then
\[
                         \sum_{s\in B} t_{i,s}U_{i,s},\qquad t_{i,s}\in\mathbb Z .
 \tag{3}
\]
Indeed raw containment is sheetwise in the whole-block direct sum, and on each sheet its exact coefficient must be an integer multiple of \(m_{i,s}\). Conversely any such multiples give an ordinary contained row. This describes the one original line per name without making a factorwise integrality requirement or treating its individual physical occurrences as separate source names.

The accepted FJ coefficient file has 512 literal integer rows, in increasing original address and increasing physical sheet order. Its SHA-256 is \(\texttt{ce8ed15a8c57fc73c51d67399c4f5d02d8f1f291ac40d08a01e54f1c4f17db27}\). From each nonzero row the verifier recovers its unique assigned block and checks disjointness, sizes \(128,192,192\) and grades \(384,576,576\). No other allocation input enters the certificate: the arrays below choose within those fixed blocks only. The original FJ graph itself remains a baseline, not the claimed newly assembled all-prime graph.

## 2. Five exact pure selectors on each fixed block

In each \(B\), take the relative square determinant of the actual graph with the frozen rows substituted as constants, and expand by multilinearity in the independent variables of (3), one name at a time. This is an integral coefficient tensor, homogeneous of degree one in each free name. Choosing a single physical component for each free name yields exactly one coefficient, not a combination of coefficients across distinct names. In the observed block the three fixed rows are themselves actual unit pure rows on sheets \(1,0,1\) respectively for \(436,438,439\); the replay prescribes those three choices literally and checks the corresponding multipliers are one. There is no frozen row in either other block. Hence all these specific coefficient determinants, up to a row permutation sign, factor into genuine \(64\times64\) relative determinants, one per assigned sheet. We compute their full integer products, not their ranks at the selecting primes.

The independent marked certificate uses five selectors. The FJ selectors at 2 and 7 restricted to \(\{0,1\}\) coincide, so those two certify one and the same coefficient rather than two. The other four selectors have labels \(2221,4409,3,11\). The two triple certificates use the three original FJ selectors, then independent selectors labelled 3 and 11. The selecting prime is a construction label and a separately verified unit test; existence will use the integer gcd, not an assumption that it is enough to pass those primes.
\[
 \begin{array}{c|l|l|l}
 \text{block}&\text{selector labels}&\begin{gathered}\text{absolute coefficient}\\\text{digit lengths}\end{gathered}
              &\begin{gathered}\text{successive gcd}\\\text{digit lengths}\end{gathered}\\ \hline
 \{0,1\}&2/7,\ 2221,\ 4409,\ 3,\ 11
       &674,\ 569,\ 595,\ 590,\ 582&674,\ 26,\ 24,\ 17,\ 1\\
 \{2,3,4\}&2,\ 7,\ 2221,\ 3,\ 11
       &1035,\ 909,\ 917,\ 948,\ 867&1035,\ 519,\ 80,\ 65,\ 1\\
 \{5,6,7\}&2,\ 7,\ 2221,\ 3,\ 11
       &1039,\ 873,\ 815,\ 891,\ 760&1039,\ 509,\ 59,\ 38,\ 1
 \end{array}                                                     \tag{4}
\]
In each final entry the gcd itself is **1**, not just one digit. The exact replay contains the selectors as complete length-\(128\) or length-\(192\) physical-sheet strings on sorted original addresses of the corresponding block. Every covered sheet gets precisely 64 genuine pure vectors. It independently reconstructs the raw bases by the maximal-minor gcd test above, uses fraction-free Bareiss elimination, and prints the SHA-256 of the full absolute decimal value of every coefficient. For the first marked coefficient it additionally computes the determinant of the interleaved full relative \(128\times128\) matrix and verifies the absolute product directly. The partner's independent triple selectors and determinant calculation are thus re-evaluated in the actual original target basis; the search is absent from both finite replays. In particular this is a certificate of primitive integer content for the **whole** determinant tensor in each true block; it does not rely on factoring any large determinant or excluding untested primes by extrapolation.

## 3. From content one to a single ordinary graph

We give the finite contraction argument, rather than take a Bézout combination of the fifteen full determinants in (4), which need not be the determinant of any graph. Suppose after fixing some free names the remaining coefficient tensor is primitive. Flatten it by its next free name: index the matrix rows by that name's variables \(t_{i,s}\) and its columns by the monomials in all remaining free names. Every entry is an actual remaining integer coefficient. Let this matrix be \(M\). Its first Smith factor is 1, since its entry content is 1. Thus there are unimodular integral matrices \(U,V\) with \(UMV\) in Smith form with first diagonal entry 1. Take \(u\) to be the first row of \(U\); applying the associated literal integer values of the variables of name \(i\) contracts the tensor to the row \(uM\). Its right transform \(uMV\) is the first Smith row, and is primitive; therefore \(uM\) is primitive too. 

This contraction chooses the actual graph coefficients \(m_{i,s}u_s\) of **just that one name**, leaves every fixed row unchanged, and does not apply \(V\) to the physical target or mix any source names. The unimodular changes are only an existence certificate in the coefficient array. Repeat in original-name order: the induction has strictly fewer names at each step, retains integral primitive content, and finishes with a scalar \(\pm1\), the determinant of one actual integer evaluation of (3). For example successive Smith contractions operate in each block separately, because the free name sets and their target summands are disjoint. Thus the three constructed evaluations together form one ordinary integral graph with all three relative determinants units over \(\mathbb Z\); one does not choose a graph afresh at a prime or depth. The proof gives a finite exact procedure if one materializes the full tensors, but the certificate does not execute that procedure or furnish the sizes, values, or real volume of the resulting coefficients.

The original source primitiveness condition follows as well. If one of the resulting original coefficient vectors \((m_{i,s}t_{i,s})_{s\in B}\) had a nontrivial common integer divisor, that divisor would divide every entry of its row after factoring out the fixed original \(q^{k(i)}\). On the complete block the resulting integral normalized ambient determinant has magnitude one, since the total grade is \(192|B|\), cancelling the genuine raw basis determinant, and the relative determinant is \(\pm1\). The hypothetical divisor would divide that unit. The selected rows are therefore primitive in the original occurrence coefficients, not merely in a new parameterization. Equality with the ordinary integral target then implies every claimed ambient congruence equality without use of fresh modular relations.

## 4. The retained target and limits of the result

On the frozen original observed block the only names with nonzero literal readings after its original threshold are \(436,438,439\). In their increasing address order the **unchanged full integral** rows are pure on sheets \(1,0,1\), with observable vectors in \(q^5\) units
\[
                       (0,2),\quad(14,0),\quad(0,-31087).
\]
The actual independent pure axis values are computed with the true \(m_{i,s}\) of (2). In these \(q^5\) units their magnitudes are \(14,14,14\) on sheet 0 and \(2,14,31087\) on sheet 1. The target is therefore \(14\mathbb Z\oplus\mathbb Z\) in these same units; the fixed graph generates it by \(\gcd(2,31087)=1\). Every other assigned name gives zero in both actual marked coordinates under the same threshold for every choice of (3). Free contractions cannot change this complete clipped image. This is the exact *own-roster* rank-two target, not a replacement by the old observed allocation's axes or a surplus-normalized surrogate.

The conclusion pertains to the precise FJ reallocation on its three whole blocks. The old FI blockers concerned different rosters and remain valid there. All-prime uncut existence with the same marked integral clip is stronger than FJ's three-prime uncut graph, but no assertion is made that the FJ baseline itself is all-prime, that its existing coefficients transfer, that the new ones are small, or that a supplied original real budget is paid.

**Exact sources and replay.** Immutable stock d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e: [AP26B.2 paired raw targets](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md), [AP26J.3 order and physical blocks](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/three-whole-original-pattern-blocks.md), [AP26M.3b actual score and marked output](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-score-cut-and-marked-row-after-a-paid-section.md), and [stock integer verifier](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/computations/three-original-pattern-blocks/verify.js), SHA-256 \(\texttt{80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6}\). The exact accepted FJ proof is \(\texttt{a1093ab7fff559bbc87ee7269f2672a7e595765f15ca2893ffb5c2bca69797b6}\), its verifier \(\texttt{2b59fb407ae175554f17d6af17ea2e69c19afa8f5bb4a896ee31098cb4122fb3}\), and its accepted coefficient-file hash is given in §1. FF main \(\texttt{7413931917b96cf60ca7bf6416162628987feba0590daec2c125ced64f34605b}\) §5 supplies the earlier criterion; FI main \(\texttt{91ba2db569b71d19d40a4551002aa2e50edc310ff5876783a06d28a459a5843d}\) applies it only to an earlier single triple. The accompanying exact replay uses a read-only stock checkout path and the literal frozen FJ coefficient file (path or stdin by passing a second argument of \(\texttt{-}\)). It uses only Python standard-library exact integers and fractions, no discovery search or factorization.

## Editorial scope

This is an independent reconstruction of the same original native targets and an independent five-selector certificate for the observed block. It also recomputes the exact two triple certificates. The fixed three physical rows generate their unchanged clipped integral target. Consecutive Smith contractions give existence of a single primitive ordinary graph, not small coefficients, a directly fresh recovery statement, or a real cost comparison.

## Navigation and verification

See the [principal all-prime construction](one-integral-basis-on-the-frozen-original-reallocation.md), the [original FJ allocation and clip](original-512-name-reallocation-at-two-seven-and-2221.md#3-exact-whole-uncut-rank-controls-and-the-retained-rank-two-clip), and the [exact computation README](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-all-prime-name-reallocation/README.md). For lineage and scope, see the [earlier FF criterion](opposite-prime-pivots-exclude-every-original-clipped-reallocation.md#5-a-fixed-row-completion-criterion-without-a-price-claim) and the [FI result on a different fixed roster](sharp-2221-ranks-and-one-content-one-original-triple.md).
