# CP-IR10 — Height bound with selected prime support

Independent all-lines experiment, branch `research/independent-all-bottlenecks`, scope [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20). Experiment main pin `a26553bc902baaeecc984869e18ca43cecc0be38`, following CP-082 at `a8adec04d058dcc97df31891845b288eeced5bef`. [CP-082](CP-082-dual-digit-excision-and-exceptional-grid.md) · [Experiment mandate](../INDEPENDENT_RESEARCH.md)

**BN-01 / BN-07.** For any primitive positive $a+b=c$ and any selected primes $S\subseteq\{p:p\mid abc\}$, let $H=\log c$, $U=10+\sum_{p\in S}\log p$, $s=|S|$, and $L=\sum_{p\mid abc,\ p\notin S}v_p(abc)\log p$. Then

$$
\log^+\frac{H}{1+L}\ll\frac{U}{\log U}+s\log\log U
$$

uniformly. The omitted support contributes its full log size to the linear factor $1+L$. The proof gives a heavy-support dichotomy with a fixed exponent slack and rules out sequences with $L\le W^{1-\epsilon}$ and $U\log\log U/\log U=o(\log W)$ for $W=\log\operatorname{rad}(abc)\to\infty$. [IR10 proof](../research/independent/11-localized-height-bound.md)

Pasten's Theorem 1.1, Lemmas 2.1, 3.1 and 4.1, and §5 were checked at the exact v1 pin. IR10 includes the weighted evaluation proof, the local determinant estimate, a smoothed-arc proof of the second-moment bound, and elementary prime selection in short blocks. The selected-support estimate uses these tools with exponent truncation and signed ranges that retain the omitted size. The constants are effective through the estimates and are kept implicit. [Pasten, arXiv:2612.02284v1](https://arxiv.org/html/2612.02284v1)

On the fixed stable field and low dyadic cases $k=1,2,3$ of AHE7, the bound gives a quantitative Hodge size improvement when the excluded valuations are bounded and the selected-support cost is controlled. For fixed finite selected support and bounded outside exponents it yields a restricted uniform $\delta<2$. The corresponding qualitative fixed-support conclusion also follows from the classical Subspace Theorem. The CB100 detector comparison and unrestricted Hodge Milestone 2 remain open. [AHE7 at `fe71dd9a85feb4555cd7dfcdb8b4047f8706126f`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fe71dd9a85feb4555cd7dfcdb8b4047f8706126f/research/arithmetic-hodge-extension/03-stable-frey-cosets-and-galois-dispersion.md) · [CB100](../research/grh-comparison/95-real-deligne-compact-support-and-second-digit.md)
