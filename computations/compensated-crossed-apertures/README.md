# Replay: compensated crossed apertures

This is the exact coefficient replay for [supporting windows for compensated crossed apertures](../../research/foundations-rebuild/supporting-windows-for-compensated-crossed-apertures.md). Run from this directory using Python 3 and SymPy:

    python3 verify.py | diff -u output.txt -

The replay checks 144 signed sectors and their capacity, label marginal, priced Gram, and prime-clock identities. It uses the named diagonal (A_high,V_base) versus (A_low,V_moved). It does not replace the original Gaussian rank, primitive path, or supporting-profile proof.
