# Exact native scores on a right tail and a positive fraction of every left tail

The [common nonquarter construction on all sixteen words](sixteen-letter-common-nonquarter-scores-all-sign-words.md) can retain the exact native first–second score law throughout
\[
 R=[171/50,\infty),\qquad
 E=\{u\le-6:\{u^2\}<4/25\},
\]
where \(\{u^2\}\) is the fractional part. The set \(E\) contains more than \(7.92\%\) of the native first-score mass in **each** tail \((-\infty,-w]\), \(w\ge6\). A residual coupling preserves the earlier one-edge upper-quadrant comparison at **all** thresholds, not just on the retained sets. The exact nonquarter second-score panels, both rooted transports, opposite marked products, and the original separate quarter reference are unchanged. This does not identify the entire native joint law outside \(E\cup R\) or settle arbitrary adjacent comparisons.

## Conditional probability available for retention

Use the [accepted complete native law](sixteen-letter-four-cell-native-complete.md), including its unchanged [outside tails](sixteen-letter-four-cell-explicit-tail-seams.md). Write \(T=1-\Phi\) for the standard normal tail, \(\phi\) for its density, and \(\tau^2=1-\rho^2\) for the conditional variance in the unsplit Gaussian pair. At a fixed negative second score \(Y=-v\), the native unsplit law for \(w=-U\) is \(N(\rho v,\tau^2)\). The negative column weight is \(q_H(v)=2\int_0^v\phi\), and the combined mixed column weight is \(q_M(v)=2T(|v|)\).

