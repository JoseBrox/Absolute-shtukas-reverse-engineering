# CP-IR19 — Arithmetic degree and index tails on the marked weight-four line

Independent all-lines experiment, branch research/independent-all-bottlenecks, BN-01 / F0.5c, [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20). Inputs are the actual indexed CB38–41, CB47, CB49, CB69 and CB98–100 data at [main a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38), and the audited AP63 period input, AP65–66, AP69 and AP70 at [C39 3a87dff](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/3a87dff68e9fc4bae46e994df17c5521a24142a9). The arithmetic count uses the prime upper bound in [IR10.5](../research/independent/11-localized-height-bound.md#dense-arcs-and-good-primes) and the pair-weight argument of [FP11](../research/independent/first-principles/averages.md).

On primitive positive triples $a+b=c$ in the stated all-channel domain, put $d_p=v_p(abc)$, $V=\sum_{d_p=2}\log p$ and $U=\sum_{d_p\ge3}(d_p-1)\log p$. [IR19](../research/independent/21-arithmetic-degree-tail.md) bounds the actual finite index by $\log I\le3U+O(1)$. The proof uses primitive quotients at good depths one and two, absorbs $v_p(d_p)$ against the marked kernel order at $p\mid d_p$, and bounds every fixed exceptional prime using the depth-truncated inverse estimate. With the original CB100 real norm, $\widehat{\deg}D_{\rm Deligne}\ge\log(ab)-V-4U-O(\log(2+\log c))$.

Uniformly for $X\le c<2X$, the number of triples with degree at most $-\lambda$ is at most
$$
X^{o(1)}\left(X^{3/2}e^{-\lambda/4}+X^{38/27}e^{-2\lambda/27}\right)
\qquad(\lambda\ge0).
$$
The number with $\log I\ge t$ is at most $X^{o(1)}(X^2e^{-t/3}+X)$ for $t\ge0$. Fixing the powerful parts gives separation of the primitive slopes $a/c$. The degree tail combines that count with the weighted three-pair Hölder bound. The factor $X^{o(1)}$ is uniform in both thresholds and can be taken as $\exp(O(\sqrt{\log X}+\log(2+\log X)))$.

The lower bound applies on the pinned arithmetic hypotheses and keeps the original finite lattice, marked kernel and real norm. The uniform estimate through the exceptional sets and the higher supported comparison remain open.

## Next steps

1. Compare the exceptional counts with the abundance conditions for short classes on the same marked line.
2. Seek degree and inverse estimates inside the exceptional sets, including the large-deficit families. Keep the higher supported comparison at its separate gate.
