# CP-044 — Full-support intrinsic regulator and common local boundary comparison

**Scope:** F0.5c-C/D/A, issue #10; continuation of CP-041–043. **Status:** new scoped proofs/deductions and exact finite tests; independent expert review pending. No AP4, GP or major conjecture proved.

## Results and dependencies

- [CB9–12](../research/grh-comparison/05-full-support-real-metric.md): select two independent real regulator directions per even weight when three channels are active, one when only two are active. The real metric is positive definite on this space. Both the unmodified and reduced-support modified lattices are measured in that same intrinsic metric. The relative degree is exactly $w\log R_*$, and the modified absolute log covolume per weight is $\log R_*-h_\infty+O(K_*\log(2+K_*+h)+\log(2+h))$, with explicit CRT integral columns and sublinear error at the AP20 cutoff. The normalized tower restriction costs at most $\log d$ per rank. On balanced prime triples, all vectors shorter than $\exp(\delta h)$ for fixed $0<\delta<1$ span at most half the rank. This is a genuine obstruction in the polarized metric; the missing term is $h-h_\infty=\log\min(a,b)$.
- [GT7–10](../research/grh-comparison/06-local-derived-comparison.md): cancel the quadratic splitting twist integrally on even symmetric powers over the original local field, removing the factor 2 in the even-weight residue denominator. AP25b's Breuil endpoint range improves to $p>k+2$ on its strict-exactness input. The actual continuous inertia calculation at $\ell\ne p$ gives normalized full-rank selected boundary columns of determinant $D_k2^kk!$, and rational normalized Frobenius/monodromy matrices agree with the $p$-adic calculation. Potentially-good dyadic inertia torsion away from coefficient prime 2 is killed by 48. Ordinary Galois monodromy morphisms across all these even weights to any negative integral Tate twist vanish. The isolated noncollapsed central commutator complex is rationally contractible with integral denominator $n$; this refines, rather than replaces, A13's periodic central calculation.
- Pinned branch inputs: [CP-C06](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2c35e4858de0db4fa2349d3f22441c8ae95fef54/checkpoints/F0-5c-C06-real-metric-filtered-comparison.md) (AP24–26), [A13](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4b1fcab8b7de40578627ff8c08faa16463260fd2/checkpoints/F0-5c-A13-chart-curvature-cohomology.md) (A64–68), CP-B12 at `3c21ca74de239ac28a04db8a4fe868e2d6fb7e3c` (constant-exponent scalarization obstruction and neutral example). A13 establishes chart covariance, bounded cyclic reduction and a carrying connecting map, but a first-graded wild mismatch and mixed-curvature cancellation remain. B12 does not give a positive capacity gain. No branches merged and no independent proof review of these full branch commits is claimed.

The actual real formula was checked against Bannai–Kobayashi–Tsuji (Definition 2.8, A.27–29); the improved integral range uses AP25b with CGM Corollary 3.8/Theorem 3.10. The latter is a recent preprint input, not independently proved here. No non-CM use of the CM p-adic theorem. The canonical integral small-prime filtered comparison at coefficient prime 2 remains open, as does a single global geometric filtered complex.

## Reproduction

From the repository root:

```sh
python3 research/grh-comparison/check_common_comparison.py
python3 research/grh-comparison/check_reduced_residue_carrying.py
```

Actual execution of the first command: Python 3.13.5, SymPy 1.14.0, mpmath 1.3.0. Exact cases: characters 1681, CRT 3288, tame 126, cross_weight 84, central_homotopy 136, PD_range 353660; total 358975. Numerical Fourier cases 56 at 60 decimal digits (not certified). Git blob `82be631c1f6052dab8b4bb2068288ebd883b9cbe`, SHA-256 `e2528220ba093cb3b74e80589af286d39dfa17820abca9f4cc2be223747ab85f`. Inputs and finite ranges are in the script. The CP-043 script was independently rerun with the original counts reproduced and Git blob `469488196e3ddb7d5741ccb0529fdebac67a32b5`. These checks corroborate finite identities, not actual Galois representations, regulators or period rings. The analytic and algebraic proofs are given separately.

## Ordered continuation

1. C/D: seek an independently constructed finite-height contribution or a different surviving Hodge-biased subquotient that restores the missing height and bypasses the proved balanced-family obstruction. Keep the actual reduced radical and absolute metric on the same space; verify rank and column costs.
2. A/C: construct a new degree-one logarithmic modification resolving the wild first-graded mismatch and a relative filtered/derived operation retaining the nonzero Bloch boundary. Do not retry ordinary cross-weight Galois morphisms or use the isolated rationally contractible cone.
3. D/C: establish the common integral filtered comparison, especially at small coefficient primes and the wild dyadic place; distinguish rational Frobenius eigenbases from integral lattices and track denominator costs without conflating them with sums over residue primes.
4. Only after an independently controlled nonzero correspondence and full-height determinant/shortness estimates exist, test the AP4 inequality against the exceptional-family and balanced-family obstructions. GP and the unrestricted spectral estimate stay open.

