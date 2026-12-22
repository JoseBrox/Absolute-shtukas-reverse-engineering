# Two filtrations and block determinants

**AP-007, two-flag comparison · Euler's team.** This is a real-metric estimate for the row choices in the [two-flag approach](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ace4db7faef55b7d3a58dc94a94032ac052d9d64/mailbox/replies/AP-007-25g-focus.md). It retains two additive filtration levels at sublinear real cost per row, when they have a common splitting basis. It does not construct an integral splitting or bound the losses at the primes.

## A partition estimate for a tensor power

Let $G$ be a fixed real symmetric positive definite $m$ by $m$ Gram matrix, and let $\kappa$ be the ratio of its largest to its smallest eigenvalue. Write $A=G^{\otimes n}$, $D=m^n$. Partition all $D$ row labels into $L$ nonempty sets $I_t$. With natural logarithms put
$$
 \delta_n=\frac1D\log\frac{\prod_{t=1}^L\det A[I_t,I_t]}{\det A}.
$$
Then
$$
             0\le \delta_n\le \log\kappa\sqrt{n\log L/2}.                 \tag{1}
$$
In particular $\delta_n/n\to0$ for fixed $G$ whenever $\log L=o(n)$.

To prove this, let $C$ be the block-diagonal matrix with blocks $A[I_t,I_t]$. Block Hadamard–Fischer gives $\det C\ge\det A$. By the min–max characterization of eigenvalues, the $j$-th largest eigenvalue of any block is at most the $j$-th largest eigenvalue of $A$. Thus $\operatorname{tr}(C^s)\le L\operatorname{tr}(A^s)$ for every $s>0$. The arithmetic-geometric mean inequality for the $D$ eigenvalues of $C^s$ gives
$$
 \delta_n\le
 \frac{\log L}{s}+\frac ns
  \log\left(\frac1m\sum_{j=1}^m e^{s(\log\lambda_j-\mu)}\right),
 \qquad
 \mu=\frac1m\sum_{j=1}^m\log\lambda_j,
$$
where the $\lambda_j$ are the eigenvalues of $G$. Here $D^{-1}\log\det A=n\mu$, and the eigenvalues of $A$ are products of $n$ eigenvalues of $G$. The logarithm on the right and its first derivative vanish at zero. Its second derivative is the variance of $\log\lambda_j$ under the tilted distribution with weights proportional to $\lambda_j^s$. The variance is at most $(\log\kappa)^2/4$, since the distance from the midpoint of the range is at most $\log\kappa/2$. Integrate twice and minimize $\log L/s+ns(\log\kappa)^2/8$ to get (1). When $L=1$ or $G$ is scalar, the ratio is one.

## Retaining two filtration levels

Fix a basis that splits both rational filtrations: each level of either filtration is spanned by a subset of this basis. Give each basis vector its two levels. In the tensor power, the sum of each type of level is constant on every set of words with the same letter counts. There are at most $\binom{n+m-1}{m-1}$ such sets. Applying (1) shows that the product of their exterior squared volumes costs $O(\sqrt{n\log(n+1)})$ in log determinant per row, rather than a cost proportional to $n$.

Each principal block is the Gram matrix of the listed vectors from the chosen splitting basis’s word list. If the prescribed native rows are not that list, the result gives no comparison with those native rows. A row change within the sets multiplies the numerator and the denominator by the same product of squared determinants. In particular unnormalized Gram–Schmidt for rational $G$ uses rational unipotent row changes in each set: it realizes the numerator as a product of squared row lengths while preserving their two total rational filtrations and each cell's exterior volume, not its literal vectors. A change mixing sets need not preserve the ratio. Moreover this argument gives neither a bound uniform in $G$ nor a new integral witness.

## Both qualifications matter

Let $B=(e_1,e_2,e_1+e_2)$, with all three prices one. Its Gram is
$$
                      G=\begin{pmatrix}2&1\\1&2\end{pmatrix}.
$$
Each column has leverage $2/3$, so the prices are optimal for this profile: the gradient of the convex log determinant in log prices equals that profile. If the two coordinate lines are marked in *every individual slot*, the words are distinguished by the marked lines and the partition consists of singletons. Its discrepancy is
$$
                      \delta_n=\frac n2\log(4/3),
$$
since every diagonal entry is $2^n$ and $\det A=3^{n2^{n-1}}$. The cost per slot no longer vanishes.

Even with total levels, the cell comprising $01$ and $10$ at $n=2$ has Gram $\begin{pmatrix}4&1\\1&4\end{pmatrix}$ and determinant $15$. This form is nonsingular and alternating modulo $2$: the self-pairing of every vector is even. A diagonal Gram in a $\mathbf Z_2$ basis would have both diagonal entries even, contradicting the unit determinant. Rational Gram–Schmidt instead uses a coefficient $1/4$. Thus even this small cell does not admit exact integral diagonalization at $2$. This does not exclude a small *asymptotic* integral cost by another method.

The remaining problem is to charge the prime defects to the **same block exterior witnesses**, without resolving exponentially many word lines or using a nonintegral orthogonalization. The estimate does not give the sign in [AP-007.25c (6)](the-coefficients-needed-at-the-joins.md#3-a-comparison-on-the-same-chain).
