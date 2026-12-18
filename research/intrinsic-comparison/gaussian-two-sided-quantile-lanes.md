# Two-sided quantile lanes preserve the old cuts and repair their negative mirrors

This extends the [twenty-cut balance](gaussian-far-tail-finite-balancing.md) and [countable cluster proof](gaussian-countable-cut-inverse-system.md). One common active-visible gauge family matches both complementary readings at all forty ordinary cuts
$$
        (345s_j,1000s_j),\quad (-345s_j,-1000s_j),\qquad
        s_j=1+j/5,\quad 0\le j<20 ,
$$
while retaining covariance, the prior arbitrary countable positive-strip cluster calibration, and the matched extreme residual laws. In particular the exact negative witness $(-345,-1000)$ of [the one-sided obstruction](gaussian-bounded-strip-obstruction.md) is now repaired. The construction remains sum-blind, fixes literal physical and parity-multiplicity projectors, and preserves intrinsic chart tests by one integral conjugacy. A *strictly stronger support-scoped* ordinary witness at $(-69,-200)$ still excludes bounded-rectangle exhaustion, even in a larger two-sided class.

## 1. Disjoint inverse lanes, not naive reflection

Use the established shared source private sum $B+H_e+H_f$, with $\operatorname{sd}(H_e)=\operatorname{sd}(H_f)=\epsilon=1-2p$ and $\operatorname{sd}(B)=\sigma'$. For edge $e$ put $h=H_e/\epsilon$ and $z=2Z_f$. Here $Z_f$ is the target-visible ordinary residual of the other edge's three-class score. Write $J=[-8,8]$, $a_j=200s_j-20$, and $I_{j,+}=[a_j,a_j+40)$, $I_{j,-}=-I_{j,+}$. A reflected copy of the old swap is not automatically bijective when both signs are enabled: e.g. on $D>0$, both would send their disjoint forward rectangles into the same positive hidden inverse rectangle.

For each $j$ choose Gaussian-mass matched intervals
$$
  L_{j,+}\subset[a_j-4,a_j-3],\qquad
  L_{j,-}\subset[a_j-8,a_j-7],
$$
where $L_{j,\pm}$ is positive and has the same standard normal mass as $I_{j,\pm}$. These intervals exist: the mass of $I_{j,+}$ is at most $40\phi(a_j)$; even the first reservoir interval has mass at least $\phi(a_j-3)>40\phi(a_j)$ since $a_j\ge180$, and the second reservoir has more. Let $f_{j,\pm}$ be the order-preserving equal-mass map $I_{j,\pm}\to L_{j,\pm}$, i.e. translation in standard normal quantile coordinates.

For any enabled sign-labeled window $I=I_{j,\pm}$, on $D>0$ exchange $J\times I$ with $L_{j,\pm}\times J$ by $(h,z)\mapsto(f_{j,\pm}(z),h)$ and its inverse. On $D<0$ exchange $J\times I$ with $(-L_{j,\pm})\times J$ by $(h,z)\mapsto(-f_{j,\pm}(z),h)$ and its inverse. This preserves product measure. At either contrast sign the forward boxes are disjoint, inverse boxes have distinct hidden ranges, and forward and inverse boxes are disjoint because their large coordinates are different. Every support has $\max(|h|,|z|)\ge172$ and at most 980, so the fixed dominating-sign far exchange never interferes. The countable four-box shells beyond standardized visible height 1000 are disjoint as well: opposite-type overlaps would require both the large old and large new coordinate in the other's small interval, and the old small interval is $J$. Use the same mirrored operation on the distinct $(H_f,Z_e)$ register pair, and the previous two options of common contrast-dependent phases on $B$.

Each operation is an exact coordinate permutation on a sufficiently fine symmetric standard normal quantile array: approximate the forward intervals there, take actual inverse intervals of the same integer rank length inside the larger reservoir, and use translations and reflection of rank entries. This uses the strict reservoir mass margin, not an approximation to measure preservation. With finite truncations and enough selector copies, conjugate the entire target chart by the resulting permutation once. Physical/contrast masks and parity-multiplicity projectors are literally fixed. The private visible mark is transported, not asserted equal to its former literal coordinate projector. The same finite arbitrary-subset prefix controls give primitive integral pair sums and the conditional antithetic-quantile law on the true Gaussian mesh. Thus the fixed two-flag arithmetic comparisons follow from the split templates as previously; no unrestricted mixed multi-flag arithmetic is inferred.

