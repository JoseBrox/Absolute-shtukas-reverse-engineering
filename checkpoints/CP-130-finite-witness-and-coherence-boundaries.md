# CP-130. Half-grid witness size and coherence of truncated Witt maps

18 December 2026 · Main/D · D-019 · F0.7a / F0.7b · Base `9d2a0260ee07ee10b8c0a20ce45c379c5b1db1ad`

1. **Sharp half-grid boundary.** [The explicit plane model](../research/intrinsic-comparison/finite-grid-witness-lower-bound.md) is a universal finite witness with up to three half-rank colors. Four colors encode polynomial recurrences, so no finite witness can realize every rational test on that one grid. A single depth-one residue test can force any specified minimum multiplicity while retaining four colors. This makes the finite-list qualification in CP-128 essential.
2. **Actual Witt truncations.** [The exact natural multiplier](../research/intrinsic-comparison/witt-natural-retractions.md#5-all-actual-augmentation-truncations-with-a-closed-formula) on the weight-$d$, length-$s$ stage is $m^s$ times the part of $(s-1)!\gcd(s,d)$ supported on primes dividing $m$. The same analysis [computes the least coherent clearing multiplier](../research/intrinsic-comparison/witt-natural-retractions.md#6-the-price-of-coherent-composition) along index factorizations. This is a finite-stage price before passing to the quotient. It does not impose an arithmetic degree or an action on arbitrary marked tensor objects.

## Next steps

1. Use the three-line model as a calibration for the balanced packet, while checking the actual bit profiles and interactions of the unbalanced packet separately.
2. Test which integral Witt retractions respect the placed markings and how their exact coherence price appears in mixed rows.
3. Compare a typed tensor operation with the pinned OpenAI proof and a named comparison input from the released Alpöge–Anonymous–Claude source.
