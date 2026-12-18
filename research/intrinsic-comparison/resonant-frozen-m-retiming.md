# Resonance with the exact original numerical 207-mark covariance table

The [half-rich CP305 variant](resonant-half-rich-path-overlap.md) has an exact doubling relation and the same **parametric** old covariance formulas, but its free adjacent same-bias value \(M=p^2+(G-\Delta)/2\) changes. There is also a nearby rational retiming which keeps the **actual original CP267 numerical \(M\)** and every other quoted covariance exactly, while creating an exact doubling pair. This is a new presentation over a larger finite base lattice; it does not mean the underlying CP267 flags or raw finite score spectra are the same.

## Freeze the original calibrated invariants

Take the actual original CP267 root, with positive amplitudes \(a_0,b_0\), masses \(s_0=.0192,t_0=.0042\), and set
\[
  \mu=s_0+t_0,\ q=s_0a_0+t_0b_0,\ D=s_0a_0^2+t_0b_0^2,\quad
  G=6D-16q^2,\quad \Delta=p(5p-2).
\]
The two required loss aggregates are \(U=\Delta+5G\) on ordinary packets and \(V=\Delta-G\) on rich packets. Let \(C=2p-8q\). In the original atlas
\[
 X=U+V=\mu C^2+6Cq+9D.
\]
We retain **these exact real \(p,q,D,G\)**, not decimal approximations.

## Rational retiming and exact three-value rich lane

Use \(s'=.0191,t'=.0043\), so \(\mu\) is unchanged. Set
\[
 a'=\frac{\sqrt{U/s'}-C}{3},\qquad
 b_\ast=2\frac{q-s'a'}{t'}-2a',\qquad
 h^2=2\left(\frac{D-s'(a')^2}{t'}-2(a')^2\right)-b_\ast^2 .
\]
Ordinary packets take amplitude \(a'\). Each rich minority sector takes \(2a'\) on half its packets and \(b_\ast-h,b_\ast+h\) on one quarter each, with \(h>0\). Algebra gives
\[
 s'a'+t'\mathbb E(\mathrm{rich})=q,\qquad
 s'(a')^2+t'\mathbb E(\mathrm{rich}^2)=D.
\]
Consequently total squared gap is exactly the original \(X\), and its ordinary component is exactly \(s'(C+3a')^2=U\); the rich component is exactly \(V\). These are the only two amplitude aggregates entering the calibrated losses and the adjacent cross-color equations, since each subcohort uses precisely the same original minority and selector proportions. Per-site variance \(G\), adjacent same-bias covariance \(M=p^2+(G-\Delta)/2\), and all other original norm and pair formulae are therefore **numerically** unchanged. In a signed-direction version take the amplitude sign of the physical direction, as before.

The exact interval certificate gives
\[
 a'\in(.11167725,.11167758),\quad b_\ast-h\in(.16118566,.16123090),
 \quad 2a'\in(.22335450,.22335515),\quad
 b_\ast+h\in(.25804095,.25808619).
\]
It proves \(h^2>0\), the displayed sole doubling relation, and that each packet gap and complementary source-side gap exceed \(2p\). These are rational bounds coming from an independent exact enclosure of the original root and outward rational square-root bounds, not a second fit of \(M\). Base rank \(240000\) realizes all masses (\(s'n/24\) and \(t'n/12\) integral), and every physical cell's capacity and residual incidence covariance depend only on \(\mu\), which is unchanged. The coefficient statuses and rank pivots, structural bit splits, cross-edge carries, and old table checker remain the same. In particular this is a genuine finite calibrated resonance with the original numerical covariance table, not a claim about all higher weighted data.

## Why the original rational proportions cannot remain fixed

This also explains exactly why the earlier retune moved \(M\). Suppose the original \(s_0,t_0\) are frozen, all numeric covariances are retained in the same selector template, and only the positive lane amplitude distributions are varied. Keeping \(M\) fixes \(G\). Keeping total loss fixes
\[
 X=4\mu p^2 +(12-32\mu)pq+(64\mu-24)q^2+\tfrac32G
\]
after eliminating \(D\). The feasible \(q\) range satisfies \(q^2\le\mu D\), hence \(q^2\le \mu G/(6-16\mu)\). The displayed quadratic is strictly increasing on this entire Cauchy lane for the actual CP267 constants, so \(q\) and then \(D\) are fixed. The ordinary and rich root-mean-square packet gaps remain respectively \(A_0,B_0\). Their total weighted mean gap is fixed at \(\mu(2p-8q)+3q=s_0A_0+t_0B_0\). Each mean is at most its own RMS. With positive weights, equality of the total to the weighted sum of the RMS values forces equality separately, hence both gap distributions (and both amplitude distributions) are constant. No amplitude split, resonant or otherwise, preserves the original **numeric** table at these fixed packet proportions in this selector template. Rational retiming is the needed extra degree of freedom in the construction above.

This refinement does not retroactively change the half-rich witness used by the earlier finite LP or its numerical bounds: the arm masses there are the original \(s_0,t_0\). The new frozen-\(M\) variant has noncounterfeitable arms of total mass \(s'+t'/2=.02125\) per site. The same clean-target count can be applied afresh, with its appropriate right-hand side \(.0225\), but fixed-cohort numerical LP bounds are not transferred automatically.

Run `python scattering-check/check_resonant_frozen_m_retiming.py` for the exact root, moment identities, counts, square-root enclosures and doubling/grade tests.

