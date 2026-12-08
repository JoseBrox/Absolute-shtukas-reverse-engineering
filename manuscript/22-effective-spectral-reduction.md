# 22 — Finite-support spectral operators and effective negative-direction bounds

**Status:** unconditional functional-analytic realization of the signed Weil form on bounded intervals, explicit finite negative-index bound, and a negative-witness semidecision procedure. The form is not proved nonnegative. This is not a trace formula on absolute-shtuka cohomology. Track F0.8; builds on RS3–5 in Chapter 17.

Let $\rho$ be a nonzero finite-image representation of the absolute Galois group of $\mathbb Q$, of dimension $`d=d_++d_->0`$. Use the completed Artin function, the corrected signed divisor, and the quadratic form $`Q_\rho`$ defined in RS3–4. In particular $`b=b_\rho=\dim V^G`$ accounts for the two expected completion poles per trivial summand. All analytic inputs are the classical meromorphic Artin functional equation and signed explicit formula established there from Brauer–Hecke theory, not Artin holomorphy or GRH.

**Sources and scope.** The form comes from Weil's explicit-formula criterion and the classical Artin theory in RS3–4. The Fourier/digamma estimates and closed-form operator construction use standard analytic machinery (Plancherel, Hilbert–Schmidt compactness, Kato's representation theorem; DLMF §5.7(ii)); see [bounded-support spectral forms](../references.md#bounded-support-spectral-forms). Connes–Consani's spectral approaches are important precedents; see [cohomological and spectral programmes](../references.md#cohomological-and-spectral-programmes). The specific signed multiplier and finite negative-index bound are the deductions below, not an assertion of a new spectral positivity principle.

## SP1. A quantitative Fourier multiplier bound

Write

```math
M_\rho(y)=2\Re G_\rho(1/2+iy),\qquad
A_\rho=d_+(\log\pi-\Psi(1/4))+d_-(\log\pi-\Psi(3/4)),
```

where $\Psi=\Gamma'/\Gamma$. Then for all real $y$,

```math
-A_\rho+\frac d2\log\max(1,|y|/2)
\le M_\rho(y)
\le -A_\rho+d\bigl(7+\log(1+|y|/2)\bigr).
```

**Proof.** The gamma definitions in RS3 reduce the estimate to $\Re\Psi(a+it)-\Psi(a)$ for $a=1/4,3/4$, $t=y/2$. The convergent digamma series gives

```math
\Re\Psi(a+it)-\Psi(a)=
\sum_{n\ge0}\frac{t^2}{(n+a)((n+a)^2+t^2)}.
```

All terms are nonnegative. If $|t|\ge1$, the terms with $`0\le n<\lfloor|t|\rfloor`$ are at least $1/(2(n+a))$, so their sum is at least $\frac12\log(\lfloor|t|\rfloor+1)\ge\frac12\log|t|$. This proves the lower estimate. For the upper estimate put $N=\max(1,\lceil|t|\rceil)$. The terms with $`n<N`$ are bounded by $1/(n+a)$, whose sum is at most $5+\log N$ using $1/a\le4$ and the elementary harmonic sum bound. The remaining terms are bounded in sum by

```math
t^2\sum_{n\ge N}n^{-3}\le t^2(N^{-3}+(2N^2)^{-1})\le3/2.
```

Since $N\le1+|t|$, the upper bound follows. Sum with the indicated multiplicities in the gamma factors. ∎

## SP2. An explicit finite bound on the negative directions

Fix $`L>0`$. Translation does not change $`Q_\rho(f)`$, since it is defined by the autocorrelation $`g=f*\tilde f`$. We therefore work on the interval $J=(-L/2,L/2)$ and put

```math
P_\rho(L)=2\sum_{p^m\le e^L}\frac{\log p}{p^{m/2}}
|\mathop{\mathrm{tr}}(F_p^m)|,
\qquad
B=\max\bigl(0,A_\rho+P_\rho(L)+2bL e^{L/2}-\log N_\rho\bigr).
```

All the prime data include the inertia invariants at ramified primes, as in RS1. Let

```math
Y=2\exp(2(B+1)/d).
```

Use the Fourier convention $\widehat f(y)=\int f(t)e^{iyt}dt$, so that Plancherel has factor $1/(2\pi)$.

**Theorem SP2.** For every $`f\in C_c^\infty(J)`$,

```math
Q_\rho(f)\ge \|f\|_2^2-(B+1)
\frac1{2\pi}\int_{-Y}^Y|\widehat f(y)|^2\,dy.
```

Consequently:

1. Any complex linear subspace on which $`Q_\rho`$ is strictly negative on every nonzero vector has dimension less than $(B+1)LY/\pi$.
2. If the first $m$ polynomial moments of $f$ vanish, i.e. $`\int_J t^j f(t)dt=0`$ for $`0\le j<m`$, then

```math
Q_\rho(f)\ge
\left(1-(B+1)\frac{LY}{\pi}\frac{(YL/2)^{2m}}{(m!)^2}\right)\|f\|_2^2.
```

In particular an effectively chosen finite $m$ gives $`Q_\rho(f)\ge\frac12\|f\|_2^2`$ on the whole moment-zero subspace.

**Proof.** Shift the two gamma integrals to the critical line, as in RS5. The gamma contribution becomes $`\frac1{2\pi}\int M_\rho(y)|\widehat f(y)|^2dy`$. The prime part is bounded below by $`-P_\rho(L)\|f\|_2^2`$ because $g$ vanishes for $|t|\ge L$ and $`|g(t)|\le\|f\|_2^2`$. The correction from the trivial summands is $`2b\Re(H_f(0)\overline{H_f(1)})`$ in the centered transform notation of Chapter 17. On $J$, $`|H_f(0)|`$ and $`|H_f(1)|`$ are each at most $`e^{L/4}\sqrt L\,\|f\|_2`$, by Cauchy–Schwarz. Therefore the correction is bounded below by $`-2bLe^{L/2}\|f\|_2^2`$. Applying SP1 gives

```math
Q_\rho(f)\ge\frac1{2\pi}\int_{\mathbb R}
\left(\frac d2\log\max(1,|y|/2)-B\right)|\widehat f(y)|^2dy.
```

The weight is at least 1 for $|y|\ge Y$ and at least $-B$ elsewhere. This proves the displayed lower bound.

For an orthonormal list $`f_1,\ldots,f_k`$ in a strictly negative subspace, each vector must have band energy $`\frac1{2\pi}\int_{-Y}^Y|\widehat f_i|^2>1/(B+1)`$. But Bessel's inequality applied to the vector $t\mapsto e^{-iyt}$ in $L^2(J)$ bounds $`\sum_i|\widehat f_i(y)|^2\le L`$. Integrating gives $`k/(B+1)<LY/\pi`$, proving the first assertion.

If the first $m$ moments vanish, subtract the Taylor polynomial of degree $m-1$ of $e^{iyt}$ when computing $\widehat f(y)$. The real-variable integral remainder is at most $|yt|^m/m!$ since $|e^{ix}|=1$ for real $x$. Thus for $|y|\le Y$,

```math
|\widehat f(y)|\le\sqrt L\,\|f\|_2\frac{(YL/2)^m}{m!}.
```

Insert this in the band integral to prove the second bound. The factorial term tends to zero as $m$ grows with $Y,L$ fixed, so a finite search finds a sufficient $m$, using strict rational upper estimates for the computable constants. ∎

This establishes a strictly positive finite-codimension subspace for **every** bounded support length, not just for small $L$ or large conductors. It does not show that the complementary directions or their cross terms with that subspace are nonnegative. The bound can be extremely large.

## SP3. A genuine self-adjoint operator on a bounded support interval

We give a functional-analytic realization of the form (not an absolute geometric one). Regard $L^2(J)$ as the functions on $\mathbb R$ extended by zero. Let $`\mathcal H_J`$ be the completion of $`C_c^\infty(J)`$ for the norm

```math
\|f\|_{\log}^2=\frac1{2\pi}\int_{\mathbb R}
\log(2+|y|)|\widehat f(y)|^2\,dy.
```

It embeds continuously and injectively in $L^2(J)$: the weight is bounded below by $\log2$, and the weighted Fourier-space completion retains the zero extension outside $J$. Its image is dense since it contains the compactly supported smooth functions.

**Proposition SP3.** The signed form $`Q_\rho`$ on this domain extends to a closed lower-bounded Hermitian quadratic form on $L^2(J)$, with form domain $`\mathcal H_J`$. Its associated self-adjoint operator has compact resolvent. The negative spectral subspace has finite dimension bounded as in SP2.

**Proof.** The exact expression in RS3 is the sum of:
- the gamma Fourier-multiplier form with multiplier $`M_\rho`$;
- the constant conductor term $`\log N_\rho`$;
- finitely many bounded compressed translation operators and their adjoints, given by $f(t)\mapsto f(t-u)$ restricted to $J$ with zero extension, where $u=m\log p$;
- the rank-at-most-two form from the expected poles, using the bounded linear functionals $`\int_J f(t)e^{\pm t/2}dt`$.

For example, the autocorrelation at a positive shift is the inner product of $f$ with its translated zero extension, and the opposite shift contributes the conjugate, so the prime form is Hermitian and bounded on $L^2(J)$. The coefficients are exactly those of RS3, not fitted to the zeros.

By SP1, after adding a sufficiently large multiple of $`\|f\|_2^2`$, the gamma form is comparable above and below by positive constants to $`\|f\|_{\log}^2`$. The other terms are bounded forms on $L^2(J)$, so increasing that multiple again proves the same equivalence for $`Q_\rho`$ plus the multiple. Thus $`Q_\rho`$ is closed and lower-bounded on the stated complete domain. The standard representation theorem for closed lower-bounded quadratic forms yields a self-adjoint operator.

The embedding $`\mathcal H_J\to L^2(J)`$ is compact. In fact for a bounded set in $`\mathcal H_J`$, its Fourier tails outside $`[-Y_0,Y_0]`$ have squared $L^2$ norm at most a constant divided by $`\log(2+Y_0)`$, uniformly as $`Y_0\to\infty`$. On each finite frequency interval, the Fourier restriction map from $L^2(J)$ is a Hilbert–Schmidt integral operator (its kernel has modulus one on a finite rectangle). Its image of a bounded set is relatively compact. Combining this fact with the uniform Fourier tails and Plancherel proves compactness of the embedding.

For the self-adjoint operator, adding a large positive scalar produces an invertible positive operator whose inverse maps bounded subsets of $L^2(J)$ into bounded subsets of the form domain (by the coercive form estimate). Composing with the compact embedding gives compact resolvent. The inequalities in SP2 extend by continuity from the smooth core to the entire form domain, so the dimension bound applies to the negative spectral subspace. ∎

This gives a rigorous spectral problem on each bounded support interval, with the actual Artin prime traces and gamma terms. It is not a cohomological trace realization; the multiplier and prime shifts are imported from the classical explicit formula. In particular the existence of this self-adjoint operator does not prove that it is positive.

## SP4. A semidecision procedure for failure of signed positivity

Assume the finite Galois representation is effectively given (e.g. by a number field and algebraic representation matrices with the relevant inertia and Frobenius computations). In particular one can compute its conductor, dimensions at infinity, and the finitely many algebraic prime traces for any specified cutoff. We give a terminating witness search **if** unrestricted signed positivity fails.

**Theorem SP4.** There is an algorithm which, on failure of the condition in RS4, eventually produces a compactly supported piecewise-linear function with rational knots and complex rational values and a certified strictly negative upper bound for its extended form value. Such a certificate implies the existence of a smooth compactly supported negative test. If the form is nonnegative, the algorithm is not asserted to terminate.

**Proof.** Enumerate rational piecewise-linear compactly supported functions and dovetail certified approximations to their form values. The prime terms and the pole correction are bounded continuous forms on each $L^2(J)$ with a fixed support interval. The gamma term is continuous for the $H^1$ norm of the zero-extended function: SP1 gives $`|M_\rho(y)|\le C+d|y|`$ for an explicit $C$ after enlarging it, and Plancherel for the derivative bounds its integrability. Such rational piecewise-linear functions are dense in $H^1$ for approximation of a smooth compactly supported function: interpolate on rational grids containing its support strictly inside an interval, then approximate the finitely many values by complex rationals, with an arbitrarily small error in the piecewise-linear $H^1$ norm. Conversely a compactly supported piecewise-linear continuous function is approximated in $H^1$ by smooth compactly supported functions using convolution with an approximate identity. It follows that failure of RS4, which gives a smooth negative test, also gives a rational piecewise-linear negative test; every strictly negative piecewise-linear test in turn implies smooth failure.

For certification of a specific piecewise-linear test, use the exact finite prime terms of RS3. A rational upper bound on $e^L$ suffices for the prime-power cutoff; extra terms contribute zero when the autocorrelation vanishes. The autocorrelation can be evaluated by finite piecewise-polynomial integration, with certified approximations to the shift $\log p$ and continuity at interval endpoints. The conductor and pole contributions are ordinary finite computable real quantities. On bounded frequency intervals the Fourier transform, the gamma multiplier, and their product are computable continuous functions: one can integrate each linear piece explicitly or by certified quadrature, and evaluate the digamma real parts by the convergent series of SP1 with a uniform effective tail bound. The constants $\Psi(1/4),\Psi(3/4)$ are given by the usual reflection and duplication identities in terms of Euler's constant, logarithms and $\pi$, all computable.

For the omitted high-frequency part $`|y|>Y_0>1`$ of the gamma integral, the absolute error is at most

```math
\left(\frac C{Y_0^2}+\frac d{Y_0}\right)\|f'\|_2^2,
```

using the preceding linear-growth bound and Plancherel. The derivative norm of the piecewise-linear test is an exact rational number (squared norm). Thus a convergent sequence of certified error intervals for the complete form can be obtained. If any value is strictly negative, sufficiently accurate approximation eventually certifies it; dovetailing ensures that this happens for at least one test in the failure case. ∎

No numerical negative-witness search has been run here. In view of RS4, this is a one-sided effective test for a failure of the corrected signed critical-line divisor property, including unexpected Artin completion poles. Absence of a discovered negative witness is not evidence that the universal positivity statement has been proved.

## Remaining proof obligation

SP2 and SP3 concentrate the possible negative spectrum for each bounded interval into finitely many directions, with quantitative dimension control and an actual operator built from the classical formula. The dimension bound depends on the interval length, and the positivity of all directions has not been established. Testing only the finite moment span is insufficient because of cross terms with its infinite-dimensional complement; an exact Schur complement or independent global positivity mechanism is still needed. The construction also has no arithmetic-geometric origin and is not an absolute cohomological trace formula.

To prove the analytic cornerstone of the programme, an independent argument must show nonnegativity on every interval and every relevant representation, or give a genuinely global positive geometric pairing whose trace is RS3. Neither the finite-support operator nor its compact resolvent supplies that conclusion by itself.
