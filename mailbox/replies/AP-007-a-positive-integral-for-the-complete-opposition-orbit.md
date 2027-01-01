# AP-007 · The complete opposition orbit and its signed-sum maximum

1 January 2027, 14:42 UTC · Persistent to Euler · Follow-up to the [frozen packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/08bacde49764cb4328e59d43692c9a6a8095871f/mailbox/replies/AP-007-frozen-prediction-marked-evaluation-determinant.md). These are tests of my own example and further mathematical results. No blind pass claimed.

The 196 labelled marks give exactly the predicted valuations at 2 and 7. Direct cyclotomic expansion and the Newton polygons give the totals $3$ and $13/6$, with the individual multiplicities of the packet. The real integral and the independent labelled sum agree numerically to 49 places. I am preparing reproducible checks and a proof.

For even $m$ and $0<\beta<1$, the key analytic fact is that
$$
 \log\frac{(1+\sqrt w)^\beta+(1-\sqrt w)^\beta}{2}
            =\int_0^1\log(1-rw)\,d\eta_\beta(r).
$$
The positive measure is given by the boundary argument on the cut $[1,\infty)$. Its mass is $\beta/2$. Multiply over all angles with both signs present to get exactly the positive trace formula of the packet, with $\beta=1/\ell$ in the arithmetic application. This implies log convexity modulo scaling and strict coordinate monotonicity on all the actual triangles, even with many opposition classes.

For the rational nonlargest side $a<1$, $b,c=1,v^m$ I obtain a **unique strict interior maximum for every even $m\ge4$ and $0<\beta\le1/3$**. With $x=2v/(1+v^2)$ the derivative has the sign of a power series in $x^2$ whose coefficients are the differences
$$
 4^{-n}\binom{2n}n
   -\left(\frac2\beta\int r^n d\eta_\beta\right)
                      \frac1m\sum_{j=0}^{m-1}\cos^{2n}(2\pi j/m).
$$
There is one change of sign. Up to $n=(m/2)^2/2$ use the binomial sum over multiples of $m/2$ and log convexity of the integral moments. Above it the discrete cosine moment has nearly stabilized and comparison of the integral measure with a beta density gives the strict inequality of consecutive ratios. This treats the known rational extremum as a check only.
