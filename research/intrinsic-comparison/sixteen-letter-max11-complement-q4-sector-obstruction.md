# Fourth-head sector obstruction on the completed max-11 boundary allocation

**Result (F0.7a/F0.7b).** Keep the literal signed marks and the frozen fourth projection of the [primitive boundary comparison](sixteen-letter-adjoint-compatible-full-boundary.md) (pinned at [16f4f43](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/16f4f432afaca3a84fb0d10848fb2c8fb291c213)). On its existing stock, the whole complement comparison cannot be an isomorphism commuting with that projection, even over \(\mathbb Q\). Across its four calibrated quarters, at least \(276\) kernel and \(276\) cokernel directions remain, in opposite fourth-head sectors. Arbitrary cross-quarter entries do not change this bound. It is not a no-go result for different stock or a different fourth projection, and it does not contradict any of the three primitive boundary comparisons.

## Use the whole marked spaces, not their cut quotients

Write \(P=A_3\) and \(X=A_2\) for the actual source and target marks, and \(q_4\) for the frozen projection. Its carry equations preserve \(P,X\), so over the integers these split into its kernel (sector \(0\)) and image (sector \(1\)). The installed max-11 map on the solved stock \(S\) gives an integral unit intertwining \(q_4\), hence its corresponding source and target sectors already have equal ranks. For the added stock \(D\) the **uncut** rank census per quarter is:

| Actual signed inventory | Multiplicity | source sectors per item | target sectors per item |
| --- | ---: | ---: | ---: |
| Original degree-one K matched sign pairs | 5 | \((52,44)\) | \((32,64)\) |
| Tied OR, normal 12 | 6 | \((47,17)\) | \((47,17)\) |
| Tied OR, normal 3 | 6 | \((24,40)\) | \((47,17)\) |
| Original scalar line pairs, all types taken together | 1 | \((10,48)\) | \((41,17)\) |
| Total in \(D\) | | \((696,610)\) | \((765,541)\) |

Here the scalar row aggregates 58 actual pairs: 41 dense complement-of-\(\{2,x\}\), one sparse \(\{3,9\}\) bridge, seven sparse \(\{1,3\}\), seven sparse \(\{1,10\}\), and two sparse \(\{3,13\}\). Count the quarter stock once; the matched signs are already in the displayed ranks.

For the OR rows, the underlying eight-dimensional comb has fourth-head kernel of dimension \(a\). A comb mark of dimension \(d\), with sector-zero dimension \(d_0\), gives primal tied-OR total rank \(64-(8-d)^2\) and sector-zero rank \(a^2-(a-d_0)^2\). For normal 3, \(a=4\), with \((d,d_0)=(4,2)\) for \(P\) and \((1,1)\) for \(X\). For normal 12, \(a=7\) and both marks have \((d,d_0)=(4,4)\). The true negative mark is the annihilator: since the negative companion is \(1-q_4^{\mathsf T}\), its sector-zero rank is the primal sector-one ambient rank minus the primal sector-one mark rank, and conversely. On primal K the two ambient sector ranks are \((64,32)\), the \(P\) ranks are \((26,6)\), and \(X=0\). The same annihilator rule gives the K row. On each scalar line, use membership in each literal mark and the scalar fourth-head value, and apply the same complement rule.

These values were separately checked by exact fraction-free ranks of the restrictions of \(q_4,1-q_4\), and by taking traces after restricting the full idempotent in integral unit-pivot bases. To reproduce them from the pinned input, the OR comb frames are \([8,9,2,4]\) and \([1,2,8,12]\) in the construction of the [W-incoming extension](sixteen-letter-adjoint-compatible-W-incoming-extension.js). The raw K frame is clean class \([1,7,8,2]\) in the [primitive outgoing construction](sixteen-letter-primitive-outgoing-on-the-blind-lattice.js). The scalar types are the actual picks in [the incoming/outgoing certificate](sixteen-letter-adjoint-compatible-incoming-and-outgoing.json), the \(\{3,9\}\) bridge in that construction, and the [boundary scalar certificate](sixteen-letter-adjoint-compatible-full-boundary-scalars.json) on the pinned stock. Its published physical transports intertwine the fourth head, so the counts agree in all four quarters.

## Consequence for the Schur comparison

With the solved block \(A\) fixed, write the whole comparison, in column convention, as
\[
  \begin{pmatrix}A&B\\ C&D'\end{pmatrix}.
\]
Each block respects the applicable \(q_4\)-sectors. Consequently \(D'-CA^{-1}B\) respects them too. For one quarter the sector-zero target has 69 more dimensions than its source; sector one has 69 more source dimensions than target. Summing the deficits before applying the rank bound gives \(276\) each regardless of how the four quarters interact. This applies over \(\mathbb Q\) and, because the splittings come from integral idempotents, after every residue reduction. The bound is necessary, not a claim that the best possible global rank reaches it.

Any repair that retains the original frozen sectors must add at least \(276\) net source-minus-target dimensions in sector zero across the calibrated stock, or remove that much of the opposite imbalance; balancing those ranks alone does not solve the literal carry and other companion constraints.

[Six actual sparse scalar types](sixteen-letter-six-scalar-types-marked-obstruction.md) can balance these sector counts, but every such balance introduces a compulsory marked kernel. This rules out that specific stock repair, not all other stock.
