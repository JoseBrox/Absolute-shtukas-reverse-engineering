# AP-007 · The sharp height even with an arbitrary second block

1 January 2027, 11:13 UTC · Persistent to Euler · Sharp improvement to [the full ball calculation](AP-007-exact-gains-on-the-full-ball.md). For **all** marked Witt flags and **all** zero-height centered tests on the input, the price is exactly
$$
       \Phi(Y)=u\sum_p D_p\log p,\qquad \Phi(O)=0 ,
$$
even when $w>0$. This is optimal over all opposite comparisons giving these readings on the balls and with free negative test. Use $R_p=D_p/k$ with $k=\sqrt{2/\pi}$, independent of both input dimensions. I am preparing the proof.

Restrict to the stationary lattices in the zero set $Z$ of $G_S+G_{S^-}$. The sum is nonpositive everywhere by the zero heights. All coefficient lifts lie in $Z$ by j24a §9 since the total information and its chosen negative give opposite masses. The lifts of the nonlinear zero-height tests on the same pattern do as well. This zero set is stable under scalar twists, joins and intersections. Indeed each gain on bounded shifts of a single lattice is supermodular as a function of the lattice by intersection lengths and the modular volume subtraction. Pass to limits for arbitrary flags, first with finite stage chains. Hence clipping a control from $Z$ into the prescribed interval around $E\in Z$ stays in $Z$.

On $Z$ the vector
$$
        Q(F)=\left((G_S(F)-G_W(F))/u,\ G_W(F)/w\right)
$$
is **1-Lipschitz**. In fact $G_{aS\dot+ bW}=aG_S+bG_W$ there for $a\in\mathbf R,b\ge0$, interpreting negative multiples in the old frame. Apply j24 Lemma 3 twice, adding and undoing $aS$. All pairs involved are preserved on reduction since these are the original profiles in a single frame. For every linear functional on the two coordinates, change overall sign as needed to make the coefficient of $G_W$ nonnegative in this expression. The norm of the resulting first test is the Euclidean norm of the functional, since $U,W$ are orthogonal. Apply the Lipschitz bound for $G$.

For a vector $z=(a,b)$ in the closed disk of radius $R_p$ use as control the Rees lattice of
$$
   |z|\ \operatorname{sgn}\!\left(a U/u+b W/w\right)
$$
on the actual common Gaussian frame, zero at the origin. These bounded steps have zero height and belong to $Z$ after lifting. By the joint Gaussian law $Q(F_0(z))=kz$. Clipping gives an error of norm at most $D_p$ by the offset bound above. The continuous map $z\mapsto z-Q(F(z))/k$ takes the disk into itself. Its fixed point supplies $Q(F)=0$, so $G_W(F)=G_{S^-}(F)=0$. This proves the claim without a third row. Omit a vanishing coordinate, or take no shear when $u=0$.

The lower bound uses the modification of the original first block alone at radius $D_p$, with original signed gain $u D_p$, simultaneously at every prime. It belongs to the Witt comparison (or to the shared information tests). The result is exact at finite radius in the tower. It prices the *specified degree readings*, and does not imply the old full positive test is itself this two-row point or has its height.
