# A quantitative payload threshold for three path parities

The [exact signed-direction classification](signed-direction-parity-support-classification.md) forbids three standalone parity names forming a path in the old literal full-six even-incidence template. This note allows **arbitrary nonzero raw even scores on a small set of ordinary (non-packet) rows**, including nonzero payload on arbitrary magnitude-2 or larger incidence compensators. It still rules out the path unless the common normalized affected row mass
\[
                       \epsilon>1/6750\approx .00014815 .
\]
This is a necessary threshold, not a construction or an assertion that the threshold is optimal. At base rank 60000 it means at least nine exceptional row slots if the payload is replicated through all independent coefficient/fill copies. Refined per-row weights below can give a stronger bound for a particular support.

## Model and first necessary comparisons

Retain the four literal bit marks, old six-edge singleton comparability and norms, incidence \(I_{12}/4\), and the disjoint even packet system of the signed-direction theorem, including actual upward or reverse-dual unit graph flags, the middle source-grade lane, their original \(D\)-support on active rows, and all-old moment comparison values. Let \(H_i\) be an arbitrary centered **ordinary-row** even insertion at site \(i\), orthogonal to the four literal bit scores. There is no magnitude cap, and different \(H_i\)'s may correlate; their union of nonzero supports has mass \(\epsilon\). They vanish everywhere on elementary packets, so they do not directly change a swap gap. Ordinary residual compensators of any magnitude are allowed subject to the old Gram. Exact old norms and the full singleton sign quartets are retained, with the usual signed residual and filler extraction (averaging the quartet eliminates any allowed insertion–sign cross terms).

Request \(P_{01},P_{02},P_{13}\), the three-edge path. For each required edge \(ij\), the old own-singleton equality and literal bit/joint conditions force the usual two-level parity graph. The associated-literal-joint comparison restores raws for either physical packet direction, forcing its graph to identify the four raw-grade filtrations. In each fixed complementary word the invertible diagonal block (forced by the two literal spectator independences) identifies the joint \(E_i+E_j,D_{ij},D_{ji}\) spectra. Here \(E_i\) includes \(H_i\). Remove all rows with either tested incidence of magnitude at least two; at most \(1/8\) of the total rank is removed, so each mixed half retains mass at least \(1/8\). Raw active source mass there is at most \(3/64\), and additional ordinary insertion mass at most \(\epsilon\); for \(\epsilon<1/64\) these together are less than half the retained mass. Thus the background grades \(\pm4(q_i-q_j)\) are the two matched strict medians; \(q_i=q_j\). The three support edges are connected, so \(q\) is common. Cases \(\epsilon\ge1/64\) trivially exceed the claimed threshold.

For each nonzero signed amplitude \(a\), let \(x_{i,w}(a)\) be its site-\(i\) packet mass targeting word \(w\). Form the three balance rows \(K\) for each parity edge and each fixed spectator word: the two individual mover differences \(x_i(m_1)-x_i(m_2),x_j(m_1)-x_j(m_2)\) on the two tested mixed words, and the source row \(x_i(w_+)-x_j(w_+)-x_i(w_-)+x_j(w_-)\) on the two equal-tested words. Write \(\eta(a)=Kx(a)\). Without insertion \(\eta=0\). With insertion its only sources are **fake** target/source grades on ordinary rows: in a given tested mixed row, a raw \(h=H_i+H_j\ne0\) and exact absolute incidence type \((2,0)\) or \((0,2)\) contributes a possible target imbalance of half that row's mass at amplitude \(a=-h\); a type \((0,0)\) can contribute a source imbalance of its full mass at \(a=h/2\). These types are mutually exclusive; other types do not enter these counts. Both target and source ground truths have identical raw amplitudes on their own retained incidence types. The graph spectrum equality gives exactly these signed balance errors, no matter how it mixes ordinary rows or registers.

## Solver-free phase and error prices

