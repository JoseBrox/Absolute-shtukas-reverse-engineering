# A common price for a compensated prefix filtration

**AP-007.25z.2.** On the original crossed-word patch, factorwise retention of the earlier raw row lattices has a positive surcharge. A weaker and literal prefix filtration requires each named prefix to land in the actual earlier raw image, and it permits a strictly cheaper common section. The construction below preserves the **whole original right and left score distributions in each exact ordered source name**. It uses no identification of the two bands merely because their ranks match.

## 1. The original targets, columns and profiles

Use the paired chart of [the section across opposite tied bands](a-two-word-section-across-opposite-tied-bands.md). Its two actual physical patterns are \(AB\) and \(BA\), identified on their scalar domains by the literal site permutation. Denote the patterns here by \(A_0,B_0\) to distinguish them from the individual bands. The true two-slot word coefficients, in the common transported charts, are
\[
 c_{A_0}(ij)=q^{k_{ij}}v_i^A\otimes v_j^B,\qquad
 c_{B_0}(ij)=q^{k_{ij}}v_j^A\otimes v_i^B,\qquad
 k_{ij}=\mathbf1_{i\in\{L,M\}}+\mathbf1_{j\in\{L,M\}},
\]
where \(q=14\), the normalized low vectors are \(L=e_1,M=e_2\), the high vector is \(H=(7,2)^t\) in both bands, and \(K=(2,7)^t,(2,-7)^t\) in \(A,B\), respectively. The eight exact original names are \(LL,LK,MM,MH,HL,HK,KM,KH\). The raw row lattices that are to be held at each earlier stage are
\[
 \begin{split}
 P_A&=\mathbb Zu+(q\mathbb{Z}\oplus q\mathbb{Z}\oplus q\mathbb{Z}\oplus q^2\mathbb{Z}),\\
 P_B&=\mathbb Zu+(q^2\mathbb{Z}\oplus q\mathbb{Z}\oplus q\mathbb{Z}\oplus q\mathbb{Z}),
 \qquad u=(14,4,49,14)^t.
 \end{split}                                                           \tag{1}
\]
They are the two literal raw outputs of the original paired witness, with index \(q^4\) each. Use their actual presented row filtrations and the same original scalar residual object \(E\). In particular all later tests of membership in tensor products of \(P_A,P_B\) mean membership in those raw images, not in their saturations.

For reference, the factorwise-retained literal section is
\[
                A_0:(LL,LK,HL,KH),\qquad B_0:(MM,MH,HK,KM).             \tag{2}
\]
Its determinants have magnitudes \(196q^4\) in each band pattern. It is the minimizing factorwise section in the AP25Y retention class; its weighted uncapped excess above \(P_A\oplus P_B\) is \(2\log196\) per unit residual rank. The source rank convention is **one full residual copy for each exact original word name**. Tensor tuples below retain that convention, not merely aggregate counts of the four letters.

## 2. A shared prefix row test that does not reset at every factor

For an ordered tuple of genuine input words \(\mathbf w=(w_1,\ldots,w_n)\), and a retained actual physical pattern \(\varepsilon=(\varepsilon_1,\ldots,\varepsilon_n)\), require at each marked prefix \(j\) that
\[
           c_{\varepsilon_1}(w_1)\otimes\cdots\otimes c_{\varepsilon_j}(w_j)
                         \in P_{\varepsilon_1}\otimes\cdots\otimes P_{\varepsilon_j}.
                                                                          \tag{3}
\]
Here \(P_{A_0}=P_A,\ P_{B_0}=P_B\). This is a prefix test on each *retained named source path*, with its later names still recorded. It does not assert that forgetting those later names leaves an independently full section on the prefix. It is part of the shared filtration in addition to the actual physical source band projectors and the two exact original score cuts.

For each prime, the condition (3) has a literal row-coordinate test. In the actual integral bases of (1), let \(\delta_p(w,\varepsilon)\) be the smallest valuation of the rational coordinates of its true column \(c_\varepsilon(w)\) with respect to the displayed raw lattice. A product column has a nonzero entry attaining the sum of the individual minima: choose a minimizing nonzero factor entry in every position. Conversely every entry has valuation at least that sum. Thus (3) is **equivalent** to every prefix sum of the corresponding \(\delta_p\)'s being nonnegative, at every prime. There is no claim of independence of prime lengths of arbitrary marked diagrams here; this is the valuation test on an actual tensor coefficient column. Coefficients integral in these bases provide the same witness in the original raw row generators at ordinary reductions, and the disjoint primitive scalar factor can be restricted by its actual cut. The test does not equate separately clipped local presentations with the retained whole or commonly restricted raw row (1).

