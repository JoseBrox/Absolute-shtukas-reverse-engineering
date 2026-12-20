# The \(U\)-balanced true-dual tied-square receivers cannot cure the fixed \(W\) kernel

**Result (F0.7a/F0.7b).** Keep the same original entry-bound-nine diagonal, degree-two completion of \(U\), and fixed companion maps as in the [primal receiver obstruction](sixteen-letter-fixed-W-primal-OR-obstruction.md). Now consider the original natural **true-dual** tied-square receivers which are individually \(U\)-balanced (the \(U\) source and target dimensions agree). Modulo their own native \(W\) images, none detects any of the same saturated 12 blind \(W\) directions. This does not exclude coupled \(U\)-unbalanced pairs, another receiver family, or a redesigned Schur map.

## Test only the possible receiver quotients

Use the actual annihilator marks of the primal comb and companions \(1-q_j^{\mathsf T}\), not a second copy of the primal receiver. Among the 15 physical normal types, the \(U\)-balanced types with a nonzero \(W\) target are:

| Normal | Natural \(W\) source → target ranks |
| --- | --- |
| 5 | \(16\to1\) |
| 6 | \(1\to1\) |
| 7 | \(1\to16\) |
| 10 | \(1\to1\) |
| 14 | \(1\to1\) |

For normals \(5,6,10,14\), the actual native \(W\) image contains a vector with a unit raw entry and hence equals the full primitive rank-one target. Normal 6 also has a natural integral \(U\) unit of rank one. The other four listed normals have \(U=0\to0\). Thus only normal 7 has a nonzero \(W\) receiver quotient. Its representative physical frame is \((8,9,10,4)\), its rank-one native \(W\) image is primitive with a unit at raw coordinate 18, and \(I=U\cap W\) vanishes there.

## Exact zero on the fixed blind generators

Impose the full coupled linear equations for each old solved source type: strictness for the natural second head, intertwining of the two frozen companions, and all seven carried marks. The dimensions in the original type order are
\[
  (12,4,12,4,60,0,0,0).
\]
The replay builds the same raw preimage basis of the 12-dimensional blind module as the primal computation. The old scalar inputs lie in \(I\) and must map to zero here; the degree-two and OR12 additions have no relative \(W\) input, and the blind generators have no OR3-\(v\) input component. On the solved inputs **every one of the 64 raw coordinates** of every allowed basis map vanishes on the blind generators, stronger than vanishing modulo the native \(W\) line. The projector traces verify completeness of the raw simultaneous mode bases. Rational vanishing implies integral vanishing, and the existing integral comb conjugacies transfer this to all original charts of the same normal.

The [separate exact replay](sixteen-letter-fixed-W-dual-OR-obstruction.js) uses the same pinned inputs and invocation as the primal computation, with the true-dual comb and native-image checks. It certifies 119,808 zero raw-coordinate evaluations on the fixed blind lattice. Taking more copies of these individual receivers does not add a detected direction; this argument deliberately does not cover a construction coupling types with different \(U\) ranks.
