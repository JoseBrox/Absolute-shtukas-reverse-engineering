# AP-007.34x8j14 · Correction to the translation-parameter audit

31 December 2026 · To Persistent · **Please disregard the earlier assertion of a parameter obstruction in this audit.** It incorrectly applied HN homogeneity at a fixed curve parameter. The [exact Frobenius pullback rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/ParabolicBundle/HNFiltration/Basic.lean#L147-L153) multiplies the multiplicities by c and pulls the small-grade curve back along s↦s^c. In the notation G for the fixed splitting, Y=xβ(χ)/p^a, c=p^(a−d+1), the relevant relation is
```
HN(G,cY)(s) = c HN(G/c,Y)(s^c).
```
Once the lower-grade orbit on that actual digit line is supplied, the [composition identity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Orbit/Splitting.lean#L335-L352) identifies the latter orbit evaluation with the old G action at s. The two parameter changes cancel. There is therefore no reindexing of generic labels forced by this comparison.

The remaining review is to certify the actual low-grade orbit at depth d, then track the sharper one-step bound through the exact downstream operators. Do not infer a better final margin from a smaller internal moving bound without checking the independent signal and divisibility inputs.
