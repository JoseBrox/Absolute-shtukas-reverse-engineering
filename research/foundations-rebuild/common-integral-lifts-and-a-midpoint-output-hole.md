# Common integral lifts and a midpoint output hole on original terminal cuts

On one genuine path of compensated W readings, a single original integral section lifts an early terminal target in every reading. On that exact common lattice, a fixed original-coordinate counting form bounds the volume of this lift relative to every reading's least actual volume, uniformly in the number of cuts. On a different band and with a different fixed filler, the two endpoints have a common full output which the true midpoint excludes. Nevertheless, for each fixed original right word, its simultaneous source along this path is already controlled by the endpoints.

The two constructions and their finite checks are independent: the first gives the common lift and the second gives the midpoint counterexample. Both keep the true original two score tests and all original column names. The output hole is not a failure of the common lift on the **early** band. The ordinary statements do not require a real metric. The real estimate is conditional on a faithful finite realization of the indicated finite family of marks, with one stipulated counting form; it is not a numerical metric on the full Gaussian carrier. The [exact computation bundle](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/common-terminal-lifts-and-midpoint-output-hole) contains the two independent replays.

## I. One integral lift on the early terminal target

### 1. Readings, fixed fillers and a true terminal interval

Keep all original W data from [W §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles): right names \((b_1,e_1,b_2,e_2,b_3,e_3)\), \(b_1=(1,2,0),b_2=(1,1,1),b_3=(1,0,3)\), \(q=(2,3,7,2,3,7)\), right plus \(S_1+t_j\), minus \(S_3-t_j\) on pairs 1,2 and \(S_2-t_3\) on pair 3; literal left columns \(e_1,e_2,e_1+e_2,e_1+q_re_2\) and scores of each original companion. Put \(b=1/48000\).

