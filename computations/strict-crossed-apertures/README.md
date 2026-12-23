# Replay: strict crossed left apertures

This accompanies the [crossed-aperture calculation](../../research/foundations-rebuild/strict-crossed-apertures.md). From this directory run with Python 3 and SymPy:

    python3 verify.py | diff -u output.txt -

The finite models retain literal original source columns, nonzero earlier spill, and the original second coefficient row. The replay checks ordinary HNF and finite-depth cap formulas; it does not simulate the Gaussian scores or establish a supporting-window theorem.
