# Ordinary source chaining with unequal prime means

If different readings have the largest mean loss at different primes, the strict ordinary meet pays each prime's own largest mean, with an \(O_p(6^N\sqrt N)\) remainder independent of the number of requested readings. On a six-parameter family of original score windows, this gives a square-root **ambient upper** error above the strict worst reading. The actual intrinsic loss inside an endpoint has the corresponding leading drift, but no square-root error is claimed there.

This extends the [equal-mean primitive-source comparison](square-root-ordinary-comparison-on-the-original-compensated-cube.md) on the same original signed array as the [compensated three-parameter cube](ordinary-clocks-on-a-nonfactorized-prime-aperture.md). A small explicit price drift fits within one inherited coefficient Gram. A separate pair on that same array shows that a larger drift can defeat the Gram if the baseline's complete price pairing is kept. All intersections here are ordinary, before reduction.

## 1. Unequal means: exact directed edge formula

Use the same primitive original strict sources \(D_\theta\) of rank \(m\), ordinary injective maps \(F_\theta\) to \(X\) with own images \(L_\theta\), fixed local conductor \(p^aX\subset L_\theta\), and the [joint component depth laws](primitive-products-at-every-depth.md#3-conditional-distributions-in-a-bounded-window). Require one reading's own normalized component mean \(\mu_{\theta,p}\) deterministic almost surely, **not** necessarily equal between readings. A verified all-power own strict cap concentrating at its own rate is enough: the conditional iid law in the same component, tested at depth \(\lfloor n\mu_{\theta,p}\rfloor\) gives \(\mathbb E\min(\mu_{\theta,p},b_\omega)=\mu_{\theta,p}\), while the own index gives \(\mathbb E b_\omega=\mu_{\theta,p}\). Thus the conditional mean \(b_\omega\) equals that own deterministic value. Equivalently a verified own primitive coefficient chart yields the same componentwise mean. Merely knowing an averaged one-slot mean would not suffice.

Let \(P\) be a parent with \(\mu_{P,p}\ge\mu_{C,p}\) for its child \(C\). In the original source spaces form the primitive graph \(\Gamma=\{(x,y)\in D_C\oplus D_P:F_Py=p^a F_Cx\}\). Its first projection is ordinarily isomorphic to \(D_C\), by ordinary conductor containment and ordinary injectivity, and its second image \(H\subset D_P\) contains \(p^{2a}D_P\). At depth \(2a\) it is the full preimage of \((p^aL_C)_{2a}\) in \((D_P)_{2a}\) under \(F_P\), because \(p^{2a}X\subset p^a L_C\). Thus the two restrictions share the same finite kernel. The [ordinary component graph-and-floor comparison](square-root-ordinary-comparison-on-the-original-compensated-cube.md#3-the-relative-edge-tail-in-its-original-source) gives finite-window rank-nullity on both restrictions, so
\[
 m^{-1}\big(w^\omega_{2a}(D_P)-w^\omega_{2a}(H)\big)
        = (2a-\mu_{P,p})-(a-\mu_{C,p})
        =a+\mu_{C,p}-\mu_{P,p}.
\]
Consequently the finite normalized relative depth law \(\xi=Z_\omega-a\) is bounded by \([-a,a]\), with deterministic nonpositive mean \( -d=\mu_{C,p}-\mu_{P,p}\). The primitive graph products and zero defect of the first projection give, with the original \(N\)-slot scalar **\(p^{aN}\)**,
\[
 \ell_p\big(p^kS_P/(p^kS_P\cap S_C)\big)
   =M\,\mathbb E\mathbb E_\omega
       (\textstyle\sum_{i=1}^{N}\xi_i-k)_+ .\tag{1}
\]
Here \(S_\theta=L_\theta^{[N]}\), and \(M=m^N\).
Indeed the second tensor projection is the full ordinary original parent-source preimage of \(p^{aN}S_C\): the tensor first projection has zero \(I_p\) by the [ordinary product index formula](primitive-products-at-every-depth.md#1-statement), its generic map is an isomorphism, and the original tensor \(F_P^{[N]}\) is injective. The finite cap of the image of the primitive tensor graph projection is the conditional convolution of its one-slot laws by the same primitive-product comparison. The moment computations are in one common component diagram; the averaging is outside the independently repeated slots in each component. This is not an intersection of modular cylinders, nor a cross-reading target diagonalization.

It is important that nonpositive mean alone does **not** give a small variance. For a common cell of width \(w\), let \(D_P=G\oplus B_P\), \(D_C=G\oplus B_C\) be the actual common original named source and the two primitive complementary loss pieces, with fractions \(\beta_P,\beta_C\). The identical maps on \(G\) imply \(p^aG\oplus p^{2a}B_P\subset H\). Ordinary component contraction comparing the quotient \((H+p^aD_P)/H\) gives \(\mathbb E_\omega\xi_+\le a\beta_P\), as in the equal-mean case. To bound the negative drift, use the *reverse* literal enclosure
\[
 F_C(G\oplus p^aB_C)\subset L_P\cap L_C.
\]
The right inclusion follows with the whole original output on \(B_C\), via the verified conductor in \(L_P\), not by forgetting its earlier spill. The length of this enclosure in \(L_C\) is \(a m\beta_C\), so comparing ordinary ambient colengths gives \(0\le d=\mu_{P,p}-\mu_{C,p}\le a\beta_C\). Therefore
\[
 \operatorname{Var}_\omega(\xi)\le
 \mathbb E_\omega\xi^2\le a(2\mathbb E_\omega\xi_+ +d)
                      \le a^2(2\beta_P+\beta_C).                \tag{2}
\]
The centered increment has range within \([-2a,2a]\). Conditional Bernstein applied to (1) is consequently uniform; its mean shift is nonpositive and can be dropped on these directed edges. No comparison of conditional bases or of real metrics is involved.

## 2. Prime-specific worst trees and a common physical terminal envelope

Use nested cells with polynomial covering counts, supplied below by the dyadic mesh of the parameter box, to depth \(L=O(\log(N+1))\) with final width comparable to \(1/N\) in the Lipschitz case. In each occupied cell and **separately for the tested prime** choose a genuine requested reading of largest \(\mu_{\theta,p}\) in that cell. Parent cells contain child cells, so these edges all have exactly the sign required in (2), and the genuine root has \(\mu_p^*=\max_{\theta\ {\rm requested}}\mu_{\theta,p}\). No assumption is made that the prime-specific worst roots or intermediate readings coincide. These choices do not depend on the sampled ordinary component.

To use identical genuine actual-score representatives throughout the proof, choose independently one requested representative \(c\) in each final cell (any requested anchor can be its own cell's \(c\)). Add a same-cell edge from its prime-specific leaf to that \(c\); its drift is still nonpositive and its bad rank is of final-scale order. Then attach a **common original integer** source envelope, obtained by keeping the literal common good source of the entire cell and scaling the representative's omitted source by the common integer conductor. Locally its strict relative exponent law over \(S_c\) is \(a\,{\rm Bin}(N,\beta_c)\) in the representative's original source, with one final mean allowance \(aN\beta_c\). The envelope's whole output, including spill, has ordinary lifts into every reading in the cell. The lower images being intersected can therefore be specified by one original list of integer-presented terminal enclosures; the different accounting roots at different primes are not a single chosen physical or metric witness.

With \(n_j\) edges at level \(j\), \(\beta_j=O(2^{-j})\), and \(s_j\ge\log(2n_j)+2(j+1)\), choose
\[
 k_j=\left\lceil C a\big(\sqrt{N\beta_j s_j}+s_j\big)
           +{\bf1}_{\rm terminal}\,aN\beta_L\right\rceil .
\]
For the extra same-cell edge use \(\beta_j=O(\beta_L)\) and the same polynomial edge count. Integrating Bernstein above \(s_j\) bounds the edge tails in (1) by \(C a M(\sqrt{N\beta_j}+1)e^{-s_j}\). Polynomial counts and \(\sum_j\sqrt{2^{-j}(j+1)}<\infty\) give an \(O_p(M\sqrt N)\) total tail charge, and \(\sum_j k_j=O_p(\sqrt N)\) (including \(O(\log^2(N+1))\) and final \(N\beta_L=O(1)\)).

In one actual primewise ordinary ambient carrier start from \(Q_0=S_{\rm root}\) and make the successive primal restrictions
\(Q_j=p^{k_j}Q_{j-1}\cap\bigcap_{\rm level\;j}S_{\rm child}\). Multiplication costs \(k_jM\). The remaining quotient injects into the sum of that level's genuine edge quotients (1) because \(p^{k_j}Q_{j-1}\) is contained in the shifted ordinary parent for each edge. At the final level this produces a lower image in \(K_*=\bigcap_c E_c\), the common terminal envelope meet. Since \(K_*\subset K=\bigcap_\theta S_\theta\), this proves
\[
 NM\mu_p^*\le \ell_p(X_N/K)\le \ell_p(X_N/K_*)
                        \le NM\mu_p^*+O_p(M\sqrt N).             \tag{3}
\]
In any actual **strict** anchor \(S_\alpha\) the ordinary relative cost is \(NM(\mu_p^*-\mu_{\alpha,p})+O_p(M\sqrt N)\), with nonnegative extra above the drift. The cap at every depth is bounded above by that of the prime's worst root plus \(O_p(M\sqrt N)\), since \(K_*\subset S_{\rm root}\). The terminal integer enclosure contains \(p^{2aN}X_N\); the strict meet itself contains \(p^{aN}X_N\). A low cap never requires taking the modular intersection of separately generated images.

The sufficient hypotheses used here are: actual original primitive strict maps with bounded conductors and deterministic own component means, a polynomial-entropy parameter family, and a literal synchronized source split on the **whole** fine cell with small modulus (the same width condition supplies the small pairwise edge estimates). Equality of means is not required. The argument does not automatically supply a real price budget.

## 3. A six-parameter family with genuinely unequal prime means

Put \(b=1/48000\). Independently take \(x,u,z,\delta_1,\delta_2,\delta_3\in[-b,b]\) and keep the original right paths, upper marks and signed coefficient names:
\[
 \begin{gathered}
 (a_1,a_2,a_3)=(2/3+x,3/4+u,5/6+z),\qquad
 (\alpha_1,\alpha_2,\alpha_3)=(408,404,400)/480,\\
 W=\begin{pmatrix}a_1&1-a_2&0\\1-a_1&0&a_3\\0&a_2&1-a_3\end{pmatrix},
 \qquad
 Wh^{\,0}=(-\tfrac23(x-u),\tfrac83(x-z),-\tfrac23(u-z))^t,\\
                       v_j=2/3+h^{\,0}_j+\delta_j.
 \end{gathered}
\]
The original \(q\)-vector is \((2,3,7,2,3,7)\). Let \(t_j,A_j,V_j\) be the true physical quantiles at fixed \(\sigma\), \(c_j=A_j-A_3\). On the right keep the literal \(S_1+t_j,\ S_3-t_j\) paths and the last minus's **actual** \(S_2-t_3\) path. In both signs of pair \(j\) use the original uncentered left list \((S_1+A_j+c_j,\ S_2-A_3,\ S_3-V_j+c_j,\ S_1+V_j+c_j)\). Its own strict left center is \(c_j\). Original complements, graph domains, and marks are unchanged; in particular a moved minus-3 \(Q\) domain is not replaced by a receiving \(R\) domain.

The three original plus rank masses recover \(x,u,z\), and each original conditional left-4 incidence within pair \(j\) recovers \(v_j\), hence \(\delta_j\). These are six independently measurable parameters in the true native profiles. In fact the three prime means vary independently at any fixed right triple by the same invertible \(W\).

Here are the exact support reserves. The [compensated cube's bounds](ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles), \(\|h^{\,0}\|_\infty\le128b\) and Lipschitz constant less than \(129\), give \(|v_j-2/3|\le129b\) and \(\|\Delta v\|_\infty<130w\). The central normalized levels still lie in \((0,1/2)\): for instance \(\Phi(1/2)\ge 1/2+(\tfrac12-\tfrac1{48})/\sqrt{2\pi}>2/3+129b\). Therefore the central inverse-normal slope is less than \((8/7)\sqrt{2\pi}\), and
\[
 |V_i-V_j|\le\sigma\sqrt{2\pi}(8/7)\,258b
              <\sigma\sqrt{2\pi}/120\le A_i-A_j\quad(i<j).
\]
Also \(2(A_1-A_3)<(17/240)\sigma\sqrt{2\pi}\) and the right gaps are at least \((1/12-2b)\sigma\sqrt{2\pi}\), so the original supporting margin persists:
\(17/240<(9/10)(1/12-2b)\). Thus the original pairwise downward companion shifts \(2\Delta c,0,\Delta c-\Delta V,\Delta c+\Delta V\) have exactly the required ordering and upper bound. The original positive-transfer table applies on its own actual right leaves, including the terminal graph; its right bump with \(\gamma=1/10\) pays the same delays, and the left bump is to each own \(c_j\). The same-\(S_1\) inclusion for label 4 in label 1 makes the generic left flag independent of the nonzero \(q_r\) **only generically**. The identical 48-original-strip proof gives true supporting derivatives for nearby positive scales and all individual original label shifts: the rank cost is \(O(\epsilon)\) on the literal tracks and the score displacement \(O(\epsilon)\), giving integrated error \(O(\epsilon^2)\). The original actual means and profiles therefore are
\[
\begin{aligned}
 \alpha_R^{\mathrm{score}}&=\tfrac13\sum_j \mathbb E|S_R+t_j|,\\
 \alpha_L^{\mathrm{score}}&=\tfrac13\sum_j c_j+
   \tfrac16\sum_j\big(\mathbb E|S_L+A_j|+\mathbb E|S_L+V_j|\big),\\
 \rho_{ri}&=\tfrac{d_r^R}{6}(\alpha_j,1-\alpha_j,1-v_j,v_j)_i .
\end{aligned}
\]
where \(d_{j,+}^R=a_j,\ d_{j,-}^R=1-a_j\). Moving any left parameter never replaces score-reading coordinates or imposes a new projected mean.

The [original one-reading arithmetic calculation](ordinary-clocks-on-a-nonfactorized-prime-aperture.md#2-own-strict-arithmetic-at-all-three-primes) uses only \(V_j<A_j\) and the actual primitive chart, not compensation. In each reading use its own integral terminal shear, the genuine \(q\)-independent crossed left primitive-axis construction, and the original right triples \((-1,3,3,1)\) in signed determinant. The pivot left lists are (1,4), (1,3), (2,3). Smith elementary exponents are 0 or 1 at 2 and 7; at 3 the determinant-three middle block with neither, one, or both paid among its two congruent 3-columns gives respectively \((0,0,1),(0,0,2),(0,1,2)\). Thus the conductor exponents are \((H_2,H_3,H_7)=(1,2,1)\), and a common integer conductor is 126; all other primes are strict units. The right-name/left-paid multiplication gives
\[
 (\mu_2,\mu_3,\mu_7)=(11/108,5/27,11/108)+\tfrac16 W\delta .
                                                               \tag{4}
\]
At 3, the mass at exponent 2 is the genuine nonfactorized
\((a_3-a_1)(\max(v_1,v_3)+\alpha_1-\alpha_3)/6\), as the earlier/transverse upper axes stay distinct and the two central paid bands are nested. The masses at 1 and 0 are then determined by \(\mu_3\) and total mass. Genuine disjoint products of an **own** reading's primitive blocks give its exact all-\(N\) cap law for this varying mean, verifying the deterministic component mean test of §1. No independence of right and left clocks within a native 3-slot is asserted.

Each row sum of \(W\) is \(<6/5\). For the entire cube the exact primewise maxima are
\[
 \begin{aligned}
 \mu_{2,\mathrm{cube}}^*=\mu_{7,\mathrm{cube}}^*
   &=\frac{11}{108}+\frac b6\left(\frac{11}{12}+2b\right),\\
 \mu_{3,\mathrm{cube}}^*
   &=\frac5{27}+\frac b6\left(\frac76+2b\right).
 \end{aligned}
\]
Indeed maximize the positive charged \(\delta\) entries, then the right row sums \(11/12+x-u,\ 7/6+z-x,\ 11/12+u-z\). The respective maxima require \((x,u)=(b,-b), (z,x)=(b,-b), (u,z)=(b,-b)\); no one native reading realizes them all. Already at right center the two actual \(\delta=\pm(b,0,-b)\) readings shift the three means by opposite vectors \(\pm(b/9,-b/12,-b/36)\), an order-\(b\) conflict at fixed original support chart between 2 and 3/7.

On each named right and left path the literal comparison is still nested across that label's parameter samples. The genuine common-cell source loss bound becomes
\[
 \frac{2\sum_j\operatorname{osc}a_j+\sum_j\operatorname{osc}v_j}{6}
 \le (6+390)w/6=66w .
\]
The upper marks are fixed; the two original right signs count their complementary aperture width, and the two moving central left labels each use their own fixed path. All omitted graph spill is paid by the source conductor, not erased in the target. Occupied cells are \(O(64^j)\) at level \(j\), so the whole verified cube falls under (3), simultaneously at 2,3,7 in the stated ordinary sense.

## 4. Actual upper, leading intrinsic drift, and the safe real budget

For the unpadded actual windows keep the two true original summed score tests at \(N(\alpha_e^{\mathrm{score}}-\sigma\eta_N)\), \(\eta_N\to0\), \(\eta_N\ge C_0N^{-1/8}\), and optionally the same original interval profile constraints. At final width \(1/N\), the same-word shifts are at most \(6\sigma\) on the right and \(387\sigma\) on the left: \((8/7)\sqrt{2\pi}\,130<387\). The total supporting means change by at most \(6\sigma,193.5\sigma\); the normalized per-label profile changes by at most \(131/(6N)\). Hence the original \(600\sigma\) threshold tightening and \(32/N\) frequency tightening still give literal word containment for every cell. Each common true score representative pays its own primitive retained deletion; across six dimensions
\[
 D_N=O(N^6M e^{-cN\eta_N^2}).
\]
Intersect \(K_*\) with the pure generic constraints of those tightened retained strict primitive images. The resulting ordinary subgroup lies in the true actual meet \(J\), rank loss at most \(D_N\), additional cap at most \(hD_N\). Consequently
\[
 C_{p,h}(J)\le \min(hM,NM\mu_p^*+O_p(M\sqrt N)+hD_N).
\]
The uncut strict cap of that prime's actual worst reading can also replace \(NM\mu_p^*\) before the extra charges. The [independent widened two-score ordinary lower](ordinary-clocks-on-a-nonfactorized-prime-aperture.md#5-the-actual-lower-bound-uses-both-original-score-tests) is uniform here, since the identical literal mark, transfer, tail, and conductor hypotheses survive; containment in the actual worst reading at each prime gives \(C_{p,h_N}(J)/(NM)=\mu_p^*+o(1)\) at \(h_N=\lceil N^{5/4}\rceil\), and
\[
  \frac{C_{p,h}(J)}{NM}
     =\min(h/N,\mu_p^*)+o(1)\qquad (h=O(N)).
\]
Here \(\mu_p^*\) is taken over the actual requested family, which may depend on \(N\). These are ambient statements; no \(O(M\sqrt N)\) lower error for actual windows is asserted.

In an actual anchor \(I_\alpha\), first pay its own outside-strict quotient by the **same reading's** \(S_\alpha\); the same outside-strict comparison gives \(o(NM)\) at \(h_N\) and need not be of order \(M\sqrt N\). Then pay the strict difference in (3) and the pure deletions. The reverse bound follows because \(C_{p,h}(J)-C_{p,h}(I_\alpha)=\ell_p((I_\alpha+p^hX_N)/(J+p^hX_N))\) is a quotient length of \(I_\alpha/(J+p^h I_\alpha)\). Thus the intrinsic late cap, in the actual endpoint's own coordinates, satisfies
\[
 \ell_p\!\left(I_\alpha/(J+p^{h_N}I_\alpha)\right)
       = NM(\mu_p^*-\mu_{\alpha,p})+o(NM).
\]
There is no asserted square-root remainder. The \(O(M\sqrt N)\) error is proved for the **strict** intrinsic drift and the ambient actual upper above the common strict worst, not after subtracting the actual anchor.

For real prices keep the one exact inherited \(G_N=C_N\mathrm{diag}(z_W) C_N^t\) of the [original priced comparison](ordinary-clocks-on-a-nonfactorized-prime-aperture.md#6-the-same-inherited-coefficient-gram) for arbitrary common positive original whole-word prices. The original signed square incidence bound \((5/6+b)(17/20)<5/7\) still holds on the enlarged box; all left label masses are at most \(17/20\). Capacity \(7/5\) times physical sector weights therefore gives the same own price inequality. If \(P_\theta=\sum_W d^\theta_W\log z_W\) is a complete original strict assignment, the price certificate for reading \(\theta\) pays the primewise worst arithmetic only after subtracting
\[
       D^\mathrm{price}_\theta=
          2\sum_{p\in\mathcal P}(\log p)(\mu_p^*-\mu_{\theta,p})
\]
from its slack \(\log(7/5)\). By (4), \(|\mu_{\theta,p}-\mu_{0,p}|\le b/5\), hence \(D^\mathrm{price}_\theta\le (4b/5)\log42\). The exact uniform slack \(s_0=\log(7/5)-(4b/5)\log42>0\) follows, for instance, from \(\log(7/5)>2/7\) and \(\log42<4\). Thus a single inherited inequality is
\[
\begin{gathered}
 \mathcal E_{p,h}=O_p(M\sqrt N)+hD_N,\\
 2\sum_{p\in\mathcal P}(\log p)C_{p,h}(J)+\max_\theta P_\theta+NM s_0
 \ \le\ \log\det G_N+2\sum_{p\in\mathcal P}(\log p)\mathcal E_{p,h}.
\end{gathered}
\]
A sharper form takes the maximum of the **complete adjusted** pairings \(P_\theta+NM(\log(7/5)-D^\mathrm{price}_\theta)\). No summing offers across readings, wordwise maximum, or common adapted/metric witness is asserted.

## 5. Hostile price guard, on the same signed array outside the small-drift box

The real drift condition is necessary as a gate, not a consequence of arithmetic chaining. Besides the [opposite scalar \((4,9)\) obstruction](ordinary-tensor-overlaps-from-common-primitive-sources.md#5-genuine-actual-fixed-gram-failure-under-prime-drift), the same original signed array already has the following separate two-reading control outside the small box. Fix \(\epsilon=10^{-6}\), common identical companions inside each reading with \(a_A=1-\epsilon,\ v=1-2\epsilon,\ c=0\). Use right masses
\[
 (1-3\epsilon,1-2\epsilon,1-\epsilon)\quad\text{(baseline)},\qquad
 (1/2+\epsilon,1/2+2\epsilon,1-\epsilon)\quad\text{(hostile)} .
\]
All three original right levels remain strictly ordered; the left strict complementary pieces are genuine because \(0<V<A\). Companion delay is zero. Different \(q_r\)'s still agree only in the generic flag via original same-\(S_1\) subtraction, not ordinarily. Thus the original summed generic flag is the disjoint convolution of the two original side flags. Both positive sections fill generically at their own centers. The original bumps preserve the flags, and for bounded paired-label shifts the excess of the full over the strict shifted supporting integral is confined to strips of rank \(O(\varepsilon)\) and score displacement \(O(\varepsilon)\). The original supporting-profile and both-score widened-lower arguments apply without the small-box delay inequality. Own arithmetic and true late rates are verified by the same right triples and literal left conductor chart. Both individual readings have positive real capacity slack, since their strict column incidences are strictly below one at this fixed \(\epsilon\).

Give unit price to the six original \((j+,1/4)\) columns, and \(\epsilon\) to all other original columns. The unit-priced literal signed square has determinant of absolute value 42. The baseline complete literal pairing in one slot equals \((21\epsilon-18\epsilon^2)\log\epsilon\) from its exact original incidence of low-price words. It is the larger of the two complete pairings, since the total plus mass is larger in the baseline and \(\log\epsilon<0\). The **un-normalized six-row** worst strict arithmetic means at \(2,3,7\) are
\[
 ((1-\epsilon)(1-2\epsilon),\ 5/2-9\epsilon+4\epsilon^2,\
                           (1-\epsilon)(1-2\epsilon)).
\]
They come respectively from the tie, the hostile reading, and the baseline. The rational exact Gram certificate in the replay is
\[
  \det G_1=\frac{1764377007083688519295358468483446047983}{10^{36}}<2000 .
\]
Twice the corresponding worst weighted arithmetic plus the baseline full literal pairing is at least \(2\log42+3\log3-432\epsilon>\log2000\): use \(\log2<1,\log7<2,\log3<2,\log10<3\) to bound the absolute corrections, and \(42^2\cdot27>2\cdot2000\). This is a fixed positive gap, not an asymptotic price-zero artifact. At tensor length \(N\), take the genuine product list of those positive original prices; \(\log\det G_N=N6^{N-1}\log\det G_1\) and the baseline complete pairing scales by the same \(N6^{N-1}\). The true late ordinary meet has the same primewise worst leading rates by its native marginal lower and (3) (even a finite-family comparison suffices), so the gap persists for actual windows, before demanding any common slack.

This hostile certificate rules out a required common-worst price comparison that preserves the baseline **full** literal pairing, hence also the maximum over complete pairings. It does **not** rule out all possible real comparisons or choosing another pairing. The safely small-drift native cube in §3 has the positive uniform budget of §4.

## 6. Exact replays

The [replay packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/unequal-prime-means-source-chaining) contains two checks. The main one tests the 64 corners of the enlarged cube: 1,712 original signed six-column determinant sectors, 1,536 original capacity entries, and all 64 inherited Gram residual identities. It checks the exact primewise maxima, the conflicting ordered pair, and 15 finite ordinary graph-tail identities on the literal right-graph model with nonzero earlier terminal spill. It also checks the outside-box determinant.

The independent standard-library replay verifies the 64 corners by rational elimination, finding 56 distinct ordinary prime profiles. It certifies the separate outside-box price gap with an integer determinant and explicit rational bounds on the logarithmic loss. These are exact finite controls, not finite Gaussian approximations or proofs of the component and actual-score estimates.
