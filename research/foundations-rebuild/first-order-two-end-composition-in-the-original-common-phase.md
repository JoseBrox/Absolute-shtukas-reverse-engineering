# First-order two-end composition in the original common phase

**AP27AK.**

Use one [original cyclic reading](ordinary-clocks-on-a-nonfactorized-prime-aperture.md) with its six-by-24 signed coefficient array \(B\), original \(q=(2,3,7,2,3,7)\), and old right and left scores \(X_r,Y_{r,i}\) in common Gaussian units. The [filtered-conductor test](two-score-tilts-and-the-original-upper-to-central-projection.md) and [original left zero-height formula](canonical-left-conductor-from-one-original-mod-three-projection.md) are the inputs. Work at \(p=3\) in the [canonical common-phase model](../intrinsic-comparison/geometry-from-prime-power-tests.md#7-a-real-depth-convention-from-integer-data) on these original cuts. As \(T_R,T_L\to\infty\), the gains from relaxing just one end add to first order: their ordinary overlap and the extra gain from both-off sources cost only \(O((T_RT_L)^{-1})\). This composition holds in a compact part of the [positive-transfer cone](three-companion-apertures-on-the-cyclic-rectangular-orbit.md#2-score-transfer-and-actual-supporting-profile), with a fixed \(\gamma>0\). For \(1\le T_R/T_L\le2\) the right term has an explicit leading coefficient. The left term is the exact original projection formula. This is a one-slot weighted result, not an identification with [AP24b](one-cut-formula-for-the-full-mixed-determinant.md), a physical lift norm, or a fixed-separated actual-anchor estimate.

## 1. Four ordinary weighted images, and the strict reference

At common phase \(z\in[0,1)\) assign each old original input its integer height
\[
                       \lfloor T_R X_r+T_LY_{r,i}+z\rfloor.
\]
At integer height \(m\) its primitive upper cut is scaled by \(3^{-m}\). In every image take the actual original primitive domains and old score constraints before applying \(B\). Write \(L_{00,z}\) for the weighted image restricting both ends to the original strict sections, \(L_{10,z}\) for full right and old strict left, \(L_{01,z}\) for old strict right and full left, \(L_{11,z}\) for both full. Right strict is \(X_r\ge0\), left strict \(Y_{r,i}\ge c_j\) on original pair j. In particular these are four different generated ordinary lattices before reduction; \(L_{10,z}\) and \(L_{01,z}\) need not have disjoint quotients over \(L_{00,z}\).

Let \(F\) be the original strict coefficient presentation, factoring as \(F_R\circ (\bigoplus_s F_L^s)\) on the strict original right branches \(U_s\), with left original marked pivot sources \(D^s_i\). It is generically an isomorphism, ordinarily injective with full strict raw image, and its conductor is \(3^H\), \(H=2\). The actual terminal graphs and all their earlier spill are within these exact identities. Pull all weighted lattices back through the rational inverse of THIS \(F\); then the reference \(D_z=F^{-1}(L_{00,z})\) is the DIRECT SUM, over actual source labels \(s,i\), of the weighted strict primitive products \(U_s\boxtimes D^s_i\) with the old score sum. This is neither an extra metric nor saturation of an image. Ordinary relative lengths are preserved by the same \(F\) on every pullback. Until formula (6) below lengths are in full six-row physical rank units, not normalized per coefficient row.

At every height the old full generic score flag equals the old strict one, by the original positive-transfer theorem (indeed adding the nonnegative admissible bump leaves that same flag unchanged, and the old strict flag is contained in the old full flag). Therefore the full generic weight at each common phase is that of these actual strict sources. The strict phase index loss is exactly its old unweighted ordinary index \(6\mu\) with \(\mu=5/27\); varying the weights on the strict source is an ordinary comparison through the same full-rank \(F\), whose index shift is fixed. Averaging the geometric height over the common phase gives \(6(T_R\alpha_R+T_L\alpha_L)\) from the OLD score means. No new scores are declared supporting, and this phase formula is not an interchange of product with an independently phased two-score lattice.

## 2. Bumped-filter conductor and the doubly-thin term

An original input primitive piece at old real height at least \(u\) with bump gain at least \(g\) has generic image in the original strict flag of height \(u+g\), where
\[
        g=\gamma T_R(-X_r)_+ + T_L(c_j-Y_{r,i})_+.
\]
The strictly cut source at that height is primitive inside the old strict source. Hence its **exact ordinary** image is the unweighted strict raw image intersected with its primitive generic constraint. Multiplication by \(3^H\) of the original piece therefore has a higher-scored old strict preimage. This uses the conductor inside the higher filtered image, not just into the unweighted lattice. At a held common phase, if \(g\ge H\) this original weighted contribution lies in \(L_{00,z}\), since \(\lfloor u+g+z\rfloor\ge\lfloor u+z\rfloor+H\); in every case it lies in \(3^{-H}L_{00,z}\). These assertions are ordinary first: on finite original score rectangles use the lower weighted levels whose generic bump inclusion holds; refine rectangular meshes at fixed T before removing large scalar tails. Primitive old score restrictions and image contraction justify the limits for these bounded height comparisons. At a discontinuity keep the indicated upper-cut boundary; the original nonconstant marginals have zero rank there. NO phase is selected separately on the two ends.

Consequently the only possible contributors to \(L_{10,z}/L_{00,z}\) are right-off inputs on their actual original right bands with \(0<-X_r<H/(\gamma T_R)\) and left in its old strict section. Likewise the only possible contributors to \(L_{01,z}/L_{00,z}\) are old right strict and left-off inputs with \(0<c_j-Y_{r,i}<H/T_L\). For the possible extra input which is off on both ends, it is enough to allow the PRODUCT of these two strips for its named \(r,i\); if either bound fails the input is already absorbed. The strips are on disjoint actual right/left supports, of rank \(O(1/T_R),O(1/T_L)\), so those product source ranks are \(O(1/(T_RT_L))\), even after summing the fixed original labels. The quotient over \(L_{10,z}+L_{01,z}\) they generate lies in \(3^{-H}L_{00,z}/L_{00,z}\), and is an image of their weighted original source modulo its own \(3^H\)-multiples. Thus
\[
          0\le \ell_3\big(L_{11,z}/(L_{10,z}+L_{01,z})\big)
                           =O((T_RT_L)^{-1}).                 \tag{1}
\]
This handles only the extra generators, not the possible overlap of the two singly-off quotient images.

## 3. In strict source coordinates the left repair has literal, thin tag-4 support

Hold a true old strict right score value \(u\) in branch s. The left reference has its old leaf labels, and its held common phase is the fractional part of \(z+T_Ru+T_Lc_s\), with the corresponding common integer shift. The formal proof of holding \(u\) uses a finite mesh of the old right score on that particular original strict branch, and hence disjoint primitive cells on its original path. With \(u\) constant on a mesh cell the height formula is exact. On bounded old inputs the right mesh of width \(\epsilon\) changes a height cutoff only where \(T_R X+T_LY+z\) lies within \(T_R\epsilon\) of one of finitely many integers. At each old named label pair the true right and left source tracks are disjoint physical factors. Conditional on the left value, the original right Gaussian strip gives an unnormalized rank bound \(O(\epsilon)\) per integer (no division by a thin grade's rank). Thus the finite bounded-height comparison converges uniformly in the held phase at fixed \(T_R,T_L\), by primitive image contraction, and tails are removed afterwards. The same cell reasoning implements the bumped primitive rectangle inclusions of §2; no score discretization or tail error survives the later large-scale limit. The tag support below is independent of the held right phase, so the exact inclusion statement also passes via closed primitive support constraints in the ordinary capped limits.

At a held left phase, the full UNIT comparator equals the OLD strict unit weighted image. The former contains the latter. AI proves its two row levels are primitive and yield the exact geometric volume in that same phase. The old strict unit map is ordinarily unimodular onto the full one-slot carrier, and the old strict geometric left flag equals the old full flag, so the latter has the same volume at that phase. Inclusion and zero ordinary length difference give equality (in the faithful bounded ordinary windows before the limit). For an original q that is a 3-unit this also gives no left repair. For \(q=3\) we have
\[
             L^{\rm str,q}_{L}\ \subset L^{\rm full,q}_{L}
                                  \ \subset L^{\rm full,unit}_{L}
                                    =L^{\rm str,unit}_{L}.
\]
All old left label-1 scores dominate label 4 on the SAME old \(P_V\) path by \(T_L(A-V)\ge1\) for large \(T_L\). In the original LEFT strict source coordinates the unit column of tag 4 on that path maps to
\[
           F_q^{-1}F_{\rm unit}(\text{tag }4)
                    =(1-1/q)\,\text{tag }1+(1/q)\,\text{tag }4 .
\]
Thus the tag 1 term, though it can have a denominator 3, is absorbed by its actual greater old same-frame score at every held phase. It follows as an EXACT module equality in these strict coordinates that the unit strict reference is the old q strict weighted source plus \(3^{-1}\) times its **tag-4 weighted source**, and the relative quotient is represented on that tag alone. This is not inferred just from the two indices or a geometric equality.

To further isolate support, use AI's original two-row left kernel: in physical left coordinates \(e_2 v\) for \(v\) in the weighted original tag-4 positive source belongs to the full q image exactly when \(v\in\mathscr U+3\mathscr A_4\), where \(\mathscr A_4\) is the OLD full weighted scalar tag-4 module and \(\mathscr U=\mathscr A_2+(\mathscr A_1\cap\mathscr A_3)\). AI shows every \(y\in\mathscr A_4\cap\mathscr U\) has maximal ambient height at most zero. If \(v=y+3v'\) is this membership, PROJECT to the original positive tag-4 \(P_V\) along the old opposite same-S1 bands. This literal projection preserves \(\mathscr A_4\), preserves all its integer height grades and its \(3\)-multiples, and fixes \(v\). The positive projection of y therefore has height at most zero. Thus in the positive tag-4 quotient this repair has a representative in the integer zero-height layer of that positive source. Even though the full \(\mathscr A_4\) zero layer also sees NEGATIVE physical scores, they have been projected away on the true original same-frame support, not identified with a positive input.

In particular the entire repaired class in strict source coordinates is supported on the original positive thin tag-4 strip
\[
                          E_s=\{0\le S_1+V_s\le 1/T_L\}
                                     \ \text{in its old }P_{V_s}.       \tag{2}
\]
The held phase may shorten it to width \((1-z_s)/T_L\); (2) is independent of \(u,z\). At 3 only \(1-\) and \(3+\) can contribute. Let \(\mathcal E\) denote the pure support which is \(U_s\boxtimes E_s\) on those actual tag-4 components and zero elsewhere. The literal same-S1 projector \(\pi_{\mathcal E}\) is an ordinary endomorphism in strict source coordinates preserving \(D_z\): it splits the original score band in its own frame, and the two-score sum-height cuts stay split on a disjoint right support. It also preserves \(3^{-H}D_z\). It is not a projector onto an orthogonal or fictitious common physical lift. The above shows every class of \(F^{-1}L_{01,z}/D_z\) has a representative supported on \(\mathcal E\).

## 4. The overlap quotient is genuinely second order

For each receiving right branch s let \(R_s(T_R)\subset U_s\) be the sum of the actual generic **right** inverse projections, through the original \(F_R^{-1}\), of all named right-only input strips \(0<-X_r<H/(\gamma T_R)\). Each is the image of the corresponding OLD original right column on its literal old path; retain every earlier right graph component. Hence \(r(R_s)=O(1/T_R)\). Let \(\mathcal R\) have components \(R_s\boxtimes D_i^s\) in the strict source, where the left source in this support notation is the full old unweighted strict branch. For the input \(b_r\otimes c_{r,i}\), its actual rational inverse component first uses the true \(F_R^{-1}\) projection of the right vector and then the original \(F_L^s{}^{-1}\) on the left coefficient image. These act on separate factors; the generic support of the pullback of a thin-right piece is therefore contained in \(\mathcal R\). No simultaneous splitting of \(R_s\) with right score flags and no reassignment of scores on receiver coordinates is assumed. By §2 every class of \(F^{-1}L_{10,z}/D_z\) has a representative in \(3^{-H}D_z\cap\Lambda\mathcal R\).

Take a common quotient class of \(F^{-1}L_{10,z}/D_z\) and \(F^{-1}L_{01,z}/D_z\). Choose its right-supported representative r and a left-supported representative l by §3; \(r-l\in D_z\). Apply \(\pi_{\mathcal E}\). It fixes l, preserves \(D_z\), and takes r into
\[
                   3^{-H}D_z\cap\Lambda\bigoplus_s
                                      (R_s\boxtimes E_s).
\]
Thus the common quotient class is represented in the bounded-height lattice on the genuinely doubly thin **output support in actual strict coordinates**. Its length is at most the ordinary capped length of that support quotient:
\[
\begin{aligned}
 \ell_3\big((L_{10,z}\cap L_{01,z})/L_{00,z}\big)
  &\le \ell_3\big((3^{-H}D_z\cap\Lambda(\mathcal R\cap\mathcal E))/
                             (D_z\cap\Lambda(\mathcal R\cap\mathcal E))\big)\\
  &\le H\sum_s r(R_s)r(E_s)=O((T_RT_L)^{-1}).
\end{aligned}\tag{3}
\]
The first support module is \(3^{-H}\) times the second since the constraint is a homogeneous generic subspace; ordinary scalar Euler and primitive disjoint product ranks give the bound. There is no assumption of tensor exactness for two arbitrary nonprimitive images. In particular this is a proof about their actual classes modulo the same base: a product bound on input strips alone would NOT prove (3).

By ordinary exact quotient additivity, all calculations before reduction,
\[
\begin{aligned}
 \ell_3(L_{11,z}/L_{00,z})&=\ell_3(L_{10,z}/L_{00,z})
                  +\ell_3(L_{01,z}/L_{00,z})\\
                  &\quad+O((T_RT_L)^{-1}).
\end{aligned}\tag{4}
\]
The two possible signs of the error are (1) minus (3). Bounds are uniform in the held common phase (length-zero exceptional phases can be omitted from integration). The score grid/matrix argument uses capped comparisons with a uniform relative exponent bound \(H\); enlarging the original Gaussian score tails and refining finite meshes before large T preserves the ranks and relative lengths by contraction. In particular absolutely no \(O(1)\) rounding is being hidden in \(O(T^{-2})\).

## 5. Exact left term and the full composition formula

Conditional on an actual OLD strict right branch s and its held old score, the integer part of \(z+T_Ru+T_Lc_s\) translates both left references equally and cancels in their relative length. Integrating the COMMON z shifts its residual left phase by a constant modulo 1 and preserves Lebesgue measure. Thus the left-only term is exact after average, with actual original right rank weights:
\[
 \frac16\int_0^1\ell_3(L_{01,z}/L_{00,z})\,dz
     =\frac{(1-a_1)\big(v_1-D_{\rm AI,1-}(T_L)\big)
             +a_3\big(v_3-D_{\rm AI,3+}(T_L)\big)}6 .            \tag{5}
\]
Here \(D_{\rm AI,s}\) is the canonical phase-averaged old left deficit in the two-row paid block of original name s, normalized per physical row (not per its two coefficient rows). The uncut old strict left index per row is v_s for q3, which explains this subtraction. The other four original q's are units at 3 and give zero. In (5) integrating z is conditioning on ONE global phase; it is not assigning independent residual phases to different receiver names.

Let \(G_{\rm can}(T_R,T_L)-f^{\rm can}_{3,11}\) be the full geometric minus arithmetic canonical-phase volume on the original signed columns, and write \(R_{\rm right}=\frac16\int\ell_3(L_{10,z}/L_{00,z})\,dz\) for the ACTUAL original right-only repair with old strict left inputs. Equations (4) and (5) give
\[
\begin{aligned}
 \frac{G_{\rm can}-f^{\rm can}_{3,11}}6
  &= \mu - R_{\rm right}
       -\frac{(1-a_1)(v_1-D_{\rm AI,1-})+a_3(v_3-D_{\rm AI,3+})}{6}\\
  &\quad+ O((T_RT_L)^{-1}).
\end{aligned}\tag{6}
\]
Both terms in (6) use the same common phase. The right-only contribution can also be evaluated on the ratio range stated above.

## 6. The original right-only contribution for \(1\le T_R/T_L\le2\)

The original right plus columns are \(b_1=(1,2,0),b_2=(1,1,1),b_3=(1,0,3)\), the minuses are the original coordinate vectors. The four successive strict triples are \((b_1,b_2,b_3),(e_1,b_2,b_3),(e_1,e_2,b_3),(e_1,e_2,e_3)\). The original uncentered reserve is uniform: in normalized W units the smallest right gap is at least \((1/12-2b)\sqrt{2\pi}\), and every downhill old left delay is at most \(2(A_1-A_3)<(17/240)\sqrt{2\pi}\). Thus on the ratio specified above, every such cross transfer retains a reserve exceeding \(T_R\sqrt{2\pi}/100\). On an uphill transfer from pair \(i\) to \(j<i\), the actual old left shifts of labels 1,3,4 rise by \(2(c_j-c_i), (c_j-c_i)+(V_i-V_j),(c_j-c_i)+(V_j-V_i)\), respectively. The latter two are at least \(\sqrt{2\pi}[1/120-(8/7)256b]>0\) on the W box, and the receiving right score is nonnegative. Label 2 alone has the exact same old uncentered \(S_2-A_3\) on all pairs: it is literal above the receiving \(A_j\), its receiving left bump supplies a fixed number of digits below \(A_j-C/T_L\), and the intervening original \(Q\)-strip has rank \(O(1/T_L)\). Keep the union of such strips for all actual receiving upper marks (in particular \(A_1,A_2\) if P1 spills are compared). The bounded old filtered conductor then absorbs all fixed-reserve terms for large T; no newly scored receiver coordinate is used. Their true physical target bands include the original terminal \(R_{t_3}\) graph lifts for 1-/2- and the original \(Q_{t_3}\) on 3-. Use a fixed physical separator \(B_0\in(t_2,t_3)\). The genuine target refinement is \(P_{t_1}\), \(P_{t_2}\cap R_{t_1}\), \(P_{B_0}\cap R_{t_2}\), \(E=P_{t_3}\cap Q_{B_0}\), \(Q_{t_3}\). Only the upper-middle band uses this \(E\); on it the 1-/2- lifts are the true \(D=P_{t_3}\cap R_{B_0}\) isomorphs with earlier spill into \(P_{B_0}\). Old 3+ on E and the preterminal alternative 3- on E are opposite \(S_1,S_2\) scores in the genuine common frame. Their original source maps are not replaced by a score on the receiving graph.

On H12 the displaced 1+ has coefficients \((-1/3,2,-2/3)\) in the original \((e_1,b_2,b_3)\). Both off-pair recipients have a fixed positive right advantage over the original downward left delay (the existing band margin). Hence only its own 1- remains. For every original left selected label other than 4 this is one digit; on label 4 the same literal left \(S_1\) source converts q=2 to the old q=3 and offers a second digit. Its extra tag-1 component has the original same-path left advantage \(A_1-V_1\) and is absorbed. The opposite 1- offer on P1 has own coefficient \(-3\) on 1+, so no gain; its other receivers have the same strict reserves. At t2 it is essential not to solve a new E-frame problem for the second original signs. At bounded large T the only offers lie on the literal old \(S_1/S_3\) collars \(P_{t_2+\delta}\cap R_{t_2}\) (2+ off) and \(P_{t_2}\cap R_{t_2-\delta}\) (2- off), with \(\delta=O(1/T_R)\) and fixed gaps to \(t_1,B_0\). On the very same actual vector \(y\) use \(b_2y=e_2y+(2/3)e_1y+(1/3)b_3y\) or its reverse; \(y\in R_{t_1}\cap P_{t_3}\) and each right name in its respective identity is an actual old strict source. Thus own coefficient 1 with q=2,7 units is a true no-repair statement on this collar, without any later graph coordinates. The two off-pair terms have original fixed reserves as above. This isolates only the 1+ into 1- seam at the lower end.

On preterminal E the displaced 3- gives \(e_3=(-e_1+b_3)/3\) on the true diagonal. The right 1- diagonal recipient has fixed positive right reserve. Its own 3+ branch offers one digit on labels other than 4 and two on the literal old 3-paid tag 4, with tag-1 spill absorbed by \(A_3-V_3\). The earlier \(e_1\) spill from the 1- lift is in \(P_{B_0}\). Its \(P_{B_0}\cap R_{t_2}\) component has fixed positive right reserves \(t_3-B_0\) for 3+ and \(t_2-t_1\) for 1-. On the top P1 the coefficients of \(e_1\) are \((-3,6,-2)\) in the three original plus columns. After the \(1/3\) factor only 3+ can have a negative valuation there, and its right score has a fixed positive reserve. On H12 the only dangerous recipient is the original 1-, with coefficient of valuation at least \(-1\); its right score can approach zero. For left labels 1,3,4 from pair 3 the same-label shift to higher-aperture pair 1 has fixed positive slack and its receiving generic strict filtered conductor absorbs these terms. For label 2 the old score is exactly the same \(S_2-A_3\) in both pairs: on the common \(Q_{A_1}\) it is the literal old selected source, while below \(A_1\) the receiving left bump absorbs any deficit beyond \(C/T_L\). The remaining original label-2 strip near \(A_1\), multiplied by the actual right thin sources, costs only \(O(1/(T_RT_L))\), by the same rank-controlled deletion before any comparison.

On that literal common left label-2 tail both q charges are units for the column, so the dangerous earlier-right term is controlled with no estimate of the projection's rank. At the held common left phase write \(h_x^\pm=\lfloor\pm T_R x+\zeta\rfloor\) for the H12 receiver's nonnegative old \(1-\) score \(x\) and its true opposite offer, and similarly \(h_y^\pm\) for the magnitude \(y\) of the terminal displaced 3- score. Its genuine diagonal old 3+ is on the same E cell as this opposite and has height \(h_y^+\). If a linear combination of terminal offers has diagonal in the old 3+ reference, its original scalar source is constrained, on each such E cell, to lie in
\[
                     p^{\max(-h_y^-,\,1-h_y^+)} E_y .
\]
This follows from the actual diagonal multiplication by \(1/p\), ordinary before reduction; it is not cancellation in a fresh modular solve. Project the earlier spill to each original H12 receiver score cell. When \(x\le y\), \(h_x^-\ge h_y^-\), so the coefficient of order at worst \(-1\) already lies in the existing literal t1 offer. The right-thin cutoff does not remove that t1 offer since \(x\le y\). When \(x\ge y\), \(h_x^+\ge h_y^+\), so the constrained coefficient lies in the old 1- reference. All such comparisons can be made on fixed finite primitive source/receiver meshes and passed at fixed T to the original score paths; the integer phase thresholds have no boundary mass by the original same-path scalar laws. The possible rank of the earlier Q/R graph is not set to zero. This proves the terminal contribution adds exactly its same-pair diagonal length over the first-seam module up to the mixed-deletion error.

For the reverse side, near-terminal 3+ uses \(b_3=e_1+3e_3\) on its actual Q sector. Its old own 3- coefficient has positive valuation. Terminal 1- has fixed right reserve; the earlier \(-e_1\) spill expands in P1 as above with nonnegative valuations and in H12/H23 as the old 1- unit. The same left reserves/common label-2 rule absorbs it, up to the already stated mixed strip. Therefore there is no reverse terminal price.

For \(j=1,3\) let \(w_{j\ell}=(\Phi(A_j),1-\Phi(A_j),1-v_j,v_j)_\ell\) be the literal left selected ranks and \(d_{j\ell}=1+1_{\ell=4}\). Average the one common phase. For any fixed old left scalar score and opposite right scores \(\pm x\), the difference of the two rounded total scores is in the two neighboring integers to \(2T_Rx\), with that mean under this common phase. Since the integer-breakpoint hinge \(z\mapsto(d_{j\ell}-z)_+\) is linear on the corresponding one-unit interval, its phase mean is \((d_{j\ell}-2T_Rx)_+\), without asserting independent phases. Thus, writing \(\phi\) for standard normal density and \(\varepsilon_1=1,\varepsilon_3=-1\), the averaged normalized right-only gain is
\[
\begin{aligned}
 R_{\mathrm{right}}
 &=\frac16\sum_{j=1,3;\ell} w_{j\ell}\int_0^\infty
      \phi(t_j+\varepsilon_j x)(d_{j\ell}-2T_Rx)_+\,dx
      +O((T_RT_L)^{-1})\\
 &=\frac{K_{R,\mathrm{pivot}}^2}{4T_R}
        +O(T_R^{-2}+(T_RT_L)^{-1}).
\end{aligned}
\]
Here \(K_{R,\mathrm{pivot}}^2=[\phi(t_1)(4+6v_1)+\phi(t_3)(4+6v_3)]/12\) as in the actual pivot refits. This computation counts the true within-band raw gains and the controlled earlier outputs, not the formal determinant of a fresh sum.

## 7. The combined formula and exact checks

Let \(\mu=(2(a_3-a_1)+(1-a_1)v_1+a_3v_3)/6\), the actual unweighted strict loss per coefficient row, and put
\[
 \kappa_R^2
   =\frac{(2+3v_1)\phi(t_1)+(2+3v_3)\phi(t_3)}6,\qquad
 \kappa_L^2
   =\frac{(1-a_1)\phi(V_1)+a_3\phi(V_3)}6.
\]
Write \(g_{T_L,r}(z)=T_L\,\gamma_{A_j+z/T_L,V_j-z/T_L}(2z/T_L,(1-2z)/T_L)\), where r is the original 3-paid name of pair j and the \(\gamma\) is the original moving-anchor mod-three map, exactly as defined in the [left conductor calculation](canonical-left-conductor-from-one-original-mod-three-projection.md). For \(1\le T_R/T_L\le2\) the normalized full canonical-phase loss is
\[
\begin{aligned}
 \frac{G_{\rm can}-f^{\rm can}_{3,11}}6
  &=\mu-\frac{\kappa_R^2}{4T_R}-\frac{\kappa_L^2}{4T_L}
     -\frac1{6T_L}\sum_{r=1-,3+}d_r^R
                  \int_0^{1/2}g_{T_L,r}(z)\,dz\\
  &\quad+O(T_R^{-2}+T_L^{-2}+(T_RT_L)^{-1}).
\end{aligned}
\]
Here \(d_{1-}^R=1-a_1\) and \(d_{3+}^R=a_3\). The right-only estimate comes from the true H12 and terminal repairs with the earlier spill retained. The integrated original projection term is specified, not numerically evaluated or replaced by an auxiliary triple model. No real-depth or fixed-anchor conclusion follows from taking a limit of unmarked auxiliary phases.

The [two exact replays](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/original-two-end-common-phase-composition) check different parts of the proof. The first checks old pivot-4 support and the filtered relative intersection, including a one-digit failure when disjoint source directions are used without a preserving projector. The second checks the literal right-only phases with genuine nonzero terminal spill in both directions. These are finite controls, not evaluations of the original Gaussian projection. The coefficient rows and their inherited Gram are unchanged; no physical lift norm, common actual price basis, or identification with AP24b's extra real-depth data is asserted.