# A joint section for an original fixed-count row union

Separate surviving row patterns need not give a surviving union. Here one square selection of signed original columns works on the whole union at once. In each original supporting reading, the selection retains nearly full rank when the fraction of first left coordinates stays above one half. Its ordinary cap bound and its priced coefficient bound use these same original columns.

## 1. The original rows and physical leaves

Use any of the four individually supported readings of the [compensated crossed-aperture square](supporting-windows-for-compensated-crossed-apertures.md), with the original right paths, the 24 original columns, and the fixed original \(q_r\) on each name \(r\). Impose that reading's two uncentered full-array cuts
\[
           Y_R\ge N(\alpha_R-\eta_N),\qquad
           Y_L\ge N(\alpha_L-\eta_N),\qquad
           \eta_N\to0,\quad\eta_N\ge 2N^{-1/8}.
\]
These are the original unpadded score-only windows. There is no additional word-frequency requirement or newly optimized score threshold.

For each \(N\) prescribe \(k\) between \(0\) and \(N\). Let \(W_{N,k}\) be the original left coefficient rows \(\mathbf a=(a_i)_{i=1}^N\), with \(a_i\in\{1,2\}\) and precisely \(k\) entries equal to 1. Keep all original right coefficient rows with every one of these rows. The target rank is
\[
                         M_k=3^N\binom Nk.
\]
Write \(\Pi_k\) for this left coordinate projection and \(J_k=\Pi_k^t\) for its coordinate inclusion. On the full array the row projection is \(I_{3^N}\otimes\Pi_k\) in the corresponding right and left tensor ordering. Thus the original union coefficient array is \(C_{N,k}=(I_{3^N}\otimes\Pi_k)B^{\otimes N}\), where \(B\) is the original 24-column array and the right and left tensor order is fixed once. This is a restriction of the inherited row presentation and metric, not a row-coordinate change.

On the shared left grid of original aperture levels use the actual adjacent target \(E=P_y\cap Q_x\) and its literal companion \(D=P_y\cap R_x\), for adjacent \(x<y\). Projection along \(P_x\) carries \(D\) isomorphically to \(E\) with earlier spill. The original upper cuts are \(P_t=\{S_1\ge-t\}\), \(Q_t=\{S_2\ge t\}\), \(R_t=\{S_3\ge t\}\) in their specified opposite frames. For a companion \((A,V)\), choose the following two original left columns in first-pivot, second-pivot order.
- Below \(V\), take labels \(1,4\) on the literal \(E,E\) leaves (the original top \(P_{V_{\min}}\) twice at the top). The signed matrix is \(\left(\begin{smallmatrix}1&1\\0&q_r\end{smallmatrix}\right)\).
- Between \(V\) and \(A\), take \(1,3\) on the original \(D,D\) leaves, with matrix \(\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\).
- Above \(A\), take \(3,2\) on the original \(D,E\) leaves, with matrix \(\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)\). At the bottom these are the original terminal \(R_{A_{\max}}\) graph and \(Q_{A_{\max}}\).

Below \(V\) the \(E\)-leaves are in \(P_V\subset P_A\). In the middle the \(D\)-leaves are in \(P_A\cap R_V\), and above \(A\) the \(D\)-leaves are in \(R_V\) and the \(E\)-leaves in \(Q_A\). The grid contains the original boundaries, so no leaf straddles a table change. The original strict domains are recovered by summing these partitions, with their actual \(S_1,S_2,S_3\) paths. On the right keep the original band triples, the bottom \(R_3\) graph for minus names 1 and 2, and the original \(Q_3\) for minus name 3.

## 2. A square on the whole union

Fix a product physical sector \(\omega\). Its right active triples have signed matrices \(B_{\sigma_i}\). For each active right-name word \(\mathbf r=(r_i)\), select the original products of its two left columns only for pivot patterns in \(W_{N,k}\). There are exactly \(M_k\) distinct original words in this sector. If \(C_{r_i,\tau_i}\) is the corresponding signed two-column left matrix, put
\[
 A_{\mathbf r}
   =\Pi_k\Big(\bigotimes_i C_{r_i,\tau_i}\Big)J_k,\qquad
 R_\omega=\bigotimes_i B_{\sigma_i}.
\]
With the ordering permutations understood, the selected coefficient matrix on the **original union rows** is
\[
         D_\omega
           =(R_\omega\otimes I_{W_{N,k}})
                 \Big(\bigoplus_{\mathbf r} A_{\mathbf r}\Big).      \tag{1}
\]
The right factor in the source-to-output map acts only on right coordinates and commutes with the left count selection. Formula (1) calculates the original signed matrix; it does not apply \(R_\omega^{-1}\) to a priced Gram.

