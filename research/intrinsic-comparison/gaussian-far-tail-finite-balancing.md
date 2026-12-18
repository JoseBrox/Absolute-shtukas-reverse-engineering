# Compact signed windows balance twenty ordinary Gaussian cuts and covariance

Use the physical midpoint Gaussian mesh, balanced contrast fibres, parity multiplicities, and source/target singleton comparisons from [the rare-tail exchange](gaussian-tail-visible-phase.md). Keep that exchange on both target edges in every branch. One shared commuting integral gauge family makes both the limiting covariance gap and all twenty ordinary lower-cut gaps at
$$
 (x_j,y_j)=(345s_j,1000s_j),\qquad s_j=1+j/5,\quad 0\le j<20,
$$
vanish simultaneously in both complementary readings. It preserves the matched extreme *untagged* residual laws and the literal physical and parity-multiplicity projectors. A different explicit ordinary cut $(6831/4,4950)$ fails in every branch and mixture of this family. This concerns the named source/target comparisons and fixed two-flag tests, not arbitrary mixed flags or global chart compatibility.

## 1. Compact signed exchanges

Put $A=(1-p)/\sqrt2$, $c=p/\sqrt2$, $\lambda=1/\sqrt2$,
$p=1-(3/8)\log_2 3$, $\epsilon=1-2p$, and
$\sigma'=\sqrt{2p(1-p)-2\epsilon^2}$. Use one reused source private sum $B+H_e+H_f$ of independent centered Gaussians of respective standard deviations $\sigma',\epsilon,\epsilon$. The target reading active on edge $e$ uses its parity packet and the other edge's ordinary visible residual $Z=Z_f$ of sd $1/2$; reverse the roles for active $f$. Write the standardized labels $h=H_e/\epsilon,\ z=2Z_f$.

Let $I_j=[200s_j-20,200s_j+20)$ and $J=[-8,8]$. The $I_j$ partition $[180,980)$. For each enabled $j$:
* On $D_e>0$, exchange $J\times I_j$ with $I_j\times J$ by $(h,z)\mapsto(z,h)$.
* On $D_e<0$, exchange $J\times I_j$ with $(-I_j)\times J$ by $(h,z)\mapsto(-z,-h)$.

These are involutions, and their supports for different $j$ (including the inverse boxes) are disjoint on each sign. The existing dominating-sign exchange on $\max(|h|,|z|)>1000$ is disjoint from them too. Apply the reflected operations on the distinct pair $(H_f,Z_e)$, using the native orientation of $D_f$. In every branch either both main phases on $B$ are identity or both use the previous 64-bin rotations. The phases on the single reused $B$ add, while the other operations act on disjoint registers. The controllers only read literal physical contrasts and do not move parity multiplicities.

On a common finite symmetric standard normal quantile array reflection is exact rank reflection, so all exchanges including their boundaries are actual integral permutations. Conjugate the whole target chart once and leave the source chart literal. Every intrinsic target test is thus preserved, as are the literal physical and parity projectors. The transported private visible $Z$ marks are not the old untransported coordinate projectors. After undoing the target gauge, the source cut in the active contrast is a literal coordinate subset opposed to an old target prefix. Include the same previously established all-prime primitive subset controls and integral pair splitting: each mesh gives the conditional antithetic-quantile formula and the selected two-flag arithmetic tests. Refining the physical fibres and then the ordinary quantile coordinates gives the true Gaussian limit, since all new boundaries are null. Branch probabilities are realized by rational copy proportions tending to their specified values. The exchange windows have extraordinarily small unconditional probability; this is not a small finite exact witness.

## 2. Uniform covariance signs and unchanged extreme residual limits

Undoing the inactive $B$ rotation just reindexes an independent uniform rank. The inactive pair operation acts on invisible coordinates and reindexes an independent Gaussian spectator, as its conditional product law is unchanged. Thus in the active comparison
$$
 Y=Y_0+Z+\lambda T,\qquad X=X_0+Q_t(\Phi(-T),H,Z),
$$
where $Q_t$ is the increasing conditional quantile of $tD+B'_D+H'_e$ at fixed old hidden labels $H$ and old $Z$, with $t=-A$ (low) or $t=c$ (high). The jointly Gaussian ordinary pair $(X_0,Y_0)$ is independent of $Z,T$ and the reindexed old hidden labels, with fixed covariance $d_0=3p/2+1/2$. The source marginal is the same Gaussian in both readings and $Y\sim N(0,5/2)$ in all branches.

