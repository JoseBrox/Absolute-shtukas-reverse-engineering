# An untagged tail-exponent obstruction after ordinary exterior deconvolution

The fixed held-out visible windows are unnecessary for a global no-go in the enlarged active-visible family. The [formerly held-out cut and bridge](gaussian-held-out-and-bridge-calibration.md) may be repaired; one may also remove every previously identified guard by different bounded central controls. Full untagged $(X,Y)$ equality is still impossible under the hypotheses below. In particular, bounded rectangle exhaustion is impossible in this more general class by analytic uniqueness. These are statements about the two specified complementary comparisons and the actual conditional Gaussian rank law, not about arbitrary geometry that merely fixes physical marks.

## 1. Exact scope and an exterior deconvolution identity

Use the same $A=(1-p)/\sqrt2$, $c=p/\sqrt2$, $\lambda=1/\sqrt2$, $\epsilon=1-2p$ and private $B,H_e,H_f$ as in the countable construction. The class retains the **separated ordinary exterior**: the inactive reindexing leaves independent Gaussian pairs $(X_{0,t},Y_0)$ outside the active quantile and old visible coordinate, so
$$
       X=X_{0,t}+Q_t(\Phi(-T),H,Z),\qquad
       Y=Y_0+W,\qquad W=Z+\lambda T,                         \tag{1}
$$
with $t=-A$ or $c$, $Z\sim N(0,1/4)$, $T\sim N(0,1)$ independent, and $H$ the old active hidden labels and any private selector. The exterior is independent of $(Q_t,W)$, has common $Y_0$ variance and common covariance with $X_{0,t}$ in both readings. These properties are satisfied by the contrast-controlled constructions here: the active operation uses only its local contrast and private pair, the inactive private pair preserves independent product law conditional on the physical scores and selector, and the inactive $B$ shift just reindexes the independent uniform $B$ rank. No conclusion below is asserted for a different sum-blind controller that reads the ordinary exterior in a way that invalidates (1).

For the active quantile assume:
1. For all active input values and old labels the transformed hidden term has envelope
$$
           H'_e(D)\le \max(|H_e|,\,2\epsilon |Z|,\,C)          \tag{2}
$$
for a finite constant $C$. Arbitrary bounded-box private edits satisfy this after increasing $C$; the standard and reflected exchanges in the unbounded four-box shells need no extra constant.
2. The transformed $B$ value is one of a finite number of normal-rank rotations of its old independent uniform rank, with $\operatorname{sd}(B)=\sigma'$, including an optional identity shutter. Thus its maximum is bounded by the maximum of finitely many variables with that normal marginal. Independence between rotations is not required.
3. For all sufficiently large old positive $Z$ and bounded standardized hidden $h=H_e/\epsilon$, the canonical far mode has conditional selector probability at least a fixed $\rho>0$, independent of the old $B$ rank. In that mode for every sufficiently large positive contrast input $D$, the active private terms are $2\epsilon Z+B_+$, with $B_+$ a fixed extreme-bin rotation of the old $B$ rank, hence normal of standard deviation $\sigma'$. “Far mode” here is uniform across this entire positive contrast tail for a given selector, not merely a pointwise probability depending on $D$.

The fixed far exchange, arbitrary bounded reservoir edits and shutters, and the countably many three-mode orbit patches with $\eta_j\le1/4$ satisfy these hypotheses (with $\rho=1/2$). In particular the hypotheses do not require any intervening interval of visible ranks to be left untouched. Standard matched-pair label marginals are preserved conditional on the active $D$, and the quantile construction preserves each active marginal unconditionally. Hence $\operatorname{Var}(Q_t)=t^2+\sigma'^2+\epsilon^2$, the source variance is the same in both readings, and the exterior high variance exceeds the low one by $\Delta=A^2-c^2>0$. Factoring the Gaussian characteristic functions in (1), equality of the two untagged joint laws would imply
$$
       (Q_{-A},W)\ \overset{\rm law}=\ (Q_c+N,W),
       \qquad N\sim N(0,\Delta)\text{ independent}.          \tag{3}
