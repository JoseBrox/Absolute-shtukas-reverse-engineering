# CP-IR24 — One exceptional count for all original marked degrees

Independent all-lines experiment, branch research/independent-all-bottlenecks, BN-01/06 and F0.5c, [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20). Keep the actual all-channel indexed lattice, period and mixed comparison inputs of [main a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38), [C39 3a87dff](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/3a87dff68e9fc4bae46e994df17c5521a24142a9) and the [A32 c79e72d moment basis](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c79e72d0aa6e0c1473897feede7d03ab0b49c654/research/kummer-frobenius/A32/odd-primes.md). Continue [CP-IR21](CP-IR21-abundant-positive-degrees.md) using the local estimate of [CP-IR22](CP-IR22-index-at-every-weight.md). Use the actual CB98 finite boundary lattice and the original CB100 real Deligne norm at each even weight $4\le k\le K=\lfloor(1+\log c)^{1/5}\rfloor$.

[IR24](../research/independent/26-positive-degrees-at-every-weight.md) bounds $\log I_k\le2E-R+O(h^{7/10}\log(2+h))$ and $\mathcal D_k\ge\log(ab)-3E+R-O(h^{7/10}\log(2+h))$ uniformly in all retained weights, with $h=\log c$, $E=\log(abc/\operatorname{rad}(abc))$ and $R=\sum_{v_p(abc)\ge2}\log p$. The improved good-prime estimate bounds the local order by $2d_p-3$ at every depth $d_p\ge2$ for $p>2d_p$ outside the normalization set. The remaining primes, the source and mixed saturation allowances, and the real norm have total cost at most the stated error.

For $X\le c<2X$, $H=\log X$, and $\lambda\ge0$, the number of triples with $\mathcal D_k\le-\lambda$ at any retained weight is at most

$$
\exp\bigl(O(H^{7/10}\log(2+H))\bigr)
\left(X^{4/3}e^{-\lambda/3}+X^{14/11}e^{-2\lambda/11}\right).
$$

This gives simultaneous positivity at every weight outside $X^{4/3+o(1)}$ triples in the interval. Integrating gives an $X^{4/3+o(1)}$ bound for the sum of the unnormalized negative parts over the triples and all retained weights. The count combines the [IR19 slope estimate](../research/independent/21-arithmetic-degree-tail.md#2-counting-triples-in-a-degree-tail) with the three-pair Hölder estimate on one exceptional set for the entire weight range.

A uniform sublinear lower bound at growing weights and [GP](../manuscript/16-global-cornerstone.md#gp-the-precise-target) remain open.
