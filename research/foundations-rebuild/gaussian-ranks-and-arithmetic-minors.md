# Gaussian ranks and arithmetic minors

**AP-007.34x8j16, 31 December 2026.** [Paper, 38 pages](print/gaussian-ranks-and-arithmetic-minors.pdf) · [TeX](print/gaussian-ranks-and-arithmetic-minors.tex) · [Exact checks](../../computations/support/gaussian_ranks_and_arithmetic_minors.py). Author proof, pending review of the complete edition.

Give the columns of

$$
 V=\begin{pmatrix}1&0&2\\0&1&7\end{pmatrix}
$$

the scores $0,Z,-Z$ for one standard normal variable $Z$. With no local cost the best pair has total score $|Z|$. At two the pair of the last two columns costs one, but that pair never needs to win. At seven the first and third cost one. When $Z<0$ one may pay one or change to the last two columns at a loss of $-Z$. The mean loss is therefore zero at two and $\mathbf E\min(1,(-Z)_+)$ at seven, where $a_+=\max(a,0)$.

The paper proves this rule for arbitrarily many dependent scores in one coordinate system. It also recovers the integral maps on the same subspaces and defines a real degree on their overlaps. These conclusions use different hypotheses.

## The finite rank

A frame specifies a single identification of a finite uniform sample space with a product of alphabets. A score in that frame is a real shift plus a linear combination of site coordinates. In the coefficient inner product, a coordinate for an alphabet of size $q$ has squared length $\log q$. Let $Z$ be standard Gaussian for this inner product. Write the column and row weights as

$$
 A_i=\exp(\alpha_i+\langle x_i,Z\rangle),\qquad
 B_j=\exp(\beta_j-\langle y_j,Z\rangle).
$$

[Theorem 1](print/gaussian-ranks-and-arithmetic-minors.pdf#page=2) gives the finite Gaussian rank of every field matrix $M$ in this frame as

$$
 \mathbf E\int_0^\infty\!\int_0^\infty
 \operatorname{rank} M_{\{j:B_j>u\},\{i:A_i>v\}}\,du\,dv .
$$

The [input axioms](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Rank/Defs.lean#L63-L85) prescribe a Laplace transform for a unit entry. To get a whole matrix, first view the shift of a column as an arrival time. A midpoint inequality and the change in rank on varying a row and a column together force the times to be affine in the coefficients. Their joint measure follows from the one-dimensional laws. This is the content of [Sections 4–9](print/gaussian-ranks-and-arithmetic-minors.pdf#page=7).

[Theorem 2](print/gaussian-ranks-and-arithmetic-minors.pdf#page=4) is more general. Start with **any** old row and column labels over a commutative ring, including labels given by incompatible permutations. Add coefficients in a common frame on disjoint sites. The answer is the average of the original rank after adding $\langle x_i,Z\rangle$ to the column shifts and $-\langle y_j,Z\rangle$ to the row shifts. To prove this, a half-space in the added coordinates has to cut every actual column into two parts. The hard case is a column shared by several rows. [Sections 10–13](print/gaussian-ranks-and-arithmetic-minors.pdf#page=16) compare both halves on an extra row, then show that they cover the original vector column.

## The arithmetic calculation

For a surjective integral matrix over the integers of a number field, take each nonzero maximal minor $d_I$. Put $P_I=\sum_{i\in I}(\alpha_i+\langle x_i,Z\rangle)$. In the [construction by simultaneous means of slopes](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/ProductFormula/MeanSlope.lean#L60-L98), [Theorem 21](print/gaussian-ranks-and-arithmetic-minors.pdf#page=26) gives the global and local log volumes

$$
 J=\mathbf E\max_I P_I,\qquad
 \Delta_{\mathfrak p}
   =\mathbf E\max_I(P_I-v_{\mathfrak p}(d_I)).
$$

Here $v_{\mathfrak p}$ is the integer order at the prime. The same normal vector works everywhere. The [normalizing factor](print/gaussian-ranks-and-arithmetic-minors.pdf#page=23) of the filtration construction is one. The [scalar image theorem](print/gaussian-ranks-and-arithmetic-minors.pdf#page=25) and the formula with zero coefficients also hold for the abstract local log volumes with the stated order and product bounds.

[Theorem 22](print/gaussian-ranks-and-arithmetic-minors.pdf#page=27) computes the difference in the determinant bound at any positive prices. It is the entropy of the globally selected basis, plus the mean relative entropy against the distributions defined by the priced minors, plus the weighted gain from changing basis locally. The proof uses one selection at all places, even at ties. [Section 18](print/gaussian-ranks-and-arithmetic-minors.pdf#page=29) proves the tensor product law with arbitrary dependence between the two systems of scores.

## From volumes to actual subspaces

[Theorems 26 and 27](print/gaussian-ranks-and-arithmetic-minors.pdf#page=30) identify the completed system of equations after adding the new sites with integrable measurable families of old systems over $Z$. One gets the same relative images and preimages and the same integral lattice at every depth. One must first compute the subspace over the field and its ray of lattices. Simply taking a kernel after reduction can give the wrong answer, as multiplication by $p$ shows.

In one frame the global subspaces are measurable families $U(Z)$ of ordinary subspaces over the number field. To recover the probability that a fixed $H$ is contained in $U(Z)$, take the common preimage of the given subspace along the columns of a basis of $H$ and read its rank. These probabilities determine the entire distribution. In particular two frames giving the same subspace agree on the mean of its Euclidean Schmidt height.

[Theorem 30](print/gaussian-ranks-and-arithmetic-minors.pdf#page=36) gives the exact formula with this height, the integral image indices, the image and kernel heights and the restricted real Jacobian. It applies also to direct decompositions whose reductions span at depth one at every prime. Finite mean height is essential. The paper includes an example of infinite mean height in bounded arity.

## Scope of the proof

No distribution of an arbitrary family of incompatible old readings is assumed. The extra coordinates can be removed while retaining those readings. The sharp determinant inequality for two unrestricted systems of recodings remains a separate problem. The height is independently defined on the stated domain. Its equality with any particular height chosen by an existence theorem is not claimed.

The program runs with Python 3.10 or later and the standard library. Its 1,031 checks cover finite rank calculations, actual images modulo prime powers, the price and product identities, and the real formula on ordinary subspaces. The measure and continuity arguments are paper proofs. The new results have not been formalized in Lean.