For the path use phase gauge \(g_i(w)=\frac25\sum_{k\in C_i}B_k(w)\), where \(C_i\) is the closed neighborhood in the requested parity path; the true phase is \(r_i(w)=B_i(w)\). The companion integer checker verifies \(r-g=K^\top y\) and \(g^2\le C^\top u+K^\top z\) coordinatewise, with \(C\) the same nonnegative word/site target-capacity matrix and \(u\ge0\). Its capacity price divided by four is \(\Gamma_0=33/1600\). These are exact rational certificates; no LP or approximation is used by the checker.

For a possible erroneous row type and parity edge let \(c\) be \(|y|\) divided by 2 for either type, and let \(d\) be \(|z|/2\) for a target type or \(|z|\) for a source type. Indeed the phase weights use \(a\): the target term is \(a/2=-h/2\) and the source term \(a=h/2\). Uniformly the squared \(c\)'s across the edges affecting a physical row sum to at most \(33/50\), and the sum of the \(d\)'s divided by four is at most \(6/25\). The checker verifies these maxima over sixteen words and the allowed type choices. A more localized statement uses
\[
 A=\tfrac14\int_{\text{insertion rows}}\sum_e d_e,\qquad
 B=\int_{\text{insertion rows}}\sum_e c_e^2 .
\]
Then \(A\le (6/25)\epsilon\), \(B\le(33/50)\epsilon\). Both coordinates of the budget include rows with nonzero raw payload only; zero-amplitude indistinguishable targets do not enter the phase.

Let \(\bar D\) be the average active amplitude second moment and \(V_*=\frac13\sum_{i<j}\|H_i+H_j\|^2\), over all six physical edges. The true common phase is \(q=\frac14\sum_a a\,r^\top x(a)\). Weighted Cauchy on the gauge, then on the error paired with \(H_i+H_j\) across actual insertion rows, gives
\[
 |q|\le \sqrt{\bar D(\Gamma_0+A)}+\tfrac14\sqrt{3B V_*}
 \quad\Longrightarrow\quad
 q^2\le (15\bar D+V_*)\big((\Gamma_0+A)/15+3B/16\big).
\]
In particular the effective phase parameter is at most
\(\Gamma_{\rm eff}=\Gamma_0+A+45B/16
 \le 33/1600+(1677/800)\epsilon\).
This uses the actual tail variance \(V_*\), not a bound on individual insertion amplitudes.

## Why extra variance cannot buy a smaller insertion

Between packets \(H_i\) is orthogonal to the original centered even scores (disjoint raw supports and literal bit orthogonality). On edge \(ij\), averaging the one-sign-change raw comparisons over the two unaffected sign choices, and averaging the norms over its quartet, gives an extra required loss \(2\|H_i+H_j\|^2\) beyond \(2\Delta+2(G_i+G_j)\). Orthogonality of insertion to the incidence axes or to scalar filler is unnecessary for this averaging: all such signed linear terms cancel. Opposite-both comparisons retain the old rank permutation. Since the actual status losses occur only on active packets, the same \(X_i\) bounds them. Summing all twelve directed edge tests yields
\[
     \overline{X_i-4G_i}\ \ge\ 2\Delta+V_* .
\]
The old left-hand expression minus \(V_*\) is
\[
 4\bar\mu p^2+(12-32\bar\mu)pq+(16+64\bar\mu)q^2-(15\bar D+V_*).
\]
Use the preceding Cauchy bound, complete the square in \(q\), and note \(\bar\mu\le3/128\). For \(\epsilon\le1/6750\) the denominator is positive; the resulting loss cap divided by \(p^2\) at that boundary is strictly below \(2\Delta/p^2\), by the exact rational entropy certificate. Thus even unbounded payload amplitudes on smaller ordinary support cannot repair the three parity names while retaining these old flags.

This does not cover overlap of active packet axes (where an ordinary-row variance penalty need not apply), insertions that themselves alter active status gaps, or changing the old literal/site scores. Run `python scattering-check/check_path_parity_payload_threshold.py` for the exact prices and strict endpoint inequality.

