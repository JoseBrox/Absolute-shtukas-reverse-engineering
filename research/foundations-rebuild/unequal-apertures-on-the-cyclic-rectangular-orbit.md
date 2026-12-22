# Unequal apertures on the cyclic rectangular orbit

**AP-007.26s.1a.** On the original cyclic orbit with the strict positive unequal left-aperture shift, one selection of signed projected coefficient minors controls both the actual ordinary prime losses and the full real Gram at arbitrary original whole-word prices. A joint capacity increase makes the real slack strictly larger than the product-capacity bound. The proof uses the [original cyclic right fixture and its strict score gain](sharp-score-transport-in-a-three-pair-cycle.md), and extends the [common-aperture comparison](cyclic-rectangular-orbit-common-minors.md). It uses neither a common scalar event grid nor continuity in the aperture.

## 1. Literal left target pieces and original source leaves

Write \(W=U+a/2\), with \(0<a<t_2-t_1\). The high class consists precisely of the two names of right pair 1. Low left scores use \((U,V)\) and center 0; high scores, **relative to their actual center** \(a/2\), use \((W,V)\). In what follows use the same raw left coefficient vectors \((e_1,e_2,e_1+e_2,e_1+q_re_2)\) as AP26r. Let \(P_s=\{S_1\ge-s\}\), \(Q_s=\{S_2\ge s\}\), and \(R_s=\{S_3\ge s\}\) on the disjoint left support. On this support only use the original pairwise complementary identities and their primitive lift. In particular set

\[
 H=P_U\cap R_V,\qquad D=P_W\cap R_U,\qquad E=P_W\cap Q_U.
\]

The common ordered **target** pieces are \((P_V,H,E,Q_W)\). Indeed \(P_U=P_V\oplus H\), \(P_W=P_U\oplus D=P_U\oplus E\), \(Q_U=E\oplus Q_W\), and the split projections identify \(D\) with the graph over \(E\) into \(P_U\). The bottom \(R_W\) is the original graph over \(Q_W\) into \(P_W\). These assertions use \(Q_U,Q_W,P_U,P_W\) in the actual S1/S2 frame and \(R_U,R_W,P_U,P_W\) in the actual S1/S3 frame. No direct-sum assertion combines \(P_U,D,E\); no equality equates their score subobjects. At each finite depth the identities are actual primitive split lift identities.

The two classes' actual source lists on these target pieces are:

| Target | Low left names and source leaves | High left names and source leaves |
|---|---|---|
| \(P_V\) | 1,4 on \(P_V,P_V\) | 1,4 on \(P_V,P_V\) |
| \(H\) | 1,3 on \(H,H\) | 1,3 on \(H,H\) |
| \(E\) | 2,3 on \(E,D\) | 1,3 on \(D,D\) |
| \(Q_W\) | 2,3 on \(Q_W,R_W\) | 2,3 on \(Q_W,R_W\) |

On the third target piece low label 2 is in its own S2 interval \([U,W]\), while the two kinds of label 3, and high label 1, stay in the actual S1/S3 leaf \(D\). The graph from \(D\) spills into \(P_U=P_V\oplus H\), hence only into earlier pieces. On the fourth target both kinds of label 3 remain on their original \(R_W\) graph and spill into \(P_W\). Their score cuts are always restricted **before** projecting those graphs. This keeps the original uncentered high scores and does not give a new score to a receiving primitive target.

Put \(v=\Phi(V/\sigma_L)\), \(u=\Phi(U/\sigma_L)\), \(w=\Phi(W/\sigma_L)\). The target rank distribution is
\[
    \theta^L=(v,u-v,w-u,1-w).
\]
Together with the AP26r right four-band table, it gives 16 one-slot sectors. In each sector use the actual six right/left labels from the table, with a possibly different left pair **for each** active right label. Their signed coefficient matrix in the physical diagonal is
\[
 D_{\sigma\tau}=(B_\sigma\otimes I_2)\,\operatorname{diag}_{r\in\sigma}(C_{r,\tau}),
\]
where \(B_\sigma\) is the original right triple and \(C_{r,\tau}\) its actual two-column left matrix. Thus \(\det D_{\sigma\tau}=(\det B_\sigma)^2\prod_{r\in\sigma}\det C_{r,\tau}\ne0\). Right spill remains earlier in a right-first physical product order; when the right part is diagonal the displayed left spill remains earlier. Any fixed coefficient-row projection commutes with those physical projection and inclusion maps, so it does not change this triangularity. The projected diagonal columns retain their actual signs.

