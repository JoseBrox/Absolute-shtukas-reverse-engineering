# The adjacent quarter–mixed comparison at all four thresholds

[@artuskg](https://github.com/artuskg) (AI-assisted research). Adapted from [pull request #65](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/65) at [`8d992c8f`](https://github.com/artuskg/Absolute-shtukas-reverse-engineering/blob/8d992c8f014c905d90e0b3a60bcac4b13fba790d/research/intrinsic-comparison/sixteen-letter-quarter-mixed-all-upper-cuts.md).

**F0.7a / F0.7b · QM4.** Reviewed proof on the specified native carrier. The numerical certificate was independently replayed. No formal verification is claimed. Base [152394d2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/152394d2911ddb28f380104fbaa17b2d8875fb02). The main claim concerns the installed law at that pin. QM4.2 is a computer-assisted interval proof. The other steps use the specified earlier one-edge and three-cut results and the installed conditional laws. The accompanying [integer replay](https://github.com/artuskg/Absolute-shtukas-reverse-engineering/blob/8d992c8f014c905d90e0b3a60bcac4b13fba790d/research/intrinsic-comparison/sixteen-letter-quarter-mixed-all-upper-cuts.py) uses only the Python standard library.

## Statement and scope

On the actual $++--$ word, retain the quarter edge $12$ and mixed edge $13$. Keep the [conditional quarter rank](sixteen-letter-full-native-quarter-conditional-comparison.md), the private stamp, the [original two retained sets and residual coupling](sixteen-letter-native-right-and-thick-left-retention.md), and all four actual first and second flags. Use the standardized scores of the [native four-cell law](sixteen-letter-four-cell-native-complete.md).

**Theorem QM4.1.** For every finite real $t,s,d,e$, the auxiliary upper intersection at
$$
 U_Q>t,\quad U_M>s,\quad D_Q>d,\quad D_M>e
$$
has strictly larger conditional probability than the literal intersection. The same holds with the quarter second cut omitted, since both quarter second scores are positive almost surely. On each compact box of these four parameters, one sufficiently fine common nested finite realization has a positive uniform gap. The comparison carries under the given physical relabelings.

This addresses the [central adjacent test](../../MASTER_PLAN.md#sixteen-letter-foundation). Previous results include [both exterior quarter first thresholds](sixteen-letter-adjacent-quarter-mixed-joint-cuts.md), [the three-cut inequality](sixteen-letter-quarter-mixed-weighted-three-cuts.md), [a uniform box](sixteen-letter-quarter-mixed-uniform-four-cut-range.md), [large and very low second-cut regions](sixteen-letter-quarter-mixed-second-cut-regions.md), [the reduction at the right seam](sixteen-letter-mixed-central-threshold-reduction.md), and [the strip through $t=1/6$](sixteen-letter-mixed-positive-quarter-strip.md). The new steps concern the central range on that same pair of edges. The proof leaves general scalar arrays with added columns, simultaneous three-edge tests, Frobenius maps, real determinants and the full integral atlas open.

The proof has three steps. First we construct increasing lower bounds that control the error from the dip in the quarter profile. Next we show that the right mixed tail gains enough probability on every second-score rectangle with $e\ge-.4$, and has a favorable conditional covariance below that cutoff. Finally we treat the installed left bands and the small residual quantile correction separately. Retaining the latter matters when both mixed thresholds are very negative.

## Exact criterion and imported facts

Write $A,B,C$ for independent standard half-normal variables divided by $\sqrt2$. Each has density $2\exp(-x^2)/\sqrt\pi$ on $x>0$. Put $S=A+B,\ T=A-C$ in the private panel, and let $X,Z$ be the independent literal copy of $S,T$. In particular $T<S$ and $Z<X$. Let $\mu$ denote either panel law. Set
$$
 Q(x)=2\Phi(x)-1,\quad F(x)=Q(x)^2\quad(x\ge0),\qquad
 q(x)=2\overline\Phi(x)\quad(x\ge0),
$$
and $F(x)=0$ for $x<0$. Here $\Phi,\phi$ are the standard normal CDF and density. The CDF of $S$ is $F$, with density $4Q(x)\phi(x)$ on the positive half-line. Indeed the orthogonal transform of two independent standard normals shows that their sum of absolute values divided by $\sqrt 2$ has the law of the maximum of two independent absolute standard normals. Also $P(T\le-v)=2\overline\Phi(v)^2$ for $v\ge0$, by the same rotation on the two opposite signs, or directly by integrating $2\phi(v)q(v)$ to infinity. Use
$$
 \begin{aligned}
 g(x)&=P(U_Q>t\mid S=x), & m(y)&=P(U_M>s\mid T=y),\\
 D&=\{S>d,T>e\}, & a&=\mu(D),\quad b=F(d),
 \end{aligned}
$$
$$
 W(v)=P(X>d,Z>e,F(X)<v),\qquad
 \mathcal D(w)=E[w(T)\{g(S)1_D-W(g(S))\}].
$$

The [actual joint count](sixteen-letter-adjacent-quarter-mixed-joint-cuts.md) is $\mathcal D(m)$. The same physical percentile tests $U_Q$ throughout. Given the whole private panel and the independent literal panel, the mixed first upper probability after the remaining stamp randomness is $m(T)$, as in that construction. In particular there is no fresh literal rank sampled independently of the literal second cut.

We use the following facts at their stated scope.

1. The physical pair is totally positive of order two (TP2). Given $A$, the two translated kernels have nonnegative ordered minors by log-concavity of the two half-normal densities extended by zero. Expanding the minor after integration and pairing the two orders of the common endpoints gives the integral of the product of minors. Multiplication by a nonnegative function of one coordinate preserves TP2. Consequently both conditional distributions are stochastically increasing, including under any such tilt wherever defined. For the general result see Dümbgen and Mösching, [Theorems 11, 13 and Remark 16](https://arxiv.org/pdf/2209.07868). Here it also follows by integrating each ordered minor over opposite sides of a cut.
2. Call $w\ge0$ admissible for this argument if $M=Ew(T)>0$ is finite and $w(T)d\mu/M$ has $T$-marginal stochastically above the original one. Use subscript $w$ for this probability. The installed $m$ is admissible by the [one-edge construction](sixteen-letter-native-right-and-thick-left-retention.md). For any admissible weight, $P_w(D)\ge a$ and $S_w$ stochastically dominates $S$, by conditioning on $T$.
3. The needed form of the [weighted three-cut proof](sixteen-letter-quarter-mixed-weighted-three-cuts.md) is
   $$
    E[w(T)g(S)1_{S>c}]\ \ge\ E[w(T)(g(S)-F(c))_+]\quad\text{for every }c. \tag{1}
   $$
   For $-5\le t\le5$ its sufficient hypothesis is the preceding dominance of $S_w$. This matters below when the weight is a complement of a retained prefix. Specifically the [two exterior arguments](native-quarter-certificate/weighted-D-exteriors.md) use only that order. The [compact argument and 19 repairs](native-quarter-certificate/weighted-D-compact-analytic-repair.md) integrate increasing lower bounds or use the same upper-tail inequalities. The low first-cut strip uses [zero adverse part](native-quarter-certificate/low-first-cut.md) and the tilted baseline. We take these existing results as inputs. The new replay does not rerun their certificates.
4. The [exterior theorem](sixteen-letter-adjacent-quarter-mixed-joint-cuts.md#full-four-cut-comparison-on-the-quarter-first-score-exteriors) proves $E[m g1_D]\ge a E[m g]$ for $t\le-5$ or $t\ge5$. The physical function $k(x)=P(T>e\mid S=x)$ is increasing, and $1_{x>d}k(x)$ is nonconstant for finite $e,d$. Indeed $k$ tends to one as $x$ tends to infinity and is below one at finite $x$. Hence the average on every proper lower percentile interval is strictly smaller than its full mean, giving $W(v)<av$ for $0<v<1$. The positive forced-selector complement and the low selector give $0<g(x)<1$ for every finite $t$, $x>0$. Thus the exterior sign here is strict. We now restrict to $-5\le t\le5$.

### Two ways to estimate the same difference

First, since $1_{x>d}k(x)$ is increasing, integration of (1) over its upper level sets gives
$$
 \mathcal D(w)\ \ge\
 \int_{x>d} g(x)\operatorname{Cov}(w(T),1_{T>e}\mid S=x)\,dF(x). \tag{2}
$$
Indeed the literal term is the integral of the right side of (1) over those levels. The auxiliary term equals the corresponding left side plus the displayed covariance. In particular $\mathcal D(1)\ge0$.

Second, suppose $0\le f\le g$ is increasing and an increasing $h$ satisfies $h\le f-\eta g$ and $E h(S)\ge0$. Then for *every* admissible $w$,
$$
 E_w[g1_D]\ge E_w[f1_D]\ge P_w(D)E_w f\ge \eta P_w(D)E_w g,\qquad
 E_w g\ge E f\ge\eta E g. \tag{3}
$$
The middle inequality uses the increasing conditional probability of $D$ given $S$ under the tilted law. The last uses $E_w h\ge E h$. Thus if $P_w(D)\ge\gamma a$ and $\gamma\eta>1$, then
$$
 \mathcal D(w)\ge (\gamma\eta-1)\eta M a E g. \tag{4}
$$
This criterion is independent of the Gaussian model. It needs just the indicated two orders, the bound $W(v)\le av$, and the two minorants. A control at the end shows why the minorants matter.

## QM4.2. Two increasing lower bounds for the native quarter profile

For every $t\le5$, (3) holds with $\eta=97/100$. We establish increasing minorants $f,h$ with $0\le f\le g$, $h\le f-.97g$ and $Eh(S)>0$. This is a finite interval proof, including the unbounded ends. All decimal constants in the proof denote rationals.

Use
$$
 \rho=\sqrt{1-\frac{3\log3}{8\log2}},\quad
 \tau=\sqrt{1-\rho^2},\quad \kappa=\rho/\tau,\quad
 N_x(u)=\phi_\tau(u-\rho x),\quad B_0(u)=\overline\Phi(\kappa u).
$$
Here $\phi_\tau(v)=\phi(v/\tau)/\tau$. We use $.636<\rho<.638,\ .770<\tau<.772,\ .823<\kappa<.829,\ 1.06<\rho/\tau^2<1.08$.

By the [positive-column construction](sixteen-letter-four-cell-native-complete.md), for $x>0$ the central quarter density before division by $Q(x)$ is
$$
 (N_x-r(x)G)_+,\quad G(u)=\min(a_0\phi_\tau(u),3.2B_0(u)\phi(u)),\quad |u|\le5,
$$
where $1.112<a_0<1.114$, $\int_{-5}^5G=1$. The mixed central mass $d_x=\int\min(N_x,r(x)G)$ satisfies
$$
 .999996 q(x)\le d_x\le q(x),\qquad d_x\le r(x)\le4.51q(x).
$$
For reference let $A_\pm(u)$ be the unsplit conditional probability of a mixed label and $\pm Y>0$ given first score $u$. Here $Y$ is the unsplit standardized second score. The installed row identity $3A_-+A_+=2B_0$ gives marginal first densities
$$
 \pi_M(u)=\tfrac43(B_0(u)+A_+(u))\phi(u),\qquad
 \pi_Q(u)=4(1-B_0(u)-A_+(u))\phi(u).
$$
In particular $A_+\le\min(2B_0,1-B_0)$.

For the displayed mass and multiplier bounds see the [native ratio estimates](native-quarter-certificate/ratio-proof.md) and the [original positive multiplier bounds](sixteen-letter-four-cell-native-complete.md#directed-replay-and-its-analytic-bounds). The mass estimate also follows directly. The two forced tails occur only for $x<.04$, with normalized cost at most $2\overline\Phi(6.4)/.96$. The extra high allocation costs at most $8.56\overline\Phi(5)/2$ after normalization, so their sum is below $4\cdot10^{-6}$.

The [high exterior](sixteen-letter-four-cell-explicit-tail-seams.md) gives an upper numerator $\overline\Phi((5-\rho x)/\tau)$ at cutoff 5. For $x\ge.04$ subtracting $8.56 q(x)B_0(5)\overline\Phi(5)$ gives a lower bound, since the forced strip is absent and $4K/Z\le8B_0/.936$ in the source notation. Use zero as lower bound for smaller $x$.

**Enclosing the multiplier without a table of roots.** Write $P_x(z)=\int_{-5}^z N_x$, $K(z)=\int_z^5 G$. Then
$$
 r(x)=\sup_{-5\le z<5}\frac{d_x-P_x(z)}{K(z)}. \tag{5}
$$
The pointwise minimum integrates to at most $P_x(z)+r(x)K(z)$ for each $z$. Since $N_x/G$ increases, equality holds at the crossing, clipped at $-5$ if necessary. Strict interiority of the mixed mass excludes a crossing only at $5$. This proves (5).

On each consecutive $x$-interval $[l,r]$ of the replay, and each $u$-interval of width $1/1000$ from $-5$ to 5, bound both densities over the **whole cell** by Gaussian monotonicity. Integrate by lower and upper rectangles. For the lower bound in (5), take a maximum over grid endpoints using the lower $d_x$, upper prefix and upper suffix, discarding negative numerators. For the upper bound on a $z$-cell use the upper $d_x$, lower prefix at the left edge and lower suffix at the right. A vanishing denominator with possible positive numerator calls for the original cap. Intersect with the displayed a priori bounds. These operations enclose the continuous multiplier. No numerical root or previously exported ratio array is used.

**Two rightward minima.** On a first-threshold interval $[j/1000,(j+1)/1000]$ enclose $g$ by integrating the lower positive-part density from the right endpoint and the upper one from the left endpoint, adding the respective high tails and dividing by the opposite bounds on $Q$. Call the results $l_i,u_i$ on consecutive $x$-cells. Use $0.99,1$ on $x\ge11$, valid even at $t=5$ by subtracting the entire $q(x)$ from the Gaussian upper tail there. For $t\le-.5$ use the lower profile at $-.5$ and upper profile one. On $x\ge\epsilon=.001$, set
$$
 f_i=\min_{k\ge i} l_k,\qquad h_i=\min_{k\ge i}(f_k-.97u_k).
$$
These increasing step functions have the required pointwise bounds. Either adjacent bound is valid on a shared grid edge.

On $0<x<\epsilon$, take $f=0$ and
$$
 h(x)=\min\{h_{\rm first},-.97\min(1,p/Q(x))\},
 \qquad p=\overline\Phi((j/1000-\rho\epsilon)/\tau).
$$
Use $p=1$ for the low half-line. The unsplit Gaussian bounds $g$ from above by $\min(1,p/Q(x))$. Integrating in $Q=\sqrt F$ gives the lower contribution
$$
 F(\epsilon)\min(0,h_{\rm first})
 -.97\min(F(\epsilon),2pQ(\epsilon)).
$$
Elsewhere multiply each $h_i$ by the lower cell mass for a nonnegative value, or the upper mass for a negative value. Omit the nonnegative tail from 11.

**Replay.** The [checker](https://github.com/artuskg/Absolute-shtukas-reverse-engineering/blob/8d992c8f014c905d90e0b3a60bcac4b13fba790d/research/intrinsic-comparison/sixteen-letter-quarter-mixed-all-upper-cuts.py) uses integer floors and ceilings, with a scale of $10^{27}$ after preparing the normal grid. Logarithms use the positive series for inverse hyperbolic tangent with a geometric remainder. Machin's formula and alternating bounds fix the normalizing constant. On the grid $j/H,\ H=10^4$, the density ratio between successive points starts at $\exp(-1/(2H^2))$ and is multiplied by $\exp(-1/H^2)$ at each step. On a cell write $r=(j/H)v+v^2/2$, $0\le v\le1/H$. Integrate $1-r\le\exp(-r)\le1-r+r^2/2$, using $r\le(j+1)v/H$ in the quadratic term. Start the backward sum at 20 with tail between zero and $\phi(20)/20$. Every operation rounds outwards.

The replay covers 4,670 finite $x$-intervals between .001 and 11, 5,500 closed first-threshold intervals, and the lower half-line. It gives $\int h\,dF\ge19811\cdot10^{-12}>0$ across that range. This lower bound applies to the minorant integral. The four-cut probability gap can tend to zero as the thresholds diverge. Only the one-variable profile needs numerical integration. For the new certificate, run `python3 -B sixteen-letter-quarter-mixed-all-upper-cuts.py` from this directory with assertions enabled. The recorded run used CPython 3.12.16. The lowest bounds in units of $10^{-12}$, rounded down, were $19329059411$ on the half-line and
$$
 13580527864,\quad 4937951250,\quad 1469666986,\quad
 95898157,\quad 1958433,\quad 19811
$$
on successive bands with endpoints $-.5,0,1,2,3,4,5$. The program also checks the rational control QM4.C and scalar estimates used later. It does not check the analytic deductions or the construction of the installed law.

## QM4.3. The retained right tail

Write $R=171/50$. For $s\ge R$ the true $m=m_s$ equals the native upper tail. Put $M_s=E m_s(T)$. We use two properties on opposite sides of zero.

For $y>0$, the [retained-right estimates](sixteen-letter-mixed-retained-right-estimates.md) give
$$
 m_s(y)\ge m_\infty(s)>0,\qquad M_s<.8365 m_\infty(s).
$$
For $R\le s<5$, $m_\infty(s)\ge.999996\int_s^5 G$. On this interval $G=3.2B_0\phi$. Thus $m_s(y)>1.195M_s$ on the whole positive side. Also
$$
 M_R\ \ge\frac43\int_R^5 B_0\phi>4\cdot10^{-7}
$$
by the original first marginal and fifteen rectangles of width .1 using right endpoints beginning at $R+.1$.

**On the negative side $m_s(-v)$ decreases weakly with $v>0$.** When $s\ge5$ this is the forced high tail in the [negative-side proof](sixteen-letter-four-cell-native-nonpositive-comparisons.md#quadrant-order-within-the-negative-part-of-m). Its density for $u\ge s$ is $(1-u^2v)_+N_{-v}(u)/q(v)$. The logarithmic derivative of the Gaussian quotient is $-(\rho/\tau^2)(u+\rho v)+\phi(v)/\overline\Phi(v)<0$ on the support $v<.04$.

For $R\le s<5$, add the central contribution $\chi(v)z_s(v)$, where $\chi(v)$ is the fraction of the negative mixed column assigned to $|U|<5$, and $z_s(v)$ is the conditional survival in that central part. Its density is proportional to $N_{-v}(u)\sigma(A_0(u)+L(v))$, where $\sigma(z)=1/(1+e^{-z})$ and both potentials decrease in their respective variables, by the [ordered negative construction](sixteen-letter-four-cell-native-complete.md#negative-columns-and-the-exact-first-score-rows). Thus the central mean of $U$ is nonpositive. Increasing $v$ by $\delta>0$ tilts the law by $\exp(-c u)$, $c=\rho\delta/\tau^2$, times a decreasing factor in $u$. Indeed the ratio of the two sigmoid factors increases with $A_0$. Dropping that factor gives an upper bound on the new survival. Jensen's inequality gives $E\exp(-cU)\ge1$ under the old law. Consequently $z_s(v+\delta)\le e^{-cs}z_s(v)$.

For clarity, $\chi(v+\delta)\le e^{.1\delta}\chi(v)$ suffices. Here are the checks using the [original tail joins](sixteen-letter-four-cell-explicit-tail-seams.md).

* For $v\le.04$, $\chi>.99$ and its absolute derivative is less than .01. Indeed both tails have argument at least $(5-.638\cdot.04)/.772>6.4$. The derivative of the selector on each tail has magnitude at most $u^2$, as the low extra threshold is below 5. The Gaussian shift contributes at most $1.08(|u|+.026)$ times the density. After division by $q(v)>.96$, use twice the integral of $5z^2\phi(z)$ over $z>6.4$, and the log derivative of $q$ of magnitude below one. The moving seam of the continuous forced selector contributes no jump.
* From .04 to $b_*^{-1}(5)$, where $b_*(v)=\rho v+\tau\overline\Phi^{-1}(.49q(v))$, the high part is absent and the low fraction increases. The low selector is fixed in the integral over $u\ge5$ and $u>\rho v$ there.
* Beyond this seam the [negative column multiplier estimate](sixteen-letter-four-cell-native-nonpositive-comparisons.md#monotonicity-of-the-negative-column-multiplier) bounds the log derivative of this same $\chi$ by .10. It uses $\chi=1-.49E[c_*(\rho v+\tau Z_0)\mid Z_0\ge\overline\Phi^{-1}(.49q(v))]$ with standard normal $Z_0$, the low coefficient $2/3<c_*<.993$, $|c_*'|<.07$ and the truncated-quantile bound.

The estimates join continuously. Since $\rho s/\tau^2>3$, the central contribution decreases. This proves the claim on the negative half-line alone.

**Joining at a negative cutoff.** At $v=.4$ the high forced term vanishes. The central survival is bounded by the ordinary $N_{-.4}$ survival truncated to $[-5,5]$, since the sigmoid is decreasing in $u$. The truncation denominator exceeds .99. On $R\le u\le5$, the Mills bound $\phi(z)/\overline\Phi(z)\le z+1/z$ gives
$$
 \frac{N_{-.4}(u)}{G(u)}
 \le1.018(.829u+.356)e^{-.424u}<.8.
$$
The last expression decreases from $R$. Hence $m_s(-.4)\le m_\infty(s)$, including $s\ge5$ when the left side vanishes. For $e\le-.4$ all values of $m_s$ above the cut dominate all those below. Equation (2) applies, strictly for finite $d,e,s,t$, because every $S=x>0$ permits both $T\le e$ and $T>0$, with a strict improvement on the positive side.

**Amplification for $e\ge-.4$.** Let $P_s=P_{m_s}$. On $c\ge0$, $P_s(T>c)\ge1.195P(T>c)$. On $-.4\le c\le0$, monotonicity on the negative half-line bounds its tilted lower probability by
$$
 P_s(T\le c)\le .805P(T\le c).
$$
Indeed the negative half has probability $1/2$ and its mean tilt relative to $M_s$ is at most $2-1.195$. Since $P(T\le-.4)=2\overline\Phi(.4)^2>.237$, the tilted upper probability is at least $1.06$ times its original value throughout. Integrate these inequalities against the upper levels of $1_{y>e}P(S>d\mid T=y)$ to obtain $P_s(D)\ge1.06a$. Equations (3) and (4) give
$$
 \mathcal D(m_s)\ \ge\ .0282\cdot.97\, M_s a E g . \tag{6}
$$
The positive-side posterior itself need not be increasing.

## QM4.4. Removing any retained left prefix

For $w\ge6$ set
$$
 \mathcal E_w=\{u\le-w:\{u^2\}<4/25\},\qquad
 H_w(v)=P_{\rm native,M}(U\in\mathcal E_w\mid T=-v).
$$
The braces around $u^2$ mean fractional part. Put $H_0=H_w(0)$ by the continuous limit at zero. We show
$$
 E[H_w(-T)\mid S=x]<4w\overline\Phi(w)<2.4\cdot10^{-8},
 \qquad \operatorname{Cov}(H_w(-T),1_{T>e}\mid S=x)\le0. \tag{7}
$$
The second statement strengthens the marginal prefix comparison in [the retention proof](sixteen-letter-native-right-and-thick-left-retention.md#every-left-prefix-has-the-correct-comparison-sign). It concerns each fixed $S=x$. The oscillating remote tail needs separate treatment.

### Bounds on the actual prefix

Let $I_w=-\mathcal E_w$ and $\delta=w^{-2}$. On $v\le0$, the forced positive-column rule gives
$$
 H_w(v)\le H_0(1+w^2v)_+,\qquad H_0=\int_{I_w}\phi_\tau(z)\,dz .
$$
The function increases weakly there because on the forced strip the normal ratio $\phi_\tau(z+\rho y)/q(y)$ decreases with $y=-v\ge0$. Indeed $y\le1/36$ and $z\ge6$. For $v\ge0$ the [low allocation](sixteen-letter-four-cell-native-tails.md#the-negative-quarter-score-tail) uses the same $b_*,c_*$ as above. In the integral over $z\in I_w$, multiply $\phi_\tau(z-\rho v)/q(v)$ by
$$
 1-\alpha+c_*(z)\alpha 1_{z\ge b_*(v)},\qquad \alpha=\min(1,z^2v).
$$

We use the elementary hazard bounds $x\le\phi(x)/\overline\Phi(x)\le x+.8$ for $x\ge0$. The lower bound follows by integrating $u\phi(u)$ above $x$, and the upper follows from $h'(x)=h(x)(h(x)-x)<1$, since the difference from one is the variance of the upper truncated normal. In particular the following bound holds for $z_0\ge6$ and $0\le\rho v\le z_0$. Under a normal density with mean $\rho v$ and deviation $\tau$ above $z_0$, the first .16 of every squared unit cell captures at least $.16/3$ of the total tail. Moving to $\sqrt{\lceil z_0^2\rceil}$ increases the cutoff by at most $1/(2z_0)$. The integrated hazard is bounded by
$$
 1/(2\tau^2)+.8/(2z_0\tau)+1/(8z_0^2\tau^2)<.94<\log3.
$$
Beyond that point the density in the squared variable is decreasing. This proves the bound and $H_0\ge(.16/3)\overline\Phi(w/\tau)$.

The following estimates will be used conditionally.

1. On $0\le v\le2w/3$, $b_*(v)<w$. This follows from monotonicity and $\overline\Phi^{-1}(.98\overline\Phi(v))<v+.021/v$ at $v=2w/3$, as in the [explicit joins](sixteen-letter-four-cell-explicit-tail-seams.md). Thus $H_w(v)\ge(2/3)H_0$. On $[\delta,2w/3]$ it increases because $\alpha=1$ and every Gaussian quotient increases. Moreover $H_w(.5)>14H_0$ by the factor $(2/3)\exp(1.06\cdot.5(6-.638/4))$.
2. On $0\le v\le\delta$, $H_w(v)\le1.5H_0$. On $z\le2w$ the Gaussian shift costs at most $\exp(2\cdot1.08/w)<1.44$. Above $2w$ the shifted tail is smaller than $.001H_0$, by the preceding lower bound at zero and Gaussian translation from $w$ to $2w-.638/w^2$ (loss factor below $e^{-40}$). Divide by $q(v)\ge1-.8/36$.
3. For $v\ge2w/3$, apply the squared-cell bound at $\max(w,b_*(v))$. If $w$ is the larger cutoff, its standardized distance is at most $.75w$. Otherwise the normalized tail after division by $q(v)$ is exactly .49. In either case
   $$
    H_w(v)\ge L_w:=.03\overline\Phi(.75w)>4w\overline\Phi(w)>1.5H_0.
   $$
   Here $(2/3)(.16/3)>.03$, and the ratio of the two Gaussian tails is at least $\exp(7w^2/32)$. The last comparison with $4w$ holds from six onward.

### Passing to every private quarter column

Given $S=x$, write $V=-T=C-A$. Its density is at most $1.13$ everywhere and at most $1.13e^{-v^2}$ on $v\ge0$, since $C$ is independent of $A$ and $S$. The conditional mean of $H_w(V)$ is bounded above by
$$
 H_0+3.6\int_0^\infty(v+1)\phi(v)
               \overline\Phi((w-\rho v)/\tau)\,dv
 <4w\overline\Phi(w).
$$
Indeed ignore the selector on $v\ge0$, use $q(v)\ge2\phi(v)/(v+1)$, and use $1.13\pi<3.6$. For the integral take a standard bivariate normal pair of correlation $\rho$ and condition on its second coordinate being above $w$. The conditional mean of one plus the absolute first coordinate is at most $1+.638(w+1/w)+.772<2+.64w$. This proves the first part of (7).

For the covariance compare the conditional means on $V\ge v_0=-e$ and $V<v_0$. The former must be at least the latter. A side of zero probability gives zero covariance.

* If $v_0\ge2w/3$, the upper side is at least $L_w$, above the full conditional mean. The same reasoning works on $[\delta,2w/3]$ when $H_w(v_0)\ge L_w$. If $1.5H_0\le H_w(v_0)<L_w$ in this middle interval, all values below the cut are at most $H_w(v_0)$, and all above are at least that large.
* In the remaining cases $v_0<.5$, and the lower side is bounded above by $1.5H_0$. If $x<.6$, the event $C>1.1$ forces $V>.5$. Its conditional probability exceeds .119, and throughout $V>.5$ one has $H_w(V)>14H_0$, by the middle and remote bounds. This alone puts the upper-side mean above $1.5H_0$.
* Suppose $x\ge.6$. By symmetry $P(A\ge x/2\mid S=x)=1/2$, so $P(T>\delta\mid S=x)>.14$ using $C<.3-1/36$. For every cut $-\delta\le v_0\le\delta$, the mean below the cut is at most
  $$
   \frac{1.13(\delta/2+1.5\delta)}{.14}H_0 <(2/3)H_0.
  $$
  The lower event has conditional probability at least .14. The two numerator integrals use the forced triangle on the negative side of $V$ and the short positive strip. If $v_0\le0$, the part from $v_0$ to zero also dominates the lower-side mean by monotonicity there. Below $-\delta$ the lower side is zero. If $\delta<v_0<.5$ remains, add the increasing segment from $\delta$ to $v_0$ to the lower side. Its mean is bounded by $H_w(v_0)$, a lower bound for the entire upper side in this remaining case.

This proves (7). In particular the weight $1-H_w(-T)$ is admissible by the original marginal prefix theorem. Equations (1), (2) and (7) give
$$
 \mathcal D(1-H_w(-\,\cdot\,))\ge0\qquad(w\ge6). \tag{8}
$$

## QM4.5. The residual mixture

Use $r(y)=m_R(y)$, $\ell_w(y)=H_w(-y)$, $\ell=\ell_6$, and $a_*(y)=r(y)+\ell(y)$. The [installed retention rule](sixteen-letter-native-right-and-thick-left-retention.md) gives $a_*\le.152$, residual mass $c_0=1-Ea_*>.9995$, $E\ell<4\cdot10^{-10}$, and increasing coupling fraction $\lambda=1/500$. The central template multiplier $r(x)$ of QM4.2 plays no role in this notation.

For $s<R$ put $w=\max(6,-s)$. Let $u$ be the survival at $s$ in the normalized residual first marginal, and $I$ the indicator of the upper $u$-quantile in the residual $T$-measure $(1-a_*)\,d\mu_T$. The true mixed upper probability is exactly
$$
 m_s=r+\ell-\ell_w+(1-a_*)\{(1-\lambda)u+\lambda I\}. \tag{9}
$$
The unretained holes in the squared left bands give $u<1$ for every finite $s$.

The [single-crossing argument](sixteen-letter-mixed-central-threshold-reduction.md) gives
$$
 \mathcal D((1-a_*) I)\ge
 \min(0,\mathcal D(1-a_*)).
$$
Indeed, condition the signed integrand in $\mathcal D(1)$ on $T=y$. It is nonpositive until $e$. Above $e$ it is the conditional expectation of $g(x)1_{x>d}-W(g(x))$, which changes sign at most once from negative to positive at $d$ because $W(v)\le v$. Integrating the TP2 minors against its positive and negative parts preserves that crossing direction. Removing a lower segment from a function of this sign pattern either leaves a nonnegative integral or removes only nonpositive mass. This holds in the actual residual measure.

For each fixed choice of thresholds, one sufficient test is
$$
 \mathcal D(r+\ell-\ell_w)>0 . \tag{10}
$$
In fact adding $\mathcal D(1-a_*)$ to (10)'s left side gives (8). When $\mathcal D(1-a_*)<0$, its coefficient in the lower bound from (9) is $(1-\lambda)u+\lambda<1$. For a nonnegative value the contribution to that bound is nonnegative. For $-6\le s<R$, (10) is exactly QM4.3 at $R$.

For $s<-6$ we use (10) only when $e\ge-.4$. The other case will use (9) directly.

### A bound on the conditional quarter score

For every $y\le1/36$ and $-5\le t\le5$,
$$
 E[g(S)\mid T=y]\le20 E g(S). \tag{11}
$$
Here are the details, including the small $S$ end where a bounded likelihood ratio alone would fail. Let $p_y(x)$ be the conditional density of $S$ given $T=y$. The common endpoint $A$ has conditional density proportional to $e^{-a^2-(a-y)^2}$ on $a\ge\max(0,y)$. Hence $A$ is stochastically at most $\max(0,y)+|N(0,1/4)|$, by shifting to its lower endpoint and discarding a decreasing exponential tilt. Convolving with $B$ gives
$$
 p_y(x)\le1.13,\qquad
 p_y(x)\le\frac4{\sqrt\pi}\exp(-2x^2/3+.038x).
$$
For the second estimate use $2xa-a^2\le4xa/3+x^2/9$ and the half-normal exponential moment bounded by twice the full moment. For $y\le0$ there is also the lower bound
$$
 p_y(x)\ge\frac2{\sqrt\pi}e^{-x^2}Q(2x), \tag{12}
$$
by restricting the convolution to $A\le x$.

For $.1\le x\le1$, $p_y(x)/F'(x)\le1.13/(4\cdot.079\cdot.24)<15$. For $x\ge1$ the second exponential estimate gives the same bound. Below .1, $Q(x)\ge .79x$. For $t\le1$, the cost is at most .113 while $Eg\ge1.5\overline\Phi(1)$. For $1\le t\le5$ put $P=\overline\Phi((t-.0638)/.772)$. The unsplit Gaussian gives $g(x)\le\min(1,P/(.79x))$, so this last interval costs at most
$$
 1.44 P(1+\log^+(.079/P)).
$$
The quarter first marginal on $u\ge t$ has density $4(1-B_0-A_+)\phi\ge4(1-3B_0)\phi$ by the original nonnegative row relation. On $1\le t\le2$, use $Eg\ge1.5\overline\Phi(t)$, $.004<P\le\overline\Phi(t)$ and $\log^+(.079/P)<3$. On $2\le t\le5$, use $Eg\ge3.3\overline\Phi(t)$, $10^{-11}<P\le\overline\Phi(1.25t)\le.325\overline\Phi(t)$, and $\log^+(.079/P)<23$. Each small-$x$ cost is below $5Eg$, proving (11).

The only positive $T$ in $\ell$'s support are below $1/36$. Therefore (11), $W(g)\le ag$, and (6) at $R$ give
$$
 \mathcal D(r+\ell-\ell_w)\ \ge\
 aEg\big(.0282\cdot.97\cdot4\cdot10^{-7}
             -20\cdot4\cdot10^{-10}\big)>0\qquad(e\ge-.4).
$$
This includes all retained left portions, regardless of the endpoint of the last partial squared cell.

## QM4.6. Both mixed cutoffs low

Assume $s<-6,\ e<-.4$. Put $p=1-u$ and $b_0=(1-\lambda)p$, and choose $y_0$ by
$$
 E[(1-a_*(T))1_{T\le y_0}]=c_0p.
$$
Then $0<p<2\cdot10^{-8}$, from the common first density $\le4\phi/3$. Also $y_0<-1$, since $1-a_*\ge.848$ and $P(T\le-1)=2\overline\Phi(1)^2$. Write $J_0=1_{T\le y_0}$. Equation (9) becomes
$$
 m_s=1-\ell_w-b_0+b_0r+b_0\ell-\lambda J_0(1-a_*). \tag{13}
$$
Here $\ell_w$ is the removed prefix. In (2), the terms $-\ell_w$ and $b_0r$ have nonnegative conditional covariance by QM4.4 and QM4.3. It remains to pay for $b_0\ell$, whose sign could be adverse.

**Case $e\le y_0$.** Condition on $S=x>0$. Put $q_e=P(T\le e\mid S=x)$. The last term in (13) contributes at least
$$
 \lambda q_e(.848-P(T\le y_0\mid S=x))
 \ \ge\ \lambda q_e(.848-.158)
$$
to the covariance with $1_{T>e}$, since $C>1$ is necessary for $T\le y_0$. The adverse contribution is at most $b_0q_e$, strictly smaller.

**Case $y_0<e<-.4,\ d\le5$.** Now the low step and $T>e$ are disjoint. Write
$$
 B_x=\frac{P(T\le y_0\mid S=x)}{P(T\le y_0)} .
$$
Using $P(T\le y_0)\ge c_0p$, $k(x)\ge P(C<.4)>.42$, the sum of the last two conditional covariances is at least
$$
 p\left(.0007 B_x-E[\ell(T)\mid S=x]\right). \tag{14}
$$
For $x\le1$, (12) gives $B_x\ge e^{-x^2/2}/\sqrt2>.4$, so (7) bounds (14) below by $.0005p B_x$. For $1\le x\le6$, the upper and lower density estimates in (11)–(12) give for $z\le1/36,\ y\le y_0$
$$
 \frac{p_z(x)}{p_y(x)}
 \le\frac{2}{.95}\exp(x^2/3+.038x)<450000 .
$$
Average over the lower event and then the retained band. This gives $E[\ell(T)\mid S=x]\le450000(E\ell)B_x<.0002 B_x$. Thus the same lower bound holds up to six.

For $x>6$ discard the favorable term. The integrated loss after weighting by $g$ is at most $p(E\ell)\sup_{z\le1/36}P(S>6\mid T=z)$. Here $S$ is stochastically at most $1/36+|N(0,1/4)|+|N(0,1/2)|$ with independent normals. Exponential Markov with their half-normal moment bounds gives
$$
 4\exp(-(6-1/36)^2/1.5)<2\cdot10^{-10}.
$$
On $5<x<5.1$, (12) gives $B_x F'(x)>5\cdot10^{-12}$. The [high exterior allocation](sixteen-letter-four-cell-explicit-tail-seams.md) leaves at least .35 of the unsplit positive density there for $U\ge5$, whence $g(x)\ge g_5(x)\ge .35\overline\Phi(2.364)>.003$. This entire interval lies above $d$. The net contribution in (2) is positive because
$$
 .0005\cdot.003\cdot.1\cdot5\cdot10^{-12}
 \ >\ 4\cdot10^{-10}\cdot2\cdot10^{-10}.
$$
No conditional sign at $x>6$ was assumed.

**Case $d\ge5$.** Write $\sigma=1-F(d)$, $h_t=1-g_t$. Conditional on $X>d$, the increasing weight $k(X)$ gives
$$
 W(v)\le a\,(v-b)_+/\sigma .
$$
By (7), (13), and $P(C>1)<.158$, one has $E[m_s(T)\mid S=x]>.9996$ uniformly. If $h_t(x)\le\xi$ for $x>d$, admissibility gives auxiliary mass at least $a M_s(1-\xi)$. The literal mass is at most
$$
 aM_s-\frac{.9996\,a}{\sigma}\,E\min(h_t(S),\sigma).
$$
For completeness these are the exact inequalities needed from the [large second-cut proof](native-quarter-certificate/large-second-cut.md). The lower column uses only the favorable bands to the left of $d$.

| $t$ | Lower bound on $E\min(h_t,\sigma)/\sigma$ | Upper bound $\xi$ |
| --- | ---: | ---: |
| $[-5,-.5]$ | $1.25\cdot10^{-6}$ | $1.02\cdot10^{-6}$ |
| $[-.5,0]$ | .045 | .000021 |
| $[0,3]$ | .45 | .42 |
| $[3,5]$ | .994 | .993 |

In every row, .9996 times the lower bound exceeds $\xi$, and $M_s\le1$. This completes the remaining case and proves the continuum claim.

## Finite scope, control and remaining question

Each joint upper probability is continuous in its thresholds because every individual score has an atomless marginal. On a compact box of finite thresholds the positive gap therefore has a positive minimum, say $\epsilon_0$. The [existing single nested carrier argument](sixteen-letter-quarter-mixed-uniform-four-cut-range.md#uniform-finite-lift-on-one-common-nested-carrier) applies to this same law. Choose a finite mesh with every marginal slab on either side smaller than $\epsilon_0/16$. Take one common rational score table, with the prescribed stamps and percentile ties, accurate to $\epsilon_0/16$ at every corner on both sides. For a point in a mesh cell use the auxiliary upper corner and literal lower corner. At most four limiting marginal slabs and two approximation errors are lost. The resulting gap is at least $5\epsilon_0/8$ on the whole box.

This gives an existence statement within the source approximation scheme. It supplies no effective carrier size here. For the corresponding coordinate intersection on a fixed word of rank $N$, at any prime and integer depth $n$, the raw length difference is $nN\Delta_{\rm fin}$ by counting those very coordinates. There is no assertion about arbitrary finite grids, a uniform positive margin at infinity, or extra operators on those coordinates. If $d\le0$ the quarter second cut is absent. If $d\le e$ it is redundant. Both second cuts remove positive mass when $d>\max(0,e)$, by choosing the three endpoint magnitudes in open intervals. An omitted mixed second cut reverts to (1), where we only use the weak comparison. Empty intersections give equality.

**Dependence on the residual fraction.** The proof above uses the installed value $1/500$. As a separate sensitivity statement for the same conditional formulas, the continuum inequality survives if the common residual fraction varies through $[1/500,1/400]$. Indeed the change in the mixed upper comparison at each $T$-cut is a nonnegative multiple of the covariance of two upper steps in the residual law. This preserves admissibility and hence the three-cut argument. The $t$-exterior proof uses only that order and the unchanged quarter law. In (9) one still has $\lambda<1$, and in (13)–(14) the favorable coefficient can only grow while $b_0\le p$. The last conditional lower bound still exceeds .9996 since
$$
 2.4\cdot10^{-8}+2\cdot10^{-8}+.158/400<.0004.
$$
The common active row cap from the [opposite-pair construction](sixteen-letter-native-right-and-thick-left-retention.md#residual-repair-and-finite-allocation) is at most $.181+.819/400=.1830475<1-\sqrt{2/3}$. No variation of the coupling is used to obtain QM4.1.

**A consequence for increasing functions.** Let $V_{\rm aux}=(U_Q,U_M,S,T)$ and $V_{\rm lit}=(U_Q,U_M,X,Z)$ use precisely the same first registers. For nonnegative nondecreasing Borel functions $f_1,\ldots,f_4$,
$$
 E\prod_{i=1}^4 f_i(V_{{\rm aux},i})
 \ \ge\ E\prod_{i=1}^4 f_i(V_{{\rm lit},i}).
$$
Indeed each upper level set is a ray, empty or full up to null boundaries. Obtain omitted cuts by decreasing the relevant thresholds to $-\infty$, then integrate the four indicators by Tonelli. In particular for every vector $\theta$ with strictly positive entries,
$$
 E\exp(\theta\cdot V_{\rm aux})> E\exp(\theta\cdot V_{\rm lit}).
$$
All four marginals have Gaussian tail bounds, so Hölder gives finiteness. Strictness follows by integrating over any nonempty compact box of levels in $(0,\infty)^4$. The argument also works for nonnegative mixtures of the products.

**A reversed comparison on the same carrier.** For any finite threshold vector $c=(t,s,d,e)$, let $N_c(v)=\sum_{i=1}^4 1_{v_i>c_i}$. All four marginal laws agree, so $E N_c$ is equal on the two sides. Yet the nonnegative coordinatewise increasing function
$$
 H_c(v)=\min(N_c(v),3)=N_c(v)-1_{N_c(v)=4}
$$
has strictly **smaller** auxiliary expectation. Its difference is exactly $-\mathcal D(m_s)$. Thus the original law itself rules out a comparison for all increasing functions.

**Control QM4.C.** Event amplification and one-edge upper order alone do not suffice for the general criterion. Give $S,T$ uniform marginals on $[0,1]$, using four equal intervals in each coordinate. Given the row of $S$, draw the column of $T$ from
$$
 \frac1{100}\begin{pmatrix}
 99&1&0&0\\
 1&98&1&0\\
 0&1&98&1\\
 0&0&1&99
 \end{pmatrix},
$$
uniformly and independently within the specified intervals. Use the independent literal copy and its same reverse percentile. Take $g=(0,1,0,1)$, $m=(0,.90,.55,.55)$ on the four intervals. The joint density is TP2 and both tilts dominate the uniform marginal, by the ordered minors and suffix sums, interpolating linearly within each interval. At $d=e=1/2$ both cuts matter. The unweighted event has probability $199/400$, and its $m$-tilt gains the factor $1.1$. Yet the auxiliary mass is $11/80$, the literal mass is $(199/400)(23/64)$, and the gap is $-1057/25600$. The checker verifies these rational identities. This is a control for the abstract implication, outside the native half-normal model. The [earlier countermodel](sixteen-letter-adjacent-quarter-mixed-joint-cuts.md#exact-nonimplication-on-the-literal-geometry) treats a different implication on the physical panel.

**Boundary of this proof.** On the same word one can retain both $13$ and $14$ in addition to $12$. Write $T_j=A-C_j$ for their two private second scores, with the corresponding literal $Z_j$. Let $m_{s_3,s_4}$ be the *joint* conditional probability of the two installed mixed first cuts given the full private panel. If the two mixed first flags jointly depend on the physical panel only through the private panel and independent stamps, let $L$ be the conditional probability of
$$
 X>d,\quad Z_3>e_3,\quad Z_4>e_4,\quad F(X)<g(S)
$$
given the private panel. The next upper comparison would require
$$
 E\!\left[m_{s_3,s_4}\,g(S)1_{S>d,T_3>e_3,T_4>e_4}\right]
 \ \ge\ E\!\left[m_{s_3,s_4}L\right]
$$
at all six thresholds, with the actual joint stamp. A separate proof must derive that joint weight from the entire matching allocation. The two one-edge probabilities alone do not determine it. Neither this inequality nor closure under further marked contexts follows from QM4.1.