In particular earlier surplus can be retained. Resetting the test at each isolated factor would instead require each individual \(\delta_p\ge0\), which is the stronger AP25Y factorwise condition.

## 3. Exact four-block exchange in the original physical bands

Take four disjoint copies of the paired chart. Begin with the tensor powers of (2), a generically full section preserving the original source band projectors. For each of the four **ordered** choices \(a,b\in\{LL,MM\}\), let \(\varepsilon_a,\varepsilon_b\) be their bands in (2). Exchange the following two exact original tuple names between their original patterns:
\[
 \begin{array}{c|c|c}
 \text{named tuple}&\text{old pattern}&\text{new pattern}\\ \hline
 (a,b,LK,MH)&(\varepsilon_a,\varepsilon_b,A_0,B_0)&(\varepsilon_a,\varepsilon_b,B_0,A_0)\\
 (a,b,MH,LK)&(\varepsilon_a,\varepsilon_b,B_0,A_0)&(\varepsilon_a,\varepsilon_b,A_0,B_0).
 \end{array}                                                            \tag{4}
\]
All other assignments stay fixed. These four exchanges remove one column from and insert one into each of eight distinct patterns. Every name stays in exactly one pure physical pattern, so all source band projectors act and every exact original name retains its occupation. No mixing or identification of source names is involved.

In each exchange the two physical domains are identified by an actual permutation of the last two paired blocks, retaining the internal site positions within each block. This permutation preserves the multiset of actual \(A,B\) bands, and the entire unshifted right and left score sums. For each retained original labelled tuple the label-dependent offsets are sums of its original delays and do not change. By the exact two-site score formulas of the paired chart, the two aggregate endpoint functions agree identically under the physical swap. Thus every pair of original aggregate endpoint threshold conditions cuts the exchanged source on the same transported scalar domain. Individual block-local band occupancies may change; the band projector, the ordered word label, and the actual total score restrictions do not. In particular this exchange is not a coefficient move between patterns with different inventories of physical score bands.

Here are exact certificates for the newly used row columns. With ordinary coordinate order in the paired chart, one choice of integral basis matrix for each lattice in (1) is
\[
 H_A=\begin{pmatrix}14&0&0&0\\0&14&0&4\\0&0&14&7\\0&0&0&14\end{pmatrix},\qquad
 H_B=\begin{pmatrix}196&56&98&0\\0&2&0&0\\0&0&7&0\\0&0&0&14\end{pmatrix}.
\]
The two helper coordinates are \(H_A^{-1}c_{A_0}(LL)=(14,0,0,0)^t\) and \(H_B^{-1}c_{B_0}(MM)=(0,0,0,14)^t\). The two locally forbidden coordinates are
\[
 H_A^{-1}c_{A_0}(MH)=(0,-4/7,6,2)^t,\qquad
 H_B^{-1}c_{B_0}(LK)=(-48/7,0,14,0)^t .
\]
Thus at primes \(2,7\) the successive local valuation pairs of either moved tuple in its **new** pattern are \((1,1),(1,1),(1,-1),(1,-1)\). The retained prefix sums are respectively \((1,1),(2,2),(3,1),(4,0)\), and all other prime valuations are nonnegative. Every moved tuple satisfies (3) at every prefix. It fails the isolated row test in both exchanged positions at \(7\). The unchanged tuples satisfy (3) by their factorwise membership. This proves ordinary integral membership in the actual earlier raw rows and the whole product row lattice.

## 4. Determinants and the positive arithmetic saving

In the two bases (2), replacing \(LK\) in \(A_0\) by the true original \(MH\) changes the signed determinant from \(-196q^4\) to \(-16q^4\). Replacing \(MH\) in \(B_0\) by \(LK\) changes it from \(196q^4\) to \(-16q^4\). Thus the requisite two replacement coordinates are \(4/49\) and \(-4/49\). These rational numbers are only used to compute determinants in the retained reference bases. The actual moved columns were already proved to be integral in the **global** retained row lattice; no local division by 7 is used as a witness.

