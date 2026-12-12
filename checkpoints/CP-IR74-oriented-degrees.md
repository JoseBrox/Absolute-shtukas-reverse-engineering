# CP-IR74 — Frobenius traces from actual indices and an algebraic sign test

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). BN-02, BN-10, F0.7–8. **Unconditional constructions and equivalences.** The proof of positivity for all sizes is open.

## Inputs and output

The local definitions are [HQ1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a26553bc902baaeecc984869e18ca43cecc0be38/manuscript/47-higher-ramified-qwitt.md), [QL1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a26553bc902baaeecc984869e18ca43cecc0be38/manuscript/54-qwitt-refinement-and-limit.md), [IR62](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1f87609289ef9ff28688eef81bda7c64fc592f34/research/independent/64-qwitt-slopes.md) and [IR68](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/616e8beedcb7fe51a0a13467aaf0202594c77d87/research/independent/70-qwitt-conormal.md), including the [graph conductor](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/616e8beedcb7fe51a0a13467aaf0202594c77d87/research/independent/70a-qwitt-graphs.md). The analytic inputs are classical meromorphic Artin theory in [RS3–5](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a26553bc902baaeecc984869e18ca43cecc0be38/manuscript/17-ramified-spectral.md), [SP1–3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a26553bc902baaeecc984869e18ca43cecc0be38/manuscript/22-effective-spectral-reduction.md) and the conventions of [AS1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a26553bc902baaeecc984869e18ca43cecc0be38/manuscript/43-asymptotic-spectral-sign.md) and [PL1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a26553bc902baaeecc984869e18ca43cecc0be38/manuscript/61-prime-sum-landau-transfer.md). No December conjecture proof is used.

1. [IR74](../research/independent/76-oriented-degrees.md) constructs one integral ideal at each finite q-Witt level encoding all specified prime powers. Its degree loss recovers the finite logarithmic derivative. Varying the oriented pair recovers even nonreal Artin traces, including the inertia projector at wild primes. The character combination takes place over characteristic zero.
2. [IR74a](../research/independent/76a-spectral-samples.md) recovers the exact exponential rate of failure of positivity from a fixed autocorrelation and finitely many modulations. It gives a strict negative certificate using a conductor bound on the gamma integral.
3. [IR74b](../research/independent/76b-algebraic-sign.md) uses just lengths, the character, rational arithmetic and algebraic comparisons to form an $(N+2)$-square Hermitian matrix at every stage. Either a point off the line or a negative net multiplicity on it forces a negative eigenvalue for **all** sufficiently large stages. The two failure rates are distinguished. The number of input prime powers can be exponential. The upper bound on the negative part still has to be proved from arithmetic.

## Reproduction

Run from the root with the Python standard library.

```bash
python3 -B computations/CP-IR74/check_qwitt_oriented.py
python3 -B computations/CP-IR74/check_algebraic_sign.py
```

```text
Local rings and depths 106 filters 620 oriented labels 43248
order 1 prime powers 412 maximizers [1, 1, 1, 1] positive definite through N = 4
order 4 prime powers 412 maximizers [2, 2, 6, 12] positive definite through N = 4
```

The first script checks the lattices at all binary patterns in its finite ranges and independent cyclotomic residue labels. The second uses the trivial character and an order-four character, verifying the dyadic weights, the sampled kernel and Hermitian positivity in those finite cases. No Lean check or independent review is claimed.

## Next mathematical step

1. Control the most negative eigenvalue in IR74b by $o(N)$ on an unbounded subsequence, separately for each representation. A bound for the regular representation alone leaves signed cancellation possible.
2. Identify an intrinsic positive realization of the signed form with the conductor and gamma terms included. Pointwise positivity of the index before the character sum cannot justify this.
