# Exact controls for literal anchors on original score windows

This bundle accompanies [the count criterion](../../research/foundations-rebuild/small-wise-literal-anchor-tests-on-original-score-windows.md) and [the stationary four-cut obstruction](../../research/foundations-rebuild/four-original-cuts-with-only-proper-subfamily-anchors.md).

Run from this directory with Python 3; no dependencies beyond the standard library:

```sh
python3 verify.py
python3 verify-opposite.py
```

[Expected output](output.txt) is the verbatim stdout of each script following its command. The first script checks rational bounds, named-sign sorting, fixed count caps and integer whole-marker expansions. The second checks the separate stationary-terminal construction, all proper subfamilies, and the exact missing multiple 9 on the selected primitive line. Neither script substitutes a finite Gaussian model for the analytic support proof.
