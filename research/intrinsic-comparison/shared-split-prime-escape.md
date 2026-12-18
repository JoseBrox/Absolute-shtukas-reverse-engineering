# Fixed mixed Gaussian readings can miss an order-one summed prime charge

**Conclusion.** Two adjacent shared coordinate splits can have the same exact rational two-flag law, Gaussian marginal and mixed pair limits, the same per-frame arithmetic in the restricted model, and asymptotically identical every-fixed-prime, every-fixed-depth readings, yet have different limiting logarithmic Smith costs for one **fixed** mixed raw map. This can happen either through primes escaping to infinity, or through unbounded depth at the single prime two. The embeddings of the split flags have uniformly bounded operator norms. Conversely those bounded norms do give a uniform **upper bound** on the total raw cost in the concrete shared-graph model. These facts concern actual finite lattices and their limits, not arbitrary regrading of the finite-price comparison theorem.

## Two primitive half flags on one shared register

Let $H_N=\mathbb Z^N\oplus\mathbb Z^N$ and $\Gamma(T)=\{(x,Tx):x\in\mathbb Z^N\}$ for an integer matrix $T$. This is primitive with the common free complement $0\oplus\mathbb Z^N$. Its binary flag has score $+1$ on the graph and $-1$ on this complement. Our two high steps are $\Gamma(2I)$ and $\Gamma(T)$, and we compare two versions of the second one, $T$ and $T'$. The mixed raw map is always the same one-row scalar sum with two columns $[1,1]$. Its restriction to the two high steps, in their indicated bases, has matrix
$$
                    \begin{pmatrix} I&I\\2I&T\end{pmatrix}.
$$
By integral column and row subtraction its nonzero elementary divisors are the $N$ unit pivots of $I$ together with the elementary divisors of $2I-T$.

Write $S_N e_j=e_{j+1}$ for $j<N$. For *prime escape* take $T=S_N$ with $S_Ne_N=e_1$, the cyclic shift, and put $T'=T+2e_Ne_N^*$. For *depth escape* take instead $T=S_N$ with $S_Ne_N=0$, the nilpotent shift, and put $T'=T+(2e_N+e_1)e_N^*$. In both variants the first $N-1$ columns of $2I-T$ are $2e_j-e_{j+1}$. On rows $2,\ldots,N$ they have a unit triangular minor. The determinant of the whole block has absolute value $M_N=2^N-1$ in the cyclic case and $M_N=2^N$ in the nilpotent case: in the first case the cycle has characteristic polynomial $x^N-1$, and in the second case the matrix is triangular. Thus the cokernel is the cyclic group $\mathbb Z/M_N$. In both versions for $T'$ the last column of $2I-T'$ is $-e_1$, so the same triangular minor gives determinant a unit. Its cokernel is zero.

The sizes, score labels and ambient lattice are the same in the comparison. The embeddings and their indicated adapted unimodular bases have operator norm bounded independently of $N$: the shift norms are at most one, and the correcting rank-one columns have bounded norm. The high steps $\Gamma(T),\Gamma(T')$ have intersection of codimension one in each, since $T'-T$ has rank one. Over $\mathbb Q$ the two flags being summed are opposite in **both** versions: their high steps are complementary by the nonzero determinants. Consequently their rational two-variable score coupling in either version is precisely $(\epsilon,-\epsilon)$ for a fair sign $\epsilon$, not merely an asymptotic approximation.

## Place these same flags in a mixed Gaussian split comparison

For the actual positive three-class marks of two adjacent coordinate edges, use the names $C(1,2)$ and $C(1,3)$ for this concrete restricted system. Keep the usual diagonal part of their scores, with independent standard normal bit registers $b_i$. Place the two binary graph flags on the **same** residual register $H_N$. With $W$ an independent half-normal scalar (distributed as $|Z|$ for standard normal $Z$), take scores
$$
 X_1=b_1+b_2/2+(W/2)\epsilon_1,
 \qquad
 X_2=b_1+b_3/2+(W/2)\epsilon_2.
$$
These are actual conditioned flags: fix the values of the scalar registers, then make a cut in the indicated graph basis. Use common finite scalar grids (weighted direct sums or equal-weight approximations), independent of $H_N$, followed by piecewise score evaluation in each scalar cell. Both models reuse exactly the same scalar grids. Since the rational binary coupling is opposite in both versions, $(W\epsilon_1,W\epsilon_2)$ has the Gaussian law $(Z,-Z)$ after taking the scalar grids to their limits. Therefore the complete mixed two-cut rational law is identical between versions and is bivariate Gaussian, with marginal variances $3/2$ and covariance $3/4$. This construction gives a concrete noncentral shared residual of the correct three-class variance on top of the usual bit coefficients. It is **not** a claim that its fine/merged quarter relations, mixed chains, or all other within-edge split comparisons are calibrated.

No matching contains both edges $12$ and $13$. In this restricted model, if all other marks in a single frame act trivially on the shared residual (or depend only on the active frame's single graph flag), then the comparison is even **exactly invisible in the arithmetic of that frame**. When the changed graph is active, the integral transvection $(x,y)\mapsto(x,y+(T'-T)x)$ carries its entire binary flag to the changed one and preserves the common low complement and all scalar labels. When only the other edge matters, no active flag changes. This assertion is for the specified shared split sector, not the full CP121-X frame containing independent prescribed singleton comparisons.

