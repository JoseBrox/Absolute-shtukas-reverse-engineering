# Exact controls for fixed inherited swept transport

These scripts accompany [Fixed inherited transport on original swept bands](../../research/foundations-rebuild/fixed-inherited-transport-on-original-swept-bands.md) and [Terminal sweep metric sensitivity on the same target](../../research/foundations-rebuild/terminal-sweep-metric-sensitivity-on-the-same-target.md). They use exact integer and rational arithmetic.

Requires Python 3 and SymPy. From this directory run:

```sh
printf '%s\n' '$ python verify.py'
python verify.py
printf '%s\n' '$ python verify-opposite.py'
python verify-opposite.py
printf '%s\n' '$ python verify-opposite-spectral.py'
python verify-opposite-spectral.py
```

Compare with [output.txt](output.txt).

- `verify.py` checks 16 marked ordinary transport matrices, 32 weighted relative-Gram controls, and the rank and conditioning constants.
- `verify-opposite.py` checks the original terminal inverse, the common 3-conductor target, fixed-determinant norm ratios, sharp one-sided ratios, and true filler score slack.
- `verify-opposite-spectral.py` independently checks five fixed-covolume metrics preserving the genuine terminal-frame orthogonal split.

The controls do not furnish W with a physical metric. The opposite metrics vary across examples; each example uses one fixed inherited form for both actual lifts. The norm calculation is relative to the indicated lifts, not the least cost over all original actual words.
