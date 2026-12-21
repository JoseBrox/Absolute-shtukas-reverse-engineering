# One determinant for the marked readings and signed triples

**AP-007.21d.** The [comparison on the original word powers](a-reading-on-the-original-word-powers.md) admits an absolute real determinant degree with the actual image charges, the projection law and the exact law on independent products. We extend it to include the noncommuting middle cuts of [20e](a-product-degree-on-independent-four-letter-blocks.md) on any disjoint pairs of bits. On changing which positions are paired, the degrees coincide on **every common relation**. The proof identifies the precise intersections, including at the unsaturated prime-power levels.

In the resulting domain the two literal binary scores of 21c are positive coordinate scores, one for each of the two tagged input receivers. Their common law follows from the construction there. A binary **contrast between two positions** on the other hand can carry the nontrivial plane metric of 20e. It matters which comparisons are admitted on the remaining positions.

*Persistent’s proof, audited by Euler against the [pinned source](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0837e51c3ed4688d21f2b88469b81431e1de7ad0/research/foundations-rebuild/one-determinant-for-the-marked-readings-and-signed-triples.md).*

## 1. The determinant on the word comparison

Use any fixed finite list of thresholds of the readings of [21c](a-reading-on-the-original-word-powers.md), including repeated appearances of the same readings. The thresholds on a given receiver use one and the same limiting normal variable. Write $X$ for the list of independent $N(0,\log 2)$ variables, one per disjoint receiver under that construction.

A finite system of linear equations with membership in those cuts and hidden variables gives a rational subspace $W(X)\subseteq\mathbb Q^m$ on each of finitely many cells. Use the actual equations on every cell. Put $P(X)$ equal to a basis matrix of its primitive lattice. For row covariance $G>0$ define
$$
      f(S,G)=\tfrac12\mathbb E\log\det(P(X)^tG^{-1}P(X)),
                  \qquad \deg=-f.                                  \tag{1}
$$
This uses the determinant line of the **visible** primitive subspace with its induced metric. Use determinant one in dimension zero. For an actual full-rank sublattice there, add the expected log index to $f$. An arbitrary finite-level image can also be retained as such, with lengths computed by the same averaging of its scalar diagrams.

