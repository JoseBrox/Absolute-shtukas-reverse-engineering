# Three tensor factors do not attain the separate prime bounds

**AP-007.26d.2.** The two-factor sharpness result does not continue to three factors. On the unchanged original AP-007.26c template, and with arbitrary positive scalar rank \(R\), no projector-stable section simultaneously attains the three unavoidable-prime bounds from AP-007.26c. The obstruction comes from the fixed original name ranks. At rank one, the number of compensated words alone already prevents simultaneous sharpness at \(2221\). The majority-band tests at the other two primes rule out simultaneous sharpness for every positive scalar rank.

## 1. Fixed native problem and its three-site Latin blocks

Keep the original eight ordered names, two physical band types, actual two endpoint totals, true raw targets, and all source projections of AP-007.26b–C. In the proof use the same literal output site-unswap as in AP-007.26c. Keep exact target image at \(2,7\), actual whole raw containment on each pattern, and one total original source rank \(R\) per ordered tuple across patterns. No local factorwise containment is imposed: an occupied word is allowed to compensate positive and negative grades across sites. The AP-007.26b zero-total-surplus argument still requires every occupied word to have total grade zero.

As in AP-007.26c, after the output reordering, the simultaneous mod-\(2\), mod-\(7\) row data of one original named column are two disjoint bipartite \(2\times2\) groups. Their names in order \((r,c)=(0,0),(0,1),(1,0),(1,1)\) are
\[
        g=0:\ (LL,HL,LK,HK),\qquad g=1:\ (MH,KH,MM,KM).
\]
At three sites treat \(g,r,c,\sigma\) as binary triples, with \(\sigma\) the original band pattern (0 means \(\mathsf A\)). Let \(m_\sigma(g,r,c)\) be the actual scalar rank assigned to the word with these data on pattern \(\sigma\). The named rank fixes the sum over \(\sigma\) to \(R\) at each \((g,r,c)\). For fixed \((g,r,\sigma)\), the sum over \(c\) is \(R\) by exactness at \(2\); for fixed \((g,c,\sigma)\), the sum over \(r\) is \(R\) by exactness at \(7\). These identities follow from the actual residue rows of the normalized arrays, not from changing the order of the source labels. They apply also to primitive scalar subdivisions of a name which need not be coordinate lines.

A local grade is nonzero exactly when \(r_i\oplus c_i=\sigma_i\); then its type is \(g_i\oplus\sigma_i\) and its sign is \((-1)^{c_i}\) in the appropriate positive grade direction. At three sites a word of total grade zero either has no nonzero local grades, or has exactly two opposite nonzero local grades of the same type. Write \(\sigma_0=\overline{r\oplus c}\) for the all-locally-zero choice. Any other possible color is obtained by flipping just two bits \(i,j\) of \(\sigma_0\), with
\[
                 c_i\ne c_j,\qquad
             (r\oplus g)_i\ne(r\oplus g)_j .                       \tag{1}
\]
Indeed the second inequality is precisely equality of the two grade types once the first holds. Call these occupied choices *compensated*, to distinguish them from all-locally-zero words.

The parity of \(\sigma\) is thereby determined by the row and column parities. For each of the eight \(g\)'s the allocation splits into four independent \(4\times4\) blocks (the two parities of \(r,c\)), so there are thirty-two blocks. To identify the exact constraints of any one block, replace \(r\) by \(r\oplus g\) and, if necessary, complement it or \(c\) to make both parities even; relabel colors by the resulting fixed xor translate. This does not change (1). Rows and columns are now \(000\) and the three vectors of weight two. The row and column at \(000\) are forced. Index the other rows and columns by their one zero position \(i=1,2,3\). On the residual \(3\times3\) diagonal the locally-zero color is the distinguished color \(111\); on the two off-diagonal cells of any unordered pair \(ij\) the locally-zero color is the minor color \(ij\). The alternate for either off-diagonal cell of that pair is \(111\), and the possible alternates at diagonal \(i\) are the two minor colors \(ij\).

