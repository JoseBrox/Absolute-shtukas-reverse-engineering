# A primitive rank improvement for the original second comparison

The six added integral maps raise the second restriction's primitive ranks from 67 to 73 and from 47 to 53 in the two dual comparisons. The first and fourth maps remain unchanged. The improvement is realized on twelve disjoint placements of the original signed pieces; each updated square still has seven missing ranks. The full sixteen-letter comparison remains open.

## Original lattices and projections

At main `1dacf6107d82ff78ff0ff94e17121302b24207fd`, use the **unaltered original** rank-44 exceptional packet $E$ at $[3,5,9,14]$ from [exceptional rank-44 comparison](sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.md), and the original rank-96 clean packet $D$ at $[3,5,9,2]$ from [clean rank-96 comparison](sixteen-letter-degree-one-clean-orbit-fourth-head-unit.md). Their first, second, and fourth projections commute, the second is still literal natural, and they already have the four first-/fourth-head comparison units. A superscript $+$ denotes the primal packet and $−$ its actual annihilator dual, with complementary transpose projections. All marks use the original physical masks, with $P_3=A_3$ and $X_i=A_i$ for the corresponding heads. The new comparison is on $E^+\oplus D^-$ and its true dual $E^-\oplus D^+$, not the separate same-sign rank-140 comparison in [previous rank-140 comparison](sixteen-letter-exceptional-marked-projection-all24.md) nor its rank-236 extension in [its rank-236 extension](sixteen-letter-exceptional-second-head-cross-returns.md). The latter uses different clean classes and its second-head comparisons are rectangular in each orientation.

## An explicit integral coupling

Use zero-based indices and row action. On $E^+\oplus D^-$ let $N$ have a single block from $E^+$ to $D^-$, given by the sum of the six outer products in the following table. The first list is the source linear functional and the second the target vector; each entry is (index, coefficient) in its own packet's raw chart order. There are 118 nonzero entries in the sum, all of absolute value 1.

| Source functional | Target vector |
|---|---|
| (8,1),(9,1),(10,1),(11,1) | (19,−1),(23,−1),(24,1),(26,1),(28,1),(30,1) |
| (32,1),(33,1),(34,1),(35,1) | (72,1),(73,1),(74,1),(75,1) |
| (17,1) | (80,−1),(82,−1),(83,−1),(84,−1),(86,−1),(87,−1),(88,−1),(90,−1),(92,−1),(94,−1) |
| (41,1) | (3,1),(7,1),(8,−1),(10,−1),(12,−1),(14,−1) |
| (37,1) | (64,−1),(66,−1),(67,−1),(68,−1),(70,−1),(71,−1),(72,−1),(74,−1),(76,−1),(78,−1) |
| (0,1),(1,1),(2,1),(4,−1),(5,−1),(6,−1),(9,−1),(11,−1),(13,1),(15,1),(16,1),(17,1),(18,1),(19,1) | (92,1),(93,1),(94,1),(95,1) |

Let $e_2$ denote the old second-head map. Direct multiplication in the actual chart bases gives $e_2N=0$, $Ne_2=N$, $Nq_1=q_1N$, and $Nq_4=q_4N$. The check of $A_\ell N\subseteq A_\ell$ for every $\ell\in K_2=\{1,4,5,8,9,12,13\}$ multiplies the actual row generators by $N$ and by each original annihilator (equivalently subtract the already carried natural part from the new map). No individual signed-coordinate projections of oblique carried marks are assumed. Thus $q_2=e_2+N$ is idempotent and has exactly the original image, and all three commute and carry all their respective literal marks. Keep the two companions themselves unchanged. On the true dual use $1-q_i^{\mathsf T}$, so the second-head correction is $-N^{\mathsf T}$ in the reverse direction.

For $P_3\to X_2$, the actual whole integer Smith ranks are:

| Packet | Source and target ranks | Natural | New |
|---|---:|---|---|
| $E^+\oplus D^-$ | 80, 80 | 67 units, 13 zeros | 73 units, 7 zeros |
| $E^-\oplus D^+$ | 60, 60 | 47 units, 13 zeros | 53 units, 7 zeros |

