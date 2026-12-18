# A shared active visible phase that also matches the extreme Gaussian regressions

The [first active visible/private phase](gaussian-active-visible-covariance-repair.md) fixes the two complementary crossed covariances, with an explicit remaining joint cut mismatch at $(345,1000)$ forced by differing extreme regression slopes. Here an **unbounded, rare visible swap** removes that tail mechanism without losing chart invariance, commutation, or the covariance repair. In fact an explicit ordinary finite cut still differs, and there is a separate tagged-law obstruction if the transported visible private scalar is marked. Matching extreme regression limits is considerably weaker than matching the entire joint law.

Keep the two target edges $e,f$ and the same one reused source residual $B+H_e+H_f$. Now take
$$
  A=(1-p)/\sqrt2,\quad c=p/\sqrt2,\quad \lambda=1/\sqrt2,
  \quad \epsilon=1-2p=2\lambda(A-c),\quad
  \operatorname{sd}H_e=\operatorname{sd}H_f=\epsilon,
  \quad \operatorname{sd}B=\sigma'=\sqrt{2p(1-p)-2\epsilon^2}>0 .
$$
Use the same fixed Gaussian target ordinary private residuals $Z_e,Z_f$ of sd $1/2$ as in the previous construction. All phases act by a chart's single integral conjugacy and are the identity on physical and parity-multiplicity labels.

## 1. The rare undistorted-standardized swap

On edge $e$, write $u=H_e/\epsilon$ and $z=2Z_f$. When $D_e>0$, exchange the two standardized ranks if the positive one has larger absolute magnitude and that magnitude exceeds $L=1000$. When $D_e<0$, exchange them if the negative one has larger absolute magnitude and exceeds the same $L$ in magnitude. Ties may be left fixed. This test is symmetric under interchanging the two ranks, so the exchange permutes a literal finite pair of equal-sized Gaussian quantile arrays whenever the threshold and sign comparisons are performed on their identical standardized midpoint values. Use the mirror operation on $f$ with $(H_f,Z_e)$. They commute because their registers are distinct; both may read the physical contrast without moving any contrast or physical projector. For large old visible value $Z_f\to+\infty$, at every fixed old hidden label the exchange is eventually on throughout $D_e>0$ and off throughout $D_e<0$; reverse the roles for $Z_f\to-\infty$. The condition on the *dominant magnitude sign* matters: triggering independently on a hidden negative extreme would incorrectly keep the opposite branch active on a fixed positive-measure set of hidden labels.

There are two branches of the common geometry. **Both branches use the same rare visible swap.** In the first branch leave $B$ alone; in the second use the common asymmetric $64$-bin phase on it, with shift $\lfloor j/2\rfloor/64$ in contrast rank bin $j$. The two edges' rotations on the same $B$ add, and all visible swaps commute with them. Choose midpoint fibres with compatible sizes and include the same finite coordinate-subset primitive opposition controls as in the targeted proof. Finite cut laws then pass to the specified conditional Gaussian rank limits by the balanced-fibre and quantile construction. Boundaries of the exchange regions have Gaussian measure zero. All within-chart tests are exact finite conjugacies; the transported visible scalar projector is no longer the untransported literal private coordinate, while the physical and parity projectors are literally fixed.

## 2. Exact covariance calibration at this larger variance transfer

For an active contrast, the change in its hidden score from the rare swap has $L^2$ norm at most
$$
 \epsilon\,12^{1/4}\,\mathbb P(\max(|u|,|z|)>8)^{1/4}<1/320 .
$$
Indeed use Cauchy--Schwarz on $(z-u)^2$ restricted to the event, and $\mathbb E(z-u)^4=12$ independent of the event; $\mathbb P(\max>8)\le4e^{-32}<2^{-30}$ and $\epsilon<.2$. The conditional normal rearrangement covariance $J(t)$ changes by at most this norm, by the quadratic-transport Lipschitz bound with a standard normal target. The visible covariance term is the same in both complementary comparisons, so it cancels their difference.

At the reduced sd $\sigma'$, the exact-rational checker [check_tail_visible_phase.py](../../computations/check_tail_visible_phase.py) certifies that the old no-visible asym phase still has $J(c)-J(-A)>.04$: the discrete sign gap exceeds $.166$, and the midpoint error is $<2\cdot.063$ by the same conditional mean certificate with new sigma. The rare swap therefore keeps it positive. On the no-$B$-rotation branch the pre-swap sign $c-A$ is negative and the same error bound keeps it negative. One mixture of these two sign-opposite, tail-swapped branches exactly repairs both complementary covariance equalities. Rational approximations of the mixture weights by copies give the covariances exactly in the common limit. Mixing a *raw identity* branch instead would reintroduce the tail slope defect, so it is not the construction here.

