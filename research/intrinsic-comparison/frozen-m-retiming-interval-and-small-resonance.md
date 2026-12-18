# Exact-M retiming interval and arbitrarily small genuine resonant cohorts

This completes the scalar feasibility analysis of the [numerically frozen CP267 retiming](resonant-frozen-m-retiming.md). In the same all-six status/selector template and with the **actual original numerical \(M\)** fixed, the feasible ordinary weight is an exact closed interval in the real population model. Every rational interior weight in that interval has a finite rational-population realization on the literal arcs. At the original endpoint no amplitudes may split, but just inside it an exact \(2a\) rich cohort can have arbitrarily small positive rational weight. The small cohort is not a global new parity; the result concerns exact pressure against the old 207 table and supplies true native resonance at controlled mass.

## Entire feasible mass interval

Keep total \(\mu\), actual \(p,q,D,G\) and numerical \(M=p^2+(G-\Delta)/2\) of CP267 fixed. As in the previous note the ordinary/rich squared gap aggregates are
\[
 U=\Delta+5G,\quad V=\Delta-G,\quad
 T=\mu(2p-8q)+3q.
\]
Let \(s\) be the proposed ordinary mass, \(t=\mu-s\). The conditional gap RMS values are \(A=\sqrt{U/s}\), \(B=\sqrt{V/t}\). The global weighted mean gap is \(T\). By Jensen it is necessary that
\[
                 \sqrt{sU}+\sqrt{tV}\ge T .
\]
The graph is strictly concave in \(s\). Its two equality points are \(s_0=.0192\) and \(s_-\) derived by reflection: put
\[
 z_0=(\sqrt{s_0},\sqrt{t_0}),\qquad
 z_-=\frac{2T}{U+V}(\sqrt U,\sqrt V)-z_0,\qquad
 s_-=(z_-)_{1}^{\,2}.
\]
Both coordinates of \(z_-\) are positive. This is simply reflection across the line through \((\sqrt U,\sqrt V)\) of the two intersections of the circle of radius \(\sqrt\mu\) with the fixed mean line. The exact rational certificate places \(s_-\) in \((.0146787385,.0146789133)\), and \(s_-<s_0\). Thus the Jensen condition is exactly \(s\in[s_-,s_0]\).

For sufficiency in the real population model, and finiteness for rational \(s\), use the stricter score lane \(1<g<2\). Both conditional RMS values belong to this range throughout the admissible interval, as checked at its endpoints. A score distribution in \([1,2]\) with prescribed second moment \(R^2\) has possible mean ranging from \((R^2+2)/3\) (endpoint mixture) to \(R\) (constant). Thus the total lower mean is \((U+V+2\mu)/3<T\), independently of \(s\). At each interior \(s\), the strict Jensen inequality allows conditional means strictly between both boundaries whose weighted sum is \(T\). Each such conditional mean \(m\) and positive variance \(v\) can be realized by two points
\[
      m-\sqrt{v(1-\lambda)/\lambda},\qquad
      m+\sqrt{v\lambda/(1-\lambda)}
\]
with masses \(\lambda,1-\lambda\) for a rational \(\lambda\) in the nonempty interval keeping both points in \((1,2)\). The interval is nonempty exactly because \(v<(m-1)(2-m)\). Translate scores back to even amplitudes through \(g=2p-8q+3a\); all are positive and in the original middle-source lane. If \(s\) is rational choose packet rank divisible by the rational populations and the ordinary/rich selector counts. These reproduce the old physical slots and primitive status ranks, and exactly preserve \(U,V,T\), hence \(q,D,G,M\). At an equality endpoint each conditional distribution must be constant; a finite row realization at the lower endpoint is only asserted if its mass is rational.

## Exact doubling at vanishing positive weight

For \(s\) just below \(s_0\), keep the ordinary arm constant at \(a'=(A-C)/3\), \(C=2p-8q\). Let \(m,v\) be the resulting required conditional rich amplitude mean and variance once \(s,t\) and total \(q,D\) are fixed. Here \(v>0\) by strict Jensen, since the rich gap mean is strictly below its RMS. Put \(\eta=2a'\). A rich distribution with an atom of weight \(\rho\) at \(\eta\) needs
\[
               \rho\le \rho_{\max}=\frac v{v+(\eta-m)^2}.
\]
Indeed the rest's mean is \((m-\rho\eta)/(1-\rho)\); its conditional variance is nonnegative exactly under this condition. This is also an exact two-moment bound, attained in the real atom model by a constant remainder. For any rational \(0<\rho<\rho_{\max}\), use the required remainder mean and variance and two equal-size remainder atoms. Close enough to the original endpoint these remain in the open score lane by continuity, and all populations are rational. This inserts an actual exact doubling cohort; as \(s\uparrow s_0\) one may make that cohort arbitrarily small as well. Except at finitely many tested algebraic coincidences for a fixed \(s\), the free positive choice of \(\rho\) can avoid unintended additional exact doublings (not needed for the existence assertion).

The scale is also explicit. Write \(\delta=s_0-s\), and original gap means \(A_0,B_0\). Jensen slack grows as \(\tfrac12(B_0-A_0)\delta+O(\delta^2)\); consequently
\[
 v=\frac{B_0(B_0-A_0)}{9t_0}\delta+O(\delta^2),\qquad
 \rho_{\max}=\frac{B_0(B_0-A_0)}
                  {9t_0(2a_0-b_0)^2}\delta+O(\delta^2).
\]
The exact interval certificate gives a leading coefficient between \(3.1207\cdot10^6\) and \(3.1226\cdot10^6\) per unit change of site packet mass. This large derivative reflects the old \(b_0\) being already very close to \(2a_0\). It does not permit a positive resonant cohort at exactly frozen \(s=s_0\): Jensen saturation there makes both lanes constant.

This is a fixed-numerical-table statement, not an unchanged finite score spectrum and not a parity closure. Run `python scattering-check/check_resonant_frozen_m_weight_interval.py` with the fixed-M companion checker to reproduce the rational endpoints, all-lane margins and resonance derivative interval.

