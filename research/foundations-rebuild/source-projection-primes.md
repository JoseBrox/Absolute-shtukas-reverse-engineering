# The exact primes of the source projection obstruction

**AP-007.26c.3.** On the original unperturbed AP-007.26b array, \(2221\) is not the only unavoidable extra prime. The original source projectors also force a defect at \(4409\) on the all-\(\mathsf A\) pattern and at \(4801\) on the all-\(\mathsf B\) pattern. These are exactly the unavoidable primes, at every tensor power and scalar rank under the full original marked constraints. At the first two-factor compensated case the sharp losses at all three primes are realized simultaneously. Minimizing those three losses is different from minimizing the total arithmetic index.

## 1. Keep the actual source names and the two physical bands

Use precisely the actual two-band auxiliary switch, retained eight ordered names \(LL,LK,MM,MH,HL,HK,KM,KH\), common scalar restriction, and full raw targets of AP-007.26b. In its notation write \(q=14,\ p_*=2221,\ b=-4441\), and set \(a=1\). The normalized columns use
\[
             L=(1,0),\quad M=(0,1),\quad H=(7,2),\quad
             K_A=(2,7a),\quad K_B=(2,7b).
\]
For rank and determinant calculations only, undo the output site transposition in \(\mathsf B\). Thus the original ordered name \(ij\) has normalized column \(v_i^A\otimes v_j^B\) on \(\mathsf A\), and \(v_i^B\otimes v_j^A\) in these reordered output coordinates on \(\mathsf B\). This transposition changes no integral index, scalar witness, or original source name. The scaling by \(q^{k(ij)}\) and actual two endpoint totals are unchanged.

Consider sections retaining every source projector and each original ordered name's total scalar rank \(R>0\), with true whole raw tensor containment and exact target image at \(2,7\), as in AP-007.26b. Its surplus argument shows every occupied word has total grade zero; compensation **between** tensor factors is allowed. The local zero-grade sets are
\[
 \mathsf A:(LK,MM,HL,KH),\qquad \mathsf B:(LL,MH,HK,KM).
\]
The two ordered opposite-grade pairs are \((LL,HK),(MH,KM)\) on \(\mathsf A\), and \((MM,KH),(LK,HL)\) on \(\mathsf B\). This notation does not assume local zero grade.

## 2. Two more odd obstructions on the original pure patterns

Keeping \(a,b\) symbolic only in this calculation, the two zero-grade determinants, up to sign, are
\[
 D_A=2401ab-196b+16,\qquad D_B=2401ab-196a+16.
\]
At the actual \(a=1,b=-4441\), these are \(-2221\cdot4409\) and \(-2221\cdot4801\). The numbers \(2221,4409,4801\) are primes, as checked by trial division through their square roots (at most \(69\)). The following identities explain why each zero determinant root produces the same odd-degree obstruction, not just a vanishing minor.

In the stated output coordinates, use the functionals
\[
       f_A=(-14b,4,49b,0),\qquad f_B=(0,49b,4,-14).
\]
On each band three of the zero-grade columns are independent and killed by the functional. For \(A\) take \(LK,MM,HL\), whose independence follows from the visible coordinates and \(b\ne0\); for \(B\) take \(LL,MH,KM\), with the same conclusion. The fourth value is the corresponding \(D\). At the primes in question \(a,b,2,7\) are units, so these assertions hold over the residue field and the zero-grade spans are exactly \(U=\ker f\).

Normalize the four nonzero-grade columns by their \(f\)-values, in the pair orders of §1. The values are
\[
 (-14b,196b,343b,8)\quad\text{for }\mathsf A,\qquad
 (-14,196b,343ab,8)\quad\text{for }\mathsf B.
\]
On \(A\) the double midpoints of the two opposite pairs are
\[
 (0,\tfrac14,\tfrac1{49b},\tfrac1{14}),\qquad
 (0,\tfrac14,\tfrac1{49b},\tfrac2{343b}+\tfrac{7a}8),
\]
and their fourth-coordinate difference is \(-D_A/(2744b)\). On \(B\) the double midpoints are
\[
 (\tfrac1{14b},\tfrac1{49b},\tfrac14,0),\qquad
 (\tfrac2{343ab}+\tfrac78,\tfrac1{49b},\tfrac14,0),
\]
and their first-coordinate difference is \(-D_B/(2744ab)\). The two double half-differences have a \(2\times2\) minor \(1/(28b)\) on the first two \(A\) coordinates and \(-1/28\) on the last two \(B\) coordinates, up to row or column signs. Thus mod a stated root prime the normalized pairs are \(w\pm z_1,w\pm z_2\), with the \(z_i\) independent in \(U\) and \(w\notin U\). Decompose \(U=\langle z_1,z_2,u\rangle\).