Let $G=J(c)-J(-A)$ where $J(t)$ is the mean rearrangement covariance of the conditional score against a standard normal. The ordinary shift $\mathbb E[H'_e Z]$ is common to both orientations, so their covariance gap (low minus high) is $\lambda G$. Both the compact and far edits preserve the marginal law of $H'_e$ conditional on $D$. Their combined support is contained in $\max(|h|,|z|)>10$. Therefore
$$
 \|H'_e-H_e\|_2
 \le \|H'_e-H_e\|_4\,\mathbb P(\max(|h|,|z|)>10)^{1/4}
 < (4/5)2^{-12}=1/5120,
$$
using the fourth norms of the two Gaussian marginals, $\epsilon<1/5$, and $4e^{-50}<2^{-48}$. Coupling the inputs and using quadratic-transport Lipschitz continuity of the rearrangement covariance gives the same bound on each $J(t)$ displacement. Before visible/private edits $G=c-A$ for the identity $B$ phase, while [the reduced-variance certificate](check_tail_visible_phase.py) gives $G>1/25$ for the asymmetric phase. Thus
$$
           G_{\rm identity}<-1/30,\qquad G_{\rm asym}>1/30
$$
for every set of enabled windows. All new operations are identically off for fixed old $|z|>980$, regardless of $D$ and hidden labels. In the coupled regression $Y=y$ of the rare-tail proof, $Z=y/10+\widetilde Z$ tends to the corresponding infinity. Hence the same limiting centered Gaussian residual laws, with centering $(d_0-c\lambda)y/(5/2)$, hold in every branch and mixture for both tails.

## 3. The sign of each cut is selected independently

Set $q_s=\mathbb P(Y>1000s)>0$ and
$$
 \Delta_s=\mathbb P_{\rm low}(X\le345s,Y>1000s)
           -\mathbb P_{\rm high}(X\le345s,Y>1000s).
$$
The unchanged equal source marginals make the lower-cut gap $-\Delta_s$. For $s=s_j$, either $B$ phase and every choice of other windows satisfy
$$
  \Delta_s>q_s/10\quad\text{if window $j$ is off},\qquad
  \Delta_s<-2q_s/3\quad\text{if window $j$ is on}.                  \tag{1}
$$

Condition on $Y=y\in(1000s,1000s+1]$. The Gaussian regression of $Z$ has mean $y/10$ and variance at most $1/4$; that of $T$ has mean $\lambda y/(5/2)$ and variance at most 1. Before any visible/private exchange, $X_0-|t|T$ has regression $m_\ell(y)=.8p\,y$ or $m_h(y)=(.4p+.2)y$, and its centered conditional Gaussian has variance below 2. The conditional active quantile differs in mean absolute value from $-|t|T$ by at most $\sigma'\sqrt{32}+\epsilon$: for fixed hidden labels the pointwise score displacement from $tD$ is bounded by the maximum of at most 32 rotated $B$ values plus $|H_e|$, with old hidden labels independent of $Y$. The total mean absolute error from $m_t(y)$ is thus below $5.6$, using $\sigma'<.65$ and $\epsilon<.2$. Since $.8p<1/3$ and $.4p+.2>.36$, the no-visible-edit conditional probability difference is more than
$$
 1-\frac{5.6}{(35s-1)/3}-\frac{5.6}{15s}>.13\qquad(s\ge1)
$$
by Markov. If $j$ is off, the event $z\in I_j,\ |h|\le8$ makes every exchange inactive for all $D$: no other forward box uses these visible ranks, inverse boxes require $|z|\le8$, and both coordinates are below the far trigger. Its complement has probability below $1/361+1/4096<.004$ conditional on $Y=y$, by Chebyshev for $|Z-y/10|\le9.5$ and the normal tail bound for $h$. Each probability changes by at most this. A unit shift in the normal density gives
$$
 \frac{\mathbb P(Y>1000s+1)}{q_s}
       \le e^{-(1000s+.5)/(5/2)}<.01 .
$$
The outer part of the tail has interval mass at most $.01q_s$. This proves the first assertion in (1).

If $j$ is on, use the following good events conditional on $Y=y$: $z\in I_j$, $|h|\le8$, $\sup_d|B'_d|\le4$, $|T-\mathbb E[T\mid Y]|\le10$, and the centered Gaussian residual of $X_0-|t|T$ has size $\le4$. Their union of failures has probability at most
$$
 1/361+1/4096+1/4096+1/100+1/8<.14 .
$$
For $B$ use the union bound $64e^{-16/(2\sigma'^2)}<1/4096$ on the 32 rotations of its uniform old rank. No independence of the rotations is needed. The other bounds were above or are conditional Chebyshev. On the good event put $K=\epsilon z=2\epsilon Z$. The active input score differs by at most 4 from $tD+K\operatorname{sign}D$. Since $\epsilon\in(11/60,1/5)$ and $T>280s-10$, we have $AT>2K$ (indeed $AT>112s-4$ and $2K<80s+8$). The increasing $\Phi(-T)$ quantiles of this unperturbed function are exactly $-AT+K$ and $-cT-K$ in the low and high readings. For low the $D<0$ half starts at $-K$, above $-AT+K$, so the quantile is from $D\ge T$ alone. For high the positive half is bounded below by $K$, and only $D\le-T$ contributes. The pointwise 4-bound changes these quantiles by no more than 4. Thus $X$ is within 8 of $m_\ell(y)+K$ or $m_h(y)-K$ on the respective good event. The rational margins are
$$
 \begin{split}
 m_\ell(y)+K-8&>320s+(110s-11)/3-8\ge345s,\\
 m_h(y)-K+8&<(11/30)(1000s+1)-(110s-11)/3+8
                  =330s+361/30<345s .
 \end{split}
$$
Therefore the low conditional $X$ probability is below $.14$, while the high probability exceeds $.86$. The same tail ratio proves the second assertion in (1). The bounds hold by the common reflection in both complementary orientations.

## 4. Exact simultaneous balancing and its radii

For every sign vector in the 21 coordinates $G,\Delta_{s_0},\ldots,\Delta_{s_{19}}$, choose the $B$ phase according to the first sign, and toggle the windows according to their signs in (1). The resulting branch has the prescribed signs with absolute magnitudes at least $1/30,q_{s_j}/10$. The convex hull consequently contains the closed box
$$
              |G|\le1/30,\qquad |\Delta_{s_j}|\le q_{s_j}/10\quad(0\le j<20).
$$
For any linear functional choose the branch with coordinate signs aligned with its coefficients. Its value is at least the support function of the displayed box, proving inclusion by finite-dimensional separation. The branch selector mixtures realize the convex hull because the compared moments and probabilities are affine in selector weights. Hence all 21 gaps can be set to zero exactly in the common limit in both orientations. At most 22 branches are needed, by successively removing an element through any affine dependence among more positively weighted vectors. In actual covariance units the half-width is $\lambda/30$. Each cut half-width is at least $\exp(-4801^2/5)/40$ by integrating the $N(0,5/2)$ density on a unit interval. This result does not require numerical evaluation of the mixing coefficients.

## 5. Independent held-out ordinary failure

Set $s=99/20$, so the cut is $(6831/4,4950)$. On $Y=y\in(4950,4951]$, $|Z-y/10|\le4.5$ now forces $980<2Z<1000$, in a gap between every compact window and the far exchange. Add $|h|\le8$: every visible/private exchange is inactive for all active $D$, with conditional failure at most $1/81+1/4096<.013$. Before the edits the band separates the low and high regressions from the cut by more than 46 and 60 respectively, since $s\ge4$. Therefore the old conditional probability difference exceeds
$$
                    1-5.6/46-5.6/60>3/4.
$$
It remains larger than $3/4-2(.013)$ after all edits. Allowing the outer tail shows $\Delta_s>2q_s/3$ in every branch and mixture, including any exact calibration in §4. Independently, the explicit $Z>1000$ tagged counterexample of the rare-tail construction is unchanged, since the compact operation is identically off when that old visible mark is selected. The ordinary held-out test just proved needs no transported visible or parity packet tag. It limits this finite supported class, not the possibility of repairs with other windows or more general interactions.
