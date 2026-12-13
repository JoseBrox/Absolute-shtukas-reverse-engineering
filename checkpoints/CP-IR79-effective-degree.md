# CP-IR79 — Proposed effective subpower estimate over all number fields

**Historical source checkpoint.** The original experiment report is retained for provenance. For the revised conditional proof and scoped independent review see [CP-S05](CP-S05-IR77-79-reviewed-transfer.md) and the [public dossier](../research/all-degree-vojta/README.md). Original reported tests are not new independent verification.

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Inputs [IR47](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d9acfe0d67e2711ce7b89da2e9d44a4420f169bf/research/independent/49-logarithmic-lines.md), [IR48](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/aeaa8adaf8cea8226fbe034f2c54dbaf928321c6/research/independent/50-one-coordinate.md), [IR49](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/78ec84ab32feaefc8ad147d735c94edaebe7eb6b/research/independent/51-jacobian-minors.md), [IR53](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8eafcc4e3d5ad75ef9f1d581daef5d4396bb5ce4/research/independent/55-uniform-obstruction.md), [IR54](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6f2e1535782ffedb626be25ac1f018493b3d4adf/research/independent/56-polynomial-masks.md), [IR60](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d9cd78fcaefcd2ed0652d168cb38aa45c50b454f/research/independent/62-fourier-towers.md), [IR77](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/270534f7fbd422b7e55f006fb1e8a28285e9fc56/research/independent/79-growing-degree.md), [IR78](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5dc7ad00d2122a9989ff25a9ff1aa8873395c042/research/independent/80-single-point.md). The December sources are pinned at `0a7d702ba75db81ba09de7600adeefcd637588c1` in [CP-IR51](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/checkpoints/CP-IR51-december-audit.md).

**BN-01, BN-02, BN-09. Conditional proof submitted for review.** The [main proof](../research/independent/81-effective-degree.md) gives a proof-search algorithm for one exceptional cut and integers $b,C$ applying to all finite point fields, including nonminimal ones. In dimension $n>0$, with $R=1+\log(2[F:\mathbf Q])$, $L_0=R$, $L_{j+1}=1+\log(2+L_j)$, the proposed bound is

$$
 \widehat{\deg} C^-+\delta_F\le
   \epsilon h_A(x)+ C(R+\delta_F)\exp(R/L_{2n-1}^{1/b}).
$$

The loss relative to IR77 in higher dimensions pays for separating the coefficient and transference scales. No time bound, coefficient one on $\delta_F$, polylogarithmic field error or independent proof of the December inputs is claimed.

**Read and audit in this order.**

1. [IR78 §§2–5](../research/independent/80-single-point.md). Check (10) after clearing the two chart denominators, the coefficient extraction giving (8), and the simultaneous correction (13). In particular the two small combining scalars are needed when the short-row saving is tiny.
2. [IR79a](../research/independent/81a-transfer-models.md). Audit the numerical matrix exclusion and the geometric sentence, especially that the chosen integer bounds can be standard in every model. The prime-independent test (A2) replaces an uncontrolled threshold on the Witt length. The code enumeration is a mathematical algorithm, with no claim of implementation.
3. [IR79b](../research/independent/81b-simulation-scales.md). Verify all costs when $\rho,\zeta$ decrease. The two scales in (B1) separately control the field presentation and every coefficient of the helper chart. Check the last-prime quantifiers with all dimensions fixed internally.
4. [IR79 §§3–5](../research/independent/81-effective-degree.md#3-finding-two-successive-coefficient-fields). The height thresholds yield an equal adjacent transcendence degree. The degree-eight lift preserves genericity over the larger coefficient field after a small transcendental perturbation. Retain the full local minimum at bad primes. Use absolute differentials for the directions lost by the dimension drop.

**Reproduction.** Run the following commands from the repository root.

```text
python3 -B computations/CP-IR77/check_profiles.py
python3 -B computations/CP-IR78/check_correction.py
python3 -B computations/CP-IR79/check_scales.py
```

All three passed on the experimental checkout. The [last check](../computations/CP-IR79/check_scales.py) reported

```text
Dimension chains with an equal adjacent pair: 59279
Exact simplex mesh and excess-volume checks: 36
Prime-independent moment margins for ranks 1 through 8
Aperture and outside alphabet exponent checks: 80
```

These are exact finite checks of selected identities and inequalities only. The proof has not been independently audited or formalized.

**Where to resume.** First audit the proof above. For the announced polylogarithmic goal the current parameter family has a structural obstruction. Even at bounded root discriminant the factor $d^{1/u}$ in IR77 (Q4) forces $u\gg\log d/\log\log d$ if that sufficient cost is to stay polylogarithmic. Then $B\asymp(1+u)^{2s-2}$ and $X=nB$ with $n\ge\exp(cB)$ make the same cost much larger than any polylogarithm. This is a limit of the sufficient estimate, not a lower bound for the mathematical problem. A new way of passing to the full integer ring with small exterior alphabets, or of testing the transport without paying for these alphabets, would address it directly. No official proof gate is changed.