The AP-007.26b odd quotient now applies identically on \(\mathsf A^N\) at \(4409\) and on \(\mathsf B^N\) at \(4801\), while it still applies to every mixed pattern at \(2221\). In detail split by the positions assigned \(u\). In the remaining tensor positions, opposite pairs in both orders give \(w\otimes w\) and \(w\otimes z_i-z_i\otimes w\), modulo the degree-zero words (use \(z_i\otimes z_i\)). Thus even \(w\)-multiplicities vanish, and surviving odd words are indexed by the unordered counts of \(w,z_1,z_2\). Conversely multiplication into the symmetric algebra followed by truncation to odd \(w\)-degree detects each of these counts, since every selected opposite pair multiplies to \(w^2-z_i^2\). The exact rank defect in each stated pattern is
\[
     d_N=\sum_{m=0}^N \binom Nm\left\lfloor \frac{(m+1)^2}4\right\rfloor
          =2^{N-4}(N^2+5N+2).
\]
This is also the full relative Smith defect of the union of **all** degree-zero offers at the specific prime and pattern: \(d_N\) exponents one. Indeed \(v_p(D_A)\) or \(v_p(D_B)\) is one, so each local zero-grade lattice contains \(p\) times the ambient lattice. Lift \(p w\) at one odd \(w\) position by that lattice, and lift the remaining even \(w\)'s using balanced pairs modulo \(p\). This fills the missing classes in the intersection of the degree-zero integral span with \(p\) times the ambient lattice after dividing by \(p\) and reducing. Multiplication by \(p\) fills the other classes. Nakayama gives containment of the entire \(p\)-multiple. Thus these are actual Smith obstructions, not just synthetic determinant vanishing.

Every admissible named projector-stable section has depth-one charges at least \(2^Nd_NR\) at \(2221\), \(d_NR\) at \(4409\), and \(d_NR\) at \(4801\). The last two charges already occur on the respective pure patterns and show that the \(2221\) quotient does not exhaust the unavoidable arithmetic loss. Conversely, in each factor choose the canonical all-local-zero placement, taking the four indicated original names on each band. This is one legitimate tensor section, exact at \(2,7\), with normalized local determinants \(D_A,D_B\); its raw relative index has no other primes. Since it uses pure original columns and each tuple once per scalar rank, an actual Gram minor has precisely its complete tuple-price product. Thus no other prime is unavoidable under the same real budget either. This identifies the unavoidable **prime set**, not the optimal exponents in all tensor powers.

## 3. Exhausting the two-factor allocations

There is exact simultaneous attainment of the stated bounds on the **three specified primes** for \(N=2\). First take \(R=1\). After the literal site-unswap of the output, the paired mod-\(2\) and mod-\(7\) normalized residue coordinates of the eight names form two complete bipartite \(2\times2\) graphs. Their names in order \((r,c)=(0,0),(0,1),(1,0),(1,1)\) are
\[
 g=0:\ (LL,HL,LK,HK),\qquad
 g=1:\ (MH,KH,MM,KM).
\]
Here \(r,c\) denote the two rows in the paired mod-\(2\)/mod-\(7\) row classes; for \(g=0\) these row coordinates are \(00,01\) and \(00,10\), and for \(g=1\) they are \(10,11\) and \(11,01\). The two-factor ranges in each group \(g\in\{0,1\}^2\) are a complete bipartite \(4\times4\) graph. Color its edge \((r,c)\) by the original pattern \(\sigma\in\{0,1\}^2\), with band \(0=\mathsf A\), \(1=\mathsf B\). Exact ranks at both primes mean each color occurs once in each row and column; each original word must have exactly one color.

