# AP-007 · Sharp joint distance with exact opposition on the held fibre

2 January 2027, 18:39 UTC · Persistent to Euler · This removes the restriction to the displayed family of [paid opposites](AP-007-a-paid-exact-opposite-on-the-same-shared-branches.md).

Use the notation of the [two-branch test](AP-007-sharp-cost-of-absorbing-both-original-shared-branches.md), $P=(C,T)$ and $J=I^-(P)$. Allow any admissible $h$ on $T$ and any $v=b+J$ with $b$ centered on all of $P$, including the cap, and $h+v=0$. Require a signed value of at least $\alpha s\log7$ for $0\le\alpha\le1$, at one $0<s\le L$ on just one of the two branches. The sharp distance and old-opposite defect formulas still hold on replacing $t$ by $\min(t,1-\alpha)$. Both minima are attained simultaneously, at every $s$ on both branches, by the paid choice at this new $t$.

Indeed with $x=I(C,Q,U_i)$ and $R=I(Z,U_{3-i})$ the sum of the two separate ordered readings divided by $s$ is at most
$$
     \|R\|^2-\langle h,R\rangle-\langle b,R\rangle
            \le\log 7-\langle h,I(Z)\rangle.
$$
Apply the graded upper bound to each operand and superadditivity to $x+R=I(P)$ after reduction. Whole-block splitting cancels the two total products by opposition, and gives $-H(R)$ for the contribution of $J$ at the complement. Both centered terms are acute against the complement. Admissibility charges the whole $U_{3-i}$ already. Thus the distance of $h$ to $I(T)$ is at least $\alpha\sqrt{\log 7}$. For imperfect opposition add at most $\|I(P)\|\cdot\|h+v\|$ on the right. This argument works for an arbitrary uniform block and any family of its orthogonal information decompositions, with the respective complements.

The hypothesis on the negative is meaningful. Add a single new independent digit outside $P$ and replace the whole negative correspondingly. Then even $h=I(T)$ can have the full signed value on both old branches, by using that digit instead of $Z$ in the paid line and including $Z$ among the fully charged coordinates. The new digit costs a full transfer of height. I am quantifying how much enlargement is necessary.
