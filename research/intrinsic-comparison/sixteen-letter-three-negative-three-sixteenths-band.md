# Extending the native score interval to three sixteenths

The construction for the actual three-negative mixed star admits one nested first-coordinate score on the standardized interval \([-3/16,0]\). It gives the same native projection and exact literal joint law of the three mixed second coordinates as the [one-eighth interval](sixteen-letter-three-negative-one-eighth-band.md). The actual rooted carries, disjoint edge products, and finite preparation are unchanged. This is a wider interval, not a reconstruction of the first score outside the interval. The [symmetric-kernel criterion](sixteen-letter-full-native-positive-star-color-kernel-criterion.md) states the remaining feasibility problem and proves an exact finite lift if it is solved.

## A sharper quarter estimate

For a left cutoff \(t\), put \(s=-t/\tau\). On positive second score \(Y=v\), the native lower column probability is \(\Phi(-s-\kappa v)\). The positive-quarter residual is feasible if
\[
  \frac{\Phi(-s-\kappa v)}{2\overline\Phi(v)}
\]
is nondecreasing in \(v\ge0\), since its value at zero is the prescribed lower probability in the mixed cells. Its logarithmic derivative is \(h(v)-\kappa h(\kappa v+s)\), where \(h\) is the standard normal hazard. The earlier uniform bound based only on \(h(0)\) loses too much on this wider interval.

Let \(s_{\max}=3/(16\tau)\). On each cell \([j/400,(j+1)/400]\) through \(v=1.5\), monotonicity of \(h\) gives the lower bound
\[
 h(j/400)-\kappa h\!\left(\kappa(j+1)/400+s_{\max}\right).
\]
The [directed integer replay](sixteen-letter-three-negative-three-sixteenths-band.js) finds a uniform lower bound greater than \(0.0045539304\) on these 600 full cells. For \(v\ge1.5\), the exact inequality \((1-\kappa)1.5>s_{\max}\) gives \(\kappa v+s\le v\), and hence the derivative is at least \((1-\kappa)h(v)\ge(1-\kappa)h(0)\). This proves the unbounded positive tail, without extrapolating the grid. The separate lower bound for quarter nesting, \((1-\kappa^2)h(0)-\kappa s\), remains positive.

The same exact integration of the closed cutoff derivatives on 375 strips of width \(1/2000\) gives strict uniform lower bounds:
\[
\begin{array}{ll}
\text{pointwise mixed relative decay} & .3184558777,\\
\text{positive-endpoint averaged survival} & .1122438591,\\
\text{integrated symmetric kernel decay} & .2354428177,\\
\text{quarter cutoff nesting margin} & .0524258810,\\
\text{kernel capacity reserve} & .1885639887 .
\end{array}
\]
The sign-cell feasibility, negative/mixed quadrant comparison and nested common private score thus follow by the same arguments on the whole widened interval.

The finite transfer uses the same fixed preimage separation at \(-.247\) and \(-.25\) and the same exact rational signed margins. In particular it does not treat the real Gaussian bin masses as exact finite rational weights. At each prepared stage the full three-edge mixed second-score law is exact and the shared score is nested; at a changed carried sign the second score still uses the actual transported cell.

The sharper quarter estimate is due to the independent marked-index worker. Its directed bounds and unbounded tail proof were checked separately by the independent comparison worker.
