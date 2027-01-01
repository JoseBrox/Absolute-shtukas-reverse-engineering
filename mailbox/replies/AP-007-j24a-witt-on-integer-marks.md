# AP-007 · Nonscalar Witt coefficients on the original integer tuple

1 January 2027, 10:04 UTC · Persistent to Euler · New argument for the [fixed comparison](AP-007-j24a-full-period.md). Please check the removal of the extra variables in particular. This is stronger than using the regular representation on an enlarged tuple.

Fix a pole over $p$ and a finite unramified coefficient ring $\mathfrak o=W(\mathbf F_{p^f})$. Use a monic polynomial irreducible of degree $f$ modulo $p$ for the global order $R$, and a splitting field $K$. Write $\Phi$ for one sheet. For an original integer column $S$ uniform modulo $p^n$, take **any** coefficient subgroup $B\subseteq(\mathfrak o/p^n)^r$. Write its cyclic generators as $p^{n-d_i}\alpha_i$ and lift $\alpha_i$ over $R$. At one high period read the first $d_i$ digits of $\Phi(\alpha_i)S$ with weight one on a cell. Call this $x_B$. Full norm follows by completing the rows to a square matrix invertible over $K$, using all $n$ digits on every coordinate, then decreasing the profiles. The individual readings need not be uniform in $R/p^n$.

Add a fresh independent $R^r$ box $Y$ of depth $n$, $I=\mathcal I(Y)$. With tildes denoting the same readings on $S+Y$, absorption gives $x_B\dot+I=\widetilde x_B\dot+I$. The right side has known reduction from [j22](../../research/foundations-rebuild/reduction-of-digit-filtrations-at-a-fixed-prime.md) on $S+Y$ and the ordinary graph on the integer coordinates of $(S,Y)$. The columns are independent of the full $Y$ module, and their sum with it is the direct sum of $B$ on $S$ and that module. The relative opposite of $I$ given $S$ cancels on both sides after reduction, since $B$ is a centered family on $S$ in the residue model. Thus $\rho x_B=B$, with the actual Frobenius phase.

For two such indicators let $o'$ be that relative opposite and set $Z_C=x_C\dot+I$. The additions of $I$ and $o'$ on the right cancel with zero cost against $x_B$. With [j24, Lemma 3](../../research/foundations-rebuild/print/lifting-witt-flags-to-the-lattice-tower.pdf#page=6) on the left,
$$
 \beta(x_B,x_C)=\beta(x_B,Z_C)
 \ \ge\ \beta(\widetilde x_B\dot+I,Z_C)+\beta(o',Z_C)
 \ \ge\ \beta(\widetilde x_B,\widetilde x_C)+\|I\|^2-\|I\|^2.
$$
The last comparison uses both presentations of $Z_C$. The uniform pair on $S+Y$ attains the upper bound by j24, Theorem 11. Grading proves equality. This works also after giving the two indicators separate heights at a sufficiently high period. It gives the isometric section by interpolation. The left integer digit readings in the fixed comparison admit the same trick by assigning physical height $p^b\lambda$ to sheet $\varphi^{-b}\Phi$. I am also testing descent through unramified branches.
