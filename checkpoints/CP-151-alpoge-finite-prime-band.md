# CP-151: a finite positive band from Alpöge's prime kernel

18 December 2026 · Main/D · D-019 · F0.8 · base 78fc0065dabc56b06c6e0ef9d82d5770e78167bf

[An exact compact filter](../research/grh-comparison/alpoge-finite-prime-band.md) is a rational linear combination of the pinned prime kernels at finitely many dilations. It is positive on its prime band, cancels identically outside, and its Mellin multiplier has no zeros on the relevant closed-side strip. A fixed-field power estimate for this one band would continue the centered prime series. A one-sided lower bound at the identity label also gives a precise fixed-field GRH criterion; neither required estimate is proved.

For the source's original endpoint transfer, the same kernel calculation gives a smaller sufficient cutoff. A family of actual real quadratic fields proves the sharp worst-case information radius when only the finite local algebras are given, without asserting uniformity in a known defining field. This complements the local Artin readouts and does not imply the separate Artin critical-line positivity input. The exact checker verifies the kernel identities and actual CRT controls, not asymptotic prime-distribution estimates or Lean code.
