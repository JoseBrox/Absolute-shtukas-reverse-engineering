# Sharp maximum three standalone parities for the signed-direction even-incidence family

The [literal 210-mark triangle](full-six-overlapping-parity-triangle.md) realizes three **overlapping** standalone parity names on the same all-six both-orientation atlas by using both upward packets and their reverse duals. Three is the **maximum** in the signed-direction even-incidence family: no four physical pair parities can coexist while retaining the old singleton comparisons. Allow unequal site masses, zero or signed amplitudes, arbitrary many arcs, and targets in the mixed sectors. This strengthens the [all-six signed-direction cap](signed-direction-all-six-parity-cap.md), which remains a sharper numerical bound for the complete support. It is not a no-go outside the stipulated magnitude-2 incidence support, disjoint packet geometry or source/target-level flag templates.

## Source constraints and the phase gauge

The signed-direction theorem's first argument applies edge by edge. For any parity support edge \(ij\), literal bit/joint rigidity gives the balanced middle graph. Grading the actual singleton flags over the literal own joint restores the raw flags for both up and reverse-dual packets. Equality of all four required comparisons then makes the graph intertwine the four raw filtrations. Independence from the two complementary literal bits retains invertible diagonal blocks in each fixed spectator word. Averaging and Walsh extracting therefore matches the joint \(E_i+E_j,D_{ij},D_{ji}\) grade populations there. The majority-median argument after removing own magnitude-2 targets gives \(q_i=q_j\) even with reverse moves and unequal site masses. Any four-edge graph on these sites is connected, so a common \(q\) applies.

Fix a nonzero even amplitude \(a\), and write \(n_i(w)\) for mover \(i\)'s packet mass at amplitude \(a\) targeting word \(w\). For any required edge \(ij\) there are two exact necessary linear identities:

1. If \(w_i,w_j\) are opposite, swapping them preserves \(n_i(w)\), by the matching of \(\pm2\) incidence rows and their \(E\) grades. The centre part of \(E_i+E_j\) cancels at those mixed words, leaving target contribution \(-a\).
2. At a fixed spectator word, let \(w_+,w_-\) have both \(i,j\) plus or both minus. Then
\[
      n_i(w_+)-n_j(w_+)=n_i(w_-)-n_j(w_-).
\]
Indeed remove all magnitude-2 own target rows in the two parity middle spaces. A nonzero grade \(2a\) then counts only own sources of either mover. The \(i+,j-\) sources reach either \(w_-\) via \(i\) or \(w_+\) via \(j\), and the other middle swaps the two roles. The corresponding exact source population identity is the displayed one. This works for signed amplitudes; zero-amplitude packets are not classified by this step and need not be.

Let \(C_i\) be the closed neighborhood of \(i\) in the parity support graph. The mixed swap identities make \(n_i\) constant on each orbit of a fixed outside word and a fixed plus count inside \(C_i\). They also identify \(\sum_w B_j(w)n_i(w)\) with \(\sum_w B_i(w)n_i(w)\) for \(j\in C_i\). Write \(S_i=\sum_w B_i(w)n_i(w)\). On a support edge, the two mixed word contributions to \(S_i\) cancel by mixed equality, so the equal-corner source identity gives \(S_i=S_j\). Thus all \(S_i\) agree. In a four-edge support, the sum of the four closed degrees is 12. The **gauged phase**
\[
        g_i(w)=\tfrac13\sum_{j\in C_i}B_j(w)
\]
consequently has the same total directional functional as the true phase:
\[
       \sum_{i,w}g_i(w)n_i(w)=\sum_i S_i .
\]
Do this at each nonzero amplitude. Cauchy, then averaging the four sites, gives \(q^2\le\bar D\,\gamma\), where \(\bar D\) is mean even amplitude second moment and
\[
             \gamma=\tfrac14\sum_{a\ne0}\sum_{i,w} g_i(w)^2 n_i(w).
\]
Thus the word-capacity problem is a finite weighted bound on the nonzero populations; zero packets cannot help it.

## The two four-edge graphs

The only four-edge supports on four vertices are the cycle and a triangle with one leaf (the paw). Write \(E\) for total packet mass targeting the two globally extreme words and \(\mu_i\) for total mover mass. Always \(E\le1/16\) (two target rows per packet) and \(\mu_i\le3/128\) by the perpendicular-plane incidence Gram trace. Each bound below applies first at fixed nonzero amplitude and then adds.

