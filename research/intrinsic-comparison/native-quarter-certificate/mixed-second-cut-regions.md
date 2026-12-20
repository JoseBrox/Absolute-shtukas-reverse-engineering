# Actual adjacent Q/M comparisons involving the mixed second score

Keep the actual two-positive word (++--), literal X=(x1+x2)/√2, Z=(x1−a3)/√2, and independent private (S,T) of exactly the same joint law μ. No added random variable, new sign stamp, changed marginal, or first-score relabeling is needed. The quarter first upper mark at t uses the exact accepted conditional reverse rank F_Q(X)<g_t(S); the actual mixed first upper mark at s has conditional probability m_s(T) given the entire baseline panel, including the original matching allocation. Abbreviate g=g_t,m=m_s. Source CDFs: F_Q(x)=(2Φ(x)−1)^2 on x>0 and P(Z≤−v)=2T_Gauss(v)^2, v≥0, with symmetry for positive v. The genuine physical inequality Z<X holds almost surely, and each signed magnitude is independent before forming the literal or private panel.

## 1. The dual cut and exact kernel

With only the mixed second upper cutoff e, the exact difference (auxiliary minus literal) is
  ∫ [g(x)r_e(x)−r(x)A_e(g(x))] dF_Q(x),
where r(x)=E[m(T)|S=x], r_e(x)=E[m(T)1_{T>e}|S=x] and
  A_e(v)=∫_0^v P(Z>e|X=F_Q^{-1}(u)) du.
With both second upper cuts d,e, replace the first term by 1_{x>d}g(x)r_e(x), and A_e(v) by
  W_{d,e}(v)=∫_{F_Q(d)}^v P(Z>e|X=F_Q^{-1}(u))du
with the integral declared zero when v≤F_Q(d); F_Q(d)=0 for d≤0. For the dual cut only, write d=−∞. The formula follows by conditioning on the private panel and on its mixed first register, since the rank input is the actual literal independent panel. Pointwise increasing conditional upper probabilities follow from the previously proved half-normal rotation or TP2. In particular removing a literal mixed lower cut instead gives the exact complementary kernel v−A_e(v). The three-cut theorem with only D_Q does not itself permit replacing r_e by r(x)P(Z>e|X=x): that would assume conditional independence or an appropriate conditional covariance, not the available marginal mixed upper inequality.

## 2. Analytic four-cut large-high range, arbitrary mixed first threshold

**For all t,s,d,e if L=max(d,e)≥38. For t≥−.5, it suffices that L≥9.** These conclusions include the dual-only mixed second test in the corresponding e ranges. The native t≤−5 or t≥5 exterior four-cut result is already available without size restrictions, so it suffices above to take −5≤t≤5. For each of the two L regimes choose δ,η,γ,p_* as described below, satisfying
  h_t(x)=1−g_t(x)≥1−F_Q(L) for x≤L+δ,    h_t(x)≤η for x>L,
  P(S≤L+δ | T=L)≥γ,    P(A)≤p_*,    1−η>1−γ+γp_*,
where A={X>d,Z>e}. Because A implies X>L, the first bound makes W_{d,e}(g_t(x)) zero for x≤L+δ. Since it is at most p=P_μ(A) otherwise, the literal joint count, divided by \bar m=E_μm, is at most p μ_m(S>L+δ), where dμ_m=m(T)dμ/\bar m. If \bar m=0 there is nothing to show. The one-first mixed comparison against this upper rectangle gives q=μ_m(A)≥p. On the auxiliary side the mass is at least (1−η)q times \bar m. On A^c with S>L+δ, necessarily T≤e≤L; the conditional distribution S|T=z is unchanged by the m tilt and stochastically increasing in z. Thus μ_m(S>L+δ)≤q+(1−γ)(1−q). Since q≥p,
  p[q+(1−γ)(1−q)] ≤ q[1−γ+γp] < (1−η)q
unless q=0, which is trivial. It is not assumed that the mixed first mark is independent of the private literal target cut.

For L≥38 take δ=1/16, η=.01, γ=.03, p_*=.1. The accepted h_-5 decreasing bound and exact low patch give h_t(x)≥h_-5(L+δ)≥T_Gauss((5+.637(L+δ))/.7708) for every x≤L+δ. That standardized argument is at most L−.05. Ordinary Mills give T_Gauss(L−.05)/T_Gauss(L)>4: the Mills rational factor exceeds one and the exponential exponent is at least .05·38−.05²/2. Hence h_t(x)>1−F_Q(L). On x>L, the native Gaussian cap with t≤5 sees standardized negative-tail magnitude >4, and q_Q(x)>.999, giving h_t<.01. The same normal tails give p<.1. At T=L write S=L+(N−L)/2+x2/√2, where N is standard normal conditioned to exceed L and the independent x2 is standard half-normal. The event N−L≤δ and x2≤δ/√2 gives S≤L+δ. Its first probability is at least 1−exp(−Lδ−δ²/2)>.9, by integrating the normal hazard ≥the argument. Its second probability is >1/30 by elementary density bounds, so their product exceeds .03.

