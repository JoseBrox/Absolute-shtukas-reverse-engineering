# Exact controls for full original switch repair and integral volumes

Run the two independently written Python 3 scripts using only the standard library:

```sh
python3 verify.py
python3 verify-opposite.py
```

- `verify.py` checks the signed true-cut and overlapping-strip inequalities, 30,240 first-deletion mesh controls, 2,772 primitive whole-marker repair and paid/fresh depth controls, the exact boxed real energy constant, and 3,969 mixed-basis shell and coarea controls.
- `verify-opposite.py` independently checks the exact parity block primal/dual/determinants and 6,945 mixed integral sections, then the full marker, first 3-depth and Frobenius constant with 150 oriented primitive-basis controls.

[output.txt](output.txt) is the exact combined transcript. These are finite proof controls, not a simultaneous scalar realization of the continuous W cuts or a numerical Hilbert norm on congruence classes.