## 3. Both untagged extreme conditional residual laws coincide

Let $v_Y=5/2$ and $d_0=3p/2+1/2$. As before the ordinary exterior can be written $(X_0,Y_0)$ jointly Gaussian, independent of the relevant old visible $Z$, packet rank $T$, and hidden labels after the inactive shifts are reindexed. Then $Y=Y_0+Z+\lambda T$. Conditional on $Y=y$, realize $(X_0,Y_0,Z,T)$ as their linear Gaussian means in $y$ plus a fixed centered Gaussian residual vector independent of $y$. In particular
$$
                T=\lambda y/v_Y+\widetilde T,\qquad
                Z=(1/4)y/v_Y+\widetilde Z .
$$
Keep a fixed old hidden label in this coupling. As $y\to+\infty$, both $Z$ and $T$ tend to $+\infty$, and the lower active quantile has parameter $u=\Phi(-T)\to0$. For $t=-A$ its value is eventually exactly
$$
                  -A T+2\epsilon Z+B_{+},
$$
where $B_+$ is the value of the main hidden normal at the phase's last contrast bin. Indeed on the last sufficiently positive $D$ bin the active expression is $-AD+2\epsilon Z+B_+$; the displayed threshold tends to $-\infty$ because $-A\lambda+\epsilon/2=-c\lambda<0$. Scores on bounded positive $D$ are far above it, and the unswapped negative $D$ half is bounded below for the fixed hidden labels. Thus its exact conditional $u$-quantile for all sufficiently large $y$ is given by the usual $D=T$ tail cutoff. For $t=c$ it is eventually exactly
$$
                  -c T+H_e+B_{-},
$$
from the unswapped negative $D$ tail (last negative bin, with $D=-T$). The other half is bounded away above this threshold. As $y\to-\infty$ the upper quantiles give the same two formulas with the corresponding extremal $B$ labels exchanged between the two sides; their marginal distributions are the same standard-normal translates on the rank register. The branch without $B$ phase simply has $B_+=B_-=B$.

It follows by this coupled eventual equality that both crossed conditional laws, after subtracting
$$
                         \frac{d_0-c\lambda}{v_Y}\, y ,
$$
converge, as $y\to+\infty$ **and** as $y\to-\infty$, to the same centered Gaussian residual law. Indeed the low tail formula has covariance with $Y$ given by $d_0-A\lambda+\epsilon/2=d_0-c\lambda$, while the high one has $d_0-c\lambda$. Their variances before conditioning are both the fixed source variance: in the low branch $2\epsilon Z$ restores the removed variance $\epsilon^2$, and in the high branch $H_e$ does. Each extremal $B$ term is ordinary normal of variance $\sigma'^2$, independent of the ordinary Gaussians in that formula. Gaussian regression therefore gives the same centered limiting conditional variance as well. The argument holds in each of the two conjugacy branches separately, so also in the covariance-calibrating mixture. This is stronger than equal leading quantile slope: the distinct signs no longer give any difference in these limiting conditional residual distributions. It need not give equality of their finite-$y$ conditional means or laws.

## 4. A single ordinary cut still differs, even with matching extreme tails

The large fixed trigger $L=1000$ makes the rare tail repair invisible enough at a specific finite threshold to certify a remaining difference. First compare either branch with the **same reduced private variance split and the same $B$ phase**, but before the visible swap. Its visible $Z$ is independent of the bounded hidden quantile error. The no-visible regression argument of the [bounded active-visible note](gaussian-active-visible-covariance-repair.md) applies with the even smaller error bound $\sigma'\sqrt{32}+\epsilon<4.1$ and the same two slopes $0.8p$ and $0.4p+.2$. At the fixed literal cuts $X\le345$, $Y\le1000$ it yields an absolute low/high rank gap greater than $.118\,q$, where $q=\mathbb P(N(0,5/2)>1000)$. This lower bound is uniform over all branch mixture weights: it follows from the same one-unit-wide conditional Gaussian argument on each branch, with the same sign, not from their covariances.

Adding the visible swap in a branch changes any one mixed intersection rank by at most its probability of acting on that side. Indeed the fixed-mesh arbitrary-subset opponent formula is $\mathbb E[(a+b-1)_+]$, and after undoing the gauge only the conditional $X$ membership changes; its averaged error is at most the mass of altered ordinary labels and contrast coordinates. The inactive edge still reindexes invisible registers away. Here the per-pair bound is $4e^{-L^2/2}$ by the union bound, and the low/high difference changes by at most $8e^{-500000}$. On the other hand $q>\tfrac14 e^{-200401}$ by integrating the $N(0,5/2)$ density over $[1000,1001]$. Thus the gap remains strict at **$(345,1000)$**, uniformly in the chosen covariance-calibrating mixture. The asymptotic regression match in §3 occurs in a much farther tail and does not imply that this finite ordinary entry agrees.

