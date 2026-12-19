# A common native score band on the three-negative mixed star

The [native binary cut on a three-negative word](sixteen-letter-three-negative-binary-native-star.md) extends to one nested first-coordinate flag for **all** standardized cutoffs
\[
  -10^{-6}\le t\le0 .
\]
The complete reference projection retains each cut \(X\le t\) jointly with every second-score cut, and the two regions outside the band may be collapsed to the end intervals. On each actual three-negative word the three auxiliary mixed second coordinates have the full literal joint law, including unequal cutoffs. The original rooted transports and disjoint products hold at the exact finite stages. This is a conservative positive width, not a maximal band, the full original first coordinate, or an arbitrary joint first- and second-coordinate comparison. The [sharper derivative bound](sixteen-letter-three-negative-wider-score-band.md) extends the same comparison to the wider interval \([-1/3000,0]\).

## Nested reference tables

Use the notation of the binary allocation, and put \(a=t/\tau\), \(c=\Phi(a)\), \(p_t(v)=\Phi(a+\kappa v)\). Set
\[
 B(t)=\int_0^\infty p_t(v)\phi(v)\,dv,\qquad
 R(t)=\int_0^\infty\min(p_t(v),q(v))\phi(v)\,dv,\qquad
 I(t)=\frac{2B(t)-c/4}{3}.
\]
In each mixed cell the lower first-coordinate probability is \(c\) at positive \(Y\) and
\[
 (1-\lambda)c+\lambda\min(1,p_t(v)/q(v)),
 \qquad \lambda=\frac{I-c/4}{R-c/4},
\]
at \(Y=-v<0\). The negative and positive sign cells take the respective native column residuals. The mixed lower masses on the two halves are \(I\) and \(c/4\). Thus every nonquarter label has the same upper first-coordinate probability \(\nu_t=1-2(I+c/4)\). The literal sign marginals of \(Y\) are independent of \(t\), and each table sums exactly to its native Gaussian cutoff.

For completeness let \(h\) be the standard normal hazard. It is increasing, with \(h(v)\ge\max\{v,h(0)\}\) on \(v\ge0\), and \(0\le h'\le1\) by the conditional truncated-normal variance formula. On positive \(Y=v\), the log derivative in \(v\) of \(\Phi(a-\kappa v)/q(v)\) is at least \((1-\kappa)h(0)-\kappa|a|>0\). Since its value at zero is \(c\), the positive quarter's residual lower mass is nonnegative; its residual upper mass is likewise nonnegative. The log derivative of the positive native lower row's \(t\)-derivative divided by \(c' q\) is \(a\kappa-\kappa^2v+h(v)>0\), and that ratio is one at zero. Thus the positive quarter's conditional lower table is nested in \(t\).