$$
Here and below $Q_t$ in a random pair means $Q_t(\Phi(-T),H,Z)$. This cancellation uses the common exterior covariance, not any equality of private tagged cuts. In particular (3) yields the same equality of conditional $Q$ laws for almost all $W=w$.

## 2. Incompatible conditional right-tail exponents

Given $W=w$, the conditional law of $T$ is normal with mean $\lambda w/(3/4)$ and variance $1/3$, and $Z=w-\lambda T$. The old hidden ranks and selector before the active mode choice are independent of these ordinary variables. Put $b=2\epsilon\lambda=2(A-c)$.

**Low upper bound.** For each fixed old label, pointwise domination of the active input in $D$ and monotonicity of increasing quantiles give, from (2),
$$
  Q_{-A}(\Phi(-T),H,Z)
     \le -AT+\sup_D B'_D+\max(|H_e|,2\epsilon |Z|,C).
$$
Conditional on $W=w$, the right side is bounded by a finite maximum of Gaussian terms with deterministic offsets: expand both absolute values and the finite maximum over $B$ shifts. Each shifted $B$ is independent of the other *old* labels and has variance $\sigma'^2$; no independence is used among the shifts. The terms involving $H_e$ have variance $\sigma'^2+A^2/3+\epsilon^2$, those involving $Z$ have variance at most $\sigma'^2+(A+b)^2/3$, and the constant term has variance $\sigma'^2+A^2/3$. Hence
$$
      \limsup_{x\to+\infty} x^{-2}\log\Pr(Q_{-A}>x\mid W=w)
         \ \le -\frac{1}{2v_L},\qquad
      v_L=\sigma'^2+\max\!\left(A^2/3+\epsilon^2,\,(A+b)^2/3\right).
                                                               \tag{4}
$$
The Gaussian means in this maximum are uniformly bounded for $w$ in a fixed bounded interval, and uniformly over phases with a common $C$ and common finite upper bound on the number of $B$ values.

**High lower bound after convolution.** Restrict to $|h|\le1$ and $T$ sufficiently negative conditional on $w$. Then $Z=w-\lambda T$ is sufficiently large and positive, so the canonical far mode has probability at least $\rho$. In it the active input $cD+2\epsilon Z+B_+$ is increasing on the positive extreme contrast tail; its mass on $D>-T-1$ is more than $1-\Phi(-T)$. Thus
$$
          Q_c(\Phi(-T),H,Z)\ \ge -cT+2\epsilon Z+B_+-c
                                                               \tag{5}
$$
under this event. Using the one-unit slack avoids any ambiguity about atoms and conditional quantiles at an endpoint. Given the old labels and the chosen mode, $B_+$ is still the fixed-variance normal via rotation of the independent old rank. The independent $N$ in (3) can be introduced now. The Gaussian in (5) plus $N$ is
$$
        -(c+b)T+2\epsilon w+B_++N-c,
        \qquad v_H=\sigma'^2+(c+b)^2/3+\Delta .
$$
Its upper-tail exponent remains $-1/(2v_H)$ when restricted to $T$ sufficiently negative: conditional on its value tending to $+\infty$, the mean of $-T$ tends linearly to $+\infty$ with positive coefficient and its conditional variance is fixed. In particular the restriction retains at least half the Gaussian tail for sufficiently high thresholds. The old $|h|\le1$ event and far-selector weight retain a further constant fraction, independently of the old $B$ rank. Therefore
$$
 \liminf_{x\to+\infty}x^{-2}\log\Pr(Q_c+N>x\mid W=w)
              \ \ge -\frac{1}{2v_H}.                         \tag{6}