For each slot, order \(1<2\) when the left matrix is upper triangular and \(2<1\) when it is lower triangular. In the corresponding lexicographic order the full tensor is triangular, and the count-principal restriction stays triangular with its actual original product pivots. It need not become diagonal: a left index can move up in one slot and down in another while retaining its count. For example, a top \(q=7\) slot and a bottom slot give the count-one block \(\left(\begin{smallmatrix}1&1\\0&7\end{smallmatrix}\right)\) in the order \((1,2),(2,1)\). Each \(A_{\mathbf r}\) is nonsingular, as is \(R_\omega\), hence so is the actual union square \(D_\omega\).

Order the physical pieces right first and left second. A right graph spills into earlier right pieces; if its term is diagonal on the right, a left graph spills into earlier left pieces. Take a product order extending the slotwise earlier order. Any non-diagonal physical term of a tensor word is then earlier. The coefficient row restriction commutes with these physical projections and inclusions and cannot create later physical spill. **Apply the two true score tests to the original source leaves before projecting their physical graphs.** The diagonal is consequently the restriction of the primitive physical isomorphisms followed by \(D_\omega\); the earlier part is preserved. To estimate ordinary length, filter the actual image by physical initial segments. Its intersection with each initial segment contains all admitted sources whose diagonals lie in that segment, and its graded image contains their restricted diagonal images. This gives a raw lower image bound from the diagonal grades. It does not assert equality of capped Smith forms for the diagonal and the physically triangular matrix.

## 3. Admission at the two original score tests

For a fixed pivot pattern, weight physical pieces by rank and choose each active right name uniformly in its sector. The right mean is the original \(\alpha_R\). For a companion with \(c=A-U\), write \(g(x)=\mathbb E|S+x|\) for \(S\sim N(0,\sigma^2)\), and put \(a_A=\Phi(A/\sigma)\), \(\bar\Phi=1-\Phi\). The first pivot uses actual label 1 on \(P_A\) and actual label 3 on \(R_A\); its exact left mean is
\[
                  m_1=c+g(A)+(A-V)\bar\Phi(A/\sigma).
\]
Indeed on \(R_A\), label 3 reads \(S_3-V+c\), which is \(A-V\) above the opposite score \(S_3-A+c\). The second pivot uses 4 on \(P_V\), 3 on \(P_A\cap R_V\), and 2 on \(Q_A\), and has mean
\[
                  m_2=c+g(V)-(A-V)\bar\Phi(A/\sigma).
\]
The changed tail in the latter formula is evaluated on actual \(S_2\) with its truncated marginal, which agrees with the corresponding \(S_3\) marginal. There is no joint scalar model of all left paths. The original full normalized companion mean is \(f=c+\tfrac12(g(A)+g(V))\). In particular \((m_1+m_2)/2=f\), and
\[
 m_1-f=\tfrac12\big(g(A)-g(V)\big)+(A-V)\bar\Phi(A/\sigma)
                >27\sigma/400.
\]
For the last inequality use \(A>19\sigma/20\), \(V<\sigma/2\), \(a_A\le17/20\), and monotonicity of \(g\) on the positive half-line, as in the [original row estimates](support-survival-in-the-original-first-row-group.md).

Averaging by the genuine right weights \(r(U_r)/3\), the difference from \(\alpha_L\) is \((2k/N-1)\) times the average first-pivot surplus. Thus for \(k/N\to\vartheta>1/2\) there is a uniform positive left margin. For example at \(\vartheta=2/3\) the limiting surplus is at least \(9\sigma/400\). Conditional on a fixed pivot pattern, the selected original laws are independent across disjoint slots and have uniform finite exponential moments near zero after centering. The two actual score tests delete at most \(O(3^Ne^{-cN\eta_N^2})\) source rank in that pattern. Consequently the original count-principal section loses at most
\[
                         \Xi_N=O(M_k e^{-cN\eta_N^2}).
\]
This sum is a deletion count **after** the whole union square has been shown nonsingular. It is not a sum of the ranks of separate pattern projections. The selected admitted union image has rank at least \(M_k-\Xi_N\).

