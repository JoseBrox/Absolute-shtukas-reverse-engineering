# Paid counts and ordinary depth on the original terminal row

**AP27AY.** On the original terminal scalar row, an offer whose projected coefficient is 3 can raise the right score. The minimum number of such offers gives the exact ordinary exponent when both original tests are imposed. Its typical value is linear in the word length, with a Gaussian transition at depths within order square root of that value. At the actual worst corner of the original cube, the minimizing word on the retained score region works unchanged for every reading.

Fix one row \((e_3^*\boxtimes e_1^*)^{\otimes N}\) of the [AP27W array](ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles), not a row union. This is the score-only window, with both unchanged full-array supporting means and no lower frequencies. Length is normalized to a physical scalar row of rank one. The argument uses the original source names and coefficient coordinates, but supplies no price or physical lift metric. The row and its projected meet are distinct from the [two-coordinate filtered section](simultaneous-two-coordinate-filtered-section-on-w.md).

## 1. Literal projected names and the two genuine frames

Divide all physical scores, thresholds and means by their common normal scale \(\sigma\). Write \(t_j,A_j,V_j,c_j,\alpha_R,\alpha_L\) for the resulting dimensionless quantities within this note, so the two unchanged cut levels are \(T_e=N(\alpha_e-\eta_N)\) for \(e=R,L\). Let \(g(t)=\mathbb E|G+t|\), \(G\sim N(0,1)\). The original \(\alpha_R=(g(t_1)+g(t_2)+g(t_3))/3\); \(\alpha_L\) is the original W mean, not a projected-row mean.

The right \(e_3^*\) sends the original six columns to \((0,0,1,0,3,1)\). Its survivors \(2+,3+,3-\) have actual right scores \(X+t_2,X+t_3,-X-t_3\) in the one \(S_1,S_2\) frame, for \(X\) the true right \(S_1\) score there. In particular \(3-\) is the original \(S_2-t_3\), not the old \(S_3\) terminal or a replaced path. The left \(e_1^*\) yields scalar \(1,0,1,1\) on each actual companion, irrespective of \(q_r\) (retaining the original tag for both scores). Thus the left survivors are in the true \(S_1,S_3\) frame, with \(Y\) its \(S_1\) score. Both sides use one actual blockwise frame through the \(N\) disjoint slots; the two ends are physically disjoint. The joint scalar rule now used is for these two **compatible** frames only.

## 2. Exact finite right-only and two-score ordinary laws

Put \(m=(t_2+t_3)/2,\ d=t_3-t_2>0\). The best 3-unit right score and the best right score unrestricted in paid count are
\[
\begin{gathered}
 U(X)=\max(X+t_2,-X-t_3)=|X+m|-d/2,\\
 H(X)=\max(X+t_3,-X-t_3)=|X+t_3|.
\end{gathered}
\]
Write \(\Delta=H-U\). With \(Z=X+t_3\),
\[
 \Delta=0\ (Z\le0),\qquad \Delta=2Z\ (0<Z<d/2),\qquad
 \Delta=d\ (Z\ge d/2).
\]
Using \(3+\) once is exactly one power of 3 in the projected coefficient. For a realized right list, define \(R=T_R-\sum_{i=1}^N U(X_i)\), let \(\Delta_{(1)}\ge\cdots\ge\Delta_{(N)}\) be the decreasing list, and put
\[
 K_R=\min\{0\le k\le N:\ \textstyle\sum_{j=1}^k\Delta_{(j)}\ge R\},
\]
with value \(\infty\) for no solution. With at most \(k\) paid slots, any right word is bounded by the best unit score plus its possible individual gains; taking the \(k\) optional largest gains gives equality. A zero gain need not select the paid name. This is the exact minimum to clear the original right test, including the case \(K_R=0\).

