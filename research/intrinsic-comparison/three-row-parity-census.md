# Order-four torsion and the complete rank-three unimodular parity census

**Scope.** Use the four named bit sites of the binary-level balanced atlas ($L=2$), with the **positive** upper cut of parity on each named physical edge. Take any totally unimodular integer scalar matrix with three rows; every column is labeled by one of the six edge cuts, and there may be arbitrarily many columns. This is a finite model, not a statement for arbitrary integer scalar matrices, more rows, mask columns, general score thresholds, or Gaussian refinement.

**Conclusions.** The two-row result does not extend unchanged: order-four Smith factors occur, even with no scalar coefficient of magnitude greater than one or nonunit scalar minor. In this rank-three language, every nonzero Smith factor is $1,2$, or $4$. The maximum number of factors $4$ is two; the maximum number of factors $2$ is six; the maximum $2$-adic index exponent is six. In particular no odd torsion and no order-eight summand can occur. These upper bounds and the full table below use the stated finite exhaustive computation, independently checked in two exact integer implementations. The example exhibiting **two factors four** has a separate proof by unit elimination that does not depend on the census.

## Integral reduction to 15 states on each edge

If the scalar rank is $k<3$, choose $k$ independent rows with a $k$-column pivot minor $\pm1$. Each remaining row is an integer combination of those rows, as can be read on that pivot submatrix; subtract it to obtain a zero row. Rank at most two is included in the three-row language by adjoining zero rows. For rank three normalize on a pivot basis of columns. The normalized matrix is still totally unimodular: a minor is the determinant of the normalized basis matrix with the corresponding selected coordinate columns replaced, perhaps with column reordering. In the original basis it is the corresponding three-column determinant divided by the pivot determinant. This proof also covers replacements containing an already used basis column (then the determinant vanishes).

Omit zero columns and identify column signs. Each nonzero column is represented by its nonzero support modulo two, with no distinct directions of the same support: if two signs are relatively inconsistent then their restriction to two positions has determinant $\pm2$. There cannot be all seven nonzero supports. If there is a triple-support column, make it all positive by row signs. A column with any given two-element support then has equal signs on its two positions, again by a $2\times2$ minor. The three such positive directions have determinant of absolute value two. Without a triple-support column the claim is automatic.

After an $\operatorname{GL}_3(\mathbb F_2)$ change, a missing point is $111$. The other six supports are the binary directions of the reduced incidence matrix of $K_4$, with coefficient labels $0,1,2,3$ and coordinate label 0 omitted. Lift these six directions to $d_{ab}=e_a-e_b$ in the root lattice $\{x\in\mathbb Z^4:\sum_i x_i=0\}$. We justify lifting the binary equivalence rather than assuming it preserves integer Smith form. The images of the original pivot basis, being independent modulo two, form a unimodular basis of the root lattice: use total unimodularity of the reduced incidence matrix (a square column minor has a leaf/single-entry column to expand along, or column sums vanish). Normalize this graphic lift on that basis. Its supports coincide exactly with those of the original normalized array, and both matrices are totally unimodular.

For two such signings of an identical support, the edgewise sign ratios factor as row signs times column signs. Indeed on a chordless cycle in the bipartite support graph of rows and columns, the submatrix on the cycle has exactly two nonzero determinant terms. Its determinant is even and hence zero by total unimodularity. Therefore the product of sign ratios around the cycle is one. A cycle with a chord is cut into two smaller cycles; inductively all cycles satisfy the same property. Transport signs along a spanning tree in each component to obtain the factorization. It follows that the graphic lift is an actual integral row-and-column-sign equivalent configuration, with all labels retained. For low rank use the elementary rank-two pivot normalization to at most three directions $e_1,e_2,e_1-e_2$ and embed those in the same root lattice; rank zero and one are immediate. Thus there is no hidden restriction on the input scalar columns.

For a given **physical** edge $e$, the span of the selected graphic columns depends just on the partition of the four **coefficient** vertices into connected components. It is the direct sum of the root lattices on the blocks: a tree on a block spans its differences by summing along paths. Either use a star or a path as a basis of each block. There are precisely 15 set partitions. Conversely any family of six such partitions is realized by a totally unimodular matrix, by taking the tree columns of the six choices from the same reduced incidence matrix. Repeated occurrences of a direction on the same physical edge do not change the image. Hence the finite enumeration of $15^6=11{,}390{,}625$ labeled profiles is exhaustive even when the number of scalar columns is unbounded.

## Exact enumeration and checks

In the 16 bit-word basis $e_S$, the positive parity cut on a physical edge $ij$ has generators $e_S$ for $i,j\in S$ and $e_S+e_{S\triangle\{i,j\}}$ for precisely one endpoint in $S$ (take one from each such pair). Tensor these columns by each spanning-tree coefficient column for that edge. This is the actual mixed raw scalar map in the binary atlas, not a substitute based on pair covariances. The map preserves particle number $|S|$, so the five target sectors have dimensions $3,12,18,12,3$ on the base lattice. This makes integer Smith elimination small.

