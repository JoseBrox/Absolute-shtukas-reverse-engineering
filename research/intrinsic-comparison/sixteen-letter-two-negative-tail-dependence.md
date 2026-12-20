# A necessary dependence between first scores on two complementary pairings

Take an actual four-site sign word \(a,b<0<c,d\). In the grouping \(ab|cd\) let \(H,Q\) denote the standardized second scores on the negative and positive edges. In \(ac|bd\) let \(M_1,M_2\) be the two mixed second scores. Write \(U_H,U_1,U_2\) for the corresponding nonquarter first scores. This test assumes the [native one-edge laws](sixteen-letter-four-cell-native-complete.md), disjoint marked products, and the original upper-intersection inequalities on the four crossings \((H,M_i)\) and \((Q,M_i)\), at all pairs of real thresholds. It does not assume that any second score is literally the sum of two assigned site variables.

Under these assumptions, the first scores satisfy
\[
  \Pr(U_H\le -L/5\mid U_1,U_2\le -4L/5)\longrightarrow 1
  \qquad (L\longrightarrow\infty).
\]
In particular the first score of the negative edge cannot be independent of the two opposite mixed first scores jointly. Even allowing nonlocal second scores does not remove this requirement.

## The second-score sum

Let \(v=1-2/\pi\), the variance of a standard half-normal variable. Every signed second score has variance \(v\). In the literal model the covariance of each crossing pair is \(v/2\): the two scores share one independent site variable with the same sign and coefficient of absolute value \(1/\sqrt2\). The stipulated upper-intersection inequalities imply that each actual crossing covariance is at least \(v/2\). Indeed, for variables clipped to \([-R,R]\), their covariance is the integral over the square of the joint upper probability minus the product of the two marginal upper probabilities. The marginals being fixed, comparison holds under the integral; let \(R\) tend to infinity in \(L^2\). Opposite scores are independent by the marked product law.

The variance of \(H+Q-M_1-M_2\) is therefore at most \(4v-2\cdot4(v/2)=0\), and its mean is zero by the literal marginal laws. Thus
\[
 T=H+Q=M_1+M_2\quad\text{almost surely}.
\]
In particular \(H\le T\), since \(Q\ge0\). This equality is a consequence of the four crossing comparisons on one probability space.

## The joint tail

The unsplit native pair is standard bivariate normal with correlation \(\rho\), where \(\rho^2=1-3\log(3)/(8\log(2))>2/5\) since \(3^5<2^8\); in particular \(\rho>63/100\). Set \(\tau^2=1-\rho^2<3/5\). On the nonquarter cells the common first-score density is \(\frac43(1-m_Q(u))\phi(u)\), where \(m_Q(u)\) is the conditional mass of the positive cell at \(U=u\) and \(\phi\) is the standard normal density. On \(u<0\), \(m_Q(u)\le\Pr(Y\ge0\mid U=u)<1/2\) because \(Q\) is supported on nonnegative second scores. The conditional mass of either mixed cell is thus at least \(1/6\).

For every \(u\le -4L/5\), the unsplit conditional second score is \(N(\rho u,\tau^2)\), and \(-L/2-\rho u>L/250\). On either mixed cell, the conditional probability of a second score \(\ge -L/2\) is at most \(6\overline\Phi(L/(250\tau))\), tending uniformly to zero. Set \(F_L=\{U_1,U_2\le-4L/5\}\). The product law of the two *marked pairs*, not just independence of their first scores, gives \(\Pr(T<-L\mid F_L)\to1\). Their common first-score density is bounded below by \(2\phi/3\) on the negative half-line and above by \(4\phi/3\) everywhere. Gaussian tail bounds give \(\Pr(F_L)\ge cL^{-2}e^{-16L^2/25}\) for some \(c>0\) and all sufficiently large \(L\).

The negative-cell law is dominated by four times the unsplit bivariate normal measure. Condition now on the **second** score \(y<-L\) in the unsplit law. The conditional first score has mean \(\rho y\) and variance \(\tau^2\), so
\[
 \Pr(H<-L,\ U_H>-L/5)
 \le 4\overline\Phi(L)\overline\Phi\bigl((\rho-1/5)L/\tau\bigr)
 \le e^{-13L^2/20}.
\]
For the last estimate use \(\overline\Phi(t)\le e^{-t^2/2}/2\) for \(t\ge0\) and \(1/2+(43/100)^2/(2\cdot3/5)>13/20\). This exception is negligible relative to \(\Pr(F_L)\). Since \(H\le T\), the claimed conditional probability follows.

## Consequence for the previous star construction

The [positive-root star construction](sixteen-letter-full-native-positive-root-mixed-star.md) uses independent half-normal site variables \(x_i\) and independent uniform site variables \(r_i\). It selects each first score from its conditional law \(K(du\mid x_i,x_j)\) with the uniform variable \(r_i+r_j\bmod 1\). Suppose the same rule is used for the three nonquarter edges on this two-negative word. Conditional on the full slots of \(a,b\), the two mixed first-score events use independent other sites, and their probabilities depend on \(x_a,x_b\) but not on \(r_a,r_b\). Therefore even after conditioning on \(F_L\), the conditional law of \(U_H\) given \(x_a,x_b\) is \(K(du\mid x_a,x_b)\).

For \(u\le-5\) this kernel has density \(R_u(x_a)R_u(x_b)\) relative to the common first-score law. Uniformly in \(x\), \(R_{-s}(x)=O(1+s)\) for \(s\ge5\). To see this, condition the literal mixed second score \(Y=(x-N)/\sqrt2\) on the positive endpoint \(x\). Its density divided by the mixed second-score density is
\[
 \sqrt\pi\,\frac{\phi(|y|)}{\overline\Phi(|y|)}
     e^{-x^2/2+\sqrt2xy}\,\mathbf 1_{y\le x/\sqrt2}.
\]
Averaging this ratio under the native mixed \(Y\) law at \(U=-s\) gives \(R_{-s}(x)\). The exponential factor is at most one for \(y\le0\), and at most \(e^{1/625}\) on \(0<y\le s^{-2}\), the positive support of the [native low-tail allocation](sixteen-letter-four-cell-explicit-tail-seams.md). The normal hazard is bounded by a constant times \(1+|y|\), by Gaussian tail bounds. Finally the mixed cell has conditional mass at least \(1/6\), so its conditional first absolute moment of \(Y\) is \(O(1+s)\) by the unsplit Gaussian law. This proves the uniform bound. Consequently
\[
 \sup_{x_a,x_b}K((-\infty,-L/5]\mid x_a,x_b)
 \ll \int_{L/5}^\infty (1+s)^2\phi(s)\,ds\longrightarrow0.
\]
Thus this particular rule cannot be reused on the two-negative word, irrespective of how its second scores are constructed. This does not invalidate its original positive-root star or exclude a different rule on the new sign word.

A nonlocal dependence of the required form is compatible with disjoint first-score products alone. If \(A_i\) are independent uniforms, take the common first-score quantile at \(\max(A_i,A_j)^2\) for each edge. Disjoint edges are independent; both opposite mixed first scores being below a threshold forces all crossing first scores below that threshold. This example does **not** solve the native joint first- and second-score problem.

The obstruction also passes to weak limits of finite joint-score laws with the indicated opposite marked products, calibrated marginals, and four crossing comparisons. Tightness follows from the one-dimensional marginals and the fixed-cut comparisons pass at the atomless limits. For the specific kernel exclusion, the joint first-score law must converge to the stated kernel construction; convergence of its separate first-score marginals is not enough.