## 2. Exact independent sign selection at forty cuts

For an enabled window, on its good old labels $(h,z)\in J\times I_{j,\pm}$, the active hidden value is $K\operatorname{sign}D$, with
$$
 K=\epsilon f_{j,\pm}(z),\qquad
 K>(11/60)(200s_j-28)=(110/3)s_j-77/15,\qquad K<40s_j .
$$
Use the good events from the twenty-cut proof for the positive $Y$ band $(1000s_j,1000s_j+1]$ and their absolute-value analogues for its negative reflected band. Conditional on $Y$ in either band, the failures of $z\in I_{j,\pm}$, $|h|\le8$, $|T-\mathbb E[T\mid Y]|\le10$, $\sup_d|B'_d|\le4$, and centered ordinary Gaussian error of size at most 4 have combined probability below $.14$. This is the same bound $1/361+2/4096+1/100+1/8$. In particular $|T|>280s_j-10$ on the good set and $A|T|>2K$. If the window is on, the conditional $\Phi(-T)$ quantile of $tD+K\operatorname{sign}D$ is
$$
 \begin{array}{c|cc}
     &t=-A&t=c\\ \hline
 T>0&-AT+K&-cT-K\\
 T<0&-AT-K&-cT+K .
 \end{array}
$$
For low $A|T|>2K$ excludes the competing half of $D$; for high the increasing or decreasing Gaussian half gives the displayed tail directly. Restoring the $B$ phase changes these quantiles by at most 4 and adding the ordinary error adds at most 4. With $81/200<p<49/120$, on the positive band we have
$$
 m_\ell(y)+K-8>324s_j+(110/3)s_j-197/15>345s_j,\qquad
 m_h(y)-K+8<330s_j+27/2<345s_j .
$$
On the reflected band exactly the reflected regression inequalities hold with the same margins (no sign symmetry of the $B$ mode is used). Therefore when enabled the relevant conditional probability gap has magnitude $>.72$ and the reverse of its baseline sign.

If the window is off, on the good event $z\in I_{j,\pm}, |h|\le8$ every visible/private exchange is inactive for every active $D$, regardless of the other thirty-nine switches or the countable shell choices. The event fails with conditional probability $<1/361+1/4096<.004$, and the baseline ordinary gap has magnitude $>.13$, by the previous mean-absolute-error bound $5.6$ and the regression margin at least $(35s_j-1)/3$ and $15s_j$. A one-unit shift of the Gaussian density bounds the fraction of the tails outside the bands by $.01$. Writing $q_s=\Pr(N(0,5/2)>1000s)$, for each positive observation the low-minus-high upper-tail cut gap is $>q_s/10$ off and $<-2q_s/3$ on. For each negative observation the low-minus-high lower-tail cut gap is $<-q_s/10$ off and $>2q_s/3$ on. Positive lower-cut gap is the negative of the positive upper-tail cut gap because the source marginal is fixed. Every sign estimate is uniform in the $B$ phase and all other switches.

Relative to no visible/private change all operations are still supported on $\max(|h|,|z|)>10$, and they preserve the two conditional Gaussian marginals. Therefore the prior covariance sign test remains valid: $G<-1/30$ in the identity $B$ phase and $G>1/30$ in the asymmetric one, where the actual covariance gap is $\lambda G$. For each sign branch of the forty cuts and covariance, first solve the same countable positive cluster target vector by the earlier block contraction. The good events in those shells have positive standardized $z>1000$, where no new compact lane acts, so every scaled response, error and contraction bound is uniform in the branch. Then apply the sign-vector convex hull argument at the fixed countable target vector. The resulting mixture matches the forty ordinary cuts and covariance exactly in the common Gaussian limit in both complementary readings. The auxiliary selector choices can all be made rational at finite integral approximants. All finite compact lane edits vanish as $|z|\to\infty$; the countable modifications have selector probabilities $\eta_j\to0$. Consequently the fixed far exchange still gives the same matching extreme centered conditional residual laws. This proof does not require preserving the earlier **choice of phases**, only the earlier named covariances and cut values.

## 3. A central obstruction robust under broader two-sided phases

There remains a uniform raw mixed-rank gap for a more general class than the forty-window construction: allow arbitrary two-sided visible/private edits supported where $\max(|h|,|z|)\ge100$, provided the inactive reindexing and exterior Gaussian laws remain as stated and the main $B$ mode is constant on each extreme active-contrast bin beyond $|D|=3$, with the same $32$-shift maximum bound. The support assumption alone, without those other hypotheses, is not asserted to suffice.

