# CP-IR33 — Many primitive weights for almost every prime

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct inputs [CB62](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/18c89df315c243e3d3ef35913f6ee34054b164b7/research/grh-comparison/37-cyclotomic-uniformizer-irregularity.md), [IR28](CP-IR28-fixed-window.md), [IR29](CP-IR29-overlapping-poles.md), and the determinant and interval-sum methods of [Matsusaka](https://arxiv.org/abs/2611.36287v1) and [Bachmann](https://arxiv.org/html/2612.09531v1). [Proof](../research/independent/35-many-primitive-weights.md)

**BN-06, proved here subject to independent review.** For every growing $K\le X-2$ the number of even positions $4\le k\le K$ with $B_{p-1-k}\ne0\bmod p$ exceeds any $o(\min(\sqrt{K/\log K},(X/\log X)^{1/3}))$ for almost all primes in $[X,2X]$. The exceptional logarithmic mass is bounded explicitly in (1). When $K\asymp X^\gamma$, $0<\gamma<1$, the exceptional set for the threshold $X^{\min(\gamma/2,1/3)-\epsilon}$ has power-saving size. The Bernoulli assertions are unconditional. On CB62 they give primitive positions for the unsmoothed specialization.

The disjoint row and column centers and the repeated column blocks control the cost of each nonzero Bernoulli number. Rational Hermite interpolation and a difference equation prove full column rank independently of all congruences. Removing singular nodes as rank-one matrices after scaling by short interval least common multiples handles collisions and higher prime powers.

**Verification.** Run `python3 -B computations/CP-IR33/check_disjoint.py` with Python 3.12.14 and the standard library from the repository root. The checker verifies the difference equation at $-9\le a\le9$ for odd $3\le d\le15$ and the positive-center Taylor coefficients through order six. It tests full rank modulo $1000003$ for $(L,s,m',h)=(1,5,1,2),(2,6,2,2),(3,6,2,3),(4,8,2,4),(5,8,3,3),(6,9,2,4)$ with the least $n$ satisfying (8). It checks all shifted entries at $(m,m',s,h)=(5,2,7,3)$ for $100<p\le199$, $d=5,7,9$, and all least common multiple intervals ending at or below 144. The denominator tests use $(m,m',s,h,Y)=(5,2,5,3,5),(9,1,4,2,9),(8,3,4,2,7)$ with odd $Y\le d\le2Y$ and $p\le4Ym$. These finite tests do not establish the asymptotic estimate.

```text
Difference and rank tests {'germ_checks': 574, 'column_ranks': [2, 8, 18, 32, 45, 48]}
Shifted entries and moments (7938, 189)
LCM intervals 10440
Denominator checks {'entries': 50910, 'nodes': 6962, 'prime_power': 1331, 'overlaps': 2088, 'opposite_pole_closer': 225, 'column_nodes': 252, 'determinant_valuations': 139}
```

1. Track the same determinant through higher depths using integral measures.
2. Bound simultaneous *large* orders at a positive fraction of the weights, including on exceptional prime supports as required in [IR26](CP-IR26-prime-order-statistic.md).
