# One-layer prime escape with exact rational equivalence

This sharpens the moving shared-graph example in two independent ways. First, there can be **just one** exceptional prime at every stage, with Smith depth exactly one. Second, all rational marked cut-word readings can agree *exactly*, and the normalized regularized Euclidean row-volume readings still agree asymptotically. The distinction is the limiting **summed** all-prime Smith cost, not a difference visible in a fixed local depth or fixed regularization.

## A prescribed prime with coefficient-bounded rank-one repair

Let $q$ be a rational prime, with binary expansion whose leading digit is one and whose remaining $k=\lfloor\log_2 q\rfloor$ digits are $\epsilon_1,\ldots,\epsilon_k$. On the $n=2k+2$ generators $x_0,\ldots,x_k,y_0,\ldots,y_k$, present a group by the following $n$ integral column relations:
$$
 y_0-x_0,\quad x_i-x_{i-1},\quad y_i-2y_{i-1}-\epsilon_i x_i
 \quad(1\le i\le k),\quad y_k .
$$
Call the matrix $D_q$, and call it $D'_q$ when only the last relation changes from $y_k$ to $x_k$. The first $2k+1$ relations eliminate generators by unit pivots, leaving a free $x_0$ with $y_k=q x_0$ by the binary recurrence. Thus $D_q$ has exactly one nonunit Smith factor $q$, and $D'_q$ is unimodular. They differ by one column of norm $\sqrt2$. The absolute row sums are at most three and absolute column sums at most four, so both have Euclidean operator norm at most $\sqrt{12}$, uniformly. No entry exceeds two in absolute value.

Use these matrices in the shared-split construction as the pairs of graph flags
$$
           \Gamma(2I),\ \Gamma(2I-D_q)
              \quad\text{and}\quad
           \Gamma(2I),\ \Gamma(2I-D'_q)
$$
on $\mathbb Z^n\oplus\mathbb Z^n$. Keep the same Gaussian bit centers, half-normal magnitude, and ordinary conditional scalar grids in both versions. On the both-high cells the raw sum has exactly the cyclic cokernel of $D_q$ or the zero cokernel of $D'_q$; no other cell has torsion. If their common scalar mass is $w_q\to w>0$, the only nonzero difference of normalized prime-depth layers is $w_q/(2n)$ at $(q,1)$. Hence the normalized logarithmic charge gap tends to
$$
                    \lim_{q\to\infty}\frac{w_q}{2n}\log q
                                 =\frac w4\log2>0 .
$$
This is genuine prime migration with uniformly **depth-one** support. At each fixed prime, once it is not $q$, *all* depths agree exactly, as justified below. Here the growing rank is only that of the shared auxiliary register; the raw scalar map is always the same one-row matrix $[1,1]$ and the mark names do not change.

## Exact local marking equivalences and regularized row volumes

Write the first two high graph matrices in general as $A,T$ and their proposed replacements as $A,T'$, with $T-A,T'-A$ invertible over $\mathbb Q$. Apply the shear $\Theta(x,y)=(x,y-Ax)$, then the diagonal map
$$
       (x,y)\longmapsto
       \bigl(x,(T'-A)(T-A)^{-1}y\bigr),
$$
then $\Theta^{-1}$. This is a rational automorphism carrying both of the marked graph flags to their counterparts, preserving the common vertical complement. It commutes with the auxiliary scalar direct sums and fixes all other independent registers. Therefore within this restricted score family the rational readings of *every* marked finite cut word, including scalar image and primitive construction tests, are exactly unchanged at every finite stage, with no rank error estimate needed. Whenever both determinants are units at a prime, the very same formula is a $\mathbb Z_p$-automorphism, and the reductions of all primitive steps agree under it at every modulus $p^a$. This applies at every $p\ne q$ for the prescribed-prime example, and similarly away from the stated exceptional determinant in the shift examples.

For the regularized real comparison use the actual displayed integral bases, not that rational automorphism. In each scalar cell the affected input matrix changes in at most one column and by rank at most one, with both operator norms bounded by a single constant $K$. This also holds if the cell uses only one graph or a whole or empty input. The difference of the corresponding Gram matrices $MM^*-\widetilde M\widetilde M^*$ has rank at most two. The rank form of Hermitian interlacing follows directly from the min-max principle by restricting to the kernel of the difference: their eigenvalue counting functions differ by at most two at every threshold. Integrating against the increasing function $x\mapsto\log(1+t x)$ on $[0,K^2]$ gives
$$
 \left|\log\det(I+tMM^*)-\log\det(I+t\widetilde M\widetilde M^*)\right|
                         \le2\log(1+tK^2).
$$
Divide by the bit-core dimension $2n$ and average over the identical scalar grids. The error vanishes at any fixed $t\ge0$, and even for growing $t$ with $\log(1+t)=o(n)$. It does not allow removal of regularization. In the cyclic-shift variant of the earlier note, $2I-S_N$ has smallest singular value at least one by the reverse triangle inequality, whereas its repaired matrix with columns $2e_j-e_{j+1}$ and final $-e_1$ has an exponentially small singular value despite determinant a unit. Indeed solving the repaired system against $e_N$ gives final coordinate $-2^{N-1}$, so its inverse norm is at least $2^{N-1}$. All but the smallest singular value interlace above one, by the rank-one singular-value comparison. A single very small direction can carry the missing unregularized contribution.

**Boundary.** These facts do not contradict a stronger fixed-scaffold price theorem that explicitly controls all prime and depth tails or chooses a simultaneous summed-price sequence. They rule out substituting exact rational equivalence, exact local comparisons at each eventual fixed prime, and asymptotically equal regularized real volumes for that tail control. Both marked systems are concrete shared graph flags; they are not a calibration of the full unbalanced four-letter charts.

**Independent exact check.** The [exact one-layer checker](../../computations/shared_split_one_layer_escape.py) computes the actual $D_q$ and $D'_q$ Smith forms by two different integer algorithms, and verifies the graph-sum form, rank-one change, and coefficient bounds for sample primes of several binary lengths. The limit and uniform interlacing estimate are proved above.
