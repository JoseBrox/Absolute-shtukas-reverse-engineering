# Exact 207 numerical covariances: the sharp ordinary payload budget with variable shear gaps

The exact old CP267 numerical covariance table does allow **nonzero ordinary even payload at the original packet weights** \(s=.0192,t=.0042\), once nonconstant borrowed incidence grades are allowed. The sharp **average** per-site extra variance is about \(9.80\cdot10^{-6}\) in the following fixed-stencil class. A finite construction attains it on every site. At \(s=.0191\) and \(s=.0190\) the corresponding sharp averages are about \(2.391\cdot10^{-5}\) and \(3.760\cdot10^{-5}\). Nevertheless the sharp global supremum over retimed weights is the **same** \(0.00017473\) as in the [unmodulated model](frozen-m-ordinary-payload-variance-budget.md). These are quantitative budgets on old comparisons, not realizations of new Walsh parity marks or of localized parity repair.

## 1. Hypotheses and exact adjacent shear identities

Retain the CP267 owning magnitude-2, uniformly rotating minority target stencils, the literal four-bit grades, the two real split-grade preservation tests, the ordinary independent selectors and rich disjoint status palette, the source strictly between high and low, and the original relative minority/selector proportions **within each fixed-amplitude cohort**. Allow varying borrowed grades on the same active three-row packets in the range of the preceding [modulated-gap construction](frozen-m-modulated-gap-retiming.md), including two possibly different target shifts, arbitrary site and cohort asymmetry, and arbitrary diagonal ordinary even payloads \(H_i\). The latter are supported off all the active packets, centered and literal-bit-orthogonal, and maintain the raw orthogonalities to incidence axes and scalar fills used in the original singleton formulas. Packet supports are disjoint between movers; the even site scores are their centered/projection-corrected packet scores plus \(H_i\). At every site the total packet mass is \(\mu=.0234\), and the amplitudes have the old forward source/middle pattern \(2a,-a,-a\). Actual literal comparisons and the **numerical** values \(p,K_0,M_0\) of all 207 old marks are required; merely equal contingency tables do not suffice. Orthogonality between different \(H_i\) is **not** assumed.

Let \(U_i,V_i\) be the ordinary and rich squared *unmodulated reference gap* aggregates of site \(i\), with \(X_i=U_i+V_i\) and \(P_i=(U_i+2V_i)/3\). A singleton shear gap on a packet at \(i\), incident to \(e\), is \(g+\tau u_e^\epsilon\), where \(g=2p+3a-8q_i\) is the gap with borrowing removed, \(\tau\) is the nonmoving-sign label, and \(\epsilon\) is the high/low orientation of that singleton's target pair. Put \(v_e^\epsilon=r_eu_e^\epsilon\) on ordinary packets and let \(Q_{i,e}\) be the whole active mass of \((u_e^\epsilon)^2\) averaged over both orientations; the rich contribution is also included in \(Q_{i,e}\).

For distinct adjacent edge labels \(e,f\) at \(i\), the same orientation occurs precisely on \(k_e=k_f\) for the same physical moving sign (set \(S\)), and on \(k_e\ne k_f\) for the opposite physical moving sign (set \(O\)). The ordinary grade loss, averaged over both independent *labels* \(\tau,\tau'\), has value \((g^2-v_e^\epsilon v_f^\epsilon)/2\) on an aligned orientation, because the status-difference indicator is \((1-\tau\tau' r_e r_f)/2\). This averages over labels, not over selectors, and hence allows arbitrary selector-dependent borrowing. On rich packets the two status palettes are disjoint, and the average is \(g^2\). Thus the averaged adjacent losses are
\[
 P_i/2-S_{i,ef},\qquad P_i-O_{i,ef},
 \qquad
 S_{i,ef}=\tfrac12\sum_{\rm ordinary,S}
         \mathrm{mass}\cdot\mathbb E_\epsilon(v_e^\epsilon v_f^\epsilon)
\]
with the analogous \(O_{i,ef}\) on \(O\). Every averaged pair must have the old actual corresponding \(M_0\) or \(K_0\). Write \(P_0=(U_0+2V_0)/3\), \(X_0=U_0+V_0\), \(x_i=X_i-X_0\), \(y_i=P_i-P_0\). Subtracting these two numerical calibrations gives
\[
       y_i=2(O_{i,ef}-S_{i,ef}),\qquad
       \zeta_{i,ef}=O_{i,ef}-2S_{i,ef},                    \tag{1}
\]
where \(\zeta_{i,ef}\) is the change in the *raw* even-edge covariance relative to \(G_0\).

## 2. Eliminate the otherwise unknown site Gram