Put \(\delta=4/25\). Under \(t=w^2\), the retained set takes the first \(\delta\) part of each unit cell. For an absolutely continuous nonnegative density \(g\), its integral on a retained part is at most \(\delta\) times the cell mass plus \(\delta\) times the variation in that cell. For \(g(t)=\phi_\tau(\sqrt t-\rho v)/(2\sqrt t)\) on \(t\ge36\), the total variation is less than \(.102\): differentiate in \(w\) and use \(\int|\phi_\tau'|=2\phi(0)/\tau\) and \(w\ge6\). For \(v\ge5\), \(q_H>.999\), so the retained left mass conditional on a negative score and type \(H\) is at most \(\delta(1+.102)/.999<.17650\). When \(v\le5\), the entire \(U\le-6\) conditional mass is less than \(.00042\): use the Gaussian tail with mean at most \(5\rho\) when \(v\ge1\), and for \(v\le1\) use the exterior selector bound \(\min(1,w^2v)\) against \(q_H(v)\ge v/3\). That last factor cancels the small column weight, leaving a Gaussian truncated second moment.

For a mixed edge the forced low-tail part occurs only in \(|v|\le w^{-2}\) and contributes less than \(10^{-6}\). The extra part on negative \(Y\) is supported beyond the native threshold \(b(v)=\rho v+\tau z(v)\), with \(T(z(v))=.49q_M(v)\). On the squared coordinate above \(t_0=\max(6,b(v))^2\) the density is decreasing. Integration by parts against the centered periodic indicator of the bands bounds its retained proportion by \(\delta[1+(1-\delta)\cdot .94]\): the periodic primitive has oscillation \(\delta(1-\delta)\), and \(g(t_0)\) divided by the Gaussian mass beyond \(t_0\) is less than \(.94\) by the normal hazard bound \(h(x)\le x+.8\). Multiply by \(.49\) for the extra selected threshold tail. This bounds the exact native conditional left contribution, not a rescaled approximation of it.

For the right-hand region inside \(U<5\), use the actual negative-side mixed selector
\[
 s_u(v)=\sigma(A(u)+L(v)),\qquad \sigma(z)=1/(1+e^{-z}).
\]
It decreases in both variables and its mean under the truncated native row is at least \(22/75\) by the accepted column cap. Set \(u_0=81/50\) and \(\epsilon=41/1000\). The exact column mass and monotonicity give
\(s_{u_0}(\epsilon)\le q_M(\epsilon)/\Pr(-5<U\le u_0\mid Y=-\epsilon)<.983415\).
For \(3.42\le u<5\) the truncated native probability of \(v<\epsilon\) is less than \(.207708\), by the conditional Gaussian tail ratio. Applying the mean bound to
\(s_u=c_us_{u_0}/(1-s_{u_0}+c_us_{u_0})\), where \(c_u=e^{A(u)-A(u_0)}\), gives \(c_u>.001444\). Thus the negative-cell selector \(h_u=1-s_u\) satisfies \(h_u/h_{u_0}\le1/c_u\). The column contains at least \(h_{u_0}(v)\Pr(u_0\le U\le3\mid Y=-v)\). Taking the ratio with the upper interval \([3.42,5]\) cancels \(h_{u_0}(v)\), and the Gaussian ratio is largest at \(v=0\) by exponential tilting. The resulting upper bound, plus the separately bounded \(U\ge5\) part, is \(<.179551\). When \(v\ge5\), the entire right probability is instead bounded by \(T((3.42+5\rho)/\tau)/q_H(v)<10^{-14}\). This separation of ranges avoids adding two conditional maxima that cannot occur on the same row.

For mixed edges the central positive-\(Y\) conditional density on the right is bounded by \(4.51(16/5)B(u)\phi(u)\), using the accepted positive-cap and multiplier bounds, where \(B(u)=\Pr(Y<0\mid U=u)\). On the central negative-\(Y\) part the decreasing mixed selector only lowers the upper conditional Gaussian fraction relative to the center interval. The exterior \(U\ge5\) contribution is the [already bounded native right tail](sixteen-letter-common-six-first-scores-positive-native-tail.md#the-accepted-positive-tail-fits). Combining these bounds gives the following safe conditional bounds on the retained union \(B=E\cup R\):
\[
 \sup_y\Pr(U\in B\mid Y=y,H)<.181,\qquad
 \sup_y\Pr(U\in B\mid Y=y,M)<.152,\qquad
 \pi(B)<.0005 .
\]
The two mixed labels have the same normalized tables here. The [independent directed replay](sixteen-letter-native-right-and-thick-left-retention-independent.js) checks the finite normal-integral and cap constants with outward rational bounds.

## Every left prefix has the correct comparison sign

Let \(E_w=E\cap(-\infty,-w]\) for \(w\ge6\). Past \(\sqrt{\lceil w^2\rceil}\) each entire squared cell retains at least a fraction \(\delta\) of the standard normal tail, by decreasing density in the squared coordinate. The ratio of the two standard normal tails at these thresholds is greater than \(1/2\), by integrating \(h(x)\le x+.8\). On that tail the actual first-score density is between \(.99(4/3)\phi\) and \((4/3)\phi\), since a quarter requires \(Y\ge0\). This proves the claimed \(7.92\%\) fraction. The same periodic integral estimate gives
\[
  .09T(w)<\pi(E_w)\le 2\delta T(w).
\]

For each of \(H,M\), the conditional probability of this left prefix crosses its marginal at most once as \(v=-Y\) increases. Here are the bounds using the exact native low exterior:
- For \(0<v\le1\), or for nonnegative \(Y\) on a mixed edge, the prefix probability is less than \(.02T(w)\). Use \(q_H\ge .75v\) for \(v\le .3\) and the selector bound \(w^2v\) to cancel \(v\); the truncated second-moment bound starts at a standardized cutoff at least \(1.25w\). For \(.3\le v\le1\) use \(q_H>.14\), and for the mixed negative rows use \(q_M>.2\); the standardized cutoff is at least \(1.157w\). In the mixed positive rows only the forced strip contributes.
- For \(1\le v\le2w/3\), the extra-tail boundary \(b(v)\) lies below \(w\); indeed the normalized cutoff differs from \(v\) by less than \(.021/v\). The selector weights in the integrals over \(E_w\) are now fixed functions of \(w\). The Gaussian density divided by \(q_M(v)\) increases there. For \(H\) its logarithmic derivative is at least \((\rho/\tau)v-q'_H(v)/q_H(v)>.823-.73>0\). Thus both conditional prefix probabilities increase through this range.
- For \(v\ge2w/3\), they exceed \(2\delta T(w)\). Past a cutoff above the shifted Gaussian mean, complete squared cells capture at least \(\delta/3\) of its upper tail: the move to the next squared cell costs at most a factor three by the hazard bound. If the mean is already above \(w\), the variation estimate gives at least \(\delta/3\) of total mass instead. On the late negative rows the \(H\) selector is at least \(.007\); if \(w\) is above the mean, the standardized cutoff is at most \(.75w\), and \(T(.75w)>1000T(w)\). For \(M\), past \(\max(w,b(v))\) use its extra selector coefficient \(>2/3\); if \(b(v)\) dominates, its unsplit selected tail is exactly \(.49q_M(v)\), and otherwise the same \(.75w\) bound applies.

Since the integral of the conditional probability minus its mean is zero, this single-crossing pattern implies \(\Delta(E_w,d)\le0\) for every \(d\), where \(\Delta(A,d)=\Pr(U\in A,D>d)-\pi(A)\Pr(D>d)\) in the appropriate nonquarter type. The right-set excess \(\Delta(R,d)\) is nonnegative by the accepted native comparison. This step uses the actual outer allocation, not just covariance of a Gaussian pair.

## Residual repair and finite allocation

Let \(c=1-\pi(B)\), \(\kappa\) be the exact second-score marginal, and \(a(y)=\Pr_{\rm native}(U\in B\mid D=y)\). The required residual second-score marginal is \((1-a(y))\kappa(dy)\); couple it increasingly with the residual first-score marginal \(c\pi_C\). Use a fraction \(\lambda=.002\) of this exact increasing coupling, and fill the remaining residual row mass from the fixed \(\pi_C\). This retains the native measure on \(B\) and both prescribed margins.

For a first-score lower cut \(t\) and second-score upper cut \(d\), put \(p=\pi_C(U\le t)\), \(q=\Pr_C(D>d)\), and \(r=\Pr(D>d)\). The resulting lower–upper excess equals
\[
 \Delta(B\cap\{U\le t\},d)+cp(q-r)
       -\lambda c\min(pq,(1-p)(1-q)).
\]
Above \(R\) the upper law is native. Between \(-6\) and the right threshold the unrepaired first two terms are \((1-p)\Delta(E,d)-p\Delta(R,d)\le0\). For \(t<-6\) the first term is nonpositive by the left-prefix calculation. If \(q>r\), then \(c(q-r)\le\min(\pi(B)r,a_*(1-r))\) for \(a_*=.181\), and each of \(cq,c(1-q)\) is at least \(1-a_*\) times the corresponding full marginal tail. The correction dominates whenever
\[
 \lambda(1-a_*)\ge\max\!\left(\pi(B),\frac{a_*p}{1-p}\right).
\]
That holds here because \(\pi(B)<.0005\) and \(p\le \pi(U\le-6)/c<2\cdot10^{-8}\). This proves the original one-edge upper comparison at every cut.

The retained native part and the increasing residual fraction form the active subprobability for the opposite-pair allocator. Its row mass is at most \(a_*+\lambda(1-a_*)=.182638<1-\sqrt{2/3}\). Thus the three matching-hit probabilities still sum to less than one, and their active and inactive average measures are common across words, including private quarter slots. The finite construction keeps separate probability submeasures for \(E,R,C\) even if an output label contains several squared bands. Monotone literal endpoint rounding preserves the prefix signs by the earlier ordered-threshold argument and preserves the conditional caps by averaging. With fixed rational second-score margins the cap and prefix comparisons are linear in these tagged tables; approximate jointly by rational tables satisfying them. The increasing residual coupling is then computed by exact quantile interval overlaps. The same stamped integral transports and opposite products apply. Only the limiting measure is identified with the continuous native measure on \(E\cup R\).
