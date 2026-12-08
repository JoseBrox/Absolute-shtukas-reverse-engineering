# CP-005 — Global and spectral proof obligations

**Tracks:** F0.5c–d, F0.7–8. **Status:** two benchmarks completed, fundamental proofs open. Continues [CP-004](CP-004-family-comparison.md).

The new effective benchmark (Chapter 11) uses the established von Känel S-unit bound, independently of all announced targets. For a rational marked line with $n$ omitted marks and reduced bad support $S$, the optimal embedded-disc cost is bounded by

```math
(n-2)\left(192N_S(\log(128N_S))^2+65\right),\quad N_S=\prod_{p\in S}p.
```

This is weak (exponential in logarithmic conductor), not the sharp bound and not a novel Diophantine estimate.

The finite Galois construction in Chapter 12 keeps the local system separate from the coefficient-Frobenius maps. It obtains the genuine Artin factors at unramified primes, including explicit noncommuting $`S_3`$ Frobenius classes. A regularized determinant made of the higher-power prime terms is holomorphic and nonzero for $`\Re(s)>1/2`$; the remaining prime-linear term is precisely where new global analytic information is required. The construction does not supply an intrinsic absolute realization, the Archimedean factors, or a trace/positivity theorem for zeros.

## Next steps (master-plan order)

1. **F0.5a–b:** finish the two-sided comparison between admissible discs and intrinsic cotangent metrics on the stable moduli stack, with ramified descent and the genus-zero case. Chapter 10 supplies the upper direction on specified families. Verify how the metric behaves under contractions and changes of stable model.
2. **F0.5c (critical):** seek a global adelic Frobenius/capacity constraint on the cotangent degree. Test it first on the four-pointed projective line, where Chapter 8 gives an exact benchmark equivalent to abc. A local estimate, a freely chosen map, or the weak S-unit estimate cannot be promoted to the sharp target.
3. **F0.5d:** quantify U1–U2 by effective algebraic model construction, normalized blowup charts and explicit analytic radii; obtain controlled constants and prove the exceptional-set claims. The high-pole nonvanishing has no exceptional locus under its stated hypotheses, but the global estimate does not exist yet.
4. **F0.7:** construct genuine global descent including ramification; recover the ordinary Artin local-system data as a realization, not as an extra postulate.
5. **F0.8:** obtain a global trace identity with Archimedean terms and prove a positivity estimate. Local roots of unity and the absolutely convergent part of the Euler product do not imply ERH.

The main research priority remains F0.5c, not merely expanding the list of local identities. All five tracks have recorded concrete results or precisely delimited obstructions, but the P0 exit gate remains unmet.
