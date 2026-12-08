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
