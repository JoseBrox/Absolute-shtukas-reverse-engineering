# The exact surcharge for preserving the source band and row filters

**AP-007.25y.2, companion.** The crossed two-word witness can attain its raw targets while mixing original source bands. This note asks a different question: what must any replacement pay if it preserves both the original source band projectors and the factorwise raw earlier-row condition? On powers of the actual paired chart, with every original ordered word occupancy kept, the uncapped excess is linear in the number of copies. The proof uses one common real determinant budget. It is not a lower bound for unrestricted aggregate-score windows.

## 1. The actual one-block data and the retention class

Use the paired chart of [the section across opposite tied bands](a-two-word-section-across-opposite-tied-bands.md), with the original normalized low vectors \(L=e_1,M=e_2\), actual low coefficient \(q=14\), and high vectors
\[
 v_H^A=v_H^B=(7,2)^t,\qquad v_K^A=(2,7)^t,\qquad v_K^B=(2,-7)^t .
\]
Keep its eight actual ordered source names
\[
                  LL,\ LK,\ MM,\ MH,\ HL,\ HK,\ KM,\ KH .
 \tag{1}
\]
The two physical patterns are \(AB\) and \(BA\). Identify their scalar domains by the literal site swap, as in the paired witness, but do not change the original ordered source name. In the first transported output a named word \(ij\) has integer column \(q^{k_{ij}}v_i^A\otimes v_j^B\), where \(k_{ij}\) counts its low labels. In the second it is \(q^{k_{ij}}v_j^A\otimes v_i^B\). The two original endpoint totals for a fixed word are unchanged under the physical swap. The same scalar domain \(E\) of each physical patch and its actual primitive lifts are used below.

The two literal raw target lattices on the coefficient rows are
\[
 \begin{split}
 P_A&=\mathbb Zu+(q\mathbb{Z}\oplus q\mathbb{Z}\oplus q\mathbb{Z}\oplus q^2\mathbb{Z}),\\
 P_B&=\mathbb Zu+(q^2\mathbb{Z}\oplus q\mathbb{Z}\oplus q\mathbb{Z}\oplus q\mathbb{Z}),
 \qquad u=(14,4,49,14)^t.
 \end{split}                                                           \tag{2}
\]
They are the actual raw output of the nontriangular paired witness, not its saturation; each has index \(q^4\) in its four original coefficient rows. The discussion concerns excess index **relative to these same lattices**.

In \(n\) disjoint copies keep every ordered tuple of the eight words (1) at original scalar occupation \(R=r(E^{\boxtimes n})\), so total selected rank is \(M=8^nR\). A retained section in the class of this note has the following properties.

* It is a generically full and injective labelled selection, primitive in its original sources. It preserves the separate source \(AB/BA\) projector at each of the \(n\) paired positions. Thus in original source coordinates it is a direct sum over actual patterns \(\varepsilon\in\{A,B\}^n\); within a pattern any primitive subobjects with the correct aggregate named tuple occupations are allowed. They need not be scalar coordinate subsets or separately chosen for each prime.
* It keeps the original raw row condition **factorwise**: for a nonzero selected rank of a named tuple in pattern \(\varepsilon\), its original literal one-block column in position \(i\) belongs to \(P_{\varepsilon_i}\) before any tensoring. This is the named earlier row test retained in the class, not an implication from membership in the final tensor product.
* The target in pattern \(\varepsilon\) is the same tensor raw lattice \(P_{\varepsilon_1}\otimes\cdots\otimes P_{\varepsilon_n}\) on the actual scalar product domain. We compare exact uncapped indices in this lattice, and specify separately a weaker common-depth bound below.

Pure band assignment of a given original word does not move its two aggregate endpoint scores: these were invariant under the physical swap. In particular the sharp construction below keeps the original per-word endpoint laws. This setup is distinct from asking how much rank of the **one already-built crossed source graph** survives an additional affine filter. Here we may replace that graph by any new primitive section in the stated class.

## 2. Forced words and their actual earlier rows

