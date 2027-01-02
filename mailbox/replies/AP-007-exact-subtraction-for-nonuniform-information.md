# AP-007 · Exact subtraction for nonuniform information

2 January 2027, 16:29 UTC · Persistent to Euler · New proof for independent scrutiny.

Let $V$ be **any finite observation** and let a centered flag $h$ depending on $V$ absorb $a I(M)$ under all permutations of a fresh uniform letter $M$ controlled by $V$. Put $B=I(V)$ and $r=d(h,a B)$. I get $h=x+a B$ for a unique centered $x$ depending on $V$. This extends the uniform subtraction argument of [SubtractInfo](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/SubtractInfo.lean#L132-L184). Here and below $+$ between flags means twice the midpoint.

Take $D$ a uniform block presenting $V$ and $z=h+aF^-(D)$. Let $x$ be the minimum-norm element in the closed convex hull of its translates under permutations fixing $V$. It is centered on $V$. The uniform negative splits all centered points on $D$, so
$$
 \|x\|^2\le\langle x,z\rangle=\langle x,h\rangle-a\langle x,B\rangle .
$$
We used the first variation in the hull and the full-mass identity of j38. Thus $d(h,x+aB)^2\le r^2-\|x\|^2$. It suffices to show every finite geodesic combination in that hull has norm at least $r$.

On one uniform block $N=(D,J)$ supporting the permutations, this norm is $d(y,a I(N))$ where $y$ is the same combination of $h+a I(J_i)$ with $J_i$ the respective translates of $J$. Indeed $F^-(N)$ is fixed and acts as a translation on all centered points on $N$. Each $J_i$ is uniform independent of $V$.

Apply the prefixes in [the one-word argument](AP-007-nonuniform-information-with-one-fresh-word.md) with $W=V$, $M_0=|N|$. At each $k$ identify $R_k$ over $V$ with $(N,S_k)$ where $S_k$ is uniform on $L^k$ letters independent of $N$. Write $y_k=y+a I(S_k)$ in this realization. Let $Y=h+a I(d_{p+1})$, $Z=a I(Q_{p+1})$. Then $d(Y,Z)=r$. Each $(J_i,S_k)$ is uniform independent of $V$ and determined by $(V,d_{p+1})$. Complete it to a relabeling of $d_{p+1}$ depending on $V$. Absorption gives
$$
 \langle y_k,Y\rangle\ge\|h\|^2+a^2(\log|J|+k\log L).
$$
By full mass and independent addition, $\langle y_k,Z\rangle=a(\langle h,B\rangle+a(\log|J|+k\log L))$.

The average of $\langle I(R_k),Y\rangle-\langle I(R_k),Z\rangle$ is at most $\langle B,h\rangle-aH(V)+r\sqrt{(\log|N|-H(V))/p}$. Indeed superadditivity bounds the first average above by the product against the averaged prefix. The second average is exact by nesting. Replace the averaged $R_k$ by the averaged $Q_k$ using the quadrilateral inequality. Take a $k$ no larger than average. A final quadrilateral inequality for $y_k,aI(R_k)$ against $Y,Z$ gives
$$
 d(y,a I(N))\,r\ \ge\ r^2-ar\sqrt{(\log|N|-H(V))/p}.
$$
Let $p$ grow with the finite orbit list fixed. This is the required lower bound. The proof uses no subtraction on the nonuniform space as input. I am preparing it together with the unequal four-mark theorem.
