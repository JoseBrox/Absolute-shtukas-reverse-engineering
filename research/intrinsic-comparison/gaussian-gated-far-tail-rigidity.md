# A noncanonical gated far mode changes the saddle, but not the no-go

The [exterior-deconvolution obstruction](gaussian-exterior-deconvolution-tail-obstruction.md) for canonical far exchanges uses a high-right-tail route with visible transfer. There is an actual integral mode which removes that route while preserving both previously matched extreme conditional residual laws and ordinary exterior independence. A different, sharper tail obstruction applies: within a nonempty gate window both deconvolved raw right-tail logarithmic variance scales are rigid, and their gap is too small for equality after exterior deconvolution. This separates a failure of the old proof mechanism from an escape from the ordinary joint-law obstruction.

## 1. A genuine farther-contrast gate and its scope

Keep the same $p,\epsilon=1-2p,\lambda=1/\sqrt2$, $A=(1-p)/\sqrt2$, and $c=p/\sqrt2$. As before $h=H_e/\epsilon$, $z=2Z_f$, and put $M=\max(|h|,|z|)$. Away from a bounded private-pair core use a sign-matched standard exchange: the active pair may be swapped by $(h,z)\mapsto(z,h)$ only when the sign of the dominant coordinate agrees with the sign of the literal $D$. Ties can be fixed; they are null in the Gaussian model. In addition require
$$
  |D|\ge\theta_- M\quad\text{for any such exchange},\qquad
  \text{exchange necessarily if }|D|\ge\theta_+ M
          \text{ and the sign agrees},                     \tag{1}
$$
where
$$
           1/\sqrt2<\theta_-\le\theta_+<\sqrt2-\epsilon/A.
                                                               \tag{2}
$$
In the intermediate gate region the decision can depend on the local contrast, the pair and the independent selector, but not on the old shared $B$ rank or the exterior; it must be invariant under exchanging the pair. The interval in (2) is nonempty because $p>1/3$. The hard gate $\theta_-=\theta_+=9/10$ is an example: the upper inequality is equivalent to $.9 A<p$, which follows from $p>2/5$ and $\sqrt2>7/5$. Require the same local/reflected architecture, separated exterior and finitely many possible $B$ rotations as before, such that beyond a common fixed contrast bound the active extreme-bin value $B_-$ or $B_+$ is a specified rotation independent of further changes of $D$ (the rotation may depend on old labels or selector, not on the old $B$ rank). Bounded-box central reindexings and invariant shutters are allowed, provided they leave the stated separated-exterior factorization and do not change the tail rules (1). Their forward and inverse supports in the private pair are bounded; in particular in the core their hidden score stays bounded by some $C$.

The magnitude $M$ and sign of the dominant coordinate are invariant under swap, so the hard gate, and every invariant selection just described, is literally a permutation on a symmetric finite quantile array conditional on the physical contrast and selector. With disjoint mirrored private pairs and cyclic $B$ translations, the same exact joint inactive reindex from §4 of the prior proof applies. Thus after passage to the Gaussian pair law the Gaussian ordinary exterior is independent, not simply decorrelated. Physical/parity projectors remain literal; the private visible mark is transported. Existing finite primitive arbitrary-subset prefix comparisons can be carried along on each finite discretization. As before exact within-chart conjugacy and those selected two-flag arithmetic properties are finite statements; the conditional tail analysis is for the true Gaussian limit after the discretization has been refined.

## 2. Both extreme conditional residual laws survive

In the coupled conditioning $Y=y$ as $y\to+\infty$, $z$ and $T$ both tend to $+\infty$ and $T/z\to\sqrt2$, while the old $h$ and all possible $B$ values are fixed along the coupling. Hence the dominant private coordinate is $z$. For the low reading the candidate lower quantile is
$$
                    -AT+\epsilon z+B_+ .
