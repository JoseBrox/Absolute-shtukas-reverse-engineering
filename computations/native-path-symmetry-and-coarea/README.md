# Exact controls for native path symmetry and coarea

These scripts accompany [Native path symmetry and strict physical coarea](../../research/foundations-rebuild/native-path-symmetry-and-strict-physical-coarea.md). They use exact linear algebra over the integers and rationals.

Requires Python 3 and SymPy. From this directory run:

```sh
printf '%s\n' '$ python verify.py'
python verify.py
printf '%s\n' '$ python verify-opposite.py'
python verify-opposite.py
```

Compare with [output.txt](output.txt).

- `verify.py` checks the six permutations of the nonzero bit forms, the aligned and twisted positive-step diagrams and their primitive pair grids, a one-involution grade scaling and its omitted-pair cost, and the original W coefficient blocks and center \(119/480\) normalization.
- `verify-opposite.py` independently checks the zero-cut symmetry, a non-tight metric with the same unitary action, the positive aligned and twisted coareas, and the W center normalization.

The finite marked controls do not realize a continuous Gaussian Hilbert model or supply W with a physical metric. The center calculation certifies the normalizing coefficient conditional on the article's metric hypothesis.
