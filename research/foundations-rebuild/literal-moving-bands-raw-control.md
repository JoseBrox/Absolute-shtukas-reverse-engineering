# Literal moving bands: fixed coefficient rows detect the regime change

**Pin.** The selected leaves and same-grade repairs are those of [The 7-adic phase of the summed cut near the critical slope](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0af11a9fbbdeef2084f17851fe8ba615caaff4b8/research/foundations-rebuild/the-prime-seven-rate-at-a-critical-endpoint-slope.md), blob `ae57887220183e1c26c35f338da95efbcc91de84`. We compute literal coefficient lattices of the selected leaves before saturation. The [supporting-profile proof](joint-support-on-the-moving-band.md) is separate. This calculation does not determine the full admitted images at 2 or 3.

## Literal common receiving pieces

Write \(V'=V+d/2\), \(d=t_2-t_1\). On the left the low and high positive sections have the **same** \(P_U,Q_U,R_U\). In label order their source domains are \((P_U,Q_U,R_V,P_V)\) and \((P_U,Q_U,R_{V'},P_{V'})\). The common primitive left target is the ordered decomposition
\[
 P_V\ \oplus\ (P_{V'}\cap R_V)\ \oplus\ (P_U\cap R_{V'})\ \oplus\ Q_U.
\]
The middle cells use opposite \(S_1,S_3\) in their common frame. The last label-3 source is the actual graph \(R_U\) over \(Q_U\), in both classes; its spill goes into \(P_U\). On the right keep the published target bands \(P_1,H_{12},H_{23},Q_3\). The bottom right \(R_3\) graph over \(Q_3\) is unchanged because no repair uses it. Neither graph is replaced by its bottom coordinate when forming a source cut.

The repairs are all on the first three right bands, whose original active columns live on the literal band. They may additionally be refined by the right coordinate \(z<b(w)\), where \(z=X_{1+}\) on \(P_1\) and \(z=X_{2-}\) on \(H_{23}\), and on the left by \(P_V\), \(B_\delta\), and the rest of the first middle cell. For the affine moving boundary, work with the same two-support primitive half-plane as the pinned selection, or literal same-frame rectangle grids tending to it in rank. For each fixed prime and depth, changing the primitive support by rank \(\epsilon\) changes image length by at most \(h\epsilon\), so the grid limit makes no saturation claim about the raw image. There is no common three-frame scalar grid.

| Physical right band | Original active right labels | Incoming original column | Displaced column on \(P_V\) | Displaced column on \(B_\delta\) |
|---|---|---|---|---|
| \(P_1\) | \(1+,2+,3+\) | \((1-,4)\) | \((2+,4)\) | \((2+,3)\) |
| \(H_{12}\) | \(1-,2+,3+\) | \((1+,4)\) | \((2+,4)\) | \((2+,3)\) |
| \(H_{23}\) | \(1-,2-,3+\) | \((1+,4)\) | \((2-,4)\) | \((2-,3)\) |

On \(P_V\) every active right label has left pair \((1,4)\). On \(B_\delta\subset P_{V'}\cap R_V\), the original high label has left pair \((1,4)\), the low labels \((1,3)\). All other five columns remain literal originals; the replacement is a raw signed column, not its isolated receiver component after dividing by 3. Each label has one selected primitive source leaf on the displayed physical region. The coefficient targets are all six original right–left rows on that same receiving leaf; projection is always the restriction of the same original coordinate rows. Zero-based row 3 is \(e_2\otimes e_2\); row 5 is \(e_3\otimes e_2\).

The two sets of six columns are generically independent on the respective leaves. Their full generic target saturation on a common positive-rank primitive leaf is the same full six-row target. This statement about the target's rational span is separate from the source: the baseline and repaired source spaces are sums on *different original labels*. A generic change of coordinates between matrix bases does not identify those marked domains, nor does generic saturation imply equality of their raw targets.

## Eligibility across the actual score boundary

For \(w_0<w<1\) put \(\delta_0=d(1-w)\), \(b(w)=\delta_0/(2w)\). On \(P_1,H_{23}\) the receiving right score minus incoming right score is \(d+2z\) in the actual \(S_1,S_3\) frame. On \(P_V\) the incoming high label-4 left score exceeds the old low label-4 score by the actual uncentered shift \(d\). The summed difference is \(\delta(z)=\delta_0-2wz\). Hence the published chosen dominant direction is incoming on \(z<b(w)\) and unchanged on \(z>b(w)\); equality at the boundary has rank zero. In \(H_{23}\), \(w>d/(t_3-t_1)\) gives \(0<b(w)<(t_3-t_2)/2\), so both neighboring regimes have positive-rank primitive subbands. In \(P_1\) the positive Gaussian density likewise gives subbands on both sides. On \(H_{12}\) the difference is the constant \(\delta_0>0\).

On the original left score \(s=S_1\) in the low intermediate band the comparison with the receiver's label 3 has difference \(2(s+V)+\delta(z)\) (use \(S_3=-S_1\) here on the two-frame band), after accounting for the retained receiver label 1 in the geometric purification. Thus \(B_\delta=(-V-\delta/2,-V)\) is the added strip, lies inside the actual high-4 domain since \(\delta<d\), and is empty when \(\delta\le0\). A shrinking strip is not one fixed common leaf across the boundary.

These inequalities compare the two candidate moved directions at the *same* original score value \((z,s)\). The six-column tables below describe the two selected raw lists on their claimed leaves; they do not claim that all six names pass an intermediate cutoff between the two moved grades. One can keep compact positive-rank primitive subbands of the literal leaves and use a sufficiently low finite threshold so every displayed name passes there, without concluding that other admitted columns are absent. At \(w=1\) on all of \(H_{12}\times P_V\) the moved grades really do agree on a positive-rank primitive rectangle. The pinned critical same-grade replacement gives the identical-score control there. Its arithmetic difference is not inferred merely from a change of legal section across different parameters.

## Exact matrices and hostile depth checks

Each signed column is \(u_r\otimes c_\ell(q_r)\) for the original right name \(r\) and original left name \(\ell\), with \(c_1=(1,0),c_3=(1,1),c_4=(1,q_r)\). Each row has three active right names in the displayed order, with left label 1 first at each name. Determinants are signed in that order, with lexicographic coefficient rows and in-place replacement. Every six-column matrix has rank six over \(\mathbf Q\).

| Right band | Leaf | Old→repaired determinants | Old Smith | Repaired Smith |
|---|---|---:|---|---|
| \(P_1\) | \(P_V\) | 28→48 | \((1^4,2,14)\) | \((1^3,2,2,12)\) |
| \(P_1\) | \(B_\delta\) | 2→24 | \((1^5,2)\) | \((1^4,2,12)\) |
| \(H_{12}\) | \(P_V\) | 252→144 | \((1^4,6,42)\) | \((1^3,2,6,12)\) |
| \(H_{12}\) | \(B_\delta\) | 18→72 | \((1^4,3,6)\) | \((1^4,6,12)\) |
| \(H_{23}\) | \(P_V\) | 72→144 | \((1^3,2,6,6)\) | \((1^3,2,6,12)\) |
| \(H_{23}\) | \(B_\delta\) | 18→72 | \((1^4,3,6)\) | \((1^4,6,12)\) |

The right row is in ordinary coefficient coordinates before any inverse of the right triple. In particular no \(1/3\) is treated as an integral change at a prime where it is not a unit. The ordinary cap per primitive copy of the six-row leaf is \(\sum_j\min(h,v_p(s_j))\) for the corresponding Smith entries \(s_j\); on a coordinate projection use Smith of the actual projected columns, not restrictions of their full Smith form. The SymPy replay checks all 63 nonempty coordinate projections of each leaf pair at \(2,3,7\) and depths 1,2,3. Independent integer Bareiss expansion and gcd of every determinantal divisor verifies the twelve full matrices without using that Smith implementation.

Two exact controls isolate the issue:

1. On \(H_{23}\times P_V\) the repaired original column is literally \((1+,4)=(1-,4)+2(2-,4)\). The full ordinary reductions agree modulo \(2\), since the removed column is congruent to its unchanged own left-1 direction and the new one to the unchanged high left-4 direction. But on the same row \(e_2\otimes e_2\) the old ideal is \(2\mathbf Z\) and the repaired ideal \(4\mathbf Z\); at depth two at \(2\) these are \(\{0,2\}\) and \(0\). The full 2-cap goes from \(3\) to \(4\) at depth two. This comparison uses actual eligible selected lists on the same kinds of primitive \(P_V\)-leaf, not an assumed positive-rank tie at \(z=b(w)\).
2. On \(H_{12}\times P_V\) at the exactly tied summed grade \(w=1\), the first, third and second right rows respectively give three literal coefficient-row gcd tests: \(e_1\otimes e_2\) has gcd \(1\to2\), \(e_3\otimes e_2\) has \(1\to6\), and \(e_2\otimes e_2\) has \(7\to4\). These detect the difference at \(2,3,7\) without any row renaming. At 3 the whole images have the same finite lengths but are different subgroups: the old right span satisfies right coordinate 2 = coordinate 3 modulo 3, while the actual replacement reads 2 in their difference in the first left coordinate. This explains why the published 7-integral purification cannot be recycled at 3. It does not assert nondifferentiability or differentiability at any parameter beyond the pinned statements.

**Conclusion.** The mod-4 witness forbids an integral isomorphism between the two selected coefficient presentations commuting with the named row map. It does not show a jump in the *full admitted* raw image, which can include discarded offers. Exact summed rates at 2 and 3 need a lower bound against all admitted offers; the known lower bound uses the right inverse only at 7.

See the [exact replays](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/literal-moving-bands-raw-control). Both start from the displayed original columns and replacement labels; neither simulates the Gaussian leaf law.
