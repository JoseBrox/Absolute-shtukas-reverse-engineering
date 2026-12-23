# A supporting profile on the moving-band side of the critical slope

Keep the original right columns \(b_1=(1,2,0)^t,b_2=(1,1,1)^t,b_3=(1,0,3)^t\) and \(e_1,e_2,e_3\) of [the critical-slope calculation](the-prime-seven-rate-at-a-critical-endpoint-slope.md). Let \(d=t_2-t_1\) and \(e=t_3-t_2\). The plus right scores are \(S_1+t_j\), the minus scores \(S_3-t_j\) for \(j=1,2\) and \(S_2-t_3\) for \(j=3\). On the separate left support the low scores are \((S_1+U,S_2-U,S_3-V,S_1+V)\). Both companions of pair 1 have the shifts \((d/2,d/2,0,d)\), hence center \(d/2\) and centered aperture \((U,V+d/2)\). Assume \(U>V+d/2\) and \(V>0\). Keep \(q_{2+}=7\) and \(q_r=2\) otherwise in \(C(q_r)=(e_1,e_2,e_1+e_2,e_1+q_re_2)\).

**Theorem.** For \(w_0=\max(1/2,d/(t_3-t_1))<w<1\), the normalized generic output integral \(\psi(u,v,\beta)=J(B;uX+vY+\beta)/6\), with \(X,Y\) the unscaled original scores, is jointly differentiable at \((w,1,0)\), in both scales and all 24 independent label shifts. Its derivatives are the original endpoint score integrals and the label ranks of one moving section, divided by six.

## 1. Literal moving carriers

