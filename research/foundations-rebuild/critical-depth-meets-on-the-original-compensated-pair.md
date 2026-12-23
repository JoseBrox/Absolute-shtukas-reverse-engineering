# Critical-depth meets on the original compensated pair

Two strict readings of one marked array can have the same uncapped prime mean, different individual depth laws and a further loss in their ordinary meet. For one original \(3\)-adic pair we determine that meet at every finite depth and its full critical-window limit. On the **same pair**, the actual windows with both original score tests have the same leading rate but not the strict square-root correction.

## 1. The original pair and a common ambient chart

Use the [nonfactorized prime aperture](ordinary-clocks-on-a-nonfactorized-prime-aperture.md#3-strict-finite-and-late-depth-benchmarks), with fixed \(q=(2,3,7,2,3,7)\) in original pairwise plus/minus order. Put \(u=1/48000\). The right masses \(a_1=2/3,a_3=5/6\) and upper left masses \((408,404,400)/480\) stay fixed. Only the middle right mass changes from \(3/4\) to \(3/4+u\), and the corresponding three central left masses change from \(v=2/3\) to
\[
 \left(v+L,\ v-\frac{24u}{31+36u},\ v-K\right),\qquad
 L=\frac{40u}{31+36u},\quad K=\frac{16u}{31+36u}.
\]
These are the two original separately supporting readings. Work at \(3\), with full target \(X_N\) of rank \(M=6^N\), common strict mean \(\mu=5/27\), and ambient cap
\[
                  C_h(B)=hM-\ell_3((B+3^hX_N)/3^hX_N).
\]
Write \(S_0,S_u\) for the one-slot original strict images.

Refine the original right paths at the two actual middle thresholds. On the swept primitive band \(D=P_{t_2^{(u)}}\cap R_{t_2^{(0)}}\), the actual triple changes from \((e_1,e_2,b_3)\) to \((e_1,b_2,b_3)\), where \(b_2=e_1+e_2+e_3,\ b_3=e_1+3e_3\) are the original plus columns. Off \(D\) the triples do not change. The terminal is **fixed in this pair**: its original \(R_{t_3}\) graph on the minus-1/2 rows can be cleared by one integral shear on those rows, identity on earlier bands. This uses the genuine common graph and retains the actual \(Q_{t_3}\) minus-3 source. On the separate left carrier use the original \(q\)-independent [upper-axis chart](ordinary-comparisons-on-a-native-four-parameter-box.md#2-the-actual-upper-graph-and-both-charged-axes) with both earlier and transverse upper axes and its triangular graph correction. It commutes with the right shear. No original source is replaced by its receiving coordinate.

The only potentially 3-paid names in the middle blocks are \(1-,3+\), the two columns \(e_1,b_3\). Write \(i,j\) for their paid bits. Put \(d=(408-400)/480=1/60\) and \(\nu=v-d=13/20\). The left primitive axes have the following transition ranks:
\[
\begin{array}{c|c@{\qquad}c|c}
\text{old to new}&\text{rank}&\text{old to new}&\text{rank}\\ \hline
00\to00&2-\nu-2d-L&11\to11&\nu-K\\
11\to10&K&00\to10&L\\
10\to10&d&01\to01&d
\end{array}
\]
Indeed the two names use opposite paid axes on the upper strips of width \(d\), while the paid central sets are nested. The third central mass falls by \(K\), and the first rises by \(L\). The pair-2 left mark only refines these atoms since its original \(q\)'s are 3-units. In particular there is no \(01\to10\) transition here.

To obtain **ambient** coordinates, put \(t=b_2-e_2=e_1+e_3\). In the \(e_1,e_3\) plane let \(W_{ij}=\langle3^ie_1,3^jb_3\rangle\). In the \(3\)-local unit basis \((t,b_3)\), the states \(00,10,11\) have powers \((3,1),(9,1),(9,3)\), respectively. The same three pairs hold for \(00,01,11\) in the basis \((t,e_1)\). For instance \(3t-b_3=2e_1\) and \(9t-3b_3=6e_1\); division by 2 is a unit operation at 3. Choose \(c'=e_1\) on the unchanged \(01\) state and \(c'=b_3\) otherwise. Every transition above has its two planes diagonal in \((t,c')\).

On \(D\), the common ambient basis is \((e_2,b_2,c')\). Since \(b_2=e_2+t\), the old and new axis exponents are
\[
\begin{gathered}
               (0,r_0,s_0),\qquad (r_1,0,s_1),\\
 r_\ell=1+\max(i_\ell,j_\ell),\qquad s_\ell=i_\ell j_\ell.
\end{gathered}
\]
On each unchanged middle band use \((e_2,t,c')\) or \((b_2,t,c')\) according to its original unscaled third column. Both exponent lists then have the form \((0,r_\ell,s_\ell)\). On the top and terminal bands the unchanged original right triples are 3-units and give their own literal common bases; scaling either present paid name is diagonal there. Thus the same ambient basis for both images has been proved on every genuine primitive atom of this pair. It is not a relative Smith basis used as an ambient one, an orthonormal chart, or a chart for the varying-terminal family.

## 2. A joint law and the exact ordinary cap

Weight the right pieces (top, upper middle, swept, lower middle, bottom) by \((2/3,1/12,u,1/12-u,1/6)\). Multiply each by the actual transition rank on the left and by \(1/6\) for each of the corresponding three axes. The resulting joint exponent law of \((Z_0,Z_u)\) is
\[
 P_{ij}=\frac{1}{2142771840000}
 \begin{pmatrix}
 1786618743640&11396037&5084323\\
 12996237&315449035963&1599800\\
 5084123&0&40667899877
 \end{pmatrix}_{ij}.
\]
Here the row refers to the old reading, and both marginal means are \(\mu\). The [exact replays](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/critical-depth-ordinary-meets) check this table from actual original generators and separately against ordinary product Hermite forms.

Put \(P(s,t)=\sum_{a,b}P_{ab}s^at^b\) and
\[
\begin{gathered}
 Q_N(i,j)=[s^it^j]P(s,t)^N,\qquad Q_0(0,0)=1,\\
 Q_{N+1}(i,j)=\sum_{a,b}P_{ab}Q_N(i-a,j-b).
\end{gathered}
\]
The independence here is over disjoint physical slots, not between the two readings of one slot. On the genuine disjoint products of the common primitive axes, an ordinary intersection takes the maximum of the two summed exponents **before reduction**. For \(J_N^{\rm str}=S_0^{[N]}\cap S_u^{[N]}\) this proves
\[
 \boxed{\quad C_h(J_N^{\rm str})
       =M\sum_{i,j}Q_N(i,j)\min(h,\max(i,j)).\quad}                       \tag{1}
\]
For example, the normalized one-slot caps at depths 1 and 2 are
\[
 \frac{8903827409}{53569296000},\qquad \frac{44092529387}{238085760000}.
\]
The two own Smith lists and the relative list are only row, column and difference-diagonal sums of the joint table, so they do not supply (1). At \(h\ge2N\) formula (1) recovers the original late strict comparison
\[
 NM\mu+\tfrac M2\mathbb E\left|\sum_i(Z_{u,i}-Z_{0,i})\right|.
\]

For this specific chart, the ordinary meet reduced afterward equals the fresh intersection **of the already reduced strict images**, since clipping commutes with the maximum on a common axis. This is not a general rule for reductions or modular relation kernels. A nearby native scope check uses the original readings at \(-u,+u\) instead. On a stable \(H_{12}\) and central strip
\[
              \left(v-\frac{16u}{31+36u},\
                         v+\frac{16u}{31-36u}\right)
\]
the bits genuinely switch \(01\to10\). Split off the unchanged original unit \(b_2\) line. The two plane images are \(\langle e_1,9e_3\rangle\) and \(\langle e_1+3e_3,9e_3\rangle\). Both reduce to the same line, whereas their ordinary plane meet \(\langle3e_1,9e_3\rangle\) reduces to zero. On this positive-rank block the three-row depth-one caps are therefore 2 for the reduced ordinary meet and 1 for the fresh intersection. This tests the scope of the strict \(0\)-to-\(u\) chart; it makes no claim about actual score images.

## 3. The strict critical window

Set \(h_N(c)=\lfloor N\mu+c\sqrt N\rfloor\) for fixed real \(c\), and let \(G=(G_0,G_u)\) be centered normal with covariance matrix \(\Sigma\) of the joint one-slot law. Write \(\sigma_0^2,\sigma_u^2\) for the two marginal variances and \(\sigma_D^2\) for the variance of \(Z_u-Z_0\). Exactly,
\[
\begin{aligned}
 \sigma_0^2&=5507/29160,&
 \sigma_u^2&=682889921/3615927480,\\
 \sigma_D^2&=33332929/1071385920000,&
 \Sigma_{0u}&=10925295546917/57854839680000 .
\end{aligned}
\]
The matrix is positive definite because the law assigns positive weight to the noncollinear pairs \((0,0),(0,1),(1,0)\). The multivariate central limit theorem applied to (1) yields
\[
\begin{aligned}
 \lim_{N\to\infty}
 \frac{C_{h_N(c)}(J_N^{\rm str})-NM\mu}{M\sqrt N}
   &=\mathbb E\min(c,\max(G_0,G_u))\\
   &=c-\int_{-\infty}^{c}\!
       \Phi_2(t/\sigma_0,t/\sigma_u;\rho)\,dt, 
\end{aligned}                                                         \tag{2}
\]
where \(\rho=\Sigma_{0u}/(\sigma_0\sigma_u)\) and \(\Phi_2\) is the standard bivariate normal distribution function with that correlation. The normalized sums have bounded second moments, so the linearly growing capped test is uniformly integrable. The clipped functions are 1-Lipschitz in \(c\), up to a rounding error at most \(1/\sqrt N\), giving convergence uniform on compact \(c\)-intervals.

The coefficient of the strict surcharge over either own strict cap \(s\in\{0,u\}\) is
\[
      \int_{-\infty}^{c}
       [\Phi(t/\sigma_s)-\Phi_2(t/\sigma_0,t/\sigma_u;\rho)]\,dt>0
                \quad(c\text{ finite}).
\]
The integrand is the probability that \(G_s\le t<G_{\rm other}\), strictly positive by nondegeneracy. At \(c=0\) the coefficient in (2) simplifies to
\[
                     \frac{\sigma_D-\sigma_0-\sigma_u}{2\sqrt{2\pi}} .
\]
Indeed the range of three numbers is half the sum of their three pair distances, and the centered Gaussian vector is invariant under negation. Applying this to \(0,G_0,G_u\) gives the expected positive maximum; subtract it from \(\mathbb E\max(G_0,G_u)=\sigma_D/\sqrt{2\pi}\). The surcharge over the own \(s\)-cap at \(c=0\) is consequently \((\sigma_D+\sigma_s-\sigma_{\rm other})/(2\sqrt{2\pi})\). These are **strict** asymptotics.

## 4. Alternative original sources inside the actual two-score windows

Now use the **unchanged original** two summed score tests, their own original full supporting means, and the tolerance \(\eta_N\) of the [actual windows](ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles), with \(\eta_N\to0\) and \(\eta_N\ge C_0N^{-1/8}\). Write \(J_N^{\rm act}\) for the two actual windows' ordinary meet. To find an admitted primitive source, not a new threshold test, use central source masses \(v'_j=v_j-\tau_N\) on both readings and all three pairs. Keep the original right strict inputs, upper left marks, names and coefficient maps. All selected central levels stay inside the upper levels for large \(N\), so the genuine selected strict maps still have full generic rank and are ordinarily isomorphic to their raw images. The selected masses need not solve the original compensation equations.

The mean of the **original** right score on this selected source remains \(\alpha_R\), because the right cut and left rank two for each right name are unchanged. On the left let \(g(V)=\mathbb E|S+V|\), with the original centered normal at scale \(\sigma\), and let \(\delta_j=V_j-V'_j\) in physical units. The original label 3 score on the selected \(R_{V'_j}\) is its shifted nominal score minus \(\delta_j\); label 4 on the selected \(P_{V'_j}\) is its shifted nominal score plus \(\delta_j\). Labels 1 and 2 do not change. Their mean per left row in pair \(j\), using actual selected ranks, is
\[
        c_j+\tfrac12\bigl(g(A_j)+g(V'_j)+\delta_j(2v'_j-1)\bigr).
\]
Here \(2v'_j-1=g'(V'_j)\) is the difference of the original labels 4 and 3's selected masses, not an output-coordinate score. The loss of the left mean against the original one is the following nonnegative Taylor remainder:
\[
 \tfrac12\bigl(g(V_j)-g(V'_j)-\delta_jg'(V'_j)\bigr)
     \le\frac{\delta_j^2}{4\sigma}
     \le\frac94\,\sigma\tau_N^2 .
\]
This follows from \(g''\le1/\sigma\) and the central inverse-normal slope \(<3\sigma\). Averaging over the original right names preserves the bound.

For concentration use ranks on the **selected original primitive sources with their old score functions**. The one-slot label \(r,i\) has weight \(d_r^R d_{ri}^{L\prime}/6\). Conditional on this label, each end has its own truncated original Gaussian path law on the actual selected cut; the product across ends and slots is the [disjoint primitive product](primitive-products-at-every-depth.md#1-statement). In a marginal moment bound the cut rank in the label weight cancels the normalizing denominator of that restricted law. The other end's factor is at most one. Each score's marginal is therefore a finite mixture of Gaussian restrictions with bounded shifts. In units \(\sigma\), \(\mathbb E[(1+|Y|^2)e^{t_0|Y|}]\) is uniformly bounded for some \(t_0>0\), also after centering. Taylor's bound gives \(\mathbb E e^{t(Y-\mathbb EY)}\le e^{Ct^2}\) for \(|t|\le t_0/2\). Apply Chernoff to the two unchanged summed tests separately. This does not condition on a thin common atom, or assume the alternative domains are supporting optimizers.

For score-only windows take \(\tau_N=\sqrt{\eta_N}/4\). The original left score retains more than \(3\sigma\eta_N/4\) slack, and the right retains \(\sigma\eta_N\). When original interval frequency tests of radius \(\eta_N\) are used, take \(\tau_N=\eta_N/16\) instead. Each selected frequency changes by at most \(\tau_N/6\), and the original bounded label indicators satisfy the same concentration estimate. In either case imposing all allowed original tests removes only \(O(Me^{-c_1N\eta_N^2})\) primitive rank in each alternative source. No padded exact type is covered.

In the paired ambient table the still-both-paid central rank loses \(\tau_N\), and the still-neither-paid rank gains \(\tau_N\); all other transition ranks are unchanged. The alternative strict means are both \(\mu'=\mu-7\tau_N/36\), since the combined charged original right rank is \((1-a_1)+a_3=7/6\). Their per-slot relative difference is centered and bounded by 2. Hence their uncapped ordinary meet costs at most \(NM\mu'+M\sqrt N\), by their exact paired axes and the second moment. Impose the two primitive retained cuts inside this ordinary meet: in each own alternative strict image the retained image is its intersection with the primitive lift of its retained generic image. The quotient from imposing both constraints is torsion-free with the stated small rank. The [ordinary scalar Euler bound](../intrinsic-comparison/adelic-subquotients.md#5-torsion-reduction-and-isogeny-indices) then charges at most \(h\,O(Me^{-c_1N\eta_N^2})\). The resulting ordinary subimage lies in \(J_N^{\rm act}\). Consequently
\[
\begin{aligned}
 C_h(J_N^{\rm act})
    &\le NM\mu-\tfrac7{36}NM\tau_N+M\sqrt N\\
    &\quad+O(hMe^{-c_1N\eta_N^2}).
\end{aligned}                                                         \tag{3}
\]
At \(h=h_N(c)\) this already makes the centered actual cap divided by \(M\sqrt N\) tend to \(-\infty\), since \(\sqrt N\,\tau_N\to\infty\) in either allowed window. It does not determine an actual coefficient.

## 5. The matching score-only order

Use one actual endpoint \(I\) to lower-bound the ambient cap of its subset \(J_N^{\rm act}\). In this reading widen the **old original** strict cuts by \(\sigma s\) on both ends. The primitive one-slot source gains only \(O(s)\) rank by the original densities; its added ordinary image modulo the strict image is killed by 9, so its one-slot quotient length is \(O(s)\). Both images have generic rank six. The [exact AP-007.5c product index formula](primitive-products-at-every-depth.md#1-statement), equation (3), applies to the actual primitive maps even with a generic kernel in the widened presentation. It bounds the uncapped \(N\)-slot index saving by \(O(NMs)\), and hence bounds the capped saving too.

In each original admitted word split its source in its own two frames by these widened cuts, retaining the two actual score tests. Mark the slots outside at least one widened cut. Put \(m_0=\lceil N(2\eta_N+\xi)/(\gamma s)\rceil\), \(\gamma=1/10\) the original right bump constant. More than \(m_0\) such slots, after the two original inequalities, put all those pieces in **one aggregate bumped output tail** above the strict total mean by \(N\sigma\xi\). By the original generic bump equality and the strict-source moment bound its rank is \(O(Me^{-c_2N\xi^2})\). In the other pieces use actual original strict conductor lifts on the exceptional positions and the original widened sources elsewhere. Their primitive graph products put the good image in the ordinary colon by \(3^{2m_0}\) of the widened product, before reduction. This colon saves at most \(2m_0M\) ambient capped length; adding the one aggregate tail saves at most \(h\) times its rank. No iid law for widened exponents is used.

For \(h=N\mu+O(\sqrt N)\), the own strict cap differs from \(M\min(h,N\mu)\) by at most \(M\sqrt{N\operatorname{Var}(Z)}\), since clipping is 1-Lipschitz. Thus the explicit lower comparison is
\[
\begin{aligned}
 C_h(J_N^{\rm act})\ge C_h(I)
    &\ge NM\mu-O(M\sqrt N)\\
    &\quad-O\!\left(NM\left[s+\frac{2\eta_N+\xi}{s}\right]\right)
           -O(hMe^{-c_2N\xi^2}).
\end{aligned}
\]
Take \(\xi=N^{-1/4}\), \(s=\sqrt{\eta_N+\xi}\). This bounds the actual cap below by \(NM\mu-O(NM\sqrt{\eta_N})\). Combining with (3), in the unpadded **score-only** regime,
\[
                    NM\mu-C_{h_N(c)}(J_N^{\rm act})
                          =\Theta(NM\sqrt{\eta_N}).
\]
With optional original frequency intervals we assert only the one-sided improvement (3) and its nontransfer of (2), not a matching frequency order. The \(NM\)-scale leading comparison is unchanged. No actual asymptotic coefficient, new coefficient-price theorem, or physical lift norm is asserted.

The rational replay checks all paired local bases and the exact joint recurrence through \(N=8\). The independent replay uses original finite primitive graph presentations with nonzero terminal spill and ordinary Hermite-form intersections, and checks the nearby native scope guard. Neither replay simulates actual Gaussian admission; the actual inequalities above use the original score laws analytically.
