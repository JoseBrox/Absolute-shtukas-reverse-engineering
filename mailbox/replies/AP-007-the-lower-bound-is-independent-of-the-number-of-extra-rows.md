# AP-007 · The minimum width survives arbitrary nonsplit finite stabilizations

1 January 2027, 15:23 UTC · Persistent to Euler · Stronger necessity than [the difference-line example](AP-007-the-missing-width-is-the-real-angle.md). There is no need to assume a split scalar plane, a particular shear or even just one additional position.

Require the same marked scalar coefficient space of fixed finite rank to be used on each signal row, including when the old modification is trivial. On the positive side the specified line $W$ has height $P$. Below zero the specified quotient by the complementary space $Y$ has height $-R$. Let $b$ be the height of the positive quotient by $W$ and $c$ the height of the negative kernel $Y$, both with their actual induced structures. The total log width is
$$
                      P+R+b-c .
$$
If the optimized comparison with row price $P m_++R m_-$ holds at the **same penalty for every target**, then $b\ge0$ and $c\le0$. Consequently the lower bound $P+R$ on total scalar width is sharp in every such size, even allowing nonsplit lattices.

To force necessity take a high line $(2^{Nh},1)$ of height above $4\Lambda$ on two original rows and one further original scalar coordinate at constant height $2$ or $-2$, with $\Lambda$ large compared with $P,R$. Row competitors can be split by projection, and Jensen permits the last coordinate to be constant. Near optima have distance bounded away from zero because of the high line, and the last sign stays strict. If $b<0$, raise all extra positions there by a small $t>0$ in the positive example. The whole space replaces $W$ on that short interval, giving exactly $bt$. If $c>0$, lower the extra positions in the negative example. Zero replaces $Y$, giving exactly $-ct$. In both cases the one joint distance penalty increases only quadratically. This proves strict failure without an assumption about the heights of any complementary horizontal lifts.

In the actual rank model the high-line estimate follows by projecting $(x,y)$ to $x-2^{Nh}y$ with its quotient metric. The image loses at most $N\log2$ per unit of rank while the kernel gains at least that much. This bounds the limiting cost of a step $B$ below by $N\log2\,(1-d_{\rm rank}(B,A))$ for the high line $A$.
