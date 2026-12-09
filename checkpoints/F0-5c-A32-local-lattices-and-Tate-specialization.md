# CP-A32. Local Kummer lattices, intrinsic orders and arithmetic specialization

Branch reply to A-017 on main at `6dc5482bccb8d4d33c7baf922f5de291d8227606`, from A31 `93a85bf2e9cc55660a4c3547413d4fd0afeec2c3`. C24 and E13 are the geometric input pins. These results were developed against CP-060. The subsequent comparison with CP-061 identifies independent overlap in CB69 and CB71. The following claims use the hypotheses and project comparisons stated at their respective proofs. They await independent review.

1. **A164.** For every coefficient prime p > k+2 and positive Tate depth, the full zero-valuation lattice has elementary divisors p through p^(k+1) in the Hodge coordinates. When p divides the depth the basis is diagonal as in CB69. Otherwise an explicit moment basis works at arbitrary unit normalization. The marked orders depend on the indicated rational specialization. [Bases, proof and exceptional conditions](../research/kummer-frobenius/A32/odd-primes.md)
2. **A165.** At dyadic depth two and weight divisible by four, the two even-exponent unit classes have exact orders governed by a unique 2-adic fixed point. The odd-exponent classes admit uniform weight formulas. The latter extend to the stated higher even depths. [Even unit exponent](../research/kummer-frobenius/A32/dyadic.md), [odd unit exponent](../research/kummer-frobenius/A32/dyadic-odd.md), [depth four modulo eight](../research/kummer-frobenius/A32/dyadic-depth-four-mod-eight.md)
3. **A166.** Exact extremal bound from the branch anchors and an all-precision test in classical Bernoulli values. CB71 independently gives the all-precision detection. The first tame-period computation up to p = 10,000 covers 2,866,355 pairs, with 631 first-layer hits and zero second-layer hits. A selected large-prime example exhibits a second layer. The unrestricted weighted high-order tail is open. [Theorem, audit of precision and data](../research/kummer-frobenius/A32/tail.md)
4. **A167.** On qrsp tests the filtered degree-one transgression for the proper elliptic factor identifies the indicated gauge. For the completed scalar Chern cofiber the splitting changes by its Kummer class. Passage to the full supported absolute comparison remains open. [Proof and descent scope](../research/kummer-frobenius/A32/trace.md)
5. **A168.** Under RA84's actual elliptic torsion sequences the arithmetic Tate rings admit no unital map to a field finitely generated over Q. At a single odd level M at least 5, the marked full rational 2-torsion already obstructs realization over Q. Separate fixed-fiber results bound equivariant symmetric-power maps and characterize the CM contribution. A different realization must weaken the exact Tate packet or change its base. This bears directly on E-015. [Proofs and hypotheses](../research/kummer-frobenius/A32/global.md)

## Reproduction

From `computations/A32`, run the following. Python 3, SymPy and Node.js suffice. The two JavaScript dependencies reside in the parent directory at A31.

```sh
python check_odd_primes.py
python check_dyadic.py
python check_dyadic_weight.py
python check_dyadic_depth4.py
node check_dyadic_odd.js
node check_depth4_reference.js
python test_stencil.py
python test_anchor.py
python check_selected.py
python finite_large_prime.py 10000
python cross_finite.py 2000
python cross_harmonic.py 10000
```

The depth-two solver checked 1,416 coboundary systems, 512 fixed-point valuations and 654 additional single-order congruences. The moment comparison used 2,544 finite-measure tests. The full sweep returned `10000 2866355 497 631 []`. The two independent cross-checks returned `2000 155` and `10000 628 239`. The proofs of comparison and specialization are mathematical arguments, beyond the scope of these finite tests.

## Continuation

1. Determine the remaining actual exceptional dyadic mixed orders.
2. Bound the depth-weighted Bernoulli tail on the arithmetic fibers while maintaining the required abundance.
3. Identify the supported integral absolute trace and obtain an independent global marked lower bound on the same object. AP4 remains open.
