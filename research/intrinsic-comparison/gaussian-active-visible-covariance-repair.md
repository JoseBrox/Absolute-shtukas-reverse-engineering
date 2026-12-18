# Active-contrast visible/private gauges: exact covariance without full cut-law equality

This is a genuine Gaussian-limit construction on the same literal physical axes. It couples an actually visible target-private scalar to the reused source residual, depends explicitly on the active contrast, and repairs *both* complementary crossed covariances using a single family of commuting integral phases. It preserves every intrinsic chart comparison by finite-stage integral conjugacy and fixes the physical and parity projectors literally. However a finite set of threshold comparisons detects a remaining joint-law difference despite the equal covariances. The example separates the contrast-blind no-go from a new visible-coupling tail obstruction. It concerns the two complementary readings of the specified source singleton in the two crossing edges of a target matching; it does not assert simultaneous visible-coupling repairs for all source singletons or all changes of alphabet.

## 1. One actual source residual and an active phase on each target edge

Keep the notation of [the simultaneous hidden phases](gaussian-simultaneous-hidden-phases.md):
$$
       A=(1-p)/\sqrt2,\qquad c=p/\sqrt2,\qquad
       \sigma^2=2p(1-p),\qquad \lambda=1/\sqrt2 .
$$
On an edge orient its physical Gaussian contrast $D$ toward the endpoint in the singleton. The literal source in the complementary comparisons has coefficient $t=-A$ or $t=c$ on this contrast. Its private scalar is represented once as $B+H_e+H_f$, with independent centered Gaussians
$$
   \operatorname{sd}(H_e)=\operatorname{sd}(H_f)=\epsilon=1/100,
        \qquad \operatorname{sd}(B)=\sigma'=\sqrt{\sigma^2-2\epsilon^2}.
$$
Every appearance of that source scalar uses the same sum. Let $Z_e,Z_f$ be the ordinary private residuals of the specified three-class readings on the two target edges. They are independent centered normals of sd $1/2$, independent of the source and the physical bits; take an orthogonal coordinate system for the other target-private scores if needed. With active parity on $e$, the visible ordinary residual in the displayed target is $Z_f$, not $Z_e$.

Use the **same** sign-asymmetric rank phase on $B$ on both edges: read $j=\lfloor64\Phi(D)\rfloor$ and translate the private quantile coordinate of $B$ by $s_j/64$, with $s_j=\lfloor j/2\rfloor$, modulo one. Its finite-circle certificate was proved previously by [check_asymmetric_hidden_phase.py](../../computations/check_asymmetric_hidden_phase.py). The two shifts add on one actual register. On edge $e$ also do the following when $D_e>0$: on the pair $(H_e,Z_f)$ exchange the product boxes
$$
                [3/8,1/2)^2\quad\longleftrightarrow\quad[1/2,5/8)^2
$$
in their respective standard normal **quantile coordinates**, preserving within-box fractions. Leave all other boxes and the negative contrast alone. Implement the reflected rule on edge $f$, acting on $(H_f,Z_e)$. These new phases are nonlinear visible/private permutations and are not just linear rotations of symmetric Gaussians. The three sorts of operations commute: the common $B$ rotations add, and the two visible-private exchanges act on distinct registers. All controls read literal physical contrast bins, not any hidden post-conjugation coordinates.

At finite meshes take the number of equal active-contrast quantile bins divisible by 64, the $B$ register length a multiple of 64 and the pair-box register lengths multiples of 8. Each phase is then a genuine integral coordinate permutation in the corresponding literal physical blocks. Conjugate the entire target chart by their product; do not conjugate the source or other target charts by it. Shared physical masks really are fixed, because the permutations commute with each physical coordinate projector, hence also the contrast masks. They also fix every parity **multiplicity** projector (they never act on that multiplicity). Every within-chart expression, rank and prime-depth test is preserved by the one integral conjugation. The visible $Z_f$ **coordinate projector**, on the other hand, is not fixed: for instance the two indicated boxes on $D_e>0$ are sent across its median. The target chart uses its new conjugated visible marks; keeping both the visible coordinate projector and this particular visible exchange would be contradictory. There is no conflict with the strongest *physical* projector requirement. These are testable different invariants, not two meanings of the same mask.

For finite mixed comparisons, include the ordinary anchored native tests and also minimal-intersection tests of the free packet prefixes against every needed literal coordinate subset after undoing the gauge. There are finitely many at each mesh. The extra subset conditions are rank open in the existing flag chart in every characteristic, and the previous primitive-minor procedure gives them simultaneously with primitive pair sums. The actual physical midpoint-and-balanced-fibre refinement, followed by the ordinary scalar meshes above, therefore converges to the conditional antithetic-quantile law used below. Indicators have zero-probability boundaries in the Gaussian scores; the rank-phase and box boundaries are finitely many quantile hyperplanes. Fixed-rank comparisons pass by bounded convergence. For any finite threshold list, the split two-flag argument then also gives its declared primitive and fixed-modulus arithmetic comparisons, and any fixed scalar-array summed Smith price follows from the finitely many split templates. This does not impose untested mixed multi-flag data.

## 2. Exact covariance repair with one common mixture

Consider a target with parity on $e$, so its visible three-class residual is $Z=Z_f$. In this comparison undo the common chart permutation. Conditional on the exterior data, the inactive $B$ shift simply reindexes the old uniform $B$ rank. The inactive box exchange acts on $(H_f,Z_e)$, which are invisible to $Y_e$; their joint original Gaussian law is preserved conditional on the other physical scores. Thus $H_f$ in the source can be absorbed into the independent ordinary Gaussian exterior contribution. The active hidden scalar becomes $B'_D+H'_e(D,H_e,Z)$ in the source, while $Y_e$ uses the old visible $Z$.

