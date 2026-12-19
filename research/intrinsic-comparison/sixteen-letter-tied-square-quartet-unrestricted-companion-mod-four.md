# Arbitrary fourth-head blocks still fail for four fixed first-head gauges

On the original primal tied-square charts \(7,6,3,2\), fix the first head \(q_1\) to one of the four combinations of the two integral high half-shears on \(7\to6\) and the two literal lower shears of tails \(2,10\) on \(3\to2\). Allow **any** fourth-head retraction over \(\mathbb Z/4\) on these four charts with the actual image, identity, all literal carried marks, and commutation with this fixed \(q_1\). Its full \(P_5\to X_4\) comparison has rank at most \(117\) of \(126\) after reduction to characteristic two; it is therefore not a unit modulo four or integrally. An [integral example](sixteen-letter-integral-tied-square-rank117-and-two-graph-pairs.md) attains 117 with unit Smith factors and nine zeros for one of these first-head gauges. Unlike the [forward fixed-diagonal comparison](sixteen-letter-tied-square-quartet-mod-four-obstruction.md), this theorem imposes no support restriction or diagonal restriction on that fourth-head retraction. It does not cover other first-head maps or larger carriers.

## Why the block spaces are complete

Group the charts in two first-head chains, \(A=(7,6)\) and \(B=(3,2)\). The fixed integral two-arrow first-head correction vanishes when squared and carries the literal head-four image. Its change of coordinates takes the fixed \(q_1\) to the literal first-head projection and preserves the actual head-four image. In these coordinates subtract the known commuting baseline fourth-head retraction, using its corrected high diagonals and original lower diagonals. The difference kills the actual fourth-head image, lands in it, and preserves both literal first-head signs. These are necessary linear conditions on **all sixteen** blocks, not a forward-geometric restriction.

Return to the actual raw coordinates to impose the literal \(K_4\) inclusions on each full block. Conjugation is within each of the two chains, so each of \(A\to A,A\to B,B\to A,B\to B\) has its own complete four-block system, including the backward block. The quadratic term of conjugation vanishes because the normalized difference preserves the first-head sign and the fixed correction goes from the negative to the positive first-head space. The literal marks are not cut into separate word projections in these equations.

## The same kernel survives both recipient chains

The nine common source vectors already present in the forward obstruction are supported in the actual slot \(7\) of \(P_5\). Thus the \(B\)-source sectors cannot act on them at all. The [independent replay](sixteen-letter-tied-square-quartet-unrestricted-companion-mod-four.py) reconstructs the two complete \(A\)-source systems using actual raw carried generator–annihilator pairings, and eliminates modulo four by odd pivots, retaining every divided even row as a necessary binary constraint:

| Sector | Width of the complete system | Raw binary rank | Rank after divided rows | Necessary nullity |
| --- | ---: | ---: | ---: | ---: |
| \(A\to A\) | \(494+383+356+197\) | 1424 | 1424 | 6 |
| \(A\to B\) | \(1544+1548+900+680\) | 4432 | 4542 | 130 |

For each of the four fixed first-head choices, the baseline and every basis variation in both complete necessary residue spaces kill each of the nine independent actual source vectors, in both recipient slots of the corresponding chain. This applies to every actual mod-four solution because its reduction satisfies all necessary equations. Thus the **full** physical comparison, not just its former high diagonal block, has this common kernel. The rank \(117\) is a certified upper bound; no attained mod-four maximum is asserted.

This is compatible with the [exact characteristic-two quartet](sixteen-letter-tied-square-commuting-quartet-characteristic-two.md), whose witness does not satisfy the additional mod-four residue constraints. The unrestricted companion proof is due to the signed construction worker, with independent reconstruction of all relevant blocks and the common-kernel check by its paired reviewer.
