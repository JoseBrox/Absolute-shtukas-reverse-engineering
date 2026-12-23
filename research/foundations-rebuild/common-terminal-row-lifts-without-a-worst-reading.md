# Common terminal-row lifts without a worst reading

This supplements the [original terminal-row coupon calculation](paid-counts-and-ordinary-depth-on-the-original-terminal-row.md). For every finite nonempty family of readings in the original W cube and \(N\ge200\), on the single original row \((e_3^*\boxtimes e_1^*)^{\otimes N}\), one original coefficient word can be chosen on each retained primitive cell to satisfy both scored windows for every reading. Relative to the ordinary meet of separately projected images, the projection of the original ordinary meet loses at most \(O(Nw^2+\min(1,Nw)+h e^{-cN})\) in \(3\)-adic image length at each integer depth \(h\ge1\). Here \(w\) is the oscillation of the unit pivot and one full physical scalar row has length \(h\). The family need not contain the worst corner. Both original score-only cutoffs and full-array supporting means are unchanged.

## 1. One common primitive bulk, independent of family size

Use dimensionless standardized scores and W's original cube radius \(b=1/48000\). For each reading \(\theta\) write
\[
 m_\theta=(t_2^\theta+t_3^\theta)/2,\quad
 d_\theta=t_3^\theta-t_2^\theta,\quad
 U_\theta(X)=\max(X+t_2^\theta,-X-t_3^\theta).
\]
The right-only min coupon is \(K_\theta^R\) of the terminal-row calculation, with atom at gain \(d_\theta\) on \(X\ge-m_\theta\). Let \(d_{\min}=\inf_{\text{W cube}}d_\theta>.28\). There is one fixed primitive right event \(G_N\) of rank at least \(1-Ce^{-cN}\), independent of any requested family, on which every reading costs at most \(.39N\) coupons and at least \(.77N\) slots are **commonly saturated across the entire W cube**, for \(N\ge200\). Here is a finite construction. Require the central empirical unit mean to be within \(1/1000\) of its expectation; this has exponential error by Gaussian Lipschitz concentration of the genuine right S1/S2-frame sum. Each original t moves by at most \(6b\) from center, so \(\sup_X|U_\theta-U_0|\le6b\), and the corresponding normalized centered empirical means differ by at most \(12b<1/1000\). Thus the sample error is \(<1/500\) for all readings. Also require at least \(.77N\) slots with \(X\ge-.81\), an independent-across-slots binomial count with expectation \(>.78N\) and exponentially small error. They are all saturated because \(\min_\theta m_\theta>.81\). The verified cube bound \((\alpha_R^\theta-\mathbb E U_\theta)/d_\theta<3/8\) and \(d_\theta>.28\) imply \(K_\theta^R\le.39N\) and enough saturated slots, uniformly in nonnegative tolerance. These two true one-frame predicates define \(G_N\); no union bound over readings is used.

