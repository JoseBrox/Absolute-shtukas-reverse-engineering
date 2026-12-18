# An orbit-tag buffer matches both deconvolved Gaussian tails

The [$B$-orbit asymmetric reflection](gaussian-B-orbit-asymmetric-reflection.md) matched the deconvolved right exponent but failed on the left; simply symmetrizing its interval suppressed both low saddles. Here an invariant diagonal buffer fixes the inverse-orbit conflict while retaining the two low saddles. A genuine integral reindexing, with the same separated exterior and old extreme full-$Y$ residual laws, matches **both leading deconvolved Gaussian tails, including their leading prefactors**, at every fixed bounded $W=w$. It does not give full conditional or ordinary pair equality.

## 1. Exact invariant phase

Keep the hard far gate at $9/10$ and old shared rank statistic
$$
     \Lambda(b)=\max_{j=0,\ldots,63}|B(b+j/64\bmod1)|.
$$
Set $\alpha=1/100$ and choose a large finite onset $L_0$. For $M=\max(|h|,|z|)>L_0$ and $\Lambda\ge\alpha M$ define the following priority reflected operation. In the diagonal buffer $\min(|h|,|z|)\ge (97/100)M$, reflect $(h,z)\mapsto(-z,-h)$ whenever $|D|\le(3/4)M$. Outside the buffer define the tag
$$
          \tau(h,z)=\begin{cases}
               \operatorname{sign}(z),& |z|>|h|,\\
               -\operatorname{sign}(h),& |h|>|z|,
          \end{cases}
$$
and reflect when $\tau D/M\in[-7/10,3/4]$. Ties of magnitudes belong to the diagonal buffer. Else use the old hard sign-matched gated far swap, or identity, with any earlier bounded private edits and invariant shutters confined to the core.

The tag is invariant under $(h,z)\mapsto(-z,-h)$: visible dominance becomes hidden dominance and the sign changes, which the minus in the tag cancels. The buffer and $M$ are invariant under both exchanges. A reflected branch satisfies $|D|/M\le.75$ and a standard gated branch requires at least $.9$, so they are disjoint and each branch is an exact involution conditional on $D,\Lambda$. Simultaneous sign negation of old labels and $D$ flips $\tau$ and $D$ together and also preserves all other geometric conditions. The asymmetric gate is therefore sign-covariant rather than symmetric within each old forward orbit.

On finite symmetric quantile arrays with rank counts divisible by 64, the allowed rotations fix $\Lambda$ exactly. Mirrored pair maps are on distinct coordinates. The shared inactive map on $(U_f,b)$ is a joint product bijection: compute $\Lambda$ from the **new** rank, invert the inactive conditional pair map using that invariant, and subtract its cyclic rotation. Thus the exact previously checked separated exterior reindex remains valid, not only its covariance. Literal physical/parity projectors and the chosen finite primitive two-flag arithmetic comparisons are retained by conjugacy and the same subset control tests; the Gaussian saddle calculation is at the true Gaussian limit. Along either conditional $Y\to\pm\infty$ coupling old $\Lambda$ is a.s. finite and $M\to\infty$, so the new reflection is eventually absent. The hard-gated base has the already matched extreme centered residual laws, which remain unchanged. Taking $L_0$ large leaves the bounded good sets of the previously calibrated finite cuts and their sign argument intact. No literal preservation of past unbounded orbit patches is required.

## 2. Both right tails at fixed $W$

Use the established deconvolved coordinates $W=Z+\lambda T$, $R=-T$, $z=2w+2\lambda R$ given $W=w$, and $b_*=2\epsilon\lambda$. Conditionally $R$ is normal of mean $\mu_R=-\lambda w/(3/4)$ and variance $1/3$. Let $N\sim N(0,\Delta)$ be independent, $\Delta=A^2-c^2$. Define the two Gaussian comparisons
$$
 G_\ell=AR+H_e+B_-,\qquad
 G_h=(c-b_*)R+B_+-2\epsilon w+N ,
$$
with the established independent old private coordinates and extreme-bin rotations. They have **the identical law** conditional on $W=w$:
$$
   \mathbb E[G_\ell\mid w]=A\mu_R=\mathbb E[G_h\mid w],\qquad
   v=\sigma'^2+\epsilon^2+A^2/3=\sigma'^2+(c-b_*)^2/3+\Delta .
                                                               \tag{1}
$$
For the means use $A-c=\epsilon\lambda$ and $b_*=2\epsilon\lambda$; for the variances expand the same identity.

We show
$$
 \Pr(Q_{-A}>x\mid w)\sim\Pr(G_\ell>x\mid w),\qquad
 \Pr(Q_c+N>x\mid w)\sim\Pr(G_h>x\mid w) \quad (x\to+\infty).    \tag{2}
