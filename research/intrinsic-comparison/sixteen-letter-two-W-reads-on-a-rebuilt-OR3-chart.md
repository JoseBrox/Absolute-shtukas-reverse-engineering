# Two primitive W readings on a different physical OR3 chart

**Result (outstanding, scoped).** The native \(686\)-dimensional comparison with [two primitive \(W\) readings](sixteen-letter-two-primitive-legacy-W-readings.md) transports to the actual synchronized chart pair with OR3 frame \((9,8,2,4)\) and OR1 frame \((9,4,5,2)\). The old 558 receiver coordinates, all six quotient axes and the labelled historical reads stay fixed. The new comparison has determinant \(+1\) on the literal rebuilt carrier. Leaving the raw donor covectors unchanged would still pass modulo \(2\) and give primitive readings, but fails one literal carry by \(2\).

## Physical charts and the signed transport

Start with the exact [one-quarter synchronized refinement](sixteen-letter-or3-or1-signed-unit.md). Use refinement index \(j=1\), with OR3 identifier 1 and OR1 identifier 673, both original chart identifiers. This is one actual subcopy of the 15,444-way synchronized refinement, not a whole quarter assigned to two chart identifiers. The refined charts keep the prior mass normalization and require no additional stock. The same computable comb transport applies separately to the other already booked subcopies; the full raw checker below is for \(j=1\).

On OR3 the changed affine comb parameter is \(t=1\). On the eight-factor coordinates the integral gauge sends
\[
 e_0\mapsto e_0-e_1-e_3-e_5-e_7,\qquad
 e_i\mapsto(-1)^i e_i\quad(1\le i\le7).
\]
In particular this is not just permuting the raw coordinates. Construct the OR1 gauge from its own original frame. These gauges carry each original labelled comb cut to the same labelled cut in the rebuilt chart, and intertwine the base heads. Use their tensor squares on the two positive charts, inverse transposes of those squares on their true negatives, and the identity on the historical 558-dimensional comparison. The internal OR arrow and its true mate are conjugated by those maps. The associated second-head comparison on the literal rebuilt image is therefore integrally isomorphic to the old one; the independent literal basis calculation also has determinant \(+1\).

The two transported OR3 covectors are
\[
 \phi'=e_{12}^*-e_{20}^*-e_{28}^*,\qquad
 \psi'=-e_{33}^*+e_{34}^*+e_{35}^* .
\]
They retain their actual old target axes and add their forced signed mates. The rebuilt \(W\) donor is spanned by \(e_3\otimes d',d'\otimes e_3\), where \(d'=e_0-e_1-e_3-e_4-e_6\), directly from the three parity cuts and the remaining OR condition. The transported old ordered donor basis is the negative of that pair, so the exact old read matrix \(\operatorname{diag}(-1,+1)\) holds in the transported order. In the independently rebuilt positive order it is \(\operatorname{diag}(+1,-1)\). Both give the same primitive image, and its identification with the six-axis old quotient uses the identity map there.

## Why the affine correction matters

If one uses the stale untransported \(\phi,\psi\), their read matrix in the rebuilt positive order is \(\operatorname{diag}(-1,+1)\), also primitive. Both stale covectors still satisfy the three companion eigenvalue equations on this donor. But the actual \(A_5\) source vector
\[
 e_4-e_{12}-e_{20}-e_{44}-e_{52}
\]
pairs to \(2\) with the stale \(\phi\) and to zero with \(\phi'\). On the unchanged old receiver a primitive \(A_5\)-annihilation row reads a unit on \(v_4\), so the defect is exactly \(\pm2\). The stale forms differ from the actual ones by even vectors and therefore agree modulo \(2\); the defect survives at depth two above \(2\) and at every odd prime. Thus retaining numerical Smith factors or checking only the first dyadic layer does not guarantee literal labelled carry.

The [exact replay](sixteen-letter-two-W-reads-on-a-rebuilt-OR3-chart.js) takes the [pinned two-reader checker](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/124a1f2e06ed958965c0798f0eaf12535e60e537/research/intrinsic-comparison/sixteen-letter-two-primitive-legacy-W-readings.js) as its first argument, followed by that checker's unchanged arguments. It verifies both determinant computations, 4,116 raw conjugation equations, 435 literal head-image rows, 196,608 internal signed equations, 12,416 internal carries, 38,280 legacy \(W\) carries, and the old named \(140/201/78\) cut rows. The comparison is on these actual funded charts with literal labels held fixed; arbitrary physical-alphabet permutations are not established.
