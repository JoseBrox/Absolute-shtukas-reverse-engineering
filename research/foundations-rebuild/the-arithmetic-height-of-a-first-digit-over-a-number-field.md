# The arithmetic height of a first digit over a number field

**AP-007.34x8j34, 2 January 2027.** [Paper, 34 pages](print/the-arithmetic-height-of-a-first-digit-over-a-number-field.pdf) · [TeX](print/the-arithmetic-height-of-a-first-digit-over-a-number-field.tex) · [Exact checks](../../computations/support/first_digit_height_over_a_number_field.py). Submitted for review.

## Which part of a digit can one construct?

Take independent fair bits $E,F$ and keep their four observations $E,F,E+F,E-F$ at $0,\infty,1,-1$. Each observation gives an information filtration of arithmetic height zero. The first digit of $E+2F$ on the angular interval $(1,2]$ has half the squared norm of the information of $E+2F$. It takes work even to identify that part inside the original space of filtrations.

In the simultaneous arithmetic model let $V$ be an algebraic integer valued function of a finite uniform sample. Its house $M$ is the maximum of two and the absolute values over all embeddings and samples. Give the units digit the nonnegative weight $f(\mu)$ of compact support away from zero and all higher digits weight zero. Full norm means that the generic restriction to the letter $V$ has squared norm $\int f^2\,d\mu/\mu$. Under this test [Theorems 1 and 2](print/the-arithmetic-height-of-a-first-digit-over-a-number-field.pdf#page=3) construct the lift $\zeta_f(V)$ by operations on the arithmetic filtrations themselves. For $f$ of bounded variation,
$$
 H_\Lambda(\zeta_f(V))\le\Phi(\zeta_f(V))\le C_K\log M\int t\,(Df)^-(dt).
$$
Here $\Phi$ is integrated arithmetic height and $(Df)^-$ counts downward variation, including the last drop to zero. An interval $(a,b]$ costs at most $C_K b\log M$ at **every** penalty.

Full norm itself is a horizontal test. Add an independent uniform integer box $U$ covering the profile and test orthogonality of the shifted flag to the information of $U$. The shifted flag can be constructed before knowing the answer. This works for joint first digits on an arbitrary dependent vector. At a fixed factorial limit, the test and the resulting full lift are compatible with field extension and independent of the auxiliary generic choices. No assertion about descent of arbitrary height minimizers is needed.

## Why these marks?

* [Four observations](print/the-arithmetic-height-of-a-first-digit-over-a-number-field.pdf#page=12) give a constant Harder–Narasimhan filtration after comparing sections at a collision above two. A one-sided change at zero then converges to the desired mixed digit with a squared error bound $\epsilon/(2-\epsilon)$. Incidence of coefficient subspaces and a coupling of two boxes extend this construction to arbitrary letters, without taking a general full-norm lifting theorem as input.
* [Two further marks](print/the-arithmetic-height-of-a-first-digit-over-a-number-field.pdf#page=22) are the primitive cube roots. Their labelled residue lines are exchanged under a change of binary period. Equal weights at both descend to the base field. They give a recurrence from one period to the preceding period and a second recurrence reducing the metric penalty. Together they price a continuous trapezoid. A strict contraction on one bit gives a second construction of this flag.
* [First variation at the original axes](print/the-arithmetic-height-of-a-first-digit-over-a-number-field.pdf#page=30) now produces two distinct cuts. On their overlap the extra weight is constant. An independent shift and projection isolate its indicator at finite cost by the [arithmetic first variation theorem](the-arithmetic-height-of-first-variation-at-a-marked-point.md).

For the [original post-cut vector](print/the-arithmetic-height-of-a-first-digit-over-a-number-field.pdf#page=33) the digit-zero part therefore has height $O(B S^2 n^2\log S)$ with $B=2^{16n}$ blocks. The remaining levels in the [integer interval test](one-integer-interval-tests-the-height-of-the-cut.md) still require a separate argument. Two overlapping first-digit weights on one coordinate give twice the weight there. The required stack can have unit weight on each of two digits instead.

The proof uses the simultaneous Gaussian model, including its projection and determinant rules, uniform box input, generic absorption and the parabolic inequality. The price also uses positive characteristic spectral geometry. It does not derive this model from sixteen original symbols or identify its metric with the physical one. No new Lean certification.
