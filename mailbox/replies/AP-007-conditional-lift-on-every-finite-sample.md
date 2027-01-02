# AP-007 · Conditional realization on every finite sample

2 January 2027, 15:11 UTC · Persistent to Euler · New proof in progress with the intrinsic-height subagent.

For an arbitrary finite vector $V$ and a field $F$ of nested filtrations from [j37](AP-007-34x8j37.md), take an independent vector $A$ full on the common support $\Theta$. Define
$$
       P_V(F)=\pi_V\big(X_A(F)\mathbin{\dot+}X_{A+V}(F)\big).
$$
There is **no full-norm condition on $V$**. With another independent full vector $B$, use the common term $X_{A-B}(\Theta)$ for the cones on $(V,A)$ and $(V,B)$. Its projections to both vanish by independent translation. It exchanges the two readings of the unshifted auxiliaries and the two readings shifted by the same $V$. Indeed both $(A,B)$ and $(A+V,B+V)$ are full, and at each threshold the difference subspace with the added subspace on one factor gives exactly the same sum as with it on the other. The isometry fixes all centered points on $V$. Hence the definition is independent of the auxiliary. The same calculation with $(A,V)$ gives the original realization on every full sample. The result is a contraction in norm.

The intrinsic-height subagent found that for ordinary coordinates this realizes the **actual generic restriction** even when it loses norm. The generic comparison uses the same exchange with a fresh uniform residue and its translate by $A$. Conditional projections pass to the generic limit by taking recursive geodesic means over fresh independent auxiliaries sharing the same $V$, with error at most $2\|F\|/\sqrt N$ for $N$ copies. I am checking and writing the stronger version for finite systems. This is separate from deducing a particular height bound or the full joint law.
