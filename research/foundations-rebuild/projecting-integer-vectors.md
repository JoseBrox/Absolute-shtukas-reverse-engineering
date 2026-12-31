# Which integer vectors give a specified metric?

**AP-007.34x8j5, 30 December 2026.** [Paper, 19 pages](print/the-least-number-of-unit-coordinates-for-a-rational-metric.pdf) · [TeX](print/the-least-number-of-unit-coordinates-for-a-rational-metric.tex) · [Exact examples](../../computations/support/unit_coordinate_projections.py). [Independent audit passed](ap34x8j5-unit-coordinate-projections-audit.md).

For each integer input $x$ we want a system of linear equations in $w$ with an integer solution $Dx$ and a prescribed minimum squared length $x^\mathsf{T}Rx$ among its real solutions. We may choose the equations. The positive definite matrix $R$ has rational entries. The [first step](print/the-least-number-of-unit-coordinates-for-a-rational-metric.pdf#page=2) is to write the shortest solution as $Yx$, where $Y$ has rational entries and

$$
Y^\mathsf{T}Y=Y^\mathsf{T}D=R.
$$

These identities let us impose the equations $Y^\mathsf{T}(w-Dx)=0$ after clearing denominators. They also show that $Y$ is the orthogonal projection of $D$ onto the span of the columns of $Y$. For instance the line through $(1,1,1,1,2)$ projects the first coordinate vector to a vector of squared length $1/8$. No rational projection in four unit axes can do this.

## The number of unit axes

[Theorem 1](print/the-least-number-of-unit-coordinates-for-a-rational-metric.pdf#page=3) gives the least dimension that works for every positive rational form of rank $r$.

| Conditions on the lift $D$ | Number of unit axes | What forces the lower bound |
|---|---:|---|
| Free choice, even with primitive columns | $r+4\lceil r/4\rceil$ | The single form $I_r/8$ |
| Arbitrary prescribed residues of the columns | $2r+3$ | A prescription modulo four, with independent columns modulo two |

Here primitive means that the entire list of columns extends to an integer basis. For a fixed rational Euclidean lattice of dimension greater than $r$, [Theorem 3](print/the-least-number-of-unit-coordinates-for-a-rational-metric.pdf#page=5) gives an exact criterion over the finite primes. It permits simultaneous approximation of the projected frame at the real place and of both frames at finitely many primes. A separate [criterion for universality](print/the-least-number-of-unit-coordinates-for-a-rational-metric.pdf#page=10) uses the number of hyperbolic planes available at each prime.

## The integer image

The projected input lattice $Y\mathbf Z^r$ can be strictly smaller than the projection of all available integer vectors. The index $g$ between them affects both residues and the volume of the kernel. A [dual formulation](print/the-least-number-of-unit-coordinates-for-a-rational-metric.pdf#page=13) converts its minimization into a primitive embedding problem. A bounded index permits only finitely many projected frames for a fixed metric.

* Through rank three the exact minimum is given by [a finite bilinear pairing](print/the-least-number-of-unit-coordinates-for-a-rational-metric.pdf#page=14). The proof constructs primitive embeddings in at most seven unit axes.
* [Theorem 11](print/the-least-number-of-unit-coordinates-for-a-rational-metric.pdf#page=16) gives the answer in every rank for scalar metrics. Four copies of a diagonal form have an exact minimum even if the copies can mix.
* For $N$ copies of the unimodular lattice $E_8$, the finite bilinear pairing is trivial, yet [a Gaussian sum forces $g\ge(4/3)^N$](print/the-least-number-of-unit-coordinates-for-a-rational-metric.pdf#page=18). Optimality of that factor is open here.

The calculation uses the [metric recovered from word counts](counts-of-integer-walks.md) when the usual unit axes are obtained by that construction. The projection theorem itself is a statement about rational quadratic forms.

[One midpoint on the original walks](a-midpoint-on-the-original-walks.md) extends the image index calculation to arbitrary rank up to a constant depending only on the rank. It also proves a sharp bound on the number of extra equations needed to control the volume of the kernel.

[Prescribing the integral image](prescribing-the-integral-image.md) allows a specified sublattice of inputs to have integer lifts. The sharp volume bound then depends on the number of generators of the quotient and on whether the primes dividing the index are fixed in advance.

Run `python3 -B computations/support/unit_coordinate_projections.py` from the repository root with assertions enabled. With Python 3.12.14 and SymPy 1.14.0 it verifies 36 projections in ranks 1 through 12, five index examples, nine prescriptions modulo four and 26 finite pairings by exhaustive subgroup enumeration. The exact input ranges are in the script. The calculation does not test the approximation theorem.
