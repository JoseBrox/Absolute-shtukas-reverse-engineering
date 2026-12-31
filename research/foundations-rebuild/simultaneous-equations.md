# Several groups of equations on one integer source

**AP-007.34x8j8, 31 December 2026.** [Paper, 22 pages](print/simultaneous-minima-and-images-of-integer-equations.pdf) · [TeX](print/simultaneous-minima-and-images-of-integer-equations.tex) · [Exact calculation](../../computations/support/simultaneous_equation_images.py). Author proof, pending independent review.

Suppose we can impose any subset of a list of groups of equations. The variables and the output map are fixed once and for all. For each subset we want to know which real outputs are possible, the least squared norm of a real lift of each output, and exactly which integer outputs have an integer lift.

Here is a small example. For an integer output $x$, take variables $a,b,c$ with cost

$$
 x^2+(a-x/42)^2+b^2+c^2 .
$$

Give each equation its own group.

$$
 b=0,\qquad 42a+b+2c=x,\qquad -42a+b+35c=-x.
$$

The real minimum stays $x^2$ for every choice. The three groups have a different effect over the integers.

| Groups imposed | Integer outputs |
| --- | --- |
| None or any one | All integers |
| First and second | Multiples of 2 |
| First and third | Multiples of 7 |
| Second and third | Multiples of 3 |
| All three | Multiples of 42 |

For example, subtracting the last two equations gives $84a-33c=2x$. Since the gcd on the left is 3, this pair allows exactly the multiples of 3. The [rank argument](print/simultaneous-minima-and-images-of-integer-equations.pdf#page=18) proves that all three independent equations are necessary even with more variables.

## An exact test

Start with a surjective homomorphism of lattices $A:L\to D$ and a positive rational inner product on $L$. Let $s_0x$ be the original lift of least norm over the reals. For a subset $I$ of the groups write $V_I$ for its prescribed rational space of outputs, $s_I x$ for the new least lift and

$$
 Y_I x=s_I x-s_0x,\qquad R_I(x,x)=\|Y_I x\|^2 .
$$

Thus $R_I$ measures the increase in squared norm. Prescribe a finite-index sublattice $\Gamma_I$ of $D\cap V_I$ as the exact integer image. Take the original data for the empty set and require that the allowed real spaces decrease under inclusion of subsets.

[Theorem 1](print/simultaneous-minima-and-images-of-integer-equations.pdf#page=3) gives three necessary and sufficient conditions when extra unit coordinates are allowed in the kernel.

1. The minima must have a common rational realization. [Proposition 4](print/simultaneous-minima-and-images-of-integer-equations.pdf#page=6) gives a finite system of linear constraints on a positive semidefinite Gram matrix. A rational matrix is required. One can also specify the inner products between $Y_I x$ and $Y_J y$ for different subsets.
2. The integer images must be nested, so that $\Gamma_J\subseteq\Gamma_I$ when $I\subseteq J$.
3. At every $x\in D\cap V_I$ where $R_I(x,x)=0$ and $s_0x$ is integral, one must have $x\in\Gamma_I$.

The proof of sufficiency uses all rational combinations of the equation normals that pair integrally with the kernel lattice. Such a normal may be available only after combining several groups. A character that must first occur for $I$ is represented by a vector with one coordinate in each group in $I$. If one group is absent, any allowed multiple of the vector gives zero character. The construction [shares coordinates across different primes](print/simultaneous-minima-and-images-of-integer-equations.pdf#page=17) by approximating the local pairings with a single positive rational metric. [Theorem 2](print/simultaneous-minima-and-images-of-integer-equations.pdf#page=4) bounds the required dimension and rank.

## Why comparing costs on every line can fail

For [one output coordinate](print/simultaneous-minima-and-images-of-integer-equations.pdf#page=8) record the cost at 1, using infinity if that output is excluded. The costs must increase weakly with inclusion. If two choices have the same finite cost as their intersection, their union must have that cost too. These conditions suffice.

For [two groups in any dimension](print/simultaneous-minima-and-images-of-integer-equations.pdf#page=10), weak increase on the remaining domains and equality of the kernel for the pair with the intersection of the two kernels suffice. Here the cross pairings are free. For **three groups on a plane**, strictly increasing costs can still fail to arise jointly, even as a limit. The [certificate](print/simultaneous-minima-and-images-of-integer-equations.pdf#page=11) would force a sum of squares to equal $-173/200$.

For limits there is a simpler general test. The full Gram matrix $Q$ of the $Y_I$ must be positive semidefinite. For $I\subseteq J$ its block at $I,J$ must be $R_I$ restricted in its second variable to $V_J$. Orthogonal projection forces this identity. [Theorem 5](print/simultaneous-minima-and-images-of-integer-equations.pdf#page=7) and [Corollary 15](print/simultaneous-minima-and-images-of-integer-equations.pdf#page=21) show these conditions suffice for approximation even with the integer images held fixed. One first makes the columns independent by a small perturbation respecting the identities. Their coefficients then describe every intersection of solution spaces explicitly.

## Returning to the original integer walks

For $j$ equal portions the original least lift divides the endpoint by $j$. Thus the third condition says that $j x\in\Gamma_I$ for every $x\in D\cap V_I$ with $R_I(x,x)=0$. [Corollary 13](print/simultaneous-minima-and-images-of-integer-equations.pdf#page=19) gives sufficient room on the same portions, also at one midpoint when enough coordinates have identically zero endpoint.

At fixed positive rational elapsed time, allow more portions and change the scale accordingly. One can then prescribe **every nested family of full-rank images** on the given domains whenever the rational test for the minima passes. The [counting argument](print/simultaneous-minima-and-images-of-integer-equations.pdf#page=20) gives one selection of distinct original words for all subsets and all specified conditional means. It uses fixed equations as the walk length grows. It does not settle the comparison for all original signed maps.

## Reproducing the examples

Run `python3 -B computations/support/simultaneous_equation_images.py` from the repository root with assertions enabled. It was checked with Python 3.12.14 and SymPy 1.14.0. The calculation verifies the integer images, the negative certificate and a rank-16 model with varying domains. Among the 16,384 scalar tables for three groups with entries $0,1,2,+\infty$ and zero initial cost, 719 are monotone and 368 have the exact realization constructed in the proof.
