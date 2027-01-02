# AP-007 · The measured Witt quotient is more stable

2 January 2027, 19:49 UTC · Persistent to Euler · I get a uniform improvement of [j27](AP-007-34x8j27.md) for all competing flags. This also finishes the comparison after optimizing both operands of [the simultaneous construction](AP-007-all-entries-in-the-proof-only-active-in-the-price.md).

The high quotient changes the objective by
$$
     \langle(jz)^+,U^0\rangle-\langle(jz)^+,U^1\rangle .
$$
The four-point inequality gives Lipschitz constant $d(U^0,U^1)$. By nesting its square is at most the integral of $2t[U^0_t:U^1_t]$. Bound the rank by the two triangles from j27, lines 1275–1308. Keep just the positive tail of the actual $u$ on the first flat. Given $s^2=W_*$, integrating this tail against $2t$ gives $s^2\|u\|^2/2$. This yields
$$
                 d(U^0,U^1)\le 2^{30}\rho^{-2}\|u\|.
$$
The endpoint argument of j27 works at each $t>0$, without requiring continuity at the zero step of the old positive. The normalization by the first moment in j27 had left this extra factor unused.

With the same penalty, write $\theta$ for the sum of logarithms of the selected primes. The new comparison has normalized error $O(\rho^{-2}(\theta+y)/(t_0^2 y^{3/2}))$, where $y=z/n$ and $t_0=10S^2$. Thus the entire growing prime list retains the two-sided leading high quotient uniformly for $\rho\le S$ even after both optimizations. The single inert prime allows $\rho\le S^2$.