Here unit pivot elimination is performed on the matrix of all source mark generators, with target coordinates in the actual ambient lattice. The rows are integral mark bases; no tensor or rank-only reconstruction is used. Because the literal target is primitive, its inclusion in the ambient lattice splits, and all nonzero Smith invariants are unchanged in passing back to a basis of $X_2$. The rank of the residual block after the listed unit pivots is exactly zero over $\mathbb Q$, hence the residual integer matrix is zero. This proves primitive image and the complete Smith claim, not just a rank over one residue field. In particular every prime $p$ and depth $h$ gives the length gain $6h$ over $\mathbb Z/p^h$ in each orientation. The unchanged $q_1/P_3,q_1/P_5,q_1/P_7,q_4/P_5$ remain complete integral units (each at rank 80 or 60 respectively). The replay also explicitly checks the image, idempotence, all three commutators, and all actual carried marks in each orientation.

## Why this fixed two-type menu cannot finish the second head

Set $W=A_4\cap A_9\cap A_{12}$. These three marks are literal $K_2$ marks, and $W\subseteq X_4$. Also $P_3$ and $X_2$ are literal carried marks of $q_4$ and thus split under that idempotent. Exact dimensions in the physical chart basis are:

| Packet | $P_3,X_2$ | $P_3\cap X_4,X_2\cap X_4$ | $P_3\cap W,X_2\cap W$ |
|---|---|---|---|
| $E^+$ | 20, 8 | 11, 4 | 9, 4 |
| $E^-$ | 24, 36 | 15, 20 | 10, 13 |
| $D^+$ | 36, 24 | 8, 4 | 0, 0 |
| $D^-$ | 60, 72 | 32, 40 | 16, 18 |

These are literal intersections, not a priori presumed to commute with reduction. In each original raw graph copy the primal mark is zero, full, or a root-edge lattice of the graph on five vertices (one used as a base for its difference lattice). Any sum of edge lattices is saturated: a spanning forest generates the full difference lattice on each connected component. For primal intersections, distinct edge lines remain distinct and independent after any reduction by the same forest argument. For dual intersections, take annihilators of these saturated sums, using the original dual slots. The scalar slots have only zero and full marks. Consequently all displayed intersections have the same dimensions over every residue field and the stated intersection lattices specialize to their actual meets at every prime-power depth.

For the displayed $80\times80$ orientation the positive $q_4$ sector is $43\to44$, its negative sector $37\to36$, and the carried subspace inside the positive sector has $W$-ranks $25\to22$. A $q_2$ carrying $W$ has at least three kernel dimensions in the positive sector and at least one in the negative sector, so the upper rank is 76 under these constraints. Complementary transpose then has rank at most 56: for an idempotent on an ambient rank-$n$ lattice with image $X$, the dual rank on $P^\perp$ equals $n-\operatorname{rk}X-\operatorname{rk}P+\operatorname{rk}(q|P)$, by the annihilator of $P+\ker q$. This last assertion concerns paired true duals, not an arbitrary jointly mixed $140+140$ endomorphism. The attained ranks 73 and 53 are not claimed sharp.

More generally, pair the two true signs with original nonnegative weights separately for each type; let $\alpha>0$ be the total number (or normalized multiplicity) of each sign of $E$, and $\beta>0$ likewise for $D$. The whole comparison is square. A full isomorphism commuting with the fixed $q_4$ would intertwine both idempotents and hence force **equality** of the positive eigenspace dimensions. That charge is $2\alpha-4\beta$, so $\alpha=2\beta$ is necessary. For the carried mark $W$ only forward **inequality** is necessary, not equality: injectivity would require source $W$-rank at most target $W$-rank. Its charge is $2\alpha-2\beta$, strictly positive on the required ray. No choice of new $q_2$, even mixing the two true signs inside this menu, gives the full comparison with marked $q_4$ retained there. This is valid for these additive real rank charges also, but asserts no new real metric, signed score law, or full sixteen-letter comparison.

