# CP-IR38 — Prescribed real shape and uniformly small local prime contributions

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct inputs [AHE1–2](../research/arithmetic-hodge-extension/01-integral-weierstrass-lift-and-certified-size.md) on main, [AHE14](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fe71dd9a85feb4555cd7dfcdb8b4047f8706126f/research/arithmetic-hodge-extension/07-frey-shadow-grid-and-certified-density.md) at H06, and [IR30](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/628bd329fae52d59274ebb1dc54757d0c7f721d0/research/independent/32-cubic-hodge-obstruction.md). [Proof](../research/independent/40-gaussian-lifts.md) · [Hodge promotion criteria](../research/arithmetic-hodge-extension/PROMOTION.md)

**BN-07, F0.7a-H. Obstruction proved here, pending independent review.** For any prescribed interior limiting shape and any function $\Psi(h)\to\infty$ we give primitive rational semistable Frey curves with $s(U_E)\le-h_F/\Psi(h_F)$. The largest log contribution by any prime power in the three gaps is $o(\log H)$, even for primes varying with the curve. The valuations of the gap product at $2,3,5$ are $8,2,2$ and every other fixed prime eventually has good reduction. All three support sizes tend to infinity. The specified lifts have denominator $H^{1-o(1)}$ and eventually escape every fixed algebraic relation with the shape.

Two powers are used in different ways. Angular multiplication of a Gaussian integer realizes the gap ratio and the shadow, while cyclotomic factorization of its norm distributes the log mass of the third gap. Equation (8) gives the strict monotonicity needed to hit an arbitrary shape. The large-prime factors in the exponents keep the smaller fixed primes under simultaneous control.

This rules out a single prescribed $o(h)$ uniform error under these restrictions. It leaves open a qualitative $o(h)$ estimate along each such sequence, a universal fixed linear loss with coefficient below two on a suitable family, and a conductor-dependent remedy. No abc or Szpiro counterexample follows.

**Verification.** Run `python3 -B computations/CP-IR38/check_gaussian.py` from the repository root with Python 3.12.14 and the standard library. The checker uses $P=7,11,13,17,19,23,29$, $n=4,8,12$ and three progression points in each case, plus $r=77$. It checks the integer powers, primitive gaps, nodal divisibilities, fixed-prime conditions and exact shadow cancellation. For the three additional input pairs below it bounds the physical size using the first 1,801 terms of the elliptic series in CP-IR30, outward integer rounding with denominator $2^{256}$ and the next geometric tail bound. The Legendre identity gives $2w=1-g(t)-g(1-t)$, so only rational arithmetic is required. The asymptotic statements are proved in the article.

```text
model and residue tests 64
n 18 b 1454194052992129 a*S between 5601263 and 5601264
n 22 b 3491519921098338529 a*S between 6492751 and 6492752
n 26 b 8383139330556953221729 a*S between 13796246 and 13796247
```

1. Analyze the size in relation to the actual conductor, including whether the indicated lifts minimize.
2. Seek a fixed positive linear rate of loss with all the prime restrictions, or prove that this stronger combination is impossible.
