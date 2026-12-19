# Widening the common native first-coordinate interval

The common first-coordinate construction on the actual three-negative mixed star works on the larger standardized interval
\[
  -1/3000\le t\le0 .
\]
This strengthens the [initial common band](sixteen-letter-three-negative-native-score-band.md) without changing the construction, limiting one-edge law, or carried meanings. It uses one nested score across the entire interval, not separately chosen binary cuts. The literal joint law of all three mixed second coordinates is still exact at each prepared finite stage. The first coordinate outside this interval is collapsed; the full native first score and joint first-/second-coordinate arrays are not recovered.

## A sharper derivative bound

Use the notation of the initial band; write \(v_*(t)\) for the crossing \(p_t(v_*)=q(v_*)\), and \(B(t)=\int_0^\infty p_t(v)\phi(v)\,dv\), \(R(t)=\int_0^\infty\min(p_t,q)\phi(v)\,dv\). Exact differentiation gives
\[
 B'(t)=\phi(t)\Phi(-\kappa t),\qquad
 R'(t)=\phi(t)\left[\Phi\!\left(\frac{v_*(t)+\rho t}{\tau}\right)-\Phi(\kappa t)\right].
\]
The two moving-boundary terms in \(R'\) cancel because the two column fractions coincide at \(v_*(t)\). The remaining integral is the native conditional Gaussian integral given \(X=t\) on \(-v_*(t)<Y<0\), which gives the formula. Implicit differentiation of the crossing equation gives a strictly positive denominator \(p_v'-q_v'\), and \(v_*'<0\), \(|v_*'|<1.1\), on the band. Together with the directed bracketing at zero this keeps \(v_*\in[.4575,.4580]\).

The [directed integer check](sixteen-letter-three-negative-wider-score-band.js) differentiates the two displayed formulas on the whole interval. In the notation \(\lambda=(2B-c)/(3(R-c/4))\), \(L=c'/(1-c)+\lambda'/(1-\lambda)\), \(\nu=1-(4B+c)/3\), it certifies
\[
 -.102610041<R''<-.102502662,\qquad
 -.040086808<\lambda'<-.037105735,\qquad L>.6062 .
\]
For \(M=2L+\nu'/\nu\), the same certificate gives \(0<M'<2.129\), and the independent zero-endpoint bound is \(M(0)>.011412617306884914\). Thus
\[
   M(t)>.011412617306884914-\frac{2.129}{3000}>.01070
\]
throughout the widened interval. The constants use finite Taylor bounds in exact fixed-point arithmetic and interval propagation, not sampled cut checks.

## Scope of the transfer

The original analytic column arguments apply throughout: \(|t|/\tau<.000433\) keeps the quarter hazard inequalities strict, \(0<\lambda<1\) and \(\lambda'<0\) keep the negative rows nested, and the same mixed/negative regression gives their one-edge quadrant comparison. The pointwise mixed survival estimate \(-\partial_t\ell_t(y)\ge L(t)\ell_t(y)\) holds for every \(y\), including clipping by continuity and integration. Averaging over a negative offset preserves this relative bound on each positive-root private row. Therefore the symmetric product color survival decreases uniformly with rate greater than \(.01070\), with no restriction on the magnitudes of its two latent endpoints.

This stronger pointwise estimate also survives cellwise monotone finite \(Y\) projection because its averaging weights are independent of \(t\). Exact rational stages retain signed literal score margins, equal first-coordinate bin masses between nonquarter labels, and all required inequalities. Choose the rational bin masses close to the continuum ones; they need not equal generally irrational continuum masses. Finite nested rank sampling and the original actual transports now apply exactly as in the initial band. A [separate integrated estimate](sixteen-letter-three-negative-one-eighth-band.md) extends the same construction to \([-1/8,0]\) without requiring the stronger pointwise estimate for the kernel.

The widening was obtained by the marked-index worker through a separate bound after averaging at the positive-root proxy. The independent comparison worker verified that route and supplied the sharper derivative proof and exact replay used here.
