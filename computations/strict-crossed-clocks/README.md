# Replay: strict clocks in a crossed aperture rectangle

This accompanies the [strict rectangular clock comparison](../../research/foundations-rebuild/strict-clock-envelope-on-a-crossed-aperture-rectangle.md). From this directory use Python 3 and SymPy:

    python3 verify.py | diff -u output.txt -

The replay checks the original graph and congruence matrices, exact one-slot masses, and the two-slot corner counterexample. It does not infer a Gaussian supporting profile or an actual projected-window rate.
