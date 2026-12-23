# Replay: primitive tubes and ordinary tensor meets

This packet accompanies [Ordinary tensor meets from synchronized primitive tubes](../../research/foundations-rebuild/ordinary-tensor-meets-from-synchronized-primitive-tubes.md). With Python 3 and SymPy, run from this directory:

~~~sh
{ python3 verify.py && python3 verify-native-depth-two.py && python3 verify-unsynchronized-two-slots.py; } | diff -u output.txt -
~~~

The main replay uses the four literal conductor-four coefficient lists from the same positive-rank primitive flag strip. It checks their ordinary relative Smith exponents and the exact tensor meet indices through four slots, including the extra digit not seen by the common mod-2 line.

The optional native replay checks the original moving-right/moving-upper q=3 coefficient lists: conductor 9, the depth-1 and depth-2 caps, and the relative signed spectrum. The optional hierarchical replay checks all 16,384 two-slot physical words against the prescribed-history construction in the unsynchronized control. The finite controls check arithmetic on the marked examples. They do not prove the metric-entropy estimate, supply a Gaussian cutoff, or produce a physical lift norm.
