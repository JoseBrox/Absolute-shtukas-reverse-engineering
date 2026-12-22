# Common minors on the cyclic rectangular orbit

**AP-007.26r.** A genuine [AP-007.24c §4](rectangular-cuts-at-one-supporting-direction.md#4-a-single-permutation-orbit-of-input-conditions) supporting orbit has a positive within-block comparison without simultaneous scalar disintegration. In the signed rank-three cyclic right table with a common-aperture but unequal-index left table, one allocation of original columns bounds the capped Smith losses and the full weighted block Grams. The finite estimate uses arbitrary positive weights on padded words and their actual retained profile. With fixed product prices it has sublinear error per factor and row at the prescribed depths. Assembly of polynomially many prescribed row groups is a separate assertion.

## 1. Original cuts, numerical instance, exact supporting data

Use the original six right columns from the [three-pair cycle](sharp-score-transport-in-a-three-pair-cycle.md), §2. For increasing \(0<t_1<t_2<t_3\), the plus score of pair \(j\) is \(S_1+t_j\); the minus scores are \(S_3-t_1,S_3-t_2,S_2-t_3\). The plus column vectors are
\[
 b^+_1=(1,2,0)^t,\qquad b^+_2=(1,1,1)^t,\qquad b^+_3=(1,0,3)^t,
 \qquad b^-_j=e_j .
\]
Keep the original incompatible score frames \(S_1,S_2,S_3\) and their one-frame marginal/pair rules. Let \(M\) be the unit physical row, and let \(P_j=\{S_1\ge-t_j\}\), \(R_j=\{S_3\ge t_j\}\), \(Q_3=\{S_2\ge t_3\}\), and \(H_{12}=P_2\cap R_1,\ H_{23}=P_3\cap R_2\). The primitive physical output decomposition has four bands \(P_1,H_{12},H_{23},Q_3\). The diagonal three-column lists are \(+++, -++, --+, ---\), in pair order, with determinants \(-1,3,3,1\). On the last band the actual minus-1 and minus-2 sources use the original \(R_3\) graph over \(Q_3\), while minus-3 uses \(Q_3\). The graph has off-diagonal components into \(P_3\) but diagonal map the primitive isomorphism on \(Q_3\). No source is replaced by another label of equal score or rank.

There is no common scalar event grid for these inputs: \(P_1\oplus R_1=M\), yet the nonzero \(Q_3\) meets neither \(P_1\) (nested in \(P_3\) complementary to \(Q_3\)) nor \(R_1\) (the original opposite \(S_2,S_3\) pair). The same incompatibility is present among the three left named cuts below.

On the disjoint left support use the four-label actual asymmetric section \(c_{ri}\) of the [asymmetric sections](exact-prime-rates-for-asymmetric-marked-cuts.md), with a common \(U>V>0\) on every right label and nonzero integer \(q_r\) varying with that label. Take the unperturbed \(a=0\) common-aperture member of the cyclic right/left construction, not the critical boundary \(a=t_2-t_1\). Thus
\[
 (c_{r1},c_{r2},c_{r3},c_{r4})=(e_1,e_2,e_1+e_2,e_1+q_re_2)
\]
has actual scores \(S_1+U,S_2-U,S_3-V,S_1+V\). The three left bands are \(P'=\{S_1\ge-V\}\), \(H=\{S_1\ge-U\}\cap\{S_3\ge V\}\), and \(Q=\{S_2\ge U\}\); the diagonal labels are \((1,4),(1,3),(2,3)\), with determinants \(q_r,1,-1\). In the last band label 3 uses its actual graph \(R_0=\{S_3\ge U\}\) over \(Q\), whereas label 2 uses \(Q\). Together the right and left sections are triangular on their original primitive pieces. Use all 24 original columns
\[
                         B_{ri}=b_r\otimes c_{ri}
\]
in the original six coefficient rows. The unequal \(q_r\)'s cannot be identified integrally; their distinct prime indices will appear in the same minors. The generic left companion flags are equal: replacing \(q\) by \(q'\) in column 4 is a rational combination of columns 4 and 1 and the named column-4 score is bounded by the column-1 score in the literal common frame. The triangular section is an isomorphism in generic rank.

Let \(a_j=\Phi(t_j/\sigma_R)\), \(a_U=\Phi(U/\sigma_L)\), \(a_V=\Phi(V/\sigma_L)\), with \(\Phi\) the standard normal cdf. The right band ranks and left band ranks are
\[
 \theta^R=(a_1,a_2-a_1,a_3-a_2,1-a_3),\qquad
 \theta^L=(a_V,a_U-a_V,1-a_U).
\]
The right original-label ranks in pairwise plus/minus order are \(d^R_{j,+}=a_j,\ d^R_{j,-}=1-a_j\). The left original-label ranks are \(d^L=(a_U,1-a_U,1-a_V,a_V)\). In particular \(\rho_{ri}=d^R_rd^L_i/6\) is the supporting frequency, and the supporting scaled derivatives are the endpoint means
\[
 \alpha_R=\frac13\sum_{j=1}^3\mathbb E|S_R+t_j|,\qquad
 \alpha_L=\frac12(\mathbb E|S_L+U|+\mathbb E|S_L+V|).
\]

Here the simultaneous derivative in endpoint scales and all individual column shifts is the genuine one for the original orbit. One may apply the cyclic transport proof of the reference at lag zero, or argue as follows. Left generic companion flags are exactly identical, so projecting a negative right term into the right positive section need not consume any left score. A negative left term can use its own strict left section. Thus bumping either score to its positive part does not change the generic total flag (the actual same-label rectangle comparison works separately before summation); the strict positive section computes the flag at zero as in the [primitive rectangle argument](sharp-score-transport-in-a-three-pair-cycle.md#3-sharp-positive-gain-and-the-fixed-profile). This persists at nearby positive end scales. Let \(\epsilon\) bound the absolute total scaled shift of every original column. A term outside the strict sections with one score below \(-2\epsilon\) (in scaled units) replaces into the strict flag with gain at least \(2\epsilon\); otherwise it lies in an endpoint strip of width \(O(\epsilon)\). The actual image \(K\) of all such strips has rank \(O(\epsilon)\) on the finite list. If \(F_b(w)\) denotes the shifted strict flag and \(A_b(w)\) the shifted full flag, then
\(F_b(w)\subset A_b(w)\subset(F_b(w)+K)\cap F_b(w-2\epsilon)\).
This bounds the integrated excess by \(2\epsilon r(K)=O(\epsilon^2)\), uniformly on a positive scale neighborhood. The strict score integral is affine in these scales and shifts because the same section remains an isomorphism and supporting input scores add with the original counted label ranks. This proves the claimed whole derivative and uses no common scalar event for all columns.

For a concrete instance take
\[
 \begin{gathered}
 (a_1,a_2,a_3)=(2/3,3/4,5/6),\qquad (a_U,a_V)=(5/6,2/3),\\
 (q_r)=(2,7,7,2,2,7).
 \end{gathered}
\]
The strict section has the uncapped prime losses calculated by the [cyclic-section index formula](sharp-score-transport-in-a-three-pair-cycle.md#4-exact-raw-rate-on-the-actual-windows), namely \(\Delta_2=7/6,\ \Delta_3=1/3,\ \Delta_7=5/6\), zero elsewhere. These are positive on the very same array; no replacement by its one-end arithmetic is made. The fixed-prime limits for the actual windows follow from the same cyclic argument (at lag zero the positive bump is valid), and [AP-007.24c §4](rectangular-cuts-at-one-supporting-direction.md#4-a-single-permutation-orbit-of-input-conditions) gives them for the actual exact-count orbit. The finite comparison below does not depend on substituting these numerical limits for the raw finite-depth group.

## 2. A single physical sector allocation, with literal truncation

For \(N\) disjoint copies use the prescribed supporting means and label counts of AP-007.24c, §4. Write \(M_N=6^N\), \(h_N=\lceil N^{5/4}\rceil\), \(\eta_N\) for its tolerance, \(L_N=\sum_i\lceil N(\rho_i+\eta_N)\rceil-N\) for its number of tail slots, and \(C'\) for its signed coefficient matrix on the full permutation orbit, using only the prefix in its coefficients. In particular for every full word in the orbit, the two original thresholds are
\[
 Y^{\mathrm{pref}}_{\mathbf i,h}+Y^{\mathrm{tail}}_{\mathbf j,h}
             \ge N(\alpha_h-\eta_N)-K L_N,\qquad h=R,L.
\]
Both inequalities are imposed throughout.

A sector \(\omega\) chooses one right and one left band at each slot; its primitive rank \(\theta_\omega\) is the product of those band ranks. The original signed square coefficient array \(D_\omega\) has at each slot the six columns given by the active right triple and the active left pair for each of those right labels. It is nonsingular, by applying the nonsingular left matrix in each right component then the nonsingular right triple. All six original columns in a slot are distinct. The single-sector square matrix at \(N\) slots is the literal tensor product of these \(6\)-column matrices. This describes the diagonal of the actual triangular map, including the real integer coefficients, not a new scalar realization. Tensoring the right and left triangular maps leaves a triangular map for any product order extending the component orders. Coefficient-row projections do not disturb that physical order, since every row keeps its actual physical pieces. The graph terms continue to land in earlier pieces.

Partition the unchanged \(M_N\) coefficient rows into any prescribed groups \(T\), with ranks \(m_T\). For every sector choose one nonzero block Laplace term of \(\det D_\omega\). Its assigned list in each projected group is square and independent; no block chooses a fresh label profile. Use precisely that list for both subsequent computations. If a prefix's counts fail \(|\nu_i/N-\rho_i|\le\eta_N\) for some \(i\), drop its column from every selected piece. For each remaining distinct prefix choose once and for all one actual tail extending it to the prescribed exact type; use the same tail across all sectors using that prefix. Such a tail exists by its counts. Complete the remaining coefficient columns within each block to a square \(K_{\omega,T}\) with a subset of standard coordinate axes. Their number is \(k_{\omega,T}\), exactly the dropped-frequency count in that block/sector. These axes are used only in the real proof and to read a determinant bound on rank-correct raw loss, never as admitted primitive words.

For every allocated allowed prefix keep its original primitive source pieces, then intersect them with both original prefix score thresholds, and tensor them with the same tail \(E\) of AP24c §4 (all tail lower bounds for every possible tail sequence). Each resulting source piece is contained in the original padded input on its chosen word. This is one choice of marked sources made before any \(p,h\), not a new target section at separate prime depths. The primitive product rule gives rank/length loss controlled by the deleted source ranks and by the *same* tail deficit \(1-r(E)\le e^{-cL_N}\). On each label each named piece belongs to a genuine score interval in that label's original frame (plus: \(S_1\) bands; minus-1/2: \(S_3\) bands; minus-3: \(S_2\); left as in §1). Their score law before transport is the corresponding truncated Gaussian, not the law of a common scalar grid. Choosing the sector with weight \(\theta_\omega\) and a uniform one of its allocated \(M_N\) columns gives exactly the independent product law with one-slot marginals \(\rho,\alpha_R,\alpha_L\). Therefore the total original deleted mass \(\Xi_N\) over all row groups, even with both endpoint and all label-frequency tests, plus the tail loss, satisfies
\[
        \Xi_N=O\!\left(M_N e^{-cN\eta_N^2}+M_Ne^{-cL_N}\right).
\]
The independent exponential bound uses finitely many conditional truncation types and the subgaussian moment bound near zero for their centered finite mixture and the bounded frequency indicators. In each stated source word the two ends are independent physical factors; no independence across labels is used. We may overcount the different deletions. The total weighted number of auxiliary axes \(\sum_{\omega,T}\theta_\omega k_{\omega,T}\) is bounded by \(\Xi_N\).

## 3. Same minor, capped Smith tails, and full weighted Gram

Let \(I_T\) be the actual projected raw image of the whole admitted padded orbit. For an ordinary depth-\(h\) raw reduction of a subgroup \(A\), write \(w_{p,h}(A)\) for its length and \(e_{p,h}(A)=h\,\operatorname{rk}(A)-w_{p,h}(A)\) for its rank-correct defect. These lengths are taken before saturation. Let \(\Xi_{N,T}\) be the preceding upper count of omitted source ranks assigned to \(T\), including the score, frequency, and tail discards. For each actual primitive diagonal piece before the deletions, the surviving frequency list is a rectangular integer coefficient matrix whose supplement by the coordinate axes is \(K_{\omega,T}\). Its saturated index divides \(\det K_{\omega,T}\): use an integral frame adapted to the saturated selected span, with its independent original columns first. Thus its (rank-correct) clipped Smith loss at every \(p,h\) is at most \(v_p(\det K_{\omega,T})\), for the original projected coefficients. The auxiliary axes enter the determinant, not the raw output image. Literal intersection with the cut drops at most \(h\) times the deleted source rank from its finite raw length, by primitive reduction and image contraction; similarly for the common tail. Adding the diagonal lower bounds is valid for a triangular image: successive primitive target projections of the image see at least the images of their on-diagonal source pieces, and any earlier spill cannot lower their lengths. It follows at every prime and depth, on exactly these original integer coefficients, that
\[
 e_{p,h}(I_T)\ \le\ \sum_\omega\theta_\omega v_p(\det K_{\omega,T})
                         +h\,\Xi_{N,T}.                              \tag{1}
\]
Here using \(hm_T\) in place of \(h\operatorname{rk}(I_T)\) only strengthens the upper bound. In particular this is a bound on the actual common-depth Smith tails, not merely on the index of a separately optimized target lattice.

Give arbitrary positive weights \(z_W\) to all original padded words \(W\) in the exact orbit, using the Euclidean metric on the original coefficient rows.
\[
 G'_T=C'_T\operatorname{diag}(z_W)(C'_T)^t.
\]
No factorization in the two ends or within a word is imposed in the finite real bound. Let
\[
 \begin{aligned}
 b_R &=a_3-a_1,&
 \lambda^R&=(1-b_R,\ a_2-a_1,\ a_3-a_2,\ 1-b_R),\\
 b_L &=a_U-a_V,&
 \lambda^L&=(1-b_L,\ b_L,\ 1-b_L).
 \end{aligned}
\]
A right label occurs in bands of total capacity at most 1 (the maximal type sets are the first three or the last three in the order); a left label also has total capacity at most 1. Use the resulting product capacity \(\lambda_\omega\) over both ends and all slots. Put \(Z_\lambda=\sum_\omega\lambda_\omega=((2-b_R)(2-b_L))^N\). For any \(\varepsilon>0\) give each coordinate padding axis price \(\varepsilon/Z_\lambda\). If \(G_{\omega,T}\) is the Gram of exactly the padded selected minor \(K_{\omega,T}\) at these declared coefficients and prices, then
\[
      G'_T+\varepsilon I \succeq \sum_\omega\lambda_\omega G_{\omega,T}.
\]
Indeed each original surviving prefix always uses the same physical representative tail, its total capacity is at most 1, and each padding axis occurs at most once in a minor and so uses total capacity at most \(Z_\lambda\). This is a matrix inequality for complete weighted Grams, not a separate count of each endpoint's active ranks.

Use monotonicity and logdet concavity on the finite probability weights \(\theta_\omega\), applied to \((\lambda_\omega/\theta_\omega)G_{\omega,T}\). Denote by \(d_{T,W}\) the total \(\theta_\omega\) assigning actual word \(W\) to the block after frequency selection. At each sector the determinant term is the exact weighted exterior squared volume of that same integer minor. Fix a finite prime set \(\mathcal P\), and put
\[
 \begin{gathered}
 E_T(h)=\sum_{p\in\mathcal P}(\log p)\,e_{p,h}(I_T),
 \qquad A_T=\sum_\omega\theta_\omega k_{\omega,T},\\
 \ell_{\mathcal P}=\sum_{p\in\mathcal P}\log p .
 \end{gathered}
\]
Combining (1) with the weighted Gram comparison gives
\[
 \begin{gathered}
 2E_T(h)+\sum_W d_{T,W}\log z_W+m_TN(s_R+s_L)\\
 \le \log\det(G'_T+\varepsilon I)
  +A_T\log(Z_\lambda/\varepsilon)+2h\Xi_{N,T}\ell_{\mathcal P},
 \end{gathered}                                                       \tag{2}
\]
where \(s_R=(1-b_R)\mathfrak h(a_1/(1-b_R))\), \(s_L=(1-b_L)\mathfrak h(a_V/(1-b_L))\), and \(\mathfrak h\) is binary entropy in natural logs. Both are positive. They arise from the change \(\sum_\omega\theta_\omega\log(\lambda_\omega/\theta_\omega)=N(s_R+s_L)\); we do not claim independent endpoint bounds on the full price. For the numerical choice above the total slack is \((5\log 5-4\log 4)/3\) per coefficient row and slot. The inequality includes the actual multiplicity profile \(\sum_W d_{T,W}\log z_W\), and it never pays for a different lift than the one in (1). The price sum uses the frequency-retained coefficient allocation, before removal of physical score and tail portions; those portions enter the error through \(h\Xi_N\). This is a coefficient Gram bound, not a physical lift norm even for the chosen witnesses.

With \(\varepsilon=e^{-c_1N}\) and \(h=h_N\), summing both explicit error terms in (2) costs \(o(NM_N)\). For fixed original positive base prices \(z_i\) take each prefix price \(\prod_j z_{i_j}\); using the entire original type as columns, a further product tail price changes the sum by \(O(L_NM_N)\). Across T the untruncated sum of assigned log prefix prices is exactly \(NM_N\sum_i\rho_i\log z_i\). The omissions change this pairing by \(O(N\Xi_N)=o(NM_N)\) for fixed base weights; the finite formula (2) remains exact for arbitrary priced padded words at their actual retained profile. Thus at the prescribed depths (2) gives the separate asymptotic price estimate
\[
 \begin{gathered}
 2\sum_T E_T(h_N)+ NM_N(\rho\cdot\log z+s_R+s_L)\\
 \le \sum_T \log\det(G'_T+e^{-c_1N}I)+o(NM_N).
 \end{gathered}
\]
The term \(\rho\cdot\log z\) in this estimate uses fixed base prices; a wholly arbitrary finite price list is covered instead by the retained pairing in (2). The Gram in (2) is regularized. The explicit costs of the auxiliary prices vanish at the stated normalization. In particular at unit weights the regularized log determinant on each block is at most \(m_T\log(\|C'\|_{\mathrm op}^2+\varepsilon)\), even if the padded coefficient dimension itself is deficient. No regularization removal by an unjustified eigenvalue bound is necessary for this operator-norm use.

## 4. Joining the prescribed row groups and scope

Formula (2) applies independently to the prescribed groups by the one common geometric allocation; no group need be a coordinate split of the incompatible input score flags. For an assembly assertion on the padded exact orbit, suppose the number of row groups is polynomial in \(N\), as for groups giving the two sums of fixed row-letter levels (at most the number of row types). The actual padded image is contained in the relaxed unpadded rectangle image at tolerance \(\eta_N+2KL_N/N\) (or its decreasing tail supremum) times the full tail, plus the actual summed upper-tail exceptional image of AP-007.24c, §4. To see the two separate prefix inequalities, work in the two original score supports of one word before summing its image. After quotienting by the two lifted upper-tail exceptions the tail contribution at each end is at most \(KL_N\), leaving precisely the corresponding relaxed prefix threshold. Dropping the frequency tests only enlarges the containing rectangle. At depth \(h_N\) its exceptional length, even after summing all these projected blocks, is at most the number of blocks times \(h_N M_N e^{-c L_N}\). The unprojected relaxed rectangle and the actual padded orbit have the same fixed-prime limit by AP24c §§1–4 (also the corresponding rank-correct difference is \(o(NM_N)\)). The [unpadded assembly theorem](assembling-the-blocks-of-an-actual-power-cut.md) applied to that relaxed list gives
\[
  \sum_T w_{p,h_N}(I_T)-w_{p,h_N}(I)=o(NM_N)
\]
by the containment and the common unprojected limits, with \(I\) the actual whole padded image. A finite prime sum is unchanged. For the same conclusion with arbitrary subexponential partitions one would need a stronger bound on the sum of projected tail exceptions; (2) itself needs no such restriction.

For example, after this assembly at unit prices, (2) yields on this specimen
\[
  2\sum_{p\in\mathcal P}\log p\, e_{p,h_N}(I)
     + NM_N(s_R+s_L)
  \ \le\ 2M_N\log\|C'\|_{\mathrm{op}}+o(NM_N).
\]
Here the rank of \(I\) is at most the sum of its projection ranks, so the length assembly suffices for the rank-correct upper bound. This proves the [operator-norm comparison](rectangular-cuts-at-one-supporting-direction.md#5-what-would-suffice) on the stated incompatible orbit. At fixed product prices it instead pays the inflated Gram against the prescribed same-source profile. Both endpoints and the original right cycles persist in the actual source; the left aperture was kept common to ensure the primitive triangular sector decomposition can be shared. Unequal left apertures with no common primitive refinement, arbitrary incompatible signed columns, arbitrary physical metric intercepts, and unrestricted AP24c §5 remain open.

## 5. Exact controls

Run from the repository root:

~~~sh
python3 computations/cyclic-rectangular-orbit/verify.py
~~~

The script uses only the Python standard library. The archived output (`computations/cyclic-rectangular-orbit/output.txt`) records the signed right determinants \((-1,3,3,1)\), the three exact valuation sums, and a replay on all \(203\) partitions of the six coefficient rows. It checks \(674\) projected blocks and \(8{,}088\) signed minors with prescribed finite deletions and nonfactorable rational prices: capacity, coordinate completion, the Gram comparison by principal minors, and logdet concavity by clearing the probability denominators. The finite deleted lists test the coefficient algebra only. The original Gaussian cuts, exact-type orbit, and projected raw groups enter the proofs in §§1–4, not a finite simulation of their distributions.

**References.** [The signed three-pair cycle](sharp-score-transport-in-a-three-pair-cycle.md), §§1–4; [the asymmetric sections](exact-prime-rates-for-asymmetric-marked-cuts.md), §§1–4; [the exact-count rectangular orbit](rectangular-cuts-at-one-supporting-direction.md), §§1–5; [the coherent-minor method](coherent-marked-minors-in-the-row-blocks.md), §§1–3; [assembly for the actual power cut](assembling-the-blocks-of-an-actual-power-cut.md); [primitive products](primitive-products-at-every-depth.md), §1.
