# A positive ordinary-payload mass is also necessary for the three-parity star

Use the ordinary nonzero-E insertion model of the [path payload theorem](path-parity-payload-threshold.md), keeping active packets disjoint and untouched, and now request the three tested parities of a star (one center, three leaves). The equal-site assumption is not needed. There is no repair if the ordinary insertion support mass is at most \(1/300000\). This bound is conservative; its purpose is uniform stability against arbitrarily large even amplitudes and residual compensators on tiny support, not the optimal star threshold. The active-overlap model is not included in this star addendum.

Use each nonzero signed amplitude bin separately. Write \(T\) for the total absolute target mixed-swap imbalance, \(S_0\) for the total absolute source equal-corner imbalance, including all words and tested edges in that bin. As in the path certificate, an ordinary erroneous row with raw \(h=H_i+H_j\) contributes either target defect at amplitude \(-h\), with half row weight, or source defect at amplitude \(h/2\), with full row weight, never both for one tested edge. For \(\epsilon<1/64\) the median argument still gives common \(q\).

## Correct an approximate star bin by enlargement

First replace each target population by the **maximum** in its target-swap orbit, creating a larger symmetric table. For a leaf orbit the graph is a singleton or a two-state swap. For the center at fixed weight, the swap graph is a singleton, a three-leaf star, or a six-cycle. Root a spanning tree at a vertex of maximal population (for the six-cycle use balanced three- and two-vertex branches). The mass added on each orbit is at most three times the sum of absolute edge discrepancies, by summing the root-to-vertex paths (each edge occurs at most three times). Thus the added target mass \(R_t\) is at most \(3T\). A leaf mixed-orbit addition affects no source balance, because it is mixed on its only tested edge. A center row affects precisely the source balances whose leaf agrees with its sign. Charge a center addition with weight one plus this number. In a weight-one or weight-three center star the hub has weight 1 and the three leaves weight 3; the heaviest rooted branch has weight 7. At weight two all vertices have weight 2 and the balanced cycle tree has maximum branch weight 6. Thus the total of target additions plus induced source discrepancies is at most \(7T_c+T_l\), for center and leaf portions of \(T\).

For each leaf and fixed outside word, change its same-sign target masses only by adding to whichever of \(++\) or \(--\) is deficient until their difference matches the enlarged center's \(c_{s+2}-c_s\), as required in the original star ray proof. Equations for different leaves/outside words act on disjoint stocks and do not change the enlarged orbit identities. This adds at most the new total source discrepancy. The final table \(x'\ge x\) satisfies all exact star equations and has extra mass
\(R\le7T_c+T_l+S_0\).
It may exceed physical capacity by the priced extra mass; it is **not** used as an actual enlarged lattice.

## Avoid charging fictitious rows to the amplitude second moment

The exact 31-ray star certificate gives \(b(x')^2\le m(x')\,u^\top x'\) for its total directional phase \(b\), mass \(m\) and old capacity prices \(u\), whose largest individual row price is \(11/5\). Since \(m'=m+R\) and \(|b-b'|\le R\),
\[
 |b(x)|\le\sqrt{m\,u^\top x'}+\tfrac52 R.
\]
Indeed the change \(\sqrt{m' u^\top x'}-\sqrt{m u^\top x'}\) is bounded by \(\sqrt{11/5}\,R<(3/2)R\). This inequality leaves **only actual mass** in the amplitude moment. The price increase is at most \((11/5)R\).

A payload row contributes at most \(7/2\) units of \(R\) per incident parity equation (center target \(7/2\), leaf target \(1/2\), source at most 1), hence summed \(R\le(21/2)\epsilon\). In amplitude-weighted phase error, per tested edge its contribution is at most \((35/4)|h|\), by the factor \(5/2\) above and the conversion either \(7|h|/2\) or \(|h|/2\). The squared edge price sum is at most \(3(35/4)^2\). Cauchy as in the path argument, then absorbing the true ordinary even variance penalty on old calibration, gives effective phase cap
\[
 \Gamma_{\rm eff}\le \frac3{160}
             +\left(\frac{11}{5}\frac{21}{8}+\frac{45}{16}\,3(35/4)^2\right)\epsilon .
\]
The even-loss cap evaluated at \(\epsilon=1/300000\) is still strictly below \(2\Delta/p^2\), verified by the rational entropy box. Thus even allowing arbitrary insertion amplitude cannot remove the obstruction at arbitrarily small mass. The solver-free companion reruns the base exact star ray proof and checks this last strict endpoint.

