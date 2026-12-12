# CP-FP02 — Cyclic lattice transfers and averaged rational certificates

Independent experiment, branch `research/independent-all-bottlenecks`, scope issue #20. Main pin `a26553bc902baaeecc984869e18ca43cecc0be38`, experiment packaging base `1243936f3a6e8991c406c44362171fa485c8c7e5`, and FP1–5 at `63c1c3b8f95a0225c49084876cb50465f0456eb4`. The two articles continue the same rational cyclic order, leg ideals, and metrics. The public statement archive has SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`. The rational Lean statement specifies the target. [Issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20) · [Experiment mandate](../INDEPENDENT_RESEARCH.md) · [CP-FP01](CP-FP01-cyclic-lattices.md) · [Public statement source](https://alpo.ge/statements_only.tar.gz)

## FP6–10 — Transfer, cancellation, and the dual minimum

- **FP6.** Distinct equal-degree rational factors $Q,R$ at odd rank have horizontal maps $L_Q[D]\to L_R[D]$ exactly $D\mathbf Z\,\mathrm{id}$. The least nonzero norm is $D$, including at primes dividing the rank. The proof uses the actual modular modification ideals and the primitive difference of the complementary factors. [Transfer theorem](../research/independent/first-principles/transfer.md#fp6-the-exact-transfer-cost)
- **FP7.** Multiplication by $Q(\xi)/R(\xi)$ is an integral isomorphism with controlled norm and defect height. A cyclic direct sum admits a horizontal isomorphism of determinant one with the same norm bounds. Integral horizontal maps through it that induce a nonzero rank-one transfer still pay the rank-one scalar cost. The signed-pair estimates bound evaluative cancellation in specified products of cyclotomic forms, with an arbitrary-degree bound for a single pair and a resultant bound for mixed pairs. [Integral and higher-rank transfers](../research/independent/first-principles/transfer.md#fp7-integral-transfers-with-small-defect) · [Signed-pair estimates](../research/independent/first-principles/transfer.md#multiplicative-cancellation-across-signed-pairs)
- **FP8–9.** The weighted shifts have sharp first-order lower bounds for the row maximum and the RMS norm under the stated Fourier integrality and nonzero central variation conditions. For the degree-two transfer, all Fourier modes survive. Horizontal averaging requires every translate, and an integral map with coefficient sizes below $c/(32N^2)$ reduces to a multiple of the original transfer. [First-order bounds](../research/independent/first-principles/transfer.md#fp8-sharp-first-order-bounds-for-weighted-shifts) · [Averaging rigidity](../research/independent/first-principles/transfer.md#fp9-rigidity-of-averaging-with-small-integral-coefficients)
- **FP10.** The refined rational dual bound computes the best individual basis row, with improvement by arbitrary combinations strictly below a factor of three. It restricts the integer coordinates of shortest vectors to $\{-2,-1,0,1,2\}$ on the specified support and gives an explicit upper bound that retains large prime exponents of $ab$. [Refined dual minimum](../research/independent/first-principles/transfer.md#fp10-refined-bounds-for-the-rational-dual-minimum)

## FP11 — Rational certificates outside a sparse exceptional set

With $d=(n+1)/(n+2)$ and $\eta=1/(2(n+2))$, the height-dependent rank gives at most $O_n(X^{2d/3}\exp(4\sqrt{3\log X}))$ failing primitive triples with $c\le X$. The fixed rank $N=6n+9$, using the smaller minimum in the two signed orientations, gives at most $O_n(X^{2(1-\eta)/3}(1+\log X)^{2N})$ failures. For each fixed $n$, either estimate gives the corresponding rational abc inequality for every primitive decomposition of all but a density-zero set of integers $c$. The argument uses a pairing inequality and two elementary multiplicative weight sums. The uniform target on the exceptional triples remains open. [Averaged certificates](../research/independent/first-principles/averages.md)

**Verification and status.** Proved here in the stated cyclic lattice, scalar cancellation, and counting scopes, with independent review pending. From the repository root, `python3 -B research/independent/first-principles/check_transfer.py` passed on Python 3.12.14 with the standard library. The three groups check factor reductions and the scalar divisibility condition, endpoint-factor cancellation under a cyclic shift, and primitive valuation and balanced-size estimates. FP8–11 are written proofs. The original marked comparison gates and a uniform rational abc bound remain open. [Exact finite checks](../research/independent/first-principles/check_transfer.py)

| File | SHA-256 |
| --- | --- |
| `transfer.md` | `641f64632a2f6d1b8cd95e942393001b1904d250bb5108009ac01b2ab696be8f` |
| `averages.md` | `f187b8acb23439daf5f91e437d1bbf82cdb0683045696883120c458b2a5547cd` |
| `check_transfer.py` | `b562581cf843fe283b437e18aa8a31fe8510c71bf58a123bb4e30aca40f8f7e6` |

## Next steps

1. Seek a uniform bound on the actual rational dual row scale from FP10, or a mechanism controlling the FP11 exceptional triples.
2. Any proposed transfer to the project's marked setting must identify the actual integral source and target and account for both Frobenius endpoints, the marks, and the finite and real costs.
