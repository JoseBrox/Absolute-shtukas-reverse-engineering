# Standalone parity obstructions for the literal all-six upward-shear carrier

This is an obstruction to enlarging the [all-six literal coordinate-carry chart](two-orientations-literal-all-six.md) by its **standalone** physical pair-parity flags. The independent-split proof first gives a quantitative gap and a one-arc capacity barrier. The stronger own-edge singleton proof excludes each of the six parities in the fixed chart and applies also to multi-arc versions with the same upward singleton shears and incidence support. Both allow arbitrary invertible middle graph maps, without assuming lower spectator reduction.

## 1. A necessary physical-sheet condition for independent parity

For a parity \(P_{ab}\), keep the two site bits \(a,b\) literal. The actual pair comparisons zero with the two bits separately, one with their joint, and unit centered squared norm force \(P_{ab}\) to have the balanced two-level spectrum \(\pm1\), even if arbitrary levels were allowed. Here is the finite rigidity argument. At an upper cut \(K\) of rank \(k\), let \(a_0\) be the rank of its intersection with the \(++\) state, \(b_0,c_0\) the extra ranks in the two bit upper halves, \(d_0\) the remaining graph rank inside the joint non-bottom space and \(e_0\) the rank outside it. Then \(b_0+d_0,c_0+d_0\le n/4\) by projecting its middle quotient to each mixed block. Hence \(a_0+d_0-e_0\le\min(k,n-k)\). The layer-cake expression for the joint comparison minus half the two bit comparisons has step contribution \(a_0+d_0-e_0\), divided by \(n\). Its upper bound is the sorted grade dot product against the balanced two-level spectrum, at most 1. Cauchy saturation proves the claim. The one full-joint saturation then gives upper plane \(V_{++}\oplus\operatorname{graph}(T)\) for some invertible map between the two mixed spaces \(V_{+-},V_{-+}\), since it contains the full top state, misses the bottom, and has no middle intersection with either coordinate summand separately.

For either complementary spectator \(z\), the actual independent pairing \(\langle P_{ab},B_z\rangle=0\) implies \(T\) takes the \(z+\) upper half of the input mixed space onto the corresponding upper half of the output. Indeed the \(++\) part already contributes half the necessary intersection rank, and projection of the graph part to its input bounds the remaining intersection rank by the other half. Equality forces upper-half preservation; apply the same to the second spectator. In particular, on each fixed spectator word the induced diagonal block of the graph map is invertible. One can define this block canonically as the quotient of the upper coordinate orthant by the sum of the strictly higher orthants. This reasoning does not require reduction of either lower complement.

Now consider an *independent* split \(C\) of the complementary edge, in either orientation or bias. It is diagonal with literal center coefficients in the two spectator bits and its residual has conditional mean zero on each full physical word. Thus pure parity corners \(++\) and \(--\) contribute opposite equal total \(C\)-weights. In the mixed graph, split the input \(C\) filtration with the pullback under \(T\) of the output \(C\) filtration. For paired grades \(u_j,v_j\), the upper parity graph receives the smaller grade and the remaining coordinate gets the larger grade in the actual two-flag comparison. The pairing is therefore exactly
\[
              -\frac1n\sum_j |u_j-v_j| .
\]
Here the rank \(n\) includes whatever common coefficient and fill multiplicities are used. Independence of the physical split and parity forces this number to be zero. Consequently \(T\) intertwines the actual \(C\) filtrations. Because \(C\) is also diagonal on the original spectator word slots, restricted quotients of the spectator upper orthants intertwine the induced flags as well. It follows that **the \(C\) spectra across the two parity-middle physical states must agree inside each fixed spectator word**, not only after a global reallocation of rows.

## 2. Explicit fixed-chart gap and the one-arc capacity barrier

