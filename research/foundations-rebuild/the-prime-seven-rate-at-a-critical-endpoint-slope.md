# The \(7\)-adic phase of the summed cut near the critical slope

Keep the marked three-pair example and the boundary arithmetic variant of [the preceding three-pair calculation](sharp-score-transport-in-a-three-pair-cycle.md#6-at-the-boundary-the-geometric-section-can-overstate-the-prime-loss). Thus \(0<t_1<t_2<t_3\), \(d=t_2-t_1\), the minus right columns are \(e_1,e_2,e_3\), and the plus right columns are
\[
 b_1=(1,2,0)^t,\qquad b_2=(1,1,1)^t,\qquad b_3=(1,0,3)^t .
\]
On each right pair the plus score is \(S_1+t_j\); the minus score is \(S_3-t_j\) for \(j=1,2\), and \(S_2-t_3\) for \(j=3\). On the left the low score list is \((S_1+U,S_2-U,S_3-V,S_1+V)\). The companions of both labels in pair \(1\) have the high additions \((d/2,d/2,0,d)\) and left center \(d/2\). Take \(U>V+d/2\) and \(V>0\). Only receiver \(2+\) has \(q=7\) in its left matrix \(C(q)=(e_1,e_2,e_1+e_2,e_1+qe_2)\); all other companions have \(q=2\). Let \(P'_L=\{S_1\ge -V\}\) on the left and \(a_V=r(P'_L)\).

Write the summed score as \(wX+Y\), normalizing the left scale to one. The rate \(\Delta_7(w)\) is for the original **summed** cutoff in [AP-007.24b](one-cut-formula-for-the-full-mixed-determinant.md#1-statement). Put
\[
 w_0=\max\{1/2,\ d/(t_3-t_1)\},\qquad
 b(w)=\frac{d(1-w)}{2w}.
\]
In the fixed interval \(w_0<w<1\) one has
\[
 \Delta_7(w)=a_V\,r\{S_1+t_1\ge b(w)\}.
 \tag{1}
\]
At \(w=1\) this equals \(a_Vr(P_1)\), and on the right of \(1\) the strict comparison gives \(a_Vr(P_2)\), where \(P_j=\{S_1\ge-t_j\}\). The jump is \(a_Vr(H_{12})\), \(H_{12}=P_2\cap R_1\), \(R_j=\{S_3\ge t_j\}\). The bound \(w_0\) is a **sufficient** neighborhood condition for the following list of repairs to be exhaustive; it is not asserted to be the next actual breakpoint. Within that neighborhood, the positive-advantage intervals below are determined by exact score comparisons, not by \(w_0\) as a necessity claim.

### Which source is selected, and on which actual region

Use the primitive right sectors \(P_1,H_{12},H_{23},Q_3\) from the three-pair calculation. Their active bases have determinants \(-1,3,3,1\), so the strict right change of coordinates and its inverse are integral at \(7\). The high negative source \(1+\) has three pieces:
* On \(H_{12}\), the actual expansion is \(b_1=-e_1/3+2b_2-2b_3/3\). In receiver \(2+\) the right advantage is exactly \(d\), so the high left column \(4\) gains \(\delta_0=d(1-w)\) in summed score.
* On \(H_{23}\) and \(R_3\), the actual expansion is \(b_1=e_1+2e_2\). Its low receiver is \(2-\). On \(H_{23}\), writing \(z=X_{2-}\in[0,t_3-t_2]\), the right advantage is \(d+2z\), so the summed advantage of high left column \(4\) is \(\delta_0-2wz\). On \(R_3\) this advantage is nonpositive under the stipulated bound on \(w\).
* The high negative source \(1-\) lies in \(P_1\); there \(e_1=-3b_1+6b_2-2b_3\). Its receiver \(2+\) has right advantage \(d+2z\), now with \(z=X_{1+}=S_1+t_1\ge0\), so again the gain is \(\delta_0-2wz\).

There is no other enlargement of the generic flag in this interval. Low-to-high transfers require no positive left delay. Transfers within either profile do not require a delay either. The other high left columns have advantage at most \(d/2\), less than \(wd\). Transfers to \(3+\) have right advantage at least \(t_3-t_1\), whose weighted value is greater than \(d\). In particular all comparisons here are on the actual right bands or on a stated bound, not on a simultaneous scalar representation of all right frame names. The second and third cases above repair exactly the positive-advantage bands \(0\le z<b(w)\); their endpoints have rank zero.

Here is the actual primitive selection in any of these three repair regions, with positive gain \(\delta\). In the receiver's left array, \(P'_L\) is the old label-\(4\) cut, and \(H_L\) is the actual intermediate left band \(S_1\in[-U,-V)\), using the \(S_1,S_3\) frame. Remove the receiver's left label \(4\) on \(P'_L\) and select the incoming high source left label \(4\) on that same rectangle. Also remove the receiver's label \(3\) on
\[
 B_\delta=\{-V-\delta/2<S_1<-V\}\ \subset H_L
\]
and select the same incoming source there. Leave the receiver's left label \(1\) in place. These are selections of the original labels: when \(\delta\) is affine in a right score, use the actual right/left half-plane cut, obtained by rectangle grids on the disjoint supports. The high source domains so added are disjoint from their own right-positive domains. The \(1+\) additions on \(H_{12}\) and \(H_{23}\) are on different literal right bands.

