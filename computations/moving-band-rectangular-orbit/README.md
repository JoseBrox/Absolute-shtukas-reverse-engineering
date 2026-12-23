# Exact replay

This accompanies [the manuscript section](../../research/foundations-rebuild/common-minors-on-the-moving-band-orbit.md). From this directory run with Python 3:

    python3 verify.py | diff -u output.txt -

The replay tests signed minors, exact Gram comparisons, and the hostile named row. Finite matrices do not substitute for the supporting-score or asymptotic proof.