Let the effective site even Gram be \(G_0 I+c\), with symmetric \(c\), and \(L_i=\sum_{j\ne i}c_{ij}\). Disjoint singleton comparisons undergo no loss: the nonincident bare mark is constant on the packet by the opposite literal split signs, and remains grade-preserved even when the moved bit is carried. Their unchanged bare covariance forces the three disjoint cross sums \((e_i+e_j)^Tc(e_k+e_\ell)=0\). These equations say that each pair of complementary off-diagonal entries sums to zero, hence \(\sum_iL_i=0\) and \(c_{ij}=(L_i+L_j)/2\) for \(i\ne j\). In particular
\[
 \zeta_{i,ij,ik}=c_{ii}-L_\ell,\qquad
 \sum_i \frac13\sum_{\{e,f\}\text{ at }i}\zeta_{i,ef}=\operatorname{tr}c .
\]
An edge norm's even change is \(w_{ij}=c_{ii}+c_{jj}+L_i+L_j\), so \(\sum_{ij} w_{ij}=3\operatorname{tr}c\). Same-edge pairs differing in the nonmoving sign have product of two gaps \(g^2-(u_e^\epsilon)^2\). Their unchanged numeric values and unmodified both-sign comparisons imply \(x_i=Q_{i,ij}+2w_{ij}\). If \(\bar Q_i=\frac13\sum_jQ_{i,ij}\), then
\[
             \sum_i x_i=\sum_i\bar Q_i+4\operatorname{tr}c.            \tag{2}
\]
Different centered packet site scores are orthogonal; ordinary payloads are orthogonal to them by support and bit orthogonality. Therefore writing \(h_i=\|H_i\|^2\), the packet site norm is \(G_0+c_{ii}-h_i\). With the previous quadratic
\[
  \mathcal C(q)=4\mu p^2+(12-32\mu)pq-(24-64\mu)q^2,
\]
moment elimination gives \(X_i=\mathcal C(q_i)+\frac32(G_0+c_{ii}-h_i)\). Summing and using (2) gives the exact aggregate formula
\[
 \frac32\sum_i h_i
    =\sum_i[\mathcal C(q_i)-\mathcal C(q_0)]
       -\sum_i\bar Q_i-\tfrac52\operatorname{tr}c.                     \tag{3}
\]
The sharp transverse charge argument applies independently at every receiver. In particular with \(R=1/2-64\mu/3=.0008\), \(\sum_i\bar Q_i\le4z_{\max}\), where \(z_{\max}=3p^2R\). No equality of site spectra or site norms is needed for these comparisons.

## 3. A one-variable finite construction

On each ordinary packet, choose modulation \(u_e^\epsilon/r_e=0\) on the minority edge, and the two values \(+2pd,-2pd\) on the majority edges, uniformly within every selector triple. This is implemented by the centered source/target order \((2d/3,-d/3,-d/3)\) on that reverse axis with the indicated phase and selector. Rich packets are unmodulated. Put \(z=(2/3)s(2pd)^2\), the same \(Q_{i,e}\) for each incidence. The independent ordinary selectors make all unaveraged label comparisons exactly reproduce the averaged class: \(S=-z/4,O=0\). Therefore the new site Gram must have diagonal \(G_0+z/2\), and the old numerical table is retained precisely by
\[
  U_z=U_0+\tfrac92 z,\qquad V_z=V_0-\tfrac32 z .
\]
Indeed \(P_i-P_0=z/2\), \(X_i-X_0=3z\), and the actual same/opposite adjacent losses both rise by \(z/2\), offset by the exact same increment of raw covariance. The old within-edge requirement is \(X_i-z=X_0+2z\). Retain the old pulse/bit orthogonalities, and adjust the old independent singleton fills to variance \(2p-4p^2-2(G_0+z/2)\).

For fixed \(s,t\) at every mover, set \(\kappa=3-8\mu\),
\[
 A_z=\sqrt{U_z/s},\quad B_z=\sqrt{V_z/t},\quad
 q_z=(sA_z+tB_z-2\mu p)/\kappa,\qquad
 h(z)=\tfrac23\big[\mathcal C(q_z)-\mathcal C(q_0)-\tfrac94z\big].
\]
Use constant ordinary and rich amplitudes \((A_z-2p+8q_z)/3\) and \((B_z-2p+8q_z)/3\). The formula for \(h(z)\) is precisely the payload variance required to make up the difference between the resulting packet-site variance and \(G_0+z/2\). Supply that ordinary variance using fresh independent centered unit signs on the ordinary complement of *all* active packets, with amplitudes rescaled by its positive mass. Every pair of ordinary components is then orthogonal. Nothing shears on their support, and they are orthogonal to the actual incidence axes and bits. The initial arithmetic maps and all relative all-prime pivots stay unchanged. The mean-centered borrowed profile uses \(4sd^2/9\) of variance on any reverse incidence, and can be paid by the old single-axis fill whenever \(0\le z\le z_{\max}\); this budget is exact. The checker verifies the formal rank ledger and all 144 weighted local pairs, and confirms the strictly ordered grade lane and positive \(h\) at the named solutions below.

