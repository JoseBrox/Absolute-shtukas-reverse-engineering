# Replay: three aperture cyclic coefficient Gram

This accompanies [the three-aperture cyclic comparison](../../research/foundations-rebuild/three-companion-apertures-on-the-cyclic-rectangular-orbit.md).

Run from this directory, using Python 3 and the standard library:

    python3 verify.py | diff -u output.txt -

The fixture uses the six signed right columns and four signed left columns per right name with q=(2,7,7,2,2,7), five source-band types and four right sectors. The verifier checks 24 capacities and 24 marginals, 20 signed determinants and normalized one-slot valuations, exact nonzero Laplace selections across all 203 set partitions, regularized positive semidefiniteness by principal minors, and exact rational Jensen after raising to denominator 1440. Artificial deletions and nonfactorable prices test coefficient algebra only, not the physical graph or Gaussian cutoff proof.
