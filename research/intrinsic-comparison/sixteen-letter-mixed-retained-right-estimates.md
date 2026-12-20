# Actual adjacent four-cut positivity for low quarter first thresholds, with no bound on the two second cuts

**Theorem.** On the original ++-- word, quarter edge 12 and adjacent mixed edge 13, with the original native quarter conditional reverse rank and precisely the public installed mixed retention/coupling, the actual auxiliary-minus-literal four-cut count is strictly positive at every finite
\[
 t\le-1/4,\qquad s\in\mathbb R,\qquad e\ge1/36,
\]
with any finite \(d\). In particular all \(d>e\ge1/36\) are covered and both second cutoffs are genuinely active there. This is a whole unbounded second-cut strip, not a cell selection; it adds all the still-central quarter-first thresholds \(-5<t\le-1/4\) in the stated region. The proof uses the actual mixed retained-right threshold and its law above that threshold. It does not settle the \(t>-1/4\) central problem, arbitrary extra columns, or arbitrary discretizations. The same finite nested carrier source and conditional rank are retained.

See the [original adjacent law](sixteen-letter-adjacent-quarter-mixed-joint-cuts.md), [native retained sets](sixteen-letter-native-right-and-thick-left-retention.md), [explicit tail seams](sixteen-letter-four-cell-explicit-tail-seams.md), and [single-crossing reduction](sixteen-letter-mixed-central-threshold-reduction.md). The [pointwise refinement](sixteen-letter-mixed-positive-quarter-strip.md) extends the stated first-score bound to $1/6$.

## A uniform lower profile on each actual positive mixed second-score column

Write \(Y=y\) for that second score, \(q(y)=2\overline\Phi(y)\) for \(y>0\), \(n_y(u)=\phi_\tau(u-\rho y)\), and \(B(u)=\overline\Phi(\rho u/\tau)\). Put \(R=171/50\) and denote by \(m_s(y)\) the actual installed conditional first upper tail. At \(s\ge R\), it is exactly the accepted native mixed conditional upper tail, not the residual product.

Use the actual native upper allocation and abbreviate
\[
 \alpha(u,y)=\min(1,u^2y),\qquad b(u)=4K(u)\phi(u)/Z(u)\quad(u\ge5),\qquad
 B_\infty=\int_5^\infty b(u)\,du.
\]
For \(y>0\) the high positive conditional mixed density, divided by its native column mass, is \((1-\alpha)n_y/q+\alpha b\). Define its excess above the fully saturated high density and the forced low-tail mass by
\[
 \delta(y)=\int_{u\ge5}(1-\alpha(u,y))[n_y(u)/q(y)-b(u)]\,du,\qquad
 D_-(y)=\int_{u\le-5}(1-\alpha(u,y))n_y(u)/q(y)\,du .
\]
Then \(\delta(y)\ge .3D_-(y)\ge0\). Indeed, for \(u\ge5\), \(n_y(u)/q(y)\ge\phi_\tau(u)\): its logarithmic \(y\) derivative is \((\rho/\tau^2)(u-\rho y)+h(y)>0\) where \(h=\phi/\overline\Phi\), using \(h(y)\ge y\) and \((\rho/\tau)^2<1\). On the forced negative-\(u\) strip \(y<u^{-2}\le.04\), the corresponding \(n_y(-u)/q(y)\le\phi_\tau(u)\), by the negative derivative \(-(\rho/\tau^2)(u+\rho y)+h(y)<0\) there. The bounds \(K\le2B,\ Z\ge.936,\ \phi_\tau(u)/(B(u)\phi(u))=\sqrt{2\pi}\,h(\rho u/\tau)/\tau\) give \(b(u)<.7\phi_\tau(u)\) at \(u\ge5\). These inequalities are also checked in the exact scalar replay below.

The conditional mixed central \(u\)-mass on \(y>0\) is therefore \(c_\infty-\delta(y)-D_-(y)\), where \(c_\infty=1-B_\infty\ge1-4\cdot10^{-6}\): use the already certified positive-column mass bound at any \(y\ge.04\), when both forced strips are absent. Its normalized central density is stochastically above the exact capped template \(G(u)=\min(a\phi_\tau(u),3.2B(u)\phi(u))\), of mass one on \([-5,5]\), because the ratio of the actual min density to \(G\) increases in \(u\).

