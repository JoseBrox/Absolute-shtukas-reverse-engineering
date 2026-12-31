# Recovering the metric from integer equations on words

**AP-007.34x8j4, 30 December 2026.** [Paper, 20 pages](print/exact-observations-on-almost-all-integer-walks.pdf) · [TeX](print/exact-observations-on-almost-all-integer-walks.tex) · [Finite checks](../../computations/support/integer_walk_observations.py). [Independent audit passed](ap34x8j4-exact-integer-walk-observations-audit.md).

## Which data come first?

A letter carries an integer vector. A word of length $T^2$ has endpoint equal to the sum of its letters. Count every word once. The letter values must have mean zero and their differences must generate the whole lattice. A measurement consists of recording a list of linear forms whose common kernel is spanned by lattice vectors. A cell can also specify the residue of the endpoint modulo $M$.

On each coordinate take six distinct labels carrying the values $-1,1,0,0,0,0$. Group three independent labels to make one step. The resulting covariance gives the ordinary unit metric. A different alphabet can give a different metric.

* [Theorem 4](print/exact-observations-on-almost-all-integer-walks.pdf#page=7) recovers the inner product, then the whole distribution of the letters from ratios of counts at **fixed nearby endpoints**. If the alphabet has size $n$, points within $n$ positive basis steps of zero suffice. The recovery uses sequences of counts as the word length grows.
* [The example on three axes](print/exact-observations-on-almost-all-integer-walks.pdf#page=8) distinguishes $(a,b,ab)$ from $(a,b,-ab)$ for independent uniform $a,b$ in $\{-1,0,1\}$. The two metrics agree. A third difference of log counts tends, after scaling, to $9/4$ in one case and $-9/4$ in the other.
* [The degree formula](print/exact-observations-on-almost-all-integer-walks.pdf#page=9) uses the fraction of returns to zero. For equations imposed first, take the ratio of two such counts. The resulting log covolume adds on exact sequences with the induced metrics. For a tensor product one can use pairs of letters and add their elementary tensors. Alternating sums of four letters generate the whole tensor lattice.

## Exact identities on a subset of the same words

Fix finitely many measurements and a moment order. [Theorem 1](print/exact-observations-on-almost-all-integer-walks.pdf#page=3) selects distinct words so that the compatible residues are exactly uniform above each occupied value of every measurement. On each of those classes, the remaining coordinates have precisely the prescribed Gaussian moments through the chosen order. The fraction kept tends to one exactly in the possible range $M=o(T)$.

For the six-label example the fraction discarded is at most $O(T^{-4}+\exp(-cT^2/M^2))$ for some $c>0$. At order six or higher it is at least $1/(9T^4)$. On any occupied cell in a fixed bounded range of scaled observations, the same upper bound applies to the **fraction of that cell** lost. It therefore applies even after imposing rare systems of equations. This is stronger than convergence in distribution.

The proof first adapts the [earlier construction](joint-integral-observations.md) to translated lattices. It uses [one polynomial](print/exact-observations-on-almost-all-integer-walks.pdf#page=14) whose normal derivatives of orders one through the chosen order vanish along every measurement space. After applying the Hermite polynomial operator it changes the masses while preserving the identities. This makes the desired number of words at each endpoint fit under the actual count. The [criterion for keeping all words](print/exact-observations-on-almost-all-integer-walks.pdf#page=17) needs only two tests on single letters. The recovery of the original higher cumulants uses the raw counts before selection.

[Projecting integer vectors](projecting-integer-vectors.md) gives the least number of unit axes sufficient to realize any positive rational metric of a fixed rank by imposing equations. It also distinguishes the prescribed integer inputs from the larger lattice that projecting every available vector may produce.

[Using a single midpoint](a-midpoint-on-the-original-walks.md) realizes the two systems of 168 coordinates on these walks and determines which volume is visible in each of the two counts.

## Reproducing the examples

Run `python3 -B computations/support/integer_walk_observations.py` from the repository root with assertions enabled. The script uses the Python standard library and was checked with Python 3.12.14. It compares the product counts with direct enumeration for all lengths one through four, verifies the scalar moments and parity example, and reproduces the six rows on page 8. At $T=24$ the two forward differences are $2.24221763$ and $-2.24221771$. Only the logarithms and their comparisons use rounded arithmetic. The general estimates and existence of a single selection are proved in the paper.
