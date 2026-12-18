# Sharp finite-moment capacity and the diagonal rarity limit

For the [bilateral activated profiles](gaussian-bilateral-finite-moment-repair.md), let the permitted common interval of rare center values be $K=[u_\ell-\ell,u_\ell]$, with $\ell=.03$, and write $u_h=u_\ell+\delta$,
$$
 \delta=\frac{\epsilon\alpha^2(2/3)}{\sigma'^2+\alpha^2(2/3)}>0 .
$$
The mark is the common independent finite orbit mark. The following capacity is exact within this specified interval. It is not a bound on controllers allowed to distribute rare responses on much larger intervals, use different marks, or change the exterior.

## 1. Exact capacity and literal selectors

For two probability profiles supported in $K$, the leading high-minus-low rare moments can equal the required ideal moment difference through degree $m$ **if and only if**
$$
     T_m(1+2\delta/\ell)\le 3,
 \quad\text{equivalently}\quad
          m\operatorname{arcosh}(1+2\delta/\ell)
                         \le \operatorname{arcosh}3.          \tag{1}
$$
Here $T_m$ is the Chebyshev polynomial, not the free packet score. Subtracting the common independent mark from a finite moment list is triangular, so it suffices to use center profiles. Necessity follows by applying the rescaled Chebyshev polynomial (bounded in $[-1,1]$ on $K$): ideal difference is $T_m(1+2\delta/\ell)-1$, whereas the actual difference is at most 2.

For sufficiency take the $m+1$ rescaled Chebyshev extrema $x_j=u_\ell-\ell(1-\cos(j\pi/m))/2$, in descending order for $m\ge1$. Let $L_j$ be their Lagrange cardinals and set signed selector weights $d_j=L_j(u_h)-{\bf1}_{j=0}$. Since $u_h>u_\ell$, $d_0>0$ and $\operatorname{sgn}d_j=(-1)^j$ for $j\ge1$ by the signs of the Lagrange denominators. Therefore
$$
         \sum_j|d_j|
            =\sum_j(-1)^j L_j(u_h)-1
            =T_m(1+2\delta/\ell)-1 .
$$
They sum to zero, so under (1) the positive and negative parts each have mass at most one. Use the positive part for high, the negative part for low, and add the same leftover point mass at $u_\ell$ to both. Lagrange reproduction gives the desired polynomial differences exactly. The arms previously proved realize **every** center in $K$ with the same strict scope bounds, so this sharper choice uses actual phase selectors and exact finite-array inverse orbits, not merely a moment existence argument. As before, the next monic moment has explicit defect $\prod_j(u_h-x_j)>0$. The base covariance signs, fixed-$W$ tail prefactors and old full-$Y$ extremes are unaffected, and exact covariance at each parameter is achieved by the same mixture of common $B$ modes. Rational selector/fibre approximations realize the true Gaussian limit; exact Gaussian moment and rank values are limiting statements.

In particular the optimal moment capacity here is of order $\alpha^{-1}$ as $\alpha\downarrow0$, since $\delta$ is of order $\alpha^2$. This substantially improves the equispaced sufficient selector construction, while imposing an exact upper limit for every probability selector supported in this common interval.

## 2. Fixed-cut size of the compensating reindex

The 64-rotation invariant $\Lambda$ has a deterministic positive lower bound
$$
             \Lambda\ge\lambda_0=\sigma'\Phi^{-1}(63/64)>.64 .
$$
Indeed every orbit has a rank at least $63/64$; even $\Pr(N(0,1)>1)>1/64$ follows by integrating its density on $[1,2]$. The compensating controller differs from the **unmodified base at the same $\alpha$ and same common $B$ mixture** only in the label sector $\alpha M\le\Lambda\le2\alpha M$, $\min(|h|,|z|)/M\le1/2$, with $M=\max(|h|,|z|)$ and independent old standardized normal $h,z$. For all values of the physical contrast, its probability is at most
$$
          P_{\rm edit}\le 4\exp(-\lambda_0^2/(8\alpha^2)).
                                                               \tag{2}
$$
Use the exact inactive reindex of the shared rank, then couple old labels and the free opposite rank; outside this sector the conditional score is the same. Thus (2) bounds the absolute change of any fixed ordinary mixed rank in either reading. For example the cut $(0,0)$ also has conditional upper-tail-normalized gap change at most $4P_{\rm edit}$ when comparing the difference of the two readings (each rank costs $P_{\rm edit}$, and $\Pr(Y>0)=1/2$); the per-reading normalized change is at most $2P_{\rm edit}$.

For $m\ge2$, $\operatorname{arcosh}3<2$ and $\cosh t-1\le t^2$ for $0\le t\le1$ give $\delta\le2\ell/m^2$ from (1). Since $\delta>.29\alpha^2$ in the parameter range, (2) yields
$$
                    P_{\rm edit}\le4e^{-.24m^2}.             \tag{3}
$$
This is per reading, at any fixed threshold in the Gaussian limit, not an assertion of uniform fixed-point arithmetic approximations over unbounded integer meshes. If the **base is independently recalibrated for exact covariance**, the mixture weights also change, but only by $O(P_{\rm edit}^{1/2})$: use conditional coupling, Cauchy--Schwarz/Hölder and the fixed Gaussian marginal fourth moments to bound each covariance change by a constant times $P_{\rm edit}^{1/2}$, and divide the affine zero-finding displacement by the old opposite-sign slope bounded away from zero. Thus the compensating effect between the two independently calibrated score laws still vanishes, with an exponential-in-$m^2$ bound (possibly half the exponent of (3)).

## 3. What the diagonal $\alpha\to0$ does and does not keep

Let $\alpha_m\downarrow0$ with (1), and fix the base far onset $L$ and any previously chosen bounded edits. At fixed old Gaussian labels, $\Lambda>0$ and $M<\infty$, so eventually the base condition $\Lambda\ge\alpha_m M$ is always on and the compensating sector $\Lambda\le2\alpha_m M$ is off. The old-label active phase becomes exactly the limiting “always activated beyond $L$” base phase for all contrasts at that pair. Thus the conditional quantile coupling converges at fixed score cuts (in fact almost surely eventually at each fixed old label); Gaussian marginals give moment uniform integrability. The two $B$ choices retain opposite covariance signs uniformly, so their exact zero-covariance mixture weights converge to those of the limits, by continuity of the affine equations. The limiting ordinary pair has exact covariance equality, even though the compensating **bilateral** modifications themselves made no surviving fixed-cut contribution.

The limiting ordinary joint laws are still distinct, for a reason different from the vanishing compensation. Conditional on $Y=y\to+\infty$ with fixed coupled old ranks, $T/z\to\sqrt2$, $z/y\to1/5$, the visible label is dominant and the diagonal buffer is off. The always-activated positive reflection arm ends at $.75z$, and the low lower quantile has leading value $-(.75A+\epsilon)z$: reflected points near the endpoint have mass much larger than required, the off positive strand below the hard gate is higher, and the transferred far strand would need $D/z>.75+2\epsilon/A>\sqrt2$ to lie below this value. The high negative arm ends at $-.7z$ and cannot compete with its ordinary extreme-bin low quantile, since $.7c+\epsilon<p$. Thus the limiting high cutoff has leading value $-p z$, and the two limits of $X/y$ conditional on $Y=y$ are
$$
     \frac{d_0}{5/2}-\frac{.75A+\epsilon}{5}
         \quad\hbox{and}\quad
     \frac{d_0}{5/2}-\frac p5 ,
$$
strictly different. Gaussian regression makes the remaining divided exterior term converge to its mean slope. This proves an actual ordinary mixed-cut difference (choose a threshold between the two slopes on a sufficiently far unit $Y$ band, whose subsequent tail is exponentially smaller), despite exact matched covariance. It also proves the limit loses the shared extreme-residual property of every $\alpha_m>0$ member. In particular taking $\alpha\to0$ and taking $Y\to\infty$ do not commute. If instead a family is claimed to keep a nontrivial **compensation** signal in any fixed ordinary threshold, (2) excludes that claim regardless of how the mesh or the selector counts grow.

At moving labels $W=s/\alpha$ the scale is different: $z=(2/3)s/\alpha+O_P(1)$, $h=O_P(1)$, so $\Lambda/M$ can lie in $[\alpha,2\alpha]$ with positive limiting conditional probability whenever the orbit-maximum law charges $[(2/3)s,(4/3)s]$. That law is continuous and unbounded on its support, so such $s$ exist. The absolute $W$ packet probability then tends to zero at a Gaussian rate. There is no contradiction between a nontrivial conditional control opportunity on moving tail packets and (3) for fixed normalized ranks. We do not infer a residual full-law match from either diagonal statement.

**Exact eligible-label exponent at maximal selector capacity.** The minimum of the orbit maximum is actually $\lambda_*=\sigma'\Phi^{-1}(127/128)$: an orbit represented by a first rank $t\in[0,1/64)$ has nearest-endpoint distance $\min(t,1/64-t)$, maximized at the cell midpoint. The eligible-label sector $\{\alpha M\le\Lambda\le2\alpha M,\ \min(|h|,|z|)\le M/2\}$ therefore satisfies
$$
 \lim_{\alpha\downarrow0}\alpha^2\log P_{\rm eligible}
                                  =-\lambda_*^2/8 .
$$
For the upper bound use the true minimum in (2). For the lower bound restrict $\Lambda\le\lambda_*+\eta$ (positive probability for each $\eta>0$), $|h|\le1$ and $|z|$ in a unit interval just above $(\lambda_*+\eta)/(2\alpha)$; for $\eta<\lambda_*$ these satisfy both inequalities for small $\alpha$. Gaussian lower-tail integration and then $\eta\downarrow0$ prove the claim. This is the eligibility exponent, not an assertion that every eligible cell changes its permutation or affects the named cutoff. At maximal capacity in (1), the asymptotic threshold is
$$
  \alpha_m\sim\frac{\sigma'\sqrt{\ell}\,\operatorname{arcosh}(3)}
                    {2\sqrt{\epsilon(2/3)}\,m}.
$$
Consequently the corresponding eligible probability has exact $m^2$ logarithmic exponent $-\lambda_*^2\epsilon(2/3)/(2\sigma'^2\ell\,\operatorname{arcosh}(3)^2)$. The actual rank effect can be smaller.

[Exact checker](../../computations/check_bilateral_diagonal_capacity.py).
