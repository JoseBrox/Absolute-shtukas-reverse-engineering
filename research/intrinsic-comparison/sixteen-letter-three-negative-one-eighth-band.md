# An exact native first-coordinate interval of width one eighth

On an actual three-negative word the [common mixed-star construction](sixteen-letter-three-negative-native-score-band.md) works on the explicit standardized interval \([-1/8,0]\). One common first-coordinate score retains every native cut in the interval jointly with the full second-score axis. All three mixed second coordinates retain their literal joint law, including unequal cutoffs, on the prepared exact finite stages. The tails of the first score may be collapsed outside this interval. The result does not recover the complete native first score or add joint first-/second-coordinate comparisons on the star.

This extends the [smaller interval's pointwise proof](sixteen-letter-three-negative-wider-score-band.md) by averaging at the positive proxy before taking a derivative bound. It preserves the same actual rooted transports and disjoint marked products. A [sharper quarter estimate](sixteen-letter-three-negative-three-sixteenths-band.md) extends the same construction to \([-3/16,0]\).

## Exact cutoff intervals

Use the definitions \(a=t/\tau\), \(c=\Phi(a)\), \(p_t(v)=\Phi(a+\kappa v)\), \(q(v)=2\overline\Phi(v)\), and let \(v_*(t)\) be their unique crossing \(p_t(v_*)=q(v_*)\). Set
\[
 P(t)=\int_0^\infty p_t(v)\phi(v)\,dv,\qquad
 R(t)=\int_0^\infty\min(p_t(v),q(v))\phi(v)\,dv.
\]
Use the same binary-column mixture at every cutoff, with
\[
 \lambda(t)=\frac{2P(t)-c(t)}{3(R(t)-c(t)/4)},\qquad
 \nu_t=1-\frac{4P(t)+c(t)}3 .
\]
The mixed low probability at positive \(Y\) is \(c\); at \(Y=-v<0\) it is \((1-\lambda)c+\lambda\min(1,p_t(v)/q(v))\). In each column give the remaining native mass to its actual sign cell. As before, this has the required signed margins and common first-coordinate law on the three nonquarter labels.

The [exact replay](sixteen-letter-three-negative-one-eighth-band.js) divides the interval into 250 closed strips of width \(1/2000\). At each endpoint it finds a certified crossing bracket; \(v_*'<0\) then encloses the root throughout each strip. It uses the closed derivatives
\[
 P'(t)=\phi(t)\Phi(-\kappa t),\qquad
 R'(t)=\phi(t)\left[\Phi((v_*(t)+\rho t)/\tau)-\Phi(\kappa t)\right]
\]
on the full strip. Starting from the exact directed value at zero, subtracting the strip width times each derivative interval encloses the integral at the next endpoint. Both derivatives are positive, so their endpoint enclosures also bound each full strip. This is interval integration on the continuum, not testing pointwise samples. The resulting bounds certify \(0<\lambda<1\), \(\lambda'<0\), strict quarter feasibility and nesting, and the same negative and mixed table comparisons at every cutoff. The two quarter hazard bounds in the earlier proof are respectively greater than \(0.0047877\) and \(0.1193988\); the pointwise mixed survival relative decay is greater than \(0.4074174\).

## The stronger integrated estimate

Put \(A=1-c\). For negative second score let \(B=(1-p_t/q)_+\), so the mixed high probability is \(\ell=(1-\lambda)A+\lambda B\). On positive second score use \(\ell=A\), equivalently \(B=A\). The normal hazard inequality gives \(-B'\ge(c'/A)B\) for the nonnegative complementary term, with the same integrated conclusion through a clipping point.

For positive proxy value \(x\), average \(\ell\) against the independent negative magnitude and call the result \(g_t(x)\). The event that the magnitude is at most \(.247\sqrt2\) has probability greater than \(.27\) and forces \(Y\ge-.247\) for every \(x\ge0\). On \(Y\ge-1/4\) the complementary term \(B\) is at least \(13/48\); this follows from \(q(v)\ge .8\) and \(p_t(v)\le7/12\) on the negative part, and \(A\ge1/2\) on the positive part. On this whole interval,
\[
  g_t(x)\ge G(t):=(1-\lambda)A+.27\lambda(13/48).
\]
Average the component derivative before bounding the denominator. The identity \(g=(1-\lambda)A+\lambda\mathbb E B\) and \(\lambda'<0\) give
\[
 -g'/g\ \ge\ c'/A+(\lambda'/\lambda)(A/g-1)
 \ \ge\ c'/A+(\lambda'/\lambda)(A/G-1).
\]
For \(K_t(x,z)=g_t(x)g_t(z)/\nu_t\) the replay certifies relative decay greater than \(0.3261544\) uniformly on every strip and proxy pair, with \(G>.1122438\) and \(K_t<.778416\). Thus a single symmetric conditional rank defines one nested first-coordinate score. It is the integrated bound, not a purported pointwise bound on the derivative of \(K\) from a single \(Y\) value, that certifies this width.

## Exact finite projection and the physical scopes

Use the signed monotone quantile projections to the exact finite second-score margins. The averaging weights within a score atom do not depend on \(t\), and hence the component derivative inequality transfers. Also the finite mixed cumulative probability below \(-.247\) eventually exceeds the native mixed cumulative probability at \(-.25\), by their strict separation and convergence. Every finite mixed atom at least \(-.247\) therefore has native preimage at least \(-.25\). The corresponding finite negative magnitude probability is eventually greater than \(.27\), so the same \(G\) bound and strict color decay apply at the prepared finite stages. For finitely many score cutoffs, rationalize close enough to preserve the strict kernel tests, with exact finite signed margins and common nonquarter bin masses. Refining the named cutoffs then gives the native interval.

The color remains sign-blind off the quarter in the actual three-negative carrier. The second score uses the transported positive role and the conditional negative-offset draw as in the binary construction. This retains both rooted branches and disjoint endpoint products without resetting an inactive carried sign to a pure endpoint sign.

The one-eighth widening and directed certificate are due to the independent comparison worker. The marked-index worker separately replayed all 250 directed strips, checked the two scalar lower bounds and validated the finite preimage, integrated decay, and physical carry arguments.