There is also an exact finite two-score version. On each pair \(j=2,3\) the actual left label 4 is dominated by label 1, since \(A_j>V_j\). Hence keeping its right tag, the best available left score is
\[
 B_j(Y)=c_j+\max(Y+A_j,-Y-V_j).
\]
The two tags of pair 3 have the same left scores, though their original \(q_r\) need not agree. W’s companion order gives \(B_2\ge B_3\) pointwise: the label-1 shift is \(2(c_2-c_3)>0\) and the label-3 shift \(c_2-c_3-(V_2-V_3)>0\). Start with all slots choosing \(2+\), and let \(A\subseteq[N]\) denote exactly the slots using a pair-3 tag. Define
\[
 C_i=B_2(Y_i)-B_3(Y_i),\quad B=\sum_i B_2(Y_i)-T_L,\quad
 q_i=-2X_i-t_2-t_3.
\]
The choice of \(A\) is left-feasible exactly when \(\sum_{i\in A} C_i\le B\). With no paid slots in \(A\), the best right score is \(\sum_i(X_i+t_2)+\sum_{i\in A}q_i\). A paid replacement of \(3-\) by \(3+\) in \(i\in A\) changes that gain to \(d\), so the at-most-\(k\) maximum is obtained by adding the largest \(k\) values of \((d-q_i)_+\) over \(A\) (use all if fewer). Let \(K\) be the least such \(k\) for which a left-feasible \(A\) gives right score at least \(T_R\), or \(\infty\) otherwise. This is the exact two-score minimum, not a recombination of two lists that separately pass.

