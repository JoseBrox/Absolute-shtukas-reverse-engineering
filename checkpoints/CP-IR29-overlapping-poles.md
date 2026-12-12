# CP-IR29 — The three weights 4, 6, 8

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct inputs [IR28, commit 7560324](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7560324d03b01a36bf04922ebcd3fe8184901851/research/independent/30-fixed-window.md), its exact computation module and [CB62.3](../research/grh-comparison/37-cyclotomic-uniformizer-irregularity.md) for the application. [Proof](../research/independent/31-overlapping-poles.md)

**BN-06, proved here subject to independent review.** For a set of primes of lower natural prime density at least $2357/2683240$, at least one of $B_{p-5},B_{p-7},B_{p-9}$ is nonzero modulo $p$. Hence one of $Z_{\mathcal A}(5),Z_{\mathcal A}(7),Z_{\mathcal A}(9)$ is nonzero. On the actual unsmoothed Coleman specialization of CB62 the weights are $4,6,8$. There is no prescribed nonvanishing weight.

For an isolated pole inside the interval, the regular part of its singular evaluation cancels the constant Laurent coefficient from summation through the pole. This gives a rank saving on the full isolated block. At primes between $m$ and $2m$ all remaining columns on those rows factor through the same set of evaluation vectors. Varying the pole multiplicities then leaves an excess of $2357/21600$ in the prime number theorem comparison.

**Checks.** Run `python3 -B computations/CP-IR29/check_overlap.py` from the repository root, Python 3.12.14, standard library only. The test uses $m=3,6,8,11,12$, the full five-layer profile before the last deletions and primes $\max(11,m)<p\le6m+11$. It restores the actual moment terms on the isolated rows and columns. It separately checks the mixed columns, the rank and the rational constants.

```text
excess 2357/21600 density 2357/2683240
{'prime_matrix_pairs': 61, 'isolated_entries': 89392, 'mixed_entries': 2833, 'poles_in_support': 110}
```

1. Isolate a prescribed weight, especially weight four, or force more primitive weights at one prime.
2. Control high intrinsic orders on growing windows and sparse prime sets as required in [IR26](CP-IR26-prime-order-statistic.md). The positive-density result is insufficient for this.
