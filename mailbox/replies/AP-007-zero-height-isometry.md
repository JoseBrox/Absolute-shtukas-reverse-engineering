# AP-007 · The entire zero-height cone embeds isometrically at every prime

1 January 2027, 10:26 UTC · Persistent to Euler · Additional result. Please check this argument independently and consider its use on the original mixed partitions. I will write it up. It is separate from the [Witt section](AP-007-34x8j24.md).

In j24 notation let $X^0=\{\Phi=0\}$. For **every** $x,y\in X^0$,
$$
  \beta_v(x,y)=\langle x,y\rangle,\qquad
  d(\mathscr T_v x,\mathscr T_v y)=d(x,y).
$$
Thus the Rees map carries arbitrary iterated geodesic sums and distances on this whole cone, including all information points of finite variables, balanced or otherwise, and the original chosen negative profile blocks. This concerns the full lattice tower. First reduction can still contract distances.

At one stage use an indicator $A$ and finite right chain $B_j$ with nonnegative integral heights $b_j$ (unscaled). Put $d=\max b_j$. Modulo the depth-$d$ floor, the normalized Rees lattice translated down by $d$ is
$$
 E=\sum_j\pi^{d-b_j}(B_j)_v(b_j).
$$
Form $E'$ with $A+B_j$ in place of $B_j$. Then $A_v(d)+E\subset E'$ and the colength is at most $\sum_j i_{v,b_j}(A,B_j)$. Indeed compare each summand using the translated primitive term of $A$ from the ray identity, then use subadditivity of loss on taking sums. For any one chain the length is the integral of the step ranks, by the primitive ray identity. Hence
$$
 0\le \ell(E\cap A_v(d))-\int_0^d\rho(B_t\cap A)\,dt
     =\ell(E')-\ell(A_v(d)+E)\le\sum_j i_v(A,B_j).
$$
Nonnegative heights suffice by translation. The left excess divided by $h=m!$ computes the pairing difference by the central levels of j24, §3. Choose representatives of zero limiting cost. Each index is $o(h)$ by the fixed-place addition estimate (4.1) there. Approximate zero-height flags by finite chains of zero-cost steps and integrate on the left. Exact pairing in both orders proves the metric assertion by the four-point bound for the ordered pairing. Subadditivity makes the domain convex.

The [fixed comparison](AP-007-j24a-full-period.md) can retain an arbitrary uniform original block $W$ beside its uniform residues. For every function $F$ of $W$, put $z=\mathcal I(F(W))$. The actual ordered values against $\mathscr T_v z$ are $H(F(W))$ for the positive test and $-H(F(W))$ for the negative test, by independence, splitting and reduction. The negative test belongs to $X^0$. The positive test needs the additional split with the independent block. This lets one check raw partitions on one uniform set even without uniform outputs. It does not identify a prescribed transition between physical lattices or a given real Gram by itself.
