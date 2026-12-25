# Exact controls for real costs on original switch strips

Run the two independently written Python 3 scripts using only the standard library:

```sh
python3 verify.py
python3 verify-opposite.py
```

- `verify.py` checks the exact original right-score and switch-level inequalities, 864 monotone switch controls, 15,000 integer and raw-depth swap controls, and 849 exact nonorthogonal native Gram, rank-volume and two-route least controls.
- `verify-opposite.py` independently checks 32 actual margin/nuisance tests, 6,840 finite original left-list threshold controls, and 600 Hilbert least-splitting and fixed-target volume controls.

The exact replay transcript is in [output.txt](output.txt). The finite controls check the literal source algebra and cost formulas; they do not supply a numerical physical metric for the continuous W paths.
