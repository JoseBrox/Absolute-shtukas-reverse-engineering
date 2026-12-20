# Pointwise quarter envelope sharpens the actual full mixed-threshold strip to t≤1/6

**Refinement of the retained-right structural sign theorem.** With the exact same original quarter/mixed laws, frozen first marks and actual second-score carrier, the strict upper intersection comparison holds for every finite \(t\le1/6\), every finite mixed first cutoff \(s\), and every \(d>e\ge1/36\) (the same sign also holds if \(d\le e\), when the quarter second cut is redundant). Both second cuts are genuinely active when \(d>e\). No other region or arbitrary finite refinement is asserted. The earlier theorem through \(t\le-1/4\) has a separate Gaussian integral estimate without interval subdivision and is not contingent on this certificate.

The only new check is the single pointwise bound
\[
  \sup_{x>0} h_{1/6}(x)<.160,\qquad h_t(x)=P(U_Q\le t\mid D_Q=x).
\]
It is on the one native conditional quarter table, not a series of four-cut boxes. It replaces the auxiliary Jensen/Gaussian integral envelope in the [native endpoint estimates](sixteen-letter-mixed-retained-right-estimates.md); every exact mixed-profile lower bound, source stamp and finite realization argument is unchanged.

## Exact native envelope

Let \(t_0=1/6\), \(A_0=1.106\), \(c_*=(1-4\cdot10^{-6})A_0\) and \(q(x)=2\overline\Phi(x)\). The actual capped template obeys \(G(u)\ge A_0\phi_\tau(u)\) for \(u\le t_0\): the Gaussian branch coefficient exceeds 1.112, and the ratio \(3.2B(u)\phi(u)/\phi_\tau(u)\) decreases in \(u\), so use \(.770\cdot3.2\,\overline\Phi(.829\,t_0)\exp((.823\,t_0)^2/2)>1.106\) at the endpoint. The original positive residual mass satisfies \(d(x)\ge(1-4\cdot10^{-6})q(x)\), and its actual multiplier satisfies \(r(x)\ge d(x)\) since \(G\) has mass one. Thus on \([-5,t_0]\) the true Q conditional numerator is at most \([n_x(u)-c_*q(x)\phi_\tau(u)]_+\), where \(n_x(u)=\phi_\tau(u-\rho x)\), and the native conditional denominator is \(q_Q(x)=1-q(x)\). This uses the actual mixed deduction, not an upper bound copied from a different reference law.

For \(0<x\le.07\) the displayed central remainder is zero: \(n_x(u)/\phi_\tau(u)\le \exp(\rho t_0 x/\tau^2)<1.013<c_*q(.07)\). For \(x\le1.70\), the actual low exterior Q conditional mass is less than \(10^{-6}\): its selector is at most \(u^2x\), the ratio \(x/q_Q(x)<6\) since \(\phi(1.7)>.09\), and the native Gaussian second-moment tail beyond \(5/.772>6\) is bounded by \((6+1/6)\phi(6)\). For \(x\ge1.70\), simply use the Gaussian tail cap
\[
 h_{t_0}(x)\le \overline\Phi((.636x-t_0)/.772)/q_Q(x)<.131,
\]
by monotonicity of the numerator and denominator beyond the stated endpoint.