Keep the [original common left event](common-first-row-section-and-mixed-folded-transition.md#a-fixed-simultaneous-left-selector) \(L_N\) of rank at least \(1-Ce^{-cN}\) and its fixed left labels 1,3 on the separate original \(S_1,S_3\) carrier. It passes the unchanged left test for every actually selected right tag, not a compensating extra right budget.

## 2. A mismatch strip is the only cost of selecting the same original words

For the requested finite nonempty family \(\Theta\), put \(m_-=\min_\Theta m_\theta\), \(m_+=\max_\Theta m_\theta\), \(w=m_+-m_-\), and use the fixed common unit pivot \(m_c=(m_-+m_+)/2\). Choose \(b_2\) if \(X\ge-m_c\) and original \(3-\) otherwise. Outside the strip \(S=[-m_+,-m_-]\) this is the exact best unit name for every reading. Inside, if its label differs from the reading's own best unit label, the loss is \(2|X+m_\theta|\le w\); this uses the original affine score difference \(2(X+m_\theta)\) and \(|m_c-m_\theta|\le w/2\). Thus the entire summed unit-score loss is at most \(w N_S\), \(N_S=\#\{X_i\in S\}\), for each reading. For \(w=0\) the loss is zero (tie conventions have identical scores). There is no score loss elsewhere.

On \(G_N\) put \(K_{\max}=\max_\Theta K_\theta^R\), finite, and choose
\[
                       R(X)=\big\lceil wN_S/d_{\min}\big\rceil .
\]
Pay \(K_{\max}+R(X)\) times on common saturated slots (e.g. the first such slots in a fixed order), taking the actual \(b_3=3+\) there. They are all at or above the common pivot so their basic unit choice was \(b_2\); the paid upgrade adds **exactly** \(d_\theta\) on every reading. The coupon budget suffices even at the largest original cube width: \(w\le12b=1/4000\), \(N_S\le N\), so \(R(X)\le N/(4000\cdot .28)+1\). Together with \(K_{\max}\le .39N\) and \(N\ge200\) this is \(<.40N\) paid slots compared to at least \(.77N\) common saturated slots. For each \(\theta\), replacing its individually optimal best-unit score by the fixed common-unit score costs at most \(wN_S\); its count \(K_\theta^R\le K_{\max}\) can be supplied within the common saturated slots, and the extra \(R(X)d_\theta\) pays the entire mismatch loss. Thus the original **same** right word passes the original right test for every requested reading. Appending the same common left indices on the actual right tags passes the unchanged left test on \(L_N\).

For every finite family refine the genuine same-frame primitive cuts for all of its right score tests, its finitely many unit and gain pivots, its \(K_\theta^R\) score pieces, the fixed common saturated/strip cuts, and the actual left selector cuts. On a cell the prescribed coupon count, positions, right names and left names are fixed. The rectangular product source of that cell lies in both **original** cut domains of its one fixed coefficient word for every reading. Inserting that original tensor gives an ordinary lift to the full carrier with projected coefficient \(3^{K_{\max}+R(X)}\). At \(3\) this is a multiplied lift, not a primitive unit section except when its exponent is zero. It does not confuse wordwise memberships with any new prime-specific score test.

## 3. Actual ordinary comparison and limit scope

Let \(J_{\mathrm{pre}}=\pi(\bigcap_{\theta\in\Theta}I_\theta)\), \(J_{\mathrm{post}}=\bigcap_{\theta\in\Theta}\pi(I_\theta)\); the meets are ordinary before any reduction. The untrimmed upper is the *meet of the separated right-only projected coupon ideals*, extended by the full left carrier. On the common primitive score region \(G_N\boxtimes L_N\), exponent \(K_{\max}\) is the true scalar ideal of \(J_{\mathrm{post}}\), using the common left event for each reading separately; our common lift gives \(\pi\) of a subimage of the original full meet with exponent \(K_{\max}+R(X)\). Both upper and lower comparison lattices split on these actual same-frame cells, so no reduction of a fresh kernel is at issue.

For each fixed ordinary image \(J\), let \(J_{p,h}\) be its ambient image at depth \(h\), and \(\ell_{p,h}(J)\) its length normalized to one physical scalar row, whose full capacity is \(h\). At \(3\), per cell the upper minus lower \(h\)-length is
\((h-K_{\max})_+-(h-K_{\max}-R)_+\le R\) on the good region, and at most \(h\) elsewhere. The strip uses a true original Gaussian \(X\), so \(\mathbb E N_S\le N\phi(0)w\). Therefore
\[
 0\le \ell_{3,h}(J_{\mathrm{post}})-\ell_{3,h}(J_{\mathrm{pre}})
 \le \frac{\phi(0)}{d_{\min}}Nw^2+\min(1,N\phi(0)w)
                      +Ch e^{-cN}.                                     \tag{1}
\]
Indeed \(\lceil u\rceil\le u+\mathbf1_{u>0}\), and \(\Pr(N_S>0)\le\min(1,N\phi(0)w)\). At \(p\ne3\) all these scalar coefficients are units, giving only \(Ch e^{-cN}\). The omitted region and every error constant are independent of family count. This proves an ambient ordinary \(h\)-length comparison on one literal row, not equality outside the bulk, optimality of the common word, or interchange of meet and reduction.

For a single ordinary layer at prime 3, the corresponding bound is a threshold interval:
\[
 0\le \Delta_h(J_{\mathrm{post}})-\Delta_h(J_{\mathrm{pre}})
     \le \Pr\bigl(G_N\cap\{K_{\max}\le h-1<K_{\max}+R\}\bigr)+Ce^{-cN}.
\]
Here \(\Delta_h(J)=\ell_{3,h}(J)-\ell_{3,h-1}(J)\). For each fixed ordinary image \(J\), reduction maps \(J_{p,h}\) onto \(J_{p,h-1}\), so its layer is the kernel length in the last digit of the same ambient, as in the [terminal-row layer identity](paid-counts-and-ordinary-depth-on-the-original-terminal-row.md#2-exact-finite-right-only-and-two-score-ordinary-laws). This makes layer lengths monotone under inclusion of fixed images; it does not identify any fresh intersection of depth-\(h\) images with the reduction of an ordinary meet. A coupon surcharge shifts the critical probability, so (1) is not a uniform per-layer exponential bound. Whenever \(w=o(N^{-1/4})\) and \(h=O(N)\), (1) is \(o(\sqrt N)\), preserving the capped critical *length* comparison with the separately projected meet. No fixed-width family plateau, equality of critical coupons, or bound for the full marked carrier is inferred.
