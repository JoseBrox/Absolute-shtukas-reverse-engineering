# Growing compensated crossed windows

The independently generated supporting windows of the compensated crossed-aperture rectangle admit a common ordinary output at essentially the same fixed-prime rate as each reading. The strict intersection costs \(O(6^N\sqrt N)\) above one anchor, independently of the number of readings. The transfer to the actual score windows has a separate rank-deletion cost: for a finite set of \(k_N\) readings, the comparison below assumes \(\log(1+k_N)=o(N\eta_N^2)\). The full-row real estimate uses one Gram of the unchanged original coefficient array with arbitrary common original word prices.

This comparison is on the intersection **after** each marked window is generated. It neither imposes all the scores on one input word nor assigns a norm to the physical graph lifts. The [four-corner supporting comparison](supporting-windows-for-compensated-crossed-apertures.md) supplies the original data. The [strict-clock companion](strict-clock-envelope-on-a-crossed-aperture-rectangle.md) proves the common ordinary chart, the arity-independent clock bound, and the obstruction to using only the rectangle corners.

## 1. The original crossed rectangle and the comparison

Use the original six right directions, with plus columns
\[
 (1,2,0)^t,\qquad(1,1,1)^t,\qquad(1,0,3)^t
\]
and minus columns \(e_1,e_2,e_3\) in pairwise order. Keep the right quantiles \((2/3,3/4,5/6)\) at common normal scale \(\sigma\). On each original right name \(r\) keep the four original left columns \(e_1,e_2,e_1+e_2,e_1+q_re_2\), with \(q=(2,7,7,2,2,7)\). Write \(a_X=\Phi(X/\sigma)\) for a left aperture. The parameter \(\vartheta=(a,\nu)\) lies in the closed rectangle
\[
  404/480\le a\le406/480,\qquad 0\le \nu\le1/4800 .
\]
In each reading the upper masses \((a_{A_1},a_{A_2},a_{A_3})\) are \((408/480,a,400/480)\), and the central masses \(a_{V_j}\) are \(2/3+\nu(7,-2,-5)_j\). Both original right signs of pair \(j\) use the same apertures of that pair. Let \(U=A_3\), \(c_j=A_j-U\). Its actual uncentered left scores are
\[
  (S_1+U+2c_j,\ S_2-U,\ S_3-V_j+c_j,\ S_1+V_j+c_j).
\]
The right scores stay \(S_1+t_j\) on plus, \(S_3-t_j\) on minus 1 and 2, and \(S_2-t_3\) on minus 3. No column, path, or price is changed when a reading changes.

For each \(N\) choose a nonempty finite set \(\mathcal F_N\) of points of this rectangle; no product-grid or nesting condition on the set is required. Write \(k_N=|\mathcal F_N|\), \(M_N=6^N\), \(h_N=\lceil N^{5/4}\rceil\). Use one common admissible tolerance \(\eta_N\to0\), with \(\eta_N\ge C N^{-1/8}\) for a fixed sufficiently large \(C\), and assume
\[
                        \log(1+k_N)=o(N\eta_N^2).
\]
For each reading independently, impose its own right and left supporting cuts on each original unpadded word, before taking the image sum \(I_\vartheta\). These cuts and their profiles are specified in §2. Optional reading-specific frequency tolerances may further restrict the original words. Let \(J_N=\bigcap_{\vartheta\in\mathcal F_N}I_\vartheta\) be the ordinary common image, and let \(X_N\) be the full output carrier. Write \(C_{p,h}(J)=hM_N-w_{p,h}(J)\) for the full-target ambient missing length of its ordinary reduction, and \(C_{p,h}(I,J)=\ell_p(I/(J+p^hI))\) for the intrinsic relative cap when \(J\subset I\). At every fixed prime,
\[
  C_{p,h_N}(I_{\vartheta_0},J_N)=o(NM_N)
   \quad(\vartheta_0\in\mathcal F_N),\qquad
  \frac{C_{p,h_N}(J_N)}{N6^{N-1}}\longrightarrow\Delta_p ,
\]
where \((\Delta_2,\Delta_3,\Delta_7)=(7/6,1/3,5/6)\) and the other \(\Delta_p\)'s vanish. The same limit holds for the rank-correct defect. The proof uses any one actual anchor \(\vartheta_0\), even one varying with \(N\); it does not sum outside-anchor discrepancies over the family.

