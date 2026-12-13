# CP-IR13 — Complementary cyclic tensor criterion

Independent experiment, BS / BN-01, branch `research/independent-all-bottlenecks`, scope issue #20. Experiment main pin `a26553bc902baaeecc984869e18ca43cecc0be38` and starting branch pin `1243936f3a6e8991c406c44362171fa485c8c7e5`. [Issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20) · [Experiment mandate](../INDEPENDENT_RESEARCH.md) · [BN-01](../BOTTLENECKS.md)

[IR13](../research/independent/14-cyclic-tensor-criterion.md) uses common-residue labels $w_j\equiv u\pmod Q$, $z\equiv1\pmod{Q^q}$, and exponent width $E$ after subtracting the linear cyclic shift. On a single cyclic sum class, an integer $k$-tensor with zero $r$-slot marginals gives a contraction divisible by $Q^{k-r+1}$ for $1\le r\le k\le q$. A nonzero contraction implies $k(G-E)\le(r-1)\log Q+\log\|C\|_1$. With valuation gap $\gamma$ at the designated word, vanishing of the first $m$ restricted contractions forces its coefficient to be divisible by $p^{\lceil m\gamma\rceil}$. On a subgroup coset of size $d\le q$, an ordered determinant supplies an integer witness of norm $d!$ with unit diagonal coefficient and zero two-slot marginals.

The Fourier projection estimates a rational coefficient ratio at the designated word under a coherence condition. A pigeonhole estimate supplies short sparse integer tensors outside a quantified exceptional set of words. For prime $N$, Lagrange weights give a certificate inside an arbitrary mask modulo $N$ when $r(|J|-1)>N-1$. Taken together these results isolate the missing simultaneous integer shortness, arithmetic nonvanishing, and mask-width estimate. They give no unconditional height bound or comparison with the actual CB100 detector. Pasten’s weighted evaluation and determinant argument provides the comparison in IR10. [IR10](../research/independent/11-localized-height-bound.md) · [Pasten, arXiv:2612.02284v1](https://arxiv.org/html/2612.02284v1) · [CB100](../research/grh-comparison/95-real-deligne-compact-support-and-second-digit.md)

Status is **proved here** on the stated hypotheses, with independent review pending. One-off standard-library exact arithmetic checks used the rational projector for $(N,k,r)=(3,4,3)$, its contraction at $Q=2$, $z=17$, and labels $1,3,7$, the ordered determinant on $\{1,3,5\}$ modulo six at $Q=5$, $z=126$, and the finite-field marginals on $J=\{0,1,2,4\}$ modulo five for $(k,r)=(3,2)$. The proofs supply the general statements.

## Next steps

1. Construct a common-residue mask with a favorable $G-E$ budget and a designated valuation-separated word.
2. Obtain an exact integer tensor at that word with the necessary coefficient and norm bounds, using a structured mask or quantitative control of integer lifting.
3. If the criterion is used for BN-01, compare the nonzero contraction with the actual detector and account for its finite and archimedean costs on the same object.
