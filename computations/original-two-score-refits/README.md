# Replay: original two-score refits

This accompanies [Original two-score refits and the actual-anchor comparison](../../research/foundations-rebuild/original-two-score-refits-and-the-actual-anchor-comparison.md). With Python 3 and SymPy, from this directory run:

~~~sh
{ python3 verify.py && python3 verify-spill.py; } | diff -u output.txt -
~~~

The main replay checks 16 literal two-pivot finite determinant cases; all 16 have noncontained earlier spill. It also checks nine exact opposite-score identities and rational coefficient-sign and gap bounds. The two printed Gaussian decimal evaluations are illustrative, not proofs; their last digits may vary with the platform.

The independent spill replay constructs the original two 54-row right matrices with different terminal thresholds and nonzero graph spill. It checks the original second minus-3 generator and its earlier \(-e_3\otimes r_{12}\) contribution, membership of the charged generator on its own second diagonal, and nonmembership of the spilled component in the first marked raw image modulo 3.

Neither replay simulates Gaussian score admission, measures the actual tolerance shell, or decides the intrinsic order for the fixed actual pair.