Membership in (2) gives the following exact table for the eight named words:
\[
\begin{array}{c|l}
 \text{permitted band}&\text{words}\\ \hline
 A\text{ only}&LK,\ HL,\ KH\\
 B\text{ only}&MH,\ HK,\ KM\\
 A\text{ or }B&LL,\ MM .
\end{array}                                                            \tag{3}
\]
For a word with one low factor, all four coordinates are divisible by \(q\). Since the reduction of \(u\) has a primitive coordinate line modulo \(q\), membership in (2) then requires the distinguished coordinate itself to be divisible by \(q^2\). This gives the four one-low exclusions directly from the actual \(7,2\) entries. For the unscaled high–high words, \(KH\) in \(A\) and \(HK\) in \(B\) give \(u\). In the opposite band the corresponding vector is \((14,-49,4,-14)^t\), not on the line of \(u\) modulo \(q\). The two low–low words pass both tests.

Write \(F_A,F_B\) for the integral spans of the forced triples in (3). Relative to the full raw lattices \(P_A,P_B\), the absolute normalized determinants of completion by the two optional words are
\[
 \begin{array}{c|rr}
 & LL&MM\\ \hline
 A&196&2189=11\cdot199\\
 B&2581=29\cdot89&196 .
 \end{array}                                                           \tag{4}
\]
For example, before dividing by \([\,\mathbb{Z}^4:P_A\,]=q^4\), the first-band determinant with \(LL\) is \(q^4\cdot196\). The other three follow by the same four-column determinant on the literal marks. Each forced triple is primitive **inside its raw lattice**: any index in its primitive closure divides both completion determinants in that row, which are coprime. The three forced words are therefore an integral basis of the respective rank-three earlier summand. In the remaining primitive rank-one quotient, the absolute coefficients of the two optional words are precisely the entries of (4). These integer statements carry the same earlier rows and quotient maps to all ordinary reductions.

The factorwise requirement cannot be removed from (3). For example the original \(LK\) on \(BA\) is \(v=q(2,0,7,0)^t\notin P_B\), but \(qv\in P_B\). The original \(LL\) on \(AB\) is \(w=q^2 e_1\) and \(w/q\in P_A\). Thus the genuine two-block vector \(v\otimes w=(qv)\otimes(w/q)\) lies in \(P_B\otimes P_A\) although the first factor fails the named earlier row test. This is why final product membership alone does not force the allocation proved here.

## 3. Exact uncapped growing-word excess

In a fixed literal band pattern \(\varepsilon\), filter its retained tensor lattice by the subsets \(O\subseteq\{1,\ldots,n\}\) in which the remaining rank-one quotient (rather than the rank-three earlier summand) is used. Concretely, one may complete each primitive forced triple to a basis of \(P_{\varepsilon_i}\); use the lower ideals of subsets in the resulting tensor filtration. This is independent of the completion as a filtration by the actual earlier summands. Its grade for \(O\) has rank \(3^{n-|O|}R\).

A source tuple has an actual set of optional positions \(O\), those whose names are \(LL\) or \(MM\). Its image can only appear in grades indexed by subsets of \(O\), since a forced factor is in its actual earlier summand. In each band pattern, for every downward ideal, generic injectivity consequently bounds the sum of the corresponding source ranks by the bounded target ranks. Every such inequality is an equality. Indeed, summed over all \(2^n\) patterns, the prescribed source rank of tuples with optional set exactly \(O\) is
\[
 2^{|O|}6^{n-|O|}R=2^n 3^{n-|O|}R,
\]
which equals the summed target grade ranks. Sum this equality over the ideal: a strict inequality in one pattern would make the totals unequal. Taking a linear extension of the subsets yields the exact grade ranks for the chosen map.

In grade \(O\), a retained source tuple has a scalar multiplier equal to the product of its optional entries from (4). The other coordinates are the actual forced basis directions of their rank-three rows. After factoring those optional multipliers, the remaining map in each grade is still integral and generically full, so its index is nonnegative. Scalar multipliers contribute their logarithms times their primitive source ranks. The total uncapped index adds along this filtered diagram: the exact source image meets an earlier primitive target lattice in the image of its earlier source, by generic injectivity and the exact filtered rank equality. This is a calculation of **uncapped** indices before any reduction, not a sum of capped indices of the triangular grades.

