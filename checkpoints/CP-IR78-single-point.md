# CP-IR78 — One-point correction on the embedded cone

**Historical source checkpoint.** The original experiment report is retained for provenance. For the revised conditional proof and scoped independent review see [CP-S05](CP-S05-IR77-79-reviewed-transfer.md) and the [public dossier](../research/all-degree-vojta/README.md). Original reported tests are not new independent verification.

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct inputs [IR47](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d9acfe0d67e2711ce7b89da2e9d44a4420f169bf/research/independent/49-logarithmic-lines.md), [IR52](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/438fe509fa66209c5f72adc9bbdc4a73ed1283e5/research/independent/54-field-interpolation.md), [IR53](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8eafcc4e3d5ad75ef9f1d581daef5d4396bb5ce4/research/independent/55-uniform-obstruction.md), and §§6–7 and Appendix B of [the December Vojta manuscript](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L3383-L3549). Context [IR77](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/270534f7fbd422b7e55f006fb1e8a28285e9fc56/research/independent/79-growing-degree.md). [Proof](../research/independent/80-single-point.md) · [Checks](../computations/CP-IR78/check_correction.py)

**BN-01, BN-02, BN-09.** Theorem IR78.1 is a finite construction subject to the undifferentiated cone data (1), the derivative-ideal lemma, separation (2), and the scale inequalities (3). It supplies the probe and certificate side of the varying-field obstruction at a single point even if all the derivatives used at that point vanish. The chart may vary. There is no final exceptional-set algorithm in this checkpoint.

**New steps.** The last $d$ products of successive minima suffice for a basis over the number field. This brings elementary transference within a loss logarithmic in $d$, even for nontrivial absolute different. A small integral linear combination of each block allows one to clear the chart denominators in a differentiated parameter identity while leaving a small factor on its left. The extra product in (13) pays for every choice of omitted pair, and the two copies of each pair permit separate minimization at finite and infinite places.

**Verification.** Run `python3 -B computations/CP-IR78/check_correction.py` from the repository root.

```text
Witt W2 character with two denominators: 56 jets, 56 nonzero, 56 fail if denominator powers omitted
Vanishing base equation and two independent correction rows: 324
Every omitted pair and nonprimitive content: 9
Denominator, degree and two Taylor cutoffs: 1080000
```

The first test uses length-two Witt operations in truncated polynomial rings at three primes with a nontrivial increment and two changes of scale. The controls remove the compensating denominators, test base equations that vanish identically at the chosen target, vary common ideal content, and enumerate finite instances of the order and degree inequalities. They do not prove the uniform theorem.

**Remaining task.** To use this for proof search, the field cost must pay for $1/\sigma$, while the chart coefficient heights must be small even on the simulation scale in (4). These conditions have different scales. Merely substituting moving coefficients of height $o(H)$ into IR77 does not guarantee (4) is adequate. One must also justify the geometric and comparison inputs in a recursive theory with controlled parameters. No change to the status of the absolute polylogarithmic field cost.
