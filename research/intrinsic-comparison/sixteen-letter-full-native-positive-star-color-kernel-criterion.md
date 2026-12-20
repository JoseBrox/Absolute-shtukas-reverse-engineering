# A symmetric kernel criterion for the full native positive-root mixed star

The [native score band](sixteen-letter-three-negative-three-sixteenths-band.md) gives exact three-edge second-score laws with a common first-coordinate score cut down to a fixed interval. The separate [full comparison](sixteen-letter-full-native-positive-root-mixed-star.md) now verifies feasibility for this criterion. This note identifies a precise symmetric-kernel problem and proves that a solution gives exact finite star comparisons converging to the full native score pair. The criterion is for this particular endpoint-local comparison, not a necessity for every conceivable model of the original sixteen letters.

## The canonical endpoint marginal and symmetric kernel

Let \(\zeta\) be the positive half-normal magnitude law. On a single mixed edge, take independently \(x,a\sim\zeta\), representing the positive site and the magnitude of the negative site, and put \(Y=(x-a)/\sqrt2\). Draw \(U\) from the exact selected native mixed reference conditional on \(Y\). Denote the resulting law of \((x,a,U)\) by \(\Psi\), the common first-coordinate marginal by \(\pi\), and the \((x,U)\) marginal by \(\nu(dx,du)=\zeta(dx)m_x(du)\). The sought law \(\Gamma(dx,dz,du)\) must be symmetric in \(x,z\), have exact pair marginal \(\zeta(dx)\zeta(dz)\), and have \((x,U)\) and \((z,U)\) marginals both equal to \(\nu\). It would give one sign-independent conditional first-coordinate rule for the two private endpoint values.

For finite magnitudes and score bins, feasibility of this symmetric coupling is equivalent to
\[
 2\sum_{x,u}\zeta_x m_x(u) f(x,u)
 \ \le\
 \sum_{x,z}\zeta_x\zeta_z\max_u\{f(x,u)+f(z,u)\}
\]
for every real array \(f\). The right side is the support function of the possible endpoint marginal tables: for each unordered pair one may choose the same maximizing score in both directions. Compact convex separation then proves sufficiency as well as necessity.

Equivalently, test finite nested partitions of both coordinates with mesh tending to zero on compact sets and with expanding truncation intervals, using the exact masses of \(\zeta,\pi,\nu\). If all these tests are feasible, lift each finite table by the independent coordinate laws within its bins. The pair marginal in the two magnitudes is then exactly \(\zeta\otimes\zeta\), and all one-dimensional marginals are fixed, yielding tightness. A weak subsequential limit matches the two required marginals at every earlier partition: the fixed atomless coordinate marginals give zero boundary mass. The partitions determine the desired measures. Checking only some meshes does not prove this criterion.

## Conditional transfer to exact physical stages

Suppose such a continuum \(\Gamma\) exists. Quantize \(x,a\) separately by increasing quantile maps to the actual positive magnitude law of an odd-binomial physical stage, and use the same maps on both magnitude coordinates of \(\Gamma\). Quantize \(U\) to a convergent common rational nonquarter grid. The rounded version of \(\Psi\) has an exact independent pair of literal magnitude laws, so its score
\[
 D_n=(x_n-a_n)/\sqrt2
\]
has the exact literal mixed marginal, and the rounded \((x_n,U_n)\) law matches the one from \(\Gamma\).

The needed mixed quadrant comparison survives rounding the endpoints separately. Conditional on the original raw difference \(t=x-a\), the signed endpoints have the representation
\[
  x=t/2+Z,\qquad -a=t/2-Z,\qquad
  Z\sim N(0,1/2)\ \text{conditioned on}\ Z\ge |t|/2.
\]
At a fixed conditional tail quantile, the derivative of \(Z\) in its lower truncation point \(r\) is \(h(\sqrt2 r)/h(\sqrt2 Z)\le1\), by the increasing normal hazard. As \(r=|t|/2\) is \(1/2\)-Lipschitz, both signed endpoints can be coupled to increase with \(t\). Hence for every rounded mixed score cutoff, its conditional upper probability given \(Y\) is nondecreasing. By definition \(U\) is independent of the endpoint magnitudes conditional on \(Y\) in \(\Psi\). The original integrated quadrant comparison for \(U,Y\) can be integrated against this increasing conditional upper probability, proving the comparison for \(U_n,D_n\). No pointwise stochastic monotonicity of the canonical \(U\) conditional on \(Y\) is assumed.

