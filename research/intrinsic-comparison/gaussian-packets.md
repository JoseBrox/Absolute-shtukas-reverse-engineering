# CP112-G. A Gaussian comparison on the original lattices

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-112-gaussian-and-alphabet.md) · [Application](gaussian-periods.md)

We prove the [CP111-R (3)](replicated-degree.md) inequality, with a stronger constant, for the following family of **raw** harmonic Gaussian cuts. The input scores in a packet are summed **before** thresholding. We also obtain all ordered weighted comparisons on the resulting packet flags. The result uses integer changes of basis on the actual primitive lattices, so it controls the prime losses even before truncating them. It has a restriction on the relative thresholds. We give an explicit boundary in §6.

## 1. The Gaussian inputs

Use any finite number of disjoint packets, with countably many available. Within each packet take any number of four-letter blocks with fixed positive amplitudes. Take the three balanced signed profiles of [CP108-R §2](independent-blocks.md), in any simultaneous relabelings, so that each block uses the three distinct primitive directions. Convolve with the harmonic weights of [CP105-R §6](four-letter-filtrations.md) and sum over the packet. Let $\sigma^2>0$ be the sum of squared amplitudes in the packet, in the normalization giving unit sign variance per block. We call the three directions $P,Q,R$.

Use the three zero cuts. Also use as many cuts as desired on $P,Q$ subject to the following rule. For one common affine Gaussian variable $T$ in the packet take additional thresholds
$$
                  aT\text{ on }P,\qquad -bT\text{ on }Q,
                         \qquad a,b\ge0.                       \tag{1}
$$
The choices within each arm need not be the same. In particular $T$ can be constant. More generally the thresholds can be functions of scalar samples provided **pointwise** all those on one arm are nonnegative and all those on the other nonpositive, with a common choice of sides for the list. We use only scalar samples independent of the sign amplitudes. The $T$'s can be correlated with each other. In (1) linear combinations of independent discrete-partition coordinates are available directly from the signed chains, by shifting all inverse-profile thresholds on each block. Constant terms are external step thresholds. Thus (1) includes actual Gaussian inputs even when the choice of sides changes with the sample. Arbitrary functions are an extension of the mark language only.

One may condition throughout on additional disjoint factors in a common integral splitting, for instance whole blocks using at most two orientations. Their words can supply extra threshold shifts if the same pointwise rule holds. Include any elementary steps depending only on those split factors. Each original elementary row is a cut on one packet with these allowed shifts or a split step. Different rows may use unrelated packets. The number of rows and all integral column maps mixing the packets are unrestricted. Within a packet an input can use arbitrarily many original noncommuting blocks.

For a fixed finite list on this domain put $u_j=r(U_j)$, $c_j=1-u_j$, and let $d_i$ be the successive rank increments as in [CP111-D](column-degree.md). Write $H$ for binary entropy and set
$$
 \lambda_0=\tfrac14\log(4/3),\qquad
 \eta=\lambda_0/(2\log 2)<0.052.
$$

**Theorem.** For any terminating successive list there is one supported transport of row masses $c_j$ and column masses $d_i$ such that
$$
 \sum_i q_{v_i}(S_{i-1})\le
 \eta\sum_j H(u_j)+
 \sum_{ji} w_{ji}\left(\log |v_{ji}|+\tfrac12\log(c_j/w_{ji})\right).
                                                               \tag{2}
$$
Omit zero terms. All moduli use this same allowance. There is a common nonpositive degree on all generated spaces, with exact cuts, and the total indices and residue ranks are those of the original labels. The system respects every deletion and the independent packet refinements of §4. The stronger coefficient here comes from the one active plane per elementary row in each conditional summand. It is not a comparison of the constants on identical domains in CP111-P §5 and this theorem.

## 2. Simultaneous integral reduction

Fix a finite stage and sample. The lattice of a packet is the tensor of the free planes. Split each factor by the $P,Q$ lines, a unimodular frame. A word has score $s$ for $P$ and $-s$ for $Q$. Scores zero have probability zero and can be discarded simultaneously at all stages. Write $L_+,L_-$ for the two halves, each of rank half the packet rank by complementing words.

The zero step for $R$ is integrally complementary to each of $L_+,L_-$. Indeed the same two-line splitting applies to either other pair. A change of complement to a high line in a factor does not change the lattice of any upper step. Every replacement uses that word or one with more high letters, with integral unit diagonal. Thus $R_0$ is the graph of a **unimodular** isomorphism $K:L_+\to L_-$. Its entries need not be small.