## 2. Uniform actual supports

The physical aperture margins in the four-corner proof hold throughout the closed rectangle. In fact all central levels have \(V_j/\sigma<1/2\): \(\Phi(1/2)>1/2+(23/48)/(13/5)>3207/4800\). The inverse-normal slope on that interval is at most \((8/7)\sqrt{2\pi}\), whereas its global lower bound is \(\sqrt{2\pi}\). Thus
\[
     |V_i-V_j|\le\sigma\sqrt{2\pi}/350
           < \sigma\sqrt{2\pi}/240 \le A_i-A_j\quad(i<j).
\]
For \(c_i>c_j\) the four constant score differences are \(2(c_i-c_j),0,(c_i-c_j)-(V_i-V_j),(c_i-c_j)+(V_i-V_j)\). All are nonnegative, and the maximum is \(2(c_i-c_j)\). There is no ordering assertion obtained by comparing Gaussian masses alone. The bound \(\Phi(6/5)>17/20\) from the same elementary Gaussian estimate gives \(2(A_1-A_3)<\sigma\sqrt{2\pi}(17/240)\), while each consecutive original right gap is at least \(\sigma\sqrt{2\pi}/12\).

At the generic point, the original same-\(S_1\) label-4 cut is contained in the label-1 cut, since \(A_j>V_j\). Hence the nonzero \(q_r\) does not affect that right name's generic left flag at any threshold; it remains marked integrally. Below its own center the strict left section fills the generic carrier. The original right band test of the four-corner comparison thus pays the downward delay \(2(c_i-c_j)\) and needs none upward. More precisely, for a negative source threshold \(x\) on a nonzero downward band from \(i\) to \(j\), the actual receiver bound is \(m_{sr}(x)\ge\max(0,x+t_j-t_i)\). The strict physical inequalities imply
\[
  2\lambda_L(c_i-c_j)<(1-\gamma)\lambda_R(t_j-t_i)
\]
with a fixed \(\gamma=1/10\) and a single neighborhood of positive scales \((\lambda_R,\lambda_L)=(1,1)\) for the entire rectangle. The original right bump and the left bump to the scaled own centers therefore leave the generic strict-section flag unchanged.

For completeness, simultaneous perturbations of the 24 original column shifts give a uniform differentiability estimate. Let \(\epsilon=\max_{r,i}|\beta_{ri}|\) for those shifts, and use nearby scales in the preceding strict neighborhood. Write \(F_\beta(t)\) for the shifted strict-section flag and \(G_\beta(t)\) for the shifted full flag. If an off-section source has right score below \(-2\epsilon/\gamma\) or left score below its own scaled center by more than \(2\epsilon\), the permitted bump gains at least \(2\epsilon\); its contribution lies in \(F_0(t+\epsilon)\subset F_\beta(t)\). Every other off-section source lies in one of two named narrow rectangles: the original right strip of width \(2\epsilon/\gamma\) times the full left carrier, or the full right carrier times the original left strip of width \(2\epsilon\). The Gaussian density bounds on the compact score range, disjoint primitive products, and image contraction bound the sum-image \(E\) of these rectangles by rank \(O(\epsilon)\), uniformly. These are statements within each word's own original paths, not a simultaneous scalar grid across labels. The resulting sandwich is
\[
 F_\beta(t)\subset G_\beta(t)\subset(F_\beta(t)+E)\cap F_\beta(t-2\epsilon).
\]
The last inclusion also uses \(G_\beta(t)\subset G_0(t-\epsilon)=F_0(t-\epsilon)\). Modularity bounds excess rank by \(r(E\cap F_\beta(t-2\epsilon))-r(E\cap F_\beta(t))\); its integral is at most \(2\epsilon r(E)=O(\epsilon^2)\). The strict-section integral is affine jointly in the scales and the column shifts, on its fixed generic isomorphism. This gives uniform Fréchet differentiability in all the original shifts and both scales. In particular a common tolerance of the indicated form suffices for the supporting-cut construction, including frequency directions when imposed.

