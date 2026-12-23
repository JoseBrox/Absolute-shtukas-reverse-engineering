# One common \(2\)- and \(7\)-unit section on a crossed count-row union

One set of original source words can meet both true score tests and give nearly the full ordinary image at \(2\) and \(7\) on a fixed-count original row union. The construction uses the same labelled columns at both primes and in both readings. Its first-row fraction is a sufficient condition for the two-piece recipe described here, not a threshold for all possible source selections.

## 1. Original source choices on one common split

Use the two [compensated crossed readings](supporting-windows-for-compensated-crossed-apertures.md) also used in [the common count-row witness](one-original-source-section-for-a-crossed-count-row-union.md). Denote by \(s\) the reading with \(A_2\) high and \(V\) at baseline and by \(t\) the reading with \(A_2\) low and \(V\) moved. Keep the original six right directions, their original strict right domains and scores, the 24 original columns, and the original \(q=(2,7,7,2,2,7)\). In a left companion of aperture \((A,V)\), with \(c=A-U\) and the original fixed \(U\), the four true scores are
\[
             S_1+A+c,\qquad S_2-U,\qquad S_3-V+c,\qquad S_1+V+c.
\]
Every reading uses its own original full-array means and its own two full score tests. These are unpadded score-only windows, without an extra exact label count.

For each \(N\) prescribe a count \(k\) of first-left-coordinate slots. Keep every original left coefficient pattern of count \(k\), with all original right coefficient rows. Denote the left coordinate projection by \(\Pi_k\), its transpose inclusion by \(J_k^{\rm inc}\), and the full rank of the union target by \(M_k=3^N\binom Nk\). The first-row fraction is \(\theta_N=k/N\). These are the original coordinate rows and their inherited metric.

Choose one physical \(T\) on the original left support, the same for all right names and both readings. Use the genuine primitive target split \(P_T\oplus Q_T\), and the actual \(R_T\) graph projecting isomorphically to \(Q_T\) along \(P_T\). The following labels are choices of source words, not changes to their scores or to either actual window.
- **Baseline.** On top \(P_T\) use literal labels 1 and 2, both on \(P_T\). On the bottom use labels 3 and 2 on literal \(R_T,Q_T\). Thus the first pivot uses the opposite-frame 1/3 sources and the second is **pure label 2 on the whole left carrier**, in its actual split \(P_T,Q_T\). Its score remains \(S_2-U\) on both pieces. In pivot order the top and bottom matrices are \(I_2\) and \(\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)\).
- **Improved selection.** On top replace the second pivot by original label 3 on \(P_T\); leave the bottom as above. Now the top and bottom matrices are \(\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\) and \(\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)\). On top label 3 reads its own \(S_3\) in the actual \(S_1,S_3\) opposite frame. At bottom it remains on the original \(R_T\) graph and reads the same original \(S_3\); bottom label 2 reads \(S_2\) on \(Q_T\).

The common physical split suffices for both lists; label 4 is used in neither. In particular these input choices need not lie in the nominal left strict domains of either crossed reading. Admission is by the actual full-array score tests.

## 2. A simultaneous ordinary square on the original union

In a product of the original right chambers and the chosen physical left cells, take the actual pivotal source words with exactly \(k\) first pivots. There are exactly \(M_k\) distinct original words. As in the [original count-row construction](joint-section-on-an-original-fixed-count-row-union.md), the projected signed square factors as the tensor of the active original right triples, acting only on right coefficients, times the direct sum over right-name words of the left count-principal blocks. For left pivot matrices \(C_i\) these blocks are
\[
                  \Pi_k\left(\bigotimes_i C_i\right)J_k^{\rm inc}.
\]
This is a factorization of the signed original projected matrix, not a change of row coordinates for the real estimate.

In the baseline a strict flip at any nonidentity slot changes a first coordinate to a second, never the reverse. Such a term has a different count, so it drops under the projection and the count-principal blocks are identities. In the improved selection, order the upper slots as \(1<2\) and the lower slots as \(2<1\). The product is unitriangular in the local lexicographic order and its principal count restriction stays unitriangular. It need not be diagonal: one upper slot followed by one lower slot gives \(\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\) on the count-one block in the order \((1,2),(2,1)\).

