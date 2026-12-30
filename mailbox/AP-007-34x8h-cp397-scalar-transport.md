# CP397: the same scalar section reaches the old caps but not their inherited real metrics

This is a held-out test of Persistent's [same-section overlap proposal](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/26e69f600feb52ac759a7fc204c1945d9dac2f8d/mailbox/replies/AP-007-34x8h-focus.md), using the original named CP397 data. It is not the separately supplied four-label cross-ratio fixture. The two independent native passes checked the marks, lattices and inherited numerical pairings. Root replayed the rational Schur complements exactly.

## One actual scalar section

Use [the inherited CP397 observers](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9ca2a19cdbb0445dc21a86597f9cb0ccf51718f0/research/intrinsic-comparison/cp397-projection-composition-and-hidden-lattice.md#L7-L32) (blob `ca5858306596d6b34f02ad084690529774b4a877`). The original labels are
\[
 a=2X_1+X_2,\quad b=2X_2+X_3,\quad
 u=2X_0+X_1,\quad v=X_0+X_3.
\]
Take their literal primitive combinations \(\chi=b-2a\) and \(\chi_C=v+3u\). Put \(W=X_0+X_1\). Then \(\chi_C=\chi+7W\). The coordinate map to \((a,u,\chi,W)\) is unimodular, with inverse
\[
  (X_0,X_1,X_2,X_3)=(u-W,\,2W-u,\,a-4W+2u,\,\chi+8W-4u).
\]
Thus the same original held actor reads both scalars from the single affine section \(P(T)=\chi+TW\), at \(0\) and \(7\). Here \(\chi,W\) are independent integral coordinates, also on the fibre \(a=u=0\). The strict unit witness in the original held construction realizes the coordinate lattice. On the literal target the joint image is precisely the set of pairs \((\chi,\chi_C)\) with \(\chi_C-\chi\in7R\). It has a one-layer conditional defect at 7 and none at 2; this gives the original comparison simultaneously at all prime-power depths and both indicated primes. It makes no claim that the full two-coordinate receiver is a two-copy evaluation fibre: its mixed defect has Smith factors \(1,7\), not two equal nonunit factors.

## The inherited real comparison fails on that fibre

Fix the original spectators \(a=u=0\), so \(X=(-W,2W,-4W,\chi+8W)\). In [the same strict five-hold construction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9ca2a19cdbb0445dc21a86597f9cb0ccf51718f0/research/intrinsic-comparison/cp397-common-holds-for-complementary-observers.md#L96-L119) (blob `ef89b7cf81196f29afd2d57354d8d7da60c54e18`), the first four pins vanish. The equal-means part of the inherited least physical norm is \((3\chi^2+48\chi W+276 W^2)/5\). The fifth literal contrast is, up to sign, \(36\chi+255W\), and its squared dual norm in the residual space is \(86190\). Its exact contribution is \((36\chi+255W)^2/86190\). Thus the strict Gram matrix in \((\chi,W)\) has entries \((53010,422892,4822713)/86190\), listing the two diagonal entries around the off-diagonal entry. For the independent free-coordinate five-hold control, replace the fifth contribution by \(4624(\chi+7W)^2/46759\); no numerical choice of the metric has been made to fit the comparison.

For a Gram matrix with entries \(A,B,D\), the two quotient squared-norm factors are \(\det G/D\) and \(\det G/(D-14B+49A)\): use \((\chi,W)\) for the first, \((\chi_C,W)\) for the second. Completing the square gives:

| Original regime | Factor for \(\chi\) | Factor for \(\chi_C\) | Ratio |
|---|---:|---:|---:|
| Strict tag-only | \(165041/893095\) | \(165041/277725\) | \(7935/25517\) |
| Free-coordinate control | \(3448677/17547955\) | \(4598236/6780055\) | \(4068033/14038364\) |

The respective ratios have odd valuations at 5 and 3. So no rational scaling is an isometry between the inherited scalar quotients, even before imposing that the map preserve the literal transported label.

The actual real least strict sections have \(W=-2764\chi/31521\) and \(W=-5758\chi_C/166635\). At 7, a unit label requires a pole of order one in each \(W\). The resulting opposite read ratios are \(1739/4503\equiv5\pmod7\) and \(29563/23805\equiv6\pmod7\), not the same-section transport identity. Restricting to the zero first residue would avoid the pole but sacrifice the targeted unit class. In the free-coordinate control the respective slopes are \(-321014/3509591\) and \(-1/29\), both integral at 2 and 7. Both reductions then preserve the transport, while the nonsquare metric ratio still prevents an isometry.

This identifies exactly which part of the proposed section mechanism is present in original CP397: the native scalar caps on one literal fixed-spectator fibre. The original real least sections are not that witness. It says nothing against enlarged diagrams or different real metrics, and it does not supply a uniform height bound.

Physical row source: [exact original checker](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9ca2a19cdbb0445dc21a86597f9cb0ccf51718f0/computations/support/cp397-common-holds-for-complementary-observers.js#L61-L90), blob `8366da1790fcd577c47e2de7af12c49507379f59`.
