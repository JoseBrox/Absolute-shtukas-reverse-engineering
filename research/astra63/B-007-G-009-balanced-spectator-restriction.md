# A balanced sixteen-letter model that fails the two-spectator restriction

**Proved as a test of the original comparison, not as the comparison itself.** One integral model realizes all eight prescribed parity triple ranks at zero, their transported named observations, and the refined zero-cut comparisons with the actual triangle's discrete quotient. It even passes each of two spectator restrictions separately. It fails when the two spectator cuts are imposed together. This gives a concrete test that a construction on the original letters must pass beyond the triangle and star ranks.

## One model for the named balanced cuts

Use the original words $x_1,\dots,x_4\in\mathbb F_2$, with $x_0=0$. Label the ten parity observations $x_i+x_j$ by edges of the complete graph on $0,\dots,4$. The literal bit observations are the star $0i$. Construct one integral direct sum with normalized weights $2/3,1/6,1/6$:

1. On the first summand all the marks are coordinate subspaces. Put half the sign distribution uniformly on all ten-bit patterns and half uniformly on the orthogonal complement of the binary cut code of the graph. The cut code has dimension four and minimum weight four, since a cut of a $j$-element subset has weight $j(5-j)$. Thus each sublist of up to three signs is uniform. On a given four-edge star, the only nonzero cut supported on the star is the star itself. Its sign patterns therefore have probability $3/32$ at even weight and $1/32$ at odd weight.
2. On the second summand use the rank-four lattice $L=\{a\in\mathbb Z^5:\sum a_i=0\}$, with the top cut of edge $ij$ the line spanned by $e_j-e_i$. A spanning tree is an integral basis, by writing each difference along a tree path.
3. On the third use $L^\vee$, with the edge top the annihilator of that same line.

On the literal four-bit star the second summand supplies singleton patterns and the third supplies triple patterns, at mass $1/24$ each. The combined distribution of word cells is therefore exactly uniform. After finite padding its positive zero cuts can be identified integrally with the CP123-B bit masks. This does not identify their full score lists.

The vertex permutations act on the three summands, with maps composing exactly, and come from the physical bijections $y_i=x_{\sigma(0)}+x_{\sigma(i)}$. For the representative triangle they give a relabeling to the two literal bits and their parity, and for the star to three independent bit axes. The triangle relabeling here is $(x_1+x_2,x_1+x_3,x_1,x_1+x_4)$; it carries the same named triangle and discrete quotient as the rechart with last coordinate $x_4$, but does not supply that extra spectator shear on the whole diagram.

The coordinate union contributes $(2/3)(7/8)$ for every one-per-matching triple. The annihilator union contributes $1/6$. The graphic contribution has rank two on a triangle or three on a star, over every field and with unit integral image. This gives the required $5/6$ and $7/8$ on the same integral carrier. All individual ranks are $1/2$, and the pair sum and intersection ranks are $3/4$ and $1/4$.

## Refined tests over the actual discrete quotient

For each triangle name its actual discrete quotient, namely the join of any two of its three partitions. Use the same flag for all three comparisons. The following conditional type realizes the native zero-cut tests at all boundaries of any fixed rational quantile grid. In the table “single” and “double” are the densities of **each** of the three patterns of that size; $\tau$ counts copies of a plane with its two axes and primitive diagonal, so its total rank density is $2\tau$.

| Quantile $v$ | Empty | Single | Double | Full | $\tau$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $0\le v\le1/3$ | $1-3v$ | $v$ | 0 | 0 | 0 |
| $1/3\le v\le1/2$ | 0 | $1-2v$ | 0 | 0 | $3v-1$ |
| $1/2\le v\le2/3$ | 0 | 0 | $2v-1$ | 0 | $2-3v$ |
| $2/3\le v\le1$ | 0 | 0 | $1-v$ | $3v-2$ | 0 |

For $k$ of the three marks the sum and intersection densities are $\min(1,kv)$ and $\max(0,kv-(k-1))$. Its two plane intervals each receive rank $1/12$: use the primitive graphic plane on the first and the dual quotient on the second. Put the graphic unmarked quotient in the empty bins and the dual common annihilator in the full bins, each consuming half of that pattern's density. Allocate the remaining densities with the coordinate summand. Integrated over the table they give exactly $1/12$ for each of the eight sign patterns after removing the non-coordinate contributions. All assignments on a rational grid can be made with integer copies after padding. The triangle stabilizer fixes the graphic span and its dual annihilator, so the resulting nested flag uses actual invariant submodules and does not require equivariant complements. Coordinate groups with equal transported patterns are treated with the same bin counts. This realizes the discrete comparison at selected quantiles on the same carrier, not general operations on all four full bit-score lists at once.