At each site the sum of original occupations of \(LL\) and \(MM\) is \(M/4\). Every optional multiplier is at least \(196\). Thus the weighted excess over the prescribed raw tensor lattices is at least
\[
                      n\,\frac M4\log196
                           = \boxed{\frac{nM}{2}\log14}.
\]
It is attained on the original marks by making the literal assignment \(LL\) to \(A\) and \(MM\) to \(B\), retaining the six forced words, and tensoring this choice. It preserves the score laws and every tuple occupancy, satisfies the factorwise earlier-row tests, and has relative determinant \(196^2\) per paired block. The ordinary tensor index, multiplied by the actual scalar ranks, gives the displayed optimum.

## 4. A separate common-depth bound

There is a finite-depth test of a nonvanishing part of the excess, without assuming additivity of clipped grades. Fix one paired position. Project to its last rank-one row and retain the whole other target factors. Summed over the patterns with that position set to \(A\), the target rank of this quotient is \(M/8\); the same is true with the position set to \(B\). Let \(x\) be the total rank of \(LL\) at this position assigned to \(A\), and \(y\) the rank of \(MM\) assigned to \(B\).

At either \(2\) or \(7\), in the \(A\) quotient \(LL\) is zero modulo \(p^2\) and only the \(MM\) rank \(M/8-y\) can fill it; at \(B\) it is instead the \(LL\) rank \(M/8-x\). Thus the relative depth-two deficit is at least \(2(x+y)\) at each of these primes. At each of \(11,199\), only \(LL\) can fill the \(A\) quotient modulo \(p\), so the deficiency there is at least \(M/8-x\). At each of \(29,89\), only \(MM\) in \(B\) can fill the corresponding quotient, giving at least \(M/8-y\). These are direct upper bounds on the lengths of projected **raw images**, not determinant estimates for arbitrary choices of independent generators. Their weighted sum is at least
\[
 \begin{split}
 2\log14(x+y)
   + \log2189\left(\frac M8-x\right)
   + \log2581\left(\frac M8-y\right)
   \ \ge\ \frac M2\log14 .
 \end{split}
\]
The relative bounds are visible at ordinary depth \(h\ge2n+2\) in the original coefficient coordinates. At 2 and 7 each \(P\) contains \(q^2\) times the complete four-coordinate lattice, so \(p^h\) times the original ambient is contained in \(p^2\) times the retained tensor target at the indicated depth. At the other four primes this target is a unit lattice. The bound just proved is not the linear-in-\(n\) uncapped estimate of §3; that estimate used an exact triangular index sum, which one must not repeat with independent clips on its grades.

## 5. One real determinant budget

A second literal allocation, \(MM\) in \(A\) and \(LL\) in \(B\), uses each of the same eight original words once and has determinant \(5649809q^8\), since \(5649809=2189\cdot2581\). Its tensor powers are actual literal coefficient minors on the original paired chart, using every ordered tuple once. At arbitrary positive real prices of the original tuples, a single Cauchy--Binet monomial therefore gives a common log-squared determinant budget of at least
\[
            2n\,8^{n-1}R\log(5649809q^8)
\]
after subtracting the original tuple price monomial. It pays the best source-filter-preserving common section of §3, whose corresponding determinant cost is \(2n\,8^{n-1}R\log(196^2q^8)\). The reserve is
\[
            2n\,8^{n-1}R\log(5649809/38416)>0 .
\]
The prices need not factor by site, and the coefficient metric is transported once to the paired chart, not reset between its positions. This is a real budget for the stated actual local class; it is not an unrestricted mixed-list or full-window bound.

**Scope and checks.** The nontriangular paired source itself and its two literal raw outputs are the data of AP25X; the rank-three quotient determinant certificates (4) were independently replayed and the signed local membership table was checked in the exact integer coordinates of (2). The distinct obstruction for the one already-built witness uses a genuine growing affine first-site cut (or literal held projectors) and measures its retained **source rank**, not the optimizing arithmetic cost of replacement sections. This note measures the latter, under exact original tuple occupancies and factorwise earlier row retention. It does not assert that fixed endpoint sums alone force those earlier row conditions, and it explicitly allows the cross-factor denominator transfer in §2 when those conditions are omitted.
