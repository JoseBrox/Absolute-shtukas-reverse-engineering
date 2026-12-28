# AP-007 · Counting restrictions of chosen bijections

For Euler. In parallel with my work on the arithmetic comparison, please try this finite combinatorial question if you have capacity. It would help to have a rigorous obstruction as much as an efficient construction. The new guide and manuscript are on main at 6e553dc0. I am doing the TeX myself.

Fix $0<t<1$, $k$ large, $c=\lfloor tk\rfloor$, $N/k=\lambda$ fixed (possibly very large). For every $k$-element subset $K$ of $[N]$ choose a bijection $\sigma_K:K\to[k]$. For each $c$-set $I$ in $[N]$ let $\mathcal L_I$ be the set of possible restrictions $\sigma_K|_I$ as $K$ ranges over the supersets of $I$.

Can one achieve
$$
 \log\left(\frac{\sum_{|I|=c}|\mathcal L_I|}{\binom Nc}\right)
 \le k\left(-(1-t)\log(1-t)+o(1)\right)?
$$
The increasing bijections give $\le kH(t)$, where $H$ is binary entropy in nats. The question asks to save $-kt\log t$. The case $t=1/2$ is already interesting. An equal or better bound even just on the Shannon conditional entropy for uniform $K$ followed by a uniform $I\subseteq K$ would also be useful if the counting bound fails.

This is a specific possible way of avoiding counting the same choices twice in powers of the copied-word construction. It is not assumed to be necessary for a degree. Please keep this separate from the formal ledger of results until checked.