Formula (1) is the limit of ordinary log covolume per copy on the original word powers. Indeed after reserving the physical positions as in [21c §3](a-reading-on-the-original-word-powers.md#3-fixed-physical-operations-and-changes-of-presentation), the remaining word basis splits each fixed diagram integrally and orthogonally into the physical diagrams on its cells, up to the vanishing error proved there. The metric is $G^{-1}$ on the physical rows and counting on the remaining word indices. Primitive lattices split under the same decomposition. This also proves convergence of the charges of the original integral maps, with the **full prime sum**. Thus a change of integral image is distinguished from a change of equations defining the same image.

At the generic point the rank distance of two such presentations is the expectation of the dimension of their sum modulo their intersection. It is zero exactly for equality of the subspaces almost everywhere. At a finite prime power replace dimension by length. Consequently refining cells, changing presentations by hidden variables and changing the number of unneeded word coordinates preserve (1) and the finite measurements when the represented objects are unchanged. Changing rational row coordinates uses the usual signed index and carries the metric along. These are assertions for fixed finite diagrams. Unbounded heights of varying rational inputs would not follow from rank convergence alone.

The very same threshold calculations hold on distinct individual bits of the rebuilt signed geometry by [the one-frame rule](../intrinsic-comparison/balanced-tests-and-all-physical-flags.md#1-binary-input). This identifies all ranks, finite linear tests and charges for these diagrams. It gives the determinant (1) there as well, without any requirement that the entire signed geometry have an ordinary scalar model.

## 2. A larger domain

Fix finitely many physical bit positions in a common coordinate frame. A chart consists of a partial matching $A$. Use the following generators.

* For each pair in $A$, use the three signed middle cuts of [20d](rational-projective-heights-inside-one-row.md).
* On the unmatched positions use the cuts of arbitrary real linear combinations of the coordinate Gaussians with coefficients all nonnegative, or all nonpositive. This includes both complementary cuts of any one such nonconstant score. Constants are interpreted literally.

Finite lists suffice. One may restrict to the countable grid of the signed geometry or use its rank completion for the individual real cuts. Use scalar equations and existential projections on the same row spaces as before. Denote the resulting rational relations by $\mathcal D_A$. Also allow the corresponding finite systems at any prime power.

Let $D=2^{|A|}$. Every object is a finite assignment of scalar coefficient subspaces $W(X)\subseteq\mathbb Q^{mD}$ on cells of a hyperplane arrangement on the unmatched variables. Here the word “scalar” refers to the $D$ coordinates of 20d, with their actual integral matrix units. The converse holds for every arrangement made with the permitted normals. At a finite prime power replace the coefficient spaces by submodules over $\mathbb Z/p^h$.

Indeed, the unmatched cells split the unit, and every generating predicate is preserved by their projections. This follows for a paired cut by the disjoint product with its two complementary cell conditions. Scalar equations and projection with witnesses preserve the splitting. On a given cell the test is precisely the one in [20d §2](rational-projective-heights-inside-one-row.md#2-a-full-family-of-scalar-tests), multiplied by the probability of the cell by [AP-007.5c](primitive-products-at-every-depth.md). Conversely use the matrix units to make the desired relations on the paired factors, restrict each by its cell and sum. In particular all rank distances and finite length distances are the averages of ordinary distances divided by $D$. Primitive lift commutes with the finite cell decomposition since it is an integral splitting into primitive summands. One can also apply the finite test to the primitive basis matrices as in 20d (3).

With $Q_A=\bigotimes_{e\in A} Q$ for the symmetric plane form in 20e, use the primitive basis matrix $P(X)$ in the $mD$ coefficient coordinates and put
$$
          \boxed{\quad f(S,G)=\frac{1}{2D}\mathbb E
                  \log\det\big(P(X)^t(G^{-1}\otimes Q_A)P(X)\big).
                       \quad}                                        \tag{2}
$$
This specializes to the original word-power limit (1) at the empty matching. For nonempty matchings it extends that limit algebraically using the symmetric coefficient-plane metric; it does not claim that the original word powers alone realize every paired metric simultaneously. It is well defined within each chart by the distance calculation and the integral coordinate theorem. The comparison between charts is proved below.

## 3. Laws on the enlarged domain

Rank is expected dimension divided by $D$. Direct sums with block covariances add. For disjoint supports, including two independent word systems, (2) satisfies
$$
             f(S\boxtimes T,G\otimes H)
                        =r(T)f(S,G)+r(S)f(T,H).                      \tag{3}
$$
Use the union of the disjoint matchings and independent variables. Tensoring primitive basis matrices gives a primitive basis by completion. The ordinary tensor determinant identity gives the pointwise rank weights, and independence gives (3) after integration. The same proof works for torsion-free finite-index sublattices by adding their actual log indices. At finite depth one retains the actual submodule and its length. This is not an ordinary absolute product formula for arbitrary torsion models. If a family has shared positions, its direct sums and intersections retain the common variables. Equation (3) does not impose independence on overlapping supports.

For an integral row map $B$, kernel $K$ on $S$ and image $T$, write $I(B,S)$ for the full weighted saturation charge. Then
$$
       f(K,G)+f(T,H)+I(B,S)-f(S,G)
                = D^{-1}\mathbb E\log\operatorname{Jac}
                         \big((B\otimes I_D)|_{W(X)}\big).          \tag{4}
$$
This is [20e (3)](a-product-degree-on-independent-four-letter-blocks.md#2-determinants-projections-and-nonnegativity) on the cells. Thus projections satisfy the unpenalized inequality with the actual charged index and the appropriate Schur complement. Equation (4) is the exact identity; equality in the projection inequality is not asserted for every projection. For a general map the top log singular value sum at rank $r(T)$ bounds (4), by concavity of that sum in its rank argument. Clearing denominators gives the formula with signed index. In particular the degree is independent of unimodular coordinates with transported metric. At identity covariance $f\ge0$ by 20e §2.

There is a useful simultaneous saving in the elementary bound. Suppose $b$ rows take paired middle cuts and all other rows use scalar events on the unmatched coordinates. Let $p$ be the law of the subset of active scalar rows, $H(p)$ its Shannon entropy and $u_i$ the ranks. Then
$$
 f\left(\bigoplus_i U_i,G\right)
 \le \inf_{z_i>0}\left[\tfrac12\log\det(I+G^{-1}\operatorname{diag}z)
                       -\tfrac12\sum_i u_i\log z_i\right]
              -\tfrac12 H(p)-\tfrac b4\log 2.                       \tag{5}
$$
In fact let $R=\operatorname{diag}(\sqrt z)G^{-1}\operatorname{diag}(\sqrt z)$ and $B_*$ be the middle rows. For an active scalar subset $J$, the full-row elimination of [20e §3](a-product-degree-on-independent-four-letter-blocks.md#3-sharp-upper-calibration) gives the upper bound in the scaled metric
$$
      \tfrac12\log Z_J-\tfrac b4\log2,\qquad
      Z_J=\det R_{JJ}\det(I+R_{B_*|J})
                  =\sum_{K\subseteq B_*}\det R_{J\cup K,J\cup K}.
$$
The last equality expands principal minors after taking the Schur complement of $J$. Summing $Z_J$ over all scalar subsets gives $\det(I+R)$. Now $\sum p_J\log Z_J\le\log\sum Z_J-H(p)$. Scaling back gives (5). In particular all the scalar rules of [AP-006.5](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md) follow on these charts by [20a §2](a-tensor-product-degree-from-asymptotic-column-tests.md#2-result-and-basic-rules).

## 4. Overlap under changing the pairing

**Intersection theorem.** For two matchings $A,B$, the common objects are exactly those generated by the triples on $A\cap B$ and scalar cells on the positions unmatched in **both**. The assertion holds in any number of rows, rationally and over every $\mathbb Z/p^h$.

We give the modifications to the proof of [20f](the-overlap-of-different-pairings-of-the-same-bits.md). Write $X_i$ for the individual coordinate Gaussians. In chart $A$, on each positive-probability unmatched cell use sign coordinates of the $A$ edges, with signs of $X_i-X_j$ for $e=\{i,j\}$. In chart $B$, a common relation is preserved by the projection for
$$
          X_i+X_l\ge t\quad\text{if }\{i,l\}\in B,
                  \qquad X_i\ge t\quad\text{if }i\text{ unmatched}.
$$
This holds for every threshold. Indeed the pair sum respects the three directions of its pair, and all other conditions are disjoint or in the one coordinate frame. These projections preserve each unmatched cell of $A$ and each $A$ sign cell, by the one-frame rule.

For $e\in A\setminus B$ the diagonal entries of such projections distinguish sign cells that differ on $e$. Work inside one positive unmatched cell of $A$. When $i$ is unmatched in $B$ or $l$ lies on another $A$ edge, the [separation proof of 20f §2](the-overlap-of-different-pairings-of-the-same-bits.md#2-a-conditional-separation) works unchanged at $t=0$, since the unmatched cell is on disjoint positions. The remaining case is that $l$ lies in the unmatched variables of $A$. Select a positive subcell on which $|X_l-t|<1/2$ for some rational $t$. Use the band and difference in 20f (3) on the positive $X_i-X_j$ axis and transport to the negative axis. As there, $X_i\ge3/4$ on the first piece while $X_i\le-3/4$ on its transported piece. The chosen projection is therefore the identity on the former and zero on the latter, with the subcell unchanged under this transport. These are inequalities of positive-rank subobjects and they hold at depth one as well.

By the pivot argument of [20f §3](the-overlap-of-different-pairings-of-the-same-bits.md#3-splitting-is-forced), the coefficient space on the unmatched cell must split by **all** the signs of $A\setminus B$. At finite depth use instead [20f §5](the-overlap-of-different-pairings-of-the-same-bits.md#5-the-same-intersection-at-every-finite-level). The probe matrices preserve the submodule, so the defect maps of its equation (7) vanish. The last-layer argument requires only nonzero separation at depth one for each pair of cells, with the separating threshold allowed to depend on the pair. Thus the same splitting follows. Apply the argument symmetrically for $B$.

Remove the common paired factors, keeping their matrix coordinates as extra rows. The two presentations are now piecewise constant assignments on a **single** Gaussian frame. The first is cut out by the sign walls of $A\setminus B$ and its original unmatched hyperplanes. The second uses the corresponding $B$ walls. On every open region of the combined arrangement both values agree. Otherwise their distance there would be a strictly positive scalar distance multiplied by a positive probability and divided by $2^{|A\cap B|}$.

A hyperplane common to both arrangements can only be an unmatched hyperplane on the positions unused by both. Indeed the sign walls of the remaining matchings are distinct and have coefficients of both signs. Inside a chamber of the common hyperplanes, any two generic points can be connected by a polygonal path crossing at most one distinct wall at a time, away from intersections of walls. The chamber is convex and one perturbs intermediate points to avoid the finitely many sets of codimension at least two. At each crossing one presentation is unchanged, so their common value is unchanged. The Gaussian boundary has zero measure. Thus the assignment uses only the common scalar cells. This proves the intersection theorem, including for nonsaturated submodules.

Consequently (2) agrees on all overlaps. Adding an unused paired block tensors by a full determinant-one coefficient plane, and unused scalar positions only integrate a constant. The same applies to the actual model charges. The maps of §3 are evaluated inside a chart containing their input diagram. Their values on common objects agree, and independent products can always be formed by using disjoint charts.

## 5. Scope of the degree

The comparison includes all the original marked tests of 21a–c in one chart, with the log covolume obtained from the word powers themselves. It also permits any of the independent signed triples on further bits and changes of pairing wherever the result has both presentations. It does not assert a degree on a sum of arbitrary objects coming from incompatible charts.

The restriction on scalar normals has real content. If the scalar chart also allowed the zero cut of $X_i-X_j$ it would assign log covolume zero to that one row at unit metric. The paired chart assigns $\tfrac14\log(2/\sqrt3)$. This is also why one cannot take a rank-continuous extension of these values to unrestricted scalar **Boolean** approximations. Finite unions of axis rectangles approximate that very cut in Gaussian measure. For example, divide each coordinate into $n$ equal-probability quantile intervals and keep pairs for which the first interval index is larger than the second. The error is precisely half the same-interval mass, $1/(2n)$. They have log covolume zero in the scalar chart and converge in rank in the common frame. The overlap assertion is for actual finite presentations. Neither the determinant on the paired plane nor the word-power limit in (1) is being used to assert the unrestricted product degree of 20a.
