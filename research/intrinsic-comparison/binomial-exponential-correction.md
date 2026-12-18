# Simultaneous correction of algebraic binomial tests

This rederives a restricted version of the [simultaneous correction statement in Primitive Recursive Schanuel, v1.0.0](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L158-L242). It allows an entire family of binomial tests in the exponential coordinates. It does not use or rederive the paper's general correction, algebraic independence or decision theorem.

Let $a\ge1$ and $H\ge2$ be integers, $z\in\mathbf C^a$ with $\|z\|_\infty\le H$, and $W=e^z$ coordinatewise. In the source convention an admissible polynomial has total degree at most $H$ and coefficients in a common number field of degree at most $H$, of joint affine logarithmic Weil height at most $H$. The common field may vary between tests. Restrict to polynomials with at most two nonzero monomials in $W$. Set
$$
 A=(a+1)!H^{a+1},\quad T=(a+1)A,\quad L=H^{a+1}(2HT+1),
 \qquad E=4H^2+L+4H+4T+10.
$$
There is one $z'$ at distance less than $e^{-H}$ on the graph, in the sup norm on both $z$ and $e^z$, making every test with $|P(W)|<e^{-E}$ vanish. If $z$ is real one may take $z'$ real. The exponent is primitive recursive, and is polynomial in $H$ for fixed $a$.

**The small logarithms.** By the height bound each nonzero coefficient of an admissible test has absolute value at least $e^{-H^2}$ at the given embedding; the same lower bound holds for each $W^\alpha$ of degree at most $H$. Thus no nonzero monomial qualifies. For a qualifying binomial $uW^\alpha+vW^\beta$, put $m=\alpha-\beta$, $c=-v/u$. Then $\deg(c)\le H$, $h(c)\le2H$, and $|c|\ge e^{-2H^2}$. The residual bound gives
$$
 |e^{m\cdot z}/c-1|<e^{4H^2-E}.
$$
Take its logarithm $\eta$ in the disk about one. Then $|\eta|\le2e^{4H^2-E}$ and $e^\eta=e^{m\cdot z}/c$. No branch at the algebraic number $c$ itself is chosen.

**Exact compatibility.** If the qualifying set is nonempty, choose independent rows $m_1,\ldots,m_r$ spanning it, with an integer pivot minor of absolute determinant $\delta\ge1$. For each other row Cramer's rule gives $\delta m=\sum_i q_i m_i$ with $\delta,|q_i|\le r!H^r\le A$. Put $C=c^\delta\prod_i c_i^{-q_i}$ and $\Theta=\delta\eta-\sum_iq_i\eta_i$. Then $e^\Theta=C^{-1}$. The compositum of the relevant coefficient fields has degree at most $H^{a+1}$, and $h(C-1)\le2HT+\log2$. If $C\ne1$, the product formula forces $|C-1|\ge e^{-L}$. But $|\Theta|\le2T e^{4H^2-E}<1/2$, so
$$
 |C-1|\le2|\Theta|\le4T e^{4H^2-E}<e^{-L},
$$
using $\log(4T)\le4T$. This contradicts $C\ne1$. Then $e^\Theta=1$ and the same small bound forces $\Theta=0$. The logarithms agree exactly with every integer row dependency, not only modulo a period.

**One correction.** Solve $m_i\cdot\Delta=-\eta_i$ with support in the pivot coordinates; the inverse minor gives $\|\Delta\|_\infty\le 2A e^{4H^2-E}$. Compatibility gives $m\cdot\Delta=-\eta$ for every qualifying test. Set $z'=z+\Delta$, or use $z'=z$ if there were no nonzero tests. Then $e^{m\cdot z'}=c$, and $\|e^{z'}-e^z\|_\infty\le2e^H\|\Delta\|_\infty<e^{-H}$. If $z$ is real, conjugating the tests preserves the qualification and conjugates the small logarithms. The same row has the same $\eta$ by compatibility, so the right-hand sides and the correction are real.

One can put integer period relations $m\cdot z\approx2\pi i v$ with $\|m\|_\infty\le H$ and residual less than $e^{-E}$ in the same system by using $c=1$ and that residual as the small logarithm. The construction respects the specified winding integers. Locally around $z'$ these binomial equations give precisely the affine constraints on the independent logarithm rows; this is only a torus-translate germ. Given an encoded list and certified residual margins, the integer linear algebra and small-log series are effective. We do not presume a decision procedure for equality of arbitrary oracle inputs, nor a correction theorem for general polynomials mixing $z$ and $e^z$.