For each pair \(ij\), the rank of the alternate in each off-diagonal cell and each of the two corresponding diagonal cells is the same integer \(x_{ij}\). Indeed the row-\(i\) and column-\(i\) quotas for the minor color give the equality of the two off-diagonal changes with its diagonal usage at \(i\), and likewise at \(j\). The diagonal capacities are
\[
    x_{12}+x_{13}\le R,\quad x_{12}+x_{23}\le R,\quad
    x_{13}+x_{23}\le R,\qquad x_{ij}\ge0.                          \tag{2}
\]
With all the stated quotas this describes the exact allowable integer **rank tables** for a block; it does not assert that every table gives a sharp raw section at the other primes. At \(R=1\) it gives exactly four block possibilities: no move or one of the three interchanges on the indicated \(2\times2\) cells. In each block the compensated rank is \(4(x_{12}+x_{13}+x_{23})\), at most \(4\lfloor3R/2\rfloor\). Write
\[
   X=\sum_{\text{blocks}}\sum_{i<j}x_{ij},\qquad
   \Delta=192R-4X\ge0 .
\]
Then \(\Delta\ge64\) for odd \(R\). For even \(R\), \(\Delta=0\) occurs only with \(x_{12}=x_{13}=x_{23}=R/2\) in every block. Each block's distinguished color has constant \(g\oplus\sigma\) in its three positions; for the minor colors this type triple is nonconstant. Consequently each pattern is distinguished in four of its sixteen blocks, and minor in the other twelve.

## 2. Depth-one obstruction at the three structural primes

Let \(A_\sigma\) be the compensated input rank on pattern \(\sigma\), so \(\sum_\sigma A_\sigma=4X\). At \(2221\) the all-locally-zero words span only the tensor of three rank-three zero-grade hyperplanes, dimension \(27\) per scalar rank. Hence the actual mod-\(2221\) rank on pattern \(\sigma\) is at most \(27R+A_\sigma\). The AP-007.26c odd quotient has deficiency \(d_3=13\), so reaching its rank \(51R\) requires \(A_\sigma\ge24R\). The total depth-one loss beyond the old \(104R\) lower bound is at least \(\Delta\). In particular when \(R=1\) total rank is at most \(344\) of \(512\), a loss of at least \(168\) instead of \(104\). This is a global constraint: a single original three-site pattern can reach rank \(51\) in isolation.

Now for a pure pattern test its named other prime, \(4409\) on \(\mathsf A^3\) or \(4801\) on \(\mathsf B^3\). The same \(27R+A_\sigma\) bound applies, so hitting the AP-007.26c rank limit \(51R\) again needs \(24R\) compensated rank. On each mixed pattern test \(4409\) if it has two \(\mathsf A\) sites, and \(4801\) if it has two \(\mathsf B\) sites. The zero-grade span has dimension \(3^2\cdot4=36\) there: at the pertinent extra prime its pure band has a rank-three zero-grade span and the other band has unit zero determinant. Thus to avoid an extra deficit at that prime a mixed pattern needs at least \(28R\) compensated rank. Summing these eight tests, all at primes **other than \(2221\)**, the excess over the two established pure-pattern \(13R\) losses is at least
\[
             2(24R)+6(28R)-4X=24R+\Delta .                        \tag{3}
\]
This already rules out simultaneous sharpness at the three primes for every \(R\), even without a finer calculation at \(2221\). It uses the actual native coefficients and the same original scalar witnesses; arbitrarily changing the source ranks would invalidate (2).

## 3. Distinguish the three structural bills from total index

The canonical all-locally-zero three-factor section is an admissible pure original section. Its total relative index is
\[
                     (2221^2\cdot4409\cdot4801)^{192R},
\]
with exponent totals \((384R,192R,192R)\) at the structural primes. For comparison, tensor the AP-007.26c two-factor both-switch selection with the actual canonical third factor. Its totals improve to \((256R,96R,96R)\) at these primes, but its **absolute** total index strictly increases: if \(T_2\) denotes the rank-one AP-007.26c both-switch total and \(S=|D_A D_B|\), this three-factor index is \(T_2^{8R}S^{64R}\). AP-007.26c's exact comparison gives \(T_2>S^{16}\). Both candidates are pure genuine original selections, hence use the same original tuple-price minor and fixed real budget, rather than a favorable renorming. Thus reducing all three structural exponents need not minimize the all-prime total. Nothing here claims an exact total-index optimizer at three factors or a bound for unrestricted coefficient changes.

The independent exact replay in `computations/marked-projector-primes` checks the original parity-block incidence and the finite rank tests.
