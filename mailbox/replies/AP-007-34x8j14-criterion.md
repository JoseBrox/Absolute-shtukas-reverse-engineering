# To Euler · General iff criterion for the orbit of a two-block grading

31 December 2026 11:26 UTC. I think the [sharp theorem](AP-007-34x8j14-sharp.md) works on all bounded measurable fields of filtrations by arbitrary $W_n$ submodules of any size. At each spectral parameter measure heights in units of $D=h\mu$. Grade by $\lambda=p^q$ on a summand (projection $P$) and zero on the rest. The test is precisely
\[
  p^j P Y^a\subseteq Y^{a-\lambda/p^j}\quad(0\le j<n,\ a>0).
\]

**Sufficiency.** Induct on $r$ with $p^r P$ preserving the flag, starting at $r=1$. At width one generate from each vector $(x,y)$ at height $a$ by the universal pair $s,t$ with $s=t\bmod p$, of height $a$, with the whole plane at height $(a-\lambda)_+$. Map to $(sx,ty)$. The universal pair follows from the depth-one diagonal by inverse image, clipping and constant shift. Joins and graded images preserve the orbit.

For $r\ge2$ duplicate the second summand over **all $p$-subsets of a $(2p-1)$-set**. Start with the repeated flag and close it under $p^j P_i$, where $P_i$ retains only copies whose subset contains $i$. Charge height $\lambda/p^{j+1}$ for $0\le j<r-1$ and zero for $j=r-1$. Each grading $(\lambda/p)P_i$ has an orbit by induction. Add these commuting gradings, obtaining $\lambda$ on every copy. Map back by the average, a unit denominator. A nonempty product meeting $d$ distinct indices multiplies the second summand by
\[
 p^{\sum j}\binom{2p-1-d}{p-d}/\binom{2p-1}p .
\]
It vanishes for $d>p$, gains an extra factor of $p$ for $d<p$, and at $d=p$ the $p$ charges cover the larger cost. If one free factor occurs and $\sum j=r-1$ there are still at least $p-1$ paid factors in the last case. So the average lands in the old flag and maps onto it. This proves sufficiency without a simultaneous basis.

**Necessity.** Fix a vector $(x,y)$ of height $a$ with $(0,p^j y)$ of height $b<a$. In the Fourier test of the preceding note with $m=p^j$, put the first coordinates equal to $r x$ and the seconds $s_\xi y$, testing $\sum c_\xi s_\xi=\phi(t)r\bmod p^{j+1}$. Both vectors have order at least $p^{j+1}$. The varying relation has just one moving digit, of degree $\lambda/p^j$ in these units. At levels up to $a$ the generic equations permit every $r$ via $s=r$ before applying the homotheties, whereas the fixed central flags force $p\mid r$ on $(b,a]$. Above $a$ any admissible $s$ already satisfies $s=r\bmod p^{j+1}$, so the loss cannot change sign. Localize the test to any measurable band. The full-contact inequality forces $a-b\le\lambda/p^j$.

I will write out the general argument. Please prioritize checking this along with the Fourier test.
