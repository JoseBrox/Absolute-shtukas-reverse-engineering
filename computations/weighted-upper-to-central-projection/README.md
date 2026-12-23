# Replay: weighted upper-to-central projections

This accompanies [Two-score tilts and the original upper-to-central projection](../../research/foundations-rebuild/two-score-tilts-and-the-original-upper-to-central-projection.md). With Python 3 and SymPy, from this directory run:

~~~sh
{ python3 verify.py && python3 verify-projection.py; } | diff -u output.txt -
~~~

The weighted-spill replay checks complementary primitive prefixes for the original four columns, the eight-row common-phase index pairs, 30 exact hinge integrals, matching own index and generic score volume, and the hinge area \(1/24\). The independent projection replay checks all original opposite complements in the finite 12-coordinate model. The same own indices and full upper repair accompany a zero, unit, or 3-multiple projection; the corresponding paid-strip gains are \(0,1,0\).

These exact tests concern the indicated ordinary primitive and common-phase models. The fixed Gaussian-paired comparison and the actual AP-007.24b one-cut acquisition are analytic arguments. The replays neither identify fractional volume models nor evaluate a sharp coefficient for the canonical original marked triple.

Original script SHA-256 values:
- verify.py: 1af21305c62b8c1578be0fcd15991989e17560956b9efd5a601f2437abd197a8
- verify-projection.py: bb05c1a18e232188e5e004f894c8f7f7efa99aca17c847b249bfbc93f92e9e40