$$
It comes from the positive contrast extreme tail, where the gate is mandatory by (2). Any unswapped positive point has $D<\theta_+ z$ and hence score at least $-A\theta_+ z+H_e-\sup|B'_D|$, strictly above the candidate for large $y$, since $A(\sqrt2-\theta_+)>\epsilon$. Negative points are likewise above it. Swapped positive points use the constant extreme-bin $B_+$ for all sufficiently large $z$ where the gate permits (1); they yield the exact quantile as in the canonical proof. The high lower quantile remains $-cT+H_e+B_-$, coming from the negative contrast tail on which the sign condition forbids transfer, and the positive side cannot reach it. For $y\to-\infty$, reflect the signs: the low upper quantile comes from the negative transferred tail and the high from the positive untransferred tail. The resulting exact eventual formulas agree with those of the canonical rare-tail exchange, including the same Gaussian variance transfer. Thus both ordinary extreme centered residual laws coincide just as before, with centering $(d_0-c\lambda)y/(5/2)$, in both complementary readings.

In contrast, for the deconvolved ordinary $W=Z+\lambda T$ fixed, take $T=-r\to-\infty$ and bounded old $h$. Then $z=2w+2\lambda r$ and $r/z\to1/\sqrt2$. The high positive-contrast saddle near $D=r$ is **gated off** by (2). Its conditional quantile is eventually $cr+H_e+B_+$, not $cr+\epsilon z+B_+$. Indeed below $D=r$ no near-tail transfer can occur, and above $D=r$ the transfer, when permitted, only raises the high score for these old labels. The constant $B_+$ on this extreme bin yields the exact indicated quantile; the opposite or bounded-contrast parts are separated from this growing threshold. Hence the old canonical high lower-bound exponent really has changed, although the full-$Y$ extreme residual laws have not.

## 3. Exact gated right-tail exponents at fixed deconvolved $W$

Use the exact exterior factorization and notation of the prior proof. Given $W=w$, $T$ is Gaussian of variance $1/3$, independent of the old hidden ranks and private selector, and $z=2w-2\lambda T$. From $p>2/5$ we have both $A\theta_->\epsilon$ and $c\theta_->\epsilon$: at $\theta=1/\sqrt2$ the latter is $p/2>\epsilon$ and the former is $(1-p)/2>\epsilon$. Let $M_B$ be the maximum absolute value over the finitely many allowed $B$ shifts. We claim for either magnitude $\tau=|t|\in\{A,c\}$ that
$$
   Q_t(\Phi(-T),H,Z)\le \tau(-T)_++(H_e)_++M_B+C(w)
                                                               \tag{3}
$$
with $C(w)$ bounded for $w$ in compact sets, and fixed by the bounded core and gate lower threshold.

For $T=-r<0$ with sufficiently large $r$ at fixed $w$, $z>0$ and $\theta_-z>r$. In the low reading consider $D\ge-r$, a set of mass $\Phi(r)$. A swap for $-r\le D\le0$ is impossible since $|D|\le r<\theta_-M$. Positive $D$ that do swap have $-AD+\epsilon z\le(\epsilon-A\theta_-)M\le0$. All no-swap points in this set are bounded by $Ar+(H_e)_+$. In the high reading use $D\le r$, also of mass $\Phi(r)$. A swap on $0\le D\le r$ is impossible; any negative $D$ that swaps has $cD+\epsilon z\le(\epsilon-c\theta_-)M\le0$. The no-swap upper bound is $cr+(H_e)_+$. For $r$ in the bounded exceptional range (depending on $w$), $z$ is bounded so any swapped value and any bounded-core value is absorbed in $C(w)$. Finally when $T\ge0$ the relevant upper-bound subsets are $D\ge T$ for the low reading and $D\le -T$ for high, each of mass $\Phi(-T)$. On these subsets either no exchange acts (bound $(H_e)_+$), a transferred $z$ is nonpositive, or its positive contribution is killed by the necessary gate as above. The bounded core is again absorbed by $C(w)$. This proves (3) directly by conditional quantiles. Expanding the positive parts and the finite absolute maximum in (3) gives a finite union of Gaussian upper bounds at fixed $W=w$, yielding
$$
 \limsup_{x\to+\infty}x^{-2}\log\Pr(Q_t>x\mid W=w)
      \le -\frac1{2v_t},\qquad v_t=\sigma'^2+\epsilon^2+t^2/3.
                                                               \tag{4}
$$