Let $Q_t(u,H,Z)$ be the increasing conditional quantile of $tD+B'_D+H'_e(D,H_e,Z)$ given the old hidden labels $H$ and old $Z$, with $D$ the active standard normal. Set
$$
          J(t)=\mathbb E_{H,Z}\int_0^1 Q_t(u,H,Z)\Phi^{-1}(u)\,du .
$$
The parity score is paired with this quantile in antithetic order. Ordinary bit covariance is $d_0=3p/2+1/2$ on both comparisons. The conditional hidden marginal is centered for each $D$, since the joint rank permutation preserves the product normal law, but the active hidden--visible cross covariance $\delta=\mathbb E[H'_e Z]$ may be nonzero. It is the same for both source orientations and for the mirror pair of edges. Thus
$$
                \operatorname{Cov}(X,Y_e)=d_0+\delta-\lambda J(t).
$$
The visible swap really moves this ordinary covariance: on $D_e>0$, compared to the unexchanged pair, the box exchange subtracts the box mass times the positive mean of $(H_2-H_1)(Z_2-Z_1)$ at matched within-box fractions. This is not only a relabeling of hidden scalars.

At the old certified sign-asymmetric phase, using all sd $\sigma$ on $B$ and no extra exchange, the sign gap $J_{\rm old}(c)-J_{\rm old}(-A)$ is $>.057$. Couple the old and new $B$ values by the same rotated quantile. For each $t$ the change in the expected quantile covariance is bounded by the quadratic transportation distance, in turn at most
$$
                     (\sigma-\sigma')+\epsilon.
$$
This follows by coupling the active input scores on the same $D,H,Z$ space and taking the $L^2$ triangle bound: the exchanged $H'_e$ has unconditional sd $\epsilon$ by measure preservation at every $D$. The old comparison may condition on the extra unused labels, which does not change its value. Here $\sigma-\sigma'<.001$, so the new sign gap is still positive, indeed $>.035$. At the identity gauge the gap is $c-A<0$. Therefore one exact mixture of the identity geometry and the active visible-coupling geometry makes the gap zero. The same mixture works for both complementary comparisons by reflection and reuse of the registers. Rational copy weights tending to this real mixing coefficient give a single family of integral realizations with the stated **exact limiting** covariance calibration; no floating-point sign decision is needed. Chart tests and literal common masks are the same in both mixture branches.

## 3. Independent finite cut obstruction, even with the visible coupling

A matched covariance here still cannot give matched joint laws. This can be detected without deconvolving the visible $Z$ from those laws.

For each hidden label the active conditional quantile differs from $|t|\Phi^{-1}(u)$ by at most the maximum absolute additive hidden value along the active contrast. For the main private rank register a bound is
$$
     \sigma'\max_{0\le j<32} \left|\Phi^{-1}((v+j/64)\bmod1)\right|,
$$
whose expectation in uniform $v$ is at most $\sigma'\sqrt{32}$ by the $L^2$ bound for a maximum. The extra $H_e$ value has absolute value at most $|H_e|+2\epsilon$ uniformly in the visible $Z$, because its only exchanges are within the specified central quantile boxes. Hence the expected quantile error, conditional on the actual ordinary $Y$ variables and on the free packet rank, is at most $C_0=4.1$. Indeed the hidden labels in this bound can be taken independent of those ordinary variables and the packet rank after the inactive shift reindexing, and $\sigma'<.7$. The identity branch satisfies a bound at least as good. No assumption of independence of the full active quantile error from visible $Z$ is used.

In either comparison write
$$
     Y=Y_0+Z+\lambda T,\qquad
     X=X_0-|t|T+E,
$$
where $T$ is standard normal, the ordinary Gaussian pair $(X_0,Y_0)$ is independent of $(Z,T)$ and has covariance $d_0$, and $|\mathbb E[E\mid Y]|\le C_0$ by the preceding pointwise conditional bound. These properties persist in the fixed mixture because the marginal law of $Y$ is the same in both branches. Also $\operatorname{Var}(Y)=5/2$. Gaussian regression of the displayed ordinary terms therefore gives
$$
          \mathbb E[X\mid Y=y]=(d_0-\lambda|t|)\,y/(5/2)+O(C_0)
$$
with a uniform absolute error bound. For the low/high comparison $|t|=A,c$ respectively, the difference of the two regression slopes has magnitude $(1-2p)/5>1/30$. Thus for almost every $y>300$ the low conditional first moment is smaller than the high one by more than $1.8$. Their first moments restricted to $Y>300$ differ, even though the *unrestricted* covariance is equal.

Here is a finite threshold witness without any numerical tail calculation. Let $q=\mathbb P(Y>300)>0$. Clip $X$ to $[-1000,1000]$: both source marginals are centered normals of variance $2p+1<2$, so the total error in the two restricted first moments is at most $4\exp(-250000)<.2q$ (bound $q$ below by integrating its density over $[300,301]$). Approximate each clipped first moment by the upper/lower Riemann sums of the monotone function $x\mapsto\mathbb P(X>x,Y>300)$ on that interval with mesh $1/4$; the total error for the two comparisons is at most $.5q$. Their difference therefore survives. **At least one** of the finitely many rational cutoffs $x=-1000+j/4$, $0\le j\le8000$, gives unequal joint masses with the $Y=300$ threshold. Equal marginals turn this into a difference of the ordinary lower-cut intersection ranks. The same applies in the complementary comparison by reflection. Thus this explicitly active visible/private phase escapes the covariance obstruction with all stated chart invariants, but its separated finite oscillation and unchanged Gaussian exterior leave a rigorous full-law obstruction. More general unbounded visible/private interactions are not ruled out here.

[Exact phase checker](../../computations/check_active_visible_phase.py).
