# CP-242: Three edges with unchanged literal bits and independent carries

A new common lattice realizes 87 named observations on the three edges sharing one bit. It keeps both original cuts of every unused spectator bit and the original two-level bit scores. Each shear now stays within a single spectator cell. Carrying any subset of unused coordinate bits therefore leaves the necessary comparisons intact.

All 3,828 named covariance comparisons agree within their physical contingency-table classes. In particular this repairs the compound counterexample exhibited for the *previous* carrier. It does not assert closure under parity carries, dependent joins, arbitrary alphabet changes or disjoint/six-edge comparisons, nor a uniform mixed arithmetic price.

- [Proof with exact physical ledger and scope](../research/intrinsic-comparison/literal-flat-spectator-star.md)
- [Exact checker](../computations/check_literal_flat_spectator_star.py)
