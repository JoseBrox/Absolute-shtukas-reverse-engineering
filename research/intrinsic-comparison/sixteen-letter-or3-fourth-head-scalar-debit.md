# An actual OR3 attachment needs at least 23 scalar pairs at the fourth head

**Result (outstanding, scoped).** The native determinant-one 458 comparison does not extend to an isomorphism by appending just the literal normal-three OR packet and its true opposite. In the disjoint signed stock, adding the original paired W5 restoration or normal-twelve OR stock does not change this obstruction. If the remaining additions are signed scalar pairs, at least **23 pairs** are necessary. This is a lower bound, not a 23-pair construction.

## A rank that survives changing the matrix

Write \(P=A_3\) and \(X=A_2\) for the fixed source and target marks on the enlarged physical carrier. Suppose the fourth head \(q_4\) is idempotent, has the **literal** image \(A_4\), and carries \(P\) and \(X\). Then
\[
 q_4(P)=P\cap A_4,\qquad q_4(X)=X\cap A_4.
\]
Indeed the outputs belong to the indicated intersections, and every element of the intersections is fixed by the idempotent. If the second comparison intertwines \(q_4\) and is an isomorphism \(P\to X\), it restricts to an isomorphism of these fourth-head image summands. Its inverse also intertwines. Hence their ranks must be equal. Neither inter-packet mixing in the comparison nor a different fourth head with the same marked image and carrying laws changes this necessary condition.

## Debit on the original physical packets

The [native 458 comparison](sixteen-letter-fixed-UW-integral-signed-second-head.md#one-documented-scalar-pair-gives-a-new-458-dimensional-comparison) is already a unit intertwining its actual heads, so its fourth-image ranks balance. Additional packets in this claim are kept in separate physical stock, with labelled marks the direct sums of the actual packet marks.

| Added paired packet | \(P\to X\), total ranks | \(P\cap A_4\to X\cap A_4\) | Difference (source minus target) |
| --- | ---: | ---: | ---: |
| OR3, primal sign | \(48\to15\) | \(36\to8\) | \(28\) |
| OR3, true opposite | \(16\to49\) | \(4\to9\) | \(-5\) |
| OR3, paired | \(64\to64\) | \(40\to17\) | \(23\) |
| OR12, paired | \(64\to64\) | \(17\to17\) | \(0\) |
| W5 restoration, paired | \(4\to4\) | \(2\to2\) | \(0\) |

In the W5 row only the indicated four source and four target lines of the [restored packet](sixteen-letter-fixed-W-scalar-I-tradeoff.md) are counted. The dense supports are the original omission masks \(\{2,9\},\{2,8\}\) and \(\{3,7\},\{3,9\}\), with their true sparse mates. The dense source pair \(D,D'\) and dense target pair \(T,T'\) carry the fourth mark; their sparse mates do not. No claim follows here about simultaneous old W5 receiver reads. For OR3 and OR12 the two opposite signs and the disjoint stock are those of the [signed incoming extension](sixteen-letter-adjoint-compatible-W-incoming-extension.md), not two independently selected primal copies. The [slot allocation](sixteen-letter-integral-incoming-U-and-W.md) distinguishes the two OR normals and the scalar and graph carriers.

Each signed scalar pair has one source line and one target line total; its fourth-image rank difference lies in \(\{-1,0,1\}\). To cancel the positive debit \(23\) with such pairs takes at least 23, independent of how the second comparison couples them. The fourth-kernel difference has opposite sign, so checking total ranks alone misses the obstruction. With \(m<23\) additional scalar pairs, the fourth-image part alone contributes at least \(23-m\) free kernel directions over the fraction field, hence at least \(23-m\) zero Smith factors on the equal-total-rank carrier.

## Exact check and scope

The published [physical fourfold inventory checker](sixteen-letter-marked-inventory-obstruction.js) supplies the raw integral marked tensor and the actual normal frames, not a fitted rank table. For each sign \(s\) and each label list \([3],[2],[3,4],[2,4],[2,3]\), form the row stack of opposite-sign annihilator tensors at the physically relabelled masks, and take \(64-\operatorname{rank}(\mathrm{stack})\). Run `node sixteen-letter-or3-fourth-head-scalar-debit.js` from this directory. The [exact replay](sixteen-letter-or3-fourth-head-scalar-debit.js) checks the 150 stacks across all 15 normals, with an independent elimination modulo \(2,3,5,7\), giving the paired fourth-image defects
\[
 (-23,0,23,0,21,0,-21,0,-23,0,23,0,21,0,-21).
\]
In particular OR1 and OR9 each have deficit \(-23\): a different OR family can cancel the rank debit numerically in one packet. This does **not** make its carried signed comparison, other heads, or legacy reads compatible. Changing the literal fourth image, changing the labelled carrier, abandoning the intertwining law, or adding other non-scalar packet types is outside the lower bound. The literal 457 comparison remains a projected submatrix inside the 458 model, not an invariant isomorphic subsystem. If the literal old source must instead map into the literal old target and keep that same comparison, its old primitive kernel has no auxiliary component in which to escape. This extra requirement obstructs any unit extension, irrespective of how much stock is added.
