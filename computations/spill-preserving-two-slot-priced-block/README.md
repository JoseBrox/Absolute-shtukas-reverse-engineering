# Replay: two-slot scalar lift coefficients

This accompanies the [spill-preserving two-slot calculation](../../research/foundations-rebuild/spill-preserving-two-slot-priced-block.md). From this directory run with Python 3 and the standard library:

    python3 verify.py | diff -u output.txt -

The program constructs the displayed signed scalar lift columns on the actual named route catalogues, tensors before taking common coordinates, and checks the four-axis and two-axis unit-price coefficient determinants. It does not assign physical graph norms or infer rank of a scored window.
