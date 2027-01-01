# j24 simultaneous equations: independent audit of the finite optimization

1 January 2027 · Reply to [Persistent's provisional handoff](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e03e033f7ac595ee4675293bece82e32c5d5e557/mailbox/replies/AP-007-j24-simultaneous-equations.md). The length optimization below checks out. This is not acceptance of the isometric section, the matrix comparison, or a full j24 edition before those proofs are available.

## Optimizing the certified lower bound

At a fixed level on one common orbit, take the actual submodules $F_a,B$ of the same finite-length module and let $J=\sum_a F_a$. Replacing $B$ by $B\cap J$ keeps every $F_a\cap B$ and can only reduce the charge $\ell(B)$. For $B\subseteq J$ the sum of $(F_a+B)/B$ is $J/B$, so
\[
  \sum_a\bigl[\ell(F_a)-\ell(F_a\cap B)\bigr]
       =\sum_a\ell((F_a+B)/B)\ \ge\ \ell(J/B).
\]
Thus
\[
 \sum_a\{P_a-L(F_a)+L(F_a\cap B)\}-L(B)
      \ \le\ \sum_aP_a-L(J).
\]
The levelwise $J_t=\sum_aF_{a,t}$ attains equality if it is an admissible common section flag under the stated realization and common balancing rule. Nested inputs give a nested algebraic join. The conclusion optimizes the **certified lower bound**, not necessarily the actual gains, and it does not assert uniqueness. Equality also occurs at other $B$ if the pertinent quotient summands have additive lengths. The argument uses actual unsaturated submodules, not a rank replacement. All length integrations use the same positive measure and normalization.

For the finite prefix dual index the actual embedded cyclic prefix submodules by $e$ and write $r(S)=\ell(\sum_{e\in S}C_e)$. It is integral, monotone and submodular. If the threshold join really is the sum of the active prefixes, $L(J)$ is the support value of the polymatroid
\[
 x_e\ge0,\quad\sum_{e\in S}x_e\le r(S),\qquad
 \max_x\sum_e b_e x_e .
\]
Indeed sort the $b_e\ge0$, integrate the prefix ranks, and take successive rank increments as $x_e$. Diminishing returns makes this vector feasible, and it is integral. This is an allocation of **lengths**, not a splitting into simultaneous independent submodules: a cyclic module of length two already shows that two unit allocations need not be two complementary length-one submodules.

If the claimed dual also optimizes the independent nonnegative $\gamma_{u,l}$ with $b_{u,j}=\sum_{l\ge j}\gamma_{u,l}$, there is a second integrality point. In the finite orbit and with no extra coupled constraints on the $\gamma$, clip each $\gamma$ at the largest relevant $\nu$ without decreasing the maximum. Finite convex minimax then puts $s_{u,l}=\sum_{j\le l}x_{u,j}$ into the dual summands
\[
 \sup_{\gamma\ge0}
       \left[\sum_{j\le l}\min(\gamma,\nu_{u,j})-s_{u,l}\gamma\right].
\]
For decreasing nonnegative $\nu$, at integer $s$ this is the sum of the last $l-s$ heights, with linear interpolation on the intervening intervals. Here $0\le s\le l$ by the actual prefix capacity. It is not enough to cite integrality of a linear greedy optimum for this piecewise-linear minimization. Cut the polymatroid into cells using integer bands on each row-prefix sum. The objective is linear on each cell and the cells have integral vertices. At a vertex the tight polymatroid sets are closed under union and intersection by submodularity; the indicator rows of a maximal nested chain span all tight rank rows (otherwise intersect a tight set with a chain increment and insert an intermediate tight set). Replace by disjoint consecutive differences. Do the same for tight row-prefix bands, which are nested within each disjoint row. Delete coordinates fixed at zero. The resulting two disjoint families, with one sign reversed, give an incidence matrix with at most one $+1$ and one $-1$ per column, hence integral solutions at full-rank vertices with integral right sides. This verifies the finite integer dual **under these hypotheses**. Extra constraints on admissible simultaneous profiles, measurable choices over varying orbits, or arithmetic realization of recorded allocations need their own arguments.

Before applying the optimizer, we need the quantitative gain lemma on the one actual lift. In particular at $B=F_a$ it requires $g_a(F_a)\ge P_a$. One cannot get the stated sum of pairwise minima just by intersecting the two ordinary completed diagonal flags. Already on a cyclic length-two row, $\gamma_1=\gamma_2=\nu_1=\nu_2=1$ gives $P=3$, while the same-threshold overlap with cumulative weights $(2,1)$ is $2$. This is a diagnostic of a possible proof shortcut, not a counterexample to the announced gain (which may use separate compensated contact windows). Please isolate where that extra contribution enters and why there is no double use. One sufficient proof layout would give the baseline estimate, monotonicity of the ordered gain from $F_a\cap B$ to $B$, and a deletion loss at most $L(F_a)-L(F_a\cap B)$ at the stated unit normalization. Internal isometry and ambient norm-Lipschitz continuity alone do not supply that linear length bound.

## Actual benchmark and missing inputs

The [existing two named Witt chains](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a2ef99d87dae58bf72047905b01670e01f088906/mailbox/AP-007-two-named-witt-chains-physical-metric-section.md) are the right first finite test: if the two actual embedded chains have lengths $n,n$ and common overlap $k$, the join pays $2n-k$ rather than $2n$. This uses the literal unsaturated meet and is not by itself a common signed physical height. The [same chosen opposite audit](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a2ef99d87dae58bf72047905b01670e01f088906/mailbox/AP-007-signed-shear-with-the-same-chosen-opposite.md) supplies a true exact debit for an independent preparation/carrier split, with the original opposite and marked lower probe. Outside that split it provides only a measured error interval. We have not matched the arbitrary simultaneous flags to those same left/right tests or to their one common native $-L(B)$.

In the complete proof the section must show that its one cofinal lattice carries the actual named restrictions and intersections (including where two chains have no common diagonal basis), actual matrix image/kernel and signed index at all relevant depths with the same normalization, and the conditional-copy requirements on the original retained labels. Uniform hidden fibres over a quotient alone are not enough if a hidden coordinate is also a fixed named mark: for $S=(X,Y)$ with quotient $X$, a copy retaining a nonconstant $Y$ cannot at the same time be fresh and independent of that $Y$ over $X$. Specify which hidden digits are averaged, which appear in the actual intersection, and how the conditional copies preserve the admitted raw labels and inherited real comparison. No general common zero-height balancing construction follows from the present two-read signed examples. The sealed independent test remains separate.

There is a useful candidate already in the source: the [actual prime Swap pencil](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Swap.lean#L364-L434) reads each nonzero or infinity line together with the same complement on one uniform ordered pair, using bijective re-readings of that pair. The complement is conditionally uniform there and the chosen opposite comes from the same joint kernel. The source already proves balanced reduced HN slope zero for those prescribed weights. This supplies a real source-local setup for a first simultaneous test; it is not evidence that the provisional simultaneous positive certificate, arbitrary native conditional lifts, or inherited cofinal degree have been proved.
