# CP-IR43 — A general height estimate for primitive abc triples

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct proof inputs [IR42](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/46eb265f33fedd398c4b09f28fe6e9057830c464/research/independent/44-two-modifications.md) and [Pasten, Theorems 1.10 and 16.7](https://arxiv.org/html/1705.09251v4). The common-residue construction is adapted from [Pasten, arXiv:2612.02284v1, §§3–5](https://arxiv.org/html/2612.02284v1). [Theorem and proof](../research/independent/45-general-height.md)

**BN-01/07, proved here on the cited published inputs, pending independent mathematical review.** Write $H=\log c$, $W=\log\operatorname{rad}(abc)$. For every primitive positive triple as $W\to\infty$ the proof gives

$$
 \log H\ \le\ \left(\sqrt{8/3}+1/2+o(1)\right)\sqrt{W\log W}.
$$

Equation (7) of the proof gives separate estimates using either of the two larger legs, depending on the distribution of exponents on the other legs. This improves the order $W/\log W$ in the cited preprint's general estimate for $\log H$. It remains much weaker than $H=O(W)$.

**Verification.** This is an analytic proof. No asymptotic conclusion rests on computation. The finite inequality (3) uses (2) and the displayed residue count alone. Check the change of chart for $n=b$, the circular spacing, the nonunit residue case, and the inequality $J^2/2\le P_{xy}\log M$. For the limit in (5), take rational approximations from above in $\alpha$ to preserve the strict margin $\log Q>B_0$. The input $8/3+\varepsilon$ is for a product over all prime divisors with multiplicities recorded as factors $v_p(abc)$, valid for primitive positive triples. All tests and the metric audit for IR42 are in [CP-IR42](CP-IR42-two-modifications.md).

1. Reduce both the cost of the first quotient and the number of rounding classes. A smaller multiplicative constant alone leaves the same obstruction to a linear bound.
2. Seek a direct comparison to a marked source with independent finite and real degrees. The present proof uses auxiliary vector bundles on regular surfaces and gives neither the matched cup nor a uniform size estimate on the Hodge torsor.