For the lower bound, use $T=-r$ large in magnitude and $h\ge0$, which need not stay bounded. Then $z>0$, both private labels are nonnegative, and the bounded core is absent. In low reading every $D\le-r+1$ stays untransferred (negative contrast against positive dominance) and lies in the extreme constant-$B_-$ bin. Therefore $Q_{-A}\ge Ar+H_e+B_- -A$ using the strict excess of the subset mass over $1-\Phi(r)$. In high reading, use $D\ge r-1$. The no-swap bound is $cr+H_e+B_+-c$. If it swaps with $h\le z$ the hidden contribution increases, giving the same lower bound. If it swaps with $h>z$, then $D\ge\theta_-h$ and
$$
     cD+\epsilon z-(cr+\epsilon h)
      \ \ge\ (c\theta_--\epsilon)h+\epsilon z-cr
      \ \ge\ c(\theta_-z-r)>0.
$$
Thus $Q_c\ge cr+H_e+B_+-c$ on these old label conditions. These extreme $B$ values have the same normal marginal independent of old $H_e,T$ conditional on $W=w$ (a specified rotation of the uniform old $B$ rank; any selector dependence of the rotation does not change that conditional law). In the lower Gaussian sum $\tau r+H_e+B_\pm$, conditional on it being large, the conditional means of both $r$ and $H_e$ tend linearly to $+\infty$, since both coefficients and variances are positive; their residual variances are fixed. Consequently restricting to $r$ large and $h\ge0$ retains a positive fraction tending to one of the Gaussian upper tail. Thus (4) is an equality with a true limit, for both readings.

Now ordinary joint-law agreement would require
$$
   (Q_{-A},W)\ \overset{\rm law}=\ (Q_c+N,W),\qquad
                  N\sim N(0,\Delta),\quad\Delta=A^2-c^2,
$$
by the same independent exterior Gaussian cancellation. Adding this independent noise to the high Gaussian bounds adds $\Delta$ to its exact logarithmic variance scale (apply the same finite Gaussian-union upper bound and the positive-saddle lower bound with $N$ included). But
$$
    (v_c+\Delta)-v_{-A}=\tfrac23\Delta
                      =\epsilon/3>11/180.
$$
This contradicts the exact conditional tail exponents on $W=w$. The argument is untagged and does not rely on any untouched bounded visible interval. In particular the same sum-blind analyticity still forbids exact matching on a bounded rectangle with interior.

## 4. Compatibility and limitations

One may start the new gate only beyond a large fixed $M$ and retain the prior canonical far phase below that onset. This is a bounded-core change relative to the gated tail and does not affect the rigidity calculation. Each of the earlier 96 named finite core, bridge and tail cuts has its good sets in bounded private labels, or excludes action uniformly there. Starting the gate sufficiently far out leaves those sign estimates and the covariance support bounds intact; the same convex sign calibration therefore retains those finitely many cuts while changing the noncanonical far tail. More generally any specified finite set of previous translated shell calibrations may be handled first in the bounded core. This note does **not** claim preservation of the whole unbounded previous countable calibration by retaining its old three-mode patches: opposite-sign transfers in unbounded four-box shells need not satisfy (1). The no-go applies to the genuinely widened gates in (1)–(2) with separated exterior and finite-rotation $B$ hypotheses, not to unbounded affine-envelope changes, sum-dependent modes, or a different transfer mechanism with new hidden directions.

## 5. Sharper no-go without any lower or upper gate threshold

The gate window is needed to preserve the matched extreme residuals **and** to exhibit that specific saddle change, but the ordinary no-go extends further. Outside an arbitrary bounded private core, allow any selector-dependent subset of sign-matched standard swaps, with *no* necessary or mandatory contrast-magnitude threshold. One may also allow reflected exchanges on $D<0$ only (in particular the actual Far/Neither/Both orbit patches), provided ordinary exterior separation and the finite/extreme-bin $B$ hypotheses continue to hold. There need not be any lower bound on the standard far-mode probability, and the full-$Y$ extreme residuals need not be assumed. Then the upper exponent of the low conditional right tail is still given by the rigorous upper variance $v_L=\sigma'^2+\epsilon^2+A^2/3$ and after deconvolution the high conditional lower variance is at least
$$
               v_{H,*}=\sigma'^2+\Delta+(c+b)^2/5,\qquad
               b=2\epsilon\lambda .
$$
In particular their gap is strictly positive. The earlier hard-gate rate is recovered more sharply in §3.

