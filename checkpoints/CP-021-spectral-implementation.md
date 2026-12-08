# CP-021 — General rational window certificates and conditional strictness

**Track:** F0.8. **Status:** implemented finite-parameter lower and upper certificate routines; three exact tests; conditional structural strictness theorem. No unrestricted sign proof.

[Chapter 33](../manuscript/33-spectral-implementation-and-strictness.md) and [certify_window.py](../computations/certify_window.py) implement the complete signed Artin form, using rational symbol intervals, an upper step approximation to the positive clipped kernel, finite polynomial matrices with operator-norm errors, the complex prime phases and rank-two pole correction. Exact rational LDL/Schur elimination certifies strict positive lower bounds. Polynomial trial Fourier integrals with certified tails give upper bounds. Input local traces must themselves be certified; parameter choices are supplied, not automatically optimized or globally dovetailed.

Executed certificates: $\chi_4$ at length 1, nonreal $\chi_5$ at length $4/5$, and the corrected zeta form at length $1/10$, each with bottom eigenvalue $>1/100$. For the first, the trial upper bound is $41/20$. No external interval package is required. The optional python-flint installation was unavailable due to network access, and was not needed for the exact rational approach.

SC4 proves that if the global corrected divisor property holds, every bounded-window form is strictly positive. It uses modulated test functions in the explicit formula to prove superlinear growth of distinct spectral ordinates, and Jensen's theorem to exclude a nonzero compactly supported null vector. This is a conditional structural theorem; it does not prove the conjectural divisor property.

## Next steps

1. **F0.8:** prove the unrestricted signed positivity theorem or construct the independent geometric trace/pairing. Finite-window certificates, even on a large list, do not suffice.
2. **F0.8:** optimize the certification routines and generate certified algebraic prime trace enclosures if larger numerical experiments become useful.
3. **F0.5c:** retain the independent Kummer-source-to-differential comparison as the highest-priority arithmetic problem.
