# Replay: three aperture graphs

This replay accompanies [the original three-aperture graph comparison](../../research/foundations-rebuild/three-aperture-raw-composition.md). Run with Python 3 and SymPy from this directory:

    python3 verify.py | diff -u output.txt -

The test compares exact HNF, ambient and relative prime-depth caps, and endpoint and middle raw lifts in finite integral models of the proved identities. It does not compute a full Gaussian-window limit.
