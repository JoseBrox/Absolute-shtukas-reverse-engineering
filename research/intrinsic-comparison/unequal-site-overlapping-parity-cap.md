# Overlapping parity names with unequal sites: an exact quantitative no-go

The [224-mark construction](full-six-disjoint-parity-products.md) realizes a disjoint pair of standalone parities on the full-six literal atlas. Two overlapping names cannot be added in the upward rotating-minority incidence family considered below, even when **each site has unequal total packet mass, arbitrary finite real even amplitudes (positive, zero or negative), and arbitrarily many arcs**. The proof independently confirms the associated-grade and even-lane estimates of [the original parity boundary](all-six-one-arc-parity-boundary.md), but uses a joint capacity constraint, a recovered common centering, and three-site convex aggregation. The final normalized loss gap is \(>.00051\).

## Precise scope

Keep literal coordinate flags, disjoint upward elementary packets (source goes from minus to plus at exactly its site), old unit and rich-status graph shears modifying source by low target, and on every active packet source grade between its two targets. At a moved site's targets put the three incidences at magnitude 2 with exactly one minority sign up to simultaneous sign reversal (frequencies may vary). Elsewhere those incidence compensators are of magnitude at most 1; the old conditional incidence Gram is \(I_{12}/4\). Each site \(i\) may have arbitrary total mass \(\mu_i\), families of weights \(m_{i,r}\) and arbitrary even amplitudes \(a_{i,r}\); set \(q_i=\sum m_{i,r}a_{i,r}\), \(D_i=\sum m_{i,r}a_{i,r}^2\), \(\nu_i=\sum_{a_{i,r}\ne0}m_{i,r}\). Its centered \(E_i\) comes from source \(2a_{i,r}\), targets \(-a_{i,r}\), plus \(4q_i B_i\). Each old singleton on \(ij\) retains raw projection \(p(B_i+B_j)\), its signed incidence extraction and sign filler with variance chosen to preserve its old norm \(2p\). This is not a theorem about nonupward shears, relocated magnitude-2 residuals, overlapping elementary packet supports, or arbitrary other extra coordinates.

## Matching of source grades recovers the common centering

At any required standalone parity \(P_{ij}\), the graded-over-\(B_i+B_j\) upper graph is forced by the actual own-bit/joint compares. The associated-grade bound against the actual four upward singleton flags forces equality in the graph pairing of all four raw flags. As in the original boundary, in each fixed spectator-word diagonal block the graph must intertwine all four raw score filtrations. Intersections with the two literal spectator high spaces give all these diagonal blocks invertible, even without lower-complement reduction. Averaging the four score inequalities and using the inverse gives an identification of associated \(E_i+E_j\) layers; on these layers Walsh inversion also identifies the two incidences. No mover target of either endpoint can therefore lie in its own parity middle: the \(\pm2\) incidence would occur in only one of the two mixed branches. All target words of site \(i\) have \(j=+\), and conversely.

Although \(q_i\) and \(q_j\) were initially allowed to differ, the two mixed spaces of total mass \(1/4\) each have background grades \(4(q_i-q_j)\) and \(4(q_j-q_i)\) for \(E_i+E_j\). All exceptions to these are raw source contributions of one site, confined to a mass \(\mu_i\) or \(\mu_j\). Each \(\mu_i\le 3/128\): project the three moved-site incidence axes onto their all-ones-perpendicular plane. At each target its squared projected incidence is \(4(3-1/3)=32/3\), so the two targets per packet give projected trace \((64/3)\mu_i\), at most the total \(I_3/4\) trace \(1/2\). Thus the background grade is the strict-majority median in each mixed space. The exact spectral matching forces their medians equal, hence \(q_i=q_j\). Now both mixed background grades are zero; in each fixed spectator word the nonzero \(E_i+E_j\) multiplicity is exactly the number of nonzero-amplitude source rows of the appropriate site. Matching transfers the complete signed nonzero population on each physical spectator word, and in particular \(\nu_i=\nu_j\).

If two parity names are \(ij,ik\), put \(q=q_i=q_j=q_k\) and \(\nu=\nu_i=\nu_j=\nu_k\). All \(\mu_i\) central-site packets have targets on words with the three bits \(i,j,k\) positive, and nonzero-sector source transfer forces both neighbors' \(\nu\) packets onto those same two words. As packets are disjoint, **joint** capacity is \(\mu_i+2\nu\le1/16\). Also \(\mu_i,\mu_j,\mu_k\ge\nu\) and each at most \(M=3/128\), so \(\nu\le1/48\).

## Aggregate even-lane loss cap

Let \(\Delta=p(5p-2)\) and \(G_i=6D_i-16q^2\) be the centered \(E_i\) variance on this triple. The raw opposite-both singleton comparison is still \(2p-4p^2\), with no shear loss. The one-sign-change comparison of an edge \(ij\), when only mover \(i\)'s common-orientation packet can lose, requires loss \(2\Delta+2(G_i+G_j)\). Indeed its raw comparison is \(6p^2-2p+2(G_i+G_j)\), from the unchanged two incidence norms and the filler determined by the singleton norm. The available mover loss is at most
\[
 X_i=\sum_r m_{i,r}(2p+3a_{i,r}-8q)^2 .
\]
These are the same necessary swap comparisons as in the old even lane, now with no common-site variance hypothesis. Summing the six directed tests on the three edges gives mean \(X_i-4G_i\ge2\Delta\) over the triple.

For \(\nu>0\), Cauchy gives \(D_i\ge q^2/\nu\). With \(\bar\mu=(\mu_i+\mu_j+\mu_k)/3\), complete the square in \(q\). The bound for this mean divided by \(p^2\) is
\[
 H(\bar\mu,\nu)=4\bar\mu+
 \frac{(12-32\bar\mu)^2}{4(15/\nu-16-64\bar\mu)}.
\]
The denominator is positive throughout. For \(\nu=0\) the cap is \(4M\) directly. For fixed \(\bar\mu\) this bound increases with \(\nu\), and for fixed \(\nu\) it increases with \(\bar\mu\): before optimizing \(q\) the coefficient of \(\bar\mu\) is \(4(p-4q)^2\ge0\). Joint capacity bounds
\[
 \bar\mu\le \big(\min(M,\,1/16-2\nu)+2M\big)/3 .
\]
Up to \(\nu=5/256\), the best choice is \(\bar\mu=M\) and the cap increases with \(\nu\). Beyond it substitute the displayed upper bound. The resulting rational function is
\[
 \frac{8192\nu^2-640\nu+105}{16(128\nu^2-55\nu+45)} .
\]
Its derivative has numerator proportional to \(-[24576\nu^2-47360\nu+1535]\), negative throughout \([5/256,1/48]\). The exact maximum is \(204/1501\), attained as a bound at \(M,5/256\). Comparing with the necessary \(2\Delta/p^2\) gives \(p>3002/7403\) for strict failure; the actual entropy value satisfies this, and \(2\Delta-(204/1501)p^2>.00051\) by a rational log-series interval.

Thus even unequal sites and signed/zero amplitudes, with any number of arcs, cannot realize overlapping parity names in this incidence/center/graph family. Two disjoint names remain realizable, as [already constructed](full-six-two-disjoint-standalone-parities.md). This proof does not say they are maximal after abandoning the incidence support or replacing the upward singleton flag geometry.

Run `python scattering-check/check_unequal_site_parity_overlap_cap.py` for the symbolic reductions, rational monotonicity certificate and numerical-gap enclosure.


[Exact checker](../../computations/check_unequal_site_parity_overlap_cap.py).
