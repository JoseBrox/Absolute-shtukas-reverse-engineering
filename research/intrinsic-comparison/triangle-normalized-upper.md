# A nearly sharp triangle upper for graphical scalar columns

On the fixed four-bit binary parity sheet, restrict scalar columns to the three positive parity half-cuts of a physical triangle. Assume the scalar columns are **graphical**, i.e. reduced root-difference columns in an integral graphic coefficient lattice. This covers the cyclic Mahler-measure prime escape and sparse dyadic-depth constructions. It does not cover every regular scalar configuration on six edges, or extra independent coordinate pins. Normalize by $16r$, where $r$ is the scalar row rank before the common residual multiplicity. Then:
* the **pure odd-prime tail** or the **depth tail above depth one** is bounded by $\log3/24$;
* the total logarithmic Smith charge is bounded by $\log3/12$.

The lower rates currently exhibited in this graphical triangle class are $m(1+x+y)/8\approx0.0403832$ for pure prime escape, $\log(1140973)/(8\cdot51)\approx0.0341848$ for pure 2-adic depth escape, and $\log2/8\approx0.0866434$ for the total. The upper odd/depth constant is about $0.0457755$ and the total constant about $0.0915510$. Neither upper is claimed attained. The point is to close much of the gap for a concrete class while preserving the distinction between tails and total.

## A sharper determinant bound for the vacancy matrix

Use one connected component of the coefficient graph first; different components give a direct sum of root lattices and contributions. Thus $K$ is the root lattice on its coefficient labels. On the triangle let $P_i$ be the scalar root partition space of the edge opposite physical site $i$ (i.e. its pin in the single-vacancy word). Modulo pins the two-particle triangle image is exactly the diagonal from $K$ to the sum of the three quotient lattices $K/P_i$, as follows by assigning an edge column to the two vacancy words at its endpoints. This is the actual integral vacancy matrix, and its cokernel will be denoted $G$.

Choose one coefficient label as common basepoint. In the root basis given by differences with that label, the quotient $K/P_i$ uses nonzero block tags with the basepoint block omitted. Thus each source column of the vacancy matrix has **at most one entry $1$ in each of the three groups of rows**, with no other nonzero entries. Let $u$ be its rational rank. Choose any nonzero maximal $u\times u$ minor and among its three row groups choose one of smallest size $k\le u/3$.

Expand the determinant along those $k$ rows. Their supports are disjoint, and the sum of their sizes is at most $u$, because no selected column meets that row color twice. Thus the number of terms is at most $(u/k)^k$ when $k>0$. Each complementary minor uses just two row colors whose columns have at most one unit entry in each. Negating one row color makes it an oriented incidence matrix with possible missing endpoints, which is totally unimodular: in a square minor either peel a column of size at most one or all column sums vanish. Each expansion term therefore has absolute value at most one. For $k=0$ the two-color argument alone gives unit-or-zero. For $0<k/u\le1/3$, the function $x\log(1/x)$ is increasing, so
$$
                 \log|\operatorname{Tor}G|\le (u/3)\log3.
$$
This is stronger than the immediate column-Hadamard bound $u\log3/2$. Computing over a free coefficient target and splitting off disconnected components does not affect the argument.

## Occupancy and normalization

On the triangle one-particle sector, its signless edge vectors span an index-two physical lattice and give an integral basis of that sublattice. With the scalar spaces $P_i$ primitive, the quotient over that sublattice is free. Consequently the whole one-particle torsion is elementary dyadic. Its number of factors two is exactly
$$
                           r-u+t,
$$
where $t$ is the number of even nonunit Smith entries in the vacancy matrix. Indeed a class $b$ in the physical index-two quotient can be lifted to a killed-by-two class precisely when $b\bmod2$ lies in every $\bar P_i$: write $2u_0=f_{01}+f_{02}-f_{12}$ and vary the lift by an arbitrary integral combination of those three physical vectors with coefficient vectors in $K$. This is the kernel dimension of the vacancy diagonal matrix over $\mathbb F_2$, namely $r-(u-t)$. The triangle zero- and three-particle sectors are torsion-free, and the isolated fourth bit duplicates every contribution.

Thus all tails under consideration only use the vacancy group $G$. Its bound above and $u\le r$ give normalized tail cap $2(u/3)\log3/(16r)\le\log3/24$. For the total unnormalized triangle charge,
$$
 \begin{aligned}
    (r-u+t)\log2+\log|\operatorname{Tor}G|
        &\le (r-u)\log2+2\log|\operatorname{Tor}G|\\
        &\le (r-u)\log2+(2u/3)\log3\le (2r/3)\log3 .
 \end{aligned}
$$
This proves the claimed total cap, after duplication and normalization. Taking every scalar root direction on each of the three physical edges gives $P_i=K$ for all vacancy coordinates, so the vacancy quotient is zero and the one-particle sector alone gives $r$ copies of two. This yields the stated total lower rate with no computation. The pure prime lower example comes from the triangle cyclic resultant construction, and the pure depth lower from the [fixed-prime tuple blocks](triangle-fixed-prime-depth-blocks.md); they use the same graphical coefficient language.

The argument applies to conditional Gaussian cells containing only those high cuts or empty states. Whole-cut states can be projected out by their saturated common coefficient root space at every word, which just identifies corresponding scalar labels and cannot increase the scalar rank. For arbitrary coordinate pins at individual words the elementary one-particle conclusion need not follow from the same argument. The full-sheet general TU upper is a separate theorem and remains much coarser.

**Checks.** The [accompanying checker](../../computations/triangle_normalized_upper.py) compares both independent exact Smith algorithms for every occupancy on random three-tag coefficient tables and verifies the bounded degree-one/place-specific counts and the inequalities above; the argument does not depend on these samples.
