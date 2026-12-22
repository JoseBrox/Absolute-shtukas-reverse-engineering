# The third prime on the critical rectangular face

At the critical three-pair chart, the actual rectangular loss at \(3\) is constant along the supporting segment on which the losses at \(2\) and \(7\) trade off. The strict right section has nonunit determinant \(3\) in two sectors, so the proof does not apply its rational inverse to the raw \(3\)-adic images. Instead it separates the two actual sectors by an integral shear and compares charges in their primitive graded quotients.

## 1. Statement

Use the [critical arithmetic variant](sharp-score-transport-in-a-three-pair-cycle.md#6-at-the-boundary-the-geometric-section-can-overstate-the-prime-loss) and retain the notation of [the exact two-prime tradeoff](exact-two-prime-tradeoff-on-original-rectangles.md). Thus \(0<t_1<t_2<t_3\), \(d=t_2-t_1\), the plus right columns are
\[
 b_1^+=(1,2,0)^t,\qquad b_2^+=(1,1,1)^t,\qquad b_3^+=(1,0,3)^t,
\]
and the minus columns are \(b_j^-=e_j\). The right plus scores are \(S_1+t_j\), and the minus scores are \(S_3-t_j\) for \(j=1,2\), and \(S_2-t_3\) for \(j=3\). The low left score list is \((S_1+U,S_2-U,S_3-V,S_1+V)\); on both high left companions of the first right pair, add \((d/2,d/2,0,d)\). Require \(U>V+d/2\) and \(V>0\). There are \(m=6\) coefficient rows. Originally \(q_{2+}=7\), all other \(q_r=2\), in the left array \(C(q_r)=(e_1,e_2,e_1+e_2,e_1+q_re_2)\).

Write \(a_j=\Phi(t_j/\sigma_R)\), \(a_V=\Phi(V/\sigma_L)\), \(a_H=\Phi((V+d/2)/\sigma_L)\), \(C=(a_2-a_1)a_V\), and use the original recentered windows for any \(0\le\theta\le C\). In detail their centers are
\[
 \alpha_R^\theta=\alpha_R^0-d\theta/6,\qquad
 \alpha_L^\theta=\alpha_L^0+d\theta/6,
\]
and, when individual frequencies are imposed, the profile is
\(\rho^\theta=\rho^0+\theta(e_h-e_\ell)/6\), where \(h=(1+,4)\), \(\ell=(2+,4)\). The original actual endpoint inequalities have tolerance \(N\eta_N\) with \(\eta_N\to0\), \(\eta_N\ge2N^{-1/8}\); use common depth \(n_N=\lceil N^{5/4}\rceil\).

The rank-correct raw \(3\)-defect of these whole windows satisfies
\[
                  \lim_N\frac{e_{3,n_N}}{N6^{N-1}}=2(a_3-a_1).            \tag{1}
\]
Together with the two-prime tradeoff this gives the fixed-prime limits for every prime:
\[
 \boxed{\begin{aligned}
 D_2(\theta)&=a_H+(2-a_2)a_V+2\theta,&
 D_3(\theta)&=2(a_3-a_1),\\
 D_7(\theta)&=a_2a_V-\theta,&
 D_p(\theta)&=0\quad(p\ne2,3,7).
 \end{aligned}}                                             \tag{2}
\]
These statements hold with or without the individual frequency tests, and with the genuine exact-type padding of the two-prime theorem. The limiting rates have finite support. No uniform assertion about summing finite-depth errors over moving primes is needed or made.

## 2. The integral separation of the two right sectors

Write \(P_j=\{S_1\ge-t_j\}\), \(R_j=\{S_3\ge t_j\}\) for all three \(j\), \(Q_3=\{S_2\ge t_3\}\), \(H_{12}=P_2\cap R_1\) and \(H_{23}=P_3\cap R_2\). The original pair laws give the primitive splittings \(M=P_3\oplus Q_3=P_3\oplus R_3\), and \(R_1=H_{12}\oplus H_{23}\oplus R_3\), \(R_2=H_{23}\oplus R_3\). In \(P_3\oplus Q_3\) the original \(R_3\) is the graph \(q\mapsto q+\varphi(q)\), with \(\varphi:Q_3\to P_3\) given by the actual integral complementary projections. All these maps respect the primitive towers at every depth.

In right coefficient coordinates, on \(M^3=(P_3\oplus Q_3)^3\), subtract \(\varphi\) of the \(Q_3\)-coordinate from the \(P_3\)-coordinate on axes \(e_1,e_2\), and leave the third axis alone. This is an integral shear, with the opposite shear as inverse. It puts the strict minus-1 and minus-2 copies on \(R_3\) into literal \(Q_3\)-coordinates. Minus 3 was already on \(Q_3\), and all strict plus inputs are in \(P_3\) and unchanged. In the actual sectors \(P_1,H_{12},H_{23},Q_3\) the strict coordinate matrices then have respective determinants \(-1,3,3,1\).

The right flag on the strictly positive selected domains splits across these sectors: the relevant \(S_1/S_3\) score cuts commute with those decompositions, and the third strict minus input has no image in \(P_3\). Thus after the integral shear the primitive projection to the two middle sectors is the direct sum prediction of the nominal strict flags there. No division by \(3\) is used for this projection.

Trim each middle sector to where its active receiving right scores are at least \(\varepsilon>0\). On \(H_{12}\) it suffices to trim \(X_{1-}\) and \(X_{2+}\); on \(H_{23}\) trim \(X_{2-}\) and \(X_{3+}\). The other active score is automatically at least \(\varepsilon\) on each resulting band. Denote the two primitive trimmed bands by \(H_{12}^\varepsilon,H_{23}^\varepsilon\). These trims are made in the original \(S_1/S_3\) frame.

## 3. Every non-tied extra contribution goes into an earlier primitive grade

Use the total score \(Z=X+Y\) at the critical parameter. Its generic flag \(F(t)\) is the nominal strict flag, by the zero-bump transport in AP-007.25m. On a trimmed middle sector a negative-right source in the low class has a right gain at least \(\varepsilon\), and its left comparison lag to any receiver is nonpositive. This is true also for contributions caused by the graph shear. Explicitly, on its negative domain \(Q_3\) the \(3+\) column may leave \(-e_1\varphi(q)\) in \(P_3\); on the \(R_3\) portion of the \(2+\) negative domain the residue is \(e_3\varphi(q)\). These residues are integral in the projected image. Their generic left comparisons use the same low flags, or the larger high flags, so no integral inverse of a middle-sector matrix is required.

The high \(1-\) source on its negative right domain lies in \(P_1\) and has no projected contribution to either middle sector. The high \(1+\) source on \(R_3\) also has none: its coefficient \(e_1+2e_2\) loses its entire graph residue under the shear. On \(H_{23}\) this same column uses the active minus directions \(e_1,e_2\); the only low delivery has right advantage \(d+2X_{2-}\ge d+2\varepsilon\). This exceeds the maximum left lag \(d\). On \(H_{12}\) the expansion
\[
 b_1^+=-\tfrac13e_1+2b_2^+-\tfrac23 b_3^+
\]
gives right gain \(d\) at \(2+\), and a strictly larger gain at \(3+\) than the maximum left lag, since \(t_3-t_1>d\). The delivery into the high \(1-\) has right gain at least \(2\varepsilon\) and no left lag. On the delivery into \(2+\), left labels other than 4 lag by at most \(d/2\). Positive-right source contributions stay in their own receiving group; in the projected calculation take the full left companion there.

Thus the only genuine tie is \(h=(1+,4)\) into \(\ell=(2+,4)\) on \(H_{12}^\varepsilon\). For the same original left \(S_1\) input put \(x=(1,0)^t\), \(y=(1,2)^t\), \(z=(1,7)^t\). The difference
\[
 b_1^+\otimes y-\tfrac47 b_2^+\otimes z
\]
is integral at \(3\). In the generic right expansion its \(2+\) component is a multiple of \(x\), whose receiving left score is strictly larger by \(U-V\). Its other two components lie in the \(1-\) and \(3+\) parts with the strict positive margins just checked. This difference is therefore in the **preceding primitive** grade when the threshold mesh is sufficiently fine. The \(\ell\)-column in the subtraction is an actual input at the same score, and \(4/7\) is a \(3\)-adic unit. One may clear the denominator \(7\) at every depth; the separate coefficients \(1/3\) in the *generic* expansion are never applied to a raw image. This is the essential difference from projecting by the nonunit right inverse.

The inclusions just stated use actual source rectangles in each label's own frame. For a finite score list they may first be checked on same-frame finite grids, leaving a fixed part of the positive margin, and then passed to ranks and primitive reductions. The tied subtraction itself uses the exact equality of the two scores on the original \(H_{12}\) and left \(S_1\) band, so it requires no approximation at equality.

## 4. Conditional charges and the scalar lower bound

Use the whole-flag charge of [AP-007.23e](the-prime-loss-of-a-whole-flag.md#1-statement) on a common decreasing level list. The integral shear and trimmed projection send the primitive flag onto the sum of the two pure middle-sector flags; the same holds for the preceding primitive levels. Section 3 puts projected extras either in the preceding primitive level or in the own raw cuts at the same level. Thus, for all but the first grade, the whole charged quotient surjects onto the two nominal charged quotients on the trimmed sectors.

For fixed right score in one such sector the nominal integral source is the direct sum of the full left flags at the corresponding translated thresholds. At \(3\) all left \(q_r\) are units. Their strict left maps are primitive isomorphisms; at a level at or above the left center the restricted source is an actual primitive direct subsum, and below the center the strict section already fills. Hence each left flag is raw and primitive at every threshold. The physical right score bands in each sector are all in the same \(S_1/S_3\) frame. At fixed depth the conditional left lengths can therefore be computed on actual primitive right subdivisions by [AP-007.5c](primitive-products-at-every-depth.md#1-statement), and refined using continuity of the ranks of strips. This does not identify the three incompatible right scores with a simultaneous scalar law outside that sector.

In either middle sector the nominal coefficient matrix on the three right rows has determinant of valuation one, hence on the two left coefficient rows its index is two per unit of right rank. For nested primitive conditional source cuts \(E_j\), the fixed matrix \(B_{\rm mid}\) is generically injective, so
\[
 B_{\rm mid}\Lambda E_j\cap \Lambda(B_{\rm mid} E_{j-1})
       = B_{\rm mid}\Lambda E_{j-1}.
\]
This is an identity of exact lattices, not an asserted commutation of an intersection with reduction. It makes the conditional ordered charges telescope to the strict index as the list expands. The first grade may be discarded: the same matrix contains \(3\) times the full target, and on every restricted generic output this annihilator still bounds the quotient by inverse uniqueness. The top-grade charge is consequently bounded by the top-cut rank, and tends to zero as the top level tends to infinity. The bottom tail similarly tends to zero. Refining common lists with expanding ends gives the integral left charge under AP-007.23e; generic band ranks and bounds hold at the chosen fixed depth before the refinements.

It follows that
\(\Delta_3(B;Z)\ge 2[r(H_{12}^\varepsilon)+r(H_{23}^\varepsilon)]\).
As \(\varepsilon\downarrow0\) the right-hand side tends to \(2(a_3-a_1)\). The opposite inequality comes from the unmodified strict section by the [one-cut formula](one-cut-formula-for-the-full-mixed-determinant.md#1-statement) and section concentration. Thus
\[
                  \Delta_3(B;Z)=2(a_3-a_1).                            \tag{3}
\]

## 5. From the scalar bound to every recentered rectangle

In the recentered windows the two center sums still equal the scalar support mean \(\mu=J(Z)/6\), since their displacement is opposite at the two ends. Their raw images are contained in the actual scalar cut at \(N(\mu-2\eta_N)\), on each same marked column and at the same depth. The actual fractionally exchanged section from the two-prime theorem gives geometric rank \(6^N(1-O(N^{-1/2}))\) even after the optional frequencies. The fixed-dilation bound of [AP-007.24b §3](one-cut-formula-for-the-full-mixed-determinant.md#3-a-one-sided-inclusion-at-the-primes) at the relaxed scalar threshold therefore supplies the lower rate (3) after the missing-rank correction \(o(N6^N)\). At fixed dilation the threshold change costs only \(O_T(\eta_N)\) after normalization.

For the other direction, the exact exchanged primitive cell replaces determinant \(252\) by \(144\). Both have \(3\)-valuation two. Thus the same fractionally exchanged section gives the matching upper rate by conditioning on the actual endpoint windows and optional count tests. The section is a unit at every fixed prime other than \(2,3,7\), and the same shrinking-length bound proves zero rate there. The exact-type padding follows from the same typed-prefix lower containment and relaxed untyped-prefix upper containment as in the two-prime theorem.

**Pins.** The original chart and arithmetic exchange are in [AP-007.25m §6, commit 9a49fbe1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9a49fbe1306dc467634756a87520ac0a5f75d3d8/research/foundations-rebuild/sharp-score-transport-in-a-three-pair-cycle.md#6-at-the-boundary-the-geometric-section-can-overstate-the-prime-loss). The recentered windows, supporting profiles and padding are in [the two-prime theorem, commit 42e76a65](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/42e76a651987ca28275f166c11bc2d2eebcf84fe/research/foundations-rebuild/exact-two-prime-tradeoff-on-original-rectangles.md). AP-007.5c, 23e, 24b and 24c were checked against this revision.

## Appendix. Arbitrary nonzero integral left parameters on the same critical chart

The same critical chart admits any nonzero integers \(q_r\) in its six left companions, with the scores and sections kept unchanged. This variation makes clear why the third-prime argument does not depend on accidentally having a unit left array. This appendix concerns the limits at each fixed prime, and the uncapped one-slot indices used to obtain them. It does not assert an arbitrary capped Smith formula.

Write \(d_{j,+}=a_j,\ d_{j,-}=1-a_j\), \(A_r=a_H\) for the first right pair and \(A_r=a_V\) for the other two. Then
\[
 \delta_p^0=2(a_3-a_1)v_p(3)+\sum_r d_r A_r\,v_p(q_r),\qquad
 \kappa_p=v_p(2q_{1+}/q_{2+}).
\]
Here \(\delta_p^0\) is the original strict index by the two successive section maps. The exact rate at the same recentered windows is
\[
                         D_p(\theta)=\delta_p^0+\theta\kappa_p           \tag{4}
\]
for every fixed prime, with or without the actual frequencies, and with the same padding.

The selected-section upper bound is unchanged. On the exchanged primitive cell the two exact scalar determinants are \(9q_{1-}q_{2+}q_{3+}\) and \(18q_{1-}q_{1+}q_{3+}\): in the generic nominal right basis the \(2+\) coefficient of \(b_1^+\) is \(2\). The other source terms belong to their actual selected left \(1,4\) domains on that rectangle; the high fourth cut contains \(P'_L\), and the other low fourth cut is exactly \(P'_L\). Equivalently, relative to the nominal primitive domain the replacement is a triangular rational change whose only new diagonal factor on this rank-\(\theta\) rectangle is \(2q_{1+}/q_{2+}\). The uncapped index therefore changes by \(\theta\kappa_p\); no equality of finite-depth intersections is used. The section-conditioned actual upper bound in §5 of the two-prime proof applies.

For a matching lower bound, fix \(p\). If \(\kappa_p\ge0\), price only \(\ell=(2+,4)\) by multiplying its integral column by \(p^{\kappa_p}\). If \(\kappa_p<0\), price both high fourth columns \(\mathcal H=\{(1+,4),(1-,4)\}\) by \(p^{-\kappa_p}\). Write \(b_h,b_\ell\) for the nonnegative exponents actually assigned to the tied source and receiver, and keep \(Z=X+Y\). The priced nominal strict index adds the chosen price times the nominal rank of its label set. We first show that the priced scalar loss equals this priced nominal index, for arbitrary \(p\), without an integral right inverse.

Use \(F(t)\) for the generic nominal strict flag, which is also the full generic flag. This flag is independent of the nonzero \(q_r\): the rational change of a left fourth column is a combination of the receiving fourth and first columns on the same \(S_1\) cut, and the latter score is higher. For \(\varepsilon>0\) small, declare the following bands bad: all sources with \(-\varepsilon<X_r<0\); high \(1+\) on \(H_{23}\) within \(X_{2-}<\varepsilon\) of the boundary; a left score in \([c_r-\varepsilon,c_r)\) just below its own strict center; and the tied \(h\) left score for which the prospective receiving left score \(Y_\ell=Y_h-d\) lies in \([-\varepsilon,0)\). Make each band primitive in the source's own frame and take the other endpoint full. Let \(K\) be the sum of their generic coefficient images. The finite list of Gaussian bands gives \(r(K)=O(\varepsilon)\), independently of the threshold list.

Outside these bands the following check is pointwise in the scalar inequalities of each source frame, or on its primitive rectangle grids. A positive-right source is in the nominal selected domains, or fills through its own left center at gain at least \(\varepsilon\). A negative-right source in a direction of nonpositive lag gains at least \(\varepsilon\) using any receiving positive right direction. For a high negative source into a low receiver, the \(1-\) delivery on \(P_1\) gains \(d+2(S_1+t_1)\) into \(2+\), and at least \(t_3-t_1\) into \(3+\). The \(1+\) delivery on \(H_{12}\) gains \(d\) into \(2+\) and \(t_3-t_1\) into \(3+\); on \(H_{23}\) it gains \(d+2X_{2-}\) into \(2-\). On \(R_3\) the source depth is at least \(t_3-t_1\) and its two minus directions use that same \(R_3\). Other left labels than 4 lag by at most \(d/2\). These cases give a positive margin away from the listed bad strips except the exact tied fourth label on \(H_{12}\). If its receiving left score is at most \(-\varepsilon\), its low left section already fills at zero, gaining at least \(\varepsilon\). If that score is nonnegative, the actual receiving fourth column is in the nominal section at the same score, and the priced receiving coefficient ratio is the unit
\[
                         u=\frac{2 p^{b_h}q_{1+}}{p^{b_\ell}q_{2+}}
                                \in\mathbb Z_p^\times .
\]
On that same left input the difference between the \(2+\) projected vectors is
\[
 2p^{b_h}(1,q_{1+})-u\,p^{b_\ell}(1,q_{2+})
                          =(2p^{b_h}-u p^{b_\ell})e_1 .
\]
The right band is the original \(H_{12}\) for both witnesses, and the receiving left \(e_1\) score is earlier by \(U-V\). The two other generic receiving components, \(1-\) and \(3+\), also have the strictly positive margins above. The difference of the **whole** two priced integral vectors is integral at \(p\) and lies in the preceding primitive grade. This does not claim that its generic components are separately integral. If desired multiply first by the unit part of the denominator of \(u\) and then invert that unit at the prime. The comparison is independent of the values of other \(q_r\).

Here are the exact grade bookkeeping details. Let \(L_j=\Lambda_p F(t_j)\) and let \(J_j\) be the nominal selected raw image there. The whole fixed nominal strict map contains \(p^H\) times the ambient for a finite \(H\); for instance the right-section annihilator and the largest priced left annihilator exponents add to such an \(H\). On each level one has \(p^H L_j\subset J_j\) by generic uniqueness of the inverse and the primitive source domains. Likewise \(J_j\cap L_{j-1}=J_{j-1}\) as a statement before reduction. Take a sufficiently fine common level list. Except at its first grade, the good raw contributions lie in \(J_j+L_{j-1}\), by the margins and tied subtraction. The bad raw contributions lie in \(\Lambda_p(K\cap F(t_j))\) by the primitive image inclusion, since their actual generic images lie in this intersection. This step does not reduce an intersection of two finite-level images. In the quotient already containing \(L_{j-1}\) and \(J_j\), their added length is bounded by
\[
           H\bigl[r(K\cap F(t_j))-r(K\cap F(t_{j-1}))\bigr].
\]
Indeed this quotient is killed by \(p^H\), and the displayed rank difference is the rank of the primitive bad quotient after discarding its preceding primitive part. Summing costs at most \(H r(K)\). The nominal grades telescope by the exact pre-reduction intersection equality. The uppermost charge is bounded by \(H r(F(t_1))\), and the loss below the bottom level is bounded by \(H[m-r(F(t_{\rm last}))]\). Let the lists expand and then \(\varepsilon\) decrease to zero. AP-007.23e gives a lower bound equal to the priced nominal index. The priced nominal section and AP-007.24b give the opposite bound.

To finish, the two count tilts of the two-prime theorem depend only on the generic flags and the scores, so remain valid for these \(q_r\). When the priced group is \(\{\ell\}\), use \(Y+d1_\ell\); when it is \(\mathcal H\), use \(X+d1_{\mathcal H}\). Thus words exceeding the chosen \(\rho^\theta\) group frequency by any fixed \(\chi>0\) lie in one tilted output tail of negligible raw length. On the others multiply the entire unpriced good raw image by \(p^{\lceil |\kappa_p|N(\rho_G^\theta+\chi)\rceil}\) to put it into the priced raw image. This is the literal word-by-word integral inclusion, with exponent given by the original label count. The priced scalar lower bound and the rank correction transfer as in the two-prime theorem. Subtract the price times the recentered group rank, and send \(\chi\downarrow0\). The nominal ranks of the two priced groups are \(a_2a_V\) and \(a_H\); their recentered ranks are respectively \(a_2a_V-\theta\) and \(a_H+\theta\). In both cases the remaining rate is (4). The case \(\kappa_p=0\) needs no price or count tilt. The same padding argument applies because the typed and untyped rates agree. The limiting rates have finite support, without a uniform bound on sums of finite-depth errors.

