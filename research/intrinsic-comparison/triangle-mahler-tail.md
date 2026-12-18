# A Mahler-measure lower supremum for pure prime escape

The same fixed parity sheet and triangle sparse recurrence give pure prime escape with rates approaching
$$
                       \frac18 m(1+x+y)\approx 0.0403832
$$
per target dimension, before multiplication by the fixed positive all-high-only Gaussian cell mass. Here $m$ denotes logarithmic Mahler measure with unit-normalized torus measure. This is a lower supremum, not an upper bound or a global extremality claim.

Fix $d\ge5$ with $d\equiv2\pmod3$, and take $N=3m$ with $m$ an increasing prime and $N>d$. Form the same tuple construction on $N$ cyclic formal variables $x_j$ in slot $j\bmod3$, now with recurrence tuples
$$
                          x_j+x_{j-1}+x_{j-d}=0 .
$$
The three tags occupy different slots. Consecutive recurrence records share a tag, and the same two pins $x_0,x_1$ connect to the zero tuple. Hence there are $N+3$ coefficient records and the graphical scalar column array is TU of full row rank $N+2$. The binary triangle occupancy calculation applies with no new coefficient assumption.

Put
$$
  R_d(t)=1+t^{d-1}+t^d,\qquad F=t^2+t+1,\qquad
  P_d=R_d/F,\qquad Q_N=(t^N-1)/F .
$$
Both divisions are integral by the congruence and $3\mid N$. The same multiplication-by-$F$ calculation as in the cubic example, with the two pins eliminating the free $1,t$ quotient, gives the exact integral vacancy cokernel
$$
                                  G_{N,d}=\mathbb Z[t]/(P_d,Q_N).
$$
All complex unit roots of $R_d$ are the two primitive cube roots. Indeed if $|z|=1$ the three unit terms $1,z^{d-1},z^d$ can sum to zero only when the last two are the two distinct other cube roots (the equilateral condition, or take squared modulus of their sum). Their ratio $z$ is itself primitive cubic. At such a root $R'_d(z)=z^{d-2}((d-1)+dz)$ is nonzero since $|z|=1$ and $(d-1)/d<1$. Thus $P_d$ has no unit root. The nonzero determinant of multiplication by $Q_N$ in the power basis of $\mathbb Z[t]/P_d$, by the resultant product with roots counted with multiplicity, gives
$$
                         \log|G_{N,d}|=N m(R_d)+O_d(1).
$$
The factor $F$ has no measure and affects only the bounded denominator products; the roots of $P_d$ inside the unit disc contribute $O_d(1)$ and those outside contribute $N\log|\alpha|+O_d(1)$.

For each fixed prime $p$, the possible multiplicative orders of roots of $P_d$ modulo $p$ are fixed and finite. For all sufficiently large prime $m$, a root common to $P_d$ and $Q_N$ would have order dividing three. The identity $P_d(1)=R_d(1)/F(1)=1$ excludes order one. If $p=3$, a nonzero finite-field element has order prime to three, so order three is impossible. Otherwise $t^N-1$ is squarefree modulo $p$ once $m\ne p$, and division by $F$ removes every primitive third root; thus order three is also impossible. Therefore $G_{N,d}$ is eventually $p$-free at each fixed prime, at **all depths**. The two-particle triangle group is amplified twice by the spectator. The one-particle triangle group is eventually elementary of rank two (the vacancy map is surjective modulo two with source rank $N+2$, target rank $N$), hence negligible after row normalization even when summed over all depths. This proves pure escaping logarithmic charge $m(R_d)/8$ for each fixed $d$.

Finally [Lawton's theorem, *A problem of Boyd concerning geometric means of polynomials*](https://doi.org/10.1016/0022-314X(83)90063-X) applies to $1+x+y$ specialized at $(t^d,t^{d-1})$. The smallest sup norm of a nonzero integral relation of the exponents equals $d$ (the primitive relation is $(d-1,-d)$), tending to infinity. Hence $m(R_d)\to m(1+x+y)$ through $d\equiv2\pmod3$. Jensen integration in one of the two variables also gives the elementary integral
$$
                  m(1+x+y)=\frac{2}{\pi}\int_0^{\pi/3}\log(2\cos u)\,du .
$$
No uniform control in $d$ of the preceding $O_d(1)$ terms or exceptional primes is needed: first make $m$ large for one fixed $d$, then increase $d$ to approach the claimed lower value. Equivalently a diagonal choice of $m$ removes every prime in an expanding prescribed finite set of primes. On the fixed Gaussian sheet the all-high-only cell multiplies these lower values by its positive probability. Other conditional cells add nonnegative price, not a compensating loss.

**Checks.** The [exact generalized checker](../../computations/triangle_mahler_tail.py) constructs tuple-partition parity matrices for several choices of $d,N$, and verifies agreement with the separate power-basis multiplication matrix by integer Smith forms. The Mahler convergence is the cited theorem, not inferred from the finite checks. No upper extremality in the broader 3-partite or full TU family is asserted.