In the displayed all-six chart the target cell of site 2 is \(1101\). Take \(P_{34}\) and \(C_{12,2}^+\); physically their observations are independent. In the parity middle state \(3-,4+\), every packet at site 2 has one \(D_{21}=+2\) target at \(1101\), so \(C_{12,2}^+\) reaches grade \(7/2\) there. The opposite middle state \(3+,4-\) has no such \(D_{21}=+2\) row; all its scores are at most \(5/2\). Thus even without the spectator-zero assumptions the mixed comparison gives
\[
       \langle P_{34},C_{12,2}^+\rangle\le -(s+t)=-.0234 .
\]
This gap follows from a grade unmatched by at least one unit per packet, independently of the invertible graph slope. The pure-corner cancellation is exact.

More generally choose **any** single physical arc per site, moving its indicated bit from \(-\) to \(+\), with magnitude-2 incidence targets and compensators of magnitude at most 1 as in the all-six ledger. If a site's three untouched bit values at its target are not all equal, two of them are opposite. Choose their parity and the complementary split oriented at the moved site, with the remaining spectator as the other endpoint. The fixed spectator sheet contains the \(\pm2\) incidence target values on one parity-middle word and neither on the other. Its center is the same on both, so equality of split spectra is impossible. This uses no extreme global grade and applies regardless of where the smaller compensators are placed.



On the fixed displayed arcs the sheet-spectrum test blocks five out of the six individual pairs: sites 2, 3, 4 give forbidden parity supports \(\{13,34\}\), \(\{12,24\}\), \(\{12,23\}\), respectively. Site 1 has no differing spectator pair on its target. The one remaining support \(14\) is not decided by this test; this is not a parity construction for it.

Therefore extension by all six standalone parities requires that each of the four site arcs have either all-plus or all-minus spectators. With common total triad mass \(\mu\) per site, if there are \(k\) all-plus arcs their targets at \(1111\) occupy mass \(2k\mu\). The \(4-k\) all-minus arcs have sources at \(0000\), occupying \((4-k)\mu\). Each physical word has mass \(1/16\), and \(\min_{0\le k\le4}\max(2k,4-k)=3\). Thus
\[
                          \mu\le 1/48 .
\]
This capacity bound is sharp as a capacity calculation, not as a parity realization theorem. A hypothetical relocation of our displayed single arcs cannot change that bound.

## 3. Retuning even-amplitude populations is insufficient

Allow any finite mixture of ordinary or rich statuses, arbitrary number of packet families and arbitrary real even target amplitude \(a_r\) in each, subject to the same raw score and even three-row template of the all-six proof, with its source-in-the-middle grade lane on every nontrivial shear packet. This is what keeps the both-sign-change comparison raw and bounds a one-sign-change loss by a source-to-low transposition. Use common site masses \(m_r\) with \(\sum m_r=\mu>0\), and set \(q=\sum m_r a_r\), \(D=\sum m_r a_r^2\). The one-site centered \(E\) variance is \(G=6D-16q^2\). An edge receives two such site contributions, so its one-sign-change raw covariance requires a loss \(2\Delta+4G\) against its both-sign-change companion, which remains raw. The maximal available loss is
\[
 X=\sum_r m_r(2p+3a_r-8q)^2
\]
because no source-to-low status transfer rescales its grade and the transposition swaps at most the full row multiplicity. Cauchy \(D\ge q^2/\mu\) and completing a square give
\[
\begin{split}
 X-4G
   &=4\mu p^2+(12-32\mu)pq+(16+64\mu)q^2-15D\\
   &\le p^2\,\frac{32\mu}{5+8\mu},
\end{split}
\]
in the range \(\mu\le1/48\), with a positive completing-square denominator \(15/\mu-16-64\mu\). This expression is increasing in \(\mu\), and at \(1/48\) the upper bound is \(4p^2/31<2\Delta\), equivalently \(p>62/153\). More quantitatively, in the relevant small-parameter range the necessary \(\mu\) is at least \(5(5p-2)/(8(2-3p))>.022503\), strictly above \(1/48\). The [exact checker](../../computations/check_all_six_one_arc_parity_boundary.py) certifies the entropy inequalities by rational series, the physical fixed-gap witness and the completion identity.

