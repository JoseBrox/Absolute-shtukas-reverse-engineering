# Exact controls for W’s native two-coordinate filtered section

These scripts accompany [Simultaneous two-coordinate filtered section on W](../../research/foundations-rebuild/simultaneous-two-coordinate-filtered-section-on-w.md). They use exact integer and rational arithmetic.

Requires Python 3. From this directory run:

```sh
printf '%s\n' '$ python verify.py'
python verify.py
printf '%s\n' '$ python verify-opposite.py'
python verify-opposite.py
```

Compare with [output.txt](output.txt).

- `verify.py` checks 33,600 ordinary tensor coefficient/grade controls, 360 exact unit canonical inverse lists, the plus-low failure of a one-word canonical lift, and rational margins for the common section and the all-low obstruction.
- `verify-opposite.py` independently checks 3,905 low-to-high expansion supports, the original frequency exclusion and curvature margin, and six rational controls for the exact two-word original-score box.

The finite checks do not replace the ordinary same-frame proof, model the original Gaussian rank law, or select a numerical physical metric.
