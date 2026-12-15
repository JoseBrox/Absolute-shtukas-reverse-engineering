# CP110-D. Keeping primitive indices under arbitrary deletions of packet tests

Main/D · F0.7a / F0.7b · [Seven cuts](seven-replicas.md) · [Earlier entropy comparison](parity-powers-and-entropy.md)

**Result.** In the signed harmonic system take any finite number of disjoint packets, each carrying a triple of middle cuts as in [CP108-R](independent-blocks.md). Use their sign coarsenings. Allow arbitrary sums, intersections, projections and rational row maps, with no bound on the number of packets or the size of the diagram. On this generated domain there is one integral model with a row-additive nonpositive degree, all actual normalized Smith data, the cut and injection estimates, and compatibility under every deletion of inputs. It is invariant under independent replication, changing the amplitude pattern *inside* any packet simultaneously for its three directions, the permutation of the packets and independent relabeling of each triple. In particular it works for the seven steps in CP110-R §3, **retaining** the nonzero index there.

For the stronger column estimates use the following admissible inputs. A scored flag is a convolution of two-level flags, at most one chosen direction per active packet, allowing arbitrary scores with that direction higher. One may coarsen by any increasing score function, put arbitrary common shifts on the columns and choose unrelated active sets and amplitudes in different columns.

* The weighted comparison holds when each column separately uses at most 145 active packets, even if the combined support is arbitrarily large. It holds simultaneously for all ordered regradings priced against a fixed admissible allocation, as in [CP109-U](continuous-allocations.md).
* The elementary entropy and successive-column estimates hold when each elementary starting step separately uses at most 583 active packets. The number of rows and subsequent columns is unrestricted.

The per-column hypothesis matters. Applying the old bound to the union of the supports would give no estimate on these families. The proof uses a determinant on successive **quotients** and the stability of the unused tensor factors. It does not need a totally unimodular basis for a large tensor.

## 1. Common labels and arithmetic

Choose the standard free plane with the three primitive directions and determinant-one metric
$$
          G=3^{-1/2}\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.
$$
For $m$ packets use its $m$th tensor power $L$ of dimension $d=2^m$. At every finite stage each actual packet lattice is integrally a standard triple times an unused free multiplicity space by [CP110-R §2](seven-replicas.md). Take the tensor of these splittings. Every row expression in the middle cuts, including the coarsenings and all their convolutions, is exactly the corresponding expression on $L$ tensored with the multiplicity space. Indeed the assertion is true on generators and remains so by taking a basis of the unused space. Saturation commutes with the same operation. Local indices and Smith multiplicities thus repeat with the same normalization already before passing to the limit. The real metric is a replacement on these labels. Nothing here transports the old divergent metric through an unbounded change of basis.

For a rational subspace of a row power use minus the primitive log volume divided by $d$. It is nonpositive by stability for all powers, [CP099-D3](parity-powers-and-entropy.md), and row-additive by orthogonality. Appending a free packet repeats both the normalized log volume and the local lists since the new metric has determinant one. This defines the system on the union of finite supports. It gives the same answer on every subexpression regardless of which larger list of packet tests was used. Isometric integral symmetries permute the directions in each packet. The lattice identification for a triple differs from another by a common multiplicity change once the three marks are fixed, since preserving both axes and their diagonal forces the same map on both. Thus there is no dependence on that choice for derived diagrams. Each fixed finite template has ordinary integer matrices, so all relevant successive indices have finite prime support.

The cut estimate follows by projecting off the vertical kernel, then saturating the image. For an injection use the Jacobian on the row subspace, bounded in log by the sum of positive log singular values on rows multiplied by $d$, after factoring out the maximum entry. The estimate of [CP108-D §3](anchored-flags.md) applies with correction zero. These statements cover arbitrary derived subspaces. No requirement of zero height on every named line has been imposed. For instance one high line costs $\log(4/3)/8$ in normalized height. This differs from a convention that reassigns zero height when the other two directions disappear. In this note the ambient packet data are retained on restriction. As CP110-R shows, even the finite indices would be inconsistent if all derived rational isomorphisms were made integral after forgetting the packet data.

## 2. Quotient estimate for active columns

Use $B$ of full row rank $r$ with groups indexed by $i$. For each group $i$ let $b_i$ be its number of active packets. Give the active words their score order, refining ties by putting higher letters first in the product partial order. The quotient for one active word $\omega$ in the resulting flag is a copy of the unused lattice with all lengths multiplied by
$$
          \exp(\ell_{i\omega}),\qquad
 \ell_{i\omega}=\lambda_0\sum_{j=1}^{b_i}\epsilon_j(\omega),\qquad
                \lambda_0=\tfrac14\log(4/3).
