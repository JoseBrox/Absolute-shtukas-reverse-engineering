# Original tilt by aggregate integer phases

This computation checks the explicit **one-slot** sufficient-test obstruction for AP27AO, not the proof of the aggregate phase theorem. It uses only Python 3's standard library and exact rational arithmetic.

From this directory, run:

```sh
python3 verify.py
```

Compare with `output.txt`. The assertions enclose the Gaussian quantiles and densities by alternating rational series, using \(333/106<\pi<355/113\); bound the AP27W central mass change by \(3\cdot10^{-5}\); and verify that the AP27AK sufficient coefficient on its proved ratio range \([1,2]\) is greater than \(0.908\) even if the mixed projection term is zero, while the actual AP27AB witness coefficient is less than \(0.906\).

These are checks of that **sufficient bound**, not a lower bound for the actual original fractional coefficient, a computation of the canonical mixed projection, a failure of square-root intrinsic comparison, or a numerical comparison of the two fixed actual anchors.

The [article](../../research/foundations-rebuild/original-fractional-tilt-from-aggregate-integer-phases.md) proves the one-common-phase inequality, the \(1/(2k)\) aggregate comparison, the same-source refit estimate, and the alternative direct ordinary lower-cap argument.
