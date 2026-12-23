# Original Gaussian projection profiles and rectangular rank variation

**AP27AT.** At every fixed scaled gap \(u=T\delta\), the actual moving projection has a uniform Gaussian center profile. Its limiting mass is strictly positive in both the generic and original depth-one \(3\)-adic tables. At fixed positive separation, a pointwise upper bound instead reduces the comparison to a rate for the original rectangular grid ranks at smaller positive gaps. The same original ranks have at least logarithmically divergent grid sums in every neighborhood of the diagonal. The required separated-grid rate is not proved.

Use the original [AP20d three paths](rational-projective-heights-inside-one-row.md), their [AP14d ordinary reductions](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md), and the same [simultaneous normalized-copy table](../intrinsic-comparison/balanced-tests-and-all-physical-flags.md#3-one-space-for-all-word-lengths) as [AP27AR](spectator-transport-and-obstructions-for-original-curvature.md). Write \(r_\star\) for generic rank when \(\star=\mathbb Q\) and for the original **raw depth-one** image length when \(\star=p\). Statements not using the positive seed are valid in any supported such sort. The quantitative positive seed below is used only at \(\mathbb Q\) and \(3\).

All score coordinates are measured in common standard Gaussian units. The input coordinate \(\xi\) uses the \(S_1,S_2\) pair chart; the receiver coordinate \(\upsilon\) uses the \(S_1,S_3\) pair chart. They are two actual splittings of the same original \(S_1\) order, not a simultaneous scalar probability model. For common center \(m\), aperture gap \(\delta\), and scale \(T\), write \(I_{T,\star}(m,\delta)\) for AR's exact phase integral of \(T\) times the projected rank, with \(z\in[0,1/2]\). In those score coordinates its actual source interval has center \(-m-\delta/2\) and width \(2z/T\); its receiver interval has center \(-m+\delta/2+1/(2T)\) and width \((1-2z)/T\). The rank does not mean the rank of a scalar coupling. The original sums, quotient and raw projected image are taken before reduction.

## 1. An actual Ornstein–Uhlenbeck inequality in the common center

Put \(u=T\delta\ge0\), \(t=\log T\) and
\[
 q_t(m)=I_{e^t,\star}(m,u e^{-t}),\qquad M_t=\int_{\mathbb R}q_t.
\]
At fixed \(u\) the exact spectator transport in [AP27AR (2)](spectator-transport-and-obstructions-for-original-curvature.md#3-exact-gap-monotonicity-of-the-center-integrated-thin-mass) is
\[
\begin{aligned}
 q_t&\ge P_{t-s}q_s\quad(t>s),\\
 (P_h f)(m)&=\int_{\mathbb R}
      \frac{\phi((m-e^{-h}m')/\sqrt{1-e^{-2h}})}
           {\sqrt{1-e^{-2h}}} f(m')\,dm'.
\end{aligned}                                                       \tag{1}
\]
Indeed its change of variable gives this exact factor, and the product \(T\delta\) is unchanged. The kernels form the usual mass-preserving OU density semigroup (compose independent Gaussians), with stationary density \(\phi\). This is only an inequality for the original projected rank: old spectator off-diagonal entries are not discarded. It implies \(M_t\uparrow\Lambda_\star(u)\le1/8\).

For every fixed \(s\) and all \(m\), \(P_{t-s}q_s(m)\to M_s\phi(m)\) by dominated convergence at \(t\to\infty\). Sending \(s\to\infty\) gives \(\liminf_t q_t(m)\ge\Lambda(u)\phi(m)\). Since \(\int q_t\to\Lambda(u)\), dominated convergence for the negative part (dominated by \(\Lambda\phi\)) yields
\[
                        \|q_t-\Lambda(u)\phi\|_1\longrightarrow0.    \tag{2}
\]
No differentiation of the geometric score volume or upstream-limit interchange is involved.

## 2. Positive-defect integration and a uniform pointwise conclusion

There is exact control of the temporal modulus for the real and ordinary depth-one ranks. At a fixed phase \(z\) the four scalar cut parameters are
\[
 m+(u/2+z)e^{-t},\quad m+(u/2-z)e^{-t},\quad
 m-(u/2+z)e^{-t},\quad m-(u/2+1-z)e^{-t}.
\]
Thus the same-frame one-cut distance and projection contraction bound the raw rank variation by \(4\phi(0)(u/2+1)|e^{-t}-e^{-s}|\). The raw rank is at most \(\phi(0)e^{-t}\min(2z,1-2z)\). For \(t\ge s\), write \(e^t\gamma_t-e^s\gamma_s=(e^t-e^s)\gamma_t+e^s(\gamma_t-\gamma_s)\); both estimates contain \(1-e^{s-t}\le t-s\). Integrate to get \(|q_t(m)-q_s(m)|\le K_u|t-s|\) uniformly in \(m,t,s\), with \(K_u\le C(1+u)\). Spatially the same four cuts give a uniform Lipschitz constant on each **bounded** \(t\)-interval, and Gaussian marginal width bounds give tails uniformly vanishing there. We do not assume a uniform spatial Lipschitz constant as \(t\to\infty\).

For \(0<L\le1\) there is the inequality
\[
 \sup_m\int_s^{s+L}\bigl(q_t(m)-(P_{t-s}q_s)(m)\bigr)\,dt
                    \le C\sqrt L\,\bigl(M_{s+L}-M_s\bigr).           \tag{3}
\]
Use a partition of \([s,s+L]\) into \(n\) equal steps \(h=L/n\). Let \(r_j=q_{s+jh}-P_hq_{s+(j-1)h}\ge0\). Its mass is the exact step increment of \(M\). At step \(j\) the excess above \(P_{jh}q_s\) is \(\sum_{i\le j}P_{(j-i)h}r_i\). For \(i<j\) the kernel sup is at most \(C/\sqrt{(j-i)h}\). The factor \(h\) times the sum over later \(j\) is at most \(2C\sqrt L\) for each \(i\), and the \(r_i\) masses telescope. The unsmoothed \(i=j\) terms vanish in the integrated limit: on this fixed bounded time interval \(\sup_j\|q_{s+jh}-q_{s+(j-1)h}\|_\infty\le K_u h\) and \(P_hq_v\to q_v\) uniformly in \(m,v\) in the interval by the spatial modulus, uniform Gaussian tails and the actual Gaussian kernel. Take Riemann limits at fixed \(s,L,u\). This proves (3), nothing about separately randomized original paths.

Use \(P_h\phi=\phi\), the same integrable kernel bound and (3):
\[
 \sup_m\int_s^{s+L}|q_t(m)-\Lambda\phi(m)|\,dt
   \le C\sqrt L\bigl(\|q_s-\Lambda\phi\|_1+M_{s+L}-M_s\bigr).
\]
Temporal Lipschitz then gives, for \(0<L\le1\),
\[
 \|q_s-\Lambda\phi\|_\infty
 \le K_u L/2
   +\frac{C}{\sqrt L}\bigl(\|q_s-\Lambda\phi\|_1+M_{s+L}-M_s\bigr).
\]
Choose \(L\) after taking \(s\) large in (2), and finally let \(L\downarrow0\). This proves **uniform in the common center**
\[
                I_{T,\star}(m,u/T)\longrightarrow
                                   \Lambda_\star(u)\phi(m)
                 \quad\text{for every fixed }u\ge0.                 \tag{4}
\]
Equivalently optimizing \(L\) gives a bound \(O(K_u^{1/3}b_s^{2/3})\) when small, with \(b_s=\|q_s-\Lambda\phi\|_1+\Lambda-M_s\). No convergence rate for \(b_s\) or uniformity over unbounded \(u\) is supplied.

Write \(M_{T,\star}(\delta)=\int_{\mathbb R}I_{T,\star}(m,\delta)\,dm\) for the center-integrated mass. A separate **finite-scale upper reduction** follows by applying (3) and \(\int_0^L\sup_m(P_hq_s)(m)\,dh\le C\sqrt L M_s\) before taking any limit:
\[
      \sup_m I_{T,\star}(m,\delta)
       \le C(1+T\delta)L/2+
               C\,M_{T e^L,\star}(\delta e^{-L})/\sqrt L
       \qquad(0<L\le1).                                            \tag{5}
\]
For a fixed separated \(\delta>0\), an original integrated mass estimate \(M_{Te^{b/T}}(\delta e^{-b/T})=o(T^{-1/2})\) for every fixed \(b>0\) would force \(I_{T,\star}(m,\delta)\to0\) uniformly in \(m\): first set \(L=b/T\), then let \(b\downarrow0\). An integrated \(O(T^{-1})\) would suffice. Such a rate is not proved by AR or here. Inequality (5) is a pointwise upper reduction to an original common-center mass, not a way to reverse (1).

## 3. A nonzero profile at every fixed scaled gap, for generic rank and p=3

Fix the original genuinely separated broad four-cut block with positive raw rank supplied by AR §4 (use one small positive gap \(\epsilon\), the old AP25p depth-one residue seed, and no product of two raw projected images). Its input and receiving score intervals are both bounded and every receiving score exceeds every input score by at least a fixed \(g>0\). Let \(r_*>0\) be its actual projected rank.

Given \(u\ge0\), partition/enlarge its actual pair-frame intervals into bins of a common mesh \(\theta=c_0/(1+u)\), choosing \(c_0>0\) small compared to \(g\) and the original bin ranges. Write \(a_i,b_j\) for source and receiver bin centers. Ordinary image subadditivity over the row/column blocks implies \(\sum_{i,j}r_{ij}\ge r_*\). There are \(O(1/\theta)\) gaps \(b_j-a_i\) from this one common mesh; choose one exact gap \(\Delta\) with sum of block ranks at least \(c_1\theta\). All these gaps lie in a fixed bounded interval inside \((g/2,\infty)\). Set
\[
        T_0=(u+1/2)/\Delta,\qquad \delta_0=u/T_0.
\]
At the original moving phase \(z\), the input and receiver score intervals have centers \(-m-\delta_0/2\) and \(-m+\delta_0/2+1/(2T_0)\), whose difference is \(\Delta\). For each chosen bin match these centers by \(m_i=-(a_i+b_j)/2+1/(4T_0)\). For every \(z\in[1/8,3/8]\) both original interval widths are at least \(1/(4T_0)\), and \(c_0\) can be fixed so this exceeds \(4\theta\) uniformly in \(u\). Thus the original moving cut contains the two actual bins whenever \(|m-m_i|\le\theta/4\). Project to the old target bin in its named \(S_1/S_3\) frame; original cut monotonicity gives an image rank at least \(r_{ij}\) throughout. The center intervals are disjoint along one gap diagonal. Integrating gives
\[
 M_{T_0,\star}(u/T_0)
       \ge \tfrac14 T_0\,\tfrac\theta2 \sum_{j-i\,\rm fixed}r_{ij}
           \ge c_2/(1+u).
\]
The bound and (1) imply \(\Lambda_\star(u)\ge c_2/(1+u)>0\) for **every** fixed scaled gap at \(\star=\mathbb Q,3\), with the constant from one original broad block, independent of \(u\). This extends the quantitative coalescing regime of AR without claiming the same \(T_0\) or convergence rate at all \(u\). It does not settle the fixed W arcs, where \(u=T\delta\to\infty\), and it yields neither the fixed-separation quadratic curvature nor an actual-anchor gap.

### Explicit constants and score-center alignment

Take the [actual AP27AR seed](spectator-transport-and-obstructions-for-original-curvature.md#4-find-a-positive-finite-scale-separated-moving-arc-on-the-original-marks) with \(\epsilon=10^{-13}\): original input interval \([-10,-4-\epsilon]\), receiver interval \((-4,0)\), and \(r_*\ge\beta=9\cdot10^{-13}\) both generically and at \(3\) (the [original AP25p depth-one positivity](why-original-magnitude-cuts-do-not-align.md#5-a-single-level-at-large-positive-magnitudes) minus the two actual source strips). For fixed \(u\ge0\), choose the one common grid
\[
                            \theta=\epsilon/[64(1+u)] .
\]
Enlarge each bounded interval to the consecutive grid cells meeting it. Every pair of cell centers satisfies \(\epsilon/2<\epsilon-2\theta\le\Delta\le10+2\theta<11\). With integer-multiple differences there are at most \(12/\theta\) diagonals. On the chosen one \(\sum r_{ij}\ge\beta\theta/12\) by ordinary rank subadditivity. The original moving phase at parameter \(T_0=(u+1/2)/\Delta\), gap \(u/T_0\), has source center \(-m-\delta_0/2\) and receiver center \(-m+\delta_0/2+1/(2T_0)\), so their difference is **\(\delta_0+1/(2T_0)=\Delta\)**, not the physical aperture difference alone. The midpoint matching center formula in §3 follows by adding those two centers. Distinct indices on the chosen diagonal give centers spaced by at least \(\theta\), including boundary cells that were enlarged. Both widths at central phases are at least \(1/(4T_0)\ge\epsilon/[8(1+u)]=8\theta\), giving the full-cell inclusions with slack even for \(|m-m_i|\le\theta/4\). Then
\[
          M_{T_0,\star}(u/T_0)\ge
          \frac{\beta T_0\theta^2}{96}
          \ \ge\ \frac{\beta\epsilon^2}{96\cdot22\cdot64^2}\,
                               \frac1{1+u}.                         \tag{6}
\]
The lower bound \(T_0\ge(1+u)/22\) used here is exact given \(\Delta<11\). This estimate uses ordinary projected ranks inside a single broad source/target pair, not a product of two reduced images.

The temporal estimate is \(K_u\le\phi(0)(u+17/8)\) from §2 for all real \(s,t\), since \(1-e^{-|s-t|}\le|s-t|\), not a deduction from discrete test steps. All shifted cuts remain on their own pair frames. A permitted kernel constant in (3) and (5) is \(C_*=4\phi(0)/\sqrt3\), since \(1-e^{-2h}\ge (1-e^{-2})h>(3/4)h\) for \(0<h\le1\) and both the integral and the discrete tail sum of \(h^{-1/2}\) are bounded by \(2\sqrt L\). One may replace it with any larger fixed constant.

## 4. A fixed-gap upper bound from separated grid ranks

Let \(\delta_*>0\) be a fixed desired original aperture gap and fix a compact set \(K\) of desired common centers \(m_0\). Fix bounded original source and receiver intervals with nonempty interiors \(J_R,J_L\) for which all receiver-minus-source score differences lie strictly in \((0,\delta_*)\). On the common real mesh of width \(\theta\), define
\[
  \mathcal V_{\star,\theta}(J_R,J_L)
    =\sum_{i,j} r_\star\operatorname{im}(C_i\longrightarrow D_j),
\]
where the domain \(C_i\) is the original \(S_1/S_2\) cell in \(J_R\), the receiver \(D_j\) is the original \(S_1/S_3\) cell in \(J_L\), cells at the ends are clipped to their intervals, and each map is projection between the two genuine opposite-pair decompositions. At the prime this is the depth-one rank of the actual reduced projected image. Generic/rational image rank is used only for the generic statement. For all sufficiently large real \(T\),
\[
 \boxed{\quad
  \sup_{m_0\in K} I_{T,\star}(m_0,\delta_*)
     \le C_{K,J_R,J_L,\delta_*}
          \left[\frac{\mathcal V_{\star,1/T}(J_R,J_L)}{\sqrt T}\right]^{2/3}.
 \quad}                                                               \tag{7}
\]
Thus an original separated-grid bound \(o(\sqrt T)\) on even one such lower-gap rectangle would force vanishing of the fixed-gap arc. In particular at the generic W baseline (7) would yield the missing \(o(d^2)\); at residue three it would clear the canonical term directly once verified for both relevant fixed gaps. No such grid bound is proved here. Local finiteness of a separated positive variation measure would be a stronger sufficient hypothesis, not needed by (7).

## 5. A point spike forces actual nearby center mass

At fixed \(u=T\delta_*\) abbreviate \(q_t(m)=I_{e^t,\star}(m,u e^{-t})\), \(t_0=\log T\). The original AR semigroup inequality is \(q_{t+h}\ge P_hq_t\) on densities; the fixed-u uniform temporal Lipschitz bound is \(K_u\le C(1+u)\), from the four actual cutoff changes at every real scale. The full common-center total mass remains at most \(1/8\). Both facts are entirely in the original normalized-copy table.

Suppose \(a=q_{t_0}(m_0)>0\). Choose \(L=a/(2C(1+u))\) with the fixed \(C\) enlarged if needed. Since \(a\le\phi(0)/8\), \(L=O(T^{-1})\), and \(q_t(m_0)\ge a/2\) for \(t_0\le t\le t_0+L\). There is a compact interval \(K'\), depending only on the compact set of \(m_0\)'s, such that
\[
 \int_{t_0}^{t_0+L}q_t(m_0)\,dt
   \le C'\sqrt L\left(\int_{K'}q_{t_0+L}(m)\,dm+e^{-c/L}\right) .       \tag{8}
\]
To see this using only the actual semigroup inequality, take equal time steps \(h=L/n\), with nonnegative OU defects \(r_i=q_{t_0+ih}-P_hq_{t_0+(i-1)h}\). Each previous density \(q_{t_0}\) or defect contributes to a later step by its \(P_{jh}\) transition. The all-center masses telescope to at most \(1/8\). Fix a compact interval \([-R,R]\) containing every \(m_0\) with at least two units of margin. For \(h'\le L\) sufficiently small and \(|m'|>R\) the OU kernel to \(m_0\) is bounded by \(C(h')^{-1/2}\exp(-c/h')\): \(e^{-h'}m'\) stays uniformly away from \(m_0\). For \(|m'|\le R\) use the ordinary \(C(h')^{-1/2}\) kernel supremum. The weighted sums over later steps are therefore bounded by \(C\sqrt L e^{-c/L}\) times the outside mass and \(C\sqrt L\) times the inside masses. The unsmoothed defects disappear from the Riemann integral by the temporal continuity, the spatial Lipschitz bound on this fixed finite time range, and Gaussian far tails. To control the sum of all inside masses, use the actual OU telescoping at the END of the interval: each positive defect restricted to \([-R,R]\), or initial mass there, survives with probability at least \(1/2\) in \(K'=[-R-2,R+2]\), because the OU mean remains within \([-R,R]\), its variance is at most 1, and Chebyshev suffices. The last unsmoothed piece also survives. Thus the sum of inside masses is at most twice the final local mass; take the fixed-time Riemann limit. This proves (8) uniformly.

Since its left side is at least \(aL/2\), the local mass at \(t_1=t_0+L\) is at least \(c a\sqrt L-e^{-c'/L}\). Uniformly for \(a>0\) and sufficiently large \(T\), the exponential term is at most half the first term: \(a=2C(1+u)L\), and \(e^{-c'/L}/L^{3/2}\to0\) uniformly for \(0<L\le C_0/T\). Thus
\[
                 \int_{K'}q_{t_1}(m)\,dm
                         \ge c\,a^{3/2}/\sqrt T .                    \tag{9}
\]
The bound does not require the entire center-integrated mass to stay in a compact interval a priori. Locality is what permits using a bounded separated rectangle below.

## 6. Transport to disjoint bands of the original grid

Let \(T_1=e^{t_1}\) and \(\delta_1=u/T_1\). Choose fixed compact intervals with interiors for \(m\) and \(\delta\) so that **at zero width** the two score centers \(-m-\delta/2,\,-m+\delta/2\) are in the interiors of \(J_R,J_L\) with a fixed margin. Shrink if needed so all such \(0<\delta<\delta_*\) stay away from both endpoints. For each such \(m,\delta\) put \(T_\delta=u/\delta\) and \(\lambda=T_1/T_\delta=\delta/\delta_1\). Uniformly at large \(T\), this lies in a fixed compact subset of \((0,1)\). The Gaussian kernel in the actual finite-scale AR transport for \(I\) is strictly bounded below when the enlarged-gap common center is in \(K'\), since all these centers and ratios stay bounded. By (9),
\[
              I_{T_\delta,\star}(m,\delta)\ge c\,a^{3/2}/\sqrt T
\]
on the whole chosen smaller-gap rectangle. This is only LOWER transport after the preceding local-mass consequence, not a purported reversal of the AR inequality.

Now cover each of the two literal score intervals of that moving arc by cells of the common \(1/T\)-grid in \(J_R,J_L\). For large \(T\) their memberships stay within the fixed chart margins. Since \(T_\delta\asymp T\) on the chosen rectangle, every such moving interval has width \(O(1/T)\). Enlarging the original source band and the receiving band to their cell unions can only increase the projected rank, which is at most the sum of the individual covered block ranks. At a fixed phase a particular cell can be hit only on a common-center interval of length \(O(1/T)\); integrate \(m\) and then phase. The factor \(T_\delta\) in \(I\) cancels this length. Moreover the true moving source and receiver centers differ by \(\delta+1/(2T_\delta)\). Thus a cell pair counted in this upper bound has cell-center separation within \(C_1/T\) of \(\delta\), uniformly in phase. Write \(\Delta_{ij}\) for the receiving cell center minus the source cell center. We obtain
\[
 {c\,a^{3/2}}/{\sqrt T}\ \le\
 C_2\!\!\sum_{|\Delta_{ij}-\delta|\le C_1/T} r_\star(C_i\to D_j).   \tag{10}
\]
Choose at least \(c_3 T\) gap values in the smaller-gap interval spaced more than \(2C_1/T\). These band sums use disjoint **pairs** of cells, so their sum is bounded by the original grid variation \(\mathcal V_{\star,1/T}\). This yields \(\mathcal V_{\star,1/T}\ge c_4 a^{3/2}\sqrt T\), proving (7).

For the W fixed actual-anchor implication one could choose a single rectangle whose gaps are smaller than BOTH fixed baseline separations. If its actual \(3\)-adic grid variation is \(o(\sqrt T)\), the two point arcs in the AP allowance become \(o(1)\). Using the [verified optimizer cone](original-real-curvature-and-the-fixed-anchor-budget.md#4-quantitative-actual-anchor-threshold) and unchanged actual two-score acquisition then gives the conditional separated-anchor result. There is no verified such bound in the original table. AR's positive coalescing arcs and the diagonal variation obstruction below are near zero gap; they neither give nor contradict this sufficient lower-separated grid-rate hypothesis.


## 7. Actual logarithmic divergence in every diagonal neighborhood

At depth one at \(3\), and generically, use (4) and (6) at the single scaled gap \(u=1\). On any compact common-center interval \(C\) of positive length, for all sufficiently large \(T\),
\[
                  \int_C I_{T,\star}(m,1/T)\,dm\ge c_C>0.
\]
At gap \(1/T\), all the moving projection rectangles lie in the positive belt
\[
                      1/T\le \upsilon-\xi\le 2/T .
\]
Inside any prescribed compact neighborhood of a point on the score diagonal, take \(C\) to be a sufficiently short interval about the negative of that point. All these rectangles stay in that neighborhood for large \(T\). This is the actual coalescing gap of the original marks, not either fixed W gap.

Use one common grid of width \(h_{\rm grid}\) on the score plane. Cover each projected rectangle by the grid cells it meets. Actual rank subadditivity bounds its rank by the sum of those cell ranks. For each fixed phase, the allowable common centers for which a cell is hit form an interval of length at most \(\min(2z/T,(1-2z)/T)+h_{\rm grid}\). Integrating centers and phase, the sum of cell ranks in the \(2h_{\rm grid}\)-enlargement of the belt is therefore at least
\[
                      \frac{c_C}{1/8+T h_{\rm grid}/2}.
\]
Take \(T_j=T_*8^j\) with \(T_*\) sufficiently large and \(T_j h_{\rm grid}\le1/16\). The enlarged belts are disjoint (before enlargement the gap between successive belts is at least \(3/(4T_j)\)), and each gives a uniformly positive grid-rank sum. The number of such belts is \(\Omega(\log(1/h_{\rm grid}))\). Hence the original actual grid variation grows at least logarithmically in every such diagonal neighborhood, at prime 3 and generically.

In particular no locally finite positive measure can dominate all the original projected rectangle ranks in a neighborhood of the diagonal, even if it is only required to dominate strictly separated rectangles there. Indeed the cell interiors are disjoint; domination passes to open cells by exhaustion and Gaussian endpoint continuity of ranks, bounding their sum by the measure of the neighborhood, contrary to the grid divergence.

This is a diagonal obstruction. It does not show comparable divergence on a compact rectangle strictly below either W separation, does not rule out the sub-square-root rate in (7), and does not establish an unconditional fixed-gap upper estimate or separation of the two actual anchors.