At threshold zero put $g_1=b_1+b_2/2$, $g_2=b_1+b_3/2$. In each scalar cell a cut is the whole $H_N$, its high graph, or zero. The high-only event is $|g_i|<W/2$, ignoring the null boundary. Put $w_N$ for the finite scalar mass on which **both** cuts are high only, tending to
$$
                   w=\Pr\!\left(\max_i |g_i|<W/2\right)>0 .
$$
The positivity follows, for example, on $W>1$, $|b_1|<1/4$, $|b_2|,|b_3|<1/2$. Outside the both-high cells the sum image is primitive in its saturation, since it is zero, full, or a single primitive graph. On a both-high cell its rational rank is $2N$ in both models, and it has just the cyclic charge already computed (zero charge in the $T'$ version). Thus the rank of this fixed map agrees exactly at each stage, and the **normalized logarithmic torsion cost difference** is
$$
                    \frac{w_N}{2N}\log M_N
                        \ \longrightarrow\ \frac w2\log2>0.          \tag{1}
$$

To see why every fixed local comparison nevertheless misses (1), normalize by the ambient rank and write $v_p$ for the prime valuation. The length deficit at depth $a$ for this map is exactly
$$
                  \frac{w_N}{2N}\min\{a,v_p(M_N)\}.
$$
Its $j$th normalized nonzero Smith layer is $\frac{w_N}{2N}\mathbf1_{j\le v_p(M_N)}$. Every fixed layer and depth tends to zero. More generally the two families' fixed-depth lengths on any fixed finite list of scalar operations on these marked cuts and unchanged independent marks have vanishing differences, by the common primitive intersection and the usual dimension-distance estimate: the changed step loses at most one rank on either side per scalar fiber; fixed sums/intersections/scalar (pre)images are Lipschitz in dimension distance, and fixed-depth normalized image length costs at most $a$ times the omitted dimension. This does not assume that reduction commutes with arbitrary primitives.

* **Prime escape:** let the cyclic $N$ tend to infinity through rational primes. For any fixed odd prime $p$, if $p\mid2^N-1$ then the multiplicative order of $2\bmod p$ divides $N$. This order is greater than one and fixed, so eventually it cannot divide the prime $N$. The prime $2$ never occurs. Thus the whole untruncated local charge at every single fixed prime is eventually zero. It is the *summation over fresh primes* that yields (1).
* **Depth escape:** the nilpotent sequence has only prime $2$, with a single Smith entry $2^N$ per both-high cell. Here the prime support never changes. Every fixed 2-adic depth sees a vanishing normalized deficit, whereas the total over the $N$ layers retains (1).

This is a counterexample to inferring normalized summed-cost convergence from fixed-depth fits, rank-distance stability, and even uniform bounded graph norms. It is **not** a no-go for choosing a different shared-split approximation with uniform prime-and-depth tails.

## What a uniform norm bound does buy

For any fixed integer scalar matrix $B=(b_1,\ldots,b_s)$ with $r$ rows, suppose each column cut, conditional on any diagonal scalar cells, is generated by a subset of an adapted unimodular basis
$$
                   \begin{pmatrix} I&0\\T_j&I\end{pmatrix}
$$
on the same $H_N$, with $\|T_j\|_{2\to2}\le K$ in the displayed coordinates. Cuts may be empty/full as above, or arbitrary coordinate subsets of those adapted bases. The raw matrix in each cell is the concatenation of $b_j\otimes U_j$ on the selected basis vectors, and has operator norm at most
$$
                       M=(1+K)\left(\sum_j\|b_j\|_2^2\right)^{1/2}.
$$
Indeed each block has norm at most $(1+K)\|b_j\|_2$, and the squared norm of the horizontal concatenation is bounded by the sum of squared block norms. A rank-$q$ integer matrix has order of its image-saturation quotient at most $\max(1,M)^q$, because that order is the gcd of its nonzero maximal minors and any such minor has absolute value at most the operator norm of its $q$th exterior power. Thus the normalized logarithmic torsion cost, including **all primes and depths at once**, is bounded by
$$
                        r\log\max(1,M)
$$
in every cell and after averaging the scalar grids. This is a coarse per-test bound, independent of $N$, the threshold mesh and the support of the primes. It allows the nonzero bounded escaping cost in (1); it is not an equicontinuity estimate. It also does not apply by fiat when the adapted bases themselves are tensor powers across a growing number of genuine noncommuting factors, since their norms may grow; nor does it bound undeclared primitive constructions or provide the intended global degree.

**Dependencies and exact check.** Compare CP123-B for shared bit coefficients, the project finite supported-gate and palette price notes for the distinction between fixed-depth and summed convergence, and the four-edge parity Smith laws for a separate source of mixed torsion. The present witness uses graph flags in their actual integral bases, not those parity cut shapes. The [exact prime/depth checker](../../computations/shared_split_prime_escape.py) computes the two graph matrices' integer Smith forms and a small explicit scalar mixture directly; Gaussian convergence and the two escape statements above are analytic, not Monte Carlo estimates.
