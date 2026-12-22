# All six thresholds on a quarter and two mixed edges sharing one endpoint

[@artuskg](https://github.com/artuskg) (AI-assisted research). Adapted from [pull request #66](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/66) at [`19e9174e`](https://github.com/artuskg/Absolute-shtukas-reverse-engineering/blob/19e9174e8aa79afa8560d4c3e3ddcbfe30ce27c5/research/intrinsic-comparison/sixteen-letter-quarter-two-mixed-upper-cuts.md).

**F0.7a / F0.7b · QM6.** Proof on the original $++--$ law, conditional on the companion [QM4](sixteen-letter-quarter-mixed-all-upper-cuts.md) and the installed allocation at [152394d2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/152394d2911ddb28f380104fbaa17b2d8875fb02). The cited hypotheses and the interval checks in QM6.3 and QM6.5 were independently reviewed; both numerical certificates were replayed separately. No formal verification is claimed.

## Statement

At site 1 retain quarter edge $12$ and mixed edges $13,14$. Keep the same physical percentile in the quarter, the two installed mixed retained sets, residual increasing fraction $1/500$, active tags, and exclusive selection of one of the three matchings or none. All scores are standardized.

**Theorem QM6.1.** For every six finite real thresholds on the three first scores and the corresponding three second scores, the auxiliary upper intersection has at least the literal probability. Write $R=171/50$ and use $s_3,s_4$ for the two mixed first thresholds. If both $s_i\ge R$, both probabilities vanish. In every other case the comparison is strict. This concerns one signed word and its carried relabelings.

On each compact box, one sufficiently fine common finite carrier gives all the weak comparisons, including across the simultaneous zero region. One may also include a cut on the common scaled magnitude, private on the auxiliary side and physical on the literal side. It is a scalar function of the respective second-score panel. No simultaneous comparison with further marks, prescribed fine flags or other matching systems is asserted.

The proof extends the [adjacent test](sixteen-letter-adjacent-quarter-mixed-joint-cuts.md) using the actual joint first-score stamp. It uses the [opposite-pair allocator](sixteen-letter-common-six-first-scores-positive-native-tail.md#one-law-for-all-six-first-scores), its [sixteen-word extension](sixteen-letter-common-nonquarter-scores-all-sign-words.md), the [installed active submeasures](sixteen-letter-native-right-and-thick-left-retention.md#residual-repair-and-finite-allocation), and the [conditional quarter rank](sixteen-letter-full-native-quarter-conditional-comparison.md). QM4.1 by itself would be insufficient. We need the lower bounds of QM4.2, the retained right comparison of QM4.3, the conditional covariances of QM4.4 and the density estimates of QM4.5–6.

## QM6.2. Exact joint weight and reduction

Let $A,B,C_3,C_4$ be independent with density $c(x)=2e^{-x^2}/\sqrt\pi$ on $x>0$. In the private panel put
$$
 S=A+B,\qquad T_j=A-C_j\quad(j=3,4).
$$
The independent literal copy is $A^\circ,X,Z_j$. In particular $A=(S+T_3-D_{23})/2$, since $D_{23}=B-C_3$ in this panel. Use $F,g$ from QM4 at quarter threshold $t$. The actual first quarter test is $F(X)<g(S)$.

Write $m_s(y)$ for the installed mixed first survival given $T=y$ and $u_s$ for the survival at $s$ of the common inactive first law. It is the normalized first marginal outside the two retained sets. In particular $u_s=0$ for $s\ge R$, and $0<u_s<1$ otherwise. This uses the positive central first density and the unretained left cells. To simplify subscripts put $m_j=m_{s_j}(T_j)$, $u_j=u_{s_j}$.

**Joint conditional probability.** Given the entire private second panel, the two mixed upper indicators have joint expectation
$$
 \begin{aligned}
 m_{34}&=u_4m_3+u_3m_4-u_3u_4\\
 &=\tfrac12\{u_4 w_{s_3}(T_3)+u_3 w_{s_4}(T_4)\},\qquad w_s=2m_s-u_s.
 \end{aligned} \tag{15}
$$
Indeed the edges belong to different opposite pairs. In each matching choice at least one of the two edges is filled independently from its inactive law, including when neither pair is selected. Center the two upper indicators by $u_3,u_4$. Their conditional product then has expectation zero for each matching choice. Averaging and using the specified one-edge marginals proves (15). In this argument inactivity is the actual tag. A draw from the active part can fall in the residual set through its increasing coupling. The common-record disintegration across sign words preserves the full joint law on the fixed word. Its records are independent of the literal fine panel, as required by the conditional rank.

For one term in (15) write $T=A-C$ for its mixed second score. Impose the four private conditions
$$
 D=\{S>d,\ A>z,\ T>e\},\quad a=P(D),\quad
 W(v)=P(D^\circ,F(X)<v),
$$
where $D^\circ$ uses the literal copy and $z\ge0$. Here and below $t$ is imposed through $g$. Define the linear difference
$$
 \Delta(w)=E[w(T)\{g(S)1_D-W(g(S))\}]. \tag{16}
$$
For example, in the term with $w_{s_3}$ the extra private test $T_4>e_4$ is $A>e_4+C_4$, and the analogous literal test uses the independent literal $C_4^\circ$. In (16) one can integrate both terms over the same distribution of $z=\max(0,e_4+C_4)$, by linearity and independence of the unused magnitude. Include the optional common-endpoint cutoff in this maximum. This step does not identify the two magnitudes on the original joint carrier. It computes their two expectations. The same argument applies to the second term.

Thus it suffices to prove $\Delta(w_s)>0$ for all finite $s,d,z,e,t$. Equation (15) then gives the stated strictness and the exact zero case.

### Order facts on this panel

We recall the needed forms explicitly. All conditional distributions below are understood on their supports.

* By the translated log-concave kernels, $A$ is stochastically increasing given $S$ and given $T$. Conditional on $S=x$, the pair $A,T$ is TP2 by multiplying the $T$-kernel by the conditional density of $A$. Consequently $E[1_{A>z,T>e}\mid S=x,T]$ is increasing in $T$. Also
  $$
   k(x)=P(A>z,T>e\mid S=x)
   =P(A>\max(z,e+C)\mid S=x)
  $$
  is increasing in $x$. Thus $W(v)\le av$, strictly on $0<v<1$ because the conditional cut probability including $S>d$ is nonconstant.
* Use the QM4 definition of an admissible weight, so the $w(T)$-weighted marginal lies stochastically above the original one. Both $P_w(D)\ge a$ and $S_w\ge_{\rm st} S$ follow by conditioning on $T$. Under this tilt, $P_w(D\mid S=x)$ remains increasing. Indeed the $A$-law given $S$ is reweighted by $E[w(T)\mid A]$, preserving its TP2 order. The tilted $T$-law given $A$ likewise has this order. Hence the two-minorant argument of QM4, equations (3)–(4), applies unchanged. If $t\le-5$ or $t\ge5$, the [exterior argument](sixteen-letter-adjacent-quarter-mixed-joint-cuts.md#full-four-cut-comparison-on-the-quarter-first-score-exteriors) applies too. It uses only these orders and the unchanged quarter profile. The strict literal inequality gives $\Delta(w)>0$ on those exteriors.
* For $-5\le t\le5$ set $K(x)=1_{x>d}k(x)$, taking the increasing right-continuous version. For $h\ge0$ put
  $$
   L_h(w)=E[w(T)\{g(S)1_{S>h}-(g(S)-F(h))_+\}].
  $$
  The [weighted three-cut argument](sixteen-letter-quarter-mixed-weighted-three-cuts.md) gives $L_h(w)\ge0$ by stochastic order, exactly as in QM4 (1). Its layer integral yields the identity
  $$
   \begin{aligned}
   \Delta(w)&=\int_{[0,\infty)} L_h(w)\,dK(h)\\
   &\quad+\int_{x>d}g(x)
   \operatorname{Cov}\!\left(w(T),1_{A>z,T>e}\mid S=x\right)dF(x).
   \end{aligned} \tag{17}
  $$
  Include a possible initial step at zero. Open and closed endpoints agree after integration against the continuous score. The first integral uses the genuine literal rank. In particular $\int(1-F(h))\,dK(h)=a$.
* The weight $w_s=2m_s-u_s$ is admissible. The one-edge order is preserved by subtraction of a constant from twice the survival. Positivity follows from $m_s\ge .848(1-\lambda)u_s$ for $s<R$, where $\lambda=1/500$, and from positive marginal mass above every finite $s$ otherwise. We henceforth work inside $-5\le t\le5$.

## QM6.3. Right retained survival with a cut on the shared magnitude

Let $s\ge R$, $m=m_s,\ M=E m(T)$, and $b_\infty=m_\infty(s)>1.195M$ from [the retained-right estimates](sixteen-letter-mixed-retained-right-estimates.md). Here $w_s=2m$. If $e\ge-.4$, the amplification in QM4.3 applies to $1_{T>e}P(A>z,S>d\mid T)$. Thus $P_m(D)\ge1.06a$ and the two minorants prove strict positivity.

For $e<-.4$, first condition on $A$. The values of $m$ above the $T$-cut dominate the values below it, by QM4.3. Therefore the auxiliary term is bounded below by the result of replacing $m(T)1_{T>e}$, conditionally on $A$, by
$$
 r_m(A) P(T>e\mid A),\qquad r_m(a')=E[m(T)\mid A=a'] .
$$
The literal term uses $r_m(A)$ exactly. Integrating the extra $C$ in $P(T>e\mid A)$ reduces the comparison to the sharp events
$$
 D_h=\{S>d,A>h\},\qquad h=\max(z,e+C).
$$
Use $W_h$ for the corresponding literal function. We need the nonnegative sign for each $h$, with strict improvement for a positive set of $h$.

### Large $d$ or $h$

For any bounded increasing $G(T)\ge0$, write $\beta=1.195$. On $T\le0$ use the increasing order of $m$ to compare the product of $m-\beta M$ and $G$ with the product of their conditional means. On $T>0$ use $m-\beta M\ge0$ and $G\ge E[G\mid T\le0]$. Summing gives
$$
 E[mG]\ge\beta M E G-(\beta-1)M E[G\mid T\le0].
$$
Take $G=P(D_h\mid T)$. Then
$$
 \frac{P_m(D_h)}{P(D_h)}
 \ge 1+.195(1-2P(T\le0\mid D_h)). \tag{18}
$$
For $d\ge.64$ the conditional probability on the right is at most $P(T\le0\mid S>.64)<.42$. Conditioning first on $S>d$, restricting $A$ from below can only decrease the mean of $P(C\ge A\mid A)$. The remaining order is TP2 in $S,T$. For $h\ge.64$ we may instead drop the increasing weight $P(B>d-A\mid A)$ and bound by $P(T\le0\mid A>.64)=P(A>.64)/2<.19$.

For clarity let $C_*(x)=P(A>x)$. The first numerical fraction is
$$
 \frac{\int_0^{.64}c(v)C_*(v)C_*(.64-v)\,dv+C_*(.64)^2/2}
      {1-F(.64)}.
$$
Upper rectangles of width $10^{-4}$ with separate endpoints for the three factors give at most .418922. Thus (18) exceeds $1/.97$ in either range. The two-minorant proof gives strict positivity for $D_h$, since $P_m(D_h\mid S)$ is increasing by the same order facts.

### A bound at a single endpoint

We claim
$$
 r_m(.64)<b_\infty . \tag{19}
$$
This checks a possible excess on positive mixed columns. The assumption that $m$ increases on that whole half-line is unnecessary.

The density of $T$ at $y$ is $f(y)=4\phi(y)\overline\Phi(|y|)$, and conditional on $A=.64$ it is $f_0(y)=c(.64-y)1_{y<.64}$, with the density extended by zero. On $y\le0$,
$$
 f_0(y)/f(y)\le f_0(0)/f(0)=\sqrt2 e^{-.64^2}<.94.
$$
Indeed the log derivative of this ratio in $v=-y$ is $-1.28-v+\phi(v)/\overline\Phi(v)<0$. Subtract the floor $b_\infty 1_{y>0}$ from $m(y)$, leaving a nonnegative function of total mean $M-b_\infty/2<.3365 b_\infty$. It follows that
$$
 r_m(.64)\le (.635+.94\cdot.3365)b_\infty+
 \int_0^{.64} H(y)(m(y)-b_\infty)\,dy,\quad H=(f_0-.94f)_+ .
$$

Use the positive-column notation of QM4.2 and the [right-tail formula](sixteen-letter-mixed-retained-right-estimates.md). The central part of the floor is $b_c=c_\infty\int_s^5G$ for $s<5$, zero otherwise, with $c_\infty\ge .999996$. The central excess in the last integral is bounded above by $b_c$ times
$$
 \int_0^{.64} H(y)
       \left(\frac{r(y)}{.999996\,q(y)}-1\right)_+dy
 \ <\ .03 . \tag{20}
$$
Here $r(y)$ is the template multiplier of QM4.2, distinct from $r_m(y)$. On $[0,.04]$ the derivative bounds $|f'_0|\le1.28\cdot1.13$, $|f'|\le1.6\cdot.42$ give $H(y)\le2.1y$. Up to .001 use this and $r/q\le4.51$. On the remaining 810 whole cells use the upper multiplier of QM4.2 and the right endpoints for $f_0,f,q$. The resulting upper bound rounded up is .026784. The calculation uses no sampled roots.

The high part of the floor is the integral of $b(u)=4K_*(u)\phi(u)/Z(u)$ for $u\ge\max(5,s)$ in the [original high allocation](sixteen-letter-four-cell-explicit-tail-seams.md#the-upper-allocation-and-the-combined-columns), where $K_*(u)\ge1.516B_0(u)$ and $Z(u)\le1$. The excess over it is confined to $0\le y<u^{-2}$. There its density is bounded by $N_y(u)/q(y)$. By the Mills bound at $\kappa u$,
$$
 \frac{N_y(u)}{q(y)b(u)}
 \le \frac{\sqrt{2\pi}\,e^{1.08/5}}
              {4\cdot1.516\cdot.770\cdot.96}
       \left(.829+\frac1{25\cdot.823}\right)u
 <.62u .
$$
Consequently the high excess integrated against $H$ costs at most $2.1\cdot.62/(2u^3)<.006$ times the high density at every such $u$. The two contributions together cost at most $.03 b_\infty$, proving (19).

### Small $d$ and $h$

For any constant $c_0\le b_\infty$, $m-c_0$ has at most one sign change from negative to positive. The negative-half-line monotonicity and positive floor give this directly. It follows by the ordered minors of $T\mid A$ that $r_m-c_0$ has the same sign pattern. In particular $r_m\wedge b_\infty$ is increasing. By (19), values up to .64 are therefore ordered with *all* later values.

Suppose now $d,h\le.64$. The signed kernel after conditioning on the shared endpoint is
$$
 J(v)=1_{v>h}E_B[g(v+B)1_{v+B>d}]-E_B[W_h(g(v+B))].
$$
This is nonpositive up to $h$. Above $h$, the function $g(x)1_{x>d}-W_h(g(x))$ changes sign at most once from negative to positive at $d$. Convolution with the translated half-normal kernel preserves this sign pattern by TP2. In fact $J(v)\ge0$ for $v>\max(h,d)$. Its unweighted integral is nonnegative by (17) with the mixed cut omitted and unit weight. If $J$ has a negative part, choose a crossing point $v_0\le.64$. Multiplication by $r_m$ therefore gives
$$
 E[r_m(A)J(A)]\ge r_m(v_0) E[J(A)]\ge0 .
$$
The same conclusion is immediate without a negative part. This finishes the sharp-event proof. In the preceding integral over $h=\max(z,e+C)$, the set $h\ge.64$ always has positive probability. Hence $\Delta(m)>0$ for every finite $e$.

## QM6.4. Middle mixed thresholds

Put $r=m_R,\ \ell=\ell_6$, with $\ell_w$ the installed left-prefix probability given $T$, as in QM4.4–5. Let $L=1-r-\ell$. We have $L\ge.848$ and by QM6.3, $\Delta(r)>0$. Also for every $0\le h\le2.01$ and every $w\ge6$,
$$
 \Delta(1-h\ell_w)\ge0 . \tag{21}
$$
The weight is positive since $\ell_w\le.152$. Its marginal upper order follows from the [left-prefix comparison](sixteen-letter-native-right-and-thick-left-retention.md#every-left-prefix-has-the-correct-comparison-sign). Conditional on $S=x$, its covariance with each upper $T$-cut is nonnegative by QM4.4. The probability of the simultaneous cut given $S,T$ is increasing in $T$, so (17) proves (21).

For $-6\le s<R$, let $u=u_s$, $I$ be the upper $u$-quantile indicator of $T$ under the measure with density $L(T)$ relative to its original law. Then
$$
 w_s=2r-u+2(1-\lambda)u L+2\lambda L I.
$$
The [single-crossing argument](sixteen-letter-mixed-central-threshold-reduction.md) extends with the extra shared-endpoint cut to give
$$
 \Delta(L I)\ge\min(0,\Delta(L)).
$$
Indeed the signed integrand conditional on $T$ is nonpositive up to $e$. Above it, first condition on $A$. This gives the kernel $J$ from the preceding section with $h=z$ and $W$ from (16) in place of $W_h$. Its sign pattern still holds for arbitrary $d,z$ by $W(v)\le v$. Next apply TP2 of $A\mid T$. Removing a lower segment from a function of that sign pattern either leaves a nonnegative integral or removes only nonpositive mass.

If $\Delta(L)\ge0$, linearity gives
$$
 \Delta(w_s)\ge
 2[1-(1-\lambda)u]\Delta(r)
 +u(1-2\lambda)\Delta\!\left(1-\frac{2(1-\lambda)}{1-2\lambda}\ell\right)>0 .
$$
The coefficient of $\ell$ in the parentheses is below 2.01. Otherwise put $v=(1-\lambda)u+\lambda<1$. Then
$$
 \Delta(w_s)\ge
 2(1-v)\Delta(r)+(2v-u)\Delta\!\left(1-\frac{2v}{2v-u}\ell\right)>0 ,
$$
since $v\ge u$ and $2v/(2v-u)\le2$. Both estimates use (21).

## QM6.5. Very low mixed thresholds

Suppose $s<-6$. Use $p=1-u_s$, $b_0=(1-\lambda)p$, $c_0=E L$, $J_0=1_{T\le y_0}$ with $E[L J_0]=c_0p$. As in QM4.6, $0<p<2\cdot10^{-8}$, $c_0>.9995$, $y_0<-1$. The true residual formula gives
$$
 \begin{aligned}
 w_s&=w_*+2b_0r,\\
 w_*&=1+p-2b_0-2\ell_{-s}+2f_*,\\
 f_*&=b_0\ell-\lambda L J_0 .
 \end{aligned} \tag{22}
$$
In particular $.69<w_*\le1+p$. The function $f_*$ is at most $2\cdot10^{-8}-.848\lambda$ on $T\le y_0$, nonnegative above, and has mean between $-\lambda p$ and zero. Here $E\ell<4\cdot10^{-10}$. Thus $f_*$ minus its mean changes sign from negative to positive, giving nonnegative covariance with every upper cut. The prefix sign gives the same for $-\ell_{-s}$, so $w_*$ is admissible.

### Covariance through $S=6$

In every column $S=x$,
$$
 E[f_*\mid S=x]\ge-.158\lambda,\qquad E[w_*\mid S=x]>.9992,
$$
since $T\le y_0$ requires $C>1$, and $E[\ell_w\mid S=x]\le2.4\cdot10^{-8}$ by QM4.4. We claim that $E[f_*\mid S=x]\le0$ for $0<x\le6$.

Indeed put $B_x=P(T\le y_0\mid S=x)/P(T\le y_0)$. The density bounds (11)–(12) and the argument for (14) of QM4 imply
$$
 E[\ell\mid S=x]\le .0002 B_x\qquad (x\le6).
$$
For $x\le1$ use $B_x>.4$ and the uniform conditional bound above. For $1\le x\le6$ compare the densities of $S=x$ given $T=y\le1/36$ and given $T=y'\le y_0$. Their ratio is at most 450000, and the support and mean of $\ell$ give the estimate. Since $P(T\le y_0)\ge c_0p$, the favorable term is at least $\lambda\cdot.848 c_0p B_x>.0002p B_x$.

For $x\le6$ the conditional mean of $f_*$ is therefore between the two separated value ranges across $y_0$. This gives nonnegative covariance with each increasing function of $T$ under that conditional law. The term $-\ell_{-s}$ has the same covariance sign. Projecting the simultaneous cut onto $T$ as in (21) proves nonnegativity of the second integrand in (17) up to six.

For every $x>6$, the term $-\lambda L J_0$ alone still has the favorable covariance sign. Its values below $y_0$ are at most $-.848\lambda$ and its conditional mean is at least $-.158\lambda$. Only $2b_0\ell$ can cost anything. The adverse covariance in a column has absolute cost at most
$$
 2b_0\min\{.152 k(x),\ .152(1-k(x)),\ 2.4\cdot10^{-8}\}. \tag{23}
$$
For the first and last bounds discard the joint positive term. For the middle one take the complementary indicator and use $\ell\le.152$.

### Paying for the remote columns

Write $\sigma(h)=1-F(h)$. For every $h\ge5$, the four bands in QM4.6 show
$$
 L_h(w_*)\ge 2\cdot10^{-7}\sigma(h). \tag{24}
$$
In detail, let $H_t=1-g$, with $H_t(x)\le\xi$ above $h$. The weighted upper mass is at least $E[w_*]\sigma(h)(1-\xi)$. The literal term is at most $E[w_*]\sigma(h)-.9992 E\min(H_t,\sigma(h))$. For each lower band coefficient $b$ of that table, $.9992b-(1+2\cdot10^{-8})\xi>2\cdot10^{-7}$.

If any of $d,z,e$ is at least 5, then the first integral in (17) is at least $2\cdot10^{-7}a$, since $S>A>T$. The first bound of (23) costs at most $2b_0\cdot.152a$, strictly smaller. Otherwise the layer integral over $[5,6]$ gives at least
$$
 2\cdot10^{-7}\sigma(6)\,[k(6)-k(5)]. \tag{25}
$$
To estimate this gain, write $F_x(v)=P(A\le v\mid S=x)$. This is the CDF of $N(x/2,1/4)$ restricted to $(0,x)$. Set $V=\max(z,e+C)$, using a fresh copy of the single magnitude for evaluating the conditional probability. Then
$$
 k(6)-k(5)=E[F_5(V)-F_6(V)].
$$
The density ratio of $A\mid S=5$ to $A\mid S=6$ is decreasing, so the CDF ratio is decreasing wherever defined.

* If $z\ge3.5$ or $e\ge3$, then on $C\le.5$, of probability above .5, $3\le V\le5.5$. On this interval $F_6(V)\ge.5$, while $F_5(V)/F_6(V)\ge F_5(5.5)/F_6(5.5)>1+2\cdot10^{-7}$. Hence $k(6)-k(5)>5\cdot10^{-8}$. The last bound of (23) integrated above six costs at most $2b_0\cdot2.4\cdot10^{-8}\sigma(6)$, less than (25).
* Otherwise $z<3.5,\ e<3$. For $V\le3.5$ use $F_5(V)\ge1.15F_6(V)$, by the ratio at 3.5. The contribution of $V\le3.5$ to $E F_6(V)$ is more than .35 of the total. Indeed $P(V>3.5)\le .48 P(V\ge3)$, by the increasing half-normal hazard and $P(C>.5)<.48$ when $z<3$. If $3\le z<3.5$ the same bound follows immediately from $P(V\ge3)=1$. Thus the part from $3\le V\le3.5$ alone is at least $.5\cdot.52 P(V\ge3)$, while the omitted part is at most $.48 P(V\ge3)$. Consequently $k(6)-k(5)>.05(1-k(6))$. The middle bound of (23) integrated above six costs at most $2b_0\cdot.152\,\sigma(6)(1-k(6))$, again less than (25).

This proves $\Delta(w_*)>0$. Together with (22) and QM6.3 it covers $s<-6$, completing the proof.

## QM6.6. One finite carrier even across the zero boundary

Fix a compact box of finite thresholds, including the optional common-endpoint cut if used. On one sufficiently fine common nested finite realization all these comparisons are nonnegative. There is a stronger statement that remains useful when both mixed thresholds approach $R$.

Use $\Delta_j$ for (16) with the weight $w_{s_j}$, now averaged over the unused magnitude as in QM6.2, so both mixed second cuts are imposed. The proof gives $\Delta_j>0$ **even at and above** $s_j=R$. This function is continuous in the thresholds. Indeed
$$
 \Delta_j=2\Delta_{\mathrm{one},j}-u_j\Delta_{\mathrm{none}},
$$
where both quantities on the right compare the same quarter and all the specified second cuts. The first uses exactly mixed first flag $j$, the other omits both mixed first flags. Each is a difference of ordinary joint upper probabilities with atomless marginals. The inactive first marginal is also atomless. Consequently there is $\epsilon>0$ with both $\Delta_j\ge\epsilon$ throughout the box.

We give the convergence detail since preserving two separate one-edge limits alone would not justify multiplying conditional rows. Use the single joint table of the [stamped construction](sixteen-letter-common-nonquarter-scores-all-sign-words.md), the [finite conditional quarter lookup](sixteen-letter-full-native-quarter-conditional-comparison.md#exact-finite-realization-and-limits) and the [tagged residual allocation](sixteen-letter-native-right-and-thick-left-retention.md#residual-repair-and-finite-allocation). Keep the boundary $R$ on the first grid, with inactive representatives at most $R$. Use the same independent literal and private grids on each word. Couple their rounded endpoint magnitudes to the continuum ones by monotone quantiles. Thus each second score converges in probability, jointly for both panels. The following statements concern any fixed finite list of thresholds.

1. On a mixed edge, before rationalization the retained row probabilities at a given cut are conditional averages of the original tagged rows given the rounded second score $T_n$. Errors from rounding a first-score threshold have $L^1$ norm bounded by the original mass of the intervening slab, tending to zero. For each bounded Borel function $b$,
   $$
    E[b(T)\mid T_n]-b(T)\longrightarrow0\quad\text{in }L^1.
   $$
   Indeed approximate $b$ in $L^1$ by a bounded continuous function $f$ and use $f(T_n)$ as a common approximation, with conditional Jensen and $T_n\to T$ in probability. No nesting of the sigma-fields is needed. Use rational tagged tables within vanishing total variation on each grid in the source polytope with the same exact second masses. The corresponding averaged conditional errors tend to zero. In particular the conditional active masses before the increasing residual part converge in $L^1$, as do the retained upper probabilities and the scalar inactive survivals $u_{j,n}\to u_j$.
2. The residual second measures therefore converge weakly to $L(T)\,d\mu_T$. This law has no atoms and positive mass on every open interval since $L\ge .848$. Its normalized CDF is continuous and strictly increasing. At an interior inactive survival the finite quantile steps thus converge away from the single limiting cut, including any fractional split of a boundary atom. Equivalently compare the two endpoints of each residual percentile interval with the converging target percentile. At survival zero or one use the vanishing mass of the smaller side and the uniform lower residual row bound. This proves $m_{s_j,n}(T_{j,n})\to m_{s_j}(T_j)$ in $L^1$ using the actual finite quantile overlaps.
3. For the quarter take consecutive coarse groups of the finite second atoms whose largest percentile width tends to zero. This is possible because the limiting law is atomless. On each group take the continuous profile $g_t(F^{-1}(\cdot))$ averaged over that percentile interval, before the vanishing product mixing and rational adjustment of the source lookup. A uniform percentile tie on $S_n$ converges in probability to $F(S)$, by uniform CDF convergence to the continuous limit. The same continuous-approximation argument on the percentile interval, with vanishing group width, gives $g_{t,n}(S_n)\to g_t(S)$ in $L^1$. Coarsening first-score cuts and sufficiently close rational adjustments again have vanishing averaged error. The literal percentile tie tends to $F(X)$, independent of the private row. The limiting equality $F(X)=g_t(S)$ has probability zero. Hence the actual reversed-rank indicators converge in probability.

The finite identity (15) holds for the tagged allocation by the same conditional centering, including rational splits. The preceding limits imply convergence at every fixed corner for the probabilities defining $\Delta_{\mathrm{one},j}$ and $\Delta_{\mathrm{none}}$, by conditioning on the private rows and keeping the literal rank tie. Use one common finite product mesh and refine all tables jointly. Monotonicity of each probability between corners and the union bound on the limiting marginal slabs, as in QM4, give uniform convergence on the box. For the inactive survival use the same one-dimensional argument. This step applies to the individual probabilities before subtracting. It does not assume monotonicity of $\Delta_j$.

Choose a common stage with $\Delta_{j,n}\ge\epsilon/2$ for both $j$. The exact finite joint gap obeys
$$
 \Delta_{34,n}
  =\tfrac12(u_{4,n}\Delta_{3,n}+u_{3,n}\Delta_{4,n})
  \ge \tfrac{\epsilon}{4}(u_{3,n}+u_{4,n}).
$$
This proves the sign including the simultaneous zero region, where the two inactive survivals vanish. It also gives a positive uniform gap on compact boxes avoiding that region, after sufficient refinement. Close to $R$ a finite grid can have extra zero cells. No single finite stage uniform over all unbounded thresholds is inferred. Clearing the common denominators, the direct-coordinate intersection length difference at depth $n'$ on the word of rank $N$ is $n'N\Delta_{34,n}$. There is no effective size assertion.

## Consequences, controls and boundaries

Omitted upper tests follow by monotone limits. In particular, besides the original separate quarter–mixed pairs, this gives the upper comparison for the two mixed edges sharing that positive endpoint with both first scores present and unequal second thresholds, in the same retained model. It keeps the joint first stamp. Products of six nonnegative increasing one-variable functions compare by integrating their upper levels. The same holds if multiplied by a nonnegative increasing function of the common endpoint. As in QM4, the sum of the six threshold indicators capped at five reverses the inequality wherever the upper comparison is strict, because the six one-coordinate marginals agree.

**Two controls.** First, taking both mixed thresholds in the retained right region makes both joint masses exactly zero. Replacing the two conditional mixed first indicators by independent draws would generally give a positive joint probability, since both one-edge probabilities are positive on $T_3,T_4>0$. Second, the inactive independent fills matter even for the algebra of (15). If there are no active hits and both inactive indicators are one common fair Bernoulli variable, both have the specified marginal $1/2$, yet their joint probability is $1/2$ while (15) would predict $1/4$. This second example is a control outside the installed allocation.

This word and retained law differ in scope from the [positive-root all-mixed star on three-negative words](sixteen-letter-full-native-positive-root-mixed-star.md) and the [two-negative dependence constraint for full native edge laws](sixteen-letter-two-negative-tail-dependence.md). Only one of the two mixed rows can be active in (15). The argument requires different matchings. Edges $13,24$ belong to the same matching.

**Next question.** On this same word take $12,13,24$ with the exact opposite-pair product. The weight on the private panel is then $m_{s_3}(A-C_3)m_{s_4}(B-C_4)$. For
$$
 D'=\{A+B>d,\ A-C_3>e_3,\ B-C_4>e_4\},
 \qquad W'(v)=P((D')^\circ,F(X)<v),
$$
establish or refute
$$
 E[m_{s_3}(A-C_3)m_{s_4}(B-C_4)
       \{g(S)1_{D'}-W'(g(S))\}]\ge0
$$
for all six real thresholds. Given $S$, the two endpoints now move in opposite directions. Neither the reduction (15) nor the increasing shared-endpoint kernel from (17) is supplied for that problem.

## Reproducibility

Run `python3 -B sixteen-letter-quarter-two-mixed-upper-cuts.py` from this directory, with the unchanged QM4 checker alongside. The [supplement](https://github.com/artuskg/Absolute-shtukas-reverse-engineering/blob/19e9174e8aa79afa8560d4c3e3ddcbfe30ce27c5/research/intrinsic-comparison/sixteen-letter-quarter-two-mixed-upper-cuts.py) verifies that input's digest before importing it. It uses only integer arithmetic and exact fractions, together with the outward normal grid and the profile enclosure of QM4.2. Run the QM4 checker itself as well for the minorant bound. With CPython 3.12.16 the supplementary output was

```text
conditional negative probability upper, rounded up x 1e6 418922
central excess cells 810 upper, rounded up x 1e6 26784
conditional cut and residual bounds passed
```

The two numerical bounds are rounded upward in millionths. The final check includes (23)–(25) and the scalar comparisons involving the two truncated endpoint laws. The scripts check these inequalities and the stated intervals. The order, disintegration and limiting arguments require mathematical review.
