# CP-IR40 — Classification of a second trace test at the matching prime

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct inputs [IR39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fc6a4e52827e2e1760f4345015d9abc93a084035/research/independent/41-prismatic-trace.md), [IR36 §§2–3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0045463cb6c0e5f84f68f6917c0ce4f5c1e6c260/research/independent/38-supported-map.md), [AP164–166](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/100-finite-power-row-gauge-transfer.md), [AP171](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/105-five-finite-gauge-and-exterior-defect.md) and [AP177](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/110-ambient-blowup-supported-row-transfer.md). [Proof and table](../research/independent/42-strict-traces.md)

**BN-03/04, proved here on the stated monic and scalar support inputs, pending independent review.** For $2\le i\le p$ and contact $v\ge i$, the raw sum vanishes after reduction and the extension (1). The prescribed strict sum survives exactly in the four cases of Theorem IR40.1. On the original weight-four five-adic coefficients, even retaining just the integrated value after evaluation on the unit gives a contradiction for the specified positive rows at both Frobenius endpoints. At depth five, three bottom factors already give the unramified obstruction for every unit. The fourth bottom factor also detects the actual unit. The argument includes $M=5,25$ and the same formula along the tower.

The ordinary trace remains unscaled. Extension of the testing field is a device for separating two images. A zero in this test does not imply equality of the original classes. The contact-one row and arbitrary signed mixtures require separate analysis, and the obstruction for this comparison does not imply any degree lower bound.

**Verification.** Run `python3 -B computations/CP-IR40/check_strict.py` from the repository root with Python 3.12.14 and the standard library. The checker verifies the first-coefficient calculation for primes through 31 and tests the weight-$p-1$ identity (8) on all units modulo $p^2$ for $p=5,7$ and four units each at $11,13$. It computes the original product and the $p$-th power of the truncated Artin–Hasse series independently. With $\lambda=\zeta-1$ and $\pi$ as in §4 the integral basis has weights $pa+b$ on $\lambda^a\pi^b$, $0\le a<p-1,\ 0\le b<p$. The test retains terms through weight $p^2$, so coefficient precision $p^2$ suffices as $2p(p-1)>p^2$. The terms beyond degree $p$ in the series contribute strictly above the cutoff after taking the $p$-th power. This tests the delicate remainder in the Kummer calculation. The prismatic and orientation inputs are symbolic.

```text
first-coefficient tests 2898
p 5 ring tests 20 nonzero remainder 16
p 7 ring tests 42 nonzero remainder 36
p 11 ring tests 4 nonzero remainder 2
p 13 ring tests 4 nonzero remainder 2
```

1. Compute the full signed trace including the smoothed theta product and the original marked residue coefficients.
2. Determine which maps could still survive after correction or scalar loss. Separate the value on a unit from the whole proper-source map.