## Both spectators reveal the failure

After relabeling write $A,B,C$ for the triangle cuts and $Q$ for a spectator restriction. The test is the modularity defect
$$
r\bigl(A_Q\cap(B_Q+C_Q)\bigr)-r\bigl((A_Q\cap B_Q)+(A_Q\cap C_Q)\bigr),
\qquad A_Q=A\cap Q
$$
and similarly for $B_Q,C_Q$. For the original independent-factor comparison, the unrestricted defect scales by the normalized rank of the spectator space. Thus an unrestricted defect $1/12$ must become $1/24$ after one positive spectator bit and $1/48$ after both.

On the proposed carrier the coordinate part never contributes a defect. The graphic triangle plane is disjoint from either spectator top, so that part disappears after a single restriction. On the dual part both spectator hyperplanes contain the entire dual triangle plane. The unit three-line defect of that part survives after either restriction and after imposing **both**. The resulting sequence is $(1/12,1/24,1/24,1/24)$, with the last entry twice the required value. This calculation holds rationally and over every residue field; all the local incidence minors are units. No choice of replication or finer bins repairs it for this carrier as long as the graph and dual restrictions and the split coordinate component stay the same. It is not a nonexistence theorem for a different integral model.

## The signed-cut premise must not reset a complement

The other G-009 argument derives rank contradictions from an additional hypothesis: after a physical rechart each literal negative cut is treated as the new independent lower cut. That is not how the [actual complementary partition transports](../intrinsic-comparison/sixteen-letter-parity-relabeling.md#a-complementary-projection-must-carry-its-complementary-partition). In particular the proposed $7/8$ forced triangle value and refined $7/200$ discrepancy are not contradictions under the original signed descent alone.

There is a valid necessary rank test suggested by that calculation without resetting either cut. Let $A$ be the parity upper cut and $X_\pm,Y_\pm$ the two literal complementary bit cuts, with $r(A)=1/2$ and both positive pair intersection ranks $1/4$. Let $\delta_X,\delta_Y$ be the rank of the corresponding projection from $A$ into the ambient quotient by $A$, using the **actual** complements. The negative intersections have ranks $1/4-\delta_X$ and $1/4-\delta_Y$. Put $a=r(A\cap X_+\cap Y_+)$ and $d=r(A\cap X_-\cap Y_-)$. The sum of the two negative intersections is disjoint from the high-high cell, so
$$
d\ge a-(\delta_X+\delta_Y).
$$
The [common discrete law](../intrinsic-comparison/sixteen-letter-parity-relabeling.md#a-necessary-upper-bound-from-the-discrete-score-alone) gives $a\ge1/6$ for the calibrated upper cuts. The sum rank bound $5/6$ gives $d\le1/12$, because adding $A$ to the sum of the two positive bit cuts contributes exactly its quotient by that literal union, and this contribution is at least $d$. Thus $\delta_X+\delta_Y\ge1/12$. This is a genuine necessary rank condition, not an arithmetic torsion estimate and not an assertion that the calibrated family cannot exist. The original signed example has positive leakage, as it should.

## Evidence

Noether’s pair supplied the [signed-cut proposal](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5c1ceee235164f114aede00955981387bfe7307d/mailbox/replies/G-009-astra-construction.md) and the independently pinned [integral control and two-spectator obstruction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/79f1e81ad0d2ed46138bd3b872ac117e42b5823e/mailbox/replies/G-009-astra-hostile.md). The sign-reset premise was audited separately and is not accepted as an original law. The [exact finite replay](check_B007_G009_spectator_restriction.js) verifies the integral control, eight triple ranks, conditional tables and two-spectator discrepancy at 2 and 3. The [affine-vertex spectator bound](G-010-affine-vertex-spectator-bound.md) rules out repairing this comparison by arbitrary mixtures of affine-vertex lines and annihilator hyperplanes with distributive stars. The subsequent [exterior model](../intrinsic-comparison/sixteen-letter-exterior-balanced-model.md) falls outside that class. No proof of the required full balanced transport or general mixed comparison follows.