For L≥9 and t≥−.5 use δ=3/8, η=.18, γ=.19, p_*=.01. On x≤2.2, h_t(x)≥h_-5(2.2)>4T_Gauss(9) by the same exact low patch and two-sided Mills (its standardized argument is <8.32). On [2.2,3], use the accepted h_-.5>.0000105, also greater than 4T_Gauss(9). For 3≤x≤L+δ the earlier proved native clip retains at least .25 of native on u∈[-.55,-.5], as checked in the weighted D_Q exterior proof. Dividing its normal interval floor by 4φ(L)/L gives at least
  .0125 L / 3.088 × exp((L²−((.55+.638(L+δ))/.770)²)/2)>1.
The exponent alone increases for L≥9, and exceeds 4 at 9. Thus the same left h bound holds. For x>L the Gaussian cap is at most T_Gauss((.636·9−5)/.772)/.999<.18 (integrated Taylor at .93). Also p≤4T_Gauss(9)<.01. The same event N−L≤δ and x2≤δ/√2 now has first probability >.96 and second probability >.20 by elementary density bounds, so joint probability >.19. The final strict arithmetic .82>.81+.19·.01 concludes.

## 3. An actual central dual-cut region and genuine four-cut subregion

**For t≤−.5, s≥5, e≤1/50, the dual three-cut holds. The four-cut holds in the same range whenever b=F_Q(d)≤.001, e.g. d≤.0395.** This includes genuinely positive mixed second cutoffs and quarter first-score cuts strictly inside (−5,5). There is also a separate four-cut subdomain for any t,d, s≥5 and e≤−1/s².

Use lower mixed second counts, keeping all other events. For given v, conditional on X>d, the probability of Z≤e decreases in X by TP2, so the lower-literal count satisfies
  P(X>d,Z≤e,F_Q(X)<v) ≥ P(X>d,Z≤e) (v−b)_+/(1−b).
The actual native g_t≥.35 everywhere at t≤−.5, by the already verified structural low first-score strip (on x≤.35 the native h ≤10^−5, and otherwise h ≤.65 by the Gaussian cap). Writing p^-=P(Z≤e), averaging the displayed bound over the unchanged mixed first event gives a removed literal mass at least
  \bar m (p^−−b)(.35−b)/(1−b) ≥ \bar m (.35p^−−b)
whenever p^-≥b, g_t≥.35≥b. The case e≤−.04 is treated separately below. This includes b=0 if no quarter D cutoff is present.

For the removed auxiliary count ignore its other Q cuts; the bound is \bar m P(T≤e|U_M>s). For U_M=u≥5 the actual retained native high patch is exact. Its negative mixed probability A_- is forced by 1−α, α=min(1,u²|Y|), hence supported in T≥−1/u² and has normalized row fraction <.065. Its positive forced probability is <.142B(u), where B(u)=T_Gauss(ρu/τ). Its full mixed row is 2B(u)−2A_-(u)>1.772B(u). Its remaining positive residue K is assigned using density αg_+(y)/Z(u), where g_+≤1.6 and Z(u)≥.936; the K fraction of this full row is at most one. These are native high patch facts, so they hold also after conditioning on U_M>s for every s≥5. Thus for −.04<e≤0 the normalized removed auxiliary mass is <.065 whereas p^->.4. For 0≤e≤.02 it is bounded by
  .065 + .142/1.772 + 1.6 e/.936
strictly below .35(.5+.78e)−.001≤.35p^−−.001. Here the actual mixed lower CDF derivative on [0,.02] is 4T_Gauss(e)φ(e)>.78. The affine comparison is checked exactly at both endpoints. These regions imply the lower literal loss is at least the lower auxiliary loss. The no-D_M comparison is exactly the already proved weighted D_Q cutoff inequality (or equality if neither D cutoff appears), so adding D_M retains it. Finally if e≤−1/s² the auxiliary loss is identically zero by the actual forced support, regardless of g,t,d. This applies in particular to e≤−.04, s≥5 in the announced core strip.

The literal fine spectators and actual two rooted carries are unaltered: the proof uses the real physical source X and Z and the same private stamp that already carries on the retained panel. Joint comparison between different stamps is not inferred. All strict nontrivial inequalities have the ordinary exact finite named-cut lift by sufficiently close rational approximation of the existing tables and rank ties at unchanged margins; this is not a claim of all unnamed fine-grid comparisons for arbitrary discretizations. No full remaining central four-cut or dual-cut theorem follows.

Source pins: ultra62-native-quarter-mixed-first-joint-adjacent-independent-audit.md, ultra62-native-quarter-mixed-all-four-cuts-first-score-exteriors.md, ultra62-native-quarter-mixed-weighted-D-compact-tail-analytic-repair-proof.md, ultra62-full-boolean-native-two-tail-patches.md. Replay: mixed-second-cut-rational-check.js, 34 exact rational elementary decisions. No repository changes.
