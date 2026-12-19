# An integral controlled relabeling on a selected sixteen-letter diagram

**A common integral construction for a specified mixed diagram, with a different score law.** It extends the literal shared bit lattice and realizes an actual nonlinear relabeling on observations from all three pairings. It has uniform finite arithmetic and real comparison bounds on these observations and their fixed scalar rows. It does **not** preserve all the original comparable-pair laws, so it is a candidate for testing a redesigned comparison, not a solution of the original sixteen-letter problem.

## The common lattice and an integral parity flag

Use the [shared bit bases](common-bit-atlas.md) with the same finite even symmetric list of bit scores at each site, of mean zero and variance $h=\log2$, converging to the Gaussian marginal. The top half of each list represents bit 1. Take their literal tensor product with independent private scalar registers. Every pure bit flag and mask is therefore the original shared flag tensored with a free factor.

Fix an edge and a center $b_i+b_j$. In its bit-coordinate basis, sort by decreasing first score. The endpoint exchange reverses the order and the list of second scores. For each reverse pair $e,e'$ assign the higher parity step to the line spanned by $e+e'$ and the lower step to the full plane. Retain the middle line alone if there is one. The parity scores of those two steps are the larger and smaller of the two bit scores. For comparison with either bit, take its own higher coordinate and the parity line $e+e'$. This gives an integral basis in which the two flags are oppositely ordered. Summing over centers gives the exact empirical product histogram of the two scores; it works with either bit. The endpoint exchange fixes the parity flag even though it need not fix a chosen complementary line. Its equivariance is a statement about flags and transported maps, not an extra assertion about a preferred projection.

## Scores and an actual transport

For the unbalanced partition that reads $i$ and also reads $j$ when bit $i$ is zero, use
$$
P_{i;j}=b_i+\frac1{\sqrt2}\begin{cases}b_j& b_i<0,\\ z_i&b_i>0,\end{cases}
$$
where $z_i$ is an independent scalar of the same law as the bit list. For the singleton marking both bits positive, put $\alpha=\mathbb E[b\,1_{b>0}]$, $c_0=-4\alpha/3$, and set $M_{ij}=b_i+b_j$ when both are positive and $c_0$ otherwise. Write $s=H_{\rm bin}(1/4)$. Its variance is $v=h/2+(10/3)\alpha^2$, which exceeds $s$ for sufficiently fine lists. Use
$$
U_{ij}=\frac{s}{v}M_{ij}+\xi_{ij},
\qquad \operatorname{Var}(\xi_{ij})=s-s^2/v
$$
with independent centered scalar registers $\xi_{ij}$ of identical laws, tending to the indicated Gaussian law.

Let $\tau$ swap the complete level indices at sites 2 and 3 only when bit 1 is positive. Also exchange the private $12$ and $13$ refill registers, on every block. This is a permutation of the literal integral coordinates, inducing the controlled permutation on the sixteen words. It fixes $P_{1;2}$, the parity flag of edge 23, and the spectator marks $P_{1;4},U_{14}$. It carries $U_{13}$ to $U_{12}$. It also carries the nonlinear balanced read
$$
T=\begin{cases}b_2&b_1<0,\\ b_3&b_1>0\end{cases}
$$
to the original bit-2 flag. In particular this transport relates an actual nonlinear word partition to a specified original flag. Cycling sites 2,3,4 and the corresponding scalar registers gives a literal cycle of order three. The analogous controlled swap with anchor 3 carries $U_{13}$ to $U_{34}$ while fixing $P_{3;4}$ and parity on edge 14; this does not assert arbitrary compositions of the nonlinear swaps.

## Arithmetic and the real estimate on the selected diagrams

