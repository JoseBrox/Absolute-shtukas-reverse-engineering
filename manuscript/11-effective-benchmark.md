# 11 — Effective weak conductor bounds for rational marked lines

**Status:** unconditional deduction from an established theorem. It supplies a weak quantitative benchmark for F0.5c–d, not a new S-unit estimate, not the desired sharp conductor inequality, and not a consequence of the proposed absolute-shtuka geometry.

**Attribution.** The effective height input is R. von Känel, *Integral points on moduli schemes of elliptic curves*, Corollary 7.2; his §7.2.3 also cites the stronger asymptotic Stewart–Yu bound. See [effective benchmarks](../references.md#effective-and-spectral-benchmarks). This chapter adapts that existing S-unit estimate to the radius benchmark; it is not an improved S-unit theorem.

## W1. Several marks

On $`\mathbb P^1_{\mathbb Q}`$ distinguish a rational point $P$ and $n\ge3$ distinct rational marks away from it. Normalize coordinates so $P=0$, one mark is infinity, a second is one, and the remaining marks are $`\lambda_1,\ldots,\lambda_{n-2}\in\mathbb Q\setminus\{0,1\}`$. Define $`R_v`$ as in R1, using actual embedded analytic discs avoiding all marks. Write

```math
\delta_v=\min(1,|\lambda_1|_v,\ldots,|\lambda_{n-2}|_v).
```

The proof of R1 applies unchanged: the linear disc gives the lower bound, the finite-place zero-free criterion applies to each omitted value, and the Koebe theorem applies to each omitted complex value. Thus $`R_v=\delta_v`$ at finite places and $`\delta_\infty\le R_\infty\le4\delta_\infty`$. In particular

```math
H_{\mathrm{rad}}=-\sum_v\log R_v\le
\sum_{j=1}^{n-2}h(\lambda_j),
```

because $`-\log\delta_v`$ is the maximum of the nonnegative numbers $`\log\max(1,|\lambda_j|_v^{-1})`$, hence no greater than their sum.

Suppose the marked line has smooth separated marked reduction outside the finite set of rational primes $S$. At each $p\notin S$, the three disjoint sections normalized to $0,1,\infty$ give an integral projective coordinate on the smooth genus-zero model, as in R1. Consequently $`\lambda_j`$ and $`1-\lambda_j`$ are both $p$-adic units for every $j$; they are rational $S$-units.

Put $`N_S=\prod_{p\in S}p`$ (empty product one). Von Känel's Corollary 7.2, *Integral points on moduli schemes of elliptic curves* (2014), gives for any rational $S$-unit solution $x+y=1$ the explicit bound

```math
\max(h(x),h(y))\le \frac32 (2^7N_S)\big(\log(2^7N_S)\big)^2+65.
```

This theorem is unconditional and uses established arithmetic results, not any target of the announcement. Applying it with $`x=\lambda_j,y=1-\lambda_j`$ proves

```math
H_{\mathrm{rad}}\le(n-2)\left[192N_S\big(\log(128N_S)\big)^2+65\right].
```

There is no exceptional set of admissible rational marked lines in this estimate. It is an upper bound depending on the reduced support and the number of marks. For fixed $S$ it also gives a finite effective enumeration of all the $`\lambda_j`$: write a rational number in lowest terms, bound its numerator and denominator by the exponential of the displayed height bound, and test the $S$-unit and separation conditions exactly. One may use rational upper bounds to avoid numerical ambiguity in the cutoff.

## Limitation and research use

The estimate grows essentially exponentially in the logarithmic conductor $`\log N_S`$; the sharp target is linear with leading coefficient arbitrarily close to one. For the four-pointed case the stronger known Stewart–Yu asymptotic height estimate quoted in von Känel's §7.2.3 is of order $`N_S^{1/3}(\log N_S)^3`$; that too is far larger than $`\log N_S`$. We use the explicit Corollary 7.2 because it immediately supplies a simple finite benchmark with specified constants.

This result calibrates what effective conductor control already means in the simplest model and provides a fallback finite search. It does not resolve F0.5c or the requested uniform sharp effectivity. A new arithmetic positivity theorem would need to replace the right-hand side by a nearly linear function of $`\log N_S`$, rather than merely construct the local radii more efficiently.
