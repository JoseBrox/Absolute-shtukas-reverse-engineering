# A simultaneous tensor consequence of the Euler lattice bound

This is a deduction conditional on [V] Theorem 11.5, independent of [V]'s proof of that theorem. The linear algebra after the first step is unconditional. Use the same ample error on a smooth projective pair or the given big error on a proper pair. For simplicity use Hermitian metrics, model finite lattices and their induced tensor and determinant metrics. The fixed-rank determinant height comparisons of [V] Lemma 10.3 hold for these metrics, changing the constant by $O(1)$ independent of the plane and its field of definition. All arithmetic degrees are normalized by the absolute field degree.

At a point $x$ outside the asserted exceptional set with minimal field $F$, write $E=\Omega^1(\log D)|_x$ of rank $d>0$. At each good $w|p$ set

$$
E_w^\theta=\ker(E_w^0\stackrel{\theta_w}{\longrightarrow}O_w/p O_w).
$$

Keep all other lattices and the archimedean metrics unchanged. Here $\theta_w$ is the normalized Euler functional of [V] (10.1). On a finite extension $F'/F$ pull back these lattices, including at the wildly ramified places. A subspace $U\subset E_{F'}$ receives the saturated lattice in each bundle. Its degree for the modified bundle equals

$$
\widehat{\deg}_{E^\theta} U
             =\widehat{\deg}_{E} U-E(x,U).
$$

The equality holds because kernel restriction at $u|w$ changes the lattice by exactly the length of the image in $O_u/pO_u$, the summand in [V] (11.1). Thus Theorem 11.5 bounds every partial sum of the Hermitian Harder–Narasimhan polygon of $E^\theta$ by $B=\epsilon h_A(x)+C$. We may take $B\ge0$ after enlarging $C$ and the exception by a fixed big-divisor lower-bound locus.

Let $m\ge1$, let $V\subset E_{F'}^{\otimes m}$ be a $\mathrm{GL}(E)$-stable subspace with induced lattices and metrics, and let $W\subset V$ be any $t$-dimensional subspace. Write $c_t(V)$ for the sum of the $t$ largest exponents of $\operatorname{diag}(z,1,\ldots,1)$ on $V$, with multiplicity. Define the actual lattice loss

$$
\mathcal E_m(x,W)=\frac{1}{[F':\mathbf Q]}
  \sum_u\log Nu\cdot
 \operatorname{length}_{O_u}
  \frac{W_u\cap(E_u^0)^{\otimes m}}{W_u\cap(E_u^\theta)^{\otimes m}} .
$$

The sum is at finite places and independent of the choice of $F'$ by flatness of local scalar extension and residue degrees. The following bounds then hold simultaneously, with no new exceptional subset as $m,V,t,W,F'$ vary:

$$
\begin{split}
        \widehat{\deg}_{E^{\otimes m}} W
                    &\le \mathcal E_m(x,W)+c_t(V)\,B+\tfrac{tm}{2}\log d, \\
        \mathcal E_m(x,W)&\le c_t(V)\,E(x,E)
                           \le c_t(V)\big(N_D^{(1)}(x;F)+d_F\big).
 \end{split}                                                    \tag{T}
$$

In the last inequality take good primes outside the fixed omissions and with compatible model and support, or absorb a fixed change of omissions into the constant term.

Here is the arithmetic filtration proof. Write $\gamma_1\ge\cdots\ge\gamma_d$ for the successive slopes of $E^\theta$, repeated according to rank. Filter the tensor power by the sum of the slopes in the tensor filtration of the Harder–Narasimhan flag, with larger sums entering first. Local orthogonal splittings at infinity and integral splittings at each finite prime identify the successive graded pieces isometrically with orthogonal sums of tensor products of the graded factors. For a piece of weight $a$ the maximal slope is at most $a+(m/2)\log d$ by Gaudron–Rémond, *Minima, pentes et algèbre tensorielle*, Cor.1.4(2), applied to the individual tensor products of the semistable factors. For orthogonal sums, project a filtered subspace successively to summands. The quotient norm dominates the induced norm on the image and saturation of that image increases degree, so no additional correction is needed. The same argument applies to the induced filtration of $W$.

In a field basis adapted to the flag, $V$ decomposes into diagonal weight spaces of weights $\lambda=(\lambda_1,\ldots,\lambda_d)$ with $\lambda_i\ge0$ and $\sum\lambda_i=m$. The ranks in the induced filtration are exactly their multiplicities grouped by $\lambda\cdot\gamma$. Thus

$$
\widehat{\deg}_{(E^\theta)^{\otimes m}}W\le
     \sum_{\lambda\text{ in top }t}\lambda\cdot\gamma+\tfrac{tm}{2}\log d .
$$

For any selection write $u_i=\sum\lambda_i$ and sort these sums decreasingly as $u_i^*$, which can only increase the pairing with decreasing $\gamma$. The partial sums of $\gamma$ are bounded by $B$. Setting $u^*_{d+1}=0$ gives

$$
\sum_i u_i\gamma_i\le\sum_i(u_i^*-u_{i+1}^*)\sum_{j\le i}\gamma_j
                \le B\,u_1^*\le B\,c_t(V).
$$

For the last inequality use invariance under permutations. This proves the first inequality of (T) after restoring the original tensor lattice.

At $u|w$ choose a basis for $E_u^0$ in which $E^\theta_u$ is obtained by multiplying exactly the first basis element by $\varpi^{a_u}$, where $a_u$ is the length of the scalar-extended Euler image, possibly zero. The normal weight decomposition on the tensor power is an integral direct sum in the coordinate tensor basis. The induced lattices on $V$ decompose as well: the projection of a tensor in $V$ to each weight remains in $V$ since the field representation is invariant, and each coordinate weight projection is integral. Thus the restrictions to $V$ have relative elementary exponents $a_u$ times the weights of $V$. For any rank-$t$ saturated subspace the sum of its losses is at most the sum of the $t$ largest such exponents. Indeed if the exponents are $b_1\ge\cdots\ge b_R\ge0$, the image of the subspace lattice in the quotient of the two ambient lattices is a submodule generated by at most $t$ elements. Its length is at most $\sum_j \min(t,\#\{i:b_i\ge j\})=\sum_{i\le t}b_i$, by applying the $j$th socle layers to the embedding. This proves the second bound after summation and [V] Lemma 11.3. Finally $c_t(V)\ge tm/d$ since the mean of the normal weights is $m/d$. Thus $d\log d/2$ can be absorbed in one constant after dividing by $c_t(V)$.

The actual lattice loss in (T) improves the coarser normal-weight bound whenever the tensor plane misses part of the one normal direction. It is the relevant quantity for simultaneous tensor comparisons. The arithmetic operation is an elementary modification of the original adelic lattice at each good prime. The given local Frobenius model realizes its specialized elementary divisors by multiplying each modified coordinate by the indicated power of the local parameter. This last assertion concerns specialized lattices, without claiming a canonical lift of the subspace through every chosen local Frobenius chart.
