# Exact checks for least lift costs on original terminal targets

Run with Python 3 and only the standard library:

```sh
python3 verify.py
python3 verify-opposite.py
```

- `verify.py` certifies the rational quantile and tight-filler/rank margins, checks the exact marked finite conductor and 2,950 prime/depth target cases, and checks 127 common-form polarization cases plus four original-tag collapse norms.
- `verify-opposite.py` independently rebuilds all 24 original columns, checks the full coefficient Gram inverse and two rational costs for the high-filler target, certifies its score margins, and runs 288 exact coefficient and determinant-bound controls.

The marked finite checks do not claim a finite realization of the entire Gaussian rank object. The article proves the actual source-cut argument separately and states its physical metric hypotheses.
