# 33 — Rational spectral certificates and strictness of positive windows

**Status:** the general finite-window lower and trial-upper certification routines of Chapter 28 are implemented in standard-library Python and executed on three test representations. A structural conditional theorem establishes strict positivity of every bounded window if unrestricted signed positivity holds. Neither unrestricted positivity nor a geometric trace has been proved. Track F0.8.

**Sources and scope.** The signed form and the bounded-support operator build on RS3–4 and Chapter 22, and the certified finite-window approximation on Chapter 28. Compact-window Weil-form studies have precedents in Connes–Consani and Chuk; see [window certificates](../references.md#formal-coefficient-covers-and-window-certificates) and [bounded-support spectral forms](../references.md#bounded-support-spectral-forms). The routines implement the particular Artin certificates specified here. The strictness assertion is conditional on unrestricted positivity and is not a proof of it.

## SC1. The implemented lower certificate

Use the full signed Artin symbol $S$ and expected-pole rank-two form $P$ of WC1. The user supplies the conductor, the dimensions $d_+,d_-,b$, and certified rational enclosures for the real and imaginary parts of the local traces $\operatorname{tr}(F_p^j)$, including ramified inertia invariants. All primes with $p^j<e^L$ must be provided; the script enumerates a rigorous upper cutoff and refuses to certify if a required trace is missing or a cutoff unresolved. It does not independently compute the Galois representation.

For a positive plateau $\beta$, first certify $S(y)\ge\beta$ for $|y|\ge Y$. The gamma difference series in SP1 increases with $|y|$, so it suffices to use its finite lower sum at $Y$ and subtract the sum of absolute prime coefficients. Divide $[-Y,Y]$ into rational cells. On each cell compute a rational interval containing the symbol throughout that cell, then use an upper step weight
$$w^*(y)\ge(\beta-S(y))_+.$$
This is obtained by taking the positive part of $\beta$ minus the lower endpoint of the interval. Use zero outside the certified band. Since $\pi>0$, replacing $1/(2\pi)$ by the upper rational bound $1/(2\pi_{\rm lo})$ and using $w^*$ can only increase the positive kernel in WC2. Therefore subtracting it gives a lower bound for the full form.

The interval calculations are elementary and certified: Machin's formula and alternating arctangent series enclose $\pi$; the series $2\sum_{k\ge0} z^{2k+1}/(2k+1)$ for $\log((1+z)/(1-z))$ is used after scaling by powers of two, with a geometric tail; Euler's constant is enclosed between $H_n-\log n-1/n$ and $H_n-\log n$. Reflection and duplication express the two initial digamma values at $1/4,3/4$ in these constants. At other frequencies the convergent difference series in SP1 is enclosed by endpoint evaluations and the elementary tail bound there. Prime phases are enclosed by Taylor remainder and the Lipschitz bound one for real sine and cosine, retaining the complex trace contribution. Positive square roots use integer square-root enclosures on a dyadic mesh. All interval rounding is outward using rational arithmetic.

Let $x=2t/L$ and approximate $e^{-iyt}$ by its polynomial in $x$ of order $m-1$. The Gram matrix $G$ of the monomial basis on the window has entries $L/(i+j+1)$ if $i+j$ is even, zero otherwise. The positive kernel on the truncated polynomial span has coefficient matrix
$$
W_{ij}=\frac{i_{\mathbb C}^{\,j-i}(L/2)^{i+j}}{i!j!}
\int_{-Y}^Y y^{i+j} w^*(y)\frac{dy}{2\pi_{\rm lo}},
$$
where $i,j$ are basis indices and $i_{\mathbb C}=\sqrt{-1}$. These moments are exact rational integrals of the step weights. The operator approximation error is bounded exactly as in WC3 by $A L\varepsilon_m(2+\varepsilon_m)$, where $A$ is the upper weight mass and $\varepsilon_m=(YL/2)^m/m!$.

Approximate the two real vectors $e^{\pm t/2}$ in the pole correction by their polynomials in the same span. For $E_0=2^{\lceil L/2\rceil}\ge e^{L/4}$, their uniform Taylor error is at most $\varepsilon_P=E_0(L/4)^m/m!$. The additional rank-one operator norm error is at most $2bL\varepsilon_P(2E_0+\varepsilon_P)$, by the same rank-one difference estimate as in WC3. Thus there is one rational total error $E$ valid on the entire Hilbert space, including all cross terms. Subtract the rational polynomial pole coefficient matrix from $W$ and call the result $W'$. The lower certificate for $\lambda>u$ is:
- $\beta-u-E>0$ (the orthogonal complement of the polynomial span);
- the Hermitian matrix $(\beta-u-E)G-GW'G$ is positive definite.

For complex traces the script realifies the Hermitian matrix to a symmetric real block matrix. It rounds entries to dyadic rationals and subtracts a row-sum bound for the rounding error on the diagonal, preserving a lower matrix bound. Positive definiteness is certified by exact Schur/LDL elimination, testing all pivots for strict positivity. This is a sufficient certificate even if the actual infimum or a near-null direction is not numerically resolved.

For fixed $\beta$ with $\lambda_\beta>u$, take a sufficiently large $Y$ with strict certified tail margin, refine the symbol enclosures (including trace precision), then choose $m$ large enough. The step weights converge uniformly to the clipped weight on the fixed band; the corresponding kernel error is at most $L$ times their integrated difference. The polynomial and pole approximation errors tend to zero. Once $m$ is fixed, sufficiently fine rational matrix rounding preserves a strict positivity margin. Together with WC2, this proves existence of successful finite parameter choices for every $u<\lambda$ when the trace enclosures can be refined arbitrarily. The script implements a certificate for supplied parameters, not a fully automated dovetail over all refinements.

## SC2. Certified trial upper bounds

The upper routine accepts a complex rational polynomial in $x=2t/L$ vanishing at both endpoints, extended by zero to the line. Its squared $L^2$ norm and derivative norm are computed exactly from polynomial moments. It belongs to the form domain since its zero extension is in $H^1$.

On bounded frequency cells its Fourier transform is enclosed using exact polynomial moments of the trial function and Taylor remainder for the complex exponential at the cell midpoint. The variation in the cell is bounded by the Lipschitz constant $(L/2)\|f\|_1$, using a rational upper bound for that norm. Integrating the enclosure of $S|\widehat f|^2$ gives rational intervals. For the omitted high frequencies the error bound of SP4 applies, now with the bounded prime terms included in the constant $C$ of $|S(y)|\le C+d|y|$. The pole correction is enclosed by real exponential Taylor series with rational remainder. Division by the exact norm yields a certified interval for the trial Rayleigh quotient, hence an upper bound on the actual lowest eigenvalue.

Such polynomial trials are dense for purposes of Rayleigh upper bounds: on the scaled interval a smooth compactly supported function divided by $1-x^2$ extends smoothly up to its endpoints. Approximate this quotient and its derivative uniformly by complex rational polynomials (approximate the derivative by polynomials and integrate, adjusting the constant). Multiplication by $1-x^2$ gives $H^1$ approximation of the smooth core function, hence approximation in the form norm. The upper enclosures converge with refinement of the frequency cutoff, interval precision, Taylor order and mesh. This implements the upper certificate without requiring a separate piecewise-linear quadrature library.

## SC3. Executed tests

The exact script [certify_window.py](../computations/certify_window.py) was executed locally using Python standard-library rational arithmetic. The following certificates succeeded:
- Odd Dirichlet character modulo four, support length $L=1$: lowest eigenvalue $>1/100$; trial upper bound $\lambda\le41/20$.
- Nonreal primitive odd character modulo five with $\chi(2)=i$, support length $4/5$: lowest eigenvalue $>1/100$. This checks the complex prime phases and realified Hermitian matrix.
- Trivial representation (Riemann zeta function with its corrected pole contribution), support length $1/10$: lowest eigenvalue $>1/100$. This checks the pole-vector approximation and correction.

The earlier exact chi-four bound of WC4 used a shorter window $4/5$; the new bound on length one extends that benchmark. No claim is made about best known numerical window bounds or about a zero-free region beyond what these finite form certificates assert. Exact input files and commands are in [computations/README.md](../computations/README.md). Finite parameter searches can be expensive (the elementary prime enumeration itself grows exponentially in $L$, and the matrix conditioning requires high rational precision). A general optimized search driver, independent computation of Artin traces, and scalable certified arithmetic are not supplied.

## SC4. Structural conditional strictness on every window

There is a useful strengthening of the global positivity criterion that does not require an external zero-multiplicity bound.

**Theorem SC4.** For a nonzero finite-image representation as in RS4, assume unrestricted signed positivity, equivalently that the corrected signed divisor $\mathscr D_\rho$ has nonnegative multiplicities and lies on the critical line. Then for every finite $L>0$ the lowest eigenvalue of the window operator of SP3 is **strictly** positive.

Conversely, strict positivity for every positive rational window length implies unrestricted signed positivity. Consequently, if the global conjectural divisor property holds, the strict lower-certificate procedure of SC1/WC3 can certify a positive bound on every fixed rational window (given sufficiently precise effective trace data). This is a conditional assertion, not a proof of the global property.

**Proof.** Write the positive divisor on the line as $\sum_\gamma m_\gamma[1/2+i\gamma]$, with $m_\gamma>0$ at its support. We establish that its number of *distinct* ordinates up to absolute value $R$ grows faster than any constant times $R$.

Take a fixed smooth compactly supported $f$ with nonzero integral and modulate it by $e^{-iTt}$ to center its Fourier transform at $T$. Translation in the frequency variable sends the zero-side form to
$$Q(f e^{-iTt})=\sum_\gamma m_\gamma |\widehat f(\gamma-T)|^2.$$
On its fixed support interval the prime and pole contributions are bounded in absolute value by a constant times $\|f\|_2^2$, independently of $T$, by the bounded forms of SP3. The gamma estimates of SP1 and Plancherel show
$$Q(f e^{-iTt})\le d\log(2+|T|)\|f\|_2^2+O_f(1).$$
Indeed $\log(2+|T+y|)\le\log(2+|T|)+\log(2+|y|)$, and the latter term integrates against the rapidly decaying fixed Fourier transform. Also for large positive $T$,
$$Q(f e^{-iTt})\ge c_f\log T-O_f(1),\qquad c_f>0.$$
For the lower bound it suffices to keep the nonnegative logarithmic term of SP1 on a fixed frequency interval of the original $\widehat f$ containing at least half its $L^2$ mass; for $T$ large its shifted frequencies all have magnitude at least $T/2$. Absorb the other lower-bounded terms into the constant.

For a specific spectral ordinate $\gamma$, positivity bounds its single term by the entire sum, so
$$m_\gamma |\widehat f(0)|^2\le d\log(2+|\gamma|)\|f\|_2^2+O_f(1).$$
Now choose $f(t)=\phi(t/A)$ for a fixed smooth compactly supported $\phi$ of nonzero integral and arbitrary fixed $A>0$. The ratio of its squared integral to its squared norm is $A|\int\phi|^2/\|\phi\|_2^2$. Thus the coefficient of $\log(2+|\gamma|)$ in the multiplicity bound can be made arbitrarily small. For every $\epsilon>0$,
$$\max_{|\gamma|\le R}m_\gamma\le\epsilon\log(2+R)+C_\epsilon.$$

On the other hand integrate the lower bound for the fixed unscaled $f$ over $H\le T\le2H$ as $H\to\infty$. The integral of the right-hand sum over ordinates with $|\gamma|>3H$ tends to zero: there $|\gamma-T|\ge|\gamma|/3$, the transform is Schwartz, and the absolute divisor counting function has polynomial growth by RS3. Use a sufficiently large Schwartz exponent and sum over dyadic annuli, including the factor $H$ from the integration range. For each remaining ordinate the integral is at most $\int_{\mathbb R}|\widehat f(y)|^2dy$. Positivity permits the exchange of sum and integral. Consequently, for a positive constant $c$ independent of $H$,
$$\sum_{|\gamma|\le3H}m_\gamma\ge c H\log H$$
for sufficiently large $H$. This is a lower multiplicity-count estimate obtained directly from the explicit form. Combining with the arbitrarily small coefficient in the upper individual-multiplicity bound proves that the ratio of the number of distinct ordinates in $[-R,R]$ to $R$ tends to infinity.

Now suppose there is a nonzero vector $u$ in the form domain of SP3 on a fixed window with $Q(u)=0$. Approximate it by the smooth compactly supported core in the form norm. Its Fourier values at any fixed real ordinate converge, by $L^2$ convergence on a finite interval and the Cauchy–Schwarz bound for pointwise Fourier evaluation. The quadratic forms converge as well. Fatou's lemma for the positive discrete divisor then gives
$$0=Q(u)\ge\sum_\gamma m_\gamma|\widehat u(\gamma)|^2.$$
Thus its Fourier transform vanishes at every spectral ordinate.

But the Fourier transform of a nonzero $L^2$ vector supported on a bounded interval is a nonzero entire function of finite exponential type: the defining integral has growth at most $\sqrt L\|u\|_2 \exp((L/2)|\Im z|)$ for a centered window, and is nonzero by Fourier injectivity. Jensen's formula, centered at any point where it is nonzero, bounds the number of its zeros in a disk of radius $R$ by $O(R)$ (compare radii $R$ and $2R$). This contradicts the superlinear count of distinct ordinates on which it vanishes. Hence no such $u$ exists.

Under the hypothesis the closed form is nonnegative, and SP3 gives a self-adjoint operator with compact resolvent. Its bottom eigenvalue is attained, so absence of a nonzero null vector forces the bottom to be strictly positive. Conversely any smooth compact test has support in a bounded window, and by translation can be placed in a centered rational-length window; positivity on those windows proves unrestricted positivity. ∎

This resolves the possible equality-with-zero ambiguity of WC3 *under the global positivity hypothesis*. It does not show that the hypothesis is true. In particular, proving strictly positive lower certificates for any finite list of windows still cannot establish unrestricted positivity; a genuine uniform structural argument is necessary.

## Remaining tasks

The signed explicit formula and its complete window operators are now computationally testable without knowing their zeros. The independent analytic cornerstone remains the geometric trace realization and nonnegativity on every window or an equivalent unrestricted test class. The arithmetic GP cornerstone is still separate.
