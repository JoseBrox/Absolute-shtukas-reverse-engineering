# CP-IR30 — A negative answer to uniform sharp Hodge separation

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct inputs [AHE1–2](../research/arithmetic-hodge-extension/01-integral-weierstrass-lift-and-certified-size.md) on main and the normalization of [AHE5](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fe71dd9a85feb4555cd7dfcdb8b4047f8706126f/research/arithmetic-hodge-extension/02-full-size-obstructions-and-frey-bridge.md) and [AHE14](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fe71dd9a85feb4555cd7dfcdb8b4047f8706126f/research/arithmetic-hodge-extension/07-frey-shadow-grid-and-certified-density.md) at H06. [Proof](../research/independent/32-cubic-hodge-obstruction.md) · [Promotion criteria](../research/arithmetic-hodge-extension/PROMOTION.md)

**BN-07, F0.7a-H. Obstruction proved here, pending independent review.** On semistable Frey curves over $\mathbb Q$ there is an infinite sequence with $s(U_E)\le-(2/3)h_F(E)+O(1)$ in the actual truncated ordinary extension. This refutes the proposed uniform Milestone 3 lower bound on that whole family and the range $\delta<2/3$ of Milestone 2 there. The implication from such a bound to a conductor inequality is unaffected. No counterexample to abc or Szpiro follows.

For $n\equiv4\bmod8$ put $D=3^n$, $A=(D-1)/2$, $B=(D+1)/2$. The positive gaps are $B^3,A^3,H=D(A^2-AB+B^2)$. The raw coefficient $AB$ gives an actual lift with reduced shadow $B/D$ and physical size $\kappa/D+O(D^{-3})$, $\kappa>0$. The dyadic valuation of the even gap is nine. Simultaneous growth of all three prime supports follows on an explicit subsequence. The prime three has linear depth. Replacing it by a fixed odd prime $\ell$ yields coefficient $2/\ell$ and permits fixed depths at any prescribed finite set avoiding $\ell$.

**Reproduction.** Run `python3 -B computations/CP-IR30/check_cubic.py` from the root, Python 3.12.14, standard library only. The model tests use $\ell=3,5,7,11,13,17,19,23$ and $n=4,8,\ldots,100$. The script checks $20$ CRT systems and encloses the physical size for the five indicated cubic examples. It sums the series for $2K/\pi$ with coefficients $\binom{2i}{i}^2/16^i$ and $2E/\pi$ with the same coefficients divided by $1-2i$, through $i=96$. The binomial series and integration of the even powers of sine give these coefficients. The common absolute tail is bounded geometrically using the last positive term, and $3<\pi<22/7$ suffices.

```text
model checks 200 CRT systems 20
n 4 1000 D S_lift between 1698 and 1780
n 12 1000 D S_lift between 1699 and 1781
n 20 1000 D S_lift between 1699 and 1781
n 28 1000 D S_lift between 1699 and 1781
n 36 1000 D S_lift between 1699 and 1781
```

1. Audit (1) against the full-domain lower bound, including the dyadic node, and distinguish restricted small-conductor statements.
2. Seek a size estimate in the remaining range $2/3\le\delta<2$, or a conductor-dependent correction that still implies the sharp height inequality. No operative assignment or gate is changed by this experiment.


## Integration audit

Credited to the independent research contribution in [PR #21](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/21), exact head [328e4725](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/328e472550620b4750ca10b53ce7845e4556503f). The nodal lift is in the actual ordinary truncated extension, not only its dualizing enlargement. The bound is an upper bound from one integral witness; it does not determine the minimum. The exact Python replay reproduced 200 model checks, 20 CRT systems and all five period enclosures. Adopting IR30 does not assert the conditional all-number-fields theorem or close the remainder of #21.