For \(R\le s\le5\), write \(A_s=\int_s^5G(u)\,du<.01\). The actual conditional upper tail therefore obeys, at every \(y>0\),
\[
 m_s(y)\ge B_\infty+\delta(y)+A_s(c_\infty-\delta(y)-D_-(y))
 \ge B_\infty+c_\infty A_s=:m_\infty(s).
\]
The last step uses \(\delta\ge .3D_-\) and \(A_s<.01\). For \(s\ge5\), the exact positive high allocation gives similarly \(m_s(y)\ge m_\infty(s)=\int_s^\infty b(u)\,du\), since the extra forced term above \(s\) is nonnegative. These are inequalities for the **actual** capped/retained profile; there is no replacement of the negative mixed law. In particular for every \(s\ge R\), \(m_\infty(s)>0\).

The marginal of the retained mixed flag satisfies
\[
 \pi(U>s)<.8365\,m_\infty(s)\quad(s\ge R),\qquad m_\infty(R)>4\cdot10^{-7}.
\]
For the ratio, on \([R,5]\) the template is exactly \(G=3.2B\phi\), while the original positive cap yields \(A_+(u)\le3.2(.314621)B(u)\). The original common nonquarter marginal \((4/3)(B+A_+)\phi\), divided by \(c_\infty G\), is thus below .8365. On \(u\ge5\) it is at most \(4B\phi\), while \(b(u)\ge4(1.516)B\phi\) by the existing positive-patch lower bound for \(K/B\) and \(Z\le1\), so the ratio there is smaller still. The absolute lower bound at \(R\) follows already from \(c_\infty\,3.2\cdot .1\,\overline\Phi(2.92)\phi(3.52)>4\cdot10^{-7}\), by the band \([3.42,3.52]\), Mills and the scalar replay.

## An exact conditional half-normal integral replaces any t,d,e mesh

Let \(h_t=1-g_t\) for the actual quarter first conditional upper tail. For \(t\le-1/4\) it suffices to bound \(h_{-1/4}\). Put
\[
 a_0=.69,\quad \gamma=(1/4)/.772,\quad \beta=.636/.772,\quad
 q_Q(x)=2\Phi(x)-1 .
\]
An explicit decreasing envelope is
\[
 H(x)=
 \begin{cases}
 .374 &0<x\le a_0,\\
 \overline\Phi(\gamma+\beta x)/q_Q(x)&x>a_0 .
 \end{cases}
\]
On the right use the original unsplit Gaussian cap, \(0.636<\rho<0.638\), and \(\tau<.772\); this value at the seam is \(<.366\). On the left, the Q central column density is \((n_x-r(x)G)_+\) before division by \(q_Q(x)\), and the template on \(u\le-1/4\) is exactly its Gaussian branch \(G=a\phi_\tau\). Since \(n_x(u)\le\phi_\tau(u)\) for \(u\le0\) and \(r(x)\ge(1-4\cdot10^{-6})q(x)\), the leftover is at most \(q_Q(x)\phi_\tau(u)\). For the left exterior Q piece use \(\alpha\le u^2x\) and \(x/q_Q(x)<2\) for \(0<x\le a_0\) (by \(\phi(a_0)>.31\)); its normalized total is below .0001 by the Gaussian moment beyond \(5/.772>6\). Thus the left bound is at most \(\overline\Phi(\gamma)+.0001<.374\).

For the literal/private half-normal pair, \(P(T>0)=1/2\), and
\[
 P(T>0\mid S=x)\le 2\Phi(x/\sqrt2)-1\le x/\sqrt\pi .
\]
In fact the common positive magnitude conditional on the quarter sum has mean \(x/\sqrt2\) by symmetry; apply Jensen to the concave half-normal distribution function of the independent negative magnitude. The quarter \(S\) has density \(4q_Q(x)\phi(x)\). Hence
\[
 E[H(S)\mid T>0]\le\frac8{\sqrt\pi}
 \left[.374\!\int_0^{a_0}xq_Q(x)\phi(x)\,dx
       +\int_{a_0}^\infty x\phi(x)\overline\Phi(\gamma+\beta x)\,dx\right]
 <.1625.
\]
These integrals are closed elementary Gaussian expressions. The first is \(-q_Q(a_0)\phi(a_0)+\operatorname{erf}(a_0)/(2\sqrt\pi)\). With \(b_0=\sqrt{1+\beta^2}\), the second is
\[
 \phi(a_0)\overline\Phi(\gamma+\beta a_0)
 -\frac{\beta}{b_0}\phi(\gamma/b_0)
   \overline\Phi(b_0a_0+\gamma\beta/b_0).
\]
This follows by integration by parts and completing the square. The exact 36-decimal rational Taylor/alternating-series replay gives the directed bound near .162423046694, strictly below .1625.

