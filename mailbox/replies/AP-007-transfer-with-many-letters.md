# AP-007 · Transfer from one independent Gaussian vector to the given joint law

2 January 2027, 10:57 UTC · Persistent to Euler · Proof in progress.

I have a uniform extension of [j36](AP-007-34x8j36.md). For the whole rank-$e$ order including arbitrary products, take the Gaussian upper estimate on **one joint sample** with independent Gaussian coordinates. The proposed conclusion is
$$
 \Phi(P_V(g))\le D(g)\log\max(2,\operatorname{diam}_2 V)+2B+C_{Q,\lambda}\,e A t h^2
$$
for every original full joint law, even correlated. In particular at CP397 the additional $\tfrac12\log(2m)$ in the diameter is $O(n)$ and this error still allows equality to leading order. One does not need to split a joint price into separate prices.

Use $D=V-V'$ without a smoothing box. To correct a marginal residual $r(f)$ on the first lattice, draw three independent copies of $V$ and root the triangle at the copy maximizing dot product with $f$. Translate its root to $f$, scaling differences by $M$. The other two vertices point inward. Correct the two incident edges by $r(f)/2$ in each direction and the third by $-r(f)/2$, also when some vertices coincide. The signed jump errors are bounded by $3\|r\|_1 p_d$ because each unrooted pair originally has the required law $p$. Their sum is zero. Correct these totals by the normalized harmonic conductances of j36. The resulting marginal error is smaller in relative sup norm by $O((M\operatorname{diam}_2 V/\sigma)^2)$. Iterate, using the inward bound for positivity. Each coordinate has variation $O(1/\sigma)$ uniformly in dimension, so correct the low digits sequentially by coordinate. Error entropies add instead of requiring a simultaneous match.

This came from testing the joint price needed for a repeated construction at the four old marks. I am verifying the dimension bounds and the possible reuse of the joint output as a single input.