At $Y=y\in[-201,-200]$ use
$$
 |Z-y/10|\le10,\quad |h|\le8,\quad
 |T-\mathbb E[T\mid Y]|\le10,\quad \sup_d |B'_d|\le4 .
$$
Their conditional failure probability is below
$$
             1/400+1/4096+1/100+1/4096<.013 .
$$
Here $Z$ regression variance is at most $1/4$, $T$ regression variance at most 1, and the two exponential tail bounds are as in the prior proofs. On the good event $|z|<61$, so no visible/private edit acts at the old pair even if the visible phases are genuinely two-sided. Also $T<-46$ and $\min(A,c)(46-3)>8$ since both $A,c>1/4$. Thus the active increasing $\Phi(-T)$ quantile of $tD+H_e+B'_D$ is **exactly** $-|t|T+H_e+B_{\mathrm{ext}}$ from its upper extreme bin; the wrong region $|D|\le3$ or opposite half cannot reach the displayed threshold. This follows by bounding $B'_D$ by 4, while its correct tail value is constant for $|D|>3$. Define this ideal Gaussian score for all samples, including those off the good event. For either reading its conditional normal variance given $Y$ is less than the source variance $1+2p<2$, and its means are the same baseline regressions $m_\ell,m_h$.

At $x=-69$ the low conditional mean on this band is above $-69+167/50$, whereas the high is below $-72$. Chebyshev gives the ideal low-minus-high conditional probability gap
$$
    \le -1+2/(167/50)^2+2/3^2<-.59 .
$$
The actual gap changes by less than $.026$ on this band. Below $Y=-201$ the remaining tail has probability less than $.01$ of $q_{200}=\Pr(Y<-200)$ by a unit normal-density shift. It follows that the raw normalized-rank gap is
$$
     D(-69,-200)<-\tfrac12 q_{200},\qquad
     |D(-69,-200)|>\tfrac18e^{-8081}.
$$
The last inequality integrates the $N(0,5/2)$ density over $[200,201]$. This positive absolute defect is independent of how both tails are calibrated and survives all mixtures of the class. Since the new family is sum-blind, its untouched physical Gaussian sums again force analytic mixed-rank CDFs. Replacing the old witness by this one in the [tensor interpolation bound](gaussian-bounded-strip-obstruction.md) gives a finite obstructing grid in any bounded rectangle. The result does **not** rule out two-sided controllers that also act in the central label square, or sum-dependent phases for which that Gaussian smoothing argument fails.

**Sharper support radius and absolute defect.** The same argument works for edits supported already on $\max(|h|,|z|)\ge25$, by using $x=-34.5$ and $y=-100$. On the band $Y\in[-101,-100]$ require $|Z-Y/10|\le2$, $|T-\mathbb E[T\mid Y]|\le4$, $|h|\le8$, and $\sup_d|B'_d|\le14/5$. Then $|z|\le24.2$ and $T<-24$. Since $\min(A,c)>7/25$, we have $\min(A,c)(24-3)>28/5$, so the same unedited extreme-bin quantile formula is exact. The conditional complement is below $.008$: bounds for the first two events are each $2e^{-8}<.0007$, the hidden bound is $2e^{-32}<.0001$, and the main-phase maximum bound is
$$
   64e^{-(14/5)^2/(2\sigma'^2)}<64e^{-46/5}<.0065 .
$$
For fully rational verification of the last simple exponential constants one can use $e>1957/720$ and $e^{1/5}>1+1/5+1/50$. The two ideal conditional means sit at least $1.5$ on opposite sides of $x=-34.5$ (use $m_\ell(y)>-(49/150)101$ and $m_h(y)<-36$), and variances are at most 2. Since $\Phi(-a)\le \tfrac12e^{-a^2/2}$ for $a\ge0$ (the exponentially reweighted tail is decreasing by the elementary normal Mills inequality), the ideal low-minus-high probability gap is less than $-1+e^{-9/16}<-2/5$. The extra lower tail outside this band has mass $<.01 q_{100}$ where $q_{100}=\Pr(Y<-100)$. Therefore
$$
                 D(-34.5,-100)<-q_{100}/3,
                 \qquad |D(-34.5,-100)|>e^{-2041}/12.
$$
This is an improved uniform witness for the larger support-scoped two-sided class. If its controllers are sum-blind, use it in place of the old witness in the bounded-rectangle interpolation theorem.
