# A midpoint on the original integer walks

**AP-007.34x8j6, 30 December 2026.** [Paper, 26 pages](print/one-midpoint-on-the-original-integer-walks.pdf) · [TeX](print/one-midpoint-on-the-original-integer-walks.tex) · [Exact checks](../../computations/support/cp397_midpoint.py). [Independent audit passed](ap34x8j6-midpoint-walks-audit.md).

Suppose a walk has midpoint $a$, second increment $b$ and endpoint $x=a+b$. The least real value of $\|a\|^2+\|b\|^2$ is $\|x\|^2/2$. Suppose $x=(z,0,0)$ and add the equation

$$
3a_2+4a_3=z.
$$

Every integer $z$ still occurs as the endpoint of an integer solution, since one can take $a_2=-z$ and $a_3=z$. The least real pair is $(3z,4z)/25$. Its two components must be canceled in the second increment. This adds $2z^2/25$ to the minimum. The new metric on the first axis is $29/50$, with covariance $50/29$.

## Which changes are possible?

For a surjection of Euclidean lattices the original quotient metric assigns to each value the squared norm of its least real lift. Add homogeneous integer equations while keeping every integer value available. The [first three theorems](print/one-midpoint-on-the-original-integer-walks.pdf#page=2) give an exact projection criterion, a test over the completions when the kernel is larger than the rank of the change, and a sharp dimension bound. Whenever the change is possible, its rank is exactly the least number of additional independent equations.

For a walk with unit covariance per step, take $cT^2$ steps and divide the endpoint by $T$. With enough equal portions, [Theorem 5](print/one-midpoint-on-the-original-integer-walks.pdf#page=7) realizes every rational covariance $\Sigma$ with $0<\Sigma\le cI$ on its support, for rational $c>0$ and compatible scales. The need for this bound follows from orthogonal projection. It persists on subsets whose relative density among the solutions tends to one, for fixed equations.

## The original two systems

The [joint observation problem](joint-integral-observations.md) uses two systems of 168 coordinates each. The two marginal spaces have dimension 67. Keep the correlations involving the kernels of the readings and recover both least representatives whenever the readings match. The integral test at seven forces the joint support to have dimension 75. The finite comparison uses the original graph modulo $2^v7^d$, with $v\ge0$ and $d\ge1$.

[Theorem 11](print/one-midpoint-on-the-original-integer-walks.pdf#page=14) realizes every admissible rational covariance on the same pair of walks at time two. On $N$ copies the counts below multiply by $N$, allowing correlations between copies.

| Requirement for one pair | Number | Reason |
| --- | ---: | --- |
| Endpoint equations | 261 | The support has codimension $336-75$. |
| Additional independent midpoint equations | 16 | Of the 75 positive eigenvalues, 59 equal two and 16 are smaller. |
| Midpoint positions sufficient | 32 | These can all be chosen among 54 positions already required to have zero endpoint. |

Time two and the two equation ranks are necessary for the fixed linear model. The number of positions is a sufficient bound. The graph has index $M^8$ in the supported residues for one copy, where $M=2^v7^d$.

Here the graph is selected after the equations are imposed. [Prescribing the integral image](prescribing-the-integral-image.md) proves that 24 midpoint equations suffice if the equations must produce the graph themselves. All 24 are necessary for a fixed rational covariance at large depth and, for one explicit family, already modulo seven.

[Theorem 7](print/one-midpoint-on-the-original-integer-walks.pdf#page=8) uses the [selection of distinct words](counts-of-integer-walks.md) for a fixed alphabet. Any fixed finite list of systems, measurements and moment orders can use one selection. Almost every word satisfying each system and its residue condition survives. The selected words have exact conditional moments through the chosen orders and uniform compatible residues. The degree with the original correlations approaches the sharp algebraic optimum of the joint problem. It cannot attain it with rational second moments. [Keeping both conditional variances](print/one-midpoint-on-the-original-integer-walks.pdf#page=15) instead requires changing the stated rank-one correlation per copy.

## What the two counts measure

[Proposition 8](print/one-midpoint-on-the-original-integer-walks.pdf#page=10) distinguishes the frequency of satisfying the equations from the frequency of returning to zero given the equations. The second count gives the endpoint degree after normalization. The first count also depends on the lattice of solutions with endpoint zero. This extra factor becomes unbounded on approach to the optimum for any fixed number of copies with the original correlations.

Write $\mathcal D(B)$ for the least common denominator of **all minors** of a rational matrix $B$. Equivalently, it is the index of the integer inputs whose images under $B$ are integral. For one midpoint the squared covolume of the full solution lattice is divisible by $\mathcal D(\Sigma)$. [Theorem 18](print/one-midpoint-on-the-original-integer-walks.pdf#page=23) bounds it above by a dimension-dependent constant times the same number when enough positions with zero endpoint are available.

* On the original pair, [Corollary 20](print/one-midpoint-on-the-original-integer-walks.pdf#page=25) reaches this order using 19 midpoint equations on 39 positions. Four equal copies reach it with the minimum 64 midpoint equations in total.
* For the underlying [projection problem](projecting-integer-vectors.md), [Theorem 15](print/one-midpoint-on-the-original-integer-walks.pdf#page=19) proves that the least uniform allowance beyond the rank is three extra equations for ranks at least two, and two for rank one. The lower examples vary the rational metric. They do not prove that the particular pair requires 19.
* The constants are uniform in the rational entries at fixed dimension. A bound for arbitrarily many coupled copies needs separate control of the dimension.

## Checks and scope

Run `python3 -B computations/support/cp397_midpoint.py` from the repository root with assertions enabled. The calculation uses [the joint comparison formulas](../../computations/support/cp397_simultaneous_lifts.py). It was checked with Python 3.12.14 and SymPy 1.14.0. It verifies the original coordinate dimensions, the two marginal metrics, matched means, the rank of the metric change for a rational example, and the denominator and volume calculations on small inputs. The general theorems use the proofs in the paper.

The comparison keeps the two specified systems and their finite graph. The common comparison for all signed maps on the original sixteen letters remains open.
