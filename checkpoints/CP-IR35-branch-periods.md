# CP-IR35 — Generic branch periods on actual fourth symmetric rows

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct inputs [AP164–166](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/100-finite-power-row-gauge-transfer.md), [AP171](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/105-five-finite-gauge-and-exterior-defect.md), [AP176](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/109-ordinary-weighted-cup-overlap-obstruction.md) and [RA192](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/65ef8d73a418d0bf1ed0e43fdadbabb6d37d2030/research/relative-addition-geometry/80-complete-theta-row-mixing-and-integral-reference.md). See the [proof](../research/independent/37-branch-periods.md) and [external references](../references.md#branch-periods-and-supported-morphisms-ir3536).

**BN-03/04, proved here on the stated finite coefficient inputs, subject to independent review.** On the active matching-prime-five disk at $x=215/96$, the positive first rows of contacts one and two have first-bottom periods that cannot come from the original Cartier quotient, even over the simultaneous splitting DVR. This holds at every $M=5^n$ and allows arbitrary vertical corrections. In the root channel the last nonzero scalar $5^{n-1}$ still fails on moving rows of indices $1,7,31$ at $n=1,2,3$ and on every prime-to-five odd index between $M/5$ and $7M/25$ thereafter. This latter test includes the full $c=13$ smoothed generic input, with its monomial. Equation (4) gives an additional growing range on the unsmoothed cup.

The proof bounds the different of the simultaneous splitting field. It separates the Hodge coordinates on the generic branches by a polynomial in the branch shift. The lone equality of lower bounds at level 25 is excluded by an initial first-difference calculation on the original raw chart. Only the regular DVR comparison is used to infer equality of syntomic classes from generic equality.

**Verification.** Run `python3 -B computations/CP-IR35/check_modes.py` from the repository root with Python 3.12.14, standard library only. It computes the three units modulo 125, expands the polynomials of §§5.1–2 through the third Taylor coefficient at every mode at $M=5,25,125$ in the actual cyclotomic integer ring, and checks the raw comparisons including the strictness case. It counts block costs at every frequency and tests every indicated odd moving contact for $4\le n\le7$. For $4\le n\le60$ and $\epsilon=1/100,1/10,1/4$ it tests the two sample endpoints specified in the code whenever in (4).

```text
Units modulo 125 [48, 48, 73]
Cyclotomic jets, raw comparisons, strictness tests (1240, 2325, 1)
Block costs, moving contacts, wide-range tests (97500, 3120, 326)
```

These checks test the valuation calculations. They do not compute a syntomic complex.

1. Establish the implication from a supported morphism to branchwise period agreement without assuming a strict pullback to the saturated ring.
2. Test the remaining contact-five endpoint, full trace, and the original marked mixing separately.