Fix anchor level, scalar variables, spectator bit 4 and the actual center of edge 23. In the negative anchor region $U_{13}$ is constant on that edge and $P_{1;2},T$ are increasing in bit 2. In the positive region $P_{1;2}$ is constant and $U_{13},T$ are nondecreasing in bit 3. The positive-quarter jump is upward. The two spectator marks are constant on these sections. Thus all cuts of the displayed marks split in one of the integral bit-and-parity bases just described. This includes a genuinely unbalanced observation in each matching, not a pairwise comparison of separate lattices. It does not include both $U_{12}$ and $U_{13}$ on the same positive-anchor section; the target contains the transported flags. Nor does it include both the upper cuts of a bit and its literal complementary lower cuts in this same splitting. The private $z_i$ is independent of the incident parity flag; identifying it with that parity would change the comparison.

For any fixed integral scalar matrix $B$ whose columns act on the displayed cuts, each coordinate in this basis sees the same scalar matrix with inactive columns deleted, say $B_I$. The fixed-depth image length is the average, over those coordinates, of
$$
\sum_{d\text{ nonzero Smith factor of }B_I}(a-\operatorname{ord}_p d)_+
$$
at modulus $p^a$. The primes involved in the index are confined to the finitely many $B_I$. For each fixed $B$ the total log index is bounded by the maximum of the log indices for these submatrices; even allowing different thresholds at different primes gives the sum of their finitely supported primewise maxima. Comparison of individual cuts with limiting laws is by convergent empirical lists at continuity thresholds, or by keeping an exact constant step. The physical permutation transports the same scalar maps, not matrices selected with new column labels after the fact.

Use the Euclidean metric on the original word and private-coordinate basis. The physical transport is an isometry. The splitting bases differ from this basis on each reverse pair by an elementary shear of coefficient one or a coordinate permutation. The norm and inverse norm are therefore at most the golden ratio. For a rank-$r$ lattice the log covolume changes by at most $r$ times the log of this constant; the quotient norms obey the same comparison. The coordinate model gives fixed covolumes for the finitely many $B_I$, so the distortion remains bounded after normalization. This is a same-object finite-real bound for the displayed scalar rows, not a functorial degree for every marked expression.

## Which original laws are not retained

The variances of the two types of scores are $3h/2$ and $s$. For $L=b_i+b_j$, $M_{ij}$ is the conditional mean of $L$ when both scores are positive and only the fact of the complement is observed otherwise. Thus $\mathbb E[M_{ij}L]=v$ and by symmetry $\operatorname{Cov}(U_{ij},b_i)=\operatorname{Cov}(U_{ij},b_j)=s/2$. For the crossed comparison $\operatorname{Cov}(U_{13},P_{1;2})=\operatorname{Cov}(U_{13},P_{3;4})=s/2$, so the sum of the two comparison terms has covariance $s$. This is the compatible value in the [merged-quarter test](quarter-product-obstruction.md), rather than the frozen incompatible value.

But $M_{ij}$ has an atom of mass $3/4$, so the limiting $U_{ij}$ obtained by adding independent Gaussian refill is not Gaussian: dividing its characteristic function by the nonvanishing Gaussian refill characteristic function would otherwise make $M_{ij}$ Gaussian. Also, for the literal discrete score $D_{12}=b_1+b_2$,
$$
\operatorname{Cov}(P_{1;2},D_{12})=h+\frac{h}{2\sqrt2}<3h/2.
$$
This loses even that original comparable covariance. The parity construction also gives an exact rank difference: at zero its top lies in the sum of the two literal bit tops on every reverse pair. The three-cut sum therefore has rank $3/4$ at every even symmetric grid, with unit Smith factors, not the original CP120-S value $5/6$. Correct pair histograms do not remove this difference. Thus covariance agreement on the crossed row cannot substitute for the original within-description laws. One must change the construction or prove why revised laws recover the intended comparisons. No full mixed rank law, arbitrary relabeling identity, original Gaussian score system or Frobenius realization follows.

The [finite checks](../../computations/check_sixteen_letter_controlled_transport.js) verify the sixteen-word permutations, empirical histograms, and a sample with Smith factors $(1,6)$. The arithmetic, real bound and failed Gaussian law follow from the preceding proofs.
