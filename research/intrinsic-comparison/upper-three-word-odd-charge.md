# The first odd-prime charges on three upper-window words

Use the [actual upper common-grade window of CP399](multi-grade-selective-window.md), with the original 168 coordinates and an observed union of three distinct two-positive pair words. No singleton source is observed. This is the same upper-stage pinning as [CP401](upper-two-word-joint-record.md), not the separate weighted real comparison at the CP396 cutoff. We classify odd torsion in the quotient of the integral word lattice by the true joint image. A free equation at a particular prime is not called torsion.

## The shape of any odd charge

Sum the tag copies in each physical endpoint sector. As in CP401, all summed solutions lift on one actual tag per origin. A word with a free port yields a unit column supported on that output alone. Eliminate such rows for purposes of the torsion; that leaves at most a forest of two edges if any row was removed. In each remaining closed word, the contributions from its two endpoint sources have coefficients in $\{0,1,2\}$. A source forced to zero and a zero incidence weight are omitted. Columns are indexed by sources and rows by words.

If the pair graph is a forest, the bipartite graph of rows and source columns is also a forest. In any square minor there is at most one perfect matching: two would form an alternating cycle. Accordingly each nonzero minor is a signed product of powers of two. This includes path and star on the four sites. It also applies to a triangle if even one incidence is zero or one source is anchored. The only possible odd charge has all six weights positive on the closed triangle. Its determinant is the sum of its two cyclic products, both powers of two:
$$
 \det=2^u+2^v,qquad 0\le u,v\le3.
$$
Every relevant proper minor is supported on a forest. Thus the only odd torsion primes are **3 and 5**, and the largest odd primary factors are $3^2$ and $5$. This does not exclude additional dyadic charge or equations at good primes in other configurations.

## Sharp arities on the actual marks

For a prescribed positive six-incidence weight pattern on a triangle, the exact minimum number of stages is
$$
          6+\#\{\text{doubled incidences}\}.
$$
Each upper stage carries at most one tie of any target to its own source. A surviving output coefficient of one or two requires exactly that many tied, nonzero ports at its source, so the count is a lower bound. To attain it, make each single incidence high-only and each doubled incidence high-and-low. On an edge $ij$ with remaining triangle site $k$ and outside site $d$, the internal mark has matching $ij\mid kd$, quarter $ij$, and carry $k$. With $i$ plus and $j$ minus it ties the $i$ high to $x_i$ and kills the opposite low. Its anchor and foreign suppression are in the unobserved $d$ sector. For $(1,1)$ take both opposite internal signs. For a double at $i$ and single at $j$, retain the internal mark just described, add the pure crossed $j$-high tie, and add the crossed $i$-low tie whose foreign suppression is on the outside arm $d$. For $(2,2)$ use two pure crossed high ties and two crossed low ties with outside foreign suppression. Each makes exactly its designated observed tie; the extra zeros avoid every other triangle port. Combining these marks over the three edges gives the independent weights at one common upper grade.

Since $|u-v|$ is at most the number of doubled incidences, the first odd charge cannot occur before **7** marks, the first factor of **5** before **8**, and the first factor of **9** before **9**. Each bound is sharp: orient the triangle cyclically, keep the head weights one, and choose tail weights $(2,1,1),(2,2,1),(2,2,2)$, respectively. All proper word marginals are surjective on each named witness. Also, removing any selected mark frees its uniquely supplied port. Use the other two word marginals and adjust that free port independently; thus every proper stage sublist has image $R^3$. These charges cannot be detected even by checking every pair of words separately.

## Exact depth and physical transport

Write the three cyclic outputs as $y_i=d_i x_i+x_{i+1}$ with indices modulo three. Unit elimination shows that the image is **exactly**
$$
 y_2-d_2y_1+d_2d_1y_0\in(1+d_0d_1d_2)R .
$$
For each choice above the Smith list is $(1,1,3)$, $(1,1,5)$, or $(1,1,9)$. The necessity follows by substitution, and conversely choose $x_0$ solving the last equation and define $x_1,x_2$ using the first two. Any two equations can be solved cyclically using their unit head coefficients. For $R=\mathbb Z/p^h$ and the named determinant $D$, the image size is $p^{3h-\min(h,v_p(D))}$. At $D=9$, $(0,0,3)$ passes at depth one and fails at every depth at least two at $3$; similarly a residual of one fails already at depth one for the determinant-three and determinant-five witnesses.

Transporting both marks and observer by $(23)$ carries the first triangle $01,12,02$ to $01,13,03$, with the same charge. Keeping the old observer after moving only the marks instead reads the old pinned configuration on $01,13,03$ after pulling back. In this example both origins of $03$ are zero, $13$ has an independent free port, and $01$ still has full marginal. The image is $R^2\times0$, and $(1,0,0)$ now lifts even modulo three. Thus the result concerns transported physical cuts, not an invariant of a frozen word name.

[Exact controls](../../computations/check_upper_three_word_odd_charge.py).