Indeed for each actual surviving word the two score tests are original upper cuts in the foregoing genuine frames on their own disjoint supports. For fixed \(N\) partition by the finitely many original word tests and their complements. By [AP006.14d §6](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#6-recovery-of-the-balanced-comparison) and [AP5c](primitive-products-at-every-depth.md) the common cells split literally into primitive summands at every depth, with the original Gaussian rank laws. On a cell the available scalar coefficient words generate the ideal of their minimum 3-valuation, or zero. The order-statistic and subset formulas above merely describe the Boolean unions of these actual primitive cutoff cells. Ties are harmless (the relevant original affine score equalities have zero rank). No new p-dependent predicate or simultaneous three-path scalar model was introduced.

Let \(J\) denote the fixed ordinary projected two-score image, \(J_{p,h}\) its image in the original depth-\(h\) ambient, and \(J_{\mathbb{Q}}\) its generic image. Then
\[
 \ell_{3,h}(J)=\mathbb E(h-K)_+,\qquad
 \ell_{p,h}(J)=h\Pr(K<\infty)\quad(p\ne3),\qquad
 r(J_{\mathbb{Q}})=\Pr(K<\infty).
 \tag{1}
\]
Here \((h-\infty)_+=0\). Replacing \(K\) by \(K_R\) gives the right-only formulas with the complete left carrier. For fixed original test levels, these exact laws require no asymptotic tolerance regime.

In addition to (1), the per-layer comparison is intrinsic to the ordinary images. The source of a fixed surviving word is the same primitive product of its original two score cut domains at every depth. Its reduction from depth \(h\) onto \(h-1\) is surjective, and scalar coefficient multiplication commutes with it; reducing a sum of the actual word images therefore maps \(J_{p,h}\) **onto** \(J_{p,h-1}\). The same holds for the right-only and common-left subsources below. The layer difference
\[
 \ell_{p,h}(J)-\ell_{p,h-1}(J)
   =\ell\big(J_{p,h}\cap p^{h-1}\mathcal O_h\big),\qquad J_{p,0}=0 ,
 \tag{2}
\]
is the length of the actual kernel of this reduction, and is monotone under the same-depth ordinary inclusions. This is not a new modular intersection in any source domain. Here \(\mathcal O_h\) is the genuine one-row ordinary ambient.

## 3. Preserve the unchanged second test with exponentially small error per layer

Apply the [AP27AW common left event](common-first-row-section-and-mixed-folded-transition.md#a-fixed-simultaneous-left-selector) \(L_N\), on the disjoint physical left end. Its universal selector chooses the original left 1 or 3 on whichever original right tag was actually selected. It gives the pointwise lower envelope \(\max(Y+A_3,-Y-1/2)\) for the actual uncentered score of that chosen tag and works throughout W, including tags \(2+,3+,3-\). Its expectation exceeds \(\sup_\theta\alpha_L^\theta\) by strictly more than \(89/1500\) in the chosen normalized units, and \(r(L_N)\ge1-Ce^{-cN}\) by the true iid normal law. It therefore passes the unchanged left test for every nonnegative tolerance. No independent reassignment of the actual companion is made.

For every physical \(X\) and \(Y\in L_N\), a minimizing right word can be paired to this one admissible choice of actual left indices, so \(K(X,Y)=K_R(X)\); everywhere \(K\ge K_R\). Equivalently, writing \(\mathcal R\) for the scalar right-only image, the original ordinary images contain \(\mathcal R\boxtimes L_N\) and are contained in \(\mathcal R\boxtimes(\text{full left carrier})\). The lower uses only a primitive left factor against a potentially raw right image. By (2), and also directly from (1), for \(h\ge1\)
\[
 \left|\ell_{3,h}(J)-\ell_{3,h-1}(J)-\Pr(K_R\le h-1)\right|\le Ce^{-cN}.
 \tag{3}
\]
Thus the comparison error is exponentially small **independently of \(h\)** for each successive ordinary layer; the cumulative capped error is at most \(Ch e^{-cN}\).

## 4. Uniform maximum-gain regime and the sharp actual transition

The maximum-gain atom has probability \(b_*=\Pr(X\ge-m)=\Phi(m)>a_2\). Put \(\mu_U=g(m)-d/2,\ \alpha=\alpha_R\), and
\[
 \kappa=(\alpha-\mu_U)/d,\qquad
 \kappa_\eta=\kappa-\eta_N/d,\qquad
 \tau^2=\operatorname{Var}(U)/d^2=(1+m^2-g(m)^2)/d^2.
\]
Here \(\tau>0\) uniformly on the compact cube; all means and variances are on the genuine right \(S_1,S_2\) frame, not the conditional left selection. The [AP27AW strict bound](common-first-row-section-and-mixed-folded-transition.md#certified-nontrivial-gate) \(\alpha>g(t_2)\) holds throughout W. As \(g'(t)=2\Phi(t)-1\), 
\[
 g(t_2)-\mu_U\ge d(1-a_3),\quad
 g(t_3)-\mu_U\le d a_3,\quad
 g(t_3)-\alpha\ge d(2a_2-1)/3.
\]
The first two integrate \(g'\) over half a \(d\)-interval, and the last uses \(g(t_1)\le g(t_2)\) and \(g(t_3)-g(t_2)\ge d(2a_2-1)\). Thus
\[
 1-a_3<\kappa\le a_3-(2a_2-1)/3<0.68,\qquad b_*>0.749 .
\]
In particular the required asymptotic count falls strictly inside the atom throughput throughout the **whole** W cube, not just at center. For \(0\le\eta_N\le1/100\), \(d>.28\) from AW’s original quantile brackets, so \(\kappa_\eta>0.12\) uniformly.

Let \(M_N=\#\{i:\Delta(X_i)=d\}\). Gaussian concentration for \(\sum U\) and Bernoulli concentration for \(M_N\), with a union bound and no independence between these two statistics, give \(0<R\le dM_N\) off an event \(O(e^{-cN})\), uniformly for the cube and \(0\le\eta_N\le1/100\). For example require \(|\sum U-N\mu_U|\le .01 N\inf_\theta d\) and \(|M_N-Nb_*|\le .01N\); the displayed constant margins apply. On that set
\[
 K_R=\left\lceil R/d\right\rceil,\qquad
 R/d=N\kappa_\eta-\frac1d\sum_i(U(X_i)-\mu_U).
 \tag{4}
\]
For \(h\ge1\), the integer layer condition here is \(R/d\le h-1\), not \(R/d<h\) in the normal centering. Together with (3), the iid [Berry–Esseen theorem](https://doi.org/10.1090/S0002-9947-1941-0003498-3) gives uniformly in integer \(h\), cube and \(0\le\eta_N\le1/100\),
\[
 \ell_{3,h}(J)-\ell_{3,h-1}(J)
  =\Phi\!\left(\frac{h-1-N\kappa_\eta}{\sqrt N\,\tau}\right)
    +O(N^{-1/2}).
 \tag{5}
\]
All centered third absolute moments of \(U/d\) are uniformly bounded, and the variance has the uniform positive lower bound stated above. For \(h-N\kappa_\eta\le-\epsilon N\), a fixed \(\epsilon>0\), the left side in (5) and \(\ell_{3,h}(J)/h\) are instead exponentially small by the same concentration and the exponentially small exceptional event. The opposite upper-layer tail is exponentially small on the corresponding positive side.

At critical depth \(h=N\kappa_\eta+s_N\sqrt N\) with \(s_N\) bounded (use the actual integer \(h\); the rounding error in \(s_N\) is \(O(N^{-1/2})\)),
\[
 \frac{\ell_{3,h}(J)}{\sqrt N}
  =s_N\Phi(s_N/\tau)+\tau\phi(s_N/\tau)+o(1).
 \tag{6}
\]
Equivalently the deficiency \(h-\ell_{3,h}(J)=N\kappa_\eta+\sqrt N\{s_N(1-\Phi(s_N/\tau))-\tau\phi(s_N/\tau)\}+o(\sqrt N)\). To prove (6), replace \(K\) by (4) off the exceptional right and left sets, at cumulative cost \(O(h e^{-cN})\). Drop the ceiling at cost at most one. The normalized centered sum converges to its centered normal, with bounded second moments giving uniform integrability of its positive parts. This works uniformly on the compact cube and bounded \(s_N\): take subsequences of the parameters and \(s_N\), use the uniform Berry–Esseen bound at the limiting positive variance and the same uniform second-moment bound. The Gaussian formula is the integral of a positive part, not an independence approximation for left and right labels.

For \(h/N\) bounded below by a positive constant, (1)–(4) also give
\[
 \frac{\ell_{3,h}(J)}h
  =\big(1-N\kappa_\eta/h\big)_+ +O(\sqrt N/h)+O(e^{-cN}),
\]
by the 1-Lipschitz positive part, the bounded second moment of the centered sum and the one-digit rounding. In particular the normalized 3-slope is \(\kappa\) at vanishing tolerance, with the actual retained shift \(-\eta_N/d\) at critical scale. This normalized estimate for positive depth-to-length ratio does not equate any fixed-\(N\) uncapped index with \(N\kappa\).

At other primes (including 2) every nonzero scalar coefficient is a unit. The unrestricted right envelope \(H\) has mean \(g(t_3)>\alpha\) with uniform margin \(\ge d(2a_2-1)/3\); hence \(K_R<\infty\) with exponentially high probability by the true right cut law. Apply the same left event to (1). Thus \(r(J_{\mathbb{Q}})=1-O(e^{-cN})\) and \(\ell_{p,h}(J)/h=1-O(e^{-cN})\) for every \(p\ne3,h\ge1\), uniformly. Exact full rank is not asserted: the fixed band \(|X+t_3|\le1/10\) in all slots has positive probability and makes \(H\le1/10\) there, failing the unchanged right cut for these tolerances. This explicitly precludes a full-rank uncapped-index assertion for finite \(N\).

## 5. The same minimizing original word at the worst corner

Write \(b=1/48000\) for the W parameter radius. The actual corner \(\theta_*=(x,u,z)=(b,-b,b)\) has \(t_1,t_3\) maximal and \(t_2\) minimal. We need the following stronger coupon count bound to use **the identical words** across readings. The original brackets from AP27AW give
\[
\begin{gathered}
 .43<t_1<.44,\quad .66<t_2<.68,\quad .96<t_3<.98,\\
 .81<m<.83,\quad .28<d<.32,\quad .78<\Phi(m)<.80 .
\end{gathered}
\]
The last probability bounds follow by bounding the alternating Taylor integral of \(e^{-s^2/2}\) at \(.81,.83\) with \(199/500<\phi(0)<399/1000\). The W quantile masses give \(g'(t_1)>.33,\ .49<g'(t_2)<.51,\ .66<g'(t_3)<.67\), and \(0<g''<.8\). Thus \(g(m)-g(t_1)>.33\cdot .22+.49\cdot .14=.1412\), while \(g(t_2)+g(t_3)-2g(m)\le .2d^2\) by the two-endpoint Jensen bound. These give \(\alpha-g(m)<-.04\) and \(\kappa<3/8\). Conversely \(g(m)-g(t_1)<.67(.83-.43)=.268\), whence \(\alpha-\mu_U\ge d/2-(g(m)-g(t_1))/3>.05\).

At the corner use the primitive right event \(G_*\) defined by
\[
  .77N\le M_N\le .81N,\qquad
  \left|\sum_i U(X_i)-N\mu_U\right|\le N/500 .
\]
Its omitted rank is at most \(2e^{-N/5000}+2e^{-N/500000}\) by binomial and Gaussian concentration, respectively. As before it is a finite collection of original same-frame cells: select the unit maximizer before reading the corresponding affine summed cut. On \(G_*\), for \(N\ge200\) and \(\eta_N\ge0\), the exact minimum satisfies
\[
 k=K_R^{\theta_*}\le(3/8+1/140+1/200)N<.39N .
\]
There are enough maximum-gain positions. Use the original \(3+\) on the first \(k\) of those positions in a fixed order, \(2+\) on the remaining maximum-gain positions, and the original \(3-\) elsewhere. This is one original minimizing word on each primitive right cell, not a new scalar label.

Keep that word and original cell fixed when varying the reading. Put \(n_2=M_N-k\) and \(n_-=N-M_N\). On this event \(n_2\ge .38N,\ n_-\ge .19N,\ k-n_-\le .20N\). The reading-dependent part of the word’s right score minus the full original right cutoff is
\[
 n_2t_2+(k-n_-)t_3-N[g(t_1)+g(t_2)+g(t_3)]/3 .
\]
Its partials are strictly negative in \(t_1\), positive in \(t_2\), and negative in \(t_3\): use \(-Ng'(t_1)/3<0\), \(.38N-.51N/3>0\), \(.20N-.66N/3<0\). Hence the corner is literally the worst reading for **this same word**. The unchanged left test is met on the common \(L_N\) by selecting the same original left labels in every reading on those actual tags. If only \(t_2\) varies with \(t_1,t_3\) fixed, its smallest original \(t_2\) reading plays the same role.

Let \(\pi\) be the actual scalar projection, \(I_\theta\) the unprojected actual ordinary image, and \(E=G_*\boxtimes L_N\). On each retained original score cell, insert the tensor of those same original coefficient columns into the original unprojected carrier. It lies in every \(I_\theta\) and projects to multiplication by \(3^k\) on that cell, not to an ordinary unit at 3 when \(k>0\). Let \(U_*\) denote the exact corner right-only scalar coupon lattice times the full left carrier. For a finite family containing the corner, we get ordinary containments
\[
 U_*|_E\ \subseteq\ \pi\Big(\bigcap_\theta I_\theta\Big)
      \ \subseteq\ \bigcap_\theta\pi(I_\theta)\ \subseteq\ U_* .
\]
Here \(U_*|_E\) is the literal split restriction. Thus the two row images agree with the exact corner count on \(E\). Their length difference is at most \(h(2e^{-N/5000}+2e^{-N/500000}+Ce^{-cN})\) at depth \(h\) and the difference of their successive ordinary layer lengths is bounded by the same estimate without \(h\), by (2) applied to reductions of these fixed ordinary images. In particular (5)–(6) transfer at this corner. This is not a commutation assertion for reducing an ordinary meet. For any finite family, even without the corner, the ordinary meet of the **separately projected** images has the maximum of the actual both-score minima on the common same-frame refinement, by intersection of the scalar ideals there. That identity does not supply common original lifts when the family lacks the corner.

For small tolerances the first layer at 3 in the original corner comparison is exponentially small, not zero. On the bulk \(k\ge1\) if \(\eta_N\le1/25\), by the mean gap \(>.05\) and sample error \(\le1/500\). For a nonzero common first-layer lower, use the ONE original word consisting of \(2+\) and its original left label 1 in every slot. On the primitive product of the original upper cuts \(X\ge1/2,\ Y\ge1/2\) it has right and left scores \(>1.16\) and \(>1.45\) per slot throughout W. The old means are respectively less than
\[
 .8+.4(.44^2+.68^2+.98^2)/3<1.02,\qquad
 .8+.4(1.2^2+.5^2)/2+1/15<1.205 ,
\]
using \(g(0)<.8\), \(g''<.8\) and the W upper/central bounds. This one actual word gives an ordinary unit lift on a region of rank \((1-\Phi(.5))^{2N}>0\) at every prime in the projection of the original common image. Neither estimate purports to give a sharp large-deviation exponent.

The conclusions are for the prescribed scalar row of the unchanged W scores. They supply no projection–meet interchange on the full lattice, no fixed metric or projected-price claim, and no union of scalar row results.

## Exact finite controls

The [standalone replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-terminal-row-paid-count/README.md) independently enumerates the literal original coefficient words on 40 deterministic integer-score fibers. It checks 2,330 two-cut screens (828 where the second test changes the paid minimum or makes it absent), 42,120 prime/depth layer checks, and 1,165 paired scalar meets. All exact paid counts zero through four and infeasibility occur. A second exact rational verifier checks the original quantile brackets, the analytic worst-corner sign bounds, 8,160 right-only minima, 97,920 prime/depth caps and 6,048 saturated-word selections. The controls verify the literal labels, the two-cut subset formula and ordinary coefficient-ideal algebra; they are not Gaussian rank computations or substitutes for the proof of the common original lift.