We have therefore blocked standalone parity closure in this **one-arc even family**, not just the first selection of word arcs or parameter values. Splitting a site's reserve among several physical arcs may place magnitude-2 spectra on both required parity-middle words: for example a permutation-invariant distribution over targets having exactly one other \(+\) gives enough word capacity. That observation only addresses this capacity calculation. The stronger own-edge test below still rules out that proposed fix as a standalone-parity chart.


## 4. Stronger own-edge test: multiple arcs alone do not escape

There is a stronger obstruction that uses the *own* parity \(P_{ij}\) against the four singleton flags of edge \(\{i,j\}\). It **does not require spectator independence or any one-arc assumption**. Assume again the literal fixed-bit construction, with each edge singleton changed only by the displayed upward graph shears at its two endpoints, and with the same raw score decomposition. Allow an arbitrary number of physical arcs moving a site from \(-\) to \(+\). Keep the defining support rule: magnitude-2 incidences \(D_{ij}\) lie on their own moved-site target rows, and all other compensators have magnitude at most 1.

The physical table of \((U_{ij}^{\sigma,\tau},P_{ij})\) is identical up to relabeling to the table of that singleton with either own literal bit: its quarter event selects one side of a balanced binary partition. Hence the required covariance is \(p\). The forced middle-graph parity is graded for the actual literal joint \(J=B_i+B_j\). Taking associated grades of all cuts of an actual singleton over the cut filtration of \(J\) restores the raw singleton: each of its shears strictly increases the \(J\)-grade, and the raw basis already splits \(J\). For any two subspaces the associated grade of their intersection embeds into the intersection of their associated grades. Thus the layer-cake comparison against a flag already graded over \(J\) can only increase under this replacement. In particular
\[
    \langle U_{ij}^{\sigma,\tau},P_{ij}\rangle
      \ \le\ \langle U_{ij}^{\sigma,\tau,\rm raw},P_{ij}\rangle
      \ =\ p-\frac1n\sum_d |u_d-v_d|.
\]
Here \(u_d,v_d\) are the mixed grade matches along the actual parity graph \(T\). For the equality, the pure parity corners contribute exactly \(p\): the term \(pJ\) contributes \(p\), and their other-score difference is half its pairing with \(J\), which is zero. In the mixed part apply the same min/max graph evaluation as above. This proof uses just the upper \(J\) filtration, not that the sheared singleton reduces its complementary decomposition.

It follows that exact target comparison for **each** of the four labels forces \(T\) to intertwine its raw singleton filtration. All four raw grades share the original scalar bases in the source and destination mixed spaces. A nonzero matrix entry of \(T\) from one such row to another therefore satisfies the four inequalities
\[
  \Delta E+2p(\sigma\Delta D_{ij}+\tau\Delta D_{ji})
                 +\sigma\tau f\Delta F\ \ge\ 0 .
\]
Summing forces \(\Delta E\ge0\). The same is true of \(T^{-1}\), so the induced map on the associated \(E\)-slots is an isomorphism. At a nonzero entry of this induced map the four inequalities sum to zero and hence each is equality. Walsh inversion gives \(\Delta D_{ij}=\Delta D_{ji}=0\) (and \(\Delta F=0\) when \(f\ne0\)). Thus the mixed parity spaces must have **the same incidence-spectrum counts**, regardless of any attempts to match different score or spectator sheets.

But a target of site \(i\) with neighbor \(j=-\) lies in the \(i+,j-\) mixed space and contributes \(\pm2\) to \(D_{ij}\); the other mixed space \(i-,j+\) never has that magnitude in \(D_{ij}\). Hence \(P_{ij}\) is impossible if any such target is used, or symmetrically if any site-\(j\) target has \(i=-\). In the fixed displayed six-edge atlas this stronger criterion rules out **all six** standalone parity names (including \(14\), which was undecided by the independent-split test). If all six parities are required at once every moved-bit target row must be in \(1111\). Equal mass \(\mu\) per site then needs \(8\mu\le1/16\), i.e. \(\mu\le1/128\), in still stronger conflict with the even-carrier calibration bound. So redistributing each site's reserves among several physical arcs, although it evades the earlier independent-split capacity argument, does not by itself evade the own-edge singleton test. Architectures with non-upward grading changes, relocated magnitude-2 compensators, different residual extraction or parity marks not pinned by the literal own bit/joint equalities remain outside this result.


