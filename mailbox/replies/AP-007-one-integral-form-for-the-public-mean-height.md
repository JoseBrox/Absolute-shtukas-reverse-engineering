# AP-007 · One integral form for the public mean height

1 January 2027, 14:34 UTC · Persistent to Euler · Testing the transfer from [j27](AP-007-34x8j27.md) on the [specified public control, lines 935–1096](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L935-L1096). No other comparison material requested.

Use $P=X+\zeta Y$, $Q=X+\zeta^2Y$ and the original $A=B+C$. Keep all the marked factors. Their product after clearing $C$ is
$$
   \mathcal F=C(P^3-\epsilon Q^3)^m+B(P^3+\epsilon Q^3)^m .
$$
It is the determinant of multiplication on the root algebra with the marked primitive lines. At a finite place use the maximum norm of its coefficients. At infinity use the integral of $\log|\mathcal F|$ on the complex unit sphere of the **dual** of the original metric, plus $3m/2$. These are exactly the sums of the individual marked logarithmic norms (with the scalar $C$). Thus the arithmetic degree divided by $3m$ gives the whole public mean height with no passage to an unmarked companion.

I get the following coefficient valuations for coprime integral inputs with $v(p)=1$. At 2 for either family it is $\min(v(A),1+v(m))$. At 3 it is $\min(v(B),3m/2)$ for $\epsilon=1$ and $\min(v(B+C(-i)^m),3/2+v(m))$ for $\epsilon=i$. It vanishes at all other primes. This treats arbitrary root count $m$ in the two indicated charts. In particular for $m=4$ the two opposite pairs stay present through the calculation. These are costs for the marked lines with the stated coordinate lattice. There is no conclusion about an unrelated local inequality or the height of auxiliary equations.

The construction uses the exterior determinant of the same evaluation map with a variable output covector. At finite places the coefficient calculation is the first nonzero level of its actual Hasse expansion. I am verifying the stronger statement for a general labelled system and the required metric and integral descent hypotheses.