Use the [original right section](sharp-score-transport-in-a-three-pair-cycle.md#2-a-rank-three-primitive-right-section), with pieces \(P_1,H_{12},H_{23},Q_3\) and active triples \(+++,-++,--+,---\). For the first two bottom minus labels their actual domain is \(R_3=\{S_3\ge t_3\}\), not \(Q_3=\{S_2\ge t_3\}\). Write \(w'=u/v\) for nearby positive scales. The variable \(x\) on the first three bands is \(S_1\) in the \(S_1,S_3\) frame.

| Physical piece | Inactive high source \(a\) | Designated low receiver \(r\); gain \(g=X_r-X_a\) |
|---|---|---|
| \(P_1\) | \(1-\): \(e_1=-3b_1+6b_2-2b_3\) | \(2+\); \(d+2z,\ z=x+t_1\ge0\) |
| \(H_{12}\) | \(1+\): \(b_1=-e_1/3+2b_2-2b_3/3\) | \(2+\); \(d\) |
| \(H_{23}\) | \(1+\): \(b_1=e_1+2e_2\) | \(2-\); \(d+2z,\ z=-x-t_2\in[0,e]\) |
| Actual \(R_3\) | \(1+\): \(b_1=e_1+2e_2\) on the two original \(R_3\) graphs | \(2-\); \(\ge d+2e\) |

In the first two rows the other low component is \(3+\) with gain at least \(t_3-t_1\); the last two rows have no such component. In all four the high component uses the opposite label of pair 1 and gains \(2(-X_a)\). The bottom expansion does not enter the third minus label.

Set \(\delta=d-w'g\). Repair only where \(\delta>0\), on all \(H_{12}\) and on the two edge bands \(0\le z<d(1-w')/(2w')<e/2\). On the left write \(s=S_1\) in the \(S_1,S_3\) frame, \(P'_V=\{s\ge -V\}\), \(H_L=\{-U\le s<-V\}\) and \(B_\delta=\{-V-\delta/2<s<-V\}\). Replace \((r,4)\) on \(P'_V\) and \((r,3)\) on \(B_\delta\) by \((a,4)\), retaining \((r,1)\). These additions are outside the incoming right-positive domains, and the two \(1+\) additions are on disjoint original right bands. Interpret the moving domain by actual rectangle cuts on disjoint supports and rank completion.

The incoming effective left score after deducting the right deficit is \(s+V+\delta\). Incoming minus nominal is \(\delta\) on \(P'_V\) and by \(2(s+V)+\delta\) on \(H_L\), in unscaled left-score units; multiply by \(v\) for the total-score difference. The retained label 1 beats the incoming offer by \(U-V-\delta>0\), uniformly since \(\delta\le d(1-w')<d/2\). Below \(P_U\), the incoming effective score is strictly below the low center and the nominal section at the center fills.

## 2. Stability with all label shifts

Take \(w'\) in a compact subinterval of \((w_0,1)\), \(v>0\) near 1. Let \(A_\beta(t)\) and \(F_\beta(t)\) be the entire flag and the moving section, graded by \(uX+vY+\beta\). The carriers depend on \(w'\), not on \(\beta\). For \(\epsilon=\|\beta\|_\infty\), take a fixed-in-\(t\) exceptional sum \(K_\epsilon\): source images in \(O(\epsilon)\) strips at original right zeros and original left centers; full physical coefficients on the pair-1 switch strips where needed for the fourth-label moves; full coefficients on \(|\delta|\le C\epsilon\) in the edge bands and on \(|2(s+V)+\delta(x)|\le C\epsilon\) in the indicated right sectors and \(H_L\). The constant \(\delta\) on \(H_{12}\) stays away from zero. The first strips use original one-score Gaussian density bounds, including \(S_2\) for that label. In the edge strips \(\delta'(z)=-2w'\); in the moving left slabs use disjoint rectangles and the bounded left \(S_1\) density. Thus \(r(K_\epsilon)=O(\epsilon)\) uniformly; no joint scalar score grid is used.

Outside these strips, a reserve greater than \(2\epsilon\) pays any label shifts. An active-right offer below its left center uses the nominal section that fills there. An inactive low right offer uses the genuine nominal right section, whose receiving scores are nonnegative, so the away-from-zero margin pays the shifts. Its low generic left flag is contained in the high flag at the same grade by the nonnegative additions. Within either profile changing nonzero \(q_r\) leaves the generic flag unchanged since the fourth column changes through label 1 on nested \(S_1\) cuts. This also handles a \(3-\) source without reading \(S_2\) on \(R_3\). High inactive labels \(1,2,3\) have delays \(d/2,d/2,0\) toward a low component; \(v(w'd-d/2)>0\) pays them. The high companion has reserve \(2u(-X_a)\). For high label 4, the other low \(3+\) or bottom \(2-\) has reserve \(v(w'(t_3-t_1)-d)>0\), since \(d\) bounds the generic high-to-low delay. Only the designated low component can compete.

For a displaced nominal receiver offer, on \(P'_V\) use \(c_4(q_r)=(q_r/2)c_4(2)+(1-q_r/2)e_1\), and on \(B_\delta\) use \(c_3=(c_4(2)+e_1)/2\). Obtain the \(c_4(2)\) term from the actual incoming column restricted to that carrier, subtracting its other right components with the unchanged high and, where present, \(3+\) witnesses on the same slice. Their margins were verified above; exceptional switch strips have already been included with full physical coefficients. The pivot and winning grade have the required reserves off the crossing slabs. On the other side the reverse identities express the losing incoming direction using the retained offer and pivot, which need only be above the incoming grade there. Below \(P_U\) the filled nominal section at the center suffices, with any displaced witnesses converted by the same bridge. The reduction has no cycle because purification uses unchanged receivers. All divisions are generic, not identities after reduction at 2 or 3.

The comparisons on actual per-label rectangle grids, with spare margins outside the strips, pass to the indicated inclusions by refinement and rank completion. At zero shifts they give \(A_0=F_0\) up to rank-zero boundaries. The selected domains have total rank six because each disjoint replacement preserves rank. The selected map is generically onto because the flag fills, hence generically an isomorphism. Consequently the integral of \(F_\beta\) is the sum of its carrier score integrals. Literal restriction and the same-grade comparisons give
\[
F_\beta(t)\subset A_\beta(t)\subset(F_\beta(t)+K_\epsilon)\cap F_\beta(t-2\epsilon),
\]
where the second component follows from \(A_\beta(t)\subset A_0(t-\epsilon)=F_0(t-\epsilon)\). Modularity bounds excess rank by \(r(K_\epsilon\cap F_\beta(t-2\epsilon))-r(K_\epsilon\cap F_\beta(t))\). Integration bounds the excess by \(2\epsilon r(K_\epsilon)=O(\epsilon^2)\).

## 3. Derivatives and the exact-count orbit

Write \(\nu\) for the applicable primitive right score measure and \(\mu_L\) for the left \(S_1\) marginal. For each of the first three rows take \(D=\{\delta>0\}\) inside its physical piece and set \(a_V=\mu_L(P'_V)\), \(m_4=a_V\nu(D)\), \(m_3=\int_D\mu_L(B_{\delta(x)})\,d\nu(x)\). With \(\mathbf e_j\) denoting the original label axes, the shift profile is
\[
\rho=\rho^0+\tfrac16\sum_{\text{three rows}}
 [m_4(\mathbf e_{a4}-\mathbf e_{r4})+m_3(\mathbf e_{a4}-\mathbf e_{r3})].
\]
The nominal \(\rho^0\) is the original right and companion-left domain rank product divided by six. The nominal left ranks are \((a_U,1-a_U,1-a_{v_r},a_{v_r})\), with \(a_\xi=\Pr(S_1\ge-\xi)\), \(v_r=V+d/2\) on pair 1 and \(V\) otherwise. All retained masses are actual selected-domain ranks divided by six, summing to one.

The unshifted gain over the nominal affine section is
\[
 \tfrac v6\sum\int A_+\bigl(d-(u/v)g(x)\bigr)\,d\nu(x).
\]
Here
\[
 A_+(\delta)=
 \begin{cases}
 a_V\delta+\displaystyle\int_{B_\delta}(2(s+V)+\delta)\,d\mu_L(s), & \delta>0,\\
 0, & \delta\le0 .
 \end{cases}
\]
On the positive branch the integrand vanishes at the moving lower endpoint, so \(A_+'(\delta)=a_V+\mu_L(B_\delta)\). The right crossings have rank zero and \(g\) is bounded wherever repair can be locally active. The two scale derivative changes from the nominal values are therefore
\[
\begin{aligned}
\Delta\partial_u\psi&=-\tfrac16\sum\int_D g(x)[a_V+\mu_L(B_{\delta(x)})]\,d\nu(x),\\
\Delta\partial_v\psi&=\tfrac16\sum\int_D\left[d a_V+
 \int_{B_{\delta(x)}}(d+2(s+V))\,d\mu_L(s)\right]\,d\nu(x).
\end{aligned}
\]
These are the two original score differences on each moved carrier. Label masses vary continuously in \(w'\) by the strip bounds. The scale derivatives, that continuity, and the uniform quadratic comparison in §2 give the joint derivative. For [AP-007.24c §4](rectangular-cuts-at-one-supporting-direction.md#4-a-single-permutation-orbit-of-input-conditions) use the contributions \(wX,Y\), so its means at \((w,1,0)\) are \(w\partial_u\psi,\partial_v\psi\).

This identifies the recentered orbit whose normalized depth limit agrees at every fixed prime with its summed-cut limit. The explicit \(7\)-adic value comes from the separate critical-slope calculation. A [change of selected raw image](literal-moving-bands-raw-control.md), including at dyadic depth in an individual cell, does not contradict joint differentiability. A compatible primitive diagonal catalogue for the desired row projections and a weighted Gram estimate paying the raw losses on those same projections are further requirements. No such uniform chart is asserted here.
