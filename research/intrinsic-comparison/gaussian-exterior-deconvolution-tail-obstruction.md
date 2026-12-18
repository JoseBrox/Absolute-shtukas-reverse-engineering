# An untagged tail-exponent obstruction after ordinary exterior deconvolution

The fixed held-out visible windows are unnecessary for a global no-go in the enlarged active-visible family. The [formerly held-out cut and bridge](gaussian-held-out-and-bridge-calibration.md) may be repaired; one may also remove every previously identified guard by different bounded central controls. Full untagged $(X,Y)$ equality is still impossible under the hypotheses below. In particular, bounded rectangle exhaustion is impossible in this more general class by analytic uniqueness. These are statements about the two specified complementary comparisons and the actual conditional Gaussian rank law, not about arbitrary geometry that merely fixes physical marks.

## 1. Exact scope and an exterior deconvolution identity

Use the same $A=(1-p)/\sqrt2$, $c=p/\sqrt2$, $\lambda=1/\sqrt2$, $\epsilon=1-2p$ and private $B,H_e,H_f$ as in the countable construction. The class retains the **separated ordinary exterior**: the inactive reindexing leaves independent Gaussian pairs $(X_{0,t},Y_0)$ outside the active quantile and old visible coordinate, so
$$
       X=X_{0,t}+Q_t(\Phi(-T),H,Z),\qquad
       Y=Y_0+W,\qquad W=Z+\lambda T,                         \tag{1}
$$
with $t=-A$ or $c$, $Z\sim N(0,1/4)$, $T\sim N(0,1)$ independent, and $H$ the old active hidden labels and any private selector. The exterior is independent of $(Q_t,W)$, has common $Y_0$ variance and common covariance with $X_{0,t}$ in both readings. These properties are satisfied by the contrast-controlled constructions here: the active operation uses only its local contrast and private pair, the inactive private pair preserves independent product law conditional on the physical scores and selector, and the inactive $B$ shift just reindexes the independent uniform $B$ rank. More explicitly, condition on the selector and the inactive inputs. The inactive part of the one shared rank rotation translates the independent uniform B rank by a fixed amount; the translated rank is still uniform and independent of that conditioning. The inactive private pair is a measure-preserving permutation of its product array conditional on the physical inputs and selector, so its transformed spectator has constant conditional law. The remaining active gauge uses only the reindexed rank and active labels. This is the same separation used in the [finite-window construction](gaussian-far-tail-finite-balancing.md#2-uniform-covariance-signs-and-unchanged-extreme-residual-limits); it requires that the inactive controls do not read the active private pair. No conclusion below is asserted for a different sum-blind controller that reads the ordinary exterior in a way that invalidates (1).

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

[Exact checker for the variance and parameter inequalities](../../computations/check_exterior_deconvolution_tail_obstruction.py).

[Exact checker for the variance and parameter inequalities](../../computations/check_exterior_deconvolution_tail_obstruction.py).