Rationalize the rounded finite tables together: keep the exact two magnitude-product laws for \(\Gamma\) and \(\Psi\), require their linked \((x_n,U_n)\) margins to agree, retain the shared rational first-coordinate marginal, and impose the mixed quadrant inequalities. With fixed marginals the latter inequalities are linear. The preceding rounding gives a feasible real point, so one can choose rational points arbitrarily close. For \(H\) use the monotone marginal quantile transfer of its original reference with the same finite first-coordinate marginal, and for \(Q\) retain the original opposite literal ordering and its compatible conditional reference.

Put iid positive private latent slots at all sites, and use the symmetric edge rule \(\Gamma\) for the first coordinate in the actual one-positive word. On a mixed edge use the latent at the physical positive endpoint and the selected first score to draw its negative magnitude from the conditional tagged table \(\Psi\). Given the whole private slot of the positive root, each leaf then has an independent draw with exactly the original conditional translated negative law, by the linked margin and the exact product margin of the tagged table. This reproduces the complete literal mixed star in all its second coordinates. The scores on disjoint edges use disjoint endpoint data and private ties. Inside this actual sign-count branch the first-coordinate rule is sign-independent off the quarter, so it travels on inactive as well as active branches; the output second-coordinate lookup uses the actual transported sign and positive role. Other sign-count branches can use private compatible rules rebuilt from the same reference. They do not inherit an extra joint-star statement.

## A sufficient continuum certificate with outer colors removed

When \(m_x\) has densities \(R_u(x)\) with respect to \(\pi\), the product \(R_u(x)R_u(z)\) already supplies the desired degree in each score color, but its sum over colors need not be one. Set
\[
 C(x,z)=\int R_u(x)R_u(z)\,\pi(du),\qquad
 V(x)=\int(R_u(x)-1)^2\,\pi(du).
\]
The row integral of \(C-1\) against \(\zeta(dz)\) is zero. If there is a nonnegative measurable \(w\) with \(\int w\,d\pi=1\) and
\[
  w(u)\,V(x)\le R_u(x)^2\quad\text{for almost every }(x,u),
\]
then
\[
  K(du\mid x,z)
  =\{R_u(x)R_u(z)-w(u)(C(x,z)-1)\}\,\pi(du)
\]
is an exact solution. Normalization and degree are direct. Positivity uses \(C-1\le\sqrt{V(x)V(z)}\) and the displayed bound, including the trivial constant row if \(V=0\). One may take \(w\) below the essential infimum of \(R_u(x)^2/V(x)\) if that upper envelope has integral at least one; an infinite envelope can be truncated before normalization.

In particular the outer colors \(T\) can be kept as exact product terms by requiring \(w=0\) on \(T\). If their pair load \(\int_T R_u(x)R_u(z)\pi(du)\) is bounded by \(\varepsilon\), write \(B=T^c\), \(\tau=\pi(T)\), \(\beta(x)=\int_B R_u(x)\pi(du)\), and
\[
  V_B(x)=\int_B (R_u(x)-\beta(x)/\pi(B))^2\,\pi(du).
\]
Then \(V(x)\le V_B(x)+(\varepsilon+\tau)/\pi(B)\). Indeed the outer centered second moment and the core mean shift together have that bound, using \((\int_T R\,d\pi)^2\le\varepsilon\tau\). Consequently one may use this explicit upper envelope in the sufficient test while changing only the central colors. This turns the remaining step into an all-values bound for the actual central native response, not an extrapolation from finite sampled profiles. The separate full comparison verifies this feasibility by allocating exterior endpoint pairs first and checking the shifted compact reserve.

The criterion, endpoint rounding argument, and symmetric correction are due to the marked-index construction worker, with complementary outer-color and finite correction bounds from the paired worker. The exact logical implications were independently checked; no numerical feasibility assertion is part of this theorem.
