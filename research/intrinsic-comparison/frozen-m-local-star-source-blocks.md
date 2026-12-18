# Three genuinely matched Walsh source blocks inside the exact old numerical 207

The [ordinary payload optimum with varying gaps](frozen-m-modulated-payload-optimum.md) can pay for **specific spectral source counterparts**, not just abstract variance. At a farther ordinary retiming \(s=.01885\) we build a single true rich source block that is simultaneously matched in all three hub-edge mixed Walsh graphs. The old numerical 207 comparisons, physical bit cuts, both old split orientations, coordinate carries and primitive status pivots are unchanged. The three local parity flags split on one unimodular basis. This is a declared **local source block**, not three full Walsh parities compatible with every old mark. It pays no other selected source debts or target roles, so the global parity exclusions with their respective hypotheses are not contradicted.

## 1. Calibrated finite rows and ordinary score budget

Use the minimum-to-maximum coordinate order \(0,1,2,3\) and translate the hub arc for mover \(0\) to \(0111\to1111\). Retain the other disjoint physical arcs \(1001\to1101\), \(0100\to0110\), \(1010\to1011\). Moving a positive arc in its unused coordinates leaves its projection and squared moments unchanged because each packet has mean zero and the other coordinates are constant on it. Use the same modulated optimum at \(s=.01885,\ t=.00455\), with zero minority borrowing and opposite majority borrowing; the certificate encloses its stationary modulation in \((.00011241,.00011246)\). Let \(b\) be its exact constant rich amplitude. The payload variance \(h\) lies in \((.00005733845,.00005737318)\). All old comparisons remain exact as long as each site's ordinary payload is centered, literal-bit- and incidence-orthogonal, off the packets, and the four ordinary site scores have disjoint support and squared norm \(h\) each. Scalar fills are independent as before.

Let
\[
       m=23/200000=.000115,\qquad c=1/250=.004.
\]
At hub source \(0111\) select a true unmodulated rich source subblock \(x\) of mass \(m<t/3\). On that block all twelve incidence axes vanish. Its ordinary counterpart for leaf \(j\) is \(y_j\) in the opposite middle word of \(P_{0j}\), with its other two literal coordinates the same. These are \(1011,1101,1110\), respectively. In each of those words reserve unoccupied zero-incidence rank \(m+c\); on the first \(m\) give the ordinary hub \(H_0\) value \(+2b\), and on the remaining \(c\) give value \(-2bm/c\). This centers each physical word exactly. The cost in hub variance is
\[
                12b^2(m+m^2/c)\ \in\ (.00005687960,.00005688094),
\]
strictly below \(h\). Put the remaining \(H_0\) variance on a single equal-mass opposite-sign pair of ordinary zero-incidence blocks of mass \(m\), and construct \(H_1,H_2,H_3\) on three other such disjoint pairs, with amplitudes rescaled to their required variances. Hence all \(H_i\) are orthogonal to each other, literal bits and every \(D_{ij}\), and to every active even score. Their total nonzero support mass is at most \(3(m+c)+8m=.013265<1/64\). Copy the six auxiliary singleton fill signs with each corresponding rank block; they remain independent.

All the base ranks are genuinely integral at \(N=2400000\), before the auxiliary cyclotomic and sign multiplicities. At the two already occupied words the largest target packet population has mass \(2\mu=.0468\), leaving plenty of reserved headroom. The checker performs actual physical rank allocation with all these reservations before placing compensation, and verifies all twelve axis conditional means and \(I_{12}/4\) exactly. Thus concentrating the \(H_i\) does not silently alter the old finite ledger or change any of its numerical singleton or split covariances.

## 2. Matching the true source and the actual local rank flags

For edge \(e=0j\), the two columns \(x,y_j\) are respectively in the \((-,+),(+,-)\) literal middle slots, with all spectators equal. Their \(D_{0j},D_{j0}\) both vanish. The even raw score is \(+2b\) on both, the bit projection \(4q(B_0+B_j)\) vanishes on both, and the scalar fill values are identical. Therefore all four raw singleton labels on that edge give exactly the same grade on \(x,y_j\), including literal coordinate carries. This is equality on real graded blocks of the same rank, not equality of one averaged covariance. The other \(y_k\), \(k\ne j\), are literal \(++\) for the chosen edge; their singleton grades are higher than the common \(x,y_j\) grade by \(2p+8q>0\).

Over \(\mathcal O=\mathbf Z[\zeta_{30}]\), define the literal Walsh high plane on the four-block by
\[
      P_{0j}^{\rm high}=
      \mathcal O(x+y_j)\ \oplus\!
               \bigoplus_{k\ne j}\mathcal O y_k .
\]
This is the actual graph on its two middle blocks, together with the other pure \(++\) blocks, and already gives a common local primitive splitting for all three edges. Indeed
\[
             x+y_1+y_2+y_3,\quad y_1,\quad y_2,\quad y_3
\]
is a unimodular basis, in which the \(j\)-th high plane is the span of every basis block except \(y_j\). With the old true packet's two target blocks included, append both targets to every high plane; both targets are literal \(1111\). Every CP267 source-to-target shear from this actual \(x\) adds a multiple of an included target and preserves every one of the three high planes. In particular transporting from the raw singleton flags to the actual sheared flags does not erase the local spectral counterpart or its primitive relative rank. The relative equality \(x,y_j\) respects both literal complementary spectator cuts, and the appropriate simultaneous splits can be taken after arbitrary coefficient base change. Each local graph map can separately be extended to a graph of the full two equal-rank literal middle cells by assigning arbitrary basis bijections on its remaining rows; this extension has **not** been shown to pass the other global parity/mark comparisons.

Run `python scattering-check/check_frozen_m_star_source_blocks.py` next to the modulated optimum certificate for the exact variance, literal ranks, finite incidence ledger and all three primitive graph pivots.
