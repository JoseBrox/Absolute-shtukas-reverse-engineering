# Exact controls for the local spill and common output of W

These scripts accompany [Spill-corrected original three-row overlap](../../research/foundations-rebuild/spill-corrected-original-three-row-overlap.md) and [Full-right common output and source curvature](../../research/foundations-rebuild/full-right-common-output-and-source-curvature.md). They use exact integer and rational arithmetic.

Requires Python 3 and SymPy (for the global inverse control). From this directory run:

```sh
printf '%s\n' '$ python verify-local.py'
python verify-local.py
printf '%s\n' '$ python verify-global.py'
python verify-global.py
```

Compare with [output.txt](output.txt).

- `verify-local.py` checks the balanced-subfamily bracket and active/filler margins, the original early and middle determinants, 99 exact original-zero sign controls, and 16,128 ordinary prime/depth congruence controls. Its transverse scalar coefficient is a control; it does not determine the projection of the actual Gaussian spill onto D.
- `verify-global.py` checks 672 exact inverse/conductor columns in finite ordinary graph controls with the original right coefficients, the tag-neutral left full-column insertions, and the curvature and conditional Gaussian proxy constants.

These controls do not replace the original Gaussian rank law or provide a physical metric. The global conductor result is a generic filling statement; the conductor itself gives no positive lower length at 3 for depth at most N.