## 5. A distinct obstruction if the transported visible scalar is observed

The above reasoning deliberately removed the old extreme-$Y$ residual difference from the *untagged* pair. It does not repair the comparison which also tags the target-visible ordinary scalar $Z$ (the transported private label of the target chart). Suppose those triple laws were equal. Conditional on $Z=z$, ordinary Gaussian deconvolution in the two score variables gives, for a.e. active quantile $u$,
$$
  \operatorname{Law}(Q_{-A}^{z}(u,H))
         =\operatorname{Law}(Q_c^{z}(u,H))*N(0,A^2-c^2).
$$
The external $X$ variance difference is $A^2-c^2$ as before; $Y$'s ordinary Gaussian part given $z$ has the same variance and cross covariance in the two comparisons. This is the profile deconvolution from the shared-phase analysis, with $z$ fixed. Fubini permits a common full-measure set for rational Fourier frequencies and suitable sequences $z\to+\infty$ and $u\uparrow1/2$.

For each fixed $0<u<1/2$, now let $z\to+\infty$. In either mixture branch the $D>0$ values of the active source escape to $+\infty$ in probability, for each fixed old hidden label: they have the positive shift $2\epsilon z$ and the remaining $D$ and hidden terms are tight there. The $D<0$ branch remains its old unexchanged one. Apart from the possible null set of conditional quantile discontinuities, the limiting $u$ quantile is the $2u$ quantile of that $D<0$ branch (which has mass precisely $1/2$). Then let $u\uparrow1/2$. For $t=-A$, this branch contains $A|D|$ plus a bounded-in-$D$ main private term and a fixed hidden value, so its upper essential supremum is $+\infty$ for every old hidden label. Its limiting profile diverges in probability. For $t=c$, the branch contains $-c|D|$ and the same type of bounded private term, and its upper quantile tends to a finite essential supremum for each old hidden label. Its profile is tight. This contradicts the fixed Gaussian convolution relation. Hence some finite mixed cut test also marking $Z$ fails; the proof does not locate a specific triple of thresholds nor use the preceding independent untagged cut argument. The chart tests preservation and the joint **untagged extreme residual** comparison above remain valid.

**An explicit finite tagged witness.** One can avoid the successive-limit witness if the target's parity packet score $T$ is also marked separately from the sum $Y$. In the just-described covariance-calibrated family compare the normalized rank of the mixed cut
$$
            X\le60,\qquad 0<T\le 2^{-100000},\qquad Z>1000 ,
$$
where $Z$ is the transported visible private scalar of the indicated target chart. This score-interval mass is the finite alternating sum of ordinary lower-threshold intersection ranks (split by the old $Z$ coordinate after undoing the target gauge); it is not a new primitive cut convention. The two tags have the same positive ordinary probability in the comparisons. Condition on them in the true Gaussian limit. For at least $4/5$ of the old hidden labels, $|H_e|+\sup_d|B'_d|\le20$, since its expectation is less than 4 by the finite-shift $L^2$ bound. On these labels the dominant-sign trigger always swaps on $D>0$ and never on $D<0$: $2Z>2000$ outruns $|H_e|/\epsilon<120$. Write $u=\Phi(-T)$ for the increasing active quantile rank.

For the low $t=-A$ reading, on $D<-300$ the unexchanged active value exceeds 100 because $A>.4$, even after subtracting 20. For $D>0$ it can be at most 100 only if $D>490$, because $2\epsilon Z>1000/3$, $A<.43$, and $|B'_D|\le20$. Its conditional CDF at 100 is therefore bounded above by $1/2-\mathbb P(D<-300)+\mathbb P(D>490)<u$: bound the negative tail from below by its unit interval $[-301,-300]$, the positive tail from above by $e^{-490^2/2}$, and use $1/2-u\le T/2$. Its quantile is strictly above 100. For high $t=c$, the whole $D<0$ half of the active values is at most 20, so its conditional quantile at $u<1/2$ is at most 20. These bounds hold on both mixture branches. The remaining exterior $X_0$ is independent of the tags and reindexed old hidden labels, Gaussian of variance below 2. On good hidden labels apply $\mathbb P(|X_0|\ge40)\le2/40^2$: conditional on the tags the low rank probability for $X\le60$ is below $.202$, while the high one is above $.799$. Thus this specific finite tagged test differs. It is not an untagged comparison of the two total score cuts.