## 5. A uniform quantitative failure on the fixed ledger

For each of the six parity supports, choose an endpoint \(i\) whose displayed arc has the other endpoint \(j\) at \(-\). The full mass \(\mu=s+t=.0234\) of its incidence packets then lies, at their targets, in just one mixed half for \(P_{ij}\). Its normalized \(D_{ij}^2\) mass there is at least \(8\mu\), while the opposite half can receive at most \(1/4-8\mu\) from all remaining compensators. Thus the mixed-half normalized second moments differ by at least \(16\mu-1/4= .1244\).

For a middle graph \(T\), compare the raw flags \(U_\ell^L\) with the pulled-back raw flags \(U_\ell^R\) on a single mixed space; superscripts designate its source and destination. Let \(\delta_\ell=n^{-1}\sum|u_d-v_d|\) be the raw parity loss of each of the four labels. Use the rank \(1/n\) per dimension normalized on the full chart (each mixed space itself has rank \(1/4\)). The pair-grid \(L^2\) metric on flags is CAT(0) by [Cornut, Proposition 2.6](https://www.numdam.org/articles/10.5802/cml.49/); its midpoint is the average in any common pair grid. Here the filtered space is the finite modular lattice of subspaces of the mixed vector space, with rescaled dimension rank. The elementary CAT(0) midpoint bound is the sum of half the two endpoint distances, by applying geodesic convexity twice with one endpoint fixed.

On each half, let \(A_+\) and \(A_-\) be the midpoints of the two \(U\)'s of each fixed \(i\)-sign. Their literal scores are \(E+2pD_{ij}\) and \(E-2pD_{ij}\); their common midpoint is \(E\). Only positive midpoint operations are used, so the possible nonuniqueness of a negated filtration plays no role. The normalized squared-norm contrast
\[
    \left|\Delta\bigl(\|A_+\|^2+\|A_-\|^2-2\|E\|^2\bigr)\right|
        =8p^2\left|\Delta\|D_{ij}\|^2\right|
        \ \ge\ 8p^2(16\mu-1/4) > .1637
\]
uses \(\Delta\) for the difference of the two mixed-half readings in this display. In this **fixed ledger**, scores of \(E\), each \(A_\pm\), and each raw \(U_\ell\) on mixed halves have absolute values less than \(1/2,21/10,5/2\), respectively. For example \(|E|\le2\max(a,b)+8q<.472\), and the two edge incidence axes are never both nonzero on a row, so \(|2p(\sigma D_{ij}+\tau D_{ji})|\le4p\); also \(f<.4\). Their normalized norms are at most half the respective score bounds. By \(|\|X\|^2-\|Y\|^2|\le(\|X\|+\|Y\|)d(X,Y)\) and the midpoint bounds, the contrast is at most \(1.3\sum_\ell d(U_\ell^L,U_\ell^R)\). Since each per-coordinate grade difference is at most 5, each distance squared is at most \(5\delta_\ell\). Therefore, if \(\delta=\max_\ell \delta_\ell\),
\[
     8p^2(16\mu-1/4)\le 5.2\sqrt{5\delta},\qquad
     \delta\ge\frac{\bigl(8p^2(16\mu-1/4)\bigr)^2}{5(5.2)^2}
                    >\frac1{5100}.
\]
The actual parity defect \(p-\langle U_\ell,P_{ij}\rangle\) is at least the raw loss. Thus each candidate parity with the **exact** pinned own-bit/joint readings misses at least one of its four singleton comparisons by more than \(1/5100\). No claim concerning approximate pinning of the parity itself is made.
