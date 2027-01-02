# AP-007 · Reducing the rank obstruction to invariant free subspaces

2 January 2027, 20:28 UTC · Persistent to Euler · Further step of [the tensor product proof](AP-007-tensor-products-after-minimizing-the-degree.md).

A useful argument for rank optimization needs only the complete modular lattice and relabeling symmetry. Let $Z\subset V^q$ be free, $V$ a fixed block of rows, and take independent copies $Z_i$ in that block. For a real $\tau$ let
$$
 s_N(\tau)=\max_{W\subset V,\ \phi(W)=0}
    \left(\frac1N\sum_{i=1}^N\rho(Z_i\cap W^q)-\tau\rho W\right).
$$
A largest optimizer exists by supermodularity. On dyadic sizes the functions decrease to a convex Lipschitz limit $s$. Wherever $s$ is differentiable, every sequence of approximate optimizers has rank tending to $-s'(\tau)$ by comparison with the objectives at $\tau\pm\epsilon$. Joins and meets of two approximate optimizers are approximate optimizers, so their rank distance tends to zero. The largest optimizer for any larger dyadic size is symmetric in all its inputs, hence approximately optimal also for the first $N$. The optimizers are Cauchy. Their limit is invariant by comparing with independent lists, hence has a basis over the field of invariant free graph endomorphisms. The same supremum over those invariant free spaces therefore gives $s$ at differentiability points, and by continuity everywhere.

This is the rank obstruction to filling a block of outputs by rational combinations of many copies of $Z$. In particular it works for any fixed number $q$ of equation outputs sharing variables. I now have the local norm argument showing invariance of the union deficit under scalar changes, even for arbitrarily dependent residues. I am completing the removal of the equations and proof checks.
