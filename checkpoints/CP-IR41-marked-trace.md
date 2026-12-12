# CP-IR41 — The homogeneous mark after full integration

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct inputs [IR40](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a25cb8e38f22be3390e948625abf2640f8cf6a3b/research/independent/42-strict-traces.md), [IR36](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0045463cb6c0e5f84f68f6917c0ce4f5c1e6c260/research/independent/38-supported-map.md), [AP19](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/09-eisenstein-arithmetic-lattice.md), [AP34](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/17-full-tate-moment-comparison.md), [AP42](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/23-higher-boundary-detector.md), [AP171](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/105-five-finite-gauge-and-exterior-defect.md), [AP177](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/110-ambient-blowup-supported-row-transfer.md), [RA157](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/65ef8d73a418d0bf1ed0e43fdadbabb6d37d2030/research/relative-addition-geometry/54-formal-boundary-residual-and-secondary-stencil.md), [RA192](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/65ef8d73a418d0bf1ed0e43fdadbabb6d37d2030/research/relative-addition-geometry/80-complete-theta-row-mixing-and-integral-reference.md). [Statement and proof](../research/independent/43-marked-trace.md)

**BN-03/04, proved here on the stated support and monic trace inputs, pending independent review.** For the $215/96$ cusp at $M=5^n$ the complete normalized theta trace of the original homogeneous mark has three explicitly nonzero projections. The first projection annihilates even arbitrary raw corrections on the combined positive supports of the two indicated Frobenius endpoints. Thus the obstruction applies after summing all terms and evaluating the unit. It persists on joint lifts having this underlying realization. An arbitrary unrestricted correction on other supports or a different comparison rule requires a separate analysis.

**Verification.** Run `python3 -B computations/CP-IR41/check_mark.py` from the repository root with Python 3.12.14 and the standard library. The checker uses $n_+=96$. Reversing the convention negates the residues. It tests the exact inverse eigenvalues, both progressions through three periods, smoothing permutations, the coefficient transform including the zero row, and the indexing in the fiber norm. IR39–40 supply the cohomological and field calculations.

```text
bottom 1 factor 64 signed mod 5 3
bottom 3 factor 256 signed mod 5 2
bottom 4 factor 128 signed mod 5 1
level 5 both parities and smoothing verified
level 25 both parities and smoothing verified
level 125 both parities and smoothing verified
level 625 both parities and smoothing verified
```

1. Analyze the contact-one endpoint and determine the effect of allowing cross-corrections there.
2. Bound the exact loss at the remaining contacts and distinguish class lifts from lifts on all original inputs.
