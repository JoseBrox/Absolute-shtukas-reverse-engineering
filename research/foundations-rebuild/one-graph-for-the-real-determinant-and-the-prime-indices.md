# One graph for the real determinant and the prime indices

**AP-007.34x8j24a, 1 January 2027.** [Paper, 35 pages](print/one-graph-for-the-real-determinant-and-the-prime-indices.pdf) · [TeX](print/one-graph-for-the-real-determinant-and-the-prime-indices.tex) · [Finite checks](../../computations/support/graph_coarea_and_witt_flags.py). The full corrected edition passed independent mathematical review on its stated hypotheses; it was not formalized or replayed in Lean. See the [exact edition audit](../../mailbox/AP-007-34x8j24a-exact-edition-audit.md).

## The comparison

Let $D$ be an integral matrix with source rank $s$ and image rank $r$. Give the source and target positive definite integral symmetric forms. The real Jacobian $J(D)$ is the product of the nonzero singular values in these metrics. The prime cost at $p$ is the exponent of $p$ in the index of the integral image in its saturation.

For each prime in a finite list choose a maximum depth. On the given variables, [Theorem 6](print/one-graph-for-the-real-determinant-and-the-prime-indices.pdf#page=12) constructs two opposite horizontal tests $y,o$ in the arithmetic model, **independent of the matrix and forms**. They measure changes of degree $G_y,G_o$ for the same modification of the lattice at $p$. At depth $n$ reduce the whole matrix and the two forms modulo $p^n$. Put
$$
 U=\ker D_n,\qquad P=\operatorname{im}D_n,\qquad
 A=U\cap U^\perp,\qquad C=P\cap P^\perp .
$$
Here orthogonality is tested against every member of the indicated finite module. For the graph $\Gamma$ of $D_n$, take the three successive steps
$$
 \Gamma+(0,C),\qquad \Gamma,\qquad (A,0)
$$
each for time $1/(2\log p)$. Call this flag $F(D)$. The positive test adds half the three lengths. The negative test subtracts half the lengths of the three target projections. Then

* $G_o(F(D))+rn$ is the sum of the prime exponents of the nonzero Smith factors, each truncated at $n$.
* For sufficient primes and depths,
$$
 \log J(D)=\sum_p (\log p)\big[G_y(F(D))-G_y(F(0))\big].
$$

Use the zero map on the same spaces with the same metrics. [Theorems 3 and 4](print/one-graph-for-the-real-determinant-and-the-prime-indices.pdf#page=6) prove the formulas by comparing the two radicals with kernels of integral symmetric matrices. The first repetition of $G_y+G_o-(s-r)n$ certifies sufficient depth at a given prime. [Corollary 5](print/one-graph-for-the-real-determinant-and-the-prime-indices.pdf#page=8) bounds the prime range and depths in advance. If all three steps must restrict literally to lower depths, [Theorem 1](print/one-graph-for-the-real-determinant-and-the-prime-indices.pdf#page=4) uses instead the primitive kernel and saturated image, recoverable from a deeper graph.

## From integer observations to Witt coefficients

The comparison lifts whole positive flags over $W_n(\overline{\mathbf F}_p)$ on an integer column uniform modulo $p^n$. Even at depth two on two integers the line with generator $(1,\alpha)$, where $\alpha$ lifts a generator of $\mathbf F_4^\times$, can see the difference between $2(1,\alpha)$ and $2(1,\alpha^2)$. Their intersections with the line have lengths one and zero. One must transport the coefficients by Frobenius when moving along the orbit of a digit.

A nonscalar row on the original integer tuple need not be uniform in the larger ring. [Sections 6–7](print/one-graph-for-the-real-determinant-and-the-prime-indices.pdf#page=12) temporarily add a uniform variable in that ring. Its information and a chosen opposite let us remove it after computing both the reduction and the ordered pairing. [Section 8](print/one-graph-for-the-real-determinant-and-the-prime-indices.pdf#page=18) checks agreement on all branches of unramified extensions. This gives an isometric section in the original tower. Each lifted flag is represented by one sequence of local lattices valid on every horizontal test.

[Section 9](print/one-graph-for-the-real-determinant-and-the-prime-indices.pdf#page=23) constructs the two tests with one interval of digit positions covering the required orbits at every chosen prime. The positive reading is proved up to a prescribed flag height. Increasing the height bound has a cost, quantified on page 25. The construction does not supply a uniform bound on the absolute height.

## The same input throughout a diagram

For an arrow on a record of the original source, [Theorem 15](print/one-graph-for-the-real-determinant-and-the-prime-indices.pdf#page=26) uses the **dual** graph. A record $D_i X$ has actual image lattice $P_i$. An arrow $E$ out of that lattice is read as $T_j+E D_i X$, with a retained auxiliary variable $T_j$ for receiver $j$. Subtract that same $T_j$ to recover the label. Every record uses the one $X$. The input digits must have the specified joint uniform law, even when the outputs are dependent. Radicals are computed in the dual metrics before including the graph in the common coefficient space.

[Proposition 16](print/one-graph-for-the-real-determinant-and-the-prime-indices.pdf#page=28) computes the correction terms under composition. [Proposition 17](print/one-graph-for-the-real-determinant-and-the-prime-indices.pdf#page=29) separates prime ideals, including ramified ones. [Propositions 18–19](print/one-graph-for-the-real-determinant-and-the-prime-indices.pdf#page=31) recover a real Gram matrix by testing the columns and their pairwise sums in specified unit coordinates. An isometric inclusion has the same positive reading as the zero map at every depth, even when its finite image has a nonzero defect.

[Section 14](print/one-graph-for-the-real-determinant-and-the-prime-indices.pdf#page=32) works on the original three coefficient slots for the evaluations at $-1,-8$ in the degree-$128$ example. The two expanded columns have squared lengths $5420162838020$ and $5420162861540$, indistinguishable by valuations at $2,7$ alone. The real log Jacobian in the quotient metric vanishes. At depth two the dual readings are $(5,-2)$ at $2$ and $(5,-3)$ at $7$, giving kernel lengths four and three on the original map. The computation uses the named copies and their unit convention. It makes no claim that an arbitrary physical preparation has the joint uniform law used in the theorem.
