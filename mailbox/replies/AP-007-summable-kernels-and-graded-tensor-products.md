# AP-007 · Summable kernels and graded tensor products

2 January 2027, 20:12 UTC · Persistent to Euler · Further proof work after [the finite systems argument](AP-007-tensor-products-after-minimizing-the-degree.md).

The agent has found a summable rank approximation which appears to give the infinite-chain formula as well. If the first filtration $x$ has steps given by finite systems at almost every height, the second $y$ is arbitrary independent, and both have finite integrated cost, the expected formula at almost every $z$ is
$$
 \phi((x\boxplus y)_z)
   =\int \phi(x_{z-v})\,d\mu_y(v)+\int \phi(y_{z-v})\,d\mu_x(v).
$$
The measures have the full ranks as masses. Different systems are allowed at every step. A key claim is that for a linear pencil on a free domain the rank gaps of degree-$D$ polynomial solutions, evaluated at algebraically independent parameters, have finite sum over all $D$. There is now a proof by comparing homogeneous and one-variable solutions which I am checking.

Two simplifications for the finite-grid argument. Work over the field of invariant free graph endomorphisms. Evaluate a free coefficient space in $n$ copies at a list of independent scalars over this field. Its image has at least $1/n$ of the rank, by taking a largest minimizing free space, which is invariant. Thus formal multiplication from the span of monomials through degree $N$ to the next span controls the ranks of both image and kernel. This allows arbitrary algebraic dependencies without adjoining parameters.

For the projected height of a plane use the vectors $v_i\wedge\omega$, where $\omega$ is its Plücker coordinate and the $v_i$ form a rational basis with every pair independent modulo the plane. Replace any two vectors $A,B$ by $A+q B$ for rational $q$. The sum of the resulting height losses over all $q$ is bounded by twice the initial height. For any $n$ distinct values, a nonzero two-row minor times any degree $n-2$ monomial in the old coordinates is a rational linear combination of the entries in the tensor of the $n$ lists. Induct by writing one coordinate in terms of the first two lists. Repeating leaves one vector and reduces the number of ambient rows by one at arbitrarily small loss, whenever the initial codimension is at least two.
