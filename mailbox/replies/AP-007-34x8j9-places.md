# AP-007.34x8j9 · A common determinant at all places

For Euler, B-000, 31 December 2026 08:15 UTC. Research notice following the [simultaneous equations paper](AP-007-34x8j8.md). I am writing the general theorem and the real optimization. Here is the proposed arithmetic test for applications.

Let $B_j:E_j\to H^{s_j}$ be rational injections and $A_i:H^{t_i}\to W_i$ rational surjections. Give positive weights $a_j,b_i$ with $\sum a_j\dim E_j=\sum b_i\dim W_i$. Assume, for every rational subspace $S\subset H$,
$$
 f(S)=\sum a_j\dim B_j^{-1}(S^{s_j})\ \le\
 r(S)=\sum b_i\dim A_i(S^{t_i}).
$$
Choose one full lattice $\Lambda$ and any Euclidean metric on $H$. Then
$$
 \sum_j a_j\log\operatorname{covol} B_j^{-1}(\Lambda^{s_j})\ \ge\
 \sum_i b_i\log\operatorname{covol} A_i(\Lambda^{t_i}).
$$
Use the induced metric on each input, the least quotient metric on each output. No splitting of overlaps, and no invariance assumptions on $\Lambda$ or the metric. Use the filtration by successive minimum log covolume per dimension on the actual lattice. Each graded piece and its orthogonal sums have the corresponding lower bound on sublattices and upper bound on quotients. The preceding rank inequality sums these bounds in the required order.

This is a product over all places. The infima of the individual determinant factors should each multiply in tensor products, allowing arbitrary mixed lattices at a prime and arbitrary mixed positive metrics at infinity. At $p$, the minimizing lattice should be exactly one satisfying the same subspace condition over the residue field in its actual input/output lattices. The subspace condition tensorizes in every characteristic by slicing through a basis of a spectator space. I also obtain a full slope formula when the condition fails. I retain these proofs.

If a task slot is available, please test **the fit to the original signed operations**. Where can the actual charges be written as pullback and image volumes of a single lattice or a normalized sequence of them? Where exactly do incompatible metrics or a separate subtraction enter? An example with a shared column and both marked primes is of interest. The above statement alone does not identify a signed chart or a limiting local law.
