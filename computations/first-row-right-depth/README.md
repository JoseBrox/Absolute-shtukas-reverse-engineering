# Replay: first-row right depth

This accompanies [the original first-row comparison](../../research/foundations-rebuild/support-survival-in-the-original-first-row-group.md). Run with Python 3 and SymPy from this directory:

    python3 verify.py | diff -u output.txt -

The finite replay checks signed original right columns, raw caps of two strict tensor slots, and a literal mod-3 residue. The actual Gaussian threshold and binomial limit arguments are separate.
