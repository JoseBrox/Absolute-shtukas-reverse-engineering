# Exact weighted Smith profiles for one row of positive parity cuts

The [finite balanced bit atlas](cyclotomic-balanced-bit-atlas.md) uses positive parity flags at two score levels. On $r$ sites, an edge $ij$ contributes the pin $e_S$ when both its ends belong to $S$, and the sum of the two bit words connected by moving a single positive bit along the edge otherwise (with no generator when both ends are absent). The unweighted graph formula of CP-139 gives free cokernel rank $2^{b(G)}$ and $2^{c(G)}-2^{b(G)}$ torsion factors of order two, where $c(G)$ counts connected components and $b(G)$ counts bipartite components, including isolated vertices. The formula below takes that proved unweighted result as input.

## Weighted Smith layers


The unweighted formula gives the entire local Smith distribution when the scalar on edge $e$ is any integer $c_e$, including zero. More than one occurrence of the same high cut on this single row may be combined using the greatest common divisor of its coefficients. This does **not** concern a general multirow array. Ignore the spectator multiplicity in the following formulas, restoring $d^6$ for four sites. Fix a prime $p$, put $v_p(0)=+\infty$, and let $G_t$ have all $r$ sites and exactly the edges with $v_p(c_e)\le t$, with $G_{-1}$ empty. Then the length of the image modulo $p^a$ is
$$
 \sum_{t=0}^{a-1}(2^r-2^{b(G_t)})\quad(p\text{ odd}),\qquad
 \sum_{t=0}^{a-1}(2^r-2^{u_t})\quad(p=2),                          \tag{4}
$$
where $u_t$ is the number of connected components of $G_t$ containing **no odd cycle of $G_{t-1}$**. Thus the residue at two remembers exactly one lower valuation level in addition to the current graph, not just whether the current graph is bipartite. Consecutive differences of the lengths count exponents $\le t$; the rational rank is $2^r-2^{b(G_\infty)}$ for the graph of nonzero coefficients. In particular only $2$ and the primes dividing a nonzero edge coefficient can have positive torsion valuation; summing the finitely many computed log-index contributions gives the actual torsion price of this specified single-row map.

For the proof set $V=\mathbb Z_p^{2^r}$, $M=\sum_e c_e U_e$ for the high-cut submodules, $L(H)=\sum_{e\in H}U_e$, and $W_t=\{x\bmod p:x\in V,\ p^t x\in M\}$. In Smith coordinates $\dim W_t$ counts the nonzero Smith factors whose $p$-adic exponent is at most $t$, so the required length is the sum of those dimensions. One has the exact digit identity
$$
          W_t=\overline{L(G_t)}+\overline{\operatorname{Sat}L(G_{t-1})}.   \tag{5}
$$
Bars are images in $V/pV$. Every active unweighted vector contributes because its weight divides $p^t$ locally. Older saturation contributes because $p\operatorname{Sat}L(G_{t-1})\subseteq L(G_{t-1})$ by the unweighted formula and all older weights divide $p^{t-1}$; at $t=0$ the older module is zero. Conversely isolate the older terms in an expression for $p^t x$. The remaining ones are divisible by $p^t$, so the older sum divided by $p^t$ lies in its rational span intersected with $V$, the saturation. Terms of higher weight vanish on reduction. This proves (5).

For odd $p$ unweighted images are already saturated by the unweighted formula, proving (4) there. Modulo two, the quotient by $\overline{L(G_t)}$ has as a basis the unpinned move components at time $t$: one for each subset of current physical components, with one particle on each chosen component. By the same tree presentations of the unweighted formula, saturation of the older unweighted system adds precisely a coordinate vector from each *older unpinned nonbipartite* move component (its class had order two); no other new generator is needed. Such a vector can reach the current unpinned class precisely when one of its chosen physical components contains an older odd cycle. Indeed an older odd factor supplies a singly occupied older component inside that chosen one, and in every other chosen current component put a particle anywhere. Conversely any older unpinned odd class has a singly occupied older nonbipartite component. A coordinate vector from it can survive in a current unpinned class only with its containing current component chosen. All these images are individual current basis vectors or zero, not relations between distinct surviving classes. Exactly $2^{u_t}$ classes remain. This proves the dyadic formula.

**Sharp dyadic premium.** There is a sharp, coefficient-independent bound on the *extra* dyadic torsion in (4), not on the total index. Take the $2$-adic valuation of the index of the image in its saturation and subtract the formal valuation cost obtained by using $b(G_t)$ instead of $u_t$ at two. Since the index exponent is the sum over $t$ of rational rank minus $\dim W_t$, this nonnegative excess is
$$
                 \Pi(G,w)=\sum_{t\ge0}\bigl(2^{u_t}-2^{b(G_t)}\bigr).
$$
Call a connected component born odd at $t$ if it is nonbipartite at $t$ but contains no odd component of $G_{t-1}$. If $s$ components are born odd then $u_t=b(G_t)+s$. The vertex sets of all such births, even at different times, are disjoint: a later component containing one vertex of a previous odd component already contains the whole old odd cycle. Each birth uses at least three sites in this simple graph. If there have been $k$ previous births and $s$ new ones, there are at most $r-3(k+s)$ remaining bipartite components. The excess at that time is at most
$$
       2^{r-3(k+s)}(2^s-1)\ \le\ \sum_{j=1}^s2^{r-3(k+j)} .
$$
The last inequality uses $1+8+\cdots+8^{s-1}\ge2^s-1$. Summing over all births gives the sharp bound
$$
        \Pi(G,w)\le\sum_{j=1}^{\lfloor r/3\rfloor}2^{r-3j}
                   =(2^r-2^{r\bmod3})/7 .
$$
It is attained by disjoint triangles born one at a time, assigning the three edges of the $j$th triangle the weight $2^{j-1}$ and leaving any remaining vertices isolated. In the four-site case no birth gives excess zero; otherwise there is just one birth, with excess two for a triangle plus an isolated site then, and one for a connected four-site graph then. The sharp normalized extra charge is therefore $(\log2)/8$ on four sites, independent of the weights. The actual coefficient-induced torsion remains unbounded as the weights grow. The statistic and sharpness are for this family of raw single-row parity-cut maps only.

## Attribution and exact checks

The move graphs used in the reduction are the classical [token graphs of Fabila-Monroy, Flores-Peñaloza, Huemer, Hurtado, Urrutia and Wood](https://arxiv.org/abs/0910.4774). Unsigned edge columns and the difference between balanced and unbalanced incidence components are standard signed-graph linear algebra; see [Zaslavsky, *Signed graphs*](https://doi.org/10.1016/0166-218X(82)90033-6). The new calculation is the reduction of the actual mixed parity lattices to pinned token components and the resulting exact valuation layers and sharp dyadic premium.

The [weighted parity checker](../../computations/check_parity_weighted.py) verifies 5,645 prime-depth lengths by direct integer Smith reduction on all 729 vectors with weights in $\{0,1,2\}$ and 100 seeded general signed vectors. The run used Python 3.12.16 and SymPy 1.14.0. The independent [mask extension](parity-mask-one-row.md) has its own exact controls.
