# Adjacent all-four-cut comparison on high second cuts

**Theorem.** On the actual \(++--\) word, for the quarter edge \(12\) and mixed edge \(13\), take both actual first-score upper flags and both actual second-score upper flags at cutoffs \(t,s,d,e\). Keep the accepted undamped limiting quarter table, the full literal private second panel, the conditional reverse rank, and the unchanged retained mixed first law. If \(\max(d,e)\ge21.72\), the auxiliary upper intersection dominates the literal one, for all \(t,s\). This is a true four-flag result, not a claim for central \(d,e\), arbitrary contexts, or all finite grids without further control.

It sharpens CP409's independent complete-rejection argument (originally with threshold 100). Complete rejection alone also supplies a threshold 37.52, but partial rejection gives the stated result using the same native bounds.

## Literal rank interval and true conditional endpoint law

Let \(X=(x_1+x_2)/\sqrt2,\ Z=(x_1-a_3)/\sqrt2\) be the actual fine scores and \(S,T\) their private literal counterparts. The latter are an independent copy of the physical fine levels. Set \(L=\max(d,e)\), \(P_0=P(X>d,Z>e)\); the literal geometry \(Z<X\) gives \(X>L\) on this whole event, so \(P_0\le \sigma(L)=1-F_Q(L)\le4T_{\rm N}(L)\). Under the private \(m(T)\)-tilted measure \(\nu\), where \(m(z)=P(U_M>s\mid T=z)\), write \(p_A=P_\nu(S>d,T>e)\). When \(E[m]=0\) the comparison is trivial. Otherwise the ordinary mixed PQD and the monotone conditional \(S\mid T\) give \(p_A\ge P_0\).

For a quarter upper-rank fraction \(v\), the literal conditional count is
\[
 W_{d,e}(v)=P(X>d,Z>e,F_Q(X)<v)
        \le P_0\frac{(v-F_Q(L))_+}{1-F_Q(L)}.
\]
To see this, condition on \(X>L\): the event functional is the increasing kernel \(P(Z>e\mid X=x)\), and a prefix of percentile length fraction \((v-F_Q(L))_+/(1-F_Q(L))\) cannot carry more than that fraction of its total integral. There is no independence assumption on the adjacent scores.

Fix \(\delta>0\). Under \(T=L\), write \(S=(L+N)/2+x_2/\sqrt2\): \(N=(x_1+a_3)/\sqrt2\) is standard normal **truncated below at \(L\)**, and \(x_2\) is an independent half-normal. This is the orthogonal change from the independent pre-sign normal endpoints; positivity of both translates to \(N>|T|\). If \(N\le L+\delta\) and \(x_2\le\delta/\sqrt2\), then \(S\le L+\delta\). The normal hazard is at least \(L\) on \(N\ge L\), so
\[
 P(S\le L+\delta\mid T=L)\ge\gamma(L)
 = (1-e^{-L\delta})[2\Phi(\delta/\sqrt2)-1].
\]
Since \(S\mid T=z\) increases stochastically over all real \(z\), this lower bound holds for every \(T\le e\le L\), including under \(\nu\). Moreover \(T>e,S>L+\delta\) implies both auxiliary second cuts. It follows that
\[
       P_\nu(S>L+\delta)\le1-\gamma(L)+p_A.
\]
This is a conditioning bound under the actual tilted private panel, not a substitute independent edge.

## Native partial rejection

Only \(-5\le t\le5\) needs consideration, by the [four-cut first-score exterior theorem](../sixteen-letter-adjacent-quarter-mixed-joint-cuts.md). Let \(h_t=1-g_t\) and set
\[
 k(L)=\min\left(1,\frac{T_{\rm N}((5+\rho(L+\delta))/\tau)}{4T_{\rm N}(L)}\right),\qquad
 \zeta(L)=\frac{T_{\rm N}((\rho L-5)/\tau)}{q_Q(L)}.
\]
For \(S\le L+\delta\), monotonicity of the actual low-exterior \(h_{-5}\) gives \(h_t(S)\ge h_{-5}(L+\delta)\ge k(L)(1-F_Q(L))\). The formula for \(h_{-5}\) at \(L+\delta\) is the native normal survival divided by \(q_Q\), since the unchanged low patch is fully selected at \(U\le-5\) in that positive-score range. Thus \(W(g_t(S))\le(1-k)P_0\) on this part, and \(W\le P_0\) elsewhere. The exact conditional Gaussian cap gives \(g_t(S)\ge1-\zeta\) for \(S>L\), hence on the auxiliary joint second event. Dividing by \(E[m]\), the auxiliary count is at least \((1-\zeta)p_A\); the literal count is at most \(P_0\{1-k\gamma+kp_A\}\). These compare in the desired direction once
\[
       k(L)\{\gamma(L)-4T_{\rm N}(L)\}\ \ge\ \zeta(L).
\]
Indeed that inequality implies \(1-\zeta-kP_0\ge1-k\gamma\ge0\), and \(p_A\ge P_0\).

