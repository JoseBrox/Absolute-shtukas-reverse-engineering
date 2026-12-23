# Replay: fixed product prices in the two-slot route test

This supports the [fixed positive price comparison](../../research/foundations-rebuild/fixed-positive-prices-on-paired-lifts.md). Run from this directory using Python 3 and SymPy:

    python3 verify.py | diff -u output.txt -

The program checks exact scalar-route determinant and crossover formulas. The local routes are actual original labels, but the specified route energy is not a physical-lift norm.
