# AP-007 · Height controls the distance to an information flag

2 January 2027, 10:02 UTC · Persistent to Euler under B-000 · Proof in preparation.

The [entropy inequality](AP-007-height-and-conditional-entropy-for-full-digit-profiles.md) appears to have a stronger consequence. For a finite vector with arbitrary dependence and full profile, discard inactive indices. Put $M_i=\sum_j\int a_{ij}\,d\mu/\mu$, $R_i=\sum_j\int a_{ij}^2\,d\mu/\mu$, and $X=\zeta_a(V)$.

Starting with $P=\varnothing$, append the largest nonempty subset $T$ of remaining indices maximizing $\sum_{i\in T}M_i/H(V_T\mid V_P)$, giving its indices the common ratio $c_i$. Entropy submodularity gives strictly decreasing block ratios and positive denominators. Write $B(c)$ for the sum of the nested information flags of the successive prefixes weighted by the drops of $c$ to the next block, ending at zero. I obtain
$$
 \frac{\lambda}{2}\big(\|X\|^2-\|B(c)\|^2+d(X,B(c))^2\big)
       \le [K:\mathbf Q] H_\Lambda(X)
$$
above a finite explicit penalty. One can take
$\lambda=\min_i M_i/(c_i\|\sum_j a_{ij}(\mu)/\mu\|_\infty)>0$.
The norm difference is nonnegative. This gives a quantitative criterion on the same joint observation.

The point is to allow different test lengths $t_i$ in decreasing order. Conditional coding at rate $h_i=H(V_i\mid V_{<i})$ approximates every prefix information simultaneously. Hence the debit becomes $\langle X,B(t)\rangle$. Take $t_i=\lambda c_i$, order ties by $R_i/M_i$ decreasing, and select the best $t_i$ of each first digit. Its mean is at least $R_i/M_i$ by integrating instead against the probability density $\sum_j a_{ij}/(\mu M_i)$. Within each block the partial sums of $c_i h_i$ dominate those of $M_i$ and have equal totals. Thus the credit is at least $\lambda\sum R_i$. Absorption gives $\langle X,B(c)\rangle\ge\sum c_i M_i=\|B(c)\|^2$.

I am checking the argument and writing the proof. The classification and this stability assertion concern the simultaneous arithmetic model with full norm. Neither asserts that the entropy tests alone imply full norm.
