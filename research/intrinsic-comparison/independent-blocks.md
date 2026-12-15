# CP108-R. Independent powers on interacting signed flags

15 December 2026 · Main/D · [CP-108](../../checkpoints/CP-108-replication-and-witt-comparison.md) · [CP105-R](four-letter-filtrations.md) · [CP107-R](uniform-powers-and-wronskian-ranks.md) · [Compatible arithmetic](anchored-flags.md)

## 1. A failure at the powers 1 and 4

Take two independent four-letter blocks. In each, use the three balanced signed profiles with entropy levels $(s,-s)$ in inverse-profile order, scaled to amplitude one. Their scalar part vanishes by $2u_B=u_1$. Label the three lines by $0,1,\infty$. Column $i$ takes the sum of profile $i$ on the first block and profile $i$ on the second. Use the same threshold $-2c$ on all three, where $c=1/200$. Denote their steps by $U_i$.

**Theorem.** In the uniform sequence of CP107-R, the lower limit of the normalized dimension of $\bigcap_i U_i$ exceeds the upper limit after replicating just the second block four times with the prescribed factor $1/2$. This refutes independent replication for every ultralimit of this sequence with ordinary disjoint tensor composition. The three individual dimensions agree in the limits. The scalar column matrix with columns $(1,0),(0,1),(-1,-1)$ has image dimension $\sum_i\dim U_i-\dim\bigcap_i U_i$ by its kernel. Thus a single matrix test suffices.

**Proof.** With $n$ equal positions in each block the unpowered problem regroups into a single string calculation on $2n$ positions with denominator $\sqrt n$. The simultaneous binary-form decomposition of CP107-R §2 assigns a common full step in all three orientations on every string of degree at most $2c\sqrt n$. The resulting lower limit is at least $F(\sqrt2 c)$, where
$$
 F(a)=\sqrt{2/\pi}\int_0^a t^2 e^{-t^2/2}\,dt .
$$

After replication use the independent string decompositions for $n$ and $4n$. Write $m,l$ for their degrees and $r=m/\sqrt n$, $s=l/(2\sqrt n)$. The constituents are bihomogeneous forms of bidegree $(m,l)$ on $\mathbf P^1_x\times\mathbf P^1_y$. A marked factor corresponds to vanishing at its zero. Coordinates on the two lines may be chosen so the three pairs of zeros are $(0,0),(1,1),(\infty,\infty)$. In local coordinates at each pair the allowed Taylor terms have exponents
$$
                i+j/2\ \ge\ w\sqrt n,\qquad w=(r+s)/2-c.              \tag{1}
$$
Indeed their scores are $(2i-m)/\sqrt n+(2j-l)/(2\sqrt n)$. The monomial condition also holds after changing the local trivialization by a unit.

Suppose a nonzero form belongs to the three steps. Restrict it to a general member of the pencil
$$
   \big((1-2y)+t(2-3y)\big)x+y^2+t y^3=0.
$$
After homogenizing to degree three in $y$, this is generically the graph of a degree-three map to $x$. For $t\ne0,-1$ the leading cubic is nonzero and the linear coefficient and constant in $x$ have no common finite zero (exclude $t=-1/2$ as well). At infinity the cubic term is nonzero. The determinants of the two generating pairs give $-2y^2(y-1)^2$, so the graphs are distinct. Only finitely many can be components of a fixed nonzero form. The map takes $0,1,\infty$ to themselves with order at least two in the respective local parameters. At $1$ the sum of the two coefficients vanishes to order at least two, and at infinity use the reciprocal of $x$. Thus the pullback is nonzero of degree $3m+l$ with order at least $2w\sqrt n$ at each point. Consequently
$$
                     6w\le 3r+2s,\qquad s\le6c .
$$
For each of the three vertical fibers the original form is divisible by its equation to order at least $(w-s)\sqrt n$ when positive, since $j\le l$. To see this globally, each coefficient of smaller $x$-order is a polynomial of degree at most $l$ in the affine $y$-chart and all of its coefficients vanish. Hence $3(w-s)\le r$, or $r\le3s+6c\le24c$. This includes the case $w\le0$.

Bound the intersection by the whole constituent on this rectangle and by zero outside. Independence of the two dimension-weighted string measures gives upper limit $F(24c)F(6c)$. With $a=\sqrt{2/\pi}/3$ we have $a u^3e^{-u^2/2}\le F(u)\le a u^3$. For the chosen $c$ the upper bound divided by the lower bound is at most $a144^3 c^3 e^{c^2}/(2\sqrt2)<1/10$. The individual laws converge to the same centered normal of variance two by the ordinary central limit theorem. This proves strict separation without a conjecture on generic interpolation. ∎