On the right use the original plus columns \((1,2,0)^t,(1,1,1)^t,(1,0,3)^t\) and minus columns \(e_j\). The four sectors are \(P_{t_1}\), \(P_{t_2}\cap R_{t_1}\), \(P_{t_3}\cap R_{t_2}\), and \(Q_{t_3}\), now with cut notation on the **right** physical support. Their triples, in pair order, are \((+++),(-++),(--+),(---)\); their signed determinants are \(-1,3,3,1\). With \(a_j=\Phi(t_j/\sigma_R)\), the right probabilities are \(\theta^R=(a_1,a_2-a_1,a_3-a_2,1-a_3)\), and the right name ranks are \(d^R_{j,+}=a_j\), \(d^R_{j,-}=1-a_j\). In the first sector all three plus names use the same \(S_1\ge-t_1\) leaf. In each middle sector \(P_{t_{j+1}}\cap R_{t_j}\), the active plus names read their actual \(S_1\) on \([-t_{j+1},-t_j]\), and the active minus names read their actual \(S_3\) on \([t_j,t_{j+1}]\), with each name's original shift. In the bottom sector minus 1 and minus 2 read their original \(S_3\) on \(R_{t_3}\); minus 3 reads \(S_2\) on \(Q_{t_3}\). The graph lift of the first two bottom sources into the bottom target does not identify their score cuts with the third.

On the left, the first sector uses \(S_1\ge-V\) for labels 1 and 4; the second uses \(S_1\in[-U,-V]\) for label 1 and \(S_3\in[V,U]\) for label 3. At \(E\), low label 2 uses \(S_2\in[U,W]\), high label 1 uses \(S_1\in[-W,-U]\), and label 3 uses \(S_3\in[U,W]\) in both classes. At \(Q_W\), label 2 uses \(S_2\ge W\) and label 3 uses \(S_3\ge W\) on the literal \(R_W\). All intervals refer to the indicated original paths. Their marginal laws are the corresponding Gaussian truncations with the declared label shifts; no individual score is evaluated in a different path after the graph transport.

The rank-weighted average uniform column in a sector has the literal original supporting profile \(\rho_{ri}=d^R_r d^L_{ri}/6\), with \(d^L_{ri}=(v_r,1-v_r,1-v,v)\), \(v_r=u\) for low and \(w\) for high. Let \(S_R,S_L\) denote the centered marginal normal laws on the two physical supports. The jointly differentiable supporting means in the **uncentered original** scores are
\[
 \alpha_R=\frac13\sum_{j=1}^3\mathbb E|S_R+t_j|,\qquad
 \alpha_L=\frac12\mathbb E|S_L+V|+\frac13\mathbb E|S_L+U|+
           \frac16\mathbb E|S_L+W|+\frac a6.
\]
Indeed high right names have total weight \(1/3\); their left mean is \(a/2+(\mathbb E|S_L+W|+\mathbb E|S_L+V|)/2\), whereas the low mean uses \(U\) and center zero. The interior joint-derivative and exact orbit hypotheses come from the strict bump margin in the cyclic reference. The reference's raw rate \(2(a_3-a_1)v_p(3)+v\sum_r d_r^R v_p(q_r)\) is unchanged because only the top left band uses \(q_r\). The finite estimates below use actual clipped losses, not this limiting formula in place of a finite group.

## 2. Capacity domination on the full priced matrix

Write \(b_R=a_3-a_1\), \(b_L=w-v\). Use product capacities formed from
\[
 \lambda^R=(1-b_R,a_2-a_1,a_3-a_2,1-b_R),\quad
 \lambda^L=(1-b_L,u-v,w-u,1-b_L).
\]
Every actual right name has total right capacity at most one. For each fixed right name both left class tables have capacity at most one for each actual left name: high 1 uses the first three pieces (sum one), low 1 uses only the first two, both 3 use the last three (sum one), and the remaining labels use subsets of these. Thus each actual paired label spends at most one in total. The product capacity slack per coefficient row and slot is exactly
\[
 s_R+s_L=(a_1+1-a_3)\,\mathfrak h\!\left(\frac{a_1}{a_1+1-a_3}\right)
 + (v+1-w)\,\mathfrak h\!\left(\frac{v}{v+1-w}\right),
\]
where \(\mathfrak h\) is binary entropy in natural logs. Both terms are positive.

