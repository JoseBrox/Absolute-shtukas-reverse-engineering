# Original real curvature and the fixed-anchor budget

Run the exact rational check with Python 3 and its standard library:

```sh
python3 verify.py
```

Compare with `output.txt`. The verifier uses Machin's identity, alternating rational bounds, elementary rational quantile bisection, and exact square-root enclosures. It certifies the original W endpoint coefficients, the optimizing ratio and the sufficient budget on that ratio and on \(481/200\). The computed allowance is for the residual in the actual-anchor criterion, not its value. The final line controls only the absolute error of the weighted one-query upper-surrogate midpoint point estimator at the stated readout settings; it is not the full two-sided interval width. No signed spectral or generic curvature value is evaluated.

The [article](../../research/foundations-rebuild/original-real-curvature-and-the-fixed-anchor-budget.md) proves the real geometric shadow, the sufficient regularity and actual-anchor criterion, and the original right-only transfer on \([1,3]\). The [companion](../../research/foundations-rebuild/original-triangular-grid-power-for-the-moving-projection.md) identifies the same ordinary projected rank on finite grids in the fixed original normalized-copy table. It supplies no raw-word reconstruction or numerical rank.
