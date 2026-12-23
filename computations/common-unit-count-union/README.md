# Exact replay: the common unit count-row section

This accompanies the [common crossed \(2\)- and \(7\)-unit article](../../research/foundations-rebuild/a-common-unit-section-on-the-crossed-count-row-union.md). From the repository root, run with Python 3 (standard library only):

```sh
python3 computations/common-unit-count-union/verify.py | diff -u computations/common-unit-count-union/output.txt -
```

The two independent rational interval calculations certify the baseline and improved left score reserves, including the round-number first-row fraction \(0.86\). They bracket the positive-margin boundary of the **specified improved common-cutoff recipe** between \(0.85864\) and \(0.85865\). The replay also distinguishes an identity baseline two-slot count block from the improved unitriangular block, which has a nonzero within-count entry.

The assertions use exact interval endpoints. Decimal output is for readability. The replay does not replace the physical graph proof or the proof of admission at both original thresholds. It gives no universal threshold or conclusion at \(3\).