This example uses bona fide signed steps of the rank and elementary-degree domain. It makes no claim of failure on the smaller positive domain of the weighted comparison. In particular no construction that is power invariant can agree with **both** of these joint uniform ranks. Whether their one-block restrictions already differ is a separate question.

## 2. Positive theorem for simultaneous arithmetic

Use the harmonic sequence of CP105-R §6, over $\mathbb Q$. Finitely many active blocks carry arbitrary positive amplitudes $a_j$. On each block label the three signed balanced orientations by a permutation of the three distinct marked lines. For each $i=1,2,3$ form the **sum over all blocks** of the corresponding profiles with amplitudes $a_j$. Replicate any set of disjoint packets with independent positive integer counts $q_j$ (constant on each packet), with the same moves and scaling across the three profiles. Allow the whole-block moves of CP105-R. All three profiles involve every active block.

The zero cuts $C_i$ are pairwise complementary at every finite stage almost surely. For any two, the tensor product of the two-line bases is unimodular, their scores are negatives of one another in this basis, and ties have probability zero by independence and the continuous amplitudes $|Z|$. This holds simultaneously for any finite list before and after the allowed moves. The limit therefore still contains a genuinely nonsplit triple. A distributive lattice cannot have three distinct pairwise complementary half spaces.

Take the zero cuts, **arbitrarily many** additional positive cuts in one orientation, and at most one additional positive cut in each of the other two. Alternatively take arbitrarily many positive cuts in each of two orientations and just the zero cut in the third. Allow deletions, repetitions, endpoints and the dual all-negative lists. For two unrestricted refining chains, one may take either sign on either arm, counting a two-sided refinement of one arm as two chains. For this class the following are invariant under the independent powers, on one system of replacement labels:

1. All rational row-diagram ranks, pairings of diagrams by sums and meets, and the corrected degree of [CP108-D](anchored-flags.md).
2. The joint local measurements there, including simultaneous reductions, all Smith exponents with normalized multiplicity, all-prime indices and finite scored column comparisons.
3. The normalized Witt lengths and restriction-invariant finite-scale placed cut values for fixed diagram maps in Section 5 of [CP108-W](witt-placed-loss.md) on the same labels.

**Proof.** Compare finite systems on a common padded tensor, undoing the permutations on corresponding positions simultaneously. For one block the replicated weights at position $h$ are $(q_j\lceil h/q_j\rceil H_n)^{-1/2}$ up to $q_j n$. The squared distance to the zero-padded original weights is at most $2\log q_j/H_n$ by CP105-R. For a single orientation in its own tensor basis the scores at a uniform word are thus jointly normal with equal variance $\sigma^2=\sum a_j^2>0$ and difference variance at most $2\sum a_j^2\log q_j/H_n$. Indeed the uniform signs absorb the absolute values of the independent normals. The average score is independent of the difference, and has variance at least $\sigma^2/2$. A threshold disagreement forces that average into an interval of length the absolute difference. Its probability is bounded by
$$
        \frac{1}{\sigma\sqrt\pi}
          \left(\frac{2\sum_j a_j^2\log q_j}{H_n}\right)^{1/2}.          \tag{2}
$$
The zero profile is deterministic. Normalized rank distance on subspaces is the dimension of their sum minus that of their intersection, divided by ambient coefficient dimension. This distance contracts in each argument of the operations, by modularity. Telescoping therefore multiplies (2) by at most the number of input occurrences in any fixed row expression, independent of how the orientations interact.

In the next note each mass of a fixed list is a **fixed linear combination of just such ranks**. There are finitely many masses. Every measurement above is their average against a fixed finite list of values, so it has discrepancy $O(H_n^{-1/2})$ for fixed counts and measurements, before passing to the common limit. This includes the full prime sum on replacement labels because only finitely many Smith lists occur for a fixed template. It uses no exchange of prime and stage limits on the original labels. ∎

In fact (2) also proves convergence to the **same** measurements for triangular arrays of replication counts with $\max_j\log q_j=o(\log n)$ on a fixed list of blocks. Counts may grow at different rates. The comparison uses the same fixed number of input slots after convolution, so the number of terms in the telescoping bound does not grow.

Whole-block relabeling, simultaneous permutations of the profiles and disjoint independent scalar contexts are harmless, the latter by conditioning when the tested cuts stay in the specified class. The theorem does not give arithmetic on the union of arbitrary different amplitude patterns, arbitrary extra mixed-sign refinements, arbitrary products of two already constructed arithmetic diagrams, or permutations mixing letters across the packet decomposition. CP105 still gives rational replication beyond these arithmetic hypotheses.