Take \(\delta=.07\). The directed MPFR check at \(L=21.72\) gives
\[
 k>3.850225954613888\cdot10^{-29},\quad
 \zeta<1.073626387399089\cdot10^{-30},\quad
 \gamma-4T_{\rm N}(L)>.03084648126687338,
\]
hence the ratio in the sufficient test exceeds \(1.1062\). It increases thereafter. To check the only nontrivial factor, set \(H=\phi/T_{\rm N}\), \(z_+=(5+\rho(L+\delta))/\tau\), \(z_-=(\rho L-5)/\tau\), \(\kappa=\rho/\tau\). For the uncapped \(k_0\),
\[
 \frac{d}{dL}\log(k_0/\zeta)
   =H(L)-\kappa[H(z_+)-H(z_-)]+(\log q_Q)'(L)
   >L-\frac{\rho(10+\rho\delta)}{\tau^2}>0.
\]
Indeed \(0<H'(z)=1-\operatorname{Var}(N\mid N>z)<1\), by the first two truncated normal moments and the positive Gaussian hazard derivative. The last subtraction is \(<10.764\). Capping \(k_0\) at one preserves monotonicity of \(k/\zeta\), as the minimum of two increasing ratios (the other is \(1/\zeta\)). The positive factor \(\gamma-4T_{\rm N}(L)\) also increases. This proves the threshold for all larger \(L\). For comparison, with \(\delta=.001\) at \(L=37.52\), the capacity ratio \(k_0\) already exceeds \(1.02179227\) and \(\gamma>2\cdot10^{-5}\), giving the simpler complete-rejection proof.

No monotonicity of the native regression \(E[m(T)\mid S=x]\) is used, and the old unconditional fine inclusion is not restored. The result is a continuum proof at all specified thresholds. Its strict margin at each fixed nontrivial cutoff allows passage to sufficiently fine exact finite named-cut tables using the existing common endpoint/quantile approximation; this is not a uniform assertion over arbitrarily far-out cutoffs of a single finite lattice. Replay: [directed MPFR replay](high-second-cut-mpfr.py), using directed MPFR evaluations of the stated scalar inequalities.

## Complementary mild-quarter-first range: \(t\ge-.5\) and \(L\ge7.5\)

The same partial-rejection argument also lowers CP409's independent threshold 9 to 7.5 in this range. Use the same \(\gamma(L)\) with the choices of \(\delta\) below; for any available pointwise \(h\) lower bound \(H(L)\) on \(x\le L+\delta\), put \(k=\min(1,H/(4T_{\rm N}(L)))\). For any ceiling \(\zeta\) on \(x>L\) the identical sufficiency test is \(k(\gamma-4T_{\rm N}(L))\ge\zeta\). The already proved \(t\ge5\) exterior remains separate.

For \(-.5\le t\le2.05\), take \(\delta=1.2\), use \(\zeta=T_{\rm N}((\rho L-2.05)/\tau)/q_Q(L)\), and let \(H\) be the smaller of \(T_{\rm N}((5+.638\cdot2.2)/.770)\) and
\[
 (.0125/.772)\phi((.55+.638(L+\delta))/.770).
\]
The low patch proves the first floor on \(x\le2.2\); the known native central floor \(>.0000105\) suffices on \([2.2,3]\); on \([3,L+\delta]\) use the already proved .25 native retention on \(u\in[-.55,-.5]\). Division by \(q_Q\le1\) only improves these floors. Each of the two terms in \(H/(4T_{\rm N}(L))\) is nondecreasing. For the second, with \(\beta=.638/.770\), the logarithmic derivative is at least \((1-\beta^2)L-\beta(\beta\delta+.55/.770)>0\) starting at 7.5. The ceiling decreases and \(\gamma-4T_{\rm N}\) increases. The directed scalar ratio at 7.5 exceeds \(1.0596603\).

For \(2.05\le t\le5\), take \(\delta=1.5\), and \(\zeta=T_{\rm N}((\rho L-5)/\tau)/q_Q(L)\). We can use \(k=1\). On \(x\le.001\) the actual lower patch has monotone \(h_{-5}\); at \(x=.001\) its selection is at least \(.025\), and \(q_Q(x)\le.0008\), giving lower bound \(31.25T_{\rm N}((5+.638\cdot.001)/.770)>1.30\cdot10^{-9}\). On \([.001,3]\), use \(u\in[2,2.05]\). The native ratio divided by \(q_M G\) is at least \(R_0>2.023\) there by the capped-branch hazard lower bound at \(u=2\) and \(n_x\ge n_0\). The accepted multiplier bound \(r_{\rm native}/q_M\le2\) therefore retains more than .01 native. This gives fixed lower mass \((.0005/.772)\phi(2.05/.770)>7.46\cdot10^{-6}\). On \([3,L+\delta]\), the ratio \(n_x/(q_MG)\) increases with \(x\) and is already \(>20\) at \(x=3\) (the same \(R_0\) and \(n_3/n_0>e^3\)), so the old cap \(\le4.51\) retains at least .75 native. The normal distance is bounded by \(.638(L+\delta)-2\), which exceeds the other endpoint bound .142. The chosen native mass lower floor, \((.0375/.772)\phi((.638(L+\delta)-2)/.770)\), is \(>1.44\cdot10^{-7}\) at \(L=7.5\), and its ratio to \(4T_{\rm N}(L)\) increases by the same normal-hazard derivative inequality. All these floors exceed \(4T_{\rm N}(L)\). Finally at 7.5 the directed values give \(\zeta<.613939\) and \(\gamma-4T_{\rm N}(L)>.711146\), which improve with increasing \(L\). This proves the claimed complementary band. The updated checker includes all base constants, leaving the previously verified 21.72 uniform result unchanged.