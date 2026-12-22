# Restricted Jacobians on padded marked orbits

**AP-007.26r, companion.** On an original incompatible Gaussian orbit, any faithful common finite metric chart would impose a leading cost in the Jacobian of the actual restricted map. The cost is strictly smaller than the available optimized coefficient slack. In a separate finite example built from named half-cuts and two **step** scores, every near-full integral lift instead exceeds the physical source-volume allowance by a positive leading amount. The finite example is not an elementary Gaussian rectangle and does not disprove the general mixed determinant inequality.

## 1. The actual Gaussian orbit and the metric hypothesis

Use the [original orbit with no whole chart lines](original-chart-lines-and-score-refinement.md), §§1–3, namely the five-column nonrectangular section \(B_{\mathrm a}\) tensored with the four-label half-section \(C(q')\) on a separate incompatible complementary triple. Keep both of its actual endpoint cuts and its supporting label profile in the [exact-type padded orbit](rectangular-cuts-at-one-supporting-direction.md#4-a-single-permutation-orbit-of-input-conditions). There are \(m=6\) coefficient rows, \(20\) original labels, and normalized supporting profile
\[
 \rho=\rho_{\mathrm a}\otimes\operatorname{Unif}(4),\qquad
 \rho_{\mathrm a}=(1/4,1/12,1/4,1/6,1/4).
\]
Write \(N\) for the prefix length, \(L_N=o(N)\) for the actual padding length, and \(M_N=m^N\).

The comparison in this section is conditional on a common finite integral chart for the **admitted Gaussian cuts and their actual output maps**. The chart must preserve the geometric source ranks, or just their uniform exponential upper bound below, and carry the single inherited physical SPD metric \(H\), including the specified symmetric form on the incompatible finite factors. It must keep the original prefix columns and common product prices. The [four-letter coordinate construction](rational-projective-heights-inside-one-row.md) gives such integral coordinates for the named finite cuts; it does not supply this simultaneous metric chart for arbitrary Gaussian rectangles. No existence of the chart for the present Gaussian orbit is asserted.

Let \(D_N\) be its physical dimension and \(U_w\) the real span of the admitted source of a padded word \(w\). Since the original cuts in the orbit are simultaneous permutations, their geometric ranks agree. The two actual scores of each word are independent Gaussian sums on disjoint supports. At the specified thresholds and genuine supporting means the tail calculation of the cited orbit gives
\[
 r_N:=\max_w\frac{\dim U_w}{D_N}
 \ \le\ \exp(-\kappa N+o(N)),\qquad
 \kappa=\frac{43}{114\pi}.                                      \tag{1}
\]
The two contributions to \(\pi\kappa\) are \(1/6\) and \(4/19\): the right and left variances per slot are respectively \(2\sigma_X^2/3\) and \(19\sigma_Y^2/36\), while the supporting means are \(2\sigma_X/(3\sqrt{2\pi})\) and \(2\sigma_Y/(3\sqrt{2\pi})\). Thus (1) is a source-rank estimate, not an estimate of the raw output rank.

## 2. A necessary Jacobian cost for every lift in that chart

Fix positive base prices \(z_i\), and set \(G_B=\sum_i z_i b_i b_i^{\mathsf T}\), where \(b_i\) is the original coefficient column. Each padded word has the product price \(z_w\) of its prefix. Keep one direct-sum source metric, with squared norm \(H/z_w\) on its admitted label. For a prescribed coefficient-row block \(T\) of size \(m_T\), let \(c_{T,w}\) be the actual projected prefix column and let \(G_T\) be the principal block of \(20^{L_N}G_B^{\otimes N}\). The original prefix multiplicity bound gives
\[
 \sum_w z_w c_{T,w}c_{T,w}^{\mathsf T}\preceq G_T.
\]
Use target metric \(G_T^{-1}\otimes H\), not the corresponding submatrix of the inverse on all rows.

In orthonormal source and target coordinates, let \(A_T\) be the actual restricted map. Write \(P_w\) for orthogonal projection onto \(H^{1/2}U_w\) and \(\lambda_{T,w}=z_w c_{T,w}^{\mathsf T}G_T^{-1}c_{T,w}\). Then
\[
\begin{aligned}
 A_T A_T^{\mathsf T}
   &=\sum_w z_w(G_T^{-1/2}c_{T,w})(G_T^{-1/2}c_{T,w})^{\mathsf T}
                  \otimes P_w,\\
 \operatorname{tr}(A_T A_T^{\mathsf T})
   &=\sum_w\lambda_{T,w}\dim U_w
     \ \le\ m_T D_N r_N .
\end{aligned}
\]
The last step uses \(\sum_w\lambda_{T,w}\le m_T\). In particular the trace counts admitted **source** dimensions before the coefficient map. It does not replace them by dimensions of the projected raw images.

Let \(X_T\) be any one list of source lifts with \(R_T\) independent projected outputs. The lifts may be arbitrary integral sums of actual admitted terms. The ratio of their output Gram determinant to their source Gram determinant is the squared exterior Jacobian on the real span of the very same lifts. It is at most the product of the largest \(R_T\) squared singular values of \(A_T\). The arithmetic–geometric mean inequality therefore gives
\[
\begin{aligned}
 &\log\det\operatorname{Gram}_{\mathrm{src}}X_T
      -\log\det\operatorname{Gram}_{\mathrm{out}}(A_T X_T)\\
 &\hspace{35mm}\ge
 R_T\left(\log(1/r_N)+\log\frac{R_T}{m_TD_N}\right).
\end{aligned}\tag{2}
\]
Omit rank-zero blocks. This is valid for real lifts as well as integral lifts, and does not choose a different lift at different primes or depths. If the total selected rank \(R_{\rm tot}\) is \((1-o(1))M_ND_N\), convexity of \(x\log x\) bounds the sum of the second terms below by \(R_{\rm tot}\log(R_{\rm tot}/(M_ND_N))=o(M_ND_N)\). Consequently the aggregate necessary restricted Jacobian cost is at least \(\kappa N R_{\rm tot}-o(NR_{\rm tot})\). The prefix product log prices equal \(N\sum_i\rho_i\log z_i+o(N)\) uniformly over the exact type: only \(o(N)\) of the counted symbols lie outside the prefix. Thus removing these price factors recovers the same supporting price term to error \(o(NR_{\rm tot})\), also for mixed lifts.

**Comparison with the available price.** The entropy allowance per coefficient row on this profile is
\[
 H_{\rm Sh}(\rho)-\log 6=\frac{17}{6}\log 2-\frac34\log 3
                       =1.139957795\ldots ,
\]
whereas \(\kappa=0.120064255\ldots\). We can also compare (2) to the exact optimized coefficient slack, not merely to entropy. For a coefficient array with incidence profile \(d\), use the objective
\[
 \inf_{z>0}\left\{\log\det\Big(\sum_i z_i b_i b_i^{\mathsf T}\Big)
                             -\sum_i d_i\log z_i\right\}.
\]
Here \(B_{\mathrm a}=(e_1,e_2,e_3,e_2,e_1+e_2+q e_3)\), with \(q,q'\ge2\). Columns \(2,4\) of \(B_{\mathrm a}\) are the same \(e_2\). At fixed sum of their prices the optimal split is \(1:2\). The four merged group incidences are all \(3/4\), and the four ordinary bases have squared minors \(1,1,q^2,1\). Applying arithmetic–geometric mean to those four terms after dividing by the profile monomial gives exact optimum
\[
 F_{\mathrm a}=\frac32\log 2+\frac34\log 3+\frac12\log q
\]
at prices \((1,1/3,q^2,2/3,1)\). On \(C(q')=(e_1,e_2,e_1+e_2,e_1+q'e_2)\) with incidence \(1/2\) on each column, the three complementary pairs of bases have geometric means \(q'-1,1,q'\). The three complementary price ratios vary independently after removing common scale. Their arithmetic–geometric mean inequalities give \(F_C=\log(4q')\), at prices \(((q'-1)/q',q'-1,1,1/q')\).

On the full product, product prices give the genuine product leverage incidences \(d_{\mathrm a}\otimes(1/2)^4\). The log-sum-exp objective in log prices is convex, and its gradient there is zero; hence these prices optimize among **all** prices. The full value is
\[
 F_B=2F_{\mathrm a}+3F_C
     =\log q+3\log q'+9\log 2+\frac32\log 3.
\]
The [original same-cut arithmetic rates](the-gram-cost-of-selected-marked-columns.md#4-a-nonrectangular-section-on-the-actual-marks) give weighted twice-cost \(\log q+3\log q'\) with the base-row normalization. The difference divided by six rows is \(\frac32\log 2+\frac14\log 3=1.314373843\ldots\), again greater than \(\kappa\). Thus (2) is a leading cost of the restricted Jacobian in a faithful chart, **not** a positive excess over the intended allowance. The positive coefficient-minor comparison in the [cyclic orbit](cyclic-rectangular-orbit-common-minors.md) is a distinct calculation and does not require the hypothetical chart in this section.

## 3. A finite marked control with an unavoidable source-volume excess

We now replace Gaussian thresholds by **finite step flags**, not by another Gaussian model. Use the actual named half-lines, their primitive products, and the original determinant-one metric of the [independent four-letter chart](a-product-degree-on-independent-four-letter-blocks.md). This realizes the [omitted-axis Gram phenomenon](coherent-marked-minors-in-the-row-blocks.md) on an exact marked raw section.

Fix \(k\ge7\), \(D=2^k\), and \(m=D-1\). The right physical metric is \(H=Q^{\otimes k}\), with
\[
 Q=3^{-1/2}\begin{pmatrix}2&-1\\-1&2\end{pmatrix},\qquad c=2/\sqrt3 .
\]
The three original normals \(a=e_1^*,\,b=e_2^*,\,a-b\) have squared dual norm \(c\). For each suffix word \(w\in\{a,b\}^{k-1}\), use two labels with covectors \(a\otimes w\) and either \(b\otimes w\) or \((a-b)\otimes w\), according to the parity of the number of \(b\)'s in \(w\). The resulting \(D\) covectors \(\lambda_j\) form a unimodular basis: each fixed suffix gives a disjoint two-coordinate block with a unimodular local change. The recodings use all three incompatible half-line normals at the first site. Each \(U_j=\ker\lambda_j\) is the literal omitted-axis complement in its own named product chart, an integral sum of the remaining axes. Its primitive squared covolume in the same \(H\) is \(c^k\), by the complementary Gram identity and the dual norm of \(\lambda_j\). The use of a dual basis in the integer calculation does not reset the metric.

Use coefficient matrix \(B=(I_m,-\mathbf 1_m)\). The original high-source map
\[
 F_+:\bigoplus_{j=1}^D U_j\longrightarrow(\mathbb Z^D)^m,
 \qquad (u_j)_j\longmapsto(u_i-u_D)_{i<D}
\]
is an integral isomorphism. Indeed, for any prescribed outputs \(x_i\), solve
\[
 \lambda_i(u_D)=-\lambda_i(x_i)\ (i<D),\qquad \lambda_D(u_D)=0,
\]
then set \(u_i=x_i+u_D\). These equations use the unimodular dual basis, so give the actual raw output at every ordinary depth without a separate prime lift. Thus every exact high-source lift of a full raw basis has squared exterior Gram determinant \(c^{kD}\).

For the finite right score give \(U_j\) level one and its original omitted-axis complement level zero. On an independent left marked block give one common named half-line level one and its named complementary half-line level zero, the same for every label. Keep the original metric on both ends. In each left band the full high right section already fills the right output. It remains strictly earlier than every low right term under sufficiently small individual shifts and positive endpoint scales near one. The label incidences are therefore \(d_j=(D-1)/D\), their normalized profile is uniform \(1/D\), and the two supporting means are \((1,1/2)\). These are the derivatives of the actual finite rank flags at these levels, not an independently chosen pricing profile. At this incidence the optimized coefficient price is attained at \(z_j=1\): Cauchy–Binet gives \(\sum_j\prod_{i\ne j}z_i\), and arithmetic–geometric mean after division by the profile monomial gives \(\log D\).

The source Gram cost per high output dimension is \(k\log c/(D-1)\). The nominal physical allowance at this incidence is \(\log(D/(D-1))\). The first is strictly greater:
\[
 k\log c\ \ge\ 7\log c\ >\ 1\
   >\ (D-1)\log\frac{D}{D-1}.
\]
This is already an exact finite obstruction. It is a cost of the source metric on the same integral witnesses, not a prime loss of the isomorphic high-source map.

## 4. The finite excess persists under padding and relaxed cuts

Take \(N\) slots of these *finite* score flags, exact counts \(\lceil N(1/D+\eta_N)\rceil\), and all padded permutations with those counts. Let \(L_N=o(N)\) be the genuine tail length. As in the exact-type layout, the coefficient uses only the first \(N\) slots. Use both actual finite upper tests at their supporting means with tolerance \(\eta_N\) and a fixed tail allowance \(K L_N\), where \(\eta_N\downarrow0\) and \(N\eta_N^2\to\infty\).

Before the cuts, the fully high prefix tensor map fills the original target integrally. Counting its independent typed axes draws each label uniformly, so all but \(o(1)\) of its rank satisfies the prefix frequency windows and extends to the fixed padded type. Fully high prefixes pass the right threshold for every tail. The common left test loses \(o(1)\) of rank by binomial concentration. Thus the retained raw target has \(1-o(1)\) of the full rank. Every source term passing the right cut has at most
\[
 K_N=N\eta_N+(K+1)L_N=o(N)
\]
low right slots, including the tail. This is a literal property of the finite step cut, not an assumption that all its lifts use high inputs only.

Let \(F_{\rm full}\) be the actual right addition map on the full label source and put \(T=F_+^{-1}F_{\rm full}\). On the high subspace \(S=\bigoplus_j U_j\), \(T\) is the isometric identity; its operator norm on \(S^\perp\) is bounded by a fixed \(C\ge1\). The subspace generated by products with at most \(K_N\) low slots is unchanged if the original low complements are replaced, **for a real norm estimate only**, by their orthogonal complements. Indeed replacing a low factor by the new complement plus a high factor cannot increase the number of low slots, and the converse has the same property. The components indexed by the orthogonal low-slot sets are orthogonal. Cauchy–Schwarz bounds the norm of \(T^{\otimes N}\) on their sum by
\[
 \left(\sum_{j\le K_N}\binom Nj C^{2j}\right)^{1/2}
       =\exp(o(N)).
\]
It acts by the identity on the common left and tail factors. Summing copies of the same prefix over genuine tail completions costs at most \(D^{L_N/2}=\exp(o(N))\) in the original direct-sum norm at unit prices. This summation retains the physical tail coordinates.

Consequently any integral lift \(X\) of \(R\) independent actual raw vectors can be sent to a lift \(Y\) in the high tensor lattice, of the **same raw vectors**, with
\[
 \log\det\operatorname{Gram}(X)
 \ \ge\ \log\det\operatorname{Gram}(Y)-o(NR).
\]
The high lift stays integral because \(F_+^{-1}\) is integral; orthogonal complements were used only to estimate a norm. The full high lattice has log squared Gram covolume per direction \(N k\log c/(D-1)\); the common left and tail metrics have determinant one. If \(R\) is asymptotically full, the complementary Gram identity bounds the possible loss from passing to the primitive saturation of \(Y\) by the codimension times the positive log of the top eigenvalue of the full high Gram. The complementary integral exterior coordinate has Euclidean norm at least one, and that log eigenvalue is \(O(N+L_N)\) by the fixed tensor metrics. Thus every near-full lift of the same raw cut satisfies
\[
 \frac1R\log\det\operatorname{Gram}(X)
      \ \ge\ N\frac{k\log c}{D-1}-o(N).                       \tag{3}
\]

Let \(l_N\) be the number of padded labels and \(D_{\mathrm{ph}}\) the full physical dimension. Even allowing any label allocation with multiplicities \(k_w\) summing to \(R\), its nominal physical allowance per direction is at most
\[
 \frac1R\sum_w k_w\log\frac{D_{\mathrm{ph}}}{k_w}
       \ \le\ \log\frac{l_N D_{\mathrm{ph}}}{R}
       \ \le\ N\log\frac{D}{D-1}+o(N).
\]
The first inequality is the entropy bound; the second uses \(l_N\le D^{N+L_N}\) and \(R=(1-o(1))m^ND_{\mathrm{ph}}\). Hence (3) exceeds the allowance by a positive leading amount. The result holds for arbitrary integral mixtures from the original admitted source and allows \(o(N)\) relaxed slots. It rules out an unconditional version of this physical source-volume calibration even in finite marked flags. It is not a failure of the mixed index inequality, and it does not embed these step flags as positive linear Gaussian cuts.

The exact replay (`computations/restricted-jacobian-on-marked-orbits/README.md`) checks the rational price balances for the Gaussian benchmark, the named integral control and the strict excess at \(k=7\). The Gaussian trace comparison and the variable-length finite orbit use the proofs above, not extrapolation from the finite checks.
