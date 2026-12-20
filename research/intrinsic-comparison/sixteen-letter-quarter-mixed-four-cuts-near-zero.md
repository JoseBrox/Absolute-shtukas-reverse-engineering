# Four-cut comparison when both first thresholds are near zero

**Theorem.** On the original installed two-positive word/model, with the actual retained mixed table and original quarter reverse-rank law, auxiliary minus literal mass is \(>9\cdot10^{-5}\) when
\[
 |t|,|s|\le1/20,\qquad 1\le d\le6/5,\qquad |e|\le1/10.
\]
Thresholds are \(U_Q>t,U_M>s,D_Q>d,D_M>e\). No first or second score is reset. Either adjacent positive–mixed arm is covered by the same physical relabelling; actual carries, opposite products, and the original declared disjoint fine spectators are unmodified. At each listed threshold both second cuts remove positive mass from the other second cut on the shared literal panel (since \(e<d\), and the independent half-normal coordinates allow arbitrary small or large compatible open sets). This does not claim nonredundancy of both first cuts, all central thresholds, simultaneous arbitrary stamps, or the larger nonbit comparison.

This uses the [original adjacent comparison](sixteen-letter-adjacent-quarter-mixed-joint-cuts.md), [native quarter routing](sixteen-letter-full-native-quarter-conditional-comparison.md) and [actual mixed distribution](sixteen-letter-native-right-and-thick-left-retention.md). For the numerical estimate, the [native conditional-density formula](native-quarter-certificate/compact.md) and the [certified native ratio bounds](native-quarter-certificate/ratio-data.md) supply the inputs. The [negative threshold comparison](sixteen-letter-quarter-mixed-central-four-cuts.md) used a pointwise small deficit; the present argument does not require that condition.

## Exact signed conditional criterion

On the original \(++--\) word take literal \((X,Z)=((x_1+x_2)/\sqrt2,(x_1-a_3)/\sqrt2)\), private \((S,T)\) an independent panel with the same joint law \(\mu\), and \(F=F_Q\) the common positive quarter CDF. All named magnitudes are standard half-normal, with independent endpoints before forming each joint panel. On each relevant pair let \(g_t(x)=P(U_Q>t\mid S=x)\), \(h=1-g_t\), and \(m_s(z)=P(U_M>s\mid T=z)\), the actual first probabilities, not independent samples. The original matching allocator gives \(m_s(T)\) conditional on the entire private second panel. The conditional literal quarter rank is \(F(X)<g_t(S)\). For \(A=\{S>d,T>e\}\) put \(a_A=\mu(A)\) and \(W(v)=P(X>d,Z>e,F(X)<v)\). Thus the exact difference is
\[
 \Delta=E[m(T)g(S)1_A]-E[m(T)W(g(S))].
\]
Write \(k(x,e)=P(T>e\mid S=x)\), \(r_s(x)=E[m(T)\mid S=x]\), and
\[
 C(x)=\operatorname{Cov}(m(T),1_{T>e}\mid S=x).
\]
Then the exact conditional test is
\[
 \Delta=\int r_s(x)[g(x)1_{x>d}k(x,e)-W(g(x))]\,dF(x)
       +\int g(x)1_{x>d}C(x)\,dF(x).
\]
No sign for the conditional covariance \(C(x)\) is asserted; in particular this is not obtained by replacing the conditioned mixed–second law with an independent one. The condition that the second signed integral be at least the negative of the first is necessary and sufficient for this named comparison.

