# A moving triangular rank packet with common exact covariance

A raw threshold can move to infinity without making its affected rank fraction vanish: this happens when the threshold belongs to a refining **rank packet**, not to physical Gaussian score labels. Here is an explicit two-digit integral construction with a fixed ordinary mixed-rank effect. A deterministic fine contrast threshold and a slow private-selector implementation of the same half swap give different fixed ranks, even after making **all compared covariances equal to the same number**. This does not contradict the rarity bound for controls supported on escaping Gaussian-label sets.

## 1. Two implementations of the identical half swap

Keep the named low and high comparisons, $t=-A,c$, $\lambda=1/\sqrt2$, and $\epsilon=1-2p$. For clarity reserve a very small covariance knob from the outset. Set $\eta=1/1000$ and take one source residual
$$
  B+H_e+H_f+P_e+P_f,\qquad
  \operatorname{sd}(H_g)=\epsilon,\quad
  \operatorname{sd}(P_g)=\eta,\quad
  \operatorname{sd}(B)=\sigma''=\sqrt{\sigma'^2-2\eta^2}.
$$
Here $\sigma'^2=2p(1-p)-2\epsilon^2$ is the earlier reduced variance, so the total source variance is unchanged. Split each target visible three-class residual into $Z_g+W_g$ of independent standard deviations $\zeta=\sqrt{1/4-\eta^2}$ and $\eta$ respectively. These are Cartesian Gaussian scalar registers apart from the literal physical axes. Use the prior two complementary main $B$ choices: no rotation, or the common asymmetric 64-bin contrast winding on its one shared rank. Other than the knob below, the only visible edit in this theorem is the following compact exchange; no far swap or asymptotic extreme matching is needed.

For target edge $e$ put $h=H_e/\epsilon,\ z=Z_f/\zeta$. The compact ON operation is the signed exact standardized swap of $[-8,8]\times[180,220]$ with its appropriate inverse box: on $D_e>0$ use the ordinary swap, on $D_e<0$ the reflected swap. Thus for forward labels in that box it adds $K\operatorname{sign}D_e$ to the source score in place of $H_e$, with $K=\epsilon z$. Off means leave these labels fixed. Use the same reflection on the distinct pair $(H_f,Z_e)$.

**Slow implementation.** An independent invisible common selector chooses ON everywhere along each active contrast with probability $1/2$, else OFF. Both mirrored edges use the same selector. The quantile of the active score is taken conditional on that selector.

**Fast implementation.** Take $n$ even. Subdivide each coarse equal-rank active contrast cell into $n^2$ fine ranks, with digits $1\le i,j\le n$. In each coarse cell use ON when $i+j<n+1$, and also on the tied diagonal $i+j=n+1$ when $i\le n/2$. Exactly $n^2/2$ ranks are ON. The raw packet threshold $n+1$ moves to infinity. Use it locally on each physical contrast, not as a common outside selector. Choose the number of coarse cells tending to infinity along the balanced physical refinement, with boundaries aligned to the 64 main-shift bins if needed. Then for every integrable function of the true contrast rank $u=\Phi(D)$, multiplication by the fast ON-mask has limiting integral exactly half its integral. Indeed the mask has half mass in each shrinking coarse cell; approximate the integrable function by continuous functions or coarse-cell means. There is no escaping label support: the normalized triangle fills half of each cell.

Each finite rule is an exact integral permutation: the packet digits, physical projectors and parity multiplicities are unchanged; with digits and contrast frozen, ON and OFF are inverse-consistent private-pair permutations. Rotations on the shared $B$ rank add and the two private pairs are distinct. Taking the complete target conjugacy once retains intrinsic chart tests. Auxiliary covariance-knob pairs, when used, are disjoint from these. On each finite scaffold include the same primitive all-prime controls for old free-prefix against the finitely needed literal coordinate subsets after undoing either gauge. Thus the conditional intersection formula is exact there, and the usual split two-flag arithmetic controls pass to the selected limiting ranks. The theorem is not a comparison of arbitrary mixed multi-flags; transported private marks are not claimed literal.

## 2. Averaging occurs on different sides of the rank operation

Reindex the inactive old $B$ rank jointly with its private pair as in the separated-exterior proof: at a fixed inactive physical label and selector the product map $(U_f,b)\mapsto(\pi_f(U_f),b+\rho_f(U_f))$ is an exact bijection. This holds for the fine contrast digits too, and so the active Gaussian-limit data have the same independent ordinary exterior. In a retained active fibre and at fixed old outside labels, let $a_0,a_1$ be the conditional masses of the source cutoff after OFF or ON. Let $b$ denote the conditional mass of the target prefix. The fast limiting intersection is
$$
                 \left(\frac{a_0+a_1}{2}+b-1\right)_+
$$
by the balanced packet averaging and the antithetic subset rule. The slow intersection is
$$
                 \tfrac12(a_0+b-1)_++\tfrac12(a_1+b-1)_+ .
$$
The fast and slow controls have the same local fraction of edited labels but are not the same rank operation. Jensen gives fast $\le$ slow for matching outside labels and the same $B$ choice and knob; this does not assert an all-cut ordering after independently reweighting the covariance branches. Equivalently, the fast active **input distribution** is the average of the two input laws before conditional quantile sorting, whereas slow averages conditional quantiles' cut probabilities after sorting. The auxiliary coin in the fast *input-law formula* is a distributional representation of the fine physical cells, not another outside fibre label. Treating it as such would instead compute slow ranks.

## 3. Same exact covariance for both programmes

Write $J(t)$ for the conditional rearrangement covariance against the standard packet normal (condition on the outside selector for slow; use the averaged input for fast). The optical gain in ordinary covariance from the $H'_e,Z_f$ pair is common to both physical orientations, because the old chart label coupling is the same and does not depend on the coefficient $t$. Thus the low-minus-high covariance gap is
$$
                       \lambda\big(J(c)-J(-A)\big).
$$
For no visible edits, the two previous $B$ choices give strictly opposite signs, with margins $>1/30$, and the positive branch before visible edits has margin $>1/25-2(\sigma'-\sigma'')$. Indeed changing $\sigma'$ to $\sigma''$ changes each $J(t)$ by at most $\sigma'-\sigma''<.000002$ by coupling the same winding. The compact edits are supported on $\max(|h|,|z|)\ge180$. Both actual and unedited $H_e$ have the same marginal Gaussian fourth norm, and
$$
 \|H'_e-H_e\|_2
 \le (\|H'_e\|_4+\|H_e\|_4)\Pr(\max(|h|,|z|)\ge180)^{1/4}
           <\tau,\qquad \tau=2^{-100}.
$$
This also holds for the average input law using an auxiliary coin inside the fast conditional distribution. Conditional quantile transport changes each $J(t)$ by at most $\tau$. The two signs therefore survive for fast and slow, and mixtures of their two $B$ branches give exact low/high covariance equality separately.

To obtain the **same common numerical value** across the two implementations, let $C_0$ be the common covariance of the no-compact-edit geometric mixture at this same $\sigma''$. Before adding the knob, either calibrated common covariance differs from $C_0$ by less than $128\tau$: each branch value differs by at most $2\tau$ (the ordinary $H'_e Z_f$ term is bounded by $\zeta\tau$); the affine zero-gap mixing weight shifts by at most $30\tau$, since the no-edit gap slope in $J$ units exceeds $1/15$ and each gap displacement is at most $2\tau$; and the two baseline branch covariances differ by less than 4 by Cauchy and the source/target marginal variances. The displayed conservative $128\tau$ covers these changes.

Now apply a contrast-blind signed swap on $(P_e,W_f)$, ordinary swap in the positive knob branch and $(P_e,W_f)\mapsto(-W_f,-P_e)$ in the negative one. Apply its mirror on $(P_f,W_e)$. These are disjoint equal-scale standardized rank permutations. In the active comparison the new source contribution is $\pm W_f$ while the target still uses its old $W_f$; the inactive companion is an independent invisible Gaussian. This shifts both absolute covariances by $\pm\eta^2$ and leaves $J(c)-J(-A)$ unchanged, because the active $W_f$ term is additive and constant along the packet contrast when conditioning the active quantile. Since $128\tau<\eta^2$, selector mixing of the two signs tunes either programme to the **same $C_0$ exactly**. The same common mixtures work for the mirrored complementary comparison.

These assertions already give exact covariance in the Gaussian limit. If exact numerical covariance is wanted on each finite score mesh as well, first represent all score arrays there by symmetric rational labels converging to the stated Gaussian labels. The two covariance differences and all marginal moments computed from the finite rank tables are then rational. Individual chart marginals are fixed across selector copies, so covariance is affine in their weights. For sufficiently refined meshes the strict signs and the strict common-value bracket persist by convergence of second moments (the Gaussian-score mesh gives quadratic marginal convergence). First choose the rational zero-gap weight in each programme, and in the no-compact programme itself; then use the rational signed-knob mixture to hit that finite no-compact common covariance. The knob's finite shift is exactly the rational second moment of its equal-scale signed array; physical rank controls are unaffected. Implement rational weights by integer copies. This finite rational-score option does not make Gaussian cut probabilities exact finite ranks.

## 4. A fixed ordinary rank gap

Take $x=345,\ y=1000$ and $q=\Pr(N(0,5/2)>1000)$. In the low reading conditional on $Y=y'\in(1000,1001]$, the ordinary regression of $X_0-AT$ is
$$
              m_\ell(y')=.8p\,y'\ \pm\eta^2 y'/(5/2)
$$
in a knob branch (or no second term without the knob), with centered conditional variance less than 2. This follows from the unchanged common physical covariance $d_0$ and the independent Gaussian knob swap. The standardized old $z$ has regression mean $\zeta y'/(5/2)\in(199.9,200.3)$ and variance at most one; $T$ has regression mean $\lambda y'/(5/2)$ and variance at most one. Good events are $z\in[180,220]$, $|h|\le8$, $\sup |B'_D|\le4$, $|T-\mathbb E[T\mid Y]|\le10$ and ordinary centered Gaussian residual at most 4 in absolute value. Their conditional failures total at most
$$
        1/361+2/4096+1/100+1/8<.14.
$$
Here $|z-\mathbb E[z\mid Y]|\le19$ implies membership, and the uniform shifted-rank $B$ bound is $64e^{-16/(2\sigma''^2)}<1/4096$; the other checks are the same as in the old finite-rank calibration.

On these good labels $T>270$, $K=\epsilon z>33$, and $AT>2K$. In slow ON the conditional quantile from $D\ge T$ is $-AT+K$ up to the 4-bound on $B$. Then $X$ is greater than $324-.001+33-8>345$ (use $p>.405$ and $\eta=.001$). So slow conditional $\Pr(X\le345\mid Y=y')$ is at most $(1+.14)/2=.57$. In fast, at the old-label cutoff $-A(T-1)+4+|H_e|$ the **OFF half alone** supplies at least $\bar\Phi(T-1)/2>\bar\Phi(T)$, by a unit shift of the Gaussian density. It follows that $Q_{-A}\le -AT+A+4+|H_e|$. Adding the ordinary part yields
$$
      X\le 1001/3+.001+.43+4+1.6+4<345
$$
on the good labels, so fast conditional probability exceeds $.86$. These bounds hold for both $B$ choices and both knob signs; all target marginals are the same, so the bounds remain valid for their final, potentially different selector mixtures. The remainder of the upper $Y$ tail past 1001 is below $.01q$; integrating gives
$$
 \Pr_{\rm fast,\ell}(X\le345,Y>1000)
       -\Pr_{\rm slow,\ell}(X\le345,Y>1000)>q/4.
$$
Equal $X$ marginals turn this into the same absolute lower-cut rank difference at the specified fixed ordinary cut. This is a genuine $O(1)$ in the refining packet dimension effect, though $q$ is an exceptionally small fixed Gaussian probability. The threshold does not escape in physical label space, and the result does not contradict rarity bounds for such escaping physical-label modifications.

## 5. Independent checks: covariance concavity and actual Gaussian escape

**Fast/slow covariance before calibration.** Fix old outside labels and a $B$ branch. Write $P_i$ for the active input score law under the OFF/ON operation and let $\gamma$ be the standard normal. The increasing-quantile covariance of an input law $P$ is
$$
       J(P)=\tfrac12\left(\int x^2\,dP(x)+1-W_2^2(P,\gamma)\right).
$$
Mixing two optimal couplings of $\gamma$ proves convexity of $W_2^2(P,\gamma)$ in $P$ and hence concavity of $J$. It is strict if $P_0\ne P_1$: the optimal one-dimensional coupling from atomless Gaussian to $P$ is unique and given by its quantile map, whereas mixing two distinct maps is not a map on a positive-mass set of Gaussian ranks. On the forward compact box and $h\ne0$, the OFF hidden conditional mean is $H_e$ and ON mean is zero (it is $K\operatorname{sign}D$); so the two active laws differ on a positive-measure context. The fast programme therefore has strictly larger $J$ and hence strictly **smaller** raw mixed covariance than slow for each fixed $B$/knob choice; the ordinary visible contribution is the same because the conditional input means are averaged with the same half weights. This independently checks the direction of the fixed-cut Jensen ordering. The equal-covariance result uses the knob and selector calibrations, not an assumption of raw covariance equality between the fast and slow implementations.

**True escaping Gaussian support is different.** Over any field, if $U$ is an invertible linear transformation on an $N$ dimensional space, then
$$
 \left|\dim(X\cap UY)-\dim(X\cap Y)\right|
              \le\operatorname{rank}(U-I).
$$
Indeed $Y\cap\ker(U-I)\subseteq Y\cap UY$ so each of $Y,UY$ loses at most that rank on intersecting the common subspace, and the same upper loss bound applies after intersection with $X$. For an integral automorphism the rank of its difference from identity over $\mathbb F_p$ is at most the rational rank by minors. For a product of possibly **noncommuting** gates the same rank of the product minus identity is bounded by the sum of the individual ranks, by telescoping. If all gates fix the same coordinate complement pointwise, their product fixes it with no sum penalty. These are rank bounds, not a claim of uniform Smith depth or summed price.

For example even an arbitrary two-coordinate packet gate supported on cells with $Z_1^2+Z_2^2>R^2$, $R\to\infty$, has normalized mixed-rank effect at most the mass of that support. For independent standard normal axes this mass is $e^{-R^2/2}$ in the true Gaussian limit. In finite one-dimensional midpoint rank arrays, a union bound over $|Z_j|>R/\sqrt2$ gives $4e^{-R^2/4}+4/N_0$ if each array has at least $N_0$ labels, so the result is also a simultaneous limit statement with $R,N_0\to\infty$. No orthogonality or entry-size control on the rare-subspace gate is needed. By contrast the triangular **raw rank** threshold above moves across finer cells of bounded physical quantile mass, not towards a vanishing Gaussian support.

Covariance recalibration cannot by itself amplify those genuinely escaping edits when its affine sign bracket is uniformly nondegenerate. Suppose the two limiting joint readings have fixed centered Gaussian marginals with standard deviations at most $K$, and their ordinary CDFs differ by at most $0<\rho<1$. Clip both coordinates at $\pm R$. Equal marginals and the bounded covariance identity as an integral of the two-cut covariance bound the clipped covariance difference by $4R^2\rho$. Also $\|X-X_R\|_2\le 2K e^{-R^2/(4K^2)}$, by integrating $2u\Pr(|X|>R+u)$ over $u>0$ and using the normal tail; similarly for $Y$. Cauchy--Schwarz bounds the remaining difference for the two readings by $8K^2e^{-R^2/(4K^2)}$. Choose $R^2=4K^2\log(1/\rho)$ to get
$$
           |\operatorname{Cov}_1-\operatorname{Cov}_2|
                \le 16K^2\rho\log(1/\rho)+8K^2\rho .
$$
If each of two covariance-gap branches changes by at most twice this amount and their original opposite-sign gap slope is bounded below by $2g>0$, the required mixing weight changes by at most the displayed amount divided by $g$. Thus every fixed ordinary rank remains within $\rho+O_g(\rho\log(1/\rho))$ after retuning in this specific stable calibration. This conclusion need not hold for a deliberately degenerating covariance bracket. The quantitative obstruction concerns Gaussian-label support escape; it does not forbid the actual nonvanishing fast packet example.

[Exact checker](../../computations/check_triangular_rank_packet.py).