There is additional unequal-aperture slack with genuinely joint capacities. Increase only the one-slot capacity at \((P_1,P_V)\) by
\(\delta=\min(b_R,w-u)>0\). This affects exactly its six original labels. For high \(1+\), its left-1 offer has unused capacity \(b_R\), and left 4 has at least that much. For low \(3+\), its left-1 offer has unused capacity \(w-u\), and left 4 has at least that much; low \(2+\) uses a subset of the \(3+\) right sectors and has at least the same surplus. Therefore the boosted list \(\widehat\lambda_{\sigma\tau}\) still spends at most one on every original paired label. Its exact slack is
\[
 s=s_R+s_L+a_1 v\,\log\!\left(1+\frac{\delta}{\lambda^R_0\lambda^L_0}\right)>s_R+s_L.
\]
No optimality of the joint capacities is claimed.

## 3. Use exactly the same projected witnesses at the primes and the real place

For \(N\) slots use the genuine [exact-count padded orbit](rectangular-cuts-at-one-supporting-direction.md#4-a-single-permutation-orbit-of-input-conditions). In particular \(k_i=\lceil N(\rho_i+\eta_N)\rceil\), \(L_N=\sum_i k_i-N\), and the actual two thresholds for a full word with prefix \(\mathbf i\) and tail \(\mathbf j\) are
\[
     Y_{\mathbf i h}+Y_{\mathbf j h}\ge N(\alpha_h-\eta_N)-K L_N,
             \qquad h=R,L.
\]
These are the original uncentered scores. We do not subtract a label-dependent center from either displayed total. For each tensor-sector split its nonsingular square coefficient matrix by **one** nonzero block Laplace term for the prescribed partition of the coefficient rows into groups \(T\) of size \(m_T\). Each group uses that literal selected list for both computations. Drop any selected prefix whose original counts fail the tolerance; for each retained prefix choose one admissible exact-count tail representative, independent of the sector and prime. On its original primitive source leaves apply both true prefix score thresholds, then tensor with the common tail event of AP24c §4. The retained physical image is a subimage of the actual padded orbit image \(I_T\) on precisely these signed coefficient columns.

A sector and a uniformly chosen one of its full allocated coefficient columns, with sector probability \(\theta_\omega\), has the one-slot original label/leaf law described above, and the independent product law over disjoint slots. Its scores are the original one-frame conditional scores on the **source** leaves, including \(E,D,R_W\) in their own frames and the high center. Their finite Gaussian mixtures satisfy the same subgaussian moment estimate as at equal aperture. The total true deleted source ranks \(\Xi_N=\sum_T\Xi_{N,T}\), with frequency, prefix-score and common-tail losses counted, are
\[
 O(6^N e^{-cN\eta_N^2}+6^N e^{-cL_N}).
\]

For each sector/block complete the selected frequency survivors inside its coefficient rows by coordinate axes only to form a square proof matrix \(K_{\omega,T}\), counting the missing columns as \(k_{\omega,T}\). This completion is not an admitted raw source. The rank-correct clipped loss of the frequency-surviving diagonal is at most \(\theta_\omega v_p(\det K_{\omega,T})\): in a saturated basis of the surviving rectangular column span its raw index divides the completed square determinant. The later actual primitive source restrictions cost at most \(h\) times the deleted source ranks. Filter the actual projected target by its physical initial segments. The image intersected with each initial segment contains the source images with that diagonal or earlier, and the corresponding graded projection contains the specified cut diagonal images. Thus earlier spill cannot lower the length. At every ordinary prime and depth, on the actual original raw output,
\[
 e_{p,h}(I_T)\le\sum_\omega\theta_\omega v_p(\det K_{\omega,T})+h\Xi_{N,T}.
\]

Take arbitrary positive prices \(z_W\) on all original padded words, common on every occurrence of a chosen word. Put \(Z=(\sum_{\sigma\tau}\widehat\lambda_{\sigma\tau})^N\); assign price \(\varepsilon/Z\) to each auxiliary axis in each selected minor. For \(G'_T=C'_T\operatorname{diag}(z_W)(C'_T)^t\), let \(G_{\omega,T}\) be the priced Gram of \(K_{\omega,T}\), and let \(\Lambda_\omega\) be the product of the boosted capacities along \(\omega\). Then
\[
       G'_T+\varepsilon I\succeq\sum_\omega\Lambda_\omega G_{\omega,T}.
\]
An original retained prefix always uses its same actual tail representative and total capacity at most one, and an auxiliary axis contributes at most \(Z\) times its auxiliary price. This is domination of the **entire** priced matrix, with no independent product-price hypothesis. Applying logdet concavity at the true rank weights \(\theta_\omega\) to \((\Lambda_\omega/\theta_\omega)G_{\omega,T}\) gives the stated capacity entropy. Each selected square contributes twice its log absolute determinant and the sum of its declared log prices; the log absolute determinant bounds the finite prime sum on that same square. Thus for any fixed finite prime set \(\mathcal P\),
\[
\begin{split}
2\sum_{p\in\mathcal P}\log p\,e_{p,h}(I_T)+\sum_W d_{T,W}\log z_W + m_T N s
\le{}&\log\det(G'_T+\varepsilon I)\\
&+\bigl(\sum_\omega\theta_\omega k_{\omega,T}\bigr)\log(Z/\varepsilon)
 +2h\Xi_{N,T}\sum_{p\in\mathcal P}\log p.
\end{split}
\]
Here \(d_{T,W}\) is the actual retained assignment mass; both the determinant and the valuations come from \(K_{\omega,T}\). The physical graph projections are used only for the primitive filtration and its diagonal images, not to change the inherited Euclidean metric on the coefficient rows. The padding count is bounded by the same frequency deletions. The errors sum to \(o(N6^N)\) with the original \(h=h_N\) and \(\varepsilon=e^{-c_1N}\). For arbitrary whole-word prices retain the actual priced sum instead of substituting a product profile; for fixed base product prices the original profile is recovered up to \(o(N6^N)\) as in AP26r. At unit prices and a single full row group, \(G'_T=C'(C')^t\) and \(C'\) has an original nonzero integral column. Thus \(\log\det(G'_T+\varepsilon I)\le 6^N\log(\|C'\|_{\mathrm{op}}^2+\varepsilon)\), giving the AP24c inequality here with the explicit improvement
\[
 \sum_{p\in\mathcal P}\log p\,e_{p,h_N}(I_T)
 \le 6^N\log\|C'\|_{\mathrm{op}}-\tfrac12sN6^N+o(N6^N).
\] This is not a classification of arbitrary incompatible aperture systems or independent assembly at every partition/count growth rate.

## 4. Explicit strict unequal-aperture example and exact replay

Use the same normal scale at both ends, \((a_1,a_2,a_3)=(2/3,3/4,5/6)\), \((v,u,w)=(2/3,5/6,17/20)\), and \(q=(2,7,7,2,2,7)\) in the original order. Put \(a=2(W-U)\); this gives a genuinely strict shift. In fact \(\Phi(6/5)>17/20\) by integrating \(e^{-x^2/2}\ge1-x^2/2\) and using \(\sqrt{2\pi}<13/5\). On the relevant interval the inverse normal slope is at most \(\sqrt{2\pi}\, e^{18/25}\); since \(e^{18/25}\le17/8\), \(a/\sigma_L <(17/240)\sqrt{2\pi}< (1/12)\sqrt{2\pi}\le(t_2-t_1)/\sigma_R\). Thus the strict score margin is not a numerical approximation. The four left probabilities are \((2/3,1/6,1/60,3/20)\), the boosted corner capacity is \(251/360\) instead of \(245/360\), and its extra slack is \((4/9)\log(251/245)\) per row and slot. The unboosted left slack is \((2/3)\log(49/40)+(3/20)\log(49/9)\). The same strict raw rates are \((\Delta_2,\Delta_3,\Delta_7)=(7/6,1/3,5/6)\).

The standalone exact replay (`computations/unequal-aperture-cyclic-orbit/README.md`) verifies all signed sector matrices, label capacities and original leaf marginals, and tests the same projected padded minors under nonfactorized rational prices across all partitions of the six coefficient rows. Its deliberately small artificial deletions are a finite Gram stress test, not a Gaussian score-window replacement. The estimates above keep the actual score windows and physically transported labels.