Physical site permutations and coefficient label permutations are integral row operations on the corresponding targets. The latter are the $S_4$ action on the rank-three root lattice, not merely row-coordinate permutations of a chosen three-coordinate presentation. Thus the 576-element product action partitions the profiles into orbits with the same Smith data. The primary implementation enumerates disjoint full orbits, taking the least base-15 restricted-growth-word profile as representative. It calculates the integer Smith forms by direct Euclidean row and column elimination; additions, subtractions and products are exact machine integers with overflow checked at each operation, and all checks passed. Independently a second implementation checks the representative and orbit size, corroborates the number of orbits by Burnside's lemma, builds the actual block matrices using a different coefficient coordinate deletion and path generators rather than stars, and uses SymPy's exact domain-matrix Smith form. These computations agree on rational rank and every nonunit Smith factor on every representative. The spectrum has no prime overlaps between different sectors: every nonunit detected is a power of two, so union of their elementary divisors gives the full list of nonunit invariant factors sorted by size.

| Factors $2$ | Factors $4$ | Orbits | Labeled profiles |
|---:|---:|---:|---:|
| 0 | 0 | 5,376 | 2,509,143 |
| 0 | 1 | 21 | 5,544 |
| 1 | 0 | 8,594 | 4,167,702 |
| 1 | 1 | 45 | 13,842 |
| 1 | 2 | 1 | 48 |
| 2 | 0 | 6,639 | 3,176,963 |
| 2 | 1 | 32 | 10,404 |
| 3 | 0 | 2,724 | 1,257,727 |
| 3 | 1 | 5 | 1,008 |
| 4 | 0 | 585 | 228,368 |
| 5 | 0 | 63 | 19,200 |
| 6 | 0 | 5 | 676 |
| | **Total** | **24,090** | **11,390,625** |

If a profile has rational rank $R$ and counts $v,w$ of factors two and four, the image length modulo any odd prime power $p^a$ is $aR$. Modulo $2^a$ it is
$$
        a(R-v-w)+(a-1)_+v+(a-2)_+w .
$$
All these dimensions and lengths multiply by the common multiplicity of the binary atlas, immaterial after normalization. The exact torsion charge of this one map is $(v+2w)\log2$ before that multiplicity. The sharp bound is $6\log2$, or $(\log2)/8$ per dimension of the three-row target. Repeating one physical triangle independently in each of the three scalar rows gives six factors two by the one-row formula, proving sharpness without the census. This is a bound for this finite raw family, not for a general determinant price.

## Two factors four, without computer assistance

Use physical edges in the order $(01,02,03,12,13,23)$, and set their coefficient partitions to $(A,A,B,C,B,C)$, where $A=01|23$, $B=02|13$, and $C=03|12$. On the one-particle sector the coefficient groups at the four physical vertices are triples of generators $U,V,W,Z$ (coefficient coordinate 0 omitted). An edge relation with label $A$ forces the first coordinate of the sum of its triples to vanish and the second and third to coincide. For $B$ it forces the second to vanish and first and third to coincide; for $C$ it forces the third to vanish and first and second to coincide. These are simply the reduced incidence columns on that physical edge.

Set $U=(a,b,c)$. The relations with unit pivots give, by immediate substitution,
$$
 V=(-a,b,2b-c),\qquad W=(-a,2c-3b,c-2b),\qquad Z=(2b-a,-b,2b-c).
$$
For example $A$ on $01,02$ fixes $V_1=W_1=-a$; the $B$ constraints on $03,13$ fix $Z_2=-b$ and $V_2=b$; the remaining first-order differences then determine the displayed entries. The three unused relations, from coordinate equalities on $13,12,23$, have matrix
$$
     2\begin{pmatrix}
       -1&-1&1\\
        1&-1&1\\
       -1&3&-1
     \end{pmatrix}
$$
on $(a,b,c)$. The inner matrix has determinant $\pm4$, entries generating $\mathbb Z$, and $2\times2$ minors generating $2\mathbb Z$ (all are even, and one is $2$). Its Smith form is $(1,2,2)$, giving $(2,4,4)$ for the displayed relations. The remaining particle sectors cannot cancel these summands because the target and relations split integrally by particle count. The census additionally records that the other sectors in this profile have no nonunit factors. The rank-two conclusion of only order-two torsion therefore fails sharply at rank three.

## Reproduction and references

From the repository root, run the exact [C++ census](../../computations/three_row_parity_census.cpp) and [independent Python verifier](../../computations/three_row_parity_check.py):
```sh
g++ -O3 -std=c++20 computations/three_row_parity_census.cpp -o /tmp/shtukas-three-row-census
/tmp/shtukas-three-row-census audit > /tmp/shtukas-three-row-orbits.txt
python computations/three_row_parity_check.py < /tmp/shtukas-three-row-orbits.txt
```
Keep assertions enabled. The C++ program writes the orbit profile, its size and all summarized Smith readings to the audit file; the Python program uses SymPy. Neither enumeration is a randomized test. The finite normalization argument and the order-four calculation are independent of both scripts.

The earlier binary-atlas one-row arithmetic and the rank-two unimodular census supply the comparison baseline. The graph incidence conventions are the standard reduced oriented incidence matrices; see [Zaslavsky, *Signed graphs*](https://doi.org/10.1016/0166-218X(82)90033-6) for the classical signed-incidence background. The conclusions concern the specified finite tensor cuts, not general geometric comparison or alphabet descent.
