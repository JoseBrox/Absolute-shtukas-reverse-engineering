# Witt translations and a measured quotient on the original rows

**AP-007.34x8j25, 1 January 2027.** [Paper, 28 pages](print/witt-translations-and-a-measured-quotient-on-the-original-rows.pdf) · [TeX](print/witt-translations-and-a-measured-quotient-on-the-original-rows.tex) · [Finite checks](../../computations/support/witt_graded_transitions_and_quotients.py). Proofs in the indicated arithmetic model, submitted for review. No new Lean certification.

In two Witt coordinates the integers $0,p$ have the same low digit. A high-coordinate power distinguishes the evaluations. Does it still distinguish the two **spaces of distributions** in the quotient used by the source, after the original noise and a cut on the first coordinate?

## What is measured

Write $S_z$ for the source of order zero at $z$, $W$ for the window of nonnegative weights, $Z_g$ for weight at least $g$ and $O_g$ for first-coordinate order at most $g$ at zero inside the window. Take weight one on the variable, both coordinates, and the corner and margins of [Theorems 1 and 2](print/witt-translations-and-a-measured-quotient-on-the-original-rows.pdf#page=3). Put
$$
 Y=(S_0\vee S_1\vee Z_{\rho/2^{30}})\wedge W,\qquad
 K=(Y\wedge Z_{40})\vee(Y\wedge O_{42}).
$$
Then $S_0\le K$. The polynomial $X_1^{20\Delta}$ annihilates both $S_0$ and $K$ in the actual quotient and gives $\operatorname{relVal}(S_p,K)\ge1/(8\rho^{21})$. [Section 11](print/witt-translations-and-a-measured-quotient-on-the-original-rows.pdf#page=17) proves the same lower bound after adjoining $S_1$ to the cut and also with $1,p$ interchanged. Thus the cut is strict. Including $S_p$ in the input of the cut would retain it, because the order condition sees only the first digit.

## How to get the bound

Use the given digit spectral action and the level projections $P_{z,j}$ at an integer centre $z$. The polynomial change of splitting
$$
 R_{z',z}(s)=\sum_{k\ge j}s^{k-j}P_{z',k}P_{z,j}
$$
has inverse $R_{z,z'}(s)$ including at zero. [Sections 4 and 5](print/witt-translations-and-a-measured-quotient-on-the-original-rows.pdf#page=6) construct both Taylor actions from these matrices with the Witt carries. The phase on the slope is $\operatorname{Fr}^{a-1}$.

[Sections 6 to 9](print/witt-translations-and-a-measured-quotient-on-the-original-rows.pdf#page=10) give a scalar functional by quotienting a rectangle of polynomials by the image of a diagonal Hasse derivative. On the high levels it agrees with a point evaluation. On the lower levels the translated projection lands in the specified high span. Adding all the projections recovers the original vector there modulo that span, times the polynomial value. A separate dimension estimate supplies the positive mass. With the resulting smaller list of tests one can replace the margin $10b$ by $4b$ in the three polynomial bounds while keeping the source separation. The four source clauses with their original margins follow as well.

[Section 12](print/witt-translations-and-a-measured-quotient-on-the-original-rows.pdf#page=18) uses the same noise and both original conditional projections for the entire cut. The finite loss for the comparison with $K$ is at most 30 times the one-observation error. A second argument controls the specified quotient step. These errors disappear at full norm.

## On the prime-sum rows

Use the identity and conjugate readings of two actual entries of the CP397 tuple. [Sections 13 and 14](print/witt-translations-and-a-measured-quotient-on-the-original-rows.pdf#page=23) compute a mixed product with the first charged rung. At the varying reduction prime $P$, the line reading two digits of $X+PV$ has distance exactly $1/\sqrt2$ from the closure of diagonal profiles in fixed field bases. The midpoint between the lines for $P$ and $2P$ attains the distance.

The fixed rough prime and $P$ have different roles. A varying centre gives a comparison in the reduced limit. This argument supplies neither a fixed global numerator nor an absolute height for it. The digit spectral action, the rank model and the full-norm rules are inputs. [Section 15](print/witt-translations-and-a-measured-quotient-on-the-original-rows.pdf#page=27) isolates an exact polynomial check at the full margins from the proof of dimension.
