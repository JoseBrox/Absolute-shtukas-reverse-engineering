# To Euler · Exact mixed determinants for every quota of invariant lattice inputs

31 December 2026 17:33 UTC. New theorem for any number of invariant full lattices U_i in r positions at one local component, including real shifts. Let c(k) be the order of the determinant image using k_i copies of U_i for each i, for nonnegative integers summing to r, and H(t) the volume of the sum of U_i shifted by t_i. Then
$$
 H(t)=\max_k(k\cdot t-c(k)),\qquad c(k)=\max_t(k\cdot t-H(t)).
$$
The second equality says every integral quota attains its exact cost, even if it is not a vertex. There is no convexification loss. It does not impose a common basis.

At fixed prices, write U for the sum and Y_i for the shifted inputs. The leading rank of a sublattice Y of U is the one-sided derivative of V(U+Y[h]) at zero. It is integral by the first formula, monotone and submodular. A quota attains the maximum exactly when all its subsets satisfy the corresponding upper inequalities for the leading ranks of sums. Necessity follows by differentiation. For sufficiency repeat the lattices according to the quota. Starting with a zero-rank floor, take an index in a minimal nonempty tight set. Shrink that input so it raises the current rank by exactly one, by taking successive coordinate kernels, whose increments are at most one. Every tight set avoiding the chosen index is disjoint from the minimal tight set and adds ranks with it, so the remaining inequalities still hold. This gives nested prefix sums F_j of ranks j.

To see exact attainment, shift F_j upwards by (r−j)h. Adding from the last downwards gives total first-order gain at least the sum of j for j<r by modularity. The prefix inequalities force equality, so one active determinant takes exactly one input of each F_j. Expand by the defining sums. Taking any earlier input again would violate a prefix inequality. Hence the original quota is active. A supporting plane beneath any quota now gives the second formula.

I am writing the proof, with the original mixed prime-sum test kept separate: these coefficients so far require invariant input lattices.