For a usable sufficient test condition on \(T=z\) instead. Put
\[
 J(z)=1_{z>e}E[g(S)1_{S>d}\mid T=z]-E[W(g(S))\mid T=z],\qquad
 J_1(z)=1_{z>e}P(S>d\mid T=z)-a_A.
\]
We have \(\Delta=E[mJ]\), \(J\in[-a_A,1]\), \(J_1\) nondecreasing of mean zero, and
\[
 J-J_1=E[W(1)-W(g(S))\mid T=z]-1_{z>e}E[h(S)1_{S>d}\mid T=z].
\]
Here the two conditional stochastic orders are those of the actual half-normal panel, equivalently the original TP2 property. Explicitly, given \(T=z\) the sum coordinate of the endpoints 1 and 3 is a standard Gaussian truncated below at \(|z|\); its percentile is nondecreasing and 1-Lipschitz in the cutoff by the increasing Mills hazard, so its value plus \(z\) is nondecreasing. Given \(S=x\), the difference coordinate of endpoints 1 and 2 is normal truncated to \([-x,x]\), with percentile \(w(x)=\Phi^{-1}((1-u)\Phi(-x)+u\Phi(x))\); \(|w'(x)|\le1\) by \(|w|\le x\), so \(x+w(x)\) increases. The independent remaining endpoint then gives both required conditional orders.

On the public middle interval in \(s\), the retained left band \(E\) is below \(s\) and the right band \(R\) above it. Let \(r_E(z),r_R(z)\) be their actual (native retained) conditional probabilities. Write \(p=\pi_C(U\le s)\), with \(C=(E\cup R)^c\), and \(I(z)=1_{F_C^T(z)>p}\), the upper cut in the exact residual increasing coupling; \(F_C^T\) is the marginal CDF of the residual T measure after normalization. It is continuous, with positive density wherever the original T density is positive by the verified retained cap. Thus \(\lambda=1/500\) and \(b=(1-\lambda)(1-p)\) give
\[
 m(z)=b+\lambda I(z)+(1-b-\lambda I(z))r_R(z)-(b+\lambda I(z))r_E(z).
\]
This follows simply by allocating each residual mass \(1-r_E-r_R\) in proportions \((1-\lambda)\pi_C\) and \(\lambda\) increasing coupling; by the cutoff conventions \(E\) contributes no upper mass and \(R\) contributes all. The formula is exact on the installed public table.

Since \(I,J_1\) increase and \(EJ_1=0\), \(E[I J_1]\ge0\). The last two native corrections can cost at most \((1-b)a_A\pi(R)+(b+\lambda)\pi(E)\), with these signs since \(J\ge-a_A\) for the R term and \(J\le1\) for the E term. Hence the exact inequality
\[
 \Delta\ge b D_0 - \lambda E[h(S)1_A]
             -(1-b)a_A\pi(R)-(b+\lambda)\pi(E),\qquad D_0=EJ .
 \tag{1}
\]
It needs no uniformly tiny \(h\) and no assumed conditional PQD; the higher private loss is an integrated term. If useful, use the displayed exact expressions for \(J-J_1\) and the signed native terms directly rather than discarding their favorable sides.

### Exact lower bound for \(D_0\)

Let \(f(x)=g(x)-P(F(x)<g(S))\), with \(S\) fresh only for this integral over the already existing independent literal input. The original one-first quarter comparison says \(Q_t(c)=\int_{x>c} f(x)\,dF(x)\ge0\) at every \(c\); \(f\) has zero total mass. From the formula defining W, \(D_0=\int f(x)1_{x>d}k(x,e)\,dF(x)\). The function \(1_{x>d}(k(x,e)-k(d,e))\) is nonnegative increasing. Upper-level integration against the actual signed \(f\,dF\) (whose every upper-tail integral is nonnegative) yields
\[
 D_0\ge k(d,e)Q_t(d).
\]
At \(S=d\) the shared positive magnitude \(x_1\) is at least \(d/\sqrt2\) with probability \(1/2\) by symmetry. Thus \(k(d,e)\ge\frac12P(a_3<(d-2e)/\sqrt2)>.21\), since \((d-2e)/\sqrt2\ge .8/\sqrt2>.56\) and \(\int_0^{.56}\phi>.21\).

## Certified reserve through the original native quarter center

For \(\sigma(d)=1-F(d)\) the exact complementary identity is
\[
 Q_t(d)=\int_{x\le d}\min(h_t(x),\sigma(d))\,dF(x)
        -\int_{x>d}(h_t(x)-\sigma(d))_+\,dF(x).
\]
The entire conditional Q Gaussian cap above \(x\ge1\) is \(h_t(x)\le \overline\Phi((.636x-.05)/.772)/(2\Phi(x)-1)<.35\). Indeed the standardized argument is \(>.75\) and the largest bound occurs at \(x=1\). Also \(\sigma(1.2)>.39\) and \(\Pr(S>1)<.56\); the replay certifies all three using ordinary Gaussian integration. The negative part is therefore exactly zero. The same cap gives \(E[h1_A]<(.35)(.56)\), adequate in (1). We certify \(Q_t(d)>.013\) from positive native mass on \(x\in[.4,1], u\in[-.85,-.05]\), which is included for all named \(t,d\).

Let \(n_x(u)=\phi_\tau(u-\rho x)\), \(q_Q(x)=2\Phi(x)-1\), \(q_M(x)=1-q_Q(x)\), and let \(a_0\) be the actual template normalizer with \(a_0<1.114\). The actual central Q conditional density is \((n_x(u)-r(x)G(u))_+/q_Q(x)\). Since \(G(u)\le a_0\phi_\tau(u)\), the numerator is at least
\[
 \phi_\tau(u)\left[\exp((\rho xu-\rho^2x^2/2)/\tau^2)-a_0r(x)\right]_+ .
\]
The inherited exact ratio data certify \(r(x)/q_M(x)\le1.096\) on the 600 closed bins from .4 through 1: the largest upper numerator in the pin is 109506239 over \(10^8\), below 1.096. On each rational width-.01 box \([x_i,X_i]\times[-v_{j+1},-v_j]\) take \(X_i,v_{j+1},\rho_H=.638,\tau_L=.770\) for the negative log-ratio magnitude and \(x_i\) for the upper \(q_M\) multiplier. For \(\phi_\tau(u)\) use \(.398/.772\) times \(\exp(-v_{j+1}^2/(2(.770)^2))\). Summing those positive-part lower rectangles in \(u\) gives a genuine per-x bound \(B_i\) for \(q_Q(x)h_t(x)\). The replay separately checks \(B_i<.39 q_Q(x_i)\), so \(B_i\) is also a lower bound for \(q_Q(x)\min(h_t(x),\sigma(d))\) across the bin. Since \(dF/dx=4\phi(x)q_Q(x)\), each contributes at least \(4(.01)\phi(X_i)B_i\). All 4800 boxes included, total certified \(0.0133415258127220145012249093>.013\). Even \(\int_{.4}^1h_t\,dF>.013\), and \(F(1)<1/2\), so \(h_t>.026\) on a set of positive quarter probability at *every* named \(t\), quite unlike the old very-small-h setting.

## Constants and finite scope

For \(|s|\le.05\), the two common mixed first tail probabilities exceed \(23/75\) since the full first score is standard Gaussian, a quarter has probability \(1/4\), and the other three sign types share \(\pi\). Removing total retained mass \(<1/2000\) gives \(p,1-p>23/75-1/2000\) at the normalized residual law. With the actual \(\lambda\), \(b>.305\), \(b+\lambda<.7\), and \((1-b)a_A<.7\). Substituting into (1) gives the strict normalized gap
\[
 \Delta>(.305)(.21)(.013)-(.002)(.35)(.56)-(.7)/2000
       =.00009065 >9\cdot10^{-5}.
\]
The [directed arithmetic replay](sixteen-letter-quarter-mixed-four-cuts-near-zero.js) runs with Node and takes `native-quarter-certificate/ratio-data.md` as its sole argument. It uses fixed-scale directed BigInt arithmetic (scale \(10^{28}\)), alternating series for the normal integral and range-reduced exponential, and Machin brackets for \(\phi(0)\). It reports 76 real inequalities checked, 600 inherited interval rows, integrated lower numerator 133415258127220145012249093 at that scale, margin numerator 906500000000000000000000.

The original fixed-list refinement argument applies: finite conditional tables and exact percentile-atom ties converge along the prescribed rational meshes, the named continuous boundaries are null, and the strict gap yields a common sufficiently fine finite stage for any fixed list in the box. Exact rational denominator clearing preserves the original marks and carried restrictions. Carrier-conditional normalization is explicit: for word carrier rank \(N\) and depth \(n\), the raw direct-coordinate-complement length difference is \(nN\Delta\), carrier-normalized \(n\Delta\); for that word use its own \(N\). No assertion for varying-threshold grids, limits on unnamed mixed restrictions or further refinements, or the full original comparison.