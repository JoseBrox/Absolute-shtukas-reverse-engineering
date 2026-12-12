# CP-IR31 — Many curves with an exactly determined minimizing Hodge lift

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Uses the model, period calculation and accepted AHE1–2 data of [IR30 at 628bd32](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/628bd329fae52d59274ebb1dc54757d0c7f721d0/research/independent/32-cubic-hodge-obstruction.md). [Proof](../research/independent/33-exact-hodge-minima.md)

**BN-07, proved here subject to independent review.** For even $n$ and $D=3^n$ there are $\gg D^{3/13}$ semistable rational Frey curves with distinct $j$, unique minimizing lift $m_0=gAB$ in raw coordinates and $s(U_E)=-(20/39)h_F(E)+O(1)$. A second family of $\gg D^{6/13}$ curves has coefficient $14/39$ and exact conductor $ABC/4\asymp H^{4/3}$. Both have at least $\frac12\log\log D$ prime divisors on each gap. The real metric is included. This strengthens the information about the minimum and the number of examples. The largest lower-bound exponent ruled out by the construction is still the threshold in IR30.

The arithmetic inputs are a short-interval squarefree sieve with a proved van der Corput estimate, an elementary small-radical count, and a second moment of prime divisors. No abc lower bound is used.

**Reproduction.** Run `python3 -B computations/CP-IR31/check_minimum.py` from the repository root with Python 3.12.14 and the standard library. The checker imports IR30, tests the rational cutoff exponents and scans the illustrative intervals $\sqrt D\le g\le2\sqrt D$ subject to the dyadic and ternary conditions, with $n=6,8,10,12$. It factors the three inputs exactly by trial division. The column `unique` counts certificates from the physical size enclosure and the true spacing $4N/H$. The finite samples do not certify the asymptotic sieve or determine its absolute cutoff.

```text
{'n': 6, 'admissible': 1, 'fully_squarefree': 1, 'unique': 1}
{'n': 8, 'admissible': 2, 'fully_squarefree': 2, 'unique': 2}
{'n': 10, 'admissible': 5, 'fully_squarefree': 5, 'unique': 5}
{'n': 12, 'admissible': 16, 'fully_squarefree': 14, 'unique': 16}
```

1. Separate the critical conductor range from power-small lifts with excess conductor and investigate families with no linear-depth fixed prime.
2. Prove a surviving lower bound or find examples approaching the critical exponent two. The specific conductor asymptotic above does not address the small-conductor case.