$$
The estimates hold for each fixed $w$, uniformly on compact $w$ ranges when the support and rotation bounds are fixed. Here $\sim$ means ratio tends to one, not merely equality of logarithmic rate.

**Low, lower comparison.** Conditional on the value $G_\ell=s$ tending to $+\infty$, the Gaussian conditional means of $R,H_e,B_-$ grow linearly and their residual covariance is fixed. In particular $R,z,B_-\to+\infty$ and
$$
           h/z\longrightarrow 3\epsilon/(1-p)<.97
$$
in conditional probability. The ratio is positive, and the strict bound follows already from $.405<p<.406$. The visible label dominates, the buffer is off, and the positive tag applies. Since $R/z\to1/\sqrt2>.7$, there is then no reflection on $D\le-R$; ordinary standard transfer is also off there by sign. For $D\ge-R$ in the negative extreme bin, unreflected values cannot exceed $AR+H_e+B_-$; reflected values only lower the hidden summand. On all other $D$, bounded/positive contrast scores are below this threshold: if a positive standard transfer occurs then $-AD+\epsilon z\le0$ by the hard gate; otherwise they are at most $H_e+O(1)$ plus the $B$ value (or get a negative reflected value). Here $B_->0$ large is the maximum absolute orbit shift, since the other finitely many nonidentical rotations stay in compact quantile intervals. It follows that $Q_{-A}=G_\ell$ with conditional probability tending to one on that saddle. In particular the ideal upper Gaussian tail is retained with factor $1-o(1)$.

**Low, upper comparison.** At fixed $w$ with $R$ large, use $D\ge-R$ for the upper quantile bound. On its negative extreme bin the $B$ value is $B_-$; an ordinary transfer to positive $z$ on that negative half requires the rare hidden sector $H_e\le-\epsilon z$. Reflections produce $-\epsilon z$ and do not increase the score. Away from the rare sector the extreme-bin upper bound is $AR+(H_e)_++B_-$, whose $H_e\ge0$ branch is $G_\ell$ and whose other branch has strictly smaller Gaussian scale. On $D$ above the negative extreme bin the upper bound is $(H_e)_++\Lambda+C(w)$: the contrast is bounded below, any positive standard transfer is suppressed in the score by its gate, and reflected value is negative for $z>0$. For $R$ bounded above the same bound holds with adjusted $C(w)$ by the positive half-line comparison from the prior proof (when $R\to-\infty$ its reflected term $-\epsilon z$ is dominated by $-AD$). Thus these other pieces have strictly smaller Gaussian scales. In the rare sector the Gaussian tilt of the previous gated proof gives upper variance $\sigma'^2+(A+b_*)^2/5$, strictly smaller than $v$ because its difference from $v$ is $-(S-5\ell)^2/30$, where $S=A+c$, $\ell=A-c=\epsilon S$ and $\epsilon<1/5$ strictly. The finite Gaussian maxima therefore contribute only $o(\Pr(G_\ell>x))$. This proves the first equivalence of (2) including the leading prefactor.

**High, lower comparison.** Condition on $G_h=s\to+\infty$. The Gaussian saddle has $R,B_+\to+\infty$ and $B_+/z\to 3\sigma'^2/(p-2\epsilon)>\alpha$. Old $h$ is independent here and $|h|/z\to0$ in probability, so the visible label dominates positively, the short arm lies on the negative side, and the positive reflection gate is on around $D=R$. Indeed $R/z\to1/\sqrt2<.75$. The $B_+$ value is the absolute orbit maximum eventually on the saddle. On the reflected positive extreme bin the score is increasing $cD-\epsilon z+B_+$, and at $D=R$ this equals $(c-b_*)R+B_+-2\epsilon w$. Below $D=R$ the reflected part is lower, and the unreflected negative side gives at most a bounded hidden value or the smaller reflected score; above $R$ the reflected part is higher, and the unreflected positive extreme scores past the reflection end are still higher since $H_e>-\epsilon z$ on the saddle and any standard exchange increases the hidden term there. Bounded contrasts do not reach the growing comparison level because $c-b_*>0$. Thus the non-noise quantile is exactly the displayed ideal value with conditional probability tending to one on the $G_h$ saddle; adding the independent $N$ retains its Gaussian tail with factor $1-o(1)$.

**High, upper comparison and small interpolation slack.** For $|R|$ large use the contrast subset
$$
           [-.72 |z|,\,R+\delta_R],\qquad
           \delta_R=e^{-R^2/100}.
