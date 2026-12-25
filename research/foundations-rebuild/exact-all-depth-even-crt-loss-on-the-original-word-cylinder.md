# AP27FI. The exact twenty-digit uncut loss in the original even CRT allocation

Keep the actual two non-Cartesian allocations of AP27FH on the original AP26J.3 rank-one array: each ordered name occurs exactly once, each source name is one integral graph line, and the targets are the direct sums of the original whole physical sheet lattices. In the observed block, freeze its actual AP27FH clipped-active graph rows as ordinary integral rows, not just as clipped outputs. The even allocation has an exact and unavoidable uncut ambient raw length difference of at least twenty at prime 2221, at every positive depth. Its original AP27FH graph attains twenty on this observed block, with all three original uncut targets still exact at 2 and 7 and with the literal integral clipped equality unchanged. This is a local optimum on that observed allocation only. A second true cylinder obstructs the odd allocation even though an eight-coordinate cylinder read, tested on that same roster, can be made surjective. No all-prime repair of either of these two fixed allocations is possible.

## 1. One actual common residue system, not a change of physical stock

Use the original address order \(i=a+8b+64c\) with eight local names \(LL,HL,LK,HK,MH,KH,MM,KM\), on \(q=14\) and with the literal original \(q^{k(i)}\) scalar. On a given physical tensor sheet, the source name and the written factors do not move. The original two physical local tensors are \(x_A\otimes y_B\) and \(y_A\otimes x_B\), with \(L=(1,0)\), \(M=(0,1)\), \(H=(7,2)\), \(K_A=(2,7)\), \(K_B=(2,-31087)\). Precisely at \(p=2221\) their two \(K\)'s agree, because \(-31087=7-14p\). After undoing each literal output-coordinate swap for the sole purpose of reading the residue vector, the same name therefore contributes the same tensor vector \(v_i\) on each sheet, up to its nonzero \(q^{k(i)}\) factor. This is an invertible, sheetwise reindexing at that prime; it does not identify two independently chosen charts, change a source name, or change the ranked target. The two actual local raw lattices have index \(14^4\), and each actual full sheet lattice has index \(14^{192}\), so here ambient and raw target coordinates are interchangeable by a \(p\)-local unit basis change. The true least multipliers \(m_{i,s}\) for the corresponding whole-word pure offers have only 2 and 7 factors and are units here.

On a common residue factor in physical coordinate order \(00,01,10,11\), take the integral covectors
\[
  \ell_A=(14,-4,-49,0),\qquad \ell_B=(0,-49,-4,14).
\]
Their values on the eight local tensors with the common \(K=(2,7)\), listing first \(\ell_A\) and then \(\ell_B\), are
\[
\begin{array}{c|rrrrrrrr}
       &LL&HL&LK&HK&MH&KH&MM&KM\\ \hline
 \ell_A&14&0&0&-196&-343&-2221&0&-8\\
 \ell_B&0&-8&-343&-2221&0&-196&14&0 .
\end{array}                                                       \tag{1}
\]
Thus the original \(A\)-class \(HL,LK,KH,MM\) spans \(H_A=\ker\ell_A\); the original \(B\)-class \(LL,HK,MH,KM\) spans \(H_B=\ker\ell_B\) modulo \(p\). In the \(A\)-class the three \(HL,LK,MM\) are independent from their displayed physical support, and in the \(B\)-class \(LL,MH,KM\) are independent. The independent dual covectors imply \(I=H_A\cap H_B\) has dimension two. These class labels are the genuine Cartesian classes of AP27FH, not the assignment of the current non-Cartesian graph to physical sheets. Let the original class type of a name be the bit number \(\varepsilon\) obtained by writing these three \(A/B\) labels in original address order with \(A=0,B=1\) and first factor least significant.

