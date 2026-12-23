# Exact controls for the original two-slot coarea tradeoff

These scripts accompany [Sharp coarea tradeoff on original two-slot sign steps](../../research/foundations-rebuild/sharp-coarea-tradeoff-on-original-two-slot-sign-steps.md). They use exact integer and rational linear algebra; no continuous Gaussian Hilbert realization is used.

Requires Python 3 and SymPy. From this directory run:

```sh
printf '%s\n' '$ python verify.py'
python verify.py
printf '%s\n' '$ python verify-opposite.py'
python verify-opposite.py
```

Compare with [output.txt](output.txt).

- `verify.py` checks the six primitive matched splits, the domain/dual projection balance, the ordinary distinction between the primitive symmetric triple and the index-two symmetric/alternating sum, 30 mixed metric determinant and singular controls, and six unequal prescribed-product quotient identities.
- `verify-opposite.py` independently checks the primitive splits, 48 exact matched squares, eight triple addition determinants, 12 weighted stationarity coefficients, and exact equivariance and hostile mixing tests.

The calculations distinguish geometric-mean quotient volume from bounds on individual singulars. They do not determine the metrics or least lifted cost for the continuously scored W windows.

The replay’s index-two output refers to the ordinary integral sum of the symmetric and alternating lattices, not to an index over the reals.