**Cycle.** Every closed neighborhood has three vertices. A globally extreme word or a nonglobal homogeneous neighborhood has \(g_i^2=1\); all other words have \(g_i^2=1/9\). Let \(H\) be the total mass on nonglobal homogeneous neighborhoods and \(L\) the rest after removing \(E\) and \(H\). For an ordered tested edge \(i,j\), assign the complement vertex opposite \(i\) a minus sign and the complement vertex opposite \(j\) a plus sign in the equal-corner identity. This equates two high nonglobal per-word masses to two low per-word masses: the \(i\)-neighborhood all-plus/outside-minus and \(j\)-neighborhood all-minus/outside-plus equal respectively summed to the \(j\) weight-two/outside-plus and \(i\) weight-one/outside-minus masses. Summing over the eight ordered edges yields \(H\le L/3\), since each selected low orbit has three words. Thus
\[
 \sum_{i,w}g_i(w)^2n_i(w)=E+H+L/9\le \tfrac23 E+\tfrac13\sum_i \mu_i,
 \qquad \gamma\le7/384 .
\]

**Paw.** Label triangle noncenters 0,1, center 2 and leaf 3. At each noncenter let \(H_i\) be the two nonglobal homogeneous-closed-triangle orbit masses; let \(L_i\) be the sum of its four mixed closed-triangle per-word masses (actual mass \(3L_i\)). On each noncenter–center edge, take the other triangle bit and the leaf bit opposite in the two possible ways in the source identity. If the other triangle bit is plus and the leaf minus, it gives
\(H_i^+=n_i(h=1,\text{leaf }-)+n_2(h=3)-n_2(h=1)\).
For the opposite spectator signs it gives
\(H_i^-=n_i(h=2,\text{leaf }+)+n_2(h=1)-n_2(h=3)\).
Adding yields \(H_i\le L_i\).

Let \(E_2,E_3\) be the masses of center and leaf on the two globally extreme words. For the center–leaf edge, fix both other triangle vertices plus, then both minus. The equal-corner identities give \(E_2-E_3\le2n_2(h=2)\). The gauge squared grades are \(1,1/9\) at the noncenters; \(16/9,4/9,0\) at the center (weight \(0/4,1/3,2\) respectively); and \(4/9,0\) at the leaf. Relative to
\[
      \tfrac23 E+\tfrac13(\mu_0+\mu_1)+\tfrac49(\mu_2+\mu_3),
\]
the total gauge cost excess is bounded by
\(\frac23[H_0-L_0+H_1-L_1+E_2-E_3-4n_2(h=2)]\), hence nonpositive. With the same capacities this gives \(\gamma\le5/256\). The companion program also verifies both estimates through a separate exact rational rowspace gauge and finite capacity dual; no LP solver is needed to check the certificates.

## Loss calibration

Sum the directed one-sign-change tests over the **four-site old edge chart**; it is still the full six physical edge list regardless of which parity names are proposed. With \(\Delta=p(5p-2)\) and \(G_i=6D_i-16q^2\), the required mean of \(X_i-4G_i\) is at least \(2\Delta\), where \(X_i=\sum m(2p+3\,\text{direction}\,a-8q)^2\). Each gap is the appropriate source-to-low or high-to-source gap of that direction, and bounds its same-orientation loss. Completing the square with \(\bar D\ge q^2/\gamma\) and \(\bar\mu\le3/128\) gives the normalized loss cap divided by \(p^2\)
\[
       4\bar\mu+\frac{(12-32\bar\mu)^2}{4(15/\gamma-16-64\bar\mu)}.
\]
It increases in each argument on the parameter region (before optimization the coefficient of \(\bar\mu\) is \(4(p-4q)^2\)). The cycle cap is \(60/451\); the paw cap is \(204/1501\). Both are below \(2\Delta/p^2\), with normalized covariance loss gap \(>.00051\) even in the weaker paw case. Any larger parity support contains a four-edge support of one of these two types, so is excluded as well. The triangle construction attains maximum **count three** within this family; it does not assert all support shapes of size three are attainable. Independently, permitting only upward packets gives the smaller sharp matching capacity from the disjoint-parity proof.

Run `python scattering-check/check_signed_direction_max_three_parities.py` for the exact capacity duals, gauges and strict entropy interval gap.


[Exact checker](../../computations/check_signed_direction_max_three_parities.py).
