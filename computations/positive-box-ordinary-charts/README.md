# Replay: ordinary charts on the positive compensation box

This accompanies [Ordinary comparisons on the positive two-parameter compensation box](../../research/foundations-rebuild/ordinary-comparisons-on-the-positive-compensation-box.md). From this directory, with Python 3 and SymPy:

~~~sh
python3 verify.py | diff -u output.txt -
~~~

The two positive grids have five and eight sampled readings, including the four conservative-box corners. The replay checks 96 and 225 common integer CRT blocks, their original Hermite forms and ordinary meets, and the unchanged strict marginal means at 2, 3 and 7. It also checks the two signed common-line plane configurations modulo 2 and 7 and their ordinary local meets. These are chart failures only.

Finally it checks the original strict dyadic four-corner comparison at \(r=b/2,\ \zeta=13b/16\) with interior point \((b/4,7b/32)\). The article proves that the same membership pattern holds on the indicated positive-rank bands, with normalized rank \(b^2/192\). This exact replay does not simulate Gaussian word admission, infer a digit in the actual scored meet, or assign a metric to the physical graphs.
