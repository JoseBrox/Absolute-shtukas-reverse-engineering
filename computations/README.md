# Exact computations

Run from the repository root with Python 3 (standard library only):

~~~sh
python3 computations/check_gluing.py
~~~

Expected output:

~~~text
Verified 17 exact cyclotomic gluing indices.
~~~

The script constructs the actual residue matrix in integral monomial bases, computes its determinant using fraction-free Bareiss elimination, and compares it to Theorem C3c. The cases use primes 2, 3 and 5, with several layers and thicknesses; matrices of dimension greater than 60 are skipped. This is a finite independent check of the proof's formula, not a proof of the formula or of a major conjecture. Executed locally before the initial commit. No external dependencies, secrets, or network access are required.

## Arithmetic differential checks

Run `python3 computations/check_arithmetic_differentials.py`. An equivalent local Python calculation was executed on the full specified range: 6,856 ordered primitive triples with $3\le c\le150$, including 6,792 explicit two-coordinate congruence-kernel enumerations for modulus at most 32. The saturation factor was at most 7 in that range (attained at $(1,127,128)$). This is finite evidence for the elementary identities, not evidence that the desired asymptotic slope bound holds. Exact rational arithmetic also checked the two numerical Laurent-series bounds in ELL1, $99/3136$ and $1521/43904$, against $1/16$.

## Prime-dependent cyclotomic jets

Run `python3 computations/check_prime_jets.py` (Python 3.8 or later). Executed locally, with the following exact output:

```text
CJ1: 34419 coefficients and 1203 critical-order congruences.
CJ3–4: 3043 primitive triples and 13511 prime axes; exact cancellation in every case.
```

The first loop forms prime-power products using ordinary binomial coefficients, including three distinct integral multipliers, and checks all jets through at least order 64 for $1\le n\le160$, including every critical order. The second evaluates the actual additive lifts on each prime axis for all ordered positive primitive triples with $2\le c\le100$, checks the prescribed transverse residues, adjusts each lift, and constructs the CRT combination in exact rational arithmetic. These checks complement the general proofs in Chapter 20; they do not prove an asymptotic height estimate.

## Full mixed first-layer jet lattice

Run `python3 computations/check_mixed_jets.py` (Python 3.8+). Executed locally, with output:

```text
30 triples; 1090 nonconstant monomials; exact modular lattice and base-coset checks passed.
```

The range is $2\le c\le40$, $1\le a\le b$, $\gcd(a,b)=1$, and $R\le70$. The script constructs the actual pair-product generators and certifies integer lattice equality by inclusion and modular rank at every possible index prime. It also checks the explicit base affine coset. An initial direct HNF calculation timed out; the completed modular test replaces that method, not the general proof. No asymptotic conjecture is tested by this calculation.

## Exact odd Dirichlet character window certificate

Run `python3 computations/check_chi4_window.py` (standard library). Executed locally, with output:

```text
Exact certificate: mass < 23/20; chi_4 form > (2/25)||f||^2 for nonzero tests of support length <= 4/5.
```

This checks the explicit rational lower digamma symbol, constant bounds and Riemann-sum mass estimate in WC4. The classical formula and analytic norm argument are proved in Chapter 28. No floating-point estimates or zeros of L-functions are used. The general finite-matrix certification algorithm of WC3 has not yet been implemented.

## Higher-layer and coherent Witt defect checks

Run `python3 computations/check_higher_witt.py`. The exact computation checked 77 higher-layer index instances, 5,376 odd-prime carry valuations and congruences, and 3,303 balanced Archimedean inequalities. The ranges are given in the script. These use modular elimination and integer arithmetic; no inference to sharp abc is made.
