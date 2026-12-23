# Exact replays: endpoint lift volumes for many original terminal readings

This accompanies the [article](../../research/foundations-rebuild/endpoint-lift-volumes-for-many-original-terminal-readings.md). Run from the repository root with Bash, Python 3 and SymPy:

```sh
set -o pipefail
(
  python3 computations/original-terminal-endpoint-lift-volumes/verify.py &&
  python3 computations/original-terminal-endpoint-lift-volumes/verify-interval-logvolume.py
) | diff -u computations/original-terminal-endpoint-lift-volumes/output.txt -
```

- `verify.py` builds a finite primitive graph model with the original right vectors and nonzero spill into a previous swept interval. It checks four literal inverse splices on one integral \(3E^3\) basis, and 64 graded, Hadamard, and strict volume identities over 16 rational metrics in that model.
- `verify-interval-logvolume.py` independently checks interval and tail determinant products in a different finite marked model, three right and 18 left signed determinant cases, the inverse splice with nonorthogonal lifted blocks, the oblique suffix angle, and the difference between equality of covariance spectra and equality of covariance operators.

Both are exact finite controls. They do not assign a physical Hilbert form to the original Gaussian rank diagram, compute actual admitted-word least lifts, or certify payment of a full physical Gram inequality.
