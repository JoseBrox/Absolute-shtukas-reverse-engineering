# Descending finite cyclic comparisons to the Laurent overlap

The [finite cyclic restriction model](cyclic-restrictions.md) recovers the marked formal neighborhoods. Their compatible restrictions do not by themselves recover the algebraic Laurent overlap. There are two sufficient descent criteria: an independently given rational Laurent comparison, or continuity of the compatible values on the complex circle.

## A compatible character that is not Laurent

Write \(R=\mathbb Z[q,q^{-1}]\), \(R_N=R/(q^N-1)\) and \(C=\varprojlim_N R_N\) over divisibility. Restriction means quotient, not induction. Take the profinite integer \(a\in\widehat{\mathbb Z}\) with \(2\)-adic component zero and all odd-prime components one. The classes \(q^{a\bmod N}\) are compatible under every restriction and transform by the named power substitutions. At each finite stage there is a single character, but the family is not a Laurent polynomial: at orders larger than the width of any proposed finite support the exponents do not collide, so such a polynomial would have to be one monomial \(q^j\) with coefficient one. This would give \(j=a\), which is impossible for an ordinary integer.

In fact the compatible group-like elements at the finite stages are precisely the profinite weights. In each stage, comparing the coefficients of \(q^i\otimes q^j\) in \(\Delta(f)=f\otimes f\) over the integral cyclic group ring kills every off-diagonal product. Thus there is at most one nonzero coefficient; the counit condition makes it one. Compatibility of the exponents is exactly a profinite integer. This uses the finite-stage group laws. Replacing the whole Laurent overlap by \(C\) is therefore not a reconstruction, even with compatible characters and power maps.

## Rational Laurent descent

There is a cartesian square of rings:
\[
 \begin{array}{ccc}
 R&\longrightarrow&\mathbb Q[q,q^{-1}]\\
 \downarrow&&\downarrow\\
 C&\longrightarrow&C\otimes_{\mathbb Z}\mathbb Q .
 \end{array}
\]
Indeed \(R\to C\) is injective by separating finite support at large \(N\), and \(C\) is torsion-free since each \(R_N\) is free over \(\mathbb Z\). If \(kx=f\) for \(x\in C,\ f\in R,\ k\ne0\) an integer, choose \(N\) greater than the support width of \(f\). The coefficients of \(f\) are read without collisions in the free basis of \(R_N\); all must be divisible by \(k\). Then \(x=f/k\in R\) by torsion-freeness. For a finite family of proposed rational coefficients, a single order larger than all relevant widths suffices to check their denominators once matching at that stage has been verified. Matching on the full restriction system is needed to identify the given integral family globally.

For a finite-weight comparison in common frames, apply this entrywise to the actual matrices. If both comparisons are isomorphisms and match after rationalizing \(C\), the inverse matrices descend in the same way. This does not discover the frames or the rational comparison.

## Alternatively, continuity on the complex circle forces Laurent algebraicity

Every \(x=(x_N)\in C\) gives a complex-valued function on the complex roots of unity: at \(\zeta^N=1\) set the value to \(x_N(\zeta)\); using a common multiple shows independence of \(N\). Then
\[
 x\in R\quad\Longleftrightarrow\quad
 \text{this function extends continuously to the complex circle}.
\]
The forward implication follows by evaluating the Laurent polynomial. For the reverse implication, write \(F\) for the extension. For every integer \(j\), the Riemann sums for its Fourier coefficient,
\[
 \frac1N\sum_{\zeta^N=1}F(\zeta)\zeta^{-j},
\]
are integers: by orthogonality they are exactly the coefficient of \(q^{j\bmod N}\) in \(x_N\). They converge to the Fourier coefficient of \(F\), which is consequently an integer. The coefficients tend to zero in both directions, for instance by uniform approximation by trigonometric polynomials, so only finitely many are nonzero. The Laurent polynomial with these coefficients equals \(F\): their difference has every Fourier coefficient zero, and uniform density of trigonometric polynomials shows that its squared norm has integral zero. Evaluation on all \(N\)-th roots is injective on the complex cyclic group ring, so its reductions are exactly \(x_N\).

Thus a continuous complex realization of the **matrix entries** in common frames would supply a different descent input from rational Laurent regularity, and invertible matrices descend if the inverse entries also meet the criterion. This does not show that the native condensed overlap carries that complex realization, nor does it recover a real metric from it.

The [exact replay](check-cyclic-descent.js) verifies the compatible noninteger character, the separation of finite support, and denominator detection on finite sample stages. The continuity criterion uses Fourier orthogonality and uniform approximation, not the sampling.

The [finite energy criterion](cyclic-energy.md) gives a quantitative version that tests finite stages directly, without assuming a continuous extension has already been constructed.