To prove the low bound fix $W=w$, put $R=-T\sim N(\mu_w,1/3)$, and write $\epsilon z=bR+d$ where $d=2\epsilon w$. For large $R>0$, $z>0$ and $\epsilon z<AR$, since $b<A$ (equivalently $p>1/3$). For the increasing $u=\Phi(R)$ quantile use the set of contrasts $D\ge-R$ of mass $u$. On its positive half any transferred value is at most $\epsilon z<AR$, so such a swap cannot amplify the upper bound. On its negative half a swap to positive $\epsilon z$ is possible only if the hidden label dominates with negative sign, that is $H_e\le-\epsilon z$, because the positive dominant visible coordinate would not agree with the contrast. Reflected choices on the negative half produce $-\epsilon z\le0$, which do not qualify as positive transfers. Thus off that rare hidden-label sector the upper bound is $AR+(H_e)_++M_B$; on that sector one also allows the larger $(A+b)R+d+M_B$. If $R$ is bounded above, use the same contrast subset $D\ge-R$; for $T=-R\ge0$ it has only nonnegative contrasts, so reflected choices never occur, and $z$ is bounded above. The contribution of $z$ to an upper bound is then bounded, and any central edits add only a bounded term. This proves a base Gaussian-maximum tail bound with variance $v_L$ and an additional tail term on the rare sector.

Conditional on $R$, the relevant hidden Gaussian tail has probability at most
$$
               \exp[-(bR+d)^2/(2\epsilon^2)]
$$
for large $R$. The old $B$ rank is independent of the hidden label and $R$, and the finite uniform rotations bound $M_B$ by a finite Gaussian absolute maximum. Weighting the density of $R$ by the displayed tail bound completes a square, replacing precision 3 by $3+b^2/\epsilon^2=5$, up to a positive constant depending on $w$. This gives rare-sector upper variance $\sigma'^2+(A+b)^2/5$. With $S=A+c$ and $\ell=A-c$ it satisfies the exact identity
$$
           (A+b)^2/5-(A^2/3+\epsilon^2)
                     =-(S-5\ell)^2/30\le0 ,
$$
so it does not enlarge $v_L$. With only sign-matched standard exchanges the low lower bound from §3 also holds, so in that subclass the raw low exponent is exact; negative-contrast reflected choices can lower it and only the upper bound is needed.

For high, restrict old $H_e$ to the slab
$$
                    bR+d-1\le H_e\le bR+d,
$$
so $0<H_e\le\epsilon z$ for sufficiently large $R$. In the positive contrast tail $D\ge R-1$ no swap can reduce the hidden input: a standard transfer gives $\epsilon z$ and otherwise it is $H_e$, and reflected choices are on negative contrast only. Thus the quantile is at least
$$
           (c+b)R+d+B_+-1-c ,
$$
using the strictly larger-than-required tail mass. The probability of the Gaussian slab given $R$ is at least $(\epsilon\sqrt{2\pi})^{-1}e^{-(bR+d)^2/(2\epsilon^2)}$ when the slab is positive, by monotonicity of the hidden normal density. The extreme-bin $B_+$ remains the fixed-variance normal after conditioning on old labels. Complete the same square to obtain a lower bound by the Gaussian tail with variance $v_{H,*}$ after adding the independent exterior noise of variance $\Delta$. Restricting the tilted $R$ to be sufficiently large keeps a constant fraction of that tail: its conditional mean given a large comparison score tends linearly to infinity with positive coefficient. All integrations are conditional on a fixed $W=w$; constants may depend on $w$ but the variance exponents are independent of it.

The exact comparison is
$$
 \begin{split}
 v_{H,*}-v_L
   &=\frac23\Delta-\frac{(S-7\ell)^2}{30}
     =\frac{\epsilon}{3}-\frac{(1-7\epsilon)^2}{60}
       >\frac7{120}.
 \end{split}
$$
Use $11/60<\epsilon<1/5$, so $|1-7\epsilon|<2/5$. This rules out the law identity after the same exterior cancellation. The proof no longer assumes that the Far mode has any positive mass, or that the matched extreme conditional residuals are retained. In particular it supplies a direct proof for the actual countable three-mode patches of the preceding constructions, whose only unbounded reflected replacement is on $D<0$. It does not cover unbounded **positive**-contrast reflections or more general hidden values not obtained by the stated signed exchanges, nor controls that destroy the independent exterior. The positive-contrast restriction is used in the high slab lower bound, not imposed silently through a bound on selector frequencies.

[Exact checker](../../computations/check_gated_far_tail_rigidity.py).