If $T\ge0$ retain the original word basis of $L_+$ and give $L_-$ the basis of its images under $K$. Every $P$ refinement uses only coordinate vectors of $L_+$. Every $Q$ refinement contains **all** of $L_-$ and some of these same $L_+$ vectors. Therefore on each resulting plane, with $x>0$ the retained word score,
$$
\begin{array}{c|c}
\text{step}&\text{integral module}\\ \hline
 P_{aT}&\mathbf Z e_1\ \text{if }x\ge aT,\quad 0\ \text{otherwise}\\
 Q_{-bT}&\mathbf Z e_2+\mathbf Z e_1\,\mathbf1_{\{x\le bT\}}\\
 R_0&\mathbf Z(e_1+e_2).
\end{array}                                                     \tag{3}
$$
For $T<0$ retain the basis of $L_-$, use $K^{-1}$ and interchange $P,Q$ and the axes. Zero cuts are included in both prescriptions. This works also for arbitrary chosen subsets of words on the retained half, keeping the other half either wholly present or wholly absent as stated. It is essential that one never has to put two unrelated word orders on the transported half.

Tensor these decompositions over packets, conditioning first on any split factors. Every sample is now a direct sum of cells with lattice $(\mathbf Z^2)^{\otimes m}$ for $m$ packets. The same splitting is used on every row and before any scalar map. In particular sums, intersections, kernels, images, primitive intersections, reduction and local image cokernels are computed componentwise. Unlike changing lattices on the separate faces of a rational diagram, this computation preserves all original indices. The integral basis change may be very large over the reals. We use an auxiliary metric on the new frame and never charge the determinant of its restriction from the original metric.

## 3. Exact law and degree

After weighting by dimension, a uniform retained word has the law of the absolute score of a uniform word, even conditional on the absolute amplitudes, by complementation. Averaging the latter amplitudes restores independent signed normals, so $x$ has law $|\sigma Z|$, $Z$ standard normal. Different packet words are independent conditionally on the shared scalar coordinates. For the affine Gaussian system this is true at **every** finite stage. In particular no limiting central limit approximation is needed for the rank law. The split spectator extension uses the corresponding joint law in its common splitting.

On each plane use the determinant-one Gram matrix
$$
                    3^{-1/2}\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.
$$
Use its tensor product on cells and orthogonal sums on rows. For a generated subspace put $h$ equal to the expected log volume of its primitive lattice in these coordinates divided inside the expectation by the cell dimension. Use degree $-h$. The cells are stable in every tensor power by [CP099-D3](parity-powers-and-entropy.md). Briefly, a primitive lattice of smallest slope below the ambient slope would, by submodularity of log covolume and maximal dimension among minimizers, be invariant under all integral isometries. Minima exist by discreteness of exterior powers in each dimension. The independent $S_3$ actions on the planes act irreducibly on their tensor product, since the plane representation is absolutely irreducible and the groups act on separate factors. Hence the ambient slope zero is minimal. Successive row projections extend nonnegativity to row powers.

Every elementary step on a cell is empty, full, or a single line tensored with all other factors. Its normalized log volume is respectively $0,0,\lambda_0/2$ and its normalized rank is $0,1,1/2$. Therefore $h(U_j)\le\eta H(u_j)$ by concavity. Apply the projected determinant calculation [CP099-D1 (1)](parity-powers-and-entropy.md) on each cell. Its kernel terms are nonpositive and its overlap factors are at most one. Average the transports. The perspective entropy $w\log(c/w)$ is jointly concave. This proves (2). If termination holds in the averaged rank, failure has probability zero since the deficits are nonnegative. Equivalently one can append unused full identity columns at the end. This argument bounds the **entire** sum on each finite diagram. It avoids the order $\sqrt{n/H_n}$ elementary volume in the original metric of [CP105-R §7](four-letter-filtrations.md).

For clarity, the degree is independent of the expression on this domain. Use the fixed measurable cell coordinates in (3) and their products. For a fixed finite expression only finitely many lattice templates occur, determined by the masks. Equality in rank gives equality of the subspaces almost everywhere on these templates. Their primitive heights and costs agree. Adding an inactive packet tensors with a determinant-one full lattice, preserving the normalized measurements. Direct sums give additivity. On a projection with vertical kernel, orthogonally remove the kernel and project. The image volume can only decrease and its index in the primitive image is the actual cost. This gives CP111-D (4) at unit prices with no slack. For an injection use volume expansion on the subspace and saturation as in [CP097-L §3](finite-rank-defect-bridge.md). Alternatively [CP111-D](column-degree.md) with (2) gives the priced version on the generated domain with the smaller initial allowance. This latter existence assertion need not select the same numerical degree.

## 4. Replication, restrictions and local operations