$$
Here a high letter has sign $+1$. This follows by the triangular orthogonalization in CP099-D3. The quotient lattice identification is integral because an active product basis is unimodular, including at ties. Its metric is the orthogonal quotient metric. The unused lattice has dimension $d_i=d/2^{b_i}$ and is stable.

Order these word blocks across all groups, respecting the within-group orders. At a block let $k_{i\omega}$ be the rank increment of the image of the new word under $B_i$ modulo the previous rational span. The map factors through the word quotient. The kernel there has a primitive integral lattice of rank $d_i-k_{i\omega}$. Choose an integral complement to this kernel in that word quotient and lift it to the input step. Their images over all blocks form a full rational basis in the target lattice. Let $D$ be its absolute determinant in a volume-one frame and $m_i=\sum_\omega k_{i\omega}/d$.

One can orthogonally project each chosen input off the preceding input words and then off its quotient kernel without changing the full absolute determinant. Indeed the corresponding changes in its output lie in the preceding rational output span. The volume of these projected $k_{i\omega}$ vectors in the word quotient is
$$
          \frac{\exp(d_i\ell_{i\omega})}
               {\operatorname{vol}(\text{kernel lattice})}
                        \le \exp(k_{i\omega}\ell_{i\omega}) .
$$
This is where stability eliminates the number of inactive packets. Orthogonal frames for different words of the same column are mutually orthogonal. Apply the block trace estimate [CP099-D2 (4)–(5)](parity-powers-and-entropy.md) on the coefficient side after factoring out these volumes. There is one supported transport $w$ with row sums one and column sums $m_i$ for which
$$
 \frac{\log D}{d}
 \le C(B,w)-\frac12\sum_i H_2(m_i)
       +\sum_{i,\omega}(k_{i\omega}/d)\ell_{i\omega}
 \le C(B,w)-\sum_i\left(\tfrac12 H_2(m_i)-\lambda_0 L_{b_i}(m_i)\right).
 \tag{1}
$$
Here $C=\sum w_{ji}\log(|B_{ji}|/w_{ji})$, $H_2$ is binary entropy, and $L_b(u)$ is the upper fraction-$u$ integral of the sum of $b$ fair signs as in CP099-D3, with $L_0=0$. The last step maximizes over $0\le k_{i\omega}/d_i\le1$ of the prescribed mean. The bracket is nonnegative through 145 by the [exact CP099 certificates](../../computations/CP-099/check.py). More generally one can keep the actual first bound or use any larger widths for which the displayed sum of brackets stays nonnegative.

For an arbitrary ordered regrading, the same integral choices bound the local optimum from below by their achieved score minus $d^{-1}\operatorname{ord}_p D$. Indeed each lifted vector is in the corresponding filtration step, hence a combination of generators of at least its assigned score. In the scaled valuation ring its scaled image belongs to the tested lattice. No integral orthogonal projection was used for this local argument. The global bound follows by summing valuations with weights $\log p$.

**Every allocation.** Keep the within-group word orders. Take the convex hull of all block-increment vectors from interleavings. Its downward closure in the within-group orders contains every admissible ordered allocation on the original score levels. To see this project the vectors to the original levels and separate as in CP109-U. A separator gives a weakly increasing regrading plus arbitrary per-group constants. Sorting the word blocks by that score, respecting every within-group order, attains the entire rank integral by greed. The tail inequalities bound the allocated score by this integral, a contradiction. Thus one mixture dominates the allocation with the same group masses. Apply (1) to each interleaving, average transports and use concavity of $C$. The saving is the average of the brackets, evaluated before averaging. This proves the claimed all-prime inequality with the supremum over increasing regradings inside the sum. All constructions are unchanged by further whole-packet padding.

## 3. Elementary and successive comparisons

An elementary step of mass $u$ consists of whole active words with all unused factors. Its normalized log volume is at most $\lambda_0 L_b(u)$ by the same orthogonalization. It is nonnegative by stability and at most $H_2(u)$ through $b=583$ by CP099-D3. Now use [CP099-D1](parity-powers-and-entropy.md) on all initial rows. Each kernel has nonpositive degree independently of the size of the union. This proves the successive-column inequality with one entropy matrix and the actual prime lengths. The elementary choices can be independently changed or deleted without rerunning the arithmetic construction.

**Limits.** The 145 and 583 cutoffs are sufficient for these estimates. Neither is asserted necessary for the comparison axioms. The system includes all independent replications inside the signed packets and all actual primitive sums on the generated domain. It does not cover interchanging a raw Gaussian convolution with convolution after sign coarsening, arbitrary product-alphabet permutations, or unrestricted support within one elementary input. No claim is made of a universal arithmetic field.
