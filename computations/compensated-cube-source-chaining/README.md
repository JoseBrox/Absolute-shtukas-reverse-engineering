# Exact replays: square-root source chaining on the original compensated cube

This accompanies the [article](../../research/foundations-rebuild/square-root-ordinary-comparison-on-the-original-compensated-cube.md). Run from the repository root with Bash, Python 3 and SymPy (the second script uses only the standard library):

```sh
set -o pipefail
(
  python3 computations/compensated-cube-source-chaining/verify.py &&
  python3 computations/compensated-cube-source-chaining/verify-guards.py
) | diff -u computations/compensated-cube-source-chaining/output.txt -
```

- `verify.py` uses the original six literal right vectors, fixed original \(q=(2,3,7,2,3,7)\), and a finite 18-coordinate primitive model with earlier terminal spill. It tests ordinary edge graphs, relative caps, tensor-floor scaling and primal telescoping. The displayed left-axis charge mask is fixed; this finite model is not a simulation of the Gaussian source or the full cube.
- `verify-guards.py` checks an original \(H_{23}\) block at \(3\): ordinary disjoint products and fresh powers of the reduced factor cylinders differ already at depth 3. A separate logical check, not an original cube datum, shows a linear positive-part length in a shared-component mixture with zero integrated drift.

The component centering, whole-cell source bounds, and actual score and coefficient-price estimates are analytical. Neither replay asserts a common adapted target basis, a physical lift norm or a square-root lower bound for actual supporting windows.