$$
It has mass at least $\Phi(R)$: the added sliver near $R$ has logarithmic mass $-(.5+.01)R^2+O(1)$, whereas the omitted negative tail has logarithmic mass at most $-.72^2 R^2+O(|R|)$, and $.72^2>.51$. The standard gate is off everywhere on this subset. In the activated sector $\Lambda\ge\alpha M$ all its positive contrasts reflect when $z>0$ and $R$ is large. Indeed for visible dominance the tag gives the full $.75M$ arm; in the diagonal buffer the arm is also full; and if the shorter $.7M$ arm is selected outside the buffer by hidden dominance then $.7M>(.7/.97)|z|>.72|z|$. A negative part of the subset left unreflected has $cD+H_e\le-.7cM+H_e\le0$ because $.7c>\epsilon$. With $z>0$, on the positive extreme bin the reflected contribution is bounded by
$$
           (c-b_*)R+B_+-2\epsilon w+c\delta_R .
$$
On the bounded or negative bins any reflected input is at most $C(w)+\Lambda$ (the term $-\epsilon z$ is nonpositive and the contrast is bounded above there), and the unreflected part is also bounded that way. If $R$ is large negative, throughout this subset the reflected term is bounded by $\Lambda+(c-b_*)R+C(w)\le\Lambda+C(w)$; the unreflected part is again suppressed by the negative contrast. For the nonactivated sectors the same estimates as the asymmetric proof apply: when $M$ is large but $\Lambda<\alpha M$ the upper Gaussian scale before adding $N$ is at most $(c+2\lambda\alpha)^2/3+(\epsilon+\alpha)^2<.1$, and on bounded sectors it is at most $\sigma'^2$. The case of $R$ bounded but $M$ large uses the finite fixed contrast interval in the prior proof. All the nuisance scales remain strictly below $v$ after adding $N$.

It remains to compare $G_h+c\delta_R$ to $G_h$ in the main upper bound. Choose $\eta>0$ below the conditional Gaussian mean coefficient of $R$ given large $G_h$. For $R\ge\eta x$ the shift is at most $ce^{-\eta^2 x^2/100}$, which changes a Gaussian upper tail by relative $o(1)$. For $R<\eta x$, the event $G_h>x-O(1)$ has probability $o(\Pr(G_h>x))$ by normal conditioning (the distance below the conditional mean grows linearly in $x$). This proves the upper part of the second equivalence in (2). All asymptotic comparisons use strict parameter gaps, so the finite bounding offsets depending on a compact $w$ range do not affect them.

## 3. Left tail and limits of the escape

Under simultaneous sign reversal of $D,h,z,T$ and the ordinary variables, the tag and $D$ flip together and the buffer is unchanged. The $B$-orbit maximum and old normal rank distribution are sign-invariant; the sign-flipped rotation phase still has finite shifts and fixed extreme-bin rotations. Thus the same proof gives (2) for the left tails as well (equivalently apply it to the negated scores at $W=-w$). The low scores have the common limiting Gaussian mean in (1) for both tail directions, and the high scores plus the exterior noise have that same mean.

Therefore neither of the two Gaussian exponents nor their leading Gaussian prefactors at any fixed finite $W$ separates this explicit pair. This is a genuine counterexample to using those comparisons alone, not evidence that the conditional distributions are identical at finite argument. In particular if the bounded core and the guard from the held-out/bridge construction are retained by starting $L_0$ high, its bounded ordinary rank discrepancy remains on the old good events. No full-law, arbitrary compact exhaustion, or exact Gaussian statement about finite integral rank meshes follows.

**Open parameter margin.** The construction is not a threshold equality. For short arm $u$, long arm $v_+$, and buffer ratio $\beta$, the same arguments apply whenever
$$
 \max(\epsilon/c,\,(3\epsilon/(1-p))/\sqrt2)<u<1/\sqrt2
 <v_+<9/10,\qquad
   3\epsilon/(1-p)<\beta<\sqrt2\,u .
$$
Choose the comparison subset coefficient strictly between $1/\sqrt2$ and $\min(v_+,u/\beta)$, then take the exponential-slack exponent strictly smaller than its squared excess over $1/2$. The low saddle lies strictly outside the buffer and outside its short arm. The interval is nonempty by $p>2/5$, which gives both $\epsilon/c<1/\sqrt2$ and $3\epsilon/(1-p)<1$. For the inactive $\Lambda<\alpha M$ estimate, any sufficiently small $\alpha>0$ works; for the activated Gaussian saddle take it below $3\sigma'^2/(p-2\epsilon)$. Thus these two-tail leading equivalents persist under strict perturbations of the orbit-routing parameters, not only at the displayed rational choices.

[Exact checker](../../computations/check_B_orbit_two_tail_prefactor.py).
