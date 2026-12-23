# Exact controls for the original W projected folded transition

These scripts accompany [Common first-row section and mixed folded transition](../../research/foundations-rebuild/common-first-row-section-and-mixed-folded-transition.md). They use exact rational arithmetic for original coefficient labels, normal-quantile brackets and fixed-pattern controls.

Requires Python 3. From this directory run:

```sh
printf '%s\n' '$ python verify.py'
python verify.py
printf '%s\n' '$ python verify-opposite.py'
python verify-opposite.py
```

Compare with [output.txt](output.txt).

- `verify.py` checks the literal unit and killed names, the full-profile frequency obstruction, 1,200 balanced rounding cases, the Gaussian margins and omitted band, and 13,455 rational same-word adequacy controls.
- `verify-opposite.py` checks the six full-cube quantile brackets, the all-second-row gap and mixed gate, the fixed common left selector margin, 3,208 exact right-envelope/unit checks, and 6,416 left-selector domination checks.

These are finite controls of the ordinary and numerical proof ingredients. They do not sample the actual Gaussian windows or estimate a physical Gram.

In the opposing replay, the stated slack is a mean bound over every reading. The 6,416 separate fixtures check pointwise domination over the original tags.
