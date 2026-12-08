# CP-017 — Full-power formal Habiro descent and certified window eigenvalues

**Tracks:** F0.7–8. **Status:** exact classification under full power comparison, and convergent certified finite-window lower/upper bounds proved. General localized descent, absolute trace and unrestricted positivity remain open.

[Chapter 27](../manuscript/27-formal-habiro-etale.md) extends the finite étale classification of Chapter 26 to the literal inverse-limit formal Habiro ring with coefficients in a base ring. On $q^m=1$ the $m$-th power map collapses to the constant fiber at $q=1$. Full power isomorphisms normalized at that fiber therefore identify every finite étale layer with the constant pullback. The cocycle gives compatibility across divisibility, nilpotent lifting gives all thickened layers, and finite projectivity permits passage to the limit. In the arithmetic case varying the base open recovers the usual finite Galois category. This does not assert extension of localized modification maps or identify the Frobenius-twisted relative Habiro rings with constant extensions.

[Chapter 28](../manuscript/28-window-spectral-certificates.md) uses the complete signed Artin Fourier symbol and the rank-two pole correction. Clipping the symbol at a high plateau gives a monotone sequence of lower spectral bounds converging to the actual lowest window eigenvalue. The compact band operator is approximated by finite Taylor matrices with explicit operator norm error, including all cross terms. Together with certified trial upper bounds, this proves computability of the lowest eigenvalue on each fixed rational window, and gives a certificate whenever it is strictly positive or negative. It does not decide equality with zero, prove a sign for every window, or furnish a geometric trace.

The companion script certifies, by rational arithmetic alone, the example
$$Q_{\chi_4}(f)>(2/25)\|f\|_2^2$$
for nonzero tests of support length at most $4/5$. The general finite-matrix algorithm is proved but has not been implemented.

## Next steps

1. **F0.5c:** the independent arithmetic quotient slope theorem remains the highest priority.
2. **F0.7:** analyze extension of localized comparisons to the needed layers and compare the normalized category with the twisted relative Habiro constructions; recover integral derived ramification and a global trace object in that geometry.
3. **F0.8:** seek a structural sign theorem for the computed window infima, or a positive geometric pairing with the actual explicit formula. Computability at each finite window is not unrestricted positivity.
