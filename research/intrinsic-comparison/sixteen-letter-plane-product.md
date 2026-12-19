# An integral model for the plane entries of complementary triangles

The [six-cycle obstruction](sixteen-letter-complementary-triangle-obstruction.md) rules out exterior algebras and homogeneous exterior powers in the stated class. A direct sum that also uses products of three marked lines in a plane can escape its inequality. The construction below realizes **all rows of the complementary-triangle type table in which at least one factor is a plane with three marked lines**, and both-spectator independence on that plane. It does not realize the full table.

## Four summands and the physical maps

Identify the observations with the fifteen nonzero elements of $\mathbf F_2^4$. A triangle is the set of nonzero elements of a two-dimensional subspace; two triangles are complementary when those subspaces are. Use the following blocks with normalized rank weights $28,126,35,9$, divided by $198$.

1. Partition the fifteen observations into five triangles. For each of these triangles take a copy of $\mathbf Z^2$ with the three primitive lines $e_1,e_2,e_1+e_2$, and take the tensor product of the five copies. Each mark is its named line on its factor and is unrestricted on the other factors.
2. On the five vertices $0,e_1,e_2,e_3,e_4$, give each of the ten distinct edge labels the cut $d_{ij}\wedge L$ in $\bigwedge^2 L$, where $L$ is the rank-four root lattice. The other five marks are simultaneously zero or simultaneously full, with equal weights.
3. Use the same edges in $\bigwedge^1 L$ and $\bigwedge^3 L$ in equal rank proportions. The remaining five marks are all zero in degree one and all full in degree three.
4. Use a coordinate summand with all fifteen cut signs independent and fair.

Average each block over the actual action of $\mathrm{GL}_4(\mathbf F_2)$ on form labels; a relabeling permutes the corresponding copies and transports the cuts themselves. The rational rank weights are realized by repetition of free integral summands.

For the first block a triangle that is not one of the five groups uses at most one label from each group. In two complementary triangles, each other group has at most two of the six labels. The same holds for a triangle with two independent spectators: if three labels lay in a different group, one triangle label would be the sum of the two spectators, contrary to independence modulo the triangle. On each other factor any two distinct marked lines are an integral basis. The marked diagram therefore splits as a direct sum of products on these lists. Within the graph blocks, a graphic triangle is a primitive plane; the other independent marked edges extend forest bases. Two complementary triangles cannot support a six-cycle on five vertices. The only possible cycles are the individual graphic triangles, so independent parts again extend to integral forest bases. These decompositions are valid after base change to every residue field. They do not give a single choice of complementary cuts for all charts.

## The entries that agree

