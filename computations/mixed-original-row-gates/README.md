# Exact replay: mixed original row gates

This accompanies the [mixed original row article](../../research/foundations-rebuild/mixed-original-coefficient-rows-at-the-full-supporting-thresholds.md). Run from the repository root with Python 3 (standard library only):

```sh
python3 computations/mixed-original-row-gates/verify.py | diff -u computations/mixed-original-row-gates/output.txt -
```

The two rational calculations bracket Gaussian quantiles and absolute means by Machin's formula and alternating series. The first certifies the four-corner bands at row fractions \(1/5\), \(3/8\), \(7/10\) and \(13/20\), respectively for generic collapse, generic survival, the sufficient \(2\)-unit section and the sufficient \(7\)-unit section. The second independently checks the two crossed endpoints and the same sufficient \(7\)-unit gate \(13/20\). Decimal values in the output are for readability; the acceptance assertions use exact rational interval endpoints.

The replay does not compute the exact generic gate, solve the three-frame second-row join, simulate Gaussian admission, or verify the actual \(3\)-adic depth profile. Those distinctions are part of the proof.