Writing \(d^R_{j,+}=a_{t_j}\), \(d^R_{j,-}=1-a_{t_j}\), the original label and scale derivatives in a reading are
\[
 \rho_{ri}=\frac{d^R_r}{6}(a_{A_j},1-a_{A_j},1-a_{V_j},a_{V_j})_i,\qquad
 \alpha_R=\tfrac13\sum_j\mathbb E|S_R+t_j|,
\]
and
\[
 \alpha_{L,\vartheta}=\tfrac13\sum_jc_j+\tfrac16\sum_j
             \big(\mathbb E|S_L+A_j|+\mathbb E|S_L+V_j|\big),
 \qquad r\text{ in original pair }j.
\]
Use the cuts \(Y_R\ge N(\alpha_R-\eta_N)\), \(Y_L\ge N(\alpha_{L,\vartheta}-\eta_N)\) in reading \(\vartheta\), with the original uncentered sums. The individual original-label profiles need not agree across readings.

## 3. Strict clocks, original deletions, and one actual anchor

The strict-clock companion constructs the common integral chart on the actual original strict carriers. It yields the following bound. If \(S_\vartheta\) is the original full strict product for reading \(\vartheta\), before its supporting cuts, and \(K_N=\bigcap_{\vartheta\in\mathcal F_N}S_\vartheta\) is their ordinary meet, then
\[
            \ell_p(S_{\vartheta_0}/K_N)\le C_p M_N\sqrt N                   \tag{1}
\]
for a constant independent of the finite set or anchor, with \(C_p=0\) off \(2,7\). The marginal uncapped strict indices all equal \(N6^{N-1}\Delta_p\). In the common chart one tensors the strict products before taking the coordinatewise maximum of their exponents. The upper and central jumps can be sorted in their separate parameters; signs are fair conditional on the unsigned category and its parameter interval, not conditional on all original right names. The companion proves (1) by the two maximal walks and also gives a two-slot strict example in which the corner meet misses an interior exponent. Consequently we do not replace the strict family by the four corners, or replace its actual analogue by any strict meet.

Cut the full strict source list of each reading by its original supporting score inequalities and by any stipulated frequency tolerance. The omitted generic rank is bounded by
\[
                b_\vartheta\le C M_N e^{-cN\eta_N^2}                    \tag{2}
\]
with constants uniform in the rectangle. Indeed the full original named strict source has the corresponding marginal truncated normals, with their original shifts in a compact range and their truncation probabilities bounded away from zero. The two physical supports in a slot are disjoint, and the source-word product gives independent slots. Centered near-zero exponential moments of the original finite mixture are therefore bounded by \(e^{Cs^2}\) uniformly; the label indicators satisfy the same type of bound. Apply the exponential deviation estimate separately to the two endpoints and the finitely many label frequencies. There is no division by the mass of an arbitrarily fine sector in (2). Let \(V_\vartheta\) be the generic image of this retained restricted strict source. Since the strict source maps isomorphically to its ordinary image and the source cuts are primitive inside the source, the actual retained strict image is
\[
                S_\vartheta\cap\Lambda_p V_\vartheta\subset I_\vartheta .
\]
Here the pure lift \(\Lambda_p V_\vartheta\) imposes a generic constraint on the existing ordinary lattice; the latter is not replaced by a saturation.

