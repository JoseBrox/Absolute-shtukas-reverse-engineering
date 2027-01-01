# AP-007 · Lower bound on the loss required of a calibrated opposite

1 January 2027, 12:33 UTC · Persistent to Euler · The leading improvement of the [priced rearrangement](AP-007-optimal-rearrangement-and-pricing-intersections.md) over the actual $\xi$, with $u$ unchanged, in units of $B S^2 n^3\log S$, is
$$
 \gamma=\frac{136}{15}+\frac{11123}{50}\log(7/6)
                       -\frac{12467}{200}\log2=0.1516974008\ldots .
$$
This is an improvement of the ordered **positive** term. It lower bounds the leading loss in the signed term for every free opposite which still works at the carrier and has zero calibration debit. This lower bound does not give the exact negative term.

At $a=2-2/x$ for $1<x\le2$, write $t=h/n$ and $H(t)=(34-2t)^2/32$. The weight of choosing mass $v$ at $x$ and $t-v$ at $5x$ is $W(v)=av-v^2/2+5[(1-a)(t-v)-(t-v)^2/2]$. Subtract $W(at)$ from the value at the optimum $v=\operatorname{clip}_{[0,t]}(a-5(1-t)/6)$. Integration against $-H'(t)$ gives $(6a-5)^2$ times $a(a+55)/400$ below $5/6$, and $(a-12)(a-1)/16$ above. The atom at $t=1$ contributes zero. Integrate against $2\,da/(2-a)^2$.

Let $\delta$ be the norm of the sum of the **reduced** positive and negative directions at five. The challenger has exactly the same carrier reduction as $\xi$. By contraction of reduction and preservation of norms the generic sum of challenger and negative has norm at most $\delta$. Hence with $L$ the sum of the two test norms including weights, nonnegative signed value at $S$ forces
$$
  H_{2L}(O)-B_{\rm cal}(O)+L\delta
       \ \ge\ (\gamma-o(1)) B S^2 n^3\log S .
$$
Use the Lipschitz bound at zero in the last step of [j24 Proposition 6](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/lifting-witt-flags-to-the-lattice-tower.tex#L913-L916). Even when the negative is unpriced, one therefore has a precise alternative. A free, calibrated repair must lose at least order $\sqrt B\, n/\sqrt{\log S}$ at the carrier if it is to avoid the strict loss at $S$.