To see why these selections realize exactly the geometric output flag, on \(P'_L\) the incoming left label \(4\) has score \(S_1+V+\delta\), higher than the receiver's \(S_1+V\). In the left \(H_L\) coordinates its vector is \(e_1+2e_2=-e_1+2(e_1+e_2)\). The label \(1\) component can be subtracted at the same score, since \(U-V>\delta\). In the label \(3\) direction the incoming score beats \(-S_1-V\) precisely on \(B_\delta\). Elsewhere keep the old direction. The other target-left pieces are unchanged. More explicitly, above the old left center, the only possible addition outside \(P'_L\) is in this same \(S_1,S_3\) band, and the two candidate level cuts in the label \(3\) direction are nested scalar cuts there. Below the center the selected map already spans the whole receiver. Thus this comparison is at the same grade, not only a comparison of total means.

The incoming column can be made pure in its designated right receiver using actual strict witnesses in its other projected coordinates. Its other high receiver has the same \(q=2\) and enough score, and the selected tiny left strip lies inside that receiver's high label-\(4\) cut. Its other low \(3+\) component has \(q=2\), with a right advantage of at least \(t_3-t_1\). On \(P'_L\) use that receiver's actual label \(4\); on the added left \(H_L\) strip use its actual labels \(1,3\) with the identity \(e_1+2e_2=-e_1+2(e_1+e_2)\). Both scores suffice by the strict bound \(w(t_3-t_1)>d\) and \(U>V\). For the \(H_{23}\) transfer only the other high coordinate needs removal. These witnesses are in unchanged receiving subspaces. This proves that the replaced source columns encode genuine independent directions on all selected regions, and that discarded offers do not enlarge the flag beyond those directions.

Thus there is an exact formula for the real gain as well. If \(\mu\) is the one-score Gaussian law on the left, put
\[
 A(\delta)=a_V\delta+
       \int_{-V-\delta/2}^{-V}(2(s+V)+\delta)\,d\mu(s).
\]
The gain over the nominal strict section is
\[
 r(H_{12}) A(\delta_0)
 +\int_{P_1,\ 0\le z<b(w)}A(\delta_0-2wz)\,d\mu_R
 +\int_{H_{23},\ 0\le z<b(w)}A(\delta_0-2wz)\,d\mu_R ,
 \tag{2}
\]
where the second variable is \(z=X_{1+}\), the third is \(z=X_{2-}\), and \(\mu_R\) is the corresponding primitive right score measure, with the indicated band restrictions. The two latter contributions are \(O((1-w)^2)\). In particular the left first-order change in the real volume is from the whole \(H_{12}\) tie, not from either thin edge band. Formula (2) follows by integrating the exact same-grade selection just described; it does not presume independent derivatives in all column shifts.

### Upper bound from the selected raw section

In the designated receiver the moved direction is a \(7\)-unit times \(e_1+2e_2\). The right coefficients of these three moves are, respectively, \(2,6,2\), all units at \(7\); the corrections just described are integral at \(7\) on the actual primitive sources. On \(P'_L\) the retained \(e_1\) and moved direction give a \(7\)-unimodular pair. On \(B_\delta\) the selected pair \(1,4\) is also \(7\)-unimodular; it replaces the previous unimodular pair \(1,3\). Thus the modified strict section has no \(7\)-loss on the three repaired regions. Every other receiver was \(7\)-unimodular already. The only remaining index is the old label-\(4\) loss on \(P'_L\) in receiver \(2+\) over
\[
 J_0=\{S_1+t_1\ge b(w)\}\subset P_1 .
\]
The raw uncapped index is \(r(J_0)a_V\). This exact cell calculation is also valid at each positive depth, with the sole remaining elementary exponent equal to one, measured on the indicated primitive part.

In disjoint powers the selected score distribution is the true summed output distribution by the same-grade decomposition. Each selected domain is an actual cut or a rank-completed same-label grid sum of such cuts, and the one-slot score mixture has finite variance. Intersect the actual products of selected domains with the true summed cut at \(N\mu_w-N^{3/4}\), where \(\mu_w\) is the output mean divided by six. The omitted rank is \(O(MN^{-1/2})\), \(M=6^N\), by the conditional score laws and independence of the slots. At \(n_N=\lceil N^{5/4}\rceil\) it costs \(O(n_NMN^{-1/2})\) in raw length. The tensor-map index is \(N6^{N-1}r(J_0)a_V\); its cap is inactive since the one-slot exponent is at most one. After the normalization of AP-007.24b the error in this upper estimate is \(O(N^{-1/4})\). Hence \(\Delta_7(w)\le r(J_0)a_V\).

### Reverse bound from the survivor's actual graded images

Fix \(\eta>0\) and take the primitive band \(J_\eta=\{S_1+t_1\ge b(w)+\eta\}\subset P_1\) in receiver \(2+\). Project to it by the integral right inverse at \(7\) and the original same-frame band projection. Any incoming negative-right term other than the own label now has a **uniform positive** compensated score margin \(\sigma>0\) on every nonzero projection to \(J_\eta\). For low incoming terms there is no left delay and the receiving right score is bounded below by \(d+b(w)+\eta\). The only high negative source that can project here is \(1-\): source \(1+\) on \(H_{12},H_{23},R_3\) projects into those bands, not into \(P_1\). For \(1-\) the margin is at least \(2w\eta\), from \(w(d+2z)-d\). Thus the generic flag on \(J_\eta\) is precisely the own left array \(C(7)\), scored with its original right shift.

Apply the finite grades of [AP-007.23e](the-prime-loss-of-a-whole-flag.md#1-statement), using a decreasing list of levels \(t_j\) with consecutive gap less than \(\sigma\). For each \(j\ge2\), after projection every raw incoming off-right term at \(t_j\) belongs to the **primitive preceding** own grade on \(J_\eta\), since its generic inclusion lands at level \(t_j+\sigma\) and the projecting maps are integral at \(7\). The own terms project to the literal raw own cut. The full ambient primitive grade at \(t_j\) projects onto the own primitive grade: the pure receiver subobject is present in the strict section on \(J_\eta\), and its band projection has the indicated integral split. The same applies to the preceding level. Hence the full graded quotient maps onto the own graded quotient for \(j\ge2\).

For completeness, its limiting charge on \(J_\eta\) is
\[
 r(J_\eta)a_V .
\]
To see this conditionally at finite depth, divide the scalar right score on \(J_\eta\) into literal bands. On each primitive band, lower and upper scalar offsets give the corresponding translated left cuts. Passing to fine bands gives the integral of the left finite-grade lengths at thresholds \(t_j-wX_{2+}\), with the same translated preceding thresholds. The strip errors tend to zero at fixed depth \(n\), since a bounded threshold displacement changes a Gaussian cut by a rank tending to zero, hence its raw image or primitive grade by at most \(n\) times that rank. This is the one-frame product/disintegration rule of [AP-007.5c](primitive-products-at-every-depth.md#1-statement) and [AP-007.11e §§3–5](scalar-disintegration-from-residue-ranks.md#3-cutting-an-arbitrary-presentation-by-one-event) on these finite grade grids. Then take the depth limit and refine the global level lists with nested grids dense in \(\mathbb R\) and gap below \(\sigma\). For every right score value, the translated grids are cofinal in the left grade supremum by finite-depth continuity. Monotone convergence and the left strict-section formula [AP-007.23c](the-entire-prime-loss-of-a-basis-of-cuts.md#1-statement) give the displayed charge. The first grade need not be compared; its own charge is at most the rank of the own cut at its top level, tending to zero as that level goes to \(+\infty\). For this estimate, at every left threshold the raw own image contains \(7\) times its primitive image: positive thresholds restrict the strict left section of exponent one, and nonpositive thresholds include that strict raw image. The same inclusion holds on the primitive right bands.

It follows from AP-007.23e and then \(\eta\downarrow0\) that \(\Delta_7(w)\ge r(J_0)a_V\), proving (1). At \(w=1\) the identical survivor argument with \(b=0\) gives the lower bound \(r(P_1)a_V\); the critical exact-score rectangle replacement supplies the matching upper bound. For \(w>1\) the relative transport has positive margin and the original strict section gives the rate \(r(P_2)a_V\).

This prime phase concerns the summed-cut limit. It does not change the [frozen critical rectangular windows](critical-rectangles-and-the-summed-prime-loss.md), whose two original endpoint requirements retain the nominal strict \(7\)-index. Rescaling those requirements separately just rescales their thresholds. No formula is asserted for other primes, for all \(w\), or for arbitrary recentered rectangular windows beyond the hypotheses of AP-007.24c.