The cell law depends on the total squared amplitudes, the scalar joint law and the mark rules (3). Splitting any block into independent copies with amplitudes whose squared sum is unchanged, with the same simultaneous changes of directions, preserves all these data. In particular arbitrarily many independent integer powers with the prescribed normalization work. Permutations within the four-letter blocks act on the three lines by the standard integral isometries. Exchanging the retained half when all extra steps are absent changes the coordinates by swapping the two axes. Different common identifications of the two halves respecting all three middle lines act by a common multiplicity change. The formula for a given named family uses one simultaneous decomposition even after deletion. When retained half coordinates are selected by refinements, any change of multiplicity basis respecting their coordinate subsets gives the same answer because the Boolean cell dimensions are fixed by their intersections and inclusion-exclusion. No action identifying arbitrary new packet factorizations is asserted.

For every fixed diagram, its finite set of cell templates bounds both the prime support and Smith exponents, uniformly in the number of copies within the packets. Over each residue field reduce the same primitive modules and extend scalars. Images lie in the reductions of their rational saturations. The normalized loss of rank is the number of positive local Smith orders divided by dimension, bounded by the local length. Entrywise Frobenius fixes all reduced integral marks and intertwines the twisted scalar maps. At any finite modulus the contractions of CP111-D §1 extend the primitive reductions from rank classes to their metric closure. The degree assertion is on **generated** spaces. It does not assert continuity of full heights on the closure.

## 5. Weighted and tensor readings

One can use arbitrary finite scored flags whose steps on each cell are zero, full or one of the marked lines on **one** packet times all unused factors. Different columns may use different packets and shifts. Nested nontrivial half steps in a given column must coincide on a cell. In particular the Gaussian cuts above can be retained as two-level flags, or collected into the indicated one-sided chains. This does not allow every cut of each of the three original Gaussian flags.

Let $B$ be an integral matrix of full row rank. Use the actual scaled valuations of [CP109-F](filtered-bodies.md). For any feasible ordered allocation $\nu$ of [CP109-U](continuous-allocations.md), write $m_i$ for the column masses. One supported transport $w$ with these column masses and row sums one satisfies
$$
 \sum_p\log p\ \sup_\phi\{\nu(\phi)-\Delta_p(\phi)\}
       + (1/2-\eta)\,\mathbb E\sum_i H(M_i)
 \ \le\ \sum_{ji}w_{ji}\log(|B_{ji}|/w_{ji}).                    \tag{4}
$$
Here $M_i$ is the selected mass within a cell and interleaving in a dominating lift, $\mathbb E M_i=m_i$. Use the actual mean of the saving before mixing. The $\phi_i$ range over increasing regradings of the given levels, independently at every prime.

Indeed refine an active plane by its line first. Its two quotient blocks have equal dimension, log length shifts $\lambda_0,-\lambda_0$ and stable unused factors. Inactive columns have zero shifts. Apply the quotient determinant argument of [CP110-D §2](packet-arithmetic.md) to any interleaving. The selected log volume contribution is at most $\lambda_0\min(M_i,1-M_i)\le\eta H(M_i)$ by concavity on the two halves. The block trace bound pays the right side minus half the column entropies. The chosen lifted basis is integral for the local bound and the orthogonal projections are used only for the real estimate. To lift a general allocation, take the convex hull of all interleaving selections on the finitely many cell patterns, allowing mass to move down each column. Separation from this hull would give a weakly increasing score per column with arbitrary constant part. Greedy sorting in that score attains the full rank integral on each pattern, which bounds every feasible allocation by the tail inequalities. This contradiction proves the lift. Mixing and concavity give (4). For finite levels with arbitrary real assignments the same proof applies. This argument requires a fixed finite list of levels and masks.

Thus the same integer arrays give the rational rank, residue ranks, actual two-site pivot law, ordered allocations, successive losses and a degree. To read the gaps on Witt coefficients take the separate linear quotients at a positive weight $d$ and divide the arity-$s$ coefficient by $d^{s-1}$ before reduction, as in [CP108-W](witt-placed-loss.md). At two sites use $w\log\sum_i e^{d_i/w}$ on each actual pivot list, with $d_i$ the negative pivot valuations, as in CP109-F. Tensor products use the sums of pairs of pivot values, and common direct sums concatenate them. The arithmetic rank readings use dimension averages, not an average of soft maxima. These operations and their integral matrices survive on the same labels. No general identification with the selected law on all multipartite tensors or a completed local building follows.

## 6. Boundary

If $P$ and $Q$ both have positive refinements, the word order on one half must in general be compared to the transported order through $K$. If $R$ also has proper refinements, (3) alone gives no basis respecting them. Even a single nonzero threshold on all three arms may leave this proof. The [six-row example](six-row-boolean-certificate.md) excludes a proof by bounding every arbitrary finite sample separately. The complete CP111-R (3) is still open. [CP112-X](alphabet-obstruction.md) shows why even a full proof on the original chart would leave a distinct obstruction to arbitrary changes of alphabet.