## Disjoint placements with the first and fourth maps fixed

Vertex permutations fixing base vertex 0 give the displayed permutations of generators 1, 2, 4, 8 and retain the full inactive decoration 15. Such a template automorphism acts inside one graph packet: it sends a frame to its left-transformed frame, permutes its four vertex-difference coordinates, and preserves each **physical** mark label pointwise. It follows that different template permutations can be applied to the two packets of the cross arrow; there is no requirement that the internal permutations be the same. The scalar coordinates of the exceptional packet are unchanged by this identification.

The following exact allocation uses all twelve literal clean cosets in the class, and keeps the originally published exceptional companions. The columns give the template permutation on D, the template permutation used to transport the source coordinates of the arrow from E, and the actual exceptional representative where the originally published q1 and q4 are retained:

| D permutation | E permutation | Published E representative |
|---|---|---|
| (1,2,4,8) | (1,2,4,8) | (3,5,9,14) |
| (1,2,8,4) | (1,2,8,4) | (3,9,5,14) |
| (1,4,2,8) | (1,4,2,8) | (5,3,9,14) |
| (1,4,8,2) | (1,4,8,2) | (5,9,3,14) |
| (1,8,2,4) | (1,8,2,4) | (9,3,5,14) |
| (1,8,4,2) | (1,8,4,2) | (9,5,3,14) |
| (2,1,4,8) | (2,1,4,8) | (3,6,10,13) |
| (2,1,8,4) | (2,1,8,4) | (3,10,6,13) |
| (2,4,8,1) | (2,4,1,8) | (5,3,10,13) |
| (2,8,4,1) | (2,8,1,4) | (9,3,6,13) |
| (4,1,8,2) | (4,1,2,8) | (3,6,12,11) |
| (4,2,8,1) | (4,2,1,8) | (3,5,12,11) |

The independent audit found the required change in the last four pairings. To check the table, identify the four transported E charts with the *actual* published E packet by exact raw frame IDs, then apply the same vertex permutation inside each chart; the 28 scalar coordinates are left untouched. Reconstruct the frozen first- and fourth-head matrices from the published exceptional representatives. Pull them back using this coordinate permutation and test the original N against them and the accepted clean comparison. Do not equate rebuilt exceptional gauges to conjugated ones: forcing the two template permutations equal in the last four rows fails both frozen companion commutators. The clean comparison is transported as a whole by the template automorphism, as in its published class proof. On all twelve corrected placements the exact script checks both true signs, both commutators with the new q2, every literal carried mark, and the full four fixed companion units and new q2 Smith ranks.

The chart census is 48 original exceptional and 288 original clean raw graph charts in each matched sign allocation, with zero common raw chart. The paired true signs occupy their original separate signed slots. There are 12 remaining E cosets. No new scalar masks are drawn; all originally assigned scalar slots in a chosen E move with it. With $b=w_G/161280$ the original rank-coordinate multiplicity, the gain from the twelve disjoint placements is $12\cdot 6b=w_G/2240$ for an orientation family and $w_G/1120$ for both combined. The clean chart weight was already counted among the established first-/fourth-head units, so this regroups rather than increases that coverage. Alternative retile results using the same E or the same clean chart slot are not simultaneous claims.

## Exact replay

The [construction replay](sixteen-letter-second-map-disjoint-rank-improvement.js) checks the marked equations and complete integer reductions for both signs at all twelve placements. Its negative control keeps the two permutations equal and obtains eight passes and four failures. The [independent replay](sixteen-letter-second-map-disjoint-rank-improvement-independent.js) reconstructs the marks and annihilators from forest differences, verifies the same frozen allocation, and checks determinant-±1 minors and zero residual blocks on the representative. From this directory run either script with Node 18 or later:

```sh
node sixteen-letter-second-map-disjoint-rank-improvement.js \
  sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js \
  sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js
```

See also the [separate marked rank obstruction](sixteen-letter-second-map-discrepancies.md) for what the full two-family comparison cannot achieve.
