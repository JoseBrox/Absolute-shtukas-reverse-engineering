# CP-IR34 — One determinant across all cyclotomic depths

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct inputs [IR33](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b9e999aecd331e703e1415ff99f7bfa21855ae5c/research/independent/35-many-primitive-weights.md), [CB62](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/18c89df315c243e3d3ef35913f6ee34054b164b7/research/grh-comparison/37-cyclotomic-uniformizer-irregularity.md), [IR26](CP-IR26-prime-order-statistic.md). [Proof](../research/independent/36-simultaneous-depth.md)

**BN-06, proved here on the integral Coleman inputs, subject to independent review.** Inequality (16) lower-bounds the valuation of the same nonzero rational minor at all primes above $P_0$ by a sum over all depths. Each layer sees the number of actual unsmoothed orders **strictly below** that layer. Equations (17)–(18) control a truncated logarithmic sum and a reciprocal prime sum when the $(1+\lfloor L/8\rfloor)$th *smallest* order is deep. No auxiliary-prime existence is used.

The interval jumps define bounded measures. Their inverse moments give the Coleman specializations up to explicit, possibly nonunit factors. Removing individual polar terms on their own residue classes and retaining the ordinary regular parts gives a matrix factorization modulo $p^r$. The sum of the common short Taylor expansions on all the pole classes costs at most $\lfloor r/2\rfloor$ column blocks, regardless of the number of poles.

**Verification.** Run `python3 -B computations/CP-IR34/check_high_depth.py` from the repository root with Python 3.12.14, the standard library and IR33's checker. For $(p,r,d,m)$ the inputs are $(13,4,3,2),(17,3,3,2),(23,3,5,2),(23,3,3,3),(29,3,7,2),(31,3,5,3),(37,3,3,4),(37,3,5,3),(43,2,7,3),(47,2,5,4)$. Here $(s,h,m')=(7,3,1)$. The script checks masses and shifts at level $p^r$, positive exponents $1$ to $7$, unit inverse moments at $i=3,5,7$ by binomial interpolation of positive moments, and every entry of the decomposition. The two irregular instances both use $p=37,i=5$. The finite tests do not supply a uniform upper-order bound.

```text
{'translations': 52338, 'positive_moments': 70, 'inverse_moments': 30, 'irregular': 2, 'shifted_terms': 196, 'factorizations': 378}
```

1. Detect deep weights even in the presence of many primitive weights at the same prime.
2. Sum the upper order statistic in IR26, including the contribution from sparse sets of very large primes.