For an arbitrary set \(E\) of types, let
\[
 V_E=\sum_{\varepsilon\in E}
       H_{\varepsilon_0}\otimes H_{\varepsilon_1}\otimes H_{\varepsilon_2},
 \qquad
 d(E)=\sum_{\substack{\nu\in\{*,0,1\}^3\\
                \exists\varepsilon\in E:\ \nu_j=*\ \mathrm{or}\ \nu_j=\varepsilon_j\ (j=0,1,2)}}
                2^{\#\{j:\nu_j=*\}} .                              \tag{2}
\]
Here \(H_0=H_A,H_1=H_B\). To prove \(\dim V_E=d(E)\), decompose the actual common four-dimensional residue factor as \(I\oplus U_A\oplus U_B\), where \(U_A,U_B\) are lines within the corresponding hyperplanes. Distribute this direct sum over the original three tensor factors, with \(*\) standing for \(I\). Each summand is present precisely under the predicate in (2), and we count a common summand just once. The proof uses no metric, no orthogonality and no assertion that a particular subset of selected names spans this entire upper container.

If a fixed block has \(m\) sheets and \(64m\) assigned original names, of which \(n_E\) have types in \(E\), the actual full rank at \(p\) obeys
\[
         \operatorname{rk}_p G
         \ \le\ m\,d(E)+(64m-n_E).                                \tag{3}
\]
Indeed all \(n_E\) ordinary graph images live in \(V_E^{\oplus m}\) on the true target residue basis: every original coefficient can contribute only a scalar multiple of its corresponding original offer in each sheet. The remaining graph rows contribute rank at most one per name, with any frozen rows treated exactly like the others in the inequality. There is no sum of marginal rank deficits here. In particular (3) remains necessary without fixing the active coefficients, as long as the assigned names and whole blocks are unchanged.

## 2. Two literal observed-block tests and an exact weaker read

The 512-address arrays in the accepted AP27FH companion are fixed. In the even pair of physical sheets \(\{1,2\}\) its 128 assigned original names, in type order 0 through 7, have counts
\[
           (0,52,52,0,8,0,0,16).
\]
Use \(E=\{1,2\}\), not just the missing parity types. The \(104\) names there have support in
\[
 (H_B\otimes H_A+H_A\otimes H_B)\otimes H_A
\]
on the common residue coordinates of each actual sheet. Its dimension is \((9+9-4)\cdot3=42\), since the overlap of the two first-factor pairs is \(I\otimes I\). Consequently the genuine two-sheet joint rank is at most \(2\cdot42+24=108\). All four frozen clipped-active names \(422,436,439,446\) lie in these 104. This bound is stronger than the eight missing one-coordinate reads from the parity argument, and does not rely on the relative ranks of the separate completed graphs.

For the odd observed pair \(\{0,1\}\) the counts are
\[
           (48,40,8,6,8,6,4,8).
\]
Use \(E=\{0,1\}\). These \(88\) names have support in \((H_A+H_B)\otimes H_A\otimes H_A\) on each sheet, of dimension \(4\cdot3\cdot3=36\). The three different frozen clipped-active names \(436,438,439\) lie in this selection. The rank is at most \(72+40=112\), giving at least sixteen missing first-layer length units. This is an analytic upper on the exact odd allocation, not an assertion of its optimal higher-depth profile. The companion provides the exact joint fixed-row tests in all actual blocks and distinguishes a separately completable block.

Here is a precise independently useful weak test on these same types. Use the eight tensor covectors
\[
      \psi_\varepsilon=
      \ell_{1-\varepsilon_0}\otimes
      \ell_{1-\varepsilon_1}\otimes
      \ell_{1-\varepsilon_2},\qquad \varepsilon\in\{0,1\}^3,
      \quad \ell_0=\ell_A,\ \ell_1=\ell_B .
\]
They are independent, and by (1) the \(\psi_\varepsilon\) value of a pure \(v_i\) is nonzero exactly for its true type \(\varepsilon\). Apply them on every sheet and keep their direct sum as an \(8m\)-coordinate quotient of the actual residue target. For a type \(\varepsilon\), let \(f_\varepsilon\) count the free assigned names of that type, and let \(r_\varepsilon\) be the rank of the actual frozen graph rows projected to its \(m\) sheet coordinates. The maximum rank of this read over all legitimate free coefficient choices is exactly
\[
          \sum_{\varepsilon=0}^{7}
                 \min\{m,\ f_\varepsilon+r_\varepsilon\}.            \tag{4}
\]
Every free name contributes only in its own type, and at most one vector there. Conversely on its type the name can supply any vector in the \(m\) sheet coordinates: its true multipliers and all pertinent evaluations are units and the ordinary coefficients on its distinct physical occurrences can be chosen independently. Complete the span of the fixed rows by free names in each type separately. If a legal ordinary graph already gives full uncut target at 2 and 7, each modification can be made by an actual multiple of \(14m_{i,s}\) on a free occurrence. This leaves its true raw target reduction unchanged at the first layer of both primes, hence retains uncut target equality at all their depths; it does not claim that individual higher-depth witnesses are unchanged. Fixing every active clipped contributor preserves the ordinary clipped image exactly. Choosing any integral lifts of the duals on the same permuted target axes gives a \(p\)-locally surjective quotient map. Full rank in (4) makes the resulting ordinary graph surjective on that quotient at every \(p^h\), because a unit minor lifts. This last assertion is about that marked quotient only.

The odd pair has at least two free names in each type and can therefore pass this weak test at every depth, without releasing its three clipped rows or the two uncut primes. Yet the sharper true cylinder gives its rank bound 112 independent of these choices. In the even pair the four entirely missing types already lose eight marked first coordinates, but (3) gives a strictly larger unavoidable ambient loss. Formula (4) is necessary and sufficient for this eight-coordinate-per-sheet quotient and not for the full 64-coordinate-per-sheet uncut targets.

## 3. Sharp all-depth local loss on the even allocation

The lower bound from (3) is an ambient raw length gap of at least twenty at each \(p^h\): at least twenty of the 128 ordinary invariant factors of any such graph have positive valuation (count absent factors as infinite). The length of the local target modulo its graph image is the sum of \(\min(h,e_i)\), with \(e_i\) those valuations. This follows by an actual local basis change on the original raw target, whose inclusion into the ambient module is a \(p\)-local isomorphism. It concerns reduction of an ordinary integral graph, not new torsion witnesses obtained by freshly solving a relation modulo \(p^h\).

For equality use the exact accepted AP27FH even CRT graph, not a new selected matrix. Its two 512-digit selectors, the true least multiplier rule and its two \(K\)-row exceptions determine all literal coefficients. In the verifier the actual local raw pairing is inverted over integers after multiplication by 196. The original local raw generators are checked to lie in the two candidate triangular lattices; the exact four-minor gcd of those original generators is \(14^4\), so the latter bases are the actual raw bases, not saturations. Tensoring these inverses gives each true relative word vector and its exact least multiplier. Independently recomputing the two full coefficient lists gives the exact accepted SHA-256 values; it also checks both retained clipped-image gcds.

On the even observed block the exact matrix modulo \(p^2\) has 108 unit pivots modulo \(p\), and, after eliminating a full unit pivot block, its remaining \(20\)-by-\(20\) Schur complement divided by \(p\) is invertible modulo \(p\). The calculation is done in both actual ambient and raw coordinates using the actual ordered \(K_A,K_B\), actual \(q^{k(i)}\), actual physical swaps, and the literal frozen graph coefficients. In particular the mod-\(p\) coincidence of \(K_A\) and \(K_B\) is **not** used to replace them at \(p^2\). The leading pivot block is invertible already over \(\mathbb Z_p\); its exact Schur complement is divisible by \(p\) and the displayed calculation gives its divided residue. This proves full generic rank and exactly 108 valuation-zero factors and 20 valuation-one factors. Thus the original fixed-clipped graph attains the unavoidable gap twenty on this block at every depth, with the original FH exactness at 2,7 still witnessed by its very same graph. This is an exact minimum at this one prime and observed block, not a minimal total cost across other blocks or primes, and not a real source-volume claim.

## 4. Replay and scope

The standard-library replay reads the immutable stock at d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e and the exact 9,778-byte accepted AP27FH companion checker as its second input, by path or on stdin with the second argument `-`. The checker SHA-256 is `a399561f4cf00ad62f21b5220ac24661d52c98c09b8ef228be5f6332e0bac381`; only the literal two role arrays are parsed, not executed. The supplied historical documents are AP26B.2 on the original two raw lattices, AP26J.3 on the original three whole blocks and coefficients, and AP26M.3b on the actual score and marked output; exact hashes and the stock selector are checked. The higher-depth loss is verified on the unchanged even graph, while the allocation bounds hold for every choice of legal free coefficients on the same original names. Neither the six allowed FH clipped pairs in general nor alternative non-Cartesian allocations are excluded by this proof. A Smith certificate here does not give a new matched real price or change the original source metric.


## Scope and companion proof

The \(p^2\) verification here uses the exact **unchanged** FH even graph on \(\{1,2\}\). It proves its twenty valuation-one defects and the sharp twenty-unit ordinary uncut length gap at every positive depth at 2221 on that block, preserving all old uncut \(2,7\) equalities and its exact literal clip. Nothing here gives an all-depth optimum on an unobserved block, the odd observed block, or another roster. The [companion block-rank and determinant-content proof](sharp-2221-ranks-and-one-content-one-original-triple.md) gives the separate sharp first-digit calculations and the all-prime ordinary completion of the specific odd triple only; it does not extend the all-depth claim or establish a real price.

The immutable inputs are the [original physical target bases](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md#1-the-actual-two-physical-bands), the [original whole-block names and price setting](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/three-whole-original-pattern-blocks.md#exact-integral-witnesses-and-common-real-budget), and the [actual score and marked output](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-score-cut-and-marked-row-after-a-paid-section.md#the-two-literal-restrictions). The [exact computation README](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-crt-roster-2221-obstructions/README.md) is part of the same approved landing, not a live prerequisite before that landing.