## 4. A packetwise eigenvalue dual certifies global optimality at those weights

Consider any candidate scalar \(z\) above and put
\[
 k=\mathcal C'(q_z)/\kappa,\quad
 \alpha=1/A_z-1/(2B_z),\quad
 \beta=\tfrac32(1/B_z-1/A_z),\quad
 a=k\alpha-1,\ b=4k\alpha-5/2,\ d=k\beta .
\]
By the two separate Cauchy inequalities and the concave tangent for the square roots,
\(\kappa(q_i-q_z)\le\alpha(x_i-3z)+\beta(y_i-z/2)\).
The concave tangent for \(\mathcal C\), with \(k>0\), consequently bounds (3) by
\[
 \frac32\Big(\sum_i h_i-4h(z)\Big)
 \le a\Big(\sum_i\bar Q_i-4z\Big)
       +b(\operatorname{tr}c-2z)+d\Big(\sum_i y_i-2z\Big).             \tag{4}
\]
By (1), the local combination of the last two sums before subtraction is the sum of
\((b+2d)O+(-2b-2d)S\), each unordered edge pair weighted \(1/3\).
For an ordinary packet use the vector of its three \(v_e^\epsilon\). At one fixed orientation the majority pair is in \(S\); the other two pairs are in \(O\). With \(o=b+2d,\lambda=b+d\), its quadratic form has majority-opposite eigenvalue \(\lambda\), and the other block, in the majority-sum/minority basis, is
\[
               \begin{pmatrix}-\lambda&o/\sqrt2\\ o/\sqrt2&0\end{pmatrix}.
\]
Thus if \(\lambda\ge0\), \(|o|\le2\lambda\), the quadratic form is bounded by \(\lambda\|v\|^2\). The same holds after averaging orientations; accounting for the factor \(1/2\) in \(S,O\) and the \(1/3\) pair average yields
\[
       b\,\operatorname{tr}c+d\sum_i y_i
                   \le\tfrac{\lambda}{2}\sum_i\bar Q_i .
\]
There is no rich correction in (1), and its nonnegative squared modulation only enlarges the last bound. The proposed family attains this local inequality, so (4) reduces to
\[
        \frac32\Big(\sum_i h_i-4h(z)\Big)
                 \le (a+\lambda/2)\Big(\sum_i\bar Q_i-4z\Big).
\]
Here \(a+\lambda/2=\frac32 h'(z)\). A feasible interior zero of \(h'\) under the eigenvalue conditions is therefore a **global optimum of the average variance in this class**, including site-dependent amplitude spectra, arbitrary allowed cohortwise shear variations, and nondiagonal \(H\)-Gram. The exact checker proves stationary points in the following rational brackets (uniqueness in each follows from strict concavity and positive \(\mathcal C'\) there):
\[
\begin{array}{c|c|c}
s & z & h(z)\\ \hline
.0192 & (.00028400,.00028405) & (.0000097812,.0000098158)\\
.0191 & (.00023415,.00023420) & (.0000238941,.0000239287)\\
.0190 & (.00018497,.00018503) & (.0000375799,.0000376147).
\end{array}
\]
No claim follows that every \(\|H_i\|^2\) separately is at most that common average; the construction attains the upper bound evenly.

## 5. The global retiming supremum is unchanged

When ordinary masses may vary between sites, simply replace the two separate Cauchy bounds by \(\kappa q_i+2\mu p\le\sqrt{\mu X_i}\). Take the tangent at \(X_0\), with \(q_\ast=(\sqrt{\mu X_0}-2\mu p)/\kappa\), set \(k=\mathcal C'(q_\ast)/\kappa\), \(\alpha=\frac12\sqrt{\mu/X_0}\), and \(\beta=0\). The same argument (4) works centered at zero modulation, with baseline \(h_\ast=2(\mathcal C(q_\ast)-\mathcal C(q_0))/3\). Now \(d=0\), \(b=\lambda=o>0\), and the certified transverse coefficient \(a+\lambda/2\) lies in \((-.262245,-.262240)\). Thus every nonzero modulation makes this global upper bound strictly worse, and
\[
        \frac14\sum_i h_i \le h_\ast
          \in(.0001747123,.0001747470).
\]
This is the old unmodulated supremum, approached with rational weights \(s\to \mu U_0/X_0\), and attained there if those weights are rational, by the construction in the earlier unmodulated note. It is an upper bound on the aggregate variance, not on arbitrary support properties of a parity-matching \(H\).

Run `python scattering-check/check_frozen_m_modulated_payload_optimum.py` next to the root checker to reproduce the rational interval signs, exact phase enumeration, complete-graph incidence algebra and finite literal ledgers.
