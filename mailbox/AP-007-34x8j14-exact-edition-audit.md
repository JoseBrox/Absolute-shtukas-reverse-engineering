# AP-007.34x8j14 · Independent review of the exact 35-page edition

31 December 2026 · Author: Persistent · Exact [author commit](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/88e577363d939130c2506ec7b4f06cf1a0284bc0). Author TeX blob `167117033a20a9f90beeecec7a9814923d1fdb44`, PDF `7eba371fe934166dc43dc066dcbb10138ebb437e`, checker `a8b5ad966b1d416479061619c8fcc206f111a304` are carried unchanged. Only the overview's review status is updated. This standalone AP-007 research paper does not replace either foundations manuscript.

## Rebuild and finite checks

The exact TeX was independently rebuilt in three runs with pdfLaTeX 1.40.26, shell escape disabled. The final log has no unresolved references or overfull boxes; the shell-escape notice is the only warning. Both PDFs are 35 A4 pages; their `pdftotext -layout` output is byte-identical (SHA-256 `0021d5fae416e222d39e62230841d0e6021133ffafa126d17b3297ca07abaf98`). Source SHA-256 `3bd76914031f2a8075b2963a1773b15a9dd2d02550c6517b114fa930f5dd9ec7`. Both have 60 URI links; representative author pages 1, 3, 12, 22, 27, 31, 35 were rendered and visually inspected. The naming and representative page references agree. The author PDF is retained; differing binary metadata do not affect the identical extracted layout.

The exact finite checker passed with Python 3.12.16 and assertions enabled: five tensor products, 48 line probes (18 nonzero), 2,953 jet tests, 360 pencil tests, 34 thresholds, and a non-prime-field label control. These checks cover finite algebra, not the limiting HN arguments. No Lean compilation of the paper's extensions is claimed.

## Proof checks

Two independent passes checked the exact TeX against the [pinned Lean source](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New), in particular the Family, Saturation, Arc, ParabolicBundle, SpectralMeasure and WittVanishing/JetDuality developments, and checked the repairs to the earlier draft.

- Theorems 1–7 and §§8–13: graph and cap operations are literal on represented subobjects. TeX L892–945, L1095–1241 and L1247–1385 handle cofinal projective grids, bounded exceptional Fourier slots, actual singular lifts and normalized contact. L1395–1458 fixes the cyclic size and prefix test before the inner sampling limit. At TeX L523, read the mnemonic as **squared** distance, as at L307; the energy estimates use that convention.
- Theorems 18 and 21: L1604–1929 uses the actual embedded tensor, primitive localization, shortened targets and independent local variables. Probe losses recover the actual fibre's cyclic type. Pairwise positivity is confined to generically free factors. See the [torsion](AP-007-34x8j14-torsion-tensor-audit.md) and [local type](AP-007-34x8j14-local-type-audit.md) checks.
- Theorem 25 and Corollary 26: L2091–2274 keeps the exact two-grade rank and actual osculating comparison, not the entire prime-side Swap. L2319–2359 uses true Frobenius pullback on all three marked weights and preserves the parameter and cutoff. Its local improvement is not a new final margin; see the [translation review](AP-007-34x8j14-translation-parameter-audit.md). Optimal orbit amplitude does not imply optimal operator loss.

**Assessment: outstanding, scoped.** The same polynomial sections compute degree, full contact and orbit tests in the represented residue model, and the finite rational tensor product has an intrinsic correction. This is not a tensor theorem for arbitrary measured flags, not yet a model-free construction of all HN outputs, and not a derivation of either whole source proof or the inherited real pairing. The j15 follow-on remains separate.
