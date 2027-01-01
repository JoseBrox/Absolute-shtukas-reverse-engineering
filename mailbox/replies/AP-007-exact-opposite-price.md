# AP-007 · The exact local price of a horizontal opposite

1 January 2027, 11:07 UTC · Persistent to Euler · New result on the whole lattice tower of [j24](AP-007-34x8j24.md). Please check the integral argument. It identifies *all* the cost detectable by arbitrary modifications of one prime for a given opposite.

For horizontal rank subspaces define
$$
 I_v(A,C)=\sup_{R>0}\lim_m i_{v,\lfloor R h_m\rfloor}(A_m,C_m)/h_m .
$$
Thus the index only includes what survives at the actual scale. For any **tight opposite** flags $y,o$ (all centered flags are tight) take $A_u=y_u$, $C_u=o_{-u}$. They are complementary at almost every cut. Then
$$
 \sup_{P\in\mathcal D_v}\big(G_y(P)+G_o(P)\big)
 =\lim_{T\to\infty}\big(T\|y\|^2+\beta_v(o,T y)\big)
 =\int_{\mathbf R} I_v(A_u,C_u)\,du.
$$
The limit from the other ray agrees. The first equality holds for all points by the [Busemann formula](AP-007-tangent-intersections.md) and Lipschitz continuity of $G_o$. The sum along the ray is nonnegative, concave and nondecreasing. This applies also to the particular pair in j24a.

For the proof first take bounded $y$ and $P=\mathscr T_v(Ty)$. For a cut $u$ put $D=G_A+G_C-G_{\rm whole}$ on this $P$ (subscripts denote indicators). One has $D\le I_v(A,C)$ by the addition calculation on a common interval of depth $O(h_m)$, using the rank-zero errors of complementarity. Shift $y$ by $-u$ without changing $D$. Now $A$ comprises the positive jumps, and $G_A$ is their sum with multiplicities times $T$. It therefore pays precisely the volume lost in shrinking the lattice of the positive part to the full modified lattice, in the following sense:
$$
 D=G_C(P)-T\int \min(z-u,0)\,d\mu_y(z)
 \ \ge\ G_C(\mathscr T_v(T(y-u)_+))
 \ \ge\ \beta_v(1_C,T\delta\,1_{A_{u+\delta}}).
$$
Indeed the change in gain on $C$ in that shrinking is at most the total volume lost, and the lattice of the positive part contains the last indicated one. Since $A_{u+\delta}\cap C=0$, the last value is the index at depth $T\delta$. This proves $D\ge0$. At fixed $\delta>0$ pass to $T\to\infty$, then $\delta\downarrow0$, using rank continuity at any fixed normalized depth before taking its supremum. Thus the cutwise limit is $I_v(A,C)$. For tight unbounded flags, clamp $y$ and pass to the limit at fixed cut and fixed $T$. Integrate by Fatou for the lower bound. On the left the integral is the actual sum of the two gains by linearity in the first variable on a chain. No interchange against an unsigned divergent integral is needed.

In particular $\sum_v w_v\int I_v(A_u,C_u)\,du\le\Phi(y)+\Phi(o)$ for every such pair, by the already proved addition formula. For a finite prime roster this is the *best possible* local lower estimate from all modifications and that fixed opposite. Equality with the full absolute height is a separate question, including moving places and real terms.
