# CP-SC03 — Effective approximation on the released statements

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct inputs from [Alpöge’s statement bundle](https://alpo.ge/statements_only.tar.gz), SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`. [Proof and constants](../research/independent/second-construction/approximation.md)

The named files and SHA-256 digests in that release are as follows.

| File | Definitions used, by line | SHA-256 |
| --- | --- | --- |
| `EffectiveSubspace.lean` | 20–40, 50–51, 61–73 | `6d271723b79148490511871b0ed17a80e140cb0d3eb852500be2bca2546fc6a7` |
| `EffectiveRidout.lean` | 16, 28–36, 44–51 | `ce500f6345c95ab8eecc511ab8f7e1187b9ef841be0f943d21fb9b71f4e27a2d` |
| `EffectiveRoth.lean` | 12–25 | `c7f5da17aac794d893f722db38bf2534de79d57581eecdd2e53d6f3cf576f548` |

**D2, subject to independent review.** SC6.1 is a conditional deduction from the specified effective Subspace statement to the specified Ridout statement, using conjugate frames at all archimedean places and the exact exceptional-height conclusion. Its sufficient threshold (1) is smaller than the printed Ridout threshold. SC6 §2 and SC6.2 are unconditional, giving a conversion between an explicit height cutoff and an explicit last-excursion time, and verifying the stated Roth inequality in degree two by Liouville's bound.

**Verification.** The sources were read as mathematical specifications. No Lean compilation or kernel proof is claimed. The released proofs are placeholders. The constants are compared symbolically in the proof, with coprimality used only where required. No qualitative finiteness statement has been substituted for the effective height cutoff.

1. Prove a last-excursion bound at the separate Roth threshold in degree at least three. The normal-closure cost in SC6.1 precludes that numerical conclusion here.
2. Produce the bounded-height exceptional relation with the stated effective Subspace threshold independently.
