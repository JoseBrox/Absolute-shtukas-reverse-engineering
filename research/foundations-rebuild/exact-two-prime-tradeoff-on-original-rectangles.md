# An exact two-prime tradeoff in the critical rectangular cuts

On the critical three-pair chart, there is a one-parameter family of supporting profiles. Moving along it decreases the loss at \(7\) and increases the loss at \(2\). The formulas below concern the full raw images of the original endpoint windows, not just the indices of selected independent witnesses. They hold even without testing label frequencies.

## 1. The chart and the statement

Use the [critical arithmetic variant](sharp-score-transport-in-a-three-pair-cycle.md#6-at-the-boundary-the-geometric-section-can-overstate-the-prime-loss) of AP-007.25m. On the right, take \(0<t_1<t_2<t_3\), \(d=t_2-t_1\), \(b_j^-=e_j\), and
\[
 b_1^+=(1,2,0)^t,\qquad b_2^+=(1,1,1)^t,\qquad b_3^+=(1,0,3)^t .
\]
The right scores are \(S_1+t_j\) on the plus columns, \(S_3-t_j\) on the first two minus columns, and \(S_2-t_3\) on the third. The right directions \(S_1,S_2,S_3\) are the original pairwise opposite scores of AP-007.20d. Write \(P_j=\{S_1\ge-t_j\}\), \(R_j=\{S_3\ge t_j\}\), and \(H_{12}=P_2\cap R_1,\ H_{23}=P_3\cap R_2\).

The left scores are \((S_1+U,S_2-U,S_3-V,S_1+V)\) on the four columns of \(C(q_r)=(e_1,e_2,e_1+e_2,e_1+q_re_2)\), with \(V>0\) and \(U>V+d/2\). On both left companions of the first right pair, add \((d/2,d/2,0,d)\). Those two companions are called high; the other four are called low. The high center is \(d/2\); the low center is zero. Set \(q_{2+}=7\) and \(q_r=2\) otherwise. Write $X,Y$ for the right and left scores of an original label, including their specified shifts. The right and left copies of a score use separate supports. Their Gaussian standard deviations are \(\sigma_R,\sigma_L\), respectively. Put
\[
 a_j=\Phi(t_j/\sigma_R),\qquad a_V=\Phi(V/\sigma_L),\qquad
 a_H=\Phi((V+d/2)/\sigma_L),\qquad C=(a_2-a_1)a_V .
\]
Here \(\Phi\) is the standard normal distribution function, and \(m=6\) is the number of coefficient rows.

Let \(\alpha_R^0,\alpha_L^0,\rho^0\) be the original strict section's normalized endpoint means and individual profile. These are obtained by weighting its primitive source pieces by rank divided by \(m\). Write \(h=(1+,4)\), \(\ell=(2+,4)\). For \(0\le\theta\le C\) put
\[
 \alpha_R^\theta=\alpha_R^0-d\theta/m,\qquad
 \alpha_L^\theta=\alpha_L^0+d\theta/m,\qquad
 \rho^\theta=\rho^0+\theta(e_h-e_\ell)/m.
\]
Use the original coefficient words in \(N\) disjoint copies. In each word take the two actual marked cuts requiring the right and left score sums to be at least \(N(\alpha_R^\theta-\eta_N)\) and \(N(\alpha_L^\theta-\eta_N)\), respectively, with \(\eta_N\to0,\ \eta_N\ge2N^{-1/8}\). Optionally require each original label frequency to be within \(\eta_N\) of \(\rho^\theta\). Let \(e_{p,n_N}\) be the depth times the actual geometric image rank minus the length of its raw image, as in [AP-007.24c §1](rectangular-cuts-at-one-supporting-direction.md#1-statement) at \(n_N=\lceil N^{5/4}\rceil\). Then
\[
 \boxed{\quad
 \lim_N\frac{e_{2,n_N}}{N6^{N-1}}=a_H+(2-a_2)a_V+2\theta,\qquad
 \lim_N\frac{e_{7,n_N}}{N6^{N-1}}=a_2a_V-\theta.
 \quad}                                                               \tag{1}
\]
The same result holds in the padded exact-type orbit specified in §6 below. The profile \((\alpha_R^\theta,\alpha_L^\theta,\rho^\theta)\) is a supporting profile for the normalized geometric volume at the critical score.

## 2. A section realizing the selected profile

Choose an interval subband of \(H_{12}\) in its \(S_1/S_3\) frame of rank \(\theta/a_V\); normal continuity gives every such rank. On its product with \(P'_L=\{S_1\ge -V\}\), transfer the selected primitive source cut from \(\ell\) to \(h\) as in AP-007.25m §6. The removed and inserted total scores coincide there. Their separate endpoint difference is \((-d,+d)\), and exactly the displayed individual label weights change. The new section remains generically invertible. It gives an affine lower bound on geometric volume under endpoint scaling and individual shift perturbations, by integrating its own cuts. Equality at the critical score proves the supporting assertion.

For the determinant calculation write \(x=(1,0)^t,\ y=(1,2)^t,\ z=(1,7)^t\). On the cell the three right directions are \(e_1,b_{2+},b_{3+}\); their strict left pairs are \((x,y),(x,z),(x,y)\). Replace only \(b_{2+}\otimes z\) by \(b_{1+}\otimes y\). In the actual right basis
\[
 b_{1+}=-e_1/3+2b_{2+}-2b_{3+}/3 .
\]
The determinants are \(252=2^2 3^2 7\) and \(144=2^4 3^2\), respectively. At \(2\) and \(7\) the right inverse is integral and the other original witnesses on the cell give the indicated elementary subtractions. The uncapped indices of the nominal section are
\[
 \delta_2=a_H+(2-a_2)a_V,\qquad \delta_7=a_2a_V ,
\]
using the [one-end asymmetric section](exact-prime-rates-for-asymmetric-marked-cuts.md#1-one-shifted-section) and the right unit determinants at these two primes. The new section has respective indices \(\delta_2+2\theta,\delta_7-\theta\).

In disjoint powers, use this section and intersect each primitive source word with the original rectangles and any prescribed frequency conditions before applying its coefficient. The rank-weighted one-slot score and label mixture gives the claimed means and profile. It is a finite mixture of conditional Gaussian laws with finite second moments, including the selected interval. The slots are disjoint, so the omitted rank under these tests is \(O(MN^{-1/2})\), \(M=6^N\), by the variance bound. Shrinking the source costs at most \(n_N\) times the omitted rank in image length. The section before shrinking has its full rank \(M\), and its uncapped tensor-map index is \(N6^{N-1}\) times its one-slot index by [AP-007.5c](primitive-products-at-every-depth.md#1-statement). The admitted part is contained in the full original image. This proves the upper limits of (1) and the near-full geometric rank.

## 3. Calibrating two scalar prices at the tie

Write the original total score as \(Z=X+Y\). At \(7\) multiply **both** original columns in \(\mathcal H=\{(1+,4),(1-,4)\}\) by \(7\); at \(2\) multiply **only** \(\ell\) by \(4\). Denote the two integral arrays by \(B'_7,B'_2\). The scores and geometric flags do not change; the generating standard columns \(b_j^-\otimes e_i\) for \(i=1,2\) are unscaled. The scalar large-dilation losses are
\[
 \Delta_7(B'_7;Z)=\delta_7+a_H,\qquad
 \Delta_2(B'_2;Z)=\delta_2+2a_2a_V .                                  \tag{2}
\]
The nominal section on the priced columns supplies the upper bounds by applying the [one-cut formula](one-cut-formula-for-the-full-mixed-determinant.md#1-statement) and the same section concentration.

For the lower bounds, project the charge in [AP-007.23e](the-prime-loss-of-a-whole-flag.md#1-statement) simultaneously into the receiving right groups. Use their actual strict right inverse, integral at these two primes. Trim each receiver to its score \(X_s\ge\varepsilon\), and in receiver \(2+\) remove the strip \(P_1\cap\{0\le S_1+t_1<\varepsilon\}\) from it. This leaves the \(H_{12}\) tie present. These are primitive bands commuting with the receiver's right score cuts.

All off-right incoming projections have a positive compensated score margin on the trimmed receivers, except for \(h\to 2+\) on \(H_{12}\). Within a class and from low to high the left lag is nonpositive, and a negative right source into a trimmed receiver has right gain at least \(\varepsilon\). From high to low, labels other than 4 lag by at most \(d/2\). The only critical left-four deliveries outside \(H_{12}\) have right gains \(d+2(S_1+t_1)\) on \(P_1\) into \(2+\), and \(d+2(-S_1-t_2)\) on \(H_{23}\) into \(2-\). The gained amount into \(3+\) from these high sources is at least \(t_3-t_1>d\). On the original \(R_3\) graph, \(b_{1+}=e_1+2e_2\) uses only the actual minus witnesses 1 and 2, and the source depth is at least \(t_3-t_1\). These are the sector projections of AP-007.25m §6. A uniform positive margin on the trimmed receivers puts each such term in the **preceding primitive** receiver grade for sufficiently fine meshes.

At the exact tie the projected priced source is already in the receiving **raw** image at the same score. The right projection coefficient is \(2\); the left identities are
\[
 14y=4z+10x\quad\text{over }\mathbf Z_7,\qquad
 2y=(4z)/7+(10/7)x\quad\text{over }\mathbf Z_2 .
\]
On that same left \(S_1\) input, the receiving left column 1 has score higher than receiving left column 4 by \(U-V>0\). Thus the identities apply at every depth on the full left input cuts, not only their positive sections.

For precision, in a finite decreasing threshold list, the projected primitive flags are precisely the receivers' own primitive flags: the nominal positive-right section gives the generic direct sum, and the receiver coordinates and band projections are integral at the prime in question. The preceding primitive term projects onto the preceding receiver grades. For every grade except the first, the incoming-term inclusions give a surjection from the whole charged quotient onto the direct sum of the trimmed receiver quotients. Conditional left graded lengths are calculated at finite depth by subdividing each receiving right band into primitive score bands, applying AP-007.5c, and refining by rank-strip continuity. The left levels under this integral are the common list translated by the receiving right score. Use nested finer lists with expanding ends, taking the depth limit for each list. By AP-007.23e and monotone convergence the corresponding left charge integrals recover the one-end scalar losses. The omitted top grade tends to zero: each left strict section has an inverse after multiplication by a fixed prime power. At levels above its center the strict source cuts are a direct subsum, so the same power kills the quotient for the graded output at that upper cut; below the center the full strict section already suffices. The resulting uniform bound by a constant times the top-cut rank tends to zero under the right integral. Finally remove the trims. By [AP-007.23c](the-entire-prime-loss-of-a-basis-of-cuts.md#1-statement) the one-end losses equal the strict indices. At \(7\) the price adds one unit per high-left-four rank, with total \(a_H\); at \(2\) it adds two units per low tied rank, \(a_2a_V\). This proves (2).

## 4. The endpoint windows force the needed count bounds

No separate frequency assumptions are needed for the following leading-order estimates. At \(7\) set \(D=X+d1_{\mathcal H}\), \(A=\alpha_R^\theta\), \(G=\mathcal H\); at \(2\) set \(D=Y+d1_\ell\), \(A=\alpha_L^\theta\), \(G=\{\ell\}\). In either case
\[
 \frac{J(Z+sD)}m=\mu+s(A+d\rho_G^\theta)+O(s^2)
 \quad(s\downarrow0),\qquad \mu=J(Z)/m.                               \tag{3}
\]
The displayed linear term is independent of \(\theta\).

For the first direction, \(Z+sD=(1+s)X+Y+sd1_{\mathcal H}\). Both high companions receive the same fourth-label increase, so their lag to the low companions is at most \((1+s)d\), exactly the minimum adjusted high-to-low right gain. For sufficiently small \(s\) the fourth left score remains below left score 1 in the same frame; hence the nested rational column change remains valid. The old strict right domains with the full left flags suffice by the AP-007.25m transport test. Within a high left flag the shifted fourth label outside its old section can enter only within a score interval of length \(sd\) above the old center, on a band of rank \(O(s)\). Below that interval the old section already fills; above it all admitting inputs lie in the old section. Thus the volume exceeds that of the affine section by \(O(s^2)\).

For the second direction divide by \(1+s\) and write the score as \(wX+Y+\beta1_\ell\), \(w=1/(1+s)\), \(\beta=d(1-w)\). Let \(\widetilde F(t)\) use the old strict right domains with full left companions. Its excess over the affine section is \(O(\beta^2)\) by the same fourth-label strip calculation. The high-to-\(2+\) delivery from \(P_1\) is safe and the one on \(H_{12}\) ties: the adjusted left lag is at most \(d-\beta=wd\). Transfers to \(3+\) and through \(R_3\) keep a fixed spare margin for \(w\) near one. The only possible excesses are the \(H_{23}\) high delivery into \(2-\) on \(0\le -S_1-t_2<\beta/(2w)\), and the boosted \(2+\) delivery into another low group on \(-\beta/w<X_{2+}<0\). Their original source bands have total rank \(O(\beta)\), and the score penetration is at most \(\beta\). Their images are in a fixed subspace \(K\) of rank \(O(\beta)\), so the full flag lies inside \((\widetilde F(t)+K)\cap\widetilde F(t-\beta)\). Modularity and integration bound its excess over \(\widetilde F\) by \(\beta r(K)\). This proves (3).

Fix \(\chi>0\). In an original word admitted to the two endpoint cuts with more than \(N(\rho_G^\theta+\chi)\) occurrences of \(G\), the tilted score sum is at least
\[
 N\bigl(\mu+s(A+d\rho_G^\theta)+sd\chi-(2+s)\eta_N\bigr).
\]
Choose fixed small \(s>0\) using (3). Eventually this threshold is above the tilted output mean by \(cN\) with \(c>0\). The actual primitive input inclusion holds in the score frame of each word. By the disjoint output convolution of AP-007.24b and the variance bound, the exceptional output rank is \(O(M/N)\), and its length at depth \(n_N\) is \(o(NM)\). This is one output tail, not a sum of probability bounds over the original columns.

## 5. Lower bounds on the full raw images

For the good words, let \(K_N=\lceil bN(\rho_G^\theta+\chi)\rceil\), with \(b=1\) at \(7\) and \(b=2\) at \(2\). Multiplying \(p^{K_N}\) times the **whole unpriced good raw image** puts it inside the priced good raw image at the same depth: word by word its respective coefficient was multiplied by \(p^{b\#G}\) and \(b\#G\le K_N\). This is an integral inclusion of the sums of original images, not a comparison of saturated indices. Multiplication costs at most \(K_N M\) in length.

The priced good image is contained in the priced scalar cut at \(N(\mu-2\eta_N)\). Apply the fixed-dilation lower estimate of [AP-007.24b §3](one-cut-formula-for-the-full-mixed-determinant.md#3-a-one-sided-inclusion-at-the-primes) to that container, using the common depth \(n_N\); moving the threshold costs \(O_T(\eta_N)\) after normalization at each fixed \(T\). The near-full rank from §2 absorbs the missing-rank correction of the original windows. Subtract the \(o(NM)\) exceptional length of §4 and let \(\chi\downarrow0\). The lower limit is at least \(\Delta_p(B'_p;Z)-b m\rho_G^\theta\). By (2), \(m\rho^\theta_{\mathcal H}=a_H+\theta\), and \(m\rho^\theta_\ell=a_2a_V-\theta\), these are exactly (1).

## 6. Exact type by padding

The same rates hold with the padding convention of [the critical rectangle comparison](critical-rectangles-and-the-summed-prime-loss.md#exact-type-with-genuine-extra-slots). Use \(k_i=\lceil N(\rho_i^\theta+\eta_N)\rceil\), \(L=\sum_i k_i-N=o(N)\). Keep words of length \(N+L\) with these exact counts; the coefficient is that of the first \(N\) slots. In each of the two original endpoint sums the cutoff is \(N(\alpha_j^\theta-\eta_N)-KL\), for a sufficiently large fixed \(K\). The last \(L\) slots are genuine original marked inputs, not replacements of the prefix witnesses.

Indeed each frequency-tested prefix extends to these counts. There is a common primitive tail event on which all possible tail sums in both endpoints exceed \(-KL\), of rank at least \(1-e^{-cL}\) by the Gaussian bound and the finite union over tail words. The padded image contains the raw typed prefix image times this tail event. Conversely, outside the union of tail upper events \(>KL\), both padded conditions imply the untyped prefix conditions with tolerance \(\eta_N+2KL/N\). Sum the exceptional rank only over tails, as in the cited proof, obtaining a length error \(O(n_N M e^{-cL})\) after enlarging \(K\) if necessary. The two prefix rates are the same by (1). The depth, missing-rank correction and normalization \(N6^{N-1}\) are unchanged.

The conclusion describes this specific supporting segment and the primes \(2\) and \(7\); no equality at \(3\), arbitrary simultaneous pricing, or uniform all-prime sum of finite-depth errors is asserted.

**Source pins.** The marked right/left chart, the exact tied exchange, and the \(252\) and \(144\) certificates are in [AP-007.25m §6 at 9a49fbe1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9a49fbe1306dc467634756a87520ac0a5f75d3d8/research/foundations-rebuild/sharp-score-transport-in-a-three-pair-cycle.md#6-at-the-boundary-the-geometric-section-can-overstate-the-prime-loss). AP-007.5c, 23c, 23e, 24b and 24c were checked on the same revision. The padding comparison is pinned at [4a81b0ea](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4a81b0eaf8098092ab1ed4fd312935cfca68cd1b/research/foundations-rebuild/critical-rectangles-and-the-summed-prime-loss.md#exact-type-with-genuine-extra-slots). The two prices in (2) are part of this proof: scaling only one of the high fourth labels would not give the first count-tilt argument in its stated form.