There is also a local obstruction to using independent optimal pattern choices. In two literal \(R_A\) slots, fix the original \(3+\) right name and restrict both scores sufficiently high that the true tests pass. On this piece the individually winning first-coordinate choice and the second-coordinate opposite-pair choice of the [mixed-row calculation](mixed-original-coefficient-rows-at-the-full-supporting-thresholds.md) both use original label 3. For the two patterns \((1,2)\) and \((2,1)\) those choices give the same original word \((3,3)\), so they give only one direction along that fixed right name on the two union rows. The ordered bottom pair \((3,2)\) in (1) resolves that collision. This is a failure of a proposed source assignment on an actual admitted cell, not a rank bound on the actual union using all admitted words.

## 4. Two limits of the designated source selections at \(k/N\to2/5\)

These controls concern selected source lists, not the full actual projected image.

First use the very count-principal section of §2 with \(k=\lfloor2N/5\rfloor\). Its chosen left mean is below the actual full-array \(\alpha_L\) by more than \(\sigma/50\). Indeed, \(g'(x)=2\Phi(x/\sigma)-1\), and the inverse-normal slope is at least \(\sigma\sqrt{2\pi}\). Since \(a_A\ge5/6\) and \(a_V\le3207/4800\),
\[
\begin{aligned}
 g(A)-g(V)&\ge
    \sigma\sqrt{2\pi}\big[(a_A-\tfrac12)^2-(a_V-\tfrac12)^2\big]\\
 &>\tfrac52\sigma\big[\tfrac19-(807/4800)^2\big]>\sigma/5 .
\end{aligned}
\]
The mean deficit is \((1/2-k/N)\) times the average difference \(m_1-m_2\), which is at least the average of \(g(A)-g(V)\). Chernoff applied to the original left score test in each fixed pivot pattern retains only \(O(M_ke^{-cN})\) source rank in this particular section. This is a failure of that recipe below one half, not an upper bound on the actual union.

There is a different obstruction to taking **all** the independent literal pattern selections from the mixed-row calculation and combining just those selections. For each fixed original right name use its \(T=(A+V)/2\) and split the left carrier in the original opposite frame as
\[
             P_V\ \oplus\ (P_T\cap R_V)\ \oplus\ R_T .
\]
On these three pieces the first-coordinate selection uses labels \(1,1,3\) and the second-coordinate selection uses \(4,3,3\), respectively. In particular both selections really use the *same* original label on the same bottom leaf \(R_T\). For any fixed original right word and physical product cell with \(m\) bottom slots, the union of all these selected original words has coefficient rank at most \(2^{N-m}\), even before score deletion and after projecting onto the whole count union. There are at most two choices in each other slot and only one in a bottom slot.

Here \(A<6\sigma/5\) and \(V<\sigma/2\), so \(T<17\sigma/20\). Since \(\sqrt{2\pi}>5/2\), the Gaussian tail \(r(R_T)=1-\Phi(T/\sigma)\) is greater than \(4/25\). Weighting the coefficient bound by physical ranks gives a factor at most \(2-r(R_T)<46/25\) per left slot. Summing over the original right words, whose total right-domain rank is \(3^N\), gives
\[
       r(\text{union of these selections before the tests})
                      \le 3^N(46/25)^N.
\]
At \(k=\lfloor2N/5\rfloor\), \(\binom Nk\) has exponential rate \(e^{\mathfrak h(2/5)}>19/10>46/25\), where \(\mathfrak h(u)=-u\log u-(1-u)\log(1-u)\). The strict entropy comparison is the integer inequality \(5^5/(2^2 3^3)>(19/10)^5\). Thus this union of selected lists has exponentially small rank fraction in \(M_k\), even before either score test, although every separately projected pattern survives the two true tests by the mixed-row bound at \(2/5>3/8\). The rank bound is not on the full original union, and does not decide actual union survival at \(2/5\).

## 5. Ordinary caps in a single reading

Write \(I_{N,k,s}\) for the actual unpadded union image in reading \(s\) and \(C_{p,h}(I)=hM_k-\operatorname{len}_{p,h}(I)\) for its ambient missing length. Let \(\theta_\omega\) be the product physical rank weight. The uncut diagonal in each sector loses at most \(v_p(\det D_\omega)\) per unit rank; cutting its actual primitive sources loses at most \(h\) times the omitted rank. Filtering the actual image as in §2 gives
\[
 C_{p,h}(I_{N,k,s})\le
               \sum_\omega\theta_\omega v_p(\det D_\omega)+h\,\Xi_N .     \tag{2}
\]
The same argument permits the capped ordinary defect of each \(D_\omega\) in place of its full valuation.

At \(2\) and \(7\) the right factor in (1) is locally invertible. In a below-\(V\) slot, all entries of a row of type 2 in the original two-column matrix are divisible by \(q_r\). Consequently each count-principal block is a row diagonal, whose factors are the products of \(q_r\) for these second pivots, times an integer unitriangular matrix. The sector-averaged **diagonal caps** are
\[
 M_k\,\mathbb E\min(h,B_{p,N-k}),\qquad
 B_{p,N-k}\sim{\rm Bin}(N-k,\mu_p),\qquad
 (\mu_2,\mu_7)=(7/18,5/18).
\]
For a fixed pivot pattern this is the sum of the charged second-pivot clocks: average the original charged right rank times its corresponding central mass, divided by the right rank unit 3. The AP27B weighted central shifts cancel for each of the two primes. Summing over the \(\binom Nk\) patterns gives the expression above. These caps plus \(h\Xi_N\) are upper bounds for the actual image, not capped equalities for the physically triangular matrix at a bad prime. Outside \(2,3,7\) the selected diagonals are units.

At \(3\) the left principal diagonals are all units. For each fixed right-name word the full left physical triangular selection is onto locally at \(3\) before the unchanged right map, by solving successively along the primitive physical order. The uncut selected union image at \(3\) is therefore the original strict right tensor image with the full count-selected left target. Its clock in the \(M_k\) target is \({\rm Bin}(N,1/18)\); its binomial cap plus \(h\Xi_N\) bounds the actual ambient cap. The separate [right-only lower argument](support-survival-in-the-original-first-row-group.md) still applies: after dropping the left test, the right-only admitted image is tensored with the full physical left carrier and \(W_{N,k}\), since original labels 1 and 2 supply each bare left row on that unrestricted carrier. This does not use a unit inverse at \(3\), or turn the upper estimates at \(2,7\) into equalities.

## 6. One inherited priced Gram

Fix any positive prices \(z_{\mathbf i}\) on the original unpadded words. In the original union rows form
\[
                 G_{N,k}=C_{N,k}\operatorname{diag}(z_{\mathbf i})C_{N,k}^{t}.
\]
For a one-slot physical sector of rank weight \(\theta\) give it capacity \(\theta/c_0\), with \(c_0=17/20\). Original labels 1 and 4 are absent on the common bottom of rank \(1-17/20\); labels 2 and 3 are absent on the common top of rank \(213/320\). Thus every original label spends total capacity at most one. Tensor product capacities are feasible for the full original list, hence also for the count-principal selections. Their capacity-weighted sum of exact priced sector Grams is dominated by \(G_{N,k}\) in the inherited metric.

Use logdet monotonicity and Jensen with the true rank weights. Since each square is nonsingular, its priced determinant is its actual signed integer determinant squared times its selected word prices. Combining with (2) gives, for a fixed finite set \(\mathcal P\) of ordinary primes,
\[
\begin{aligned}
 &2\sum_{p\in\mathcal P}(\log p)\,C_{p,h}(I_{N,k,s})
       +\sum_{\mathbf i}d_{\mathbf i}\log z_{\mathbf i}\\
 &\quad +M_kN\log(20/17)
       \le \log\det G_{N,k}
          +2h\Xi_N\sum_{p\in\mathcal P}\log p .                         \tag{3}
\end{aligned}
\]
Here \(d_{\mathbf i}\) is the actual rank-weighted assignment mass of the count-principal selections **before** the failed score cuts are removed. Their removal is paid by \(h\Xi_N\), not by changing the price ledger. For product base prices, the slot pairing is exactly the mixture of the original two pivot-label laws with weights \(k/N\) and \(1-k/N\). For arbitrary whole-word prices retain the actual pairing in (3). At \(h=\lceil N^{5/4}\rceil\) the error is \(o(NM_k)\).

Equations (2)–(3) concern **one actual reading at a time**. Generic modularity also gives near-full rank for the ordinary intersection of two surviving readings, but (3) and the \(2,7\) bounds do not pay that crossed ordinary meet. There is no assertion that separate projections can be summed, no replacement of the original row metric, and no score reset.

## 7. Exact replay

The [standalone coefficient replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/fixed-count-original-row-union) checks the original count-principal matrices, including nonzero within-count off-diagonal entries. It also constructs the native 18-row square for \(H_{12}\times H_{23}\) and \(P_{V_{\min}}\times Q_{A_{\max}}\), compares (1) as an identity of signed matrices, and verifies a nonfactorized priced Gram residual using only the unused original word outer products. It includes the rank-one collision of the naive assignment and the exact exponential-base comparison for the selected-list obstruction. These tests are finite coefficient and arithmetic controls; the physical graph identities and true score admission are proved above.
