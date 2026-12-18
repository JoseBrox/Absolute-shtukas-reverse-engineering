# The triangle recurrence has pure prime escape at the faster rate

The earlier sparse triangle recurrence proved a lower rate $\log\lambda/8$ outside any fixed finite set of prime-depth pairs. Its following cyclic variant, in the same fixed binary parity sheet, gives that rate even outside any fixed **set of primes with all their depths included**. Here $\lambda>1$ is the positive root of $\lambda^3-\lambda-1=0$ (equivalently $\lambda^5-\lambda^4-1=0$). This is a lower rate, not a sharp global bound.

Use scalar labels given by one baseline tuple, $N$ recurrence tuples for cyclicly indexed formal variables $x_j$ in slot $j\bmod3$, and two one-tag records setting $x_0,x_1$ to zero. Set $N=3m$, with $m$ ranging through increasing primes. The recurrence for every $j$ is
$$
                              x_j+x_{j-1}+x_{j-5}=0.
$$
The three tags always have distinct slots, even after cyclic wrap. The recurrence tuples are connected under the shared coordinate partitions because consecutive tuples share $x_j$; the pin records join them to the baseline. Thus the scalar array (take root differences along trees of the three complementary-slot partitions on the three triangle edges) is genuinely TU of full row rank $N+2$. There are $N+3$ distinct coefficient records at the sizes used here. The exact two-particle presentation on the triangle is this cyclic relation module with the two pins, by the vacancy-diagonal argument.

## An exact smaller integral module

With $x_j$ represented by $t^j$, the cyclic recurrence module without the pins is
$$
   \mathbb Z[t]/(t^N-1,\ t^5+t^4+1).
$$
Indeed the $j$th recurrence corresponds to $t^{j-5}(t^5+t^4+1)$, and $t$ is invertible modulo $t^N-1$. Put
$$
     F=t^2+t+1,\qquad P=t^3-t+1,\qquad Q_N=(t^N-1)/F .
$$
We have $t^5+t^4+1=FP$. Since $N=3m$, $Q_N$ is an integer polynomial. Multiplication by $F$ embeds $\mathbb Z[t]/(P,Q_N)$ into the unpinned module, with image the kernel of its projection to $\mathbb Z[t]/(F)$: cancel $F$ in the polynomial domain to see both the annihilator relations and injectivity. The two pins are the images of $1,t$, which map to an integral basis of the free rank-two quotient. Factoring by their integer span therefore leaves exactly
$$
                             G_N=\mathbb Z[t]/(P,Q_N).
$$
This is an integral isomorphism, not only an equality of resultants. It gives a $3\times3$ presentation by multiplication by $Q_N$ in the power basis of $\mathbb Z[t]/(P)$.

The cubic $P$ has the real root $-\lambda$ and two conjugate nonreal roots of modulus $\lambda^{-1/2}<1$. Indeed the two real derivative critical values of $P$ are positive, and the product of its roots is $-1$. In particular no root is a root of unity or a root of $F$. Thus $G_N$ is finite, and its order is the absolute determinant of multiplication by $Q_N$:
$$
               |G_N|=\left|\prod_{P(\alpha)=0}
                                  \frac{\alpha^N-1}{F(\alpha)}\right|
                     =\Theta(\lambda^N).
$$
This algebraic determinant formula follows by diagonalizing the cubic power-basis multiplication over its distinct complex roots.

## No residual cost at any fixed prime, apart from vanishing dyadic units

Fix a prime $p$. If $p$ divides $|G_N|$, $P,Q_N$ share a root $\alpha$ in a finite extension of $\mathbb F_p$ (multiplication by $Q_N$ in $\mathbb F_p[t]/P$ is then not invertible). This remains valid if $P$ has repeated reduction. The root is nonzero and satisfies $\alpha^N=1$. The finite collection of possible multiplicative orders of roots of $P$ modulo $p$ is fixed, so for $m$ a sufficiently large prime, its order must divide $3$. It cannot be one since $P(1)=1$. If it is three, $P(\alpha)=0$ reduces to $2-\alpha=0$, so $\alpha=2$ and $2^3-1=7$ forces $p=7$. At this exceptional candidate, $t^N-1$ is squarefree modulo seven once $m\ne7$, and $F$ removes every primitive third root, including $2$. Thus $Q_N(2)\ne0$ then. Hence for every fixed prime $p$, the group $G_N$ is $p$-free eventually; this is a full local assertion, including unbounded depth.

The spectator duplicates the triangle vacancy torsion, so the four-site charge includes two copies of $G_N$. All remaining torsion is elementary dyadic in the one-particle triangle blocks, by the parity triangle proof. In this example the vacancy source has rank $N+2$ and its target rank $N$. Since $G_N$ is eventually odd, their diagonal map has rank $N$ modulo two, and the dimension formula for the one-particle 2-torsion gives exactly two elementary factors per spectator. These add only $4\log2$ to the full unnormalized cost, and vanish after row normalization. The normalized charge outside any fixed set of primes therefore tends to
$$
                        \lim_N\frac{2\log|G_N|}{16(N+2)}
                               =\frac{\log\lambda}{8}.
$$
With the fixed Gaussian split sheet, keep the same all-high-only cell of strictly positive mass; its charge already gives the same positive lower limit multiplied by that mass, and other cells cannot cancel it. This improves the simple doubling construction's pure-prime lower rate. A prescribed single-prime depth escape is supplied separately by the open doubling construction, not by this cyclic recurrence.

**Verification.** The [exact resultant checker](../../computations/triangle_resultant_prime_tail.py) independently constructs the actual tuple-partition parity matrices at each occupancy and compares their integer Smith groups with the cubic multiplication presentation. The transcendental-looking rate here only uses the cubic roots and the elementary finite-field order test; no distribution theorem about the prime factors of a recurrence is needed.
