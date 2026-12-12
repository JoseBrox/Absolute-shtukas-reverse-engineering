# CP-IR28 — A positive proportion of primes with a primitive specialization

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). [Proof](../research/independent/30-fixed-window.md) · [CB62](../research/grh-comparison/37-cyclotomic-uniformizer-irregularity.md) · [IR26](CP-IR26-prime-order-statistic.md)

**BN-06, proved here subject to independent review.** A set of primes of lower natural prime density at least $29/4900$ has at least one of $B_{p-5},B_{p-7},B_{p-9},B_{p-11},B_{p-13}$ nonzero modulo $p$. As the fixed window grows the limiting lower density is at least $1-3/\sqrt{20}$. The Bernoulli result is unconditional. CB62 translates it to primitivity of the unsmoothed local cyclotomic class at one of the corresponding weights starting at four.

The rational determinant follows [Bachmann, §§2–4](https://arxiv.org/html/2612.09531v1) and [Matsusaka](https://arxiv.org/html/2611.36287v1). Three intervals eliminate the unwanted weight two. A variable final pole order gives a determinant nonzero at any defining bad prime. Removing rank-one evaluations at isolated singular poles retains both denominator and rank savings. No infinite simultaneous-irregular family is assumed.

**Verification.** From the repository root, `python3 -B computations/CP-IR28/check_window.py` with Python 3.12.14, standard library only. At primes $18<p\le147$ the checker uses all odd moments $3$ to $13$ and all $21^2$ entries at $(m,s)=(3,7)$ with the actual moment term restored. It checks full evaluation determinants and tests the denominator removal at $(2,7),(3,6),(4,5),(5,4),(7,3),(12,2),(16,1)$ for primes $5<p\le6m$ with $p^2>6m$.

```text
{'moments': 162, 'entries_with_body': 11907, 'support_determinants': 27, 'singular_terms': 512, 'density': '29/4900'}
```

The calculations check finite identities and constants. The density conclusion is by the proof.

1. Keep the rank saving when the interval contains poles. Reduce the number of tested weights.
2. Bound simultaneous high orders on a growing interval with the logarithmic weights of IR26. The first-digit result alone allows many such orders at a single prime.
