# Polynomial values and packing

**Status:** intended targets from PolynomialValues and related files; one elementary conditional implication. Track A2. These are not questions about prime values of polynomials.

For $`f\in\mathbb Q[X,Y]`$ bounded below on $\mathbb Z^2$, the Landau–Few assertion is that the number of **distinct** values in the range $`[-N,N]`$ satisfies

```math
\#\big(f(\mathbb Z^2)\cap[-N,N]\big)\ll_f\frac{N}{\sqrt{\log N}}\qquad(N\ge2).
```

The scale is consistent with the classical Landau–Ramanujan count for $f=X^2+Y^2$. The condition counts values, not representations. A fixed rational polynomial has bounded denominator on integer inputs, so its image in a bounded interval is finite.

**Conditional implication.** If the asserted bound holds and $f$ maps all integer pairs onto the nonnegative integers (with image contained in them), then the left-hand side is at least $\lfloor N\rfloor+1$, contradicting the bound as $N\to\infty$. In particular such a polynomial bijection cannot exist.

The same statement file includes two distinct sector-packing assertions:
- A real-coefficient polynomial bijectively mapping integer lattice points of a positive-angular-width sector onto the nonnegative integers has total degree two.
- For the sector $`\{(x,y)\in\mathbb N^2: y\le\alpha x\}`$ with $`\alpha>0`$, any such polynomial bijection forces $\alpha$ rational as well as total degree two.

FueterPolyaConjecture concerns the uniqueness of the Cantor pairing polynomials on $\mathbb N^2$, additional integer/rational non-pairing results, and rational polynomial injections. FueterPolyaExplicit supplies an explicit odd-exponent injection target. Those are separate from the distinct-value estimate and need separate proof audits.

No derivation of the general Landau–Few assertion or the optimal sum-product target from the candidate absolute-shtuka structure is presently known within this project.