In each affected four-block pattern its one replaced column has replacement-coordinate magnitude \((4/49)^2\) by tensor multiplication of the two changed coordinates and the two unchanged helper coordinates. A two-column exchange across the two patterns has absolute determinant ratio \((4/49)^4\). The four exchanges have disjoint affected patterns, so their joint determinant ratio is
\[
                            (4/49)^{16}=(2/7)^{32}.
\]
The section is generically invertible on every pattern. In ordinary coefficient normalization its dimension is \(8^4\), and its absolute integral determinant is
\[
                D_Z=(196^2q^8)^{\,4\,8^3}(2/7)^{32}.                   \tag{5}
\]
Thus the new excess indices relative to the original product lattice add 32 at 2 and remove 32 at 7 compared with the minimizing factorwise section; at other primes no change occurs. The weighted uncapped excess is strictly smaller by \(32\log(7/2)\) per unit scalar residual rank. This is a constructive improvement, not a claim that the resulting raw image equals the entire product lattice.

## 5. Growing words and one common real budget

Repeat the four-block construction in \(r\) disjoint copies, and write \(n=4r\), \(R=r(E^{\boxtimes n})\), \(D=8^4\). The primitive scalar factor is the same under every physical swap. Prefix membership across the repeated blocks follows by adding the nonnegative ledger totals from the completed four-block pieces to the internal prefix sums of the current piece. Every original ordered tuple has exactly one assigned pure band pattern, and its two score laws are transported by the product of the actual permutations of the exchanged pairs. The source transport and prefix membership hold after restricting by the actual aggregate score cuts. The displayed determinant and common price bound are for the whole paired patch or a common scalar restriction, not for arbitrary separate word-dependent clips. No fullness is asserted for a raw image independently recomputed on a shorter prefix.

The exact saving relative to the factorwise optimum is \(32rD^{r-1}R\log(7/2)\) by the determinant formula for products. The scalar rank \(R\) multiplies the ordinary coefficient-lattice calculations. One can read the entire index of this **fixed repeated construction** once depth exceeds a constant times \(r\) at each prime, since the four-block matrices are fixed integral matrices and their Smith exponents add under tensoring. This is not a uniform claim about arbitrary sections or independently clipped triangular grades. No clipped lower bound for full unrestricted windows is used.

There is one common real budget at arbitrary positive prices of original tuples. The alternative literal allocation on a single paired block, \(MM\) in \(A_0\) and \(LL\) in \(B_0\), with the forced other words unchanged, has integral determinant magnitude \(5649809q^8\); the relative determinant factors in the two raw lattices are \(2189,2581\). This alternative respects the original names and the stronger factorwise filter. Its tensor power uses each ordered tuple exactly once in the same common transported coefficient chart. The Cauchy--Binet monomial for that particular matrix therefore gives
\[
 \log\det G(z)-\sum_{\mathbf w}\log z_{\mathbf w}
       \ \ge\ 2n\,8^{n-1}\log(5649809q^8)
\]
for arbitrary positive original tuple prices. On the marked patch both sides are multiplied by \(R\). This is one shared upper allowance for the real log-squared determinant cost of the new section, not a separate choice of prices for the two primes or for each band. Comparing (5) with this monomial gives a margin
\[
 R\left[2n\,8^{n-1}\log(5649809/38416)
                  +64rD^{r-1}\log(7/2)\right].
\]
The coefficient metric is transported once; the pure band assignments introduce no additional source graph length. Thus the useful prefix filtration admits and pays for a strictly better common arithmetic section than the factorwise reset did.

**Scope and verification.** The factor equations (1), the raw chart, and the equality of the two aggregate score functions under the physical permutation are the original [AP25X paired section, commit fc9e49d9](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fc9e49d9206021fbfcb6b1e2ba29697fd39abb61/research/foundations-rebuild/a-two-word-section-across-opposite-tied-bands.md). The two signed replacement determinants, the actual Hermite basis coordinates, and all four helper-case pattern assignments were independently checked in exact arithmetic. The comparison uses the same actual raw targets and retained original tuple names. It is a positive construction under the stated prefix test on the genuine paired patch; it is not an all-prime zero-residue result or a lower bound for full unrestricted endpoint windows.