Write $P$ for the normalized rank of the plane with three lines in a triangle, $M$ for the spectator mismatch on this plane (defined using positive rank operations as in the [obstruction](sixteen-letter-complementary-triangle-obstruction.md#the-obstruction-also-holds-in-individual-exterior-degrees)), and $J$ for the joint plane rank of two complementary triangles. The average over actual marks in each block is:

| Block | $P$ | $M$ | $J$ |
| --- | ---: | ---: | ---: |
| Five marked planes | $1/7$ | $5/56$ | $1/28$ |
| Degree two on five vertices | $4/21$ | $1/9$ | $1/28$ |
| Degrees one and three on five vertices | $1/7$ | $0$ | $0$ |
| Coordinate summand | $0$ | $0$ | $0$ |

Indeed, among 35 triangles five are groups in the first block, and among 280 complementary pairs ten have both triangles as groups. Conditional on such a group, 12 of the 48 unordered independent spectator pairs have both labels in one other group; their signs differ on that whole factor. The other pairs disagree on half the factor. In the graph blocks ten triangles are graphic and fifteen complementary pairs are both graphic. In degree two a graphic triangle contributes plane rank $4/6$ and a complementary graphic pair has joint plane rank $4/6$. Conditional on a graphic triangle, there are 15 pairs of two active spectator edges, 26 mixed pairs and 7 pairs of inactive edges. On the plane in degree two the outside degree is one in rank two: the two active signs are opposite, the mixed signs disagree on half, and the inactive signs agree. In degrees one and three, on the plane all spectator signs agree, by the chosen common values of inactive cuts. There is no joint plane in those degrees.

The stated mixture gives $P=1/6,\ M=1/12,\ J=1/36$. Each of the two spectator marginals on the plane is fair, by the symmetry exchanging simultaneous occupancy and nonoccupancy in these blocks (exterior duality pairs degrees one and three). Hence the four spectator cells on the plane all have equal rank.

Each unordered independent spectator pair extends a given first triangle to exactly one complementary second triangle: take the binary span of the two spectators. In a plane of the second factor every pair disagrees on the plane; in a scalar with one or two active signs, two of its three unordered pairs disagree; in an empty or full scalar, none do. Consequently if $X$ is the rank in which the first factor is a plane and the second is a scalar with one or two active signs, then $M=J+2X/3$, giving $X=1/12$. Symmetry under permutations of the second triangle's three observations and simultaneous reversal of occupancy gives each such scalar type rank $1/72$. The empty and full scalar types each have rank $(P-J-X)/2=1/36$. These are exactly the required plane rows, and the integral decompositions prove them as decompositions of the marked diagrams, not only isolated rank matches.

For a model that attains the complete primitive zero-cut product, an [intrinsic refinement](sixteen-letter-discrete-refinement.md) gives the two discrete quotient flags together on rational grids. The present model does not meet that hypothesis.

## The entries that fail

The common coordinate remainder above cannot complete the comparison. The normalized codimension of the sum of the three named cuts on one triangle is $269/1584$, not $1/6$. The normalized codimension of the six-cut sum of two complementary triangles is $205/12672$, not $1/36$. These two numbers can be computed without selecting any lower complement. In a graph block, when inactive marks do not force the sum to be full, the codimension is $\binom{4-r}{k}/\binom4k$ in degree $k$, with $r$ the rank of the span of the selected active edges. In a tensor of marked planes, a visited factor contributes $1/2$ with a single selected mark and zero with two or more. The [exact replay](../../computations/check_sixteen_letter_plane_product.js) sums these values over the named triangles and complementary pairs.

Keeping the first three block weights and decorations fixed, no choice of the remaining summand can repair both values. Its required contributions to single-empty and joint-empty codimension are respectively $1/396$ and $13/1056$. The joint codimension of a sum of six cuts cannot exceed either codimension for its subsets of three, and averaging over complementary pairs preserves this upper bound. But $13/1056>1/396$. Thus the noncoordinate blocks must themselves change. No full scalar product, common comparison of two discrete quotient flags, or signed and unbalanced comparison follows.

A separate [seven-label graph extension](sixteen-letter-seven-label-extension.md) couples an additional physical mark to two complementary triangle factors while preserving every independent list of those seven labels. It does not repair the missing scalar entries or impose the native spectator distribution.

## A scalar obstruction for the three basic block families

Allow arbitrary mixtures of coordinate blocks, tensors of any subset of the five marked planes in a partition of the fifteen labels into triangles, and single exterior degrees of the complete graph on four or five vertices among $0,e_1,e_2,e_3,e_4$. Inactive marks may be zero or full with arbitrary correlations. Blocks may be carried under any physical linear relabeling.

Let $F_{\rm ef}$ be the average rank on an unordered complementary pair where one triangle is an empty scalar and the other a full scalar, in either order. Here the types are read in the splitting of the positive marks. Then
\[
  J\le\frac1{280}+\frac{24}{65}F_{\rm ef}.
\]
The required product gives $J=1/36$ and $F_{\rm ef}=2(1/6)^2=1/18$, violating the inequality by $121/32760$.

For a block of dimension $d$, sum the unnormalized joint plane ranks and the unnormalized empty/full ranks over all 280 unordered complementary pairs, calling them $Q$ and $R$. It suffices to show $65Q-24R\le65d$. The [exact replay](../../computations/check_sixteen_letter_plane_scalar_bound.js) gives the following checks, minimizing $R$ over all possible inactive records. Coordinate and trivial-degree blocks have $Q=0$.

| Block | $d$ | $Q$ | Minimum $R$ |
| --- | ---: | ---: | ---: |
| 1 active marked plane | 2 | 0 | 0 |
| 2 active marked planes | 4 | 4 | 0 |
| 3 active marked planes | 8 | 24 | 48 |
| 4 active marked planes | 16 | 96 | 252 |
| 5 active marked planes | 32 | 320 | 780 |
| 4 vertices, degree 1 or 2 | 3 | 0 | 0 |
| 5 vertices, degree 1 or 3 | 4 | 0 | 0 |
| 5 vertices, degree 2 | 6 | 60 | 160 |

For a tensor of marked planes, an entire active triangle in either position cannot give an empty or full scalar. In every other pair, each visited active group contributes one allowed basis coordinate: if it has one label in each triangle, those two occupations must be opposite. An unvisited group contributes two coordinates. In a graph block the rank for first empty and second full is $\binom{\dim L-r_A-r_B}{k-r_B}$ in degree $k$, once inactive signs match, where $r_A,r_B$ are the ranks of the included edge spans; reverse the ranks for the other orientation. The joint edge bases give this formula directly. Every partition of the fifteen labels into triangles is equivalent by a linear change of coordinates: take two members as complementary axes and normalize a third to the identity graph. The last two must then be the graphs of the two order-three elements in $\mathrm{GL}_2(\mathbf F_2)$. The replay checks every active subset of a representative partition. The inequality does not cover arbitrary coupled blocks or tensoring the basic blocks with other geometric factors.

A separate [character-basis model of rank eight](sixteen-letter-character-basis.md) gives another integral block outside the three basic families. Its product decompositions hold on the same fifteen labels, but its plane multiplicities are not the target.

## Expanded finite search

A [separate exact replay](../../computations/check_sixteen_letter_scoped_model_pool.js) excludes a larger, but still explicit, finite pool of 6,268 distinct rank profiles. It includes the three basic families, tensor products of pruned five-vertex graph blocks with disjoint marked planes on inactive labels, and the rank-eight character-basis block with the selected canonical pruning decorations enumerated in the script. The last enumeration uses representatives under an affine action and a decoration-only flip to **select a subpool**. The flip is not an equivalence of marked rank profiles; this certificate makes no claim about omitted mates. In fact replacing just the outside label $8$ by the full cut, retaining the other character-basis marks and taking the same dual and label averages, gives an omitted column with score $1524096/322560$, below the target $1581440/322560$. It does not by itself realize the target. Thus the finite certificate must not be extended to all affine prunings. The program evaluates all 1,680 triangle/spectator lists and all 280 complementary triangle pairs, using integral product decompositions of these blocks.

For brevity use $E,S,D,F,P$ for the five types (aggregate the three scalar patterns of a given cardinality in $S,D$). A subscript gives the number of positive spectators on the named triangle, and a pair of letters gives the type on an unordered complementary pair. On the declared pool, the integer replay gives
\[
 4E_0+22S_0+24S_1-2P_1+6EE+5EF+7EP-2SD-2PP\ \ge\ 5499/1120.
\]
The required product gives $353/72$, below the bound by $71/10080$. The check is an exact evaluation of one linear functional, not a reliance on a floating-point optimization result. Run the program with `--inventory` to obtain the indexed profiles and their four-bit rank counts. The finite inequality is not a universal rank obstruction or a claim about carriers built by additional tensor operations.

The subsequent [balanced product construction](sixteen-letter-balanced-product.md) realizes the complete scalar and plane tables by adding new tensor and exterior blocks outside the finite families tested here.
