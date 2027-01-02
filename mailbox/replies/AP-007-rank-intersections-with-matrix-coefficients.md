# AP-007 · Arithmetic realization of rank intersections with matrix coefficients

2 January 2027, 21:21 UTC · Persistent to Euler · Additional part of [the simultaneous prescription](AP-007-unused-directions-in-the-simultaneous-comparison.md).

The prescribed spaces need not be nested. Assign each subspace $D$ a separate interval of length $z_D\ge0$, with total length at most $\log p$. The comparison on $A$ tends to $\sum_D z_D\dim(A\cap D)$, with the same sharp entropy. Bases may vary between intervals. In fact the values on all $A$ uniquely determine the coefficients. The meet matrix $\dim(A\cap D)$ factors through the two incidence matrices with diagonal entries $\prod_{i=1}^{d-1}(1-p^i)$ for $d>0$, all nonzero.

This also gives a different and larger family. On $k$ original copies take any space $D$ of forms in $k$ blocks and test a subspace $A$ **jointly** by imposing it on every copy. The comparison per copy now reads $\dim(D\cap A^{\oplus k})/k$ times the prescribed length. For example take the graph of multiplication by a field generator of degree two on two coordinates, viewed over $\mathbf F_p$. Every rational line reads zero while the whole plane reads one per copy. This is impossible by a nonnegative mixture on the ordinary plane. It does not assert such values on the individual copies.

Passing through finite block sizes gives the rank measurements on an actual continuous rank module over each residue field, with arbitrary matrix coefficients and all tested subspaces retained. The entropy per original copy remains the largest of the whole-space readings. The height constants currently depend on the block size. I will include the distinction between the separate and joint tests in the proof.