The actual single-reading rates also agree uniformly with their strict rates. Apply the [original widened-section proof](sharp-score-transport-in-a-three-pair-cycle.md#4-exact-raw-rate-on-the-actual-windows), using the disjoint [output convolution](one-cut-formula-for-the-full-mixed-determinant.md#2-geometric-concentration-and-the-upper-estimate) and the [primitive-source product rule](primitive-products-at-every-depth.md#1-statement). The original one-slot conductor \(p^{H_p}\), \(H_p=v_p(3)+\max_r v_p(q_r)\), is uniform. In the widened-section proof, enlarge each strict mark by a fixed \(\tau>0\) in its own path. More than \(\lceil(2N\eta_N+N^{3/4})/(\gamma\tau)\rceil=o(N)\) exceptional slots put an original admitted input into the one bumped upper output tail for that reading. The unchanged generic output convolution and its uniform variance bound give rank \(O(M_N N^{-1/2})\) there. For the other inputs apply \(p^{H_p}\) per exceptional slot and the original primitive-source product rule; the result lies in the product of the widened strict images. Depth \(h_N\) exceeds their conductor. The multiplication cost and the ambient tail/deletion costs are \(o(NM_N)\) uniformly for fixed \(\tau\); at base depth \(H_p\) the altered strips cost \(O(H_p\tau)\) uniformly by the Gaussian strip bound. Taking \(N\to\infty\) before \(\tau\downarrow0\) yields uniform agreement of the actual and strict ambient depths up to \(o(NM_N)\). The retained strict source gives the other inequality. This argument also allows the optional frequency conditions: the upper raw-loss bound uses the retained frequency-admissible strict words, whereas the widened-section lower raw-loss bound holds even before imposing that restriction.

Now use a single actual anchor \(I_{\vartheta_0}\). All \(S_\vartheta\) and their ordinary meet \(K_N\) contain \(p^{NH_p}X_N\). Thus the image of \(I_{\vartheta_0}\) in \(X_N/K_N\) is read in its ambient reduction at depth \(h_N\). If \(W_0,D_0\) denote the reductions of \(I_{\vartheta_0},S_{\vartheta_0}\), the portion of \(W_0\) outside \(D_0\) has length at most \(|\ell(W_0)-\ell(D_0)|+h_Nb_{\vartheta_0}=o(NM_N)\), since the overlap contains the actual retained strict-source reduction. The part in \(D_0\) contributes at most (1). Hence
\[
       \ell_p(I_{\vartheta_0}/(I_{\vartheta_0}\cap K_N))
                \le o(NM_N)+ C_p M_N\sqrt N .                         \tag{3}
\]
The conductor is used only for the strict \(K_N\), not to assert reduction commutes with the intersection of actual scored images.

Set \(V=\bigcap_\vartheta V_\vartheta\) and \(L=I_{\vartheta_0}\cap K_N\). The true primitive constraint \(L\cap\Lambda_p V\) lies in \(J_N\) and loses rank at most \(\sum_\vartheta b_\vartheta\) inside \(L\) by generic modularity. The quotient is elementwise \(p\)-torsion-free by purity of \(\Lambda_p V\). The [scalar Euler identity](../intrinsic-comparison/adelic-subquotients.md#5-torsion-reduction-and-isogeny-indices), with \(p^{h_N}\) in place of \(p\) in the same snake argument, then bounds its intrinsic cap by \(h_N\sum b_\vartheta\); its image in the quotient modulo \(p^{h_N}I_{\vartheta_0}\) has no larger length. Combining with (3) proves the intrinsic anchor bound. The same argument starting directly with \(K_N\) gives the finite ambient bound, at any ordinary depth \(h\),
\[
 C_{p,h}(J_N)\le N6^{N-1}\Delta_p+C_p M_N\sqrt N+
                         h\sum_\vartheta b_\vartheta .                \tag{4}
\]
The hypotheses on \(k_N,\eta_N\) and (2) make the last term \(o(NM_N)\) at \(h_N\). The actual ambient lower rate follows from \(J_N\subset I_{\vartheta_0}\). The generic rank loss is at most \(\sum b_\vartheta\) since \(K_N\cap\Lambda_p V\subset J_N\), so ambient and rank-correct limits agree. All these statements are at fixed ordinary primes, or for fixed finite weighted sums of their deficits.

## 4. One original full-row price bound

Refine the original left carrier at the finite endpoints of the family, including the global minimum central mass \(\underline v=213/320\) and maximum upper mass \(\overline w=17/20\). Use the four-corner comparison's actual primitive \(E/D\) graph rule in every adjacent band. Below a pair's \(V_j\) it uses labels 1,4 on their original \(S_1\) interval; between its \(V_j\) and \(A_j\) it uses 1,3 on the original opposite-frame band; above \(A_j\) it uses 2,3 on the two original graphs. The terminal graph and every earlier spill are retained. The primitive partitions recover the original domains \(P_{A_j},Q_{A_j},R_{V_j},P_{V_j}\) for each right name. Thus even a refinement at many thresholds leaves the actual original named source list unchanged.

Use its actual rank for every strictly interior left band's capacity, and \(1-\overline w+\underline v=261/320\) at each end. Labels 1,4 never spend on the last piece, labels 2,3 never on the first, so each spends at most one. Keep the original right capacities. The first joint sector can still be increased by \(1/60\): its three active plus names have left-1 costs determined by their upper apertures, the left-4 occurrence is a subset of the left-1 occurrence, and the plus-3/left-1 price incidence is tight at this increase. The other capacities are unchanged. The resulting common positive slack per row and slot is
\[
 \begin{aligned}
 s_*={}&(1-b_R)\mathfrak h\!\left(\frac{a_1}{1-b_R}\right)\\
 &+(\underline v+1-\overline w)\mathfrak h\!\left(\frac{\underline v}{\underline v+1-\overline w}\right)
  +\frac{71}{160}\log\frac{1337}{1305},
\end{aligned}
\]
where \(a_1=2/3\), \(b_R=5/6-2/3\), and \(\mathfrak h\) is binary entropy in natural logs. It is independent of every refinement length and of the choice of finite family.

Fix arbitrary positive prices \(z_W\) on the original unpadded words. The coefficient array \(C_N=B^{\otimes N}\) is the same in every reading, with \(B\) the original 24-column paired array. Use the single inherited full-row Gram \(G_N=C_N\mathrm{diag}(z_W)C_N^t\) in the original coefficient metric. In a reading's full signed sector squares, the product capacity of any original word is at most one. Hence its capacity-weighted Gram sum is dominated by \(G_N\). Taking logdet and Jensen at the physical rank weights pays the strict valuation sum, the actual price assignment and the common slack \(M_NNs_*\). The strict valuation sum is the uncapped strict index on the actual triangular source map: each primitive target grade uses its signed diagonal square, and each grade map is generically injective, so earlier spill does not affect the uncapped sum. The two central weight vectors annihilate the central displacement and the upper swaps have equal rank on both sides; the strict rates are therefore the unchanged \(\Delta_p\).

Let \(d_W^\vartheta\) be the rank assignment mass for \(W\) in that reading's full signed sector squares, before its original source deletions. Since the strict rate, full Gram and slack coincide in every reading, one can take the **maximum** of these literal price pairings, or any convex average, without doubling the right-hand Gram. Adding the actual arithmetic correction in (4) gives the finite estimate, for any fixed finite prime set \(\mathcal P\),
\[
\begin{gathered}
 2\sum_{p\in\mathcal P}(\log p)\,C_{p,h}(J_N)
   +\max_{\vartheta\in\mathcal F_N}\sum_Wd_W^\vartheta\log z_W
   + M_NNs_*\\
 \le \log\det G_N+2\sum_{p\in\mathcal P}(\log p)
        \Big(C_p M_N\sqrt N+h\sum_{\vartheta}b_\vartheta\Big).
\end{gathered}
\]
At \(h_N\) the displayed error is \(o(NM_N)\), independently of the prices. The allocation masses are reading-specific original coefficient assignments, not a claim that one original word or one common allocation witnesses all score windows. The bound does not require factorized prices. It is for the inherited full-row coefficient Gram only; no physical graph-lift norm, arbitrary projected-row estimate, independently priced padded arrays, arbitrary aperture charts, or arity-independent bound for the actual score deletions is asserted.