For the negative cell the endpoint formulas of the mixture are \(h_0=c+(p_t-c)/(1-q)\) and \(h_1=(p_t-q)_+/(1-q)\). Both are legitimate and nondecreasing with \(v\); the derivative ratio for the averaged term in \(h_0\) is proportional to \(\exp((1-\kappa^2)v^2/2-a\kappa v)\), and \(h_1=1-(1-p_t)/(1-q)\) on its positive part. Both are nondecreasing with \(t\), since \(p_t'/c'\ge e^{-v^2/2}\ge q(v)\). Also \(h_0\ge h_1\) and \(\lambda'<0\), so their mixture is nested. The mixed and negative conditional lower probabilities are nonincreasing with actual \(Y\), giving the one-edge quadrant comparison.

## A single symmetric private score

Write \(\ell_t(y)\) for the upper mixed probability at \(Y=y\). On negative \(Y\) it is a mixture of \(1-c\) and \(B_*=(1-p_t/q)_+\), with \(B_*\le1-c\). In its positive part,
\[
 -\partial_t\log B_*=\frac{p_t'}{q-p_t}\ \ge\ \frac{c'}{1-c}.
\]
This follows from the increasing hazard and extends across saturation by the corresponding integrated inequality. With \(\lambda'<0\) this gives
\[
 -\partial_t\log\ell_t(y)\ \ge\ L(t):=\frac{c'}{1-c}+\frac{\lambda'}{1-\lambda}.
\]
The positive-\(Y\) side obeys the same bound directly since its survival is \(1-c\).

For a positive private site magnitude \(x\), average \(\ell_t((x+A)/\sqrt2)\) over the independent negative magnitude \(A\), writing the result \(g_t(x)\). This inherits the decay bound for all \(x\), without a bound on the magnitude. Use the symmetric edge survival kernel
\[
 K_t(x,z)=g_t(x)g_t(z)/\nu_t .
\]
Its degree is \(g_t(x)\); it is in \((0,1)\) since \(g_t\le1-c\le.500001\) and \(\nu_t>.353\). The directed estimate below gives \(2L+\nu_t'/\nu_t>.0092\), so \(K_t\) genuinely decreases with the cutoff on the entire band. A single conditional quantile therefore implements all the flags. This also proves nesting for the mixed reference itself. The mixed second-coordinate draw uses the actual positive endpoint's latent, and its conditional negative-offset law given that latent and the edge score. The [binary-stage argument](sixteen-letter-three-negative-binary-native-star.md) then applies to the whole band: independent leaf slots reproduce the literal joint star, the off-quarter flag is sign-blind under the actual rooted branches, and disjoint complete tuples use independent endpoint slots. The actual carried cell determines the second score; it is not reset to a pure target score on a sign-type switch.

## Directed bounds and finite stages

The [standalone independent integer replay](sixteen-letter-three-negative-native-score-band.js) encloses the scalar intersection point \(p_0(v_0)=q(v_0)\), and gives the following outward bounds at \(t=0\):
\[
 .45754396599450<v_0<.45754396599451,\quad
 -.038344006642<\lambda'<-.038344006641,\quad
 2L+\nu'/\nu>.01141261730688 .
\]
At zero \(B=1/4+\arctan\kappa/(2\pi)\), \(B'=\phi(0)/2\), \(c'=\phi(0)/\tau\), and \(R'=\phi(0)(\Phi(v_0/\tau)-1/2)\). The replay uses directed Taylor bounds for the normal functions and for the integral up to \(v_0\), not numerical quadrature.

For \(|t|\le10^{-6}\) the single switching point lies in \((0,1)\) and moves at speed less than \(1.1\), by differentiating \(p_t(v_0)=q(v_0)\). Bounds from the Gaussian density give \(|c'|<.52\), \(|c''|<.43\), \(|B'|<.26\), \(|B''|<.215\), \(|R'|<.26\), \(|R''|<.45\); the last includes a moving-boundary term at most \(.52\cdot.4\cdot1.1\). For the numerator and denominator of \(\lambda\), these give first-derivative bounds \(.35,.39\), second-derivative bounds \(.29,.56\), and denominator \(>.0807\). The quotient identities give \(|\lambda''|<101\), so \(\lambda'<0\), \(|\lambda'|<.039\), and \(1-\lambda>.0936\) persist. They give \(|L'|<1100\) and \(|(\nu'/\nu)'|<6\). The margin therefore drops by at most \(.002206\), proving the band bound.

For a finite set of named cutoffs, project the reference \(Y\) by its monotone signed quantiles to the exact literal finite margins. The same strict relative mixed survival estimate persists because the projection averages with cutoff-independent weights. Hence the finite kernel tails are strictly nested at every proxy pair. Rationalize the linked table with exact rational signed margins, common nonquarter bin weights, the required quadrant inequalities and reference compatibility. The generally irrational continuum bin weights are approximated, not held fixed; choose the rationalization sufficiently close to preserve the finitely many strict kernel inequalities. This yields exact finite endpoint and output sampling, including all mixed-star second-coordinate laws. Refining the named cutoffs and grids recovers the band projection. Nothing here gives uniform comparison outside it.

The common band construction is due to the independent marked-index worker. Its exact directed constants, analytic drift and tail inequalities, and finite and physical scope were checked separately by the independent comparison worker.
