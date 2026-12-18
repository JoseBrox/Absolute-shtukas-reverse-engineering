# Frozen numerical \(M\): no ordinary even payload at the original masses, and a sharp retimed variance budget

Fix the actual numerical covariance table of CP267, including its **post-loss** same-bias adjacent value \(M=p^2+(G_0-\Delta)/2\), not merely its contingency classes. Keep the 207 literal marked comparison construction, its ordinary and rich selector proportions, unit relative status pivots, and active even-packet lane. Allow arbitrary site-varying active amplitude distributions and ordinary even insertions \(H_i\) on a common complement of every active packet, centered and orthogonal to the literal bits; retain the raw score moment orthogonalities required by the original singleton formulas. Then **at the original rational masses no nonzero \(H_i\) can be added**, even if active amplitudes are retuned. If the masses are instead allowed to retime at fixed total \(\mu=.0234\), there is an exact variance budget, with maximal per-site value between \(0.0001747113\) and \(0.0001747480\). This is a fixed-number calibration result; no parity realization above a threshold follows.

## The old full-six table determines a site Gram

Write \(E_i=E_i^{\rm packet}+H_i\), and \(C\) for the \(4\)-by-\(4\) site covariance matrix. The even carrier of edge \(ij\) is \(E_i+E_j\). With the old selector template, at a common vertex \(i\) of two adjacent edges the equal-sign and opposite-sign losses are \(P_i/2,P_i\) respectively, by the one-third and two-thirds minority coincidences. This remains true for positive or negative physical packet directions using their correct corresponding unit graphs. Thus the fixed actual adjacent values \(M_0,K_0\) force \(P_i=2(M_0-K_0)=P_0\) at each site, and every adjacent pair of edge-even scores has raw covariance \(G_0\). Disjoint edge-even covariance is zero by its old bare singleton comparison. On a given edge, the required loss of a singleton pair differing in only the other endpoint sign is \(X_i=2\Delta+2W_e\), with \(W_e=\|E_i+E_j\|^2\), from the raw norm and opposite-both comparison. Consequently each site's incident edges have equal \(W_e\), and all six share one value \(W\).

Let \(B\) be the \(6\)-by-\(4\) incidence matrix of the complete graph, each edge row having two ones. The edge-even Gram is both \(BCB^\top\) and
\[
           (W-2G_0)I_6+ G_0 BB^\top .
\]
Since \(B^\top\) has nonzero kernel, \(W=2G_0\); since \(B\) has full column rank, \(C=G_0I_4\). Thus every site has the original same norm and every pair of sites is orthogonal. Also \(X_i=2\Delta+4G_0\) at every site. Together with \(P_i=P_0\) this forces the old ordinary and rich squared-loss allocations \(U=\Delta+5G_0\), \(V=\Delta-G_0\), independently of the payload.

Packet-only site scores are mutually orthogonal: their raw supports are disjoint, and the respective literal projection bits are different. Each \(H_i\) is orthogonal to every packet-only site score since their raw supports are disjoint and \(H_i\) is orthogonal to literal bits. Hence at every site
\[
  \|H_i\|^2=G_0-G_i,\qquad
  G_i=6D_i-16q_i^2 ,
\]
where \(D_i\) is the local packet amplitude second moment and \(q_i\) its signed-direction first moment. In particular this conclusion allows site-varying amplitudes and does not assume in advance that the inserted scores are mutually orthogonal; the equal table forces it.

## Exact variance constraint at frozen mass

Put
\[
      C_\mu(q)=4\mu p^2+(12-32\mu)pq+(64\mu-24)q^2 .
\]
For a site with ordinary/rich masses \(s,t\) summing to \(\mu\), the actual first-moment mean gap is \(T_i=2\mu p+(3-8\mu)q_i\), and the combined squared gap is \(X_i=C_\mu(q_i)+\tfrac32 G_i\). At the original root \(X_0=C_\mu(q_0)+\tfrac32G_0\). Holding this \(X_0\) and inserting \(H_i\) requires
\[
            \|H_i\|^2=\tfrac23\big(C_\mu(q_i)-C_\mu(q_0)\big).
\]
Cauchy gives \(q_i^2\le \mu D_i\le \mu(G_0+16q_i^2)/6\), so \(|q_i|<.004\); \(C_\mu\) increases throughout this range. Therefore any nonzero \(H_i\) requires \(q_i>q_0\), hence \(T_i>T_0\).

On the other hand conditional RMS loss bounds give \(T_i\le\sqrt{sU}+\sqrt{tV}\). At the original rational masses \(s_0,t_0\) this upper bound is exactly \(T_0\), by their single fixed amplitudes. Contradiction. Thus an ordinary even-payload experiment retaining both original masses and original numerical marked covariance table is vacuous: changing arbitrary amplitudes on active packets cannot buy this variance in the unchanged selector template.

## If one retimes, the sharp scalar budget

At a given new mass \(s\) with \(t=\mu-s\), define
\[
    q_\ast(s)=\frac{\sqrt{sU}+\sqrt{tV}-2\mu p}{3-8\mu}.
\]
Within the [feasible weight interval](frozen-m-retiming-interval-and-small-resonance.md) the site bound is
\[
 \|H_i\|^2\le \tfrac23\big(C_\mu(q_\ast(s))-C_\mu(q_0)\big).
\]
This is the sharp scalar variance budget. At a rational admissible \(s\), use the constant ordinary and rich positive amplitudes with gap values \(\sqrt{U/s},\sqrt{V/t}\) (they are in the old strict lane); their \(q_i\) is \(q_\ast\) and their packet variance is the prescribed \(G_i\). Insert new independent centered scalar signs \(H_i\) of precisely the permitted variance, supported on ordinary rows (multiply the sign by the indicator of the ordinary complement, with amplitude rescaled by its positive mass). This makes them orthogonal to all literal bits, old incidence axes and packet-only site scores, and mutually orthogonal. Old packet flags and comparisons are unchanged locally; ordinary weights remain diagonal in the literal basis and its scalar factors. Thus the computed 207 numeric covariance table is indeed attained at this budget for the pure old mark list, not merely a formal supremum on unconstrained moments. This construction is not a parity extension; it does not prescribe \(H_i\) support and amplitude signs needed to match a new Walsh parity.

The largest budget over real weights occurs at \(s_\ast=\mu U/(U+V)\), where the maximum RMS sum is \(\sqrt{\mu(U+V)}\). Over rational weights this is approached if its exact value is not rational. The exact certificate encloses \(s_\ast\) in \((.017067830,.017067883)\) and the maximal per-site variance in \((.00017471128,.00017474798)\). This budget does not justify adding ordinary repair rows for free; old absolute \(M\) fixes their total available energy. It also does not by itself contradict the lower ordinary support bounds in the resonant path problem, which measure row mass and can involve amplitude placement.

Run `python scattering-check/check_frozen_m_payload_budget.py` for the incidence matrix ranks and exact root/numerical-enclosure calculations. The frozen-M retiming proof gives the exact symbolic original calibration and the feasible mass interval used here.

