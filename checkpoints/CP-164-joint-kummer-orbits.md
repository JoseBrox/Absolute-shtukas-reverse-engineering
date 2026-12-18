# CP-164: finite Kummer tests and an exact cross-prime obstruction

18 December 2026 · Main/D · foundational source comparison

- [The varying rational Kummer calculation](../research/intrinsic-comparison/glazer-varying-kummer-certificate.md) gives a finite exact generator for every bounded-degree dyadic evaluation lattice, and [the odd-prime formula](../research/intrinsic-comparison/glazer-kummer-mixed-prime-orbits.md#1-exact-all-degree-evaluation-smith-orders-at-odd-p) gives every Smith order for arbitrary odd (p). This handles varying input functions on a rational base, with positive rational constants and aligned radicals. The [exact checker](../computations/check_glazer_kummer_finite_orbits.py) tests the dyadic generator.
- [The joint orbit at composite modulus](../research/intrinsic-comparison/glazer-kummer-mixed-prime-orbits.md#2-exact-joint-modulus-and-loss-of-independent-prime-matching) is cut out by quadratic character equations. Already (W=3) has individually legal observations at levels 4 and 3 that cannot coexist at level 12. The same equations compute the exact fibre index even when monomial projection hides some of the data.

This is a finite arithmetic comparison to Glazer's orbit method. It does not construct the full sixteen-letter geometry, extend to arbitrary algebraic constants, or derive primitive recursive Schanuel.
