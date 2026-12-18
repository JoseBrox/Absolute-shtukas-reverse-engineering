# CP-204: sharp block compression for the actual shared Beal slots

18 December 2026 · Main/D · source comparison

[The exact slot partition theorem](../research/intrinsic-comparison/beal-shared-slot-partition-compression.md) gives a sharp pair-incidence bound for separating actual Witt receivers while preserving sharing within each block. It is insensitive to the ordering of previous pivot constraints. In the actual rational (D) two-adic profile, retaining the first pair and separating the third receiver costs at most (3/26) of the normalized local gain; the bound is attained in its stated branch.

Keeping a common first (m)-slot core and reading the rest individually gives summed error (O(m2^{-m})) under the stated local degree weights. This bounds only the error of carrying out separate arithmetic readouts; it does not construct an all-prime Witt ring or resolve the global source comparison.
