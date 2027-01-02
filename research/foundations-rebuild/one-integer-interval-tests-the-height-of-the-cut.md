# One integer interval tests the height of the cut

**AP-007.34x8j30, 1 January 2027.** [Proof, 17 pages](print/one-integer-interval-tests-the-height-of-the-cut.pdf) · [TeX](print/one-integer-interval-tests-the-height-of-the-cut.tex) · [Exact finite checks](../../computations/support/one_interval_for_the_height_of_the_cut.py).

## The test on the original cut

Use the [prepared CP397 vector and the post-cut filtration](ordered-prime-costs-and-a-compensator-for-the-cut.md) $\xi$ over the Gaussian integers. Take its weight $a=\sigma_0$ at Taylor order zero on one entry. Use that single weight on $U$ uniform on the ordinary rational integers $0,\ldots,5^{4n}-1$. Read $D=\zeta_a(U)$ in the same arithmetic filtration cone.

[Theorem 10](print/one-integer-interval-tests-the-height-of-the-cut.pdf#page=16) gives

$$
 \frac{H_\Lambda(D)}{64n^2}\le H_\Lambda(\xi)\le C\,H_\Lambda(D)
 \qquad(0\le\Lambda<\infty)
$$

with $C$ in (8.5), independent of $\Lambda$. This includes the original penalty $\Lambda_*$. In particular the integrated height $\Phi(\xi)$ is finite if and only if $\Phi(D)$ is finite. The test compares prices. It leaves the original marked vector, the right polygon, the chosen opposites and the metrics in place. The constants depend on the input. This comparison does not replace the coefficient-one estimate in j26.

## Why one interval suffices

For level $h$ let $w_h$ put weight one on the first $f_h(\mu)$ digits, where $f_h$ counts the $h$ periods in (8.1). Two cuts and projections onto independent blocks of the interval recover the prices of $\zeta_{w_h}(X+5^hY)$ for $X,Y$ independent uniform integers in $[0,5^h)$. This requires an actual scalar cut at each step. Subadditivity alone would only give the reverse direction.

For a fixed $w_h$, intersections of coefficient subspaces multiply slopes. The proof uses an identity of entire filtrations and cancels uniform information with its chosen opposite. It allows arbitrary dependence among shifts of the letters. This makes it possible to represent a nonuniform variable minus an independent copy as the difference of two uniform variables with prescribed common support. [Sections 3–5](print/one-integer-interval-tests-the-height-of-the-cut.pdf#page=6) prove the incidence and coupling estimates.

For an integral primitive element $\beta$ of a degree-$d$ number field, add a multiple of its minimal polynomial to a random polynomial of degree $d-1$. Its value at $\beta$ is unchanged. The multiplier can supply all $h-1$ further Taylor coefficients using total degree $d+h-2$. [Section 6](print/one-integer-interval-tests-the-height-of-the-cut.pdf#page=10) uses the parabolic degree and round disc estimates to pass from rational data to that value. [Section 7](print/one-integer-interval-tests-the-height-of-the-cut.pdf#page=13) shows how the additive error is absorbed at **every** penalty, including small ones, by one positive ordered local charge.

[Theorem 1](print/one-integer-interval-tests-the-height-of-the-cut.pdf#page=3) gives the general finiteness criterion for nested profiles with the specified full-norm and pencil hypotheses. It concerns a fixed arithmetic cone. No finiteness of the remaining scalar supremum, construction of the arithmetic cone from the original sixteen labels, or new Lean verification is asserted.
