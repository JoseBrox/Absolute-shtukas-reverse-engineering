# A ten-component support certificate for the fixed 456-core repair

This is an explanatory refinement of the fixed whole-graph objective already published at commit `ab94e36e88e56030305345dfdbf0229ac893911a` (proof blob `61416e60cc1fcf71fbe5dd5f1df85437b53bf09d`). It does not change the minimizers, their integral solves or the comparison family. It replaces the global orthogonality equalities by a support and block-reduction explanation. All indices below are zero-based.

Use the same signed pairing $B$, old source $P=P_3$, old target $X=X_2$, and positive metric of OBS39. Use $P_W,P_I,F_W:P_W\to J_W$, and $L=I\cup\{8\}$ exactly as in the marked meet repair. Write $V=F_W^{-1}X_L$, $A=P_I$, and $C=A\cap V$; then $V=C+\sum_i\mathbb Zp_i$ for the packet's actual 26 original $p_i=F_W^{-1}w_i$. All projections below are for the actual positive old word metric, not the signed pairing. The working signed real space is the 912-dimensional centered graph-plus-scalar space, not the uncentered 1,056-coordinate word enclosure.

## Source projection: six wholly absent graph components

Take the old 40-row $P_I$ basis used in the literal meet checker. The map with kernel $C$, obtained by applying the six linear constraints of $X_L\subset X_I$ to $F_W(P_I)$, is zero off basis entries 30 through 35; on them it is a permutation matrix. As the literal $P_I$ source splits into physical components, those six rows are in six distinct graph components of negative slot 13. In row order their component indices are (9,11,21,7,5,23). In each such component the whole local $P_I$ is the line of raw quotient coordinate $(0,0,0,1)$; every one of the original 26 $p_i$ vanishes on the *entire* corresponding physical graph component. Hence $V$ vanishes there, and $C$ is the direct sum of all the remaining $P_I$ components. These observations imply $\Pi_A V\subseteq C_{\mathbb R}$ and $\Pi_C p_i=\Pi_A p_i$ by block orthogonality. In particular every $h_i=p_i-\Pi_Cp_i$ is perpendicular to $P_I$. This only explains the real equality; existing exact integral certificates still justify the lattice assertion about $h_i$.

## Target-dual projection: four exceptional components inaccessible to the horizontal lifts

Let $J$ exchange each true pair of centered word representatives; opposite graph metrics are reciprocal and the scalar axes are unit, so $B(x,v)=\langle x,Jv\rangle$ with $J$ an orthogonal involution. As $X=X^{\perp_B}$, one has $JX=X^\perp$ inside the centered signed space. The target Riesz map $R(v)=\Pi_XJv$, when restricted to $P_W$, therefore satisfies
$$
  \langle R(h),R(c)\rangle=\langle h,M_W c\rangle,qquad
  M_W=\Pi_{P_W}\Pi_{X^\perp}\Pi_{P_W}.
$$
It is not generally true that $M_WP_I\subseteq P_I$. The source checker tests the local reducing condition on all 480 actual components (144 graph, 336 scalar). The only four failures are negative slot 15 graph components (4,12,15,20), with rank-one leakage on each. There the old $P_I$ lines are respectively $(1,1,1,0)$, $(1,1,1,0)$, $(1,0,1,1)$, $(1,0,1,1)$ in raw quotient coordinates. None is among the six slot-13 constraints, so each **whole singly supported line lies in $C$**. In each exceptional component all actual $p_i$ are in precisely that $P_I$ line. Therefore all $V$ restricts into these lines, and the horizontal $h_i\in V_{\mathbb R}\cap P_I^\perp$ vanish on those four components. On every other component $M_W C\subseteq P_I$ after component restriction. Summing these local conclusions gives $R(h_i)\perp R(C)$ without recomputing the 884 global pairings.

The reusable gate is to locate the source axes lost from $P_I$ in orthogonal blocks absent from the actual lifted space $V$, then isolate failures of the old positive compression to blocks on which $V$ is already confined to whole singly supported $C$-summands. Neither condition follows just from having a compatible signed arrow, from quotient rank, or from universal intertwining of positive projections.

## Hostile original-chart controls

With real word coordinates in vertex order $(0,1,2,4,8)$, the following are true old vectors, supported in one negative graph component. In each case $c$ belongs to the stated actual marked cut, and $h\in P$ is perpendicular to that entire marked cut. Nevertheless the actual old $X$-dual pairing is positive:
- $U$, slot 15, component 2, frame ((10,4,9,5)): $c=(-4,1,1,1,1)/5$, $h=(0,-1,-1,3,-1)$, target-dual cross $3/2$.
- $W$, slot 4, component 0, frame ((3,5,9,14)): $c=(-2,3,-2,-2,3)/5$, $h=(0,1,0,0,-1)$, target-dual cross $1/2$.

These examples use the actual ambient old $P\to X$ signatures but make no claim that the hostile $h$ is a lift on the fixed repaired graph $V$. They falsify replacing the support check by the assertion that old source-orthogonality descends through the signed dual on arbitrary marked charts. The literal 457 receiver border shares the old primal/dual metrics but has a different fixed receiver map and no supplied positive normalization on its added lines; see its proof blob `b1b3691d7eaacab6b80473779d424061e74615f0`. It is not being identified with the fixed 456 repair or used as a contrary measured repair.

## Source pins and replay

- Whole objective at `ab94e36e88e56030305345dfdbf0229ac893911a`: `research/foundations-rebuild/the-two-factors-of-full-coarea-on-the-fixed-456-core-repair.md`, blob `61416e60cc1fcf71fbe5dd5f1df85437b53bf09d`.
- Actual repair at `4729c23c7cdfaa6b027904a503d4b677823082d3`: `computations/native-456-target-meet-repair/verify.js`, blob `a43f1c492c2e3107969ae60aadbd8613e95dc95f`, and its old literal meet checker blob `a37f8c294b3911d3dfbe135bf98561765d91c36b`. The latter pins every decoder input, including UW32 blob `e35fdb6fc2d4954d322f10fa75e21a9bb8c35d93`.
- OBS39, `research/foundations-rebuild/reading-a-finite-word-metric-by-parallel-equality.md`, blob `d20d1ecec24f5e2a1b93576d4970157b98c49612`, §§1–2.

The replay uses Node and Python with SymPy. It reconstructs only the original marked input/preimage roster and block tests, never the horizontal solve or the global metric-pairing array.

Run `python3 computations/native-456-structural-coarea/verify.py .` from the repository root and compare with [the expected output](../../computations/native-456-structural-coarea/expected.txt).