On a closed remaining interval \([\ell,h]\), use \(v=-u/\tau\ge -t_0/.770=:v_0\). For all \(u\le t_0\), \(n_x(u)\le M n_\ell(u)\) with \(M=(1-(.638/.770^2)t_0(h-\ell))^{-1}\). This follows by the log normal ratio and \(e^a\le(1-a)^{-1}\) for \(0\le a<1\). Take
\[
 z=.823\ell,\quad E=\exp\big(.829\ell t_0/.770-z^2/2\big),\quad D=c_*q(h)/M .
\]
Then \(n_\ell(u)/\phi_\tau(u)\le E e^{-z(v-v_0)}\) since the actual \(\rho/\tau\) is bounded by .823 and .829. Also \(\phi(v)\le.4\). Consequently the conditional central lower mass is bounded by
\[
 \frac{.4 M}{q_Q(\ell)} \int_0^\infty [E e^{-zw}-D]_+\,dw
 =\frac{.4ME}{zq_Q(\ell)}\,F\big((1-D/E)_+\big),\qquad
 F(r)=r+(1-r)\log(1-r).
\]
This explicit positive-part envelope holds on the entire bin, not merely at its sampled endpoint. The rational certificate uses \(F(r)=\sum_{j\ge2}r^j/[j(j-1)]\), with nonnegative terms through 24 and remainder \(\le r^{25}/(25\cdot24(1-r))\). It evaluates only the 163 consecutive \(\ell=j/100,\ h=(j+1)/100\) intermediate intervals on this one normalized score coordinate. Adding the \(10^{-6}\) low exterior bound, the maximum outward upper value lies below .159596928 in the interval starting at .59. The two analytic end estimates cover all unbounded parts. Monotonicity in the first cutoff gives the same pointwise upper bound for every \(t\le1/6\).

## Structural consequence and finite scope

For \(s\ge R=171/50\) and \(e\ge0\), the actual native positive conditional mixed tail obeys \(m_s(y)\ge m_\infty(s)>0\) and its marginal obeys \(\pi(U>s)<.8365\,m_\infty(s)\), as proved using the actual forced/high allocation in the companion [native endpoint estimates](sixteen-letter-mixed-retained-right-estimates.md). On \(A=\{S>d,T>e\}\) the pointwise envelope gives \(g_t(S)>.840\). The actual auxiliary count therefore exceeds \(.840\,m_\infty(s)\mu(A)\); the actual literal count is at most \(\pi(U>s)\mu(A)\) because \(W_{d,e}\le\mu(A)\). The strict gap is \(>.0035\,m_\infty(s)\mu(A)\). In particular at the right threshold \(R\) this dominates the possible adverse retained-left mass, since \(m_\infty(R)>4\cdot10^{-7}\) and \(\pi(E)<4\cdot10^{-10}\). The original one-crossing residual argument then gives strict positivity at all \(s<R\) for \(e\ge1/36\), using the same [retained-left estimate](sixteen-letter-mixed-retained-right-estimates.md#sign-on-the-original-comparison). No actual first or second distribution is replaced; in particular this is a direct proof of the reduced endpoint sign in the declared strip.

The positive uniform margin on each bounded actual threshold range again permits the ordinary single common nested finite corner approximation, with genuine \(d>e\) irredundancy in the physical panel. It is not a claim about wider \(t>1/6\), other marks, or an arbitrary fine-stage recomputation.

## A second-cut frontier independent of the pointwise envelope

The identical sign argument only needs \(h_t(S)<.160\) **on the auxiliary second rectangle** \(A\). Thus in addition to the stated \(t\le1/6\) strip it proves the same all-\(s\) conclusion for
\[
 d>e\ge1/36,\qquad d\ge17/10,\qquad t\le .636d-.82 .
\]
Indeed on \(A\), \(S>d\) and the original unsplit Gaussian cap gives \(h_t(S)\le \overline\Phi(.82/.772)/q_Q(1.70)<.160\), the final exact scalar check in the same replay (upper endpoint .158176254905). This supplementary frontier does not use any of the 163 intermediate bins. It only compares the genuinely active two physical second cuts and no parameter-dependent replacement of the retained laws.

## Exact checks

The [primary interval replay](sixteen-letter-mixed-positive-quarter-strip.js) and [independent replay](sixteen-letter-mixed-positive-quarter-strip-independent.js) run without inputs in Node.js. The first uses 163 subdivisions of the one conditional quarter-score variable and yields an outward upper bound below $0.159596928$. The independent binary fixed-point calculation uses 326 subdivisions and gives an upper bound below $0.155717401$. Both bounds are strictly below $0.160$. Neither replay samples the other three thresholds. The continuum estimate gives a single sufficiently fine finite nested model on each bounded threshold range; it does not assert strictness for an omitted mixed first cutoff, or for an omitted mixed second cutoff.