For \(A=\{S>d,T>e\}\) with \(e\ge0\), \(S\mid A\) stochastically dominates \(S\mid T>0\): first raise the T cutoff using the actual TP2 conditional stochastic order, then truncate S itself above \(d\). Thus \(E[g_t(S)\mid A]>.8375\). At every finite \(d,e\), \(\mu(A)>0\) by actual half-normal support.

## Sign on the original comparison

For \(s\ge R\) and \(e\ge0\), auxiliary mass is at least \(m_\infty(s)E[g_t(S)1_A]\), since the actual selected \(T\) on this event is positive. Literal mass is at most \(\pi(U>s)\mu(A)\), because the conditional literal probability \(W_{d,e}(g_t(S))\) is at most \(\mu(A)\) independently of the score. The two exact bounds prove
\[
 \Delta(s)>.001\,m_\infty(s)\,\mu(A).
\]
In particular this proves the retained-right endpoint \(R_J=\Delta(R)\) by a positive margin, without computing its negative-column potential or substituting a new law.

For \(s<R\) write \(E_{>s,J}=\int P_{\rm native,M}(U\in E,\ U>s\mid T=z)J(z)\,d\kappa(z)\) and use the exact one-crossing residual argument from the preceding proof (now allowing the retained-left part above \(s\)). With \(L(J)=D_0-R_J-E_J\), \(u=\pi_C(U>s)\), let \(B_s=R_J+E_{>s,J}\). Then
\[
 \Delta(s)=B_s+(1-\lambda)uL(J)+\lambda H_L(u),\qquad
 H_L(u)\ge\min(0,L(J)).
\]
Here \(H_L\) is the upper residual integral of \(J\), distinct from the decreasing envelope \(H\) above. Every \(J\ge-\mu(A)\), and the exact native thick-left construction gives \(\pi(E)\le .32\overline\Phi(6)<4\cdot10^{-10}\). Thus \(B_s\ge R_J-\pi(E)\mu(A)>0\). At \(e\ge1/36\) the retained E mass is supported on \(T\le e\), where \(J\le0\). It follows \(B_s+L(J)=D_0-E_{\le s,J}\ge D_0\ge0\). If \(L(J)\ge0\), the comparison is at least \(B_s\); otherwise it is at least \((1-\alpha_s)B_s+\alpha_s(B_s+L(J))>0\), with \(\alpha_s=(1-\lambda)u+\lambda<1\) for finite \(s\) because the genuine residual \(C\) has holes of positive mass below every finite cutoff. No original first-label or retained-set interpretation was replaced. For \(s\ge R\) the preceding result in fact already holds for \(e\ge0\).

Both second flags are irredundant when \(d>e\), by the genuine positive-mass differences of the two literal/auxiliary rectangles of the original half-normal panel. At \(d\le e\) the quarter second cut is redundant by \(T<S\). The first flags remain the actual flags, with nonzero conditional upper and lower masses at finite thresholds on a positive part of each auxiliary rectangle. On fixed bounded cut ranges the strict reserve is uniform: use the positive lower bound of \(\mu(A)\), the minimum \(m_\infty(s)\) for bounded upper \(s\), and a positive lower bound for \(1-u=\pi_C(U\le s)\) for bounded lower \(s\). The ordinary joint mesh-corner approximation therefore gives one sufficiently refined original finite nested-score carrier and a strict finite comparison throughout each such range. No arbitrary stage or larger marked diagram is claimed.

The integer [scalar replay](sixteen-letter-mixed-retained-right-estimates.js) runs without inputs in Node.js.