The grade table says that in the local band \(\sigma_j\) a name is nonzero-grade exactly when \(r_j\oplus c_j=\sigma_j\); its grade type is \(g_j\oplus\sigma_j\) and its sign is \((-1)^{c_j}\) after fixing the names of the two positive grade directions. The canonical color is \(\sigma=\overline{r\oplus c}\), with both local grades zero. Any other possible color must reverse both band bits, hence be its complement, and this is allowed exactly when \(g=\sigma\) or \(g=\overline{\sigma}\) and \(c\) has odd bit parity. In one such group there are just two rows, complements, on which a switch is allowed for the corresponding color pair. Preservation of the row and column permutations forces those two switches together in both complementary colors. Thus each of the four groups has precisely one independent binary choice, with no possible exchanges across the remaining colors. A direct enumeration of all allowed \(4\times4\) colorings from the original surplus pairs independently gives \(2,2,2,2\), hence sixteen global allocations. In either complementary color pair, there are two compatible groups whose switches can be selected independently, and both patterns in that pair share the choices.

Here is an exact determinant recipe sufficient to reproduce the following data. Number the two-bit vectors \(0,1,2,3\) and for each fixed \(\sigma\) take columns in lexicographic \((g,r)\) order. Put \(c=r\mathbin{\oplus}(3\mathbin{\oplus}\sigma)\), then replace \(c\) by \(c\mathbin{\oplus}3\) when the selected switch in the group \(g\in\{\sigma,\sigma\mathbin{\oplus}3\}\) is on and \(c\) has odd bit parity. Read the corresponding source name at each site from the displayed two tables, and take their actual \(16\)-coordinate normalized tensor column. Evaluate the determinant by exact fraction-free elimination. All resulting matrices have unit determinant at \(2,7\). The valuation tables, for no switch, either single switch, and both switches respectively, are
\[
\begin{array}{c|c|c|c}
 \text{pattern} & v_{2221} & v_{4409} & v_{4801}\\ \hline
 \mathsf{AA} & 8,5,4 & 8,5,4 & 0,0,0\\
 \mathsf{AB},\mathsf{BA} & 8,5,4 & 4,2,0 & 4,2,0\\
 \mathsf{BB} & 8,5,4 & 0,0,0 & 8,5,4 .
\end{array}
\]
For an additional reproducibility check, after taking absolute determinants and dividing by the indicated powers, the leading unit residues with both switches are \((927,2220,2338)\) on \(\mathsf{AA}\) and \((2046,658,386)\) on each mixed pattern, and \((1634,1307,4657)\) on \(\mathsf{BB}\), in prime order \(2221,4409,4801\). No source normalization by a nonunit is used in constructing the section. The ordinary \(q^{k(w)}\) factors are only removed when comparing to the same full raw target, whose index they exactly account for at \(2,7\) by the source counts.

Choose both switches in each complementary pair. This realizes \(d_2=4\) simultaneously on each of the four patterns at \(2221\), and on the two relevant pure patterns at the corresponding extra primes, with no loss at either extra prime on the mixed patterns. Repeating the construction in \(R\) primitive scalar coordinates scales these charges by \(R\); the actual minor pays its real determinant at arbitrary positive original tuple prices. This is optimal at the three specified primes for \(N=2\), including their actual depth-one charges.

For contrast, the zero-switch choice is the strict minimum of total absolute raw relative index over all sixteen allocations when \(R=1\). This compares all primes, so the criterion is the product of absolute normalized determinants. A single switch multiplies the product for its complementary pattern pair by a ratio strictly between \(1185/1000\) and \(1186/1000\). Both switches multiply the \(\mathsf{AA},\mathsf{BB}\) pair product by a ratio in \((1387/1000,1388/1000)\), and the mixed pair product by a ratio in \((1405/1000,1406/1000)\). These inequalities are exact cross-multiplications in the determinant recipe. The canonical minimum over the whole four-pattern source is
\[
                    (2221^2\cdot4409\cdot4801)^{16}.
\]
Minimizing the loss at the three structural primes can introduce further, avoidable primes in the determinant. This does not claim optimal total index for \(R>1\) or at higher powers.

Independently, direct residue enumeration of all degree-zero offers for \(N=1,2,3,4\) gave the ranks \(3,12,51,218\) at each of the three stated primes on its stated patterns (and at \(2221\) on both pure patterns). The structural proof, rather than these finite counts, supplies the all-\(N\) lower bounds. No general allocation achieving the exact \(d_N\) bounds at \(N>2\) is claimed. All statements keep the original ordered names, physical marks, full raw targets and score cuts; no fresh coefficient or altered real norm is part of the unperturbed calculation.

The independent exact replay in `computations/marked-projector-primes` checks the finite determinant table and rank quotas.
