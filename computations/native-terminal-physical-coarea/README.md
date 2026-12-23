# Exact replays: physical lift volumes on one original terminal band

This accompanies the [article](../../research/foundations-rebuild/physical-lift-volumes-on-one-original-terminal-band.md). Run from the repository root with Bash, Python 3 and SymPy (the first script uses only the standard library):

```sh
set -o pipefail
(
  python3 computations/native-terminal-physical-coarea/verify.py &&
  python3 computations/native-terminal-physical-coarea/verify-metric.py
) | diff -u computations/native-terminal-physical-coarea/output.txt -
```

- `verify.py` checks the original mod-\(3\) detectors and the coefficients \(1,3\) on the selected row, the numerical rank factors, and 780 exact coarea calculations for induced quotient forms in a diagonal metric control.
- `verify-metric.py` uses a finite marked tensor block with original coefficient columns and an earlier graph component. It checks four rational unit-covolume metrics, the forced strict inverse coordinate, failure of the full transfer fixing the earlier space to be an isometry, and the difference between a restricted inverse and an inverse compression.

The scripts are finite arithmetic controls. They do not prove occurrence of the native Gaussian spill, supply a faithful physical Hilbert realization or decide the least-volume problem for all actual admitted words. The normalized \(b\log 2/40\) benchmark in the article belongs to the selected lane with the additional one-frame orthogonality.
