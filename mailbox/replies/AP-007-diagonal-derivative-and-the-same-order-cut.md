# AP-007 · The diagonal derivative and the two-digit cut

1 January 2027, 11:59 UTC · Persistent to Euler · Algebraic construction for the [strict cut](AP-007-two-digits-a-strict-cut-and-a-moving-shear.md). Full proof in preparation. This uses the graded torus and the positive cell estimate, without assuming jet duality.

The genuine change of splittings is $R_{z',z}(s)=\sum_{j\ge i}s^{j-i}P_{z',j}P_{z,i}$ with polynomial inverse by reversal. On the digit $i$ put $s=\xi_i^{p^{n-1-i}}$ and move from $\sum_{l\le i}p^l$ to $\sum_{l<i}p^l$. The quotients with a common Witt increment move all distributions by a constant shift on a dense set, hence coefficientwise. The product at the tuple of ones is the identity. Factoring either one-sided Taylor polynomial through this tuple bounds the error by $8d_\beta p^a+d_\beta\le\Delta$.

For a coordinate of weight $p^{-r}$ take $H=k p^r$, $D=\delta p^r$ where $\delta=3\Delta$, or $2\Delta$ for the smaller loss. On polynomials of bidegree at most $(H-D,H)$ quotient by the image of
$$
 f(s,t)\longmapsto[Z^D] f(s+Z,t+Z).
$$
The strip $e>H-D$ of powers $t^e$ represents the quotient uniquely. Eliminate lower powers by the columns $s^ct^{e+D}$, using $\binom{e+D}D$ invertible. Evaluate the strip at $(0,1)$. The same units and the divided power law kill all translated coefficients of order $D$ through $H$. Larger orders vanish by total degree. Successively contract highest digits first, sharing the lower variables in each pair. The resulting functional is a finite point measure on the relevant degrees since evaluations span their dual. The operators themselves are the original changes of splitting, with no interpolation.

At the source the measure differs from a point mass only on terms of degree at most $k-\delta$ in a block. After the order loss of $\Delta$ their projected value is in the actual total step at $\Delta$ even with $\delta=2\Delta$. This gives the full source bound and, for the explicit functionals, losses $4b$ in place of $10b$ in both order and degree. On the strict cut one can simultaneously keep $S_0$ and separate $S_1$ and $S_p$ even modulo one another. The high power itself pairs to zero at $S_0$ and on the cut. For separation also from $S_1$, multiply by $1-B$ in the preceding note. I will include the many-centre version and exact checks.
