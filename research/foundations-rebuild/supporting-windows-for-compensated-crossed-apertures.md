# Supporting windows for a compensated crossed aperture square

The [strict crossed-aperture calculation](strict-crossed-apertures.md) does not automatically supply supporting profiles. A different uneven plus/minus calibration has a zero-reserve failure, shown in [§6](#6-why-the-unpaired-strict-fixture-cannot-be-transferred-as-written). A pairwise version of the genuine crossed upper/central aperture square does have the true jointly differentiable supporting profiles, substantially because its four uncentered score shifts are ordered in every right transfer direction. The coefficients, right paths, right shifts, and coefficient metric are exactly those of the [three-companion cyclic comparison](three-companion-apertures-on-the-cyclic-rectangular-orbit.md). The normalized prime drift is compensated at both 2 and 7. The actual separately generated crossed-window comparison is thus paid by one fixed original-price coefficient Gram, not by an inferred physical lift norm.

## 1. Exact fixture and physical score ordering

Use the original six right columns in pairwise plus/minus order, with the three plus directions \((1,2,0)^t,(1,1,1)^t,(1,0,3)^t\), and the minus directions \(e_1,e_2,e_3\). Keep q=(2,7,7,2,2,7), the four original left columns \(e_1,e_2,e_1+e_2,e_1+q_re_2\) on each right name r, and right masses \((2/3,3/4,5/6)\) at common normal scale \(\sigma\). Let \(a_X=\Phi(X/\sigma)\). In the four corners, pair 1 uses upper aperture \(a_{A_1}=408/480\), pair 3 uses \(a_{A_3}=400/480\), and the independent upper switch makes \(a_{A_2}\) either \(404/480\) or \(406/480\). Write \(U=A_3\). The independent central switch starts with all \(a_{V_j}=3200/4800\), then changes them by \((7,-2,-5)/4800\). Both original names of each pair use the same apertures of that pair in each reading. No q is reassigned.

For \(c_j=A_j-U\) the actual uncentered scores are
\[
  (S_1+U+2c_j,\ S_2-U,\ S_3-V_j+c_j,\ S_1+V_j+c_j).
\]
Their own center is \(c_j\); relative to it the scores are exactly the aperture pair \((A_j,V_j)\) in the original opposite frames. Every \(V_j>0\) and \(V_j<A_i\) for all i,j. At \(c_i>c_j\), their constant differences are \((2\Delta c,0,\Delta c-\Delta V,\Delta c+\Delta V)\). Thus \(|\Delta V|<\Delta c\) implies coordinatewise order of all original uncentered score lists, with downward delay at most \(2\Delta c\).

The strict inequality is certified in physical rather than quantile coordinates. Indeed \(\Phi(1/2)>1/2+(23/48)/(13/5)>3207/4800\) by integrating \(1-x^2/2\) and using \(\sqrt{2\pi}<13/5\). On the relevant central interval the inverse-normal slope is at most \(\sqrt{2\pi} e^{1/8}<(8/7)\sqrt{2\pi}\). Thus \(|V_i-V_j|\le\sigma\sqrt{2\pi}/350\) while the smallest \(A_i-A_j>0\) in the ordered pairs is at least \(\sigma\sqrt{2\pi}/240\), by the global inverse-normal lower slope bound. Likewise \(\Phi(6/5)>17/20\) by the same integral estimate; the upper-aperture interval has inverse slope at most \((17/8)\sqrt{2\pi}\), since \(e^{18/25}\le17/8\) by the exponential series. Consequently \(2(A_1-A_3)<\sigma\sqrt{2\pi}(17/240)\), while both actual right spacings are at least \(\sigma\sqrt{2\pi}/12\).

## 2. Positive right bump and the full supporting derivative

In a fixed right pair, the two distinct \(q_r\) do not change its **generic** left output flag: the original \(S_1\) upper cut used by label 4 is inside the label-1 cut at every threshold since \(A_j>V_j\). Replacing its nonzero second coefficient changes no generic flag. This observation is not used as an arithmetic equivalence. Below its own center, the strict left section fills the generic carrier.

Use the actual right transfer table of AP26U, not a simultaneous scalar grid. If the source goes from pair \(i\) to \(j>i\), its lower receiver bound on a nonzero negative-threshold band is \(m_{sr}(x)\ge\max(0,x+d_{ij})\), \(d_{ij}=t_j-t_i\). Else \(m_{sr}(x)\ge0\). The terminal projections include their existing earlier graph spill; the bound there comes from the source depth or zero-delay direction, not from assigning a score to the spill. For \(\gamma=1/10\), the actual downward companion delays obey
\[
          2\lambda_L(c_i-c_j)<(1-\gamma)\lambda_R d_{ij}
\]
uniformly for \((\lambda_R,\lambda_L)\) near \((1,1)\), by the explicit estimates in §1. The bound \(\max(0,x+d)-(1-\gamma)x\ge(1-\gamma)d\) and AP26U's original transfer test therefore prove equality of the generic strict-section flag and the flag after the right bump and the left bump to scaled own centers. A pair with larger aperture is also larger in all the original uncentered left scores, so all upward transfers require no positive delay.

To check differentiability jointly, allow arbitrary 24 independent extra column shifts \(\beta_{ri}\), set \(\epsilon=\max|\beta_{ri}|\), and keep nearby positive scales inside the strict margin. Write \(F_\beta(t)\) for the perturbed strict-section flag and \(G_\beta(t)\) for the actual perturbed full flag. Any off-section source whose scaled right score is below \(-2\epsilon/\gamma\) or whose scaled left score is below its scaled own center by greater than \(2\epsilon\) gains at least \(2\epsilon\) under the bumps. Its contribution at threshold \(t\) then lies in \(F_0(t+\epsilon)\subset F_\beta(t)\). Every other off-section contribution lies in one of two narrow rectangles in its own pair of original supports: a right strip of width \(2\epsilon/\gamma\) times the whole left carrier, or a left strip of width \(2\epsilon\) times the whole right carrier. The scaled Gaussian density suprema are uniform, and primitive disjoint products and image contraction bound the sum-image \(K\) of those 48 rectangles by rank \(O(\epsilon)\). This is a fixed union of named strips before projection, not a simultaneous scalar law across labels.

Using also \(G_\beta(t)\subset G_0(t-\epsilon)=F_0(t-\epsilon)\subset F_\beta(t-2\epsilon)\), one obtains
\[
       F_\beta(t)\subset G_\beta(t)\subset(F_\beta(t)+K)\cap F_\beta(t-2\epsilon).
\]
By modularity, the integrated excess is bounded by the integral of \(r(K\cap F_\beta(t-2\epsilon))-r(K\cap F_\beta(t))\), at most \(2\epsilon r(K)=O(\epsilon^2)\). The strict-section integral on its fixed generic isomorphism is affine jointly in the two positive scales and the 24 shifts, so these are genuine Fréchet derivatives for the full flag. In each reading their normalized values are
\[
 \rho_{ri}=\frac{d^R_r}{6}(a_{A_j},1-a_{A_j},1-a_{V_j},a_{V_j})_i,\qquad
 \alpha_R=\tfrac13\sum_j\mathbb E|S_R+t_j|,
\]
and
\[
 \alpha_L=\tfrac13\sum_j c_j+\tfrac16\sum_j\{\mathbb E|S_L+A_j|+\mathbb E|S_L+V_j|\}.
\]
Here \(d^R_{j,+}=a_{t_j},d^R_{j,-}=1-a_{t_j}\), and \(r\) lies in pair \(j\). The original supporting windows therefore use \(Y_R\ge N(\alpha_R-\eta_N)\), \(Y_L\ge N(\alpha_L-\eta_N)\) in each reading, with the displayed uncentered sums. The two profiles need not agree and no common exact-count orbit is presumed.

## 3. Common primitive sectors and fixed original prices

On the original left support use the global grid of eight aperture endpoints from all corners. Keep the top \(P_{V_{\min}}\) and last \(Q_{A_1}\) and put the original bands \(E_{xy}=P_y\cap Q_x\) at adjacent grid points. The actual \(D_{xy}=P_y\cap R_x\) projects isomorphically to \(E_{xy}\) along the earlier \(P_x\); the terminal \(R_{A_1}\) again spills earlier. For a class \((A_j,V_j)\), the table on an interior band is: below \(V_j\), labels 1,4 on \(E_{xy},E_{xy}\); between \(V_j,A_j\), labels 1,3 on \(D_{xy},D_{xy}\); above \(A_j\), labels 2,3 on \(E_{xy},D_{xy}\). The top uses the original 1,4 and the bottom the original 2,3 on their \(Q/R\) leaves. The \(E\)-leaves with label 1 or 4 read \(S_1\) in the actual \((S_1,S_2)\) frame. On \(D\) the original label 1 reads \(S_1\) and 3 reads \(S_3\) in their opposite frame. At a 2,3 pair the separate original left laws are used. This contains the correct domain \(P_{A_j},Q_{A_j},R_{V_j},P_{V_j}\) for each original name after summing, by the primitive identity at every adjacent aperture. No source score is evaluated in a target leaf after graph projection.

There are nine common left bands, four right bands, and 36 signed coefficient squares per reading. Below a central aperture the two-column determinant is \(q_r\), between central and upper it is 1, above upper it is \(-1\). Compose with the original right determinants \((-1,3,3,1)\) twice. Thus the raw strict full-row marginal rates in all four corners, in order \(2,3,7\), are \((7/6,1/3,5/6)\). The central switch preserves the raw rates because the \(q=2\) right weights \((2/3,1/4,5/6)\) and the \(q=7\) weights \((1/3,3/4,1/6)\) each annihilate \((7,-2,-5)\).

Let \(\underline v=213/320\), \(\overline w=17/20\), \(b_L=\overline w-\underline v\). Use left capacities equal to actual rank widths in every interior interval, and \(1-b_L=261/320\) at both ends. Labels 1,4 never spend at the bottom; labels 2,3 never spend at the top. Each total spends at most one. Use the original AP26U right capacities. The maximal top-corner increase with all others fixed is \(1/60\) throughout these four readings: on that corner label 4 costs no more than label 1, the three active plus names have the same left-1 costs as their upper apertures prescribe, and plus 3 is tight. The top capacity is \(1337/1920\) instead of \(1305/1920\); the extra common slack is \((71/160)\log(1337/1305)\) per row and slot, in addition to the two end-entropy slacks. 

The original unpadded coefficient array \(C_N=B^{\otimes N}\) is identical for all readings. For any one fixed positive original whole-word price list \(z_W\), use \(G_N=C_N\mathrm{diag}(z_W)C_N^t\) in its inherited coordinate metric. Each reading's own full signed sector squares, with those true original word prices, gives a capacity-weighted Gram dominated by \(G_N\). Logdet Jensen therefore pays \(2N6^{N-1}\sum_{p\in\mathcal P}\log p\,\Delta_p\) plus its own allocated price mass and the common slack. This statement concerns the full unpadded coefficient row Gram, not the norm of the physical graph lifts.

## 4. Actual separately generated crossed comparison

Take the off-diagonal readings \(s=(A_2\text{ high},V\text{ base})\) and \(t=(A_2\text{ low},V\text{ moved})\) of the same four-corner grid as the strict chart. Let \(M_N=6^N\), let \(I_s,I_t\) be the actual ordinary images of their separate original unpadded supporting windows, and put \(J_N=I_s\cap I_t\). Use a common AP24c tolerance \(\eta_N\to0\), \(\eta_N\ge2N^{-1/8}\), and write \(C_{p,h}(L)=hM_N-\ell_{p,h}(L)\) for the ambient missing ordinary length. The [crossed strict arithmetic chart](strict-crossed-apertures.md) at each actual right name separates the upper swap from the central paid coordinate; a decrease in a central aperture is handled by exchanging its two ordered thresholds in that common chart. Right sections still act as one common integral map; at 3 the left is onto and there is no extra cost. At 2 or 7 the normalized one-slot signed exponent difference has mass \(\pi_p\) on each sign \(+1,-1\), where
\[
           \pi_2=29/86400,\qquad\pi_7=13/21600.
\]
Indeed the upper swap alone supplies \(1/5760\), respectively \(1/1920\), in both signs. The central paid moves add \(7/43200\), respectively \(7/86400\), on each sign by the compensating weights above. Take the strict tensor products first and their ordinary coordinatewise maximum second, yielding exact strict relative length \(M_N\mathbb E(\sum \xi_i)_+\le M_N\sqrt{N\pi_p/2}\). These are strictly separate raw products, not a simultaneous source condition.

With the proved supporting thresholds, the AP26X primitive-source transfer applies literally. In each reading, its own original strict source is cut before mapping, losing \(D_N=O(M_Ne^{-cN\eta_N^2})\) total rank for the two readings. In the common strict ordinary lattice intersect the two generic retained-output constraints; the result lies in the actual separately generated meet, with torsion-free quotient of rank at most \(D_N\) inside the strict meet. Its ambient depth-h loss is at most \(hD_N\) by the \(p^h\) Euler/snake identity. No reduction is interchanged with the ordinary intersection. This gives
\[
 C_{p,h}(J_N)\le N6^{N-1}\Delta_p+M_N\sqrt{N\pi_p/2}+hD_N
\]
for the genuine actual crossed windows, with \(\pi_p=0\) off \(2,7\) and \(\Delta_p=0\) off \(2,3,7\). To transfer each strict marginal rate to its own actual window, use the [widened-section comparison](three-companion-apertures-on-the-cyclic-rectangular-orbit.md#3-one-exact-count-allocation-and-ordinary-depth-bounds) with the verified fixed bump and the strict one-slot conductor \(p^{v_p(3)+\max_r v_p(q_r)}\). At each fixed widening \(\tau>0\), a bumped upper output tail covers words with more than \(O((N\eta_N+N^{3/4})/\tau)\) exceptional slots. For other words the conductor buys those slots at \(o(NM_N)\) cost; finally send \(\tau\) to zero. Containment in each of these actual images gives the matching lower rate.

Let \(d_W^s,d_W^t\) be the full strict-sector price assignment masses before deletion and \(s_*\) the common one-slot capacity slack from §3. Averaging the two exact signed-square inequalities and inserting the actual cap bound, for any fixed finite \(\mathcal P\) obtain
\[
\begin{gathered}
  2\sum_{p\in\mathcal P}(\log p)C_{p,h_N}(J_N)
     +\tfrac12\sum_W(d_W^s+d_W^t)\log z_W+NM_Ns_*\\
  \le \log\det G_N+
    2\sum_{p\in\mathcal P}(\log p)\bigl[M_N\sqrt{N\pi_p/2}+h_N D_N\bigr],
  \qquad h_N=\lceil N^{5/4}\rceil .
\end{gathered}
\]
The extra debit is \(o(NM_N)\), with full output rows and the same original price table. It claims neither original projected group centering, matched one-word prices, a physical metric, nor arbitrary many crossed readings.

## 5. Exact controls and scope

In an in-memory exact coefficient replay the common nine left bands, four right bands, and four readings gave 144 signed determinants, 24 capacities and 24 original label marginals per reading. All 63 principal minors of the exact rational priced Gram domination (nonfactorized original prices) were nonnegative in every reading. The upper-corner tight label and all three strict rates matched the formulas above. These checks cover coefficient algebra; the physical inequalities and the uniform supporting-derivative proof are analytical. The original AP27A unequal plus/minus calibration is not the same crossed fixture: a change on only one name of pair 2 may have a positive left delay to the other name along a right zero-reserve arrow, as independently exhibited on \(H_{12}\). No supporting profile for that original asymmetric calibration is asserted.

## 6. Why the unpaired strict fixture cannot be transferred as written

At its corner where \(2-\) has \(V_{\mathrm{high}}\) and \(2+\) has \(V_0\), write \(\Delta=V_{\mathrm{high}}-V_0>0\), \(\alpha\) for the difference of the two left additive centers. Near the upper edge of \(H_{12}\), the original \(2-\) right score is \(-x\) and \(2+\) has \(x>0\), for arbitrarily small \(x=S_1+t_2\). Its exact right expansion is \(e_2=b_2-b_3/3-2e_1/3\), where \(b_j\) is the original plus column. In this example \(U_0\) denotes the common lower upper-aperture cutoff and \(C_4(q)=e_1+qe_2\). On the literal common top left piece \(P_{V_0}\), the actual high incoming original label 4 has left advantage \(\alpha+\Delta\), and its unique strict inverse at \(2+\) requires its original left label 4 with nonzero coefficient, since \(C_4(2)=2C_4(7)/7+5e_1/7\).

Near the adjacent edge in \(H_{23}\) the roles reverse: \(2+\) is inactive at \(-x\) and \(2-\) has \(x\), with \(b_2=2e_1/3+e_2+b_3/3\). On the literal common middle left band \(P_{U_0}\cap R_{V_{\rm high}}\), both label-3 coefficients are \(e_1+e_2\), and the incoming \(2+\) has left advantage \(-\alpha+\Delta\). One of these two advantages is strictly positive at every choice of additive centers. At any positive endpoint scales \(u,v\) it beats the right cost \(2u x\) for sufficiently small \(x\), since the left advantage is multiplied by \(v>0\). One can restrict to a small positive-rank rectangle separated by one fixed summed threshold; strict preimages are unique under the generic strict section isomorphism. This proves a true failure of the nominal graded strict section, not just failure of a sufficient estimate. It does not rule out a different moving section. At \(\alpha=0\) the H12 top replacing \((2+,4)\) by the actual \((2-,4)\) changes the literal six-column signed determinant \(882\to252\), so even the candidate replacement does not preserve the old selected prime exponents. No whole-image rate follows from this finite control.


[A standalone exact replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/compensated-crossed-apertures) reproduces the coefficient checks above, not the physical rank proof.
