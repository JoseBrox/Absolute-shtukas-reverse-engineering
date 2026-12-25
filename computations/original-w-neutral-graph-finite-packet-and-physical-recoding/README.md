# Original W: synchronized neutral-graph packet and physical recoding

The [primary study](../../research/foundations-rebuild/a-synchronized-finite-packet-for-the-original-neutral-graph.md) uses the original reflected neutral graph, one shared residual and a positive retained core to control finite prime-depth queries. Its spectral estimates require a supplied common counted form and are capped, not extreme-norm estimates. The [companion](../../research/foundations-rebuild/the-original-physical-recoding-versus-a-unit-word-realization.md) uses the different, unreflected original graph and rules out simultaneously making the literal recoding isometric and the earlier bar orthogonal while retaining the marked first-3 read. Regular copies give the measured arithmetic action, not a physical Hilbert realization or an obstruction to arbitrary oblique models.

Run with Python 3 and its standard library from this computation directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-physical-recoding.py | diff -u expected-output-physical-recoding.txt -
```

The checkers and expected stdout files are byte-identical to the accepted originals. The tests check exact cut, packet, recoding and algebraic graph controls. They do not construct a faithful joint finite counting stock or evaluate its spectrum.