Use the genuine [tight-filler balance path](least-lift-costs-on-two-original-terminal-targets.md#1-two-actual-readings-and-a-fixed-tight-filler) with \(t_1=t_1^0\) fixed, \(t_3\in[t_-,t_+]=[t_3^0-b\sigma/2,t_3^0+b\sigma/2]\), and \(\alpha_R-t_2=\alpha_R^0-t_2^0\) fixed, but no left quantity held fixed: use each reading's true W left compensation and mean. If \(g(t)=\mathbb E|Z+t|\), \(Z\sim N(0,\sigma^2)\), the actual W formula \(\alpha_R=(g(t_1)+g(t_2)+g(t_3))/3\) gives
\[
     \frac{dt_2}{dt_3}=\frac{g'(t_3)}{3-g'(t_2)}\in(1/5,1/2).
\]
The root is genuine throughout: \(\partial_{t_2}(\alpha_R-t_2)<-2/3\), and varying \(t_2\) by \(\pm b\sigma/4\) about center brackets the root for every such \(t_3\). All evaluated mass changes are within the original W cube by the density bound \(<2/(5\sigma)\). The derivative bounds use the original mass \(5/6\pm b\), \(g'(t)=2\Phi(t/\sigma)-1\), and the positive lower levels. In particular with \(\Delta=t_+-t_-=b\sigma\), \(t_2^+-t_2^->\Delta/5\), and \(t_3-t_2\) is strictly increasing along the path.

Take any sufficiently large \(N\ge2\) with the actual W \(\eta_N\le1/100\), and now set \(s=\Delta/1000\). On each of \(N-1\) disjoint right fillers take the true \(S_1,S_3\)-frame \(S_1\) band \(F\) centered at
\[
  \frac{N(\alpha_R^+-\sigma\eta_N)-s}{N-1}-t_2^+,
      \qquad \operatorname{rad}(F)=\frac{s}{4(N-1)} .
\]
On each of the \(N\) left factors take the fixed genuine \(S_1,S_3\)-frame band \(L=[3\sigma,3\sigma+s/2]\), and put \(G=F^{\boxtimes(N-1)}\boxtimes L^{\boxtimes N}\). The original normal bounds \(0.6\sigma<t_2<0.7\sigma\), \(t_3<.98\sigma\), \(.79\sigma<\alpha_R<1.78\sigma\) give \(0<F<3\sigma\). Use original filler \(2+\) and original left label1 on every slot/tag. The full left output is then the original \(e_1\) independent of \(q_r\), and the actual left score is at least \(3\sigma\), exceeding each original \(\alpha_L<1.75\sigma\). For any physical filler point \(\boldsymbol X\in F^{N-1}\), write \(s_+(\boldsymbol X)\in[3s/4,5s/4]\) for the residual **actual** active cutoff in the high reading with these literal fillers. The residual at every other reading is exactly
\[
       s_\theta(\boldsymbol X)=s_+(\boldsymbol X)+t_2^\theta-t_2^+ .
\]
This original summed comparison uses the true own right supporting thresholds, not a scalar right-row mean.

Write \(P(t)=\{S_1\ge-t\}, R(t)=\{S_3\ge t\},Q(t)=\{S_2\ge t\}\). They are used only in their respective genuine opposite pair frames. Let \(D=P(t_+)\cap Q(t_-)\) in the terminal \(S_1,S_2\) frame. Take the fixed lower interval \(D_0\subset D\) in that frame
\[
       t_-+\Delta/20\le S_2\le t_-+3\Delta/20 .
\]
Let \(\pi_1\) be the actual \(P(t_1)\) projector along \(R(t_1)\); for \(z\in D_0\) put \(p=\pi_1z\). Impose the two primitive kernels
\[
       D_*=\{z\in D_0:p\in P(t_1-2s),\ p-z\in R(t_1+2s)\}.
\]
The conditions are maps to the actual primitive quotient strips from \(P(t_1)\) and \(R(t_1)\), so their simultaneous ordinary kernel is primitive. Its normalized generic rank is positive: \(r(D_0)>\Delta/(50\sigma)\) by \(\phi(x)>1/5\) for \(0<x<1\), while the two lost strips total at most \(8s/(5\sigma)\). Thus \(r(D_*)>\Delta/(60\sigma)\). No cutoff kernel or subspace is saturated afresh after reduction. Define \(Y=D_*\boxtimes G\); the fixed full target injection \(\mathcal T\) inserts original \(e_3\) on the active right, \(b_2\) on all right fillers, and \(e_1\) on every left. This coefficient tensor has a literal unit coordinate, and the physical products are primitive [at every ordinary depth](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6d7ea20dff2f49b67947448f952947004a487f4c/research/foundations-rebuild/primitive-products-at-every-depth.md).

### 2. One actual section for the entire family, and the exact 3-digit

Read the [high original strict inverse](full-right-common-output-and-source-curvature.md#1-full-actual-right-flag-all-thresholds) on the active target \(e_3 z\) in the full original right coordinates:
\[
      I_*z=(p,(p-z)/3,-2p,0,(z+2p)/3,0).
\]
This retains the actual earlier physical spill. Direct substitution into \(y_1=a+b+c+e,\ y_2=2a+c+d,\ y_3=c+3e+f\) proves the target identity; the original strict domains show these are the high mark's components. The formula uses division by 3 only rationally and yields literal integral components on \(3D_*\).

This **same** right named section, with the same filler and left tags already chosen, is admitted in every reading. On \(p\) and \(p-z\) the \(1\pm\) score is at least \(2s\) and unchanged, while \(s_\theta\le5s/4\). On \(p\) the right \(2+\) and \(3+\) scores exceed this by the ordering, since \(p\in P(t_1-2s)\) and their true current levels exceed \(t_1\). On the \(z\) contribution to the original \(3+\) the actual score is \(t_3^\theta-S_2\) in the genuine terminal pair frame, so the necessary and sufficient scalar condition on this band is
\[
       S_2 \le t_3^\theta-t_2^\theta+t_2^+-s_+(\boldsymbol X).
\]
The right-hand side is minimized at **low**, and there it exceeds \(t_-+\Delta/5-5s/4>t_-+3\Delta/20\). Thus every original active component passes the actual right summed test with these fillers; label1 gives the independently verified left test in every component. Primitive restrictions and literal disjoint products supply these inclusions on the whole target subobject, not merely pointwise vectors. In particular no analytic averaging of lifts and no extra source words are used. This part is genuinely nonstrict in some lower readings: on this high original \(3+\) term the \(z\) contribution has negative right grade at the low endpoint, but passes its true negative residual cutoff.

The exact common ordinary image **intersected with this given full target** is \(3\mathcal T Y\) for the whole interval and for every requested subfamily containing high. The previous section proves the lower through one named lift. For the upper at high apply the fixed original \(e_2^*\) and interval \(F\) projector on the fillers, \(e_1^*\) and interval \(L\) on the left, and retain the full active right physical rows. The target \(\mathcal T v\) goes to the same \(v\) in active row \(e_3\), with no scalar multiplier. Among all original surviving filler right names \(1+,2+,2-\), with coefficients \(2,1,1\), the literal \(2+\) is maximal on \(F>0\). Thus every surviving high word has active score at least \(3s/4>0\) after taking the true filler projection, even for an arbitrary full actual lift. The assertion follows by taking the intervals and summed cut in each word's genuine disjoint right frame; the active slot continues to read the \(S_2\) path if its tag is \(3-\). These ordinary wordwise projections use [AP006.14d §6](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#6-recovery-of-the-balanced-comparison); drop the left cutoff only for the necessary upper. Hence all resulting sources are in their **high** active strict domains. The literal terminal projector \(J_D\) from \(P(t_-)\oplus D\oplus Q(t_+)\) kills \(c\in P(t_2^+)\subset P(t_-)\) and \(f\in Q(t_+)\) in row 3, so \(J_Dy_3=3J_De\). Primitivity of \(D_*\subset D\) and the spectator product forces divisibility by 3 on the given target. This readout even excludes a fresh mod-3 solution on the fixed target outside its literal \(3Y\) reduction, and the same argument applies at all \(p,h\) with the explicit lower. The relative loss on this target is exactly \(r(Y)\min(h,v_p(3))\). No statement is made about an ambient overspan outside \(\mathcal T Y\); the detector below is separate.

### 3. The actual pooled windows are all distinct before intersecting

On the same fixed physical fillers and left bands and with the same coefficient projections, now take only the active original \(e_3^*\) and the genuine terminal \(S_2\) interval projector onto \(B=[t_--\Delta,t_++\Delta]\). This is a fixed primitive quotient on the original full carrier, different from \(\mathcal T Y\). Work modulo 3 after forming the true original images. Active \(1+,1-,2-\) have zero coefficient; \(3+\) has coefficient 3; \(2+\) has coefficient 1 but does not pass in \(B\): its score there is \(t_2^\theta-S_2\), at least a constant \(\gg\Delta\) below the minimum residual cutoff because \(t_3-t_2\) has the original positive quantile gap. For instance \(t_3^0-t_2^0>5\sigma/24\) by the true mass gap and the bound \(\sup\phi<2/5\); the displacement \(<3\Delta\) and \(|s_\theta|<\Delta\) suffice. Thus the exact projected mod-3 image is the reduction of the genuine primitive region
\[
   (\boldsymbol X,S_2)\in F^{N-1}\boxtimes B,\qquad
                   S_2\ge t_3^\theta+s_\theta(\boldsymbol X),
\]
with untouched left spectator \(L^{\boxtimes N}\). The upper again uses the maximum right filler \(2+\); the lower is exactly that filler with original active \(3-\) and original left label1. The endpoint thresholds stay in the interior of \(B\) for every filler point. As \(t_3\) increases, \(t_3^\theta+s_\theta(\boldsymbol X)\) increases strictly since \(t_3+t_2\) does. Each difference slab has positive generic rank, and its primitive mod-3 image is nonzero. Thus the actual full original images are distinct modulo 3 (and the underlying ordinary images are distinct), not just nominal parameters. This detector is not a general output-intersection or finite-depth interchange assertion.

### 4. A fixed original-coordinate counting form and the least denominator

The continuum conclusions of §§2–3 are ordinary statements. In particular no one finite lattice can realize all these distinct modulo-3 images faithfully. The following real assertion is conditional on a faithful finite common realization of the indicated marks, source inclusions and nonzero target for **any one finite selected family** containing high. It does not assume a finite realization of the continuum or claim a numerical Hilbert limit for the Gaussian flags. The constants do not depend on the number of selected readings. Here is the precise extra metric for such a finite realization, chosen using the original zero coordinates and the single fixed earlier cut, **before** the terminal readings, not using any terminal Smith or image basis. At the [original AP20d zero cut](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f3fed68d27d7466f53edeb3c2a5f3b077128984b/research/foundations-rebuild/rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths) write \(H=A\oplus A\), actual \(U_1=(u,0),U_2=(0,u),U_3=(u,u)\). Since \(t_1>0\), \(R(t_1)\subset U_3\), and the true \(S_1,S_3\) frame splits \(U_3=(U_3\cap P(t_1))\oplus R(t_1)\). Under the original AP20d identification \(u\mapsto(u,u)\), this is an ordinary primitive split \(A=A_{<}\oplus A_{>}\). Fix any original integral basis concatenating bases of these two actual primitive summands. Use its counting inner product on \(A\). On \(H=U_1\oplus U_3\), declare the two **original** copies of that same basis orthonormal. Equivalently, on the original \((u,v)\) coordinates the norm squared is \(\|u-v\|_A^2+\|v\|_A^2\). This is one determinant-one counting form relative to the original identified integral basis, unchanged on all domains and words across the whole path. No assumption of orthogonality of \(Q\), of the terminal \(S_1,S_2\) projections, or of \(D_*\) in this basis is used. Nor is simultaneous adaptation to other flag cuts used. The left has any fixed ordinary counting norm in its original physical carrier. Extend by the actual disjoint products and by unit-weight orthogonal complete original word tags; coefficient output rows have their standard external Euclidean form.

Let \(J\) be the ordinary projector \(A\to A_<\) along \(A_>\); it is orthogonal in exactly the stipulated counting form. For \(z=(0,u)\in D_*\subset U_2\), its genuine earlier projection is \(p=((J-I)u,Ju)\) in original zero coordinates. Indeed in \(U_1\oplus U_3\) coordinates \(z=(-u,u)\); the actual earlier cutoff keeps the first part and keeps \(Ju\) on \(U_3\). This verifies the actual correlated spill, and proves \(\langle p,z\rangle=\|p\|^2\), \(\|z\|^2=2\|u\|^2\), \(\|p\|^2=\|u\|^2+\|Ju\|^2\). In particular true \(J\) can be compressed to \(A_*=\{u:(0,u)\in D_*\}\) (not asserted invariant under \(J\)). If \(\nu_j\in[0,1]\) are eigenvalues of that orthogonal compression on \(A_*\), the common lift's exact active squared norm eigenvalues, relative to the induced physical form on \(D_*\), are
\[
                 \frac{28+26\nu_j}{9}\ \in[28/9,6].
\]
This follows from the original tuple's squared norm \((50\|p\|^2+2\|z\|^2+2\langle p,z\rangle)/9\), including the spill term. Tensoring the identical fixed spectators repeats this spectrum by their dimensions. No projector is assigned a new metric after the score tests; the right original row and left coefficients of the output are unchanged. If a separate physical metric is prescribed, this counting form is not asserted to be that metric; in the general form the same ordinary section has the corresponding actual norm involving \(\pi_1\).

For the **full actual least** denominator use the common uncut original 24-column coefficient synthesis \(B_0\) and its full \(6\times6\) Gram \(G_0=B_0B_0^t\) to enlarge the source, not to give a false admitted optimizer. In external target coordinate order \((e_1\otimes e_1,e_1\otimes e_2,e_2\otimes e_1,e_2\otimes e_2,e_3\otimes e_1,e_3\otimes e_2)\) put \(c_f=b_2\otimes e_1\), \(c_a=e_3\otimes e_1\). Direct exact inversion gives
\[
       \gamma_f=c_f^tG_0^{-1}c_f=\frac{4160763}{29217884},
       \qquad
       \gamma_a=c_a^tG_0^{-1}c_a=\frac{2765979}{29217884}.
\]
The full uncut synthesis in the stipulated metric is \(B_0^{\otimes N}\otimes I\) in the original disjoint physical factors. Every actual source is a subspace of its own corresponding original full source, with the induced norm. Therefore **all** actual real lifts of \(\mathcal T v\), including arbitrary additional words and nonstrict terms, have squared norm at least \(\gamma_f^{N-1}\gamma_a\|v\|^2\) by the unrestricted Hilbert quotient. The integral least, if used, is bounded below by the same real quotient. We do not claim that optimizer passes any of the scores. For least volumes these are positive-form (Löwner) bounds on the **same target**, before taking determinants. Its common output injection contributes \(\|b_2\|^{N-1}=(\sqrt3)^{N-1}\) if measuring the denominator in full target norm; this factor and the identical lattice multiplier \(3\) cancel in the ratio.

In particular for \(r=\dim_{\mathbb{R}} Y>0\), the overhead of this one admitted integral section over the least volume for any reading \(\theta\), as a bound per tensor length and target rank, is
\[
  0\le\frac1{Nr}\log
     \frac{\operatorname{vol}(I_*\boxtimes1_G)}
          {\operatorname{vol}_{\mathrm{least},\theta}}
  \ \le\
  \frac{\log6-\log\gamma_a-(N-1)\log\gamma_f}{2N}.
\]
The numerator can use \(\frac1{\dim D_*}\sum_j\log((28+26\nu_j)/9)\) instead of \(\log6\), with exact same basis and induced norms. The comparison works for the infimum of volumes of sections integral on a fixed basis as well, since the common one is integral and every integral section dominates the real least form. The estimate is independent of the number of readings, and holds also for the least volume on the common admitted source (sandwiched between the greatest individual least and this explicit common lift). If not dividing by \(N\), the stated comparison can cost order \(N\) per target direction due to the displayed spectator relaxation; no smaller spectator debit is asserted. This is a local prescribed product counting result on positive but small normalized rank, not numerical payment from W's coefficient Gram, not omitted prime arithmetic, and not a uniform extension to arbitrary overlaps. 

## II. A different terminal target lost at the midpoint

### 5. Actual W readings and endpoint rigidity of all original right words

Use the original compensated [W cube](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles), with \(b=1/48000\), original right triple \(b_1=(1,2,0),\,b_2=(1,1,1),\,b_3=(1,0,3)\), right name order \((b_1,e_1,b_2,e_2,b_3,e_3)\), and original left tags \(q=(2,3,7,2,3,7)\). The right paths are \(S_1+t_j\) on plus, \(S_3-t_j\) on minus 1,2, and the original \(S_2-t_3\) on minus 3. Write \(g(t)=\mathbb E|Z+t|\), \(Z\sim N(0,\sigma^2)\); its true right mean is \((g(t_1)+g(t_2)+g(t_3))/3\).

As in the [preceding tight-filler comparison](least-lift-costs-on-two-original-terminal-targets.md), fix \(t_1=t_1^0\) and the true balance \(\alpha_R-t_2=\alpha_R^0-t_2^0\) and take \(t_3^\pm=t_3^0\pm b\sigma/2\), with physical midpoint \(t_m=t_3^0\) and \(\Delta=t_3^+-t_3^-=b\sigma\). Use each reading's true original left compensation, not a held or recomputed projected mean. The actual \(t_2(t_3)\) exists uniquely in this cube: for each \(t_3\), evaluating the balance at \(t_2^0\pm b\sigma/4\) brackets the root, since the partial derivative in \(t_2\) is \(g'(t_2)/3-1<-2/3\), whereas the change due to \(t_3\) is at most \(b\sigma/6\). These tested levels stay inside the true quantile cube by \(\phi<2/5\). On this path
\[
 t_2'=\frac{g'(t_3)}{3-g'(t_2)}\in(1/4,1/3),
 \qquad
 t_2''=\frac{g''(t_3)+g''(t_2)(t_2')^2}{3-g'(t_2)}>0 .
\]
For the stronger derivative brackets use the actual masses giving \(2/3-2b\le g'(t_3)\le2/3+2b\), \(1/2-2b\le g'(t_2)\le1/2+2b\). In particular each half of this \(t_3\)-interval increases \(t_2\) by strictly between \(\Delta/8\) and \(\Delta/6\).

For ANY fixed original length-\(N\) right word, let \(\nu_j=\#(j+)-\#(j-)\) in its own unchanged original labels and keep its actual physical residual score sum \(S_\omega\). Its score minus the genuine effective right cutoff is
\[
 S_\omega+\mathrm{constant}+\nu_3t_3-(N-\nu_2)t_2(t_3).
\]
Here \(\eta_N\) is the common retained tolerance, and \(S_\omega\) is unchanged across these readings (including actual \(S_2\) at each minus-3 slot); the expression neither optimizes over alternative labels nor posits any joint score model across words. Since \(N-\nu_2\ge0\), the displayed offset is concave as a function of \(t_3\). Consequently the actual simultaneous right upper source of each literal word for any finite requested subfamily is exactly its intersection at the two extreme readings, generically and ordinarily at every depth. One can equivalently observe that its actual single residual-score cutoff is largest at an endpoint, with the original upper-inclusive boundary convention; no distinct modular kernel is taken. This is a source statement before any image. On a common fixed left source using original label1 on the high band below, all original left tests hold for every tag/reading, so the endpoint equality persists for such common original named sources and sums over them. It does NOT commute the sum over differently labeled source witnesses with an intersection of actual OUTPUT images. This differs from the affine middle-only path used in [the full-right comparison](full-right-common-output-and-source-curvature.md), where the supporting threshold has the opposite curvature effect.

### 6. Single fixed readout and actual midpoint upper obstruction

Take any sufficiently large \(N\ge2\) having true W tolerance \(0\le\eta_N\le1/100\), without optional original frequency trimming in the lower statements. Use one active right slot. On the other \(N-1\) right slots use the genuine S1 band \(F\) centered at
\[
 f=\frac{N(\alpha_R^m-\sigma\eta_N)-\Delta/20}{N-1}-t_2^m,
 \qquad \operatorname{rad}(F)=\frac{\Delta}{200(N-1)} .
\]
Use the actual fixed \(S_1,S_3\)-frame interval projector onto it, with original right coefficient row \(e_2^*\) at those fillers. Each left slot uses the true \(S_1,S_3\)-frame \(S_1\) interval \(L=[3\sigma,31\sigma/10]\) and the original left row \(e_1^*\). These fixed maps do not depend on reading. Denote the passive product of physical bands by \(G=F^{\boxtimes(N-1)}\boxtimes L^{\boxtimes N}\). At the active right slot set the actual terminal band
\[
    D_m=\{\,t_m-\Delta/50\le S_2\le t_m+\Delta/50\,\}
       \ \subset\ P(t_3^+)\cap Q(t_3^-)
\]
in the genuine \(S_1,S_2\) frame, where \(P(t)=\{S_1\ge-t\}\), \(Q(t)=\{S_2\ge t\}\). Let \(J_m\) denote its genuine interval projector in that frame. The final fixed original target readout \(T_N\) uses \(J_me_3^*\) at the active right slot and the already fixed filler and left rows and bands; its target is \(Y=D_m\boxtimes G\). This is an ordinary primitive split map, not an asserted orthogonal projection. It uses no artificial simultaneous \(S_1,S_2,S_3\) frame.

On fillers, original right \(e_2^*\) retains only \(1+,2+,2-\) with coefficients \(2,1,1\), killing original terminal \(S_2\) name there. \(F\) is strictly positive in normalized \(S_1\) by the true original mean bound \(\alpha_R>.796\sigma\), \(\eta_N\le.01\), and \(t_2<.68\sigma\). For these surviving original offers only, their compatible scores on \(F\) are \(X+t_1,X+t_2,-X-t_2\); their actual maximum is the literal \(2+\) score \(X+t_2\) with coefficient 1. This is a pointwise upper bound on the whole projected original source, not a reassignment of original scores to the word. Using all \(2+\) at fillers attains it and is a permitted particular word for lower bounds. For a fixed filler point, the necessary active right cutoff therefore lies for each reading \(\theta\) at
\[
 \tau_\theta=(N(\alpha_R^\theta-\sigma\eta_N))-\sum_{\rm fillers}(X_i+t_2^\theta)
     =\tau_m+(t_2^\theta-t_2^m),\qquad
              9\Delta/200\le\tau_m\le11\Delta/200 .
\]
Thus \(\tau_-<0\), \(\tau_+>0\), and \(\tau_+\le133\Delta/600<.23\Delta\). The centers and masks are unchanged; these are the actual endpoint/midpoint supporting cutoffs, not selected separately within each source.

The upper argument applies to the **full original actual output image**, even if many other original words contribute. Zero-coefficient paths are killed in the fixed projection. The only active right names with nonzero \(e_3^*\) coefficient are literal \(2+,3+,3-\), with coefficients \(1,3,1\), respectively. On the filler parts their surviving score paths are all in the \(S_1,S_3\) frames; at the active slot these three surviving scores use the actual \(S_1,S_2\) terminal frame. The fixed disjoint interval projections commute with each relevant original summed upper cut by [AP006.14d §6](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#6-recovery-of-the-balanced-comparison) and the actual primitive products. Thus outside-band original source contributions cannot leak into this fixed readout. The actual left score test can only restrict these words further; the original left \(e_1^*\) kills label2 and fixes the left band on all others, without using it to replace a right score.

At the midpoint, active \(2+\) requires \(S_1\ge\tau_m-t_2^m\) and is in \(P(t_2^m)\subset P(t_3^-)\), killed by \(J_m\). Original active \(3+\) and \(3-\) have respective scores \(t_m-S_2\) and \(S_2-t_m\) on the true active band. Both are \(\le\Delta/50<9\Delta/200\), so neither has any admitted source on the projected product cell. The remaining three active right columns are already killed by \(e_3^*\). This proves \(T_N(I_m)=0\) for the actual pooled both-score output \(I_m\), generically and at every ordinary prime and depth, with no case of equality at the score boundary. At the high endpoint the same \(2+\) is in the earlier cut and original \(3-\) is strictly below the necessary positive cutoff on \(D_m\); only \(3+\) can contribute, and it has literal active terminal coefficient 3. Thus \(T_N(I_+)\subseteq3Y\) before ordinary reduction and with its exact finite-depth images.

### 7. The same genuine full endpoint target and the exact missing digit

Let \(\mathcal T:Y\to\) full original output insert the literal active coefficient \(b_3\), literal right filler coefficients \(b_2\), and original left \(e_1\) on every slot. The physical band factors are unchanged. This full target is primitive, since these tensor coefficients have a unit coordinate and the bands are primitive; \(T_N\mathcal T v=3v\). In both endpoint lifts take original \(2+\) fillers and left label1 on all slots. Left label1 passes each true full left test on \(L\) since \(Y+A_j+c_j\ge3\sigma\) on the band and the true \(\alpha_L<1.75\sigma\). This holds for every active replacement tag.

At the high endpoint the original active \(3+\) itself gives \(b_3z\) for \(z\in D_m\). Its true right score \(t_3^+-S_2\ge12\Delta/25\) exceeds the upper cutoff \(133\Delta/600\); thus the whole target has an ordinary actual original lift. At the low endpoint take the actual original strict inverse of \(b_3z=(z,0,3z)\). With the literal old \(p=\pi_1 z\) projecting to \(P(t_1)\) along \(R(t_1)\), and the actual low terminal \(Q(t_3^-)\) containing \(D_m\), it is exactly
\[
          (-3p,\ z-p,\ 6p,\ 0,\ -2p,\ 3z)
\]
in the six original name order. Substitution into the original three synthesis rows gives \(y_1=z,y_2=0,y_3=3z\). Its components are integral: \(p\in P(t_1)\subset P(t_2^-)\subset P(t_3^-)\), \(z-p\in R(t_1)\), and \(z\in Q(t_3^-)\). In particular all used original low grades are nonnegative, so they pass the genuine active low cutoff \(\tau_-<0\) with the same original filler. No division at 3, saturation, receiving-clock score, or new left name is used.

Writing \(I_-,I_m,I_+\) for the actual full original unpadded both-score images, it follows that \(\mathcal T Y\subset I_-\cap I_+\). This is a true integration of different ordinary original preimages of the SAME full row, not independent scalar projected attainments. On the single fixed detector the exact readings are
\[
        T_N(I_-\cap I_+)=3Y,\qquad
        T_N(I_-\cap I_m\cap I_+)=0 .
\]
Indeed the high upper from §6 and the common literal full target give both sides of the endpoint equality; adding the midpoint bounds the readout by its zero actual image. These equalities hold after ordinary reduction of the respective full-carrier meets. They are not an assumed interchange of output maps and meet (or an assertion for fresh intersections of arbitrary reduced images). The same zero applies to a larger subfamily containing the midpoint. This shows an actual endpoint pair can have a common output target, yet the third actual reading destroys it. It does not assert the logically impossible claim that all three pairwise OUTPUT meets contain the same full target while the three-way OUTPUT meet does not, nor assert a new endpoint failure for intersections of common literal source words.

The primitive scalar band \(Y\) has positive rank for each fixed \(N\). At \(p,h\) the exact decrease in absolute ordinary readout length after adding the midpoint is
\[
                         r(Y)\,(h-v_p(3))_+ .
\]
Thus \(p=3,h=1\) already makes this particular terminal digit invisible, \(h\ge2\) has a definite loss there, and every other prime loses the entire \(hr(Y)\). This is a statement on the actual named terminal readout, not an asserted complete Smith list for the ambient full output or a positive normalized loss on its full carrier.

Finally for a supplied faithful common inherited physical norm, every nonzero \(y=\mathcal T v\) has finite admitted endpoint lifts but has **no exact real midpoint lift**, since \(T_Ny=3v\ne0\). If its norm as a map is bounded in that supplied metric then distance from the midpoint actual span is at least \(\|3v\|/\|T_N\|\). No metric is changed, and no estimate for relative least volume on the common surviving part or numerical price payment is inferred. This complements a uniform common-lift regime on an *early* retained substrip of the same sweep.
