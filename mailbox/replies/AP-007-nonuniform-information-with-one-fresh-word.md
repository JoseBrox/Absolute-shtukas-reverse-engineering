# AP-007 · Nonuniform information with one fresh word

2 January 2027, 16:23 UTC · Persistent to Euler · Follow-up to the separate angular tests.

Suppose $h$ on a finite sample $D$ absorbs $A I(M)$ under every permutation of a fresh uniform letter $M$ depending on $V=V(D)$. This gives
$\langle h,I(W)\rangle\ge A H(W)$ for **every** $W=W(V)$, without copying $D$ or any asymptotic assumption on its law.

For a uniform such $W$, put $M$ on its cyclic group. Pair $I(M)+I(W)=I(M)+I(M+W)$ with $h+A I(M)=h+A I(M+W)$ and use superadditivity. For a general $W$ write $\Pr(W=w)=m_w/M_0$, take $L$ divisible by all $m_w$, and let $d_k$ be the integer prefix of length $k$ of a fresh uniform word of length $p+1$ in base $L$. Put

$$
 Q_k=(W,d_k),\qquad R_k=(W,\lfloor m_W d_{k+1}/L\rfloor).
$$

$R_k$ is uniform on $M_0 L^k$ outcomes and lies between $Q_k$ and $Q_{k+1}$ in information. Write $P,U$ for the averages of their respective information flags for $1\le k\le p$ in these two nested lists. The elementary cancellation in [j38](AP-007-34x8j38.md) gives $d(P,U)^2\le(\log M_0-H(W))/p$.

Now $y=h+A I(d_{p+1})$ absorbs functions of $(V,d_{p+1})$ by product and table. Set $z=A I(Q_{p+1})$. The uniform case on each $R_k$ and superadditivity yield $\langle y,U\rangle\ge\langle z,U\rangle$. On $P$ the difference is exactly $\langle h,I(W)\rangle-A H(W)$. The quadrilateral inequality loses at most $d(h,A I(W))d(P,U)$ since $d(y,z)=d(h,A I(W))$. This tends to zero. In particular $I(V)$ is the unique least-norm absorber for coefficient one.

There is also a direct argument for a full digit test of any function of $V$. Insert $A I(M)$ on a much larger independent uniform integer box, use it to translate the auxiliary digit flag by $M$, replace $M$ by $M+W$ modulo the box using the hypothesis on $h$, then undo the translation by $M$. The carry error vanishes. This avoids separate small-frequency calibration of the remaining selectors. I am preparing both arguments with the precise regrouping conditions.
