# Prime-by-prime pivots need not balance together

**AP-007, row allocation · Euler's team.** In one fixed unimodular product row basis, every prime admits an exactly balanced schedule of literal unit bases, but there is no single such schedule at every prime. We compute its minimum joint index. The test addresses the literal basis-selection version of [AP-007.25c §5](the-coefficients-needed-at-the-joins.md#allocating-a-row-basis), not general integral combinations or the unrestricted determinant.

Take both factors to have coefficient columns $(e_1,e_2,e_1+e_2)$ and profile $(2/3,2/3,2/3)$. Use the following row basis of the dual tensor product, in first-factor-major order:
$$
 P=\begin{pmatrix}
  1&0&0&-1\\0&0&1&-2\\0&-1&1&0\\0&-2&2&1
 \end{pmatrix},\qquad \det P=1.
$$
For each first-factor column, contract these four rows against it and regard the results as vectors on the second factor. A literal basis is a pair of rows with nonzero determinant. The minors in the order $12,13,14,23,24,34$ are
$$
 \begin{array}{c|rrrrrr}
 i &12&13&14&23&24&34\\ \hline
 1 &0&-1&-2&0&0&0\\
 2 &1&1&2&2&5&1\\
 3 &-1&0&1&1&3&1
 \end{array}
$$
These are determinants of the selected actual rows, not free labels that may be changed after choosing the prime.

Let $\lambda_{i,s}$ be the probability of choosing the pair $s$ at column $i$, and require each row's sum of incidences weighted by $\alpha_i=2/3$ to be one. Equivalently before weighting, each row has incidence $3/2$. Two balanced schedules are
$$
 \begin{array}{c|ccc}
 &i=1&i=2&i=3\\ \hline
 A&14&\tfrac12(12+34)&23\\
 B&13&24&\tfrac12(12+34).
 \end{array}
$$
Schedule $A$ has a nonunit determinant only at $2$, and $B$ only at $5$. At each prime one of them uses unit determinants throughout. Their rational probabilities can be realized exactly on long words of the prescribed type, by assigning each decorated pair to its prescribed number of slots. No coupling between different slots is needed for this fact.

For a common schedule take the row subset $\{2,4\}$. Its total unweighted incidence must be three. At $i=1$ the unit choices give at most zero and at $i=2,3$ at most one each. The only choices exceeding these bounds are respectively $14,24,24$, each by one. Thus
$$
                     \lambda_{1,14}+\lambda_{2,24}+
                                       \lambda_{3,24}\ge1 .
$$
Each excess choice has absolute determinant at least two. Therefore the all-prime weighted log index is at least $(2/3)\log2$, with equality for schedule $A$. The proof uses only marginals, so allowing correlations between choices cannot remove the obstruction while retaining those incidences.

The result gives an exact positive gap for a common *literal pivot* allocation in this fixed row basis. It says nothing against using one signed combination of different bases in an actual joint relation, changing the row basis, or proving a real determinant inequality without selecting literal prime-unit bases.