In the original physical filtration right graph spill goes to earlier right pieces; if its right term is diagonal, left graph spill goes to earlier left pieces. Take a product order extending these relations. The fixed coefficient projection commutes with the physical projections and inclusions, and so preserves the direction of earlier spill. The original signed right triples have determinants \((-1,3,3,1)\); the actual terminal graph for minus names 1 and 2 is kept, with its earlier spill, and the terminal third minus uses \(Q_3\). The right factor is an ordinary local isomorphism at \(2,7\). The left count-principal matrices are units on their primitive physical grades. Successive solutions along those physical grades show that the full uncut selected map is a local isomorphism onto the original union at both \(2\) and \(7\), as well as a generic isomorphism. The same source selection is used at the two primes.

## 3. Admission under both original readings

Let \(x=T/\sigma\), \(a_T=\Phi(x)\), and \(\varphi=\Phi'\). In either list the first pivot's actual score mean on a companion is
\[
                    m_1=c+2\sigma\varphi(x)+(A+V)a_T-V.
\]
This follows from label 1 on \(S_1\ge-T\) and label 3 on \(S_3\ge T\). The baseline second-pivot mean is just \(-U\) from the pure original label 2 on the entire left carrier. The improved second-pivot mean is
\[
                              m_2=-U+(A-V)a_T .
\]
On the top, original label 3 on \(P_T\) has its \(S_3\) marginal truncated to \(S_3\le T\) in the opposite frame. At the bottom original label 2 on \(Q_T\) has \(S_2\ge T\). The two truncated first moments cancel, leaving \((c-V)a_T-U(1-a_T)\). This does not assign a score to the receiving coordinate of a graph.

The original right-name weights within each pair sum to one, so pair means are averaged equally. For a fixed pivot pattern of fraction \(\theta\), the selected left mean is \(\theta\overline m_1+(1-\theta)\overline m_2\). The right mean is exactly the original \(\alpha_R\), by the unchanged right positive section. Compare the selected left mean with each reading's own **full-array** \(\alpha_L\), not with a projected mean. The rational interval replay certifies the following strict reserves in each reading:
\[
\begin{array}{l|c|c|c}
\text{list}&T/\sigma&\theta&\text{left reserve}\\ \hline
\text{baseline}&3/4&887/1000&>\sigma/500\\
\text{improved}&3/4&859/1000&>3\sigma/5000\\
\text{improved}&763/1000&85865/100000&>9\sigma/10^6 .
\end{array}
\]
As a less delicate benchmark the improved split \(T/\sigma=76323/100000\) with \(k/N\to0.86\) gives a reserve greater than \(\sigma/500\) in both readings. For any fixed \(T\) the two pivot means satisfy \(m_1>m_2\) in each reading, so the positive reserves persist for larger limiting fractions. The strict margins make the construction stable under rounding counts.

For one fixed original word the two readings' left scores differ only by a deterministic sum of its original label additions. Their two lower inequalities reduce on that word to the stricter translated bound on its own original score path. The right condition is the same original test; take the stricter one if tolerances differ. Impose these actual tests on the primitive inputs of the chosen original words **before** the physical graph maps. Conditional on a fixed pivot pattern, the selected source laws on disjoint slots are independent, with finite exponential moments. The right mean is the true \(\alpha_R\), with tolerance \(\eta_N\ge2N^{-1/8}\), and both left means have fixed positive reserves. Concentration gives omitted rank \(O(3^Ne^{-cN\eta_N^2})\) per pattern. Summing these deletion counts only after the simultaneous union square has been proved gives
\[
                         \Xi_N=O(M_k e^{-cN\eta_N^2}).
\]
There is no inference of joint independence from separate projected ranks. The retained cut is primitive in the uncut source. Its ordinary image \(T_N\) lies in the ordinary meet \(J_N=I_{N,s}\cap I_{N,t}\) of the actual separately generated projected images, because each retained word passes both true tests with the same original coefficient.

### A bracket for this particular two-piece choice

For the improved list and a fixed reading, the part of its aggregated left mean depending on \(x=T/\sigma\) is
\[
       2\theta\sigma\varphi(x)
          +\bigl[\overline A+(2\theta-1)\overline V\bigr]\Phi(x).
\]
For \(0<\theta\le1\) its derivative is \(\varphi(x)\) times
\(\overline A+(2\theta-1)\overline V-2\theta\sigma x\). Therefore its global maximizing split is
\[
             x^*=\frac{\overline A+(2\theta-1)\overline V}
                            {2\theta\sigma}.
\]
At \(\theta=0.85864\) exact interval evaluation gives a strictly negative surplus in reading \(t\) even at that reading's optimal \(x^*\); the deficit exceeds \(\sigma/125000\). This rules out a common split with positive reserves at that fraction. The fixed \(T/\sigma=0.763\) at \(\theta=0.85865\) works in both readings by the table; \(T/\sigma=0.76323\) independently gives reserves greater than \(\sigma/125000\) there. Since the selected mean is increasing in \(\theta\) at every split, \(0.85864\)–\(0.85865\) brackets the positive-margin boundary **of this improved two-piece family**. It is not a necessary first-row fraction for other original-word selections, or a collapse result for the actual crossed images.

## 4. Ordinary caps and one inherited coefficient Gram

At \(p=2,7\) the uncut common section is a local isomorphism onto the original full union. Its retained image \(T_N\) is therefore primitive there and omits at most \(\Xi_N\) rank. Write \(C^{\rm amb}_{p,h}\) for the missing length modulo \(p^h\) in the full union. For every ordinary depth \(h\) and \(p=2,7\),
\[
 \begin{aligned}
 C^{\rm amb}_{p,h}(J_N)&\le h\Xi_N,\\
 C_{p,h}(I_{N,s},J_N)&\le h\Xi_N,\qquad
 C_{p,h}(I_{N,t},J_N)\le h\Xi_N .
 \end{aligned}                                                     \tag{1}
\]
The ambient bound holds for each endpoint as well. The last two caps are intrinsic in the actual endpoint axes. Indeed the endpoint quotient by \(T_N\) is a submodule of the torsion-free local target quotient by \(T_N\), with rank at most \(\Xi_N\), and the quotient modulo the meet and \(p^h\) has no greater length. All the inclusions here are ordinary inclusions before reduction. In particular the ambient and endpoint-relative caps are \(o(NM_k)\) at \(h_N=\lceil N^{5/4}\rceil\), and the generic rank of the meet is \(M_k-O(\Xi_N)\). These conclusions use the common unit section, not an equality of actual images. The right factor at \(3\) is not a unit; no \(3\)-adic conclusion is asserted here.

Use arbitrary common positive prices \(z_W\) on the original unpadded words. Write \(C_{N,k}^{\rm orig}\) for the original coefficient array restricted to precisely the union rows and
\[
                 G_{N,k}=C_{N,k}^{\rm orig}\operatorname{diag}(z_W)
                                       (C_{N,k}^{\rm orig})^t.
\]
In each sector price the very same signed square used above. A particular original paired label can be selected only where its right name is active; its normalized one-slot right-domain rank is at most \(5/6\). Thus capacities given by physical sector rank divided by \(5/6\) are feasible. Each pair uses distinct labels and the count restriction preserves distinct words. Tensor capacities therefore spend at most one on any original word, even for prices that do not factor over the slots. The actual capacity-weighted sum of the signed sector Grams is dominated by \(G_{N,k}\) in its inherited metric.

Jensen with the true product rank weights and these same signed squares yields, for \(\mathcal P\subseteq\{2,7\}\),
\[
\begin{aligned}
 &2\sum_{p\in\mathcal P}(\log p)\,C^{\rm amb}_{p,h}(J_N)
        +\sum_W d_W\log z_W\\
 &\qquad+M_kN\log(6/5)
     \le \log\det G_{N,k}
           +2h\Xi_N\sum_{p\in\mathcal P}\log p .
\end{aligned}
\]
Here \(d_W\) is the original common signed assignment before the combined score-test deletions, whose cost is charged through \(\Xi_N\). Indeed the determinants have no \(2\)- or \(7\)-valuation and the cap can only increase by the rank charge in (1). The ordinary and real estimates use the same common original words without a prime-dependent choice, a projected supporting threshold, or a replacement for the coefficient metric.

## 5. Exact controls and scope

The [standalone rational verifier](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/common-unit-count-union) certifies the reserves, the family-boundary bracket, the \(0.86\) benchmark, and the two-slot identity-versus-unitriangular count blocks. It uses alternating Gaussian integrals and rational \(\pi\) bounds, and does not simulate actual Gaussian admission. The claim concerns the prescribed original count-row union of the two indicated actual unpadded score windows. It gives no universal threshold, no \(3\)-adic depth estimate, and no assertion about assembling other row groups or norms on physical graph lifts.