$$
These lower comparisons are uniform for bounded $w$ when the positive visible onset, the extreme contrast bin and $\rho$ are uniform. The Gaussian asymptotic exponent itself can be checked by Chernoff for the upper bound and integrating over a unit interval for the lower bound.

The variance gap is strict. Set $\ell=A-c=\epsilon\lambda$ and $S=A+c=\lambda$, so $b=2\ell$ and $\epsilon^2=2\ell^2$. Then
$$
 \begin{split}
 v_H-(\sigma'^2+A^2/3+\epsilon^2)&=(8/3)c\ell>22/225,\\
 v_H-(\sigma'^2+(A+b)^2/3)&=(2/3)\ell(S-2\ell)>11/300 .
 \end{split}
$$
Use $p>2/5$ and $11/60<\epsilon<1/5$. In particular $v_H>v_L$, so (4) and (6) contradict (3) for every $w$ at which that identity is supposed to hold. Full ordinary joint-law matching is impossible, even though the extreme conditional residual laws given the **full** $Y$ can match. Conditioning on the deconvolved $W$ and probing the upper tail changes the dominant mechanism; observing a physical or private tag is not needed for this obstruction.

## 3. Bounded-rectangle consequence, also for weak limits

Both readings in this separated-exterior class are sum-blind. The physical sums therefore contribute the same kind of independent nonsingular bivariate Gaussian smoothing as in the [bounded-strip proof](gaussian-bounded-strip-obstruction.md), with common isotropic lower covariance $(1/25)I_2$. Ordinary rank CDFs are analytic. Equality on a dense list in any rectangle with interior would imply full CDF equality, which §§1–2 exclude without an untouched visible interval.

There is also a uniform qualitative separation on each fixed rectangle for a family with common $C$, common rotation-count bound, and common onset and $\rho$ in hypothesis 3, including the explicit family with the held-out and bridge cuts repaired. For $|w|\le1$, the tail estimates in §2 give for all sufficiently large fixed $x$ a uniform strict gap between the upper bound on $\Pr(Q_{-A}>x\mid W=w)$ and the lower bound on $\Pr(Q_c+N>x\mid W=w)$. Indeed the former is a fixed finite sum of Gaussian upper bounds with bounded means and variance $\le v_L$; the latter dominates a fixed fraction of a Gaussian tail of variance $v_H>v_L$ with bounded mean. Integrate over $W\in[-1,1]$. The residual pairs are tight, with fixed Gaussian marginals; deconvolution can be tested after weak limits since boundaries of the integrated tail event have zero marginal mass, and adding an independent $N$ is continuous under weak convergence. Thus no weak-limit pair can satisfy (3). If rank gaps converged to zero on a dense list in a fixed rectangle, extract a weakly convergent subsequence of the two residual-pair laws. Adding the fixed ordinary exterior preserves convergence; continuity and analytic uniqueness then force their full pair laws to agree, violating the weak-limit obstruction. In particular the infimum of the sup-rank gap on each such rectangle is positive for this uniformly bounded class. This part does not claim an explicit ordinary rectangular separation constant obtained by stable deconvolution, nor a uniform conclusion over unbounded choices of the hypotheses. The Gaussian tail-exponent separation itself is quantitative.

The hypotheses are substantive: a controller which reads physical sums may break the analytic factorization, an exterior-dependent control may break (1), and an unbounded private edit not satisfying (2) or not retaining the far mode may fail these tail inequalities. They are not ruled out by this result.

## 4. Verification of exterior independence in the actual integral phases

This verifies (1) for the finite compact/shutter phases and finite truncations of the countable construction, and then for their true Gaussian pair limit. It is not merely the previously checked covariance equality.

In a fixed finite physical chart use $P_e,P_f$ for the two physical edge labels, $U_e=(H_e,Z_f)$ and $U_f=(H_f,Z_e)$ for the two distinct old private pairs, $b$ for the single shared cyclic $B$ rank, and $s$ for the independent auxiliary selector (including the chosen common $B$ phase). Auxiliary registers are Cartesian copies over each physical label/fibre. Every phase in the actual construction has the form
$$
 (P_e,P_f,U_e,U_f,b,s)\longmapsto
 (P_e,P_f,\pi_e(P_e,s,U_e),\pi_f(P_f,s,U_f),
           b+\rho_e(P_e,s,U_e)+\rho_f(P_f,s,U_f),s).          \tag{7}
$$
Here each $\pi_g$ is an exact private-pair permutation, and $\rho_g$ is the contrast-bin translation, set to zero on an invariant shutter orbit when applicable. Each $\rho_g$ depends only on its local physical contrast bin, selector and private pair, not the old $B$ rank or either sum. Shutter-orbit invariance under $\pi_g$ makes (7) valid regardless of the local order of rotation and permutation. Far/countable modes are computed in disjoint orbits of the same private pair and do not change this form. There is one shared $b$, not a fresh $B$ sample for each edge.

In a reading active on $e$, condition on $P_f,s$ and reindex the inactive data by
$$
       (U_f,b)\ \mapsto\ (U_f^\circ,b^\circ)
            =(\pi_f(P_f,s,U_f),\,b+\rho_f(P_f,s,U_f)).
$$
This is a joint bijection: first recover $U_f$ from its permutation, then recover $b$ by subtraction. Hence the transformed pair and the reindexed shared rank are **jointly product uniform**, independent of the conditioning parameters and all other old labels. In particular this is stronger than knowing that each coordinate is marginally uniform or that the inactive spectator has zero covariance. After reindexing the active source input uses $b^\circ+\rho_e(P_e,s,U_e)$ and $\pi_e(P_e,s,U_e)$; the exterior source term from the other private pair is just $H_f^\circ$. The other old private coordinate $Z_e$ is unused in this target reading (the active edge contributes its free packet); the target-visible residual is the old $Z_f$ in $U_e$. Evaluating the mixed pair by undoing the target chart permutation is exactly this choice of old visible mark.

At a fixed finite mesh, freeze the ordinary outside data, the active sum, the active old pair, the reindexed $B$ rank and the selector. The source cut in the active contrast is a literal coordinate subset, and the existing primitive transversality controls against the relevant target prefixes give the antithetic conditional quantile representation of the **pair** intersection table. In this representation the free packet rank is uniform conditional on the old active/private and ordinary exterior labels on each relevant retained fibre. This does not introduce a simultaneous literal eigenbasis for the active contrast projector and the free parity flag. Also the balanced physical mesh need not have exactly independent standard Gaussian sums and contrasts at finite dimension. The Gaussian assertions arise at the limit: conditional contrast meshes converge to the independent Gaussian contrast in each retained sum fibre, free packet Gaussian ranks converge to $T$ independently of the ordinary exterior and old private labels, and the independent physical sums and inactive contrast are the true rotated Gaussian axes.

Thus in the limit the ordinary exterior depends only on $S_e,S_f,D_f,H_f^\circ$, with its stated jointly Gaussian law in each reading. The active conditional score depends on old $H_e,Z_f,b^\circ,s$ and the active contrast, and after antithetic rearrangement on $T$, not on the exterior. The joint product reindexing above gives independence of these systems, yielding (1). The ordinary exterior law does not depend on the selector; hence mixing old sign choices or taking the countable selector limit preserves the independence. For the countable case one may either use the same fibre reindexing directly on the measurable disjoint-union permutation, or take its finite prefixes (whose omitted supports vanish in the fixed-cut comparisons). This is separation for the two ordinary mixed pairs, not an assertion of the same separation with extra physical contrast tags, for controllers that read exterior variables, or for arbitrary higher-rank flags.

## 5. Weaker far modes: a Gaussian-rate threshold

In hypothesis 3, a strictly positive uniform mode probability is not needed. Let $z=2Z$ and suppose that on the bounded hidden labels used in (5) the prescribed far positive-tail mode has conditional probability at least
$$
                 \kappa e^{-\gamma z^2}\qquad(z\text{ large}),
$$
independent of the old $B$ rank, for some $\kappa>0,\ \gamma\ge0$. Conditional on $W=w$ the density of $T$ is then weighted in the lower-bound argument by $e^{-4\gamma(w-\lambda T)^2}$. This reweights the normal to another normal with **precision** $3+4\gamma$ (variance $(3+4\gamma)^{-1}$) and a positive normalizing constant; on bounded intervals of $w$ this constant is bounded away from zero for fixed $\gamma$. The same proof of (5)–(6), with this weighted measure, gives the high-plus-noise lower exponent with variance
$$
              v_H(\gamma)=\sigma'^2+\Delta+(c+b)^2/(3+4\gamma).
$$
Indeed the far selector lower bound can be integrated first at fixed old hidden, visible and packet ranks, is independent of $B_+$ and the added independent $N$, and the restriction to the sufficiently negative $T$ part still retains a constant fraction of the upper Gaussian tail in the reweighted law. This argument concerns the limit pair law of a gauge with such selector weights, not an assertion that Gaussian tail probabilities are exact rational branch multiplicities at finite meshes.

The second term dominates the low maximum in (4), since
$$
              (A+b)^2/3-(A^2/3+\epsilon^2)=2\ell S/3>0 .
$$
Thus $v_H(\gamma)>v_L$ exactly when
$$
        \gamma<\gamma_*=
        \frac{6\epsilon(1-2\epsilon)}{1-2\epsilon+25\epsilon^2}.
$$
To obtain it, use $(A+b)^2/3-\Delta=S^2(1-2\epsilon+25\epsilon^2)/12$ and $(c+b)^2=S^2(1+3\epsilon)^2/4$. In particular $\gamma_*>1/4$ throughout $11/60<\epsilon<1/5$; this follows from $-1+26\epsilon-73\epsilon^2>0$ on that interval by concavity and its positive endpoint values. The same untagged no-go holds if the far mode becomes arbitrarily infrequent but has a subquadratic exponential lower weight as $z\to+\infty$ on the bounded hidden labels. At and beyond $\gamma_*$ this particular exponent comparison gives no contradiction. Failing the lower-probability hypothesis is a possible escape from this proof, not a construction that matches the laws; a global repair under the other hypotheses would have to violate every such eventual lower bound with $\gamma<\gamma_*$.

## 6. Escape test: tight extremes force enough far-mode mass in the three-mode class

There is an additional conclusion for the *actual* three-mode positive-label programme (with any modified selector probabilities), beyond the pointwise lower bound in §5. Suppose that for large positive $z$ and bounded old standardized $h$, the only active visible choices are the canonical **Far**, **Neither**, or **Both** modes from the countable construction, mirrored on the two edges with a common selector law. In the Far mode the positive contrast half transfers $+2\epsilon Z$ and the negative half keeps $H_e$; Neither keeps $H_e$ on both halves; Both transfers $+2\epsilon Z$ on the positive half and $-2\epsilon Z$ on the negative half. The main $B$ phase is bounded by the fixed finite rotation maximum and its positive extreme-bin value in Far is a rotation of the independent old rank. Assume the two upper conditional residual laws given $Y=y$ are tight about the previously matched high-slope center $m_h(y)=(.4p+.2)y$ as $y\to+\infty$; convergence to the previously matched Gaussian is more than is needed.

These hypotheses alone force enough far probability to recover the original exponent (6), **without a pointwise lower bound on the Far selector**. Indeed conditional on $Y=y$, $T/y\to \lambda/(5/2)$ and $Z/y\to1/10$ in probability. The finite $B$ maximum and old $H_e$ are tight. As $y\to+\infty$ the active lower-tail quantile comes from the same extreme bin as in the three-mode calibration: the only competing-half constraint is
$$
    A\lambda/(5/2) > 4\epsilon/10 ,
$$
equivalent to $1-p>2\epsilon$ or $3p>1$. Thus up to a conditionally tight error (and exceptions of probability tending to zero), the conditional low/high scores in the three modes are $(V_\ell,U_h)$, $(U_\ell,U_h)$, $(V_\ell,V_h)$ respectively. Here $U_\ell,V_h$ have low slope $.8p$ and $V_\ell,U_h$ have high slope $.4p+.2$ for regression on $Y$. In particular on **Neither** the low residual about $m_h(y)$ has leading term $-\epsilon y/5$, and on **Both** the high residual has the same escaping term. This decomposition is valid with $Z,T$ conditioned on $Y=y$ and selection depending on the old private labels: the unconditional conditional-in-$Y$ bounded Gaussian residuals remain tight on the whole space, so restricting to a selector event does not introduce a new positive-probability linear error. Tightness of the two desired residuals therefore gives
$$
    \mathbb P(\mathrm{Neither}\mid Y=y)\to0,\qquad
    \mathbb P(\mathrm{Both}\mid Y=y)\to0 .
$$
By the common reflected law of the mode labels, these refer to the same mode distribution (the normalized $Z$ conditional law is the same in both readings). Exceptional large hidden labels can be excluded by first taking any bounded $h$ range of arbitrarily large Gaussian mass. Hence the far mode has **averaged** conditional probability tending to one as $y\to+\infty$.

Let $p_F(h,z)$ denote the far choice probability at the old standardized private pair after integrating the common selector, and put $g(z)=\mathbb E_h[{\bf1}_{|h|\le1}p_F(h,z)]$, $p_h=\Pr(|h|\le1)>0$. The last conclusion implies that
$$
 \int_\mathbb R (p_h-g(z))\,\phi_{\sqrt{9/10}}(z-z_0)\,dz \ \longrightarrow\ 0
               \qquad(z_0\to+\infty),
$$
because $z\mid Y=y$ has mean $y/5$ and variance $9/10$, and the integrand's nonnegative deficit is bounded by the unrestricted non-far probability. The normal density is bounded below on its centered unit interval. Consequently $\int_{z_0-1}^{z_0+1}g(z)\,dz\ge p_h$ for every sufficiently large $z_0$. This is local averaged mass and allows irregular pointwise zeros.

Return to $W=w$ in §2, and let
$$
         L=-(c+b)T+2\epsilon w+B_++N-c
$$
be the comparison Gaussian with variance $v_H$. The would-be $B_+$ in the far mode is defined by that mode's rotation even outside Far; conditional on the old pair and selector it is a rotation of an independent uniform rank with the same normal law. Thus $L$ is Gaussian as stated and the conditional distribution of $z=2w-2\lambda T$ given $L=l, W=w$ has a fixed positive variance and mean $z_0(l,w)\to+\infty$ linearly in $l$. The local averaged mass in the unit interval about this mean gives a positive fixed lower bound on the probability of bounded hidden label and far selection within that interval: its conditional Gaussian density has a positive infimum there, and the $g$ integral supplies the lower bound. On that interval $T$ is sufficiently negative for (5) for all large $l$. Therefore the high-plus-noise tail lower bound retains a constant fraction of $\Pr(L>x\mid W=w)$ for all large $x$, recovering exactly exponent (6). This contradicts (4)–(3).

Accordingly, in this concrete three-mode class an attempt to make Far exponentially rare cannot both retain the previously matched tight extreme residuals and escape the untagged obstruction. It must change the alternative tail modes (not just their weights), lose those extreme laws, or violate another hypothesis such as separation or the hidden envelope. This deduction uses the Gaussian-limit conditional law as $y\to\infty$; it is not a uniform statement about the largest rank indices of finite integral approximants.

[Exact checker](../../computations/check_exterior_deconvolution_tail_obstruction.py).
