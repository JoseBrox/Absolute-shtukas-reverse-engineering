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
