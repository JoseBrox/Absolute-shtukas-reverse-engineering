# CP-IR77 — One subpower error for the marked line over all number fields

**Historical source checkpoint.** The original experiment report is retained for provenance. For the revised conditional proof and scoped independent review see [CP-S05](CP-S05-IR77-79-reviewed-transfer.md) and the [public dossier](../research/all-degree-vojta/README.md). Original reported tests are not new independent verification.

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct inputs [IR47](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d9acfe0d67e2711ce7b89da2e9d44a4420f169bf/research/independent/49-logarithmic-lines.md), [IR48](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/aeaa8adaf8cea8226fbe034f2c54dbaf928321c6/research/independent/50-one-coordinate.md), [IR49](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/78ec84ab32feaefc8ad147d735c94edaebe7eb6b/research/independent/51-jacobian-minors.md), [IR52](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/438fe509fa66209c5f72adc9bbdc4a73ed1283e5/research/independent/54-field-interpolation.md), [IR53](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8eafcc4e3d5ad75ef9f1d581daef5d4396bb5ce4/research/independent/55-uniform-obstruction.md), [IR54](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6f2e1535782ffedb626be25ac1f018493b3d4adf/research/independent/56-polynomial-masks.md), [IR60](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d9cd78fcaefcd2ed0652d168cb38aa45c50b454f/research/independent/62-fourier-towers.md). [Proof](../research/independent/79-growing-degree.md) · [Checks](../computations/CP-IR77/check_profiles.py)

**BN-01, BN-02, BN-09. Conditional.** Theorem IR77.1 controls the normalized marked degree, with $R=1+\log(2d)$, $d=[F:\mathbf Q]$, $\delta_F=d^{-1}\log|\operatorname{disc}F|$ and fixed Witt length bound $s\ge2$, by

$$
 \widehat{\deg} C^-+\delta_F
  \le \epsilon h_A(P)
   +C'(R+\delta_F)\exp\left(\frac{CR}{(1+\log(2+R))^{1/(2s-2)}}\right).
$$

All fields and all points outside one proper closed locus use the same $s,C,C'$. After division by $1+\delta_F$ the error is smaller in order than every positive power of $d$. In IR54 each such exponent required a new choice of parameters. The bounds of IR61 and IR67 remain preferable for fields with suitable small generators.

**What changes.** Only total degree $w-1$ is needed in the initial and final lists on superdiagonal $w$. The cyclic assignment of variable occurrences allows enlargement one simple root at a time. Leaving the polynomial ring before the simulation steps bounds their word lengths independently of the variable count $u$. Applying [joint convexity](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L4094-L4125) to each *decoded* error with the output points coalesced at one endpoint keeps the large packet and list terms affine. Together these changes give $\log X=O_s((1+u)^{2s-2})$ for the comparison parameter $X$. Taking $u$ proportional to $(1+\log(2+R))^{1/(2s-2)}$ with a small constant gives the claim.

**Scope.** The hypotheses and references at [CP-IR53](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/checkpoints/CP-IR53-uniform-obstruction.md) and [CP-IR51](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/checkpoints/CP-IR51-december-audit.md) apply. The proof uses the December Vojta geometric sections, abc packets and adelic comparison, without using either final Diophantine inequality as a hypothesis. The exceptional set is chosen before the field by the fixed geometric construction. The certificate prime limit occurs separately for each arithmetic instance. No effective constants, sharp discriminant term or independent verification of the December proofs are claimed. This is a proposed proof for review. The only change to IR76 is repair of display delimiters.

**Checks.** With Python 3.12.14 run `python3 -B computations/CP-IR77/check_profiles.py` at the repository root.

```text
73349 cyclic factorizations, 205659 offset bounds
108 stacked rank patterns over F_17, 99 nontrivial bounds
100 certified distance and midpoint comparisons
```

The script enumerates small degree profiles and offset positions, checks the two bounds for stacked ranks in finite examples and encloses all radical distances by rational intervals. These finite tests do not prove the asymptotic estimates.

**Exact remaining issue.**

1. For $u$ of order $\log(2d)$, give the obstruction of IR53 uniformly when $H/((R+\delta_F)R^a)$ tends to infinity for some fixed $a$. The loss in (Q4) contains $\exp(C_5X)$ and is then too large. A uniform way to introduce many independent arithmetic directions before reproducing the two exterior lists would suffice.
2. With the arithmetic estimate in hand, use IR54 §10 with that cost. The quantitative control of the excluded locus and constants and an independent arithmetic proof of the degree bound are separate issues.
