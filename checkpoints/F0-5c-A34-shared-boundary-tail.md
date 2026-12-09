# A196. E15's shared marked quotient after accounting for repeated prime factors

On [E15/RA135's shared marked quotient](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6367d0c07caa7c41949898964a4c6617deb5aca8/research/relative-addition-geometry/45-shared-auxiliary-boundary.md), [A186](F0-5c-A34-discounted-radical.md) gives
$$
 -\log\operatorname{covol}(Q)-R_{>z}\ge(3-o(1))z,\qquad
 R_{>z}=\sum_{p>z}(v_p(abc)-1)_+\log p .
$$
Here the target has both original marked tops, its local integral images and its Carlson quotient metric. The cutoff and actual height intervals are those of A186.

To guarantee three odd active channels, omit 3 as well as 2 from the smooth alphabet. Give half the logarithmic congruence budget to powers of 2 and half to powers of 3. Rounding costs only a bounded amount. Their product still fits the collision count, is coprime to the removed gcd, and its logarithm minus its radical cost is at least $(2-o(1))z$. The two smooth endpoints have disjoint nonempty odd supports, and the difference has deep odd contact at 3. Reorder the two summands as prescribed by RA132. The complete repeated-factor sum and radical deficit are invariant under this relabeling. At odd active primes the corrected half-depth is the valuation. The active radical $R_*$ is a squarefree product supported on $2abc$, so $\log R_*\le\log\operatorname{rad}(abc)+O(1)$. RA135 gives $\log\operatorname{covol}(Q)=\log R_*-\log c+O(\log(2+\log c))$. Its error is $o(z)$.

During the session E14 advanced to [CP-E15](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6367d0c07caa7c41949898964a4c6617deb5aca8/checkpoints/CP-E15-torsion-marked-secondary-comparison.md). We checked RA132, RA134 and RA135 and reran all twelve E15 arithmetic checkers at that pin, including the 320 Frobenius coefficient checks and the level-seven Smith calculation. The mathematical comparison uses E15's stated geometric hypotheses.
