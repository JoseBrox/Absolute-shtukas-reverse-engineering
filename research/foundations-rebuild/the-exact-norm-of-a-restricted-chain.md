# The exact norm of a restricted chain

**AP-007, coefficient comparison · Euler's team.** The [chain norm bound](passing-row-indices-along-a-chain.md#3-application-to-a-matrix) discards both the fixed column counts and the condition at each join. The discarded factor can be computed without changing any of the marked coefficients or local tests. This gives a stronger sufficient criterion for [AP-007.25c (6)](the-coefficients-needed-at-the-joins.md#3-a-comparison-on-the-same-chain), but not its required sign.

## Keep the column counts and the joins

Use exactly the arrays of AP-007.25b §§1, 3. Let $z_i>0$, $M=B\operatorname{diag}(z)B^t$, and set
$$
                        Q_j(i)=z_i B_{ji}^2/M_{jj}.
$$
Each $Q_j$ is a probability distribution. In each block of $N$ slots the row type is $u$ and the column type is $\rho$. For a fixed row word of this type, sample column symbols independently with laws $Q_{j_s}$. Let $b_N$ be the probability of getting the prescribed column type. Simultaneous permutations of slots show that $b_N$ is independent of the order of the row word. It is positive on the nonzero arrays being considered.

On the $k$-layer, $d$-block chain, choose the last row uniformly among the given row words in all $d$ blocks. Read the chain backwards. In each layer and block draw the column word from the product law just defined, conditioned on its column type. Then apply the actual partial function of the chain to obtain the previous row. If it is undefined, or does not yield the prescribed row blocks, the trial fails. Write $P_f$ for the probability of success. All applications use the same path, not independently resampled flags. On a nonzero graph set
$$
                      \delta_f=-\frac{\log b_N}{N}
                                 -\frac{\log P_f}{kdN}.
$$
It is nonnegative. With $L$ the sum of the log word-class sizes in 25b, and $NR_N$ the log number of row words of the fixed type, the exact identity is
$$
 \frac{\log\|E_tG_f\|_F^2}{kdN}
     =L+\sum_j u_j\log M_{jj}
            -\rho\cdot\log z+\frac{R_N}{k}-\delta_f.                  \tag{1}
$$
Indeed, the visible columns and final row determine each surviving path. Its squared scalar coefficient is the product of the $B_{ji}^2$ along it. Turning these into probabilities extracts the same row factors and the same column price factors on every path. Conditioning contributes $b_N$ once per block per layer. The final row contributes its number of choices. The word choices contribute $\exp(kdNL)$ independently, as the joins involve only the row and column labels. Exact extra copies do not change the norm. This is a calculation with the original signed scalar entries in the array, even though its norm squares them.

The correction is uniformly bounded for fixed $B,z$. Indeed there is at least one path with all scalar factors nonzero. Its size, with the independent word choices restored, gives the lower bound $L+2\log \min_{B_{ji}\ne0}|B_{ji}|$ for the normalized log norm in (1). The terms depending on $u,\rho$ lie in fixed bounded intervals and $R_N\le\log m$.

## The same-chain sufficient criterion

Use $A_f(t),c_s(f)$ and the order of limits in [AP-007.25c §3](the-coefficients-needed-at-the-joins.md#3-a-comparison-on-the-same-chain). Replace its finite envelope by
$$
 \widetilde B_{k,s}(t)=
      \sup_{d,f}\bigl(A_f(t)-t c_s(f)+t\delta_f\bigr).
$$
It is convex, is at least the old envelope, and has the same value at zero. The uniform bound on $\delta_f$ gives the same compactness argument for locally uniform cluster curves, with $s$ fixed and $k\to\infty$ last. Along a coupled subsequence the new limit curve dominates the corresponding old one; hence its right derivative at zero is no smaller. Let $\widetilde{\mathcal B}_s$ be any resulting curve. Then
$$
       \Lambda\le
          \frac1m\sum_j\log M_{jj}
               -\rho\cdot\log z
               -\widetilde{\mathcal B}_{s,+}'(0).                    \tag{2}
$$

To see this at fixed $t>0$, in the AP-007.25c proof choose a nonzero graph within $\varepsilon$ of the modified envelope. Its geometric derivative estimate uses $A_f(t)/t-c_s(f)$, and (1) subtracts $\delta_f$ in the squared norm contribution, giving $-\widetilde B_{k,s}(t)/t+\varepsilon/t$. The prime term depending on $A_f(t)$ uses $A_f(t)\ge\widetilde B_{k,s}(t)-\varepsilon-t\sup_f\delta_f$, because $c_s(f)\ge0$. Relative to the old argument the resulting extra cost in that term is at most $D_{\mathcal P}(\varepsilon+t\sup_f\delta_f)$ for the fixed set of primes. Send $\varepsilon$ to zero and take the original ordered limits. As $t\downarrow0$, this extra term, the old local term of order $t$, and the terminal $R/k$ vanish in the same order as in 25c. This proves (2). There is no interchange of an optimizing graph with differentiation, and the loss of paths is not subtracted from the local images. The theorem does not show that the improved slope is nonnegative. A positive credit can help only if available on the appropriate near-maximizing graphs.

## Equality of norms is not equality of images

Every total selector has $P_f=1$. So choosing a more correlated *total* selector cannot improve the exact real norm for this model. For partial selectors, joint survival cannot in general be calculated by multiplying marginal probabilities.

An exact coefficient test illustrates the limitation. Take $B=\begin{pmatrix}1&1\\1&2\end{pmatrix}$ and $N=2$, with both types one copy of each symbol. The restricted signed coefficient matrix in the two word orders is $\begin{pmatrix}2&1\\1&2\end{pmatrix}$. With $k=2,d=1$, omit the word factors and flatten along the first column label. For the constant join to the first row and for the join matching the next column to its corresponding row, the two flattenings are respectively
$$
  \begin{pmatrix}4&2&2&4\\2&1&1&2\end{pmatrix},
  \qquad
  \begin{pmatrix}4&2&1&2\\2&1&2&4\end{pmatrix}.
$$
Both squared norms are $50$. The first image has rank one and is primitive. The second has rank two, its entry gcd is one, and its maximal-minor gcd is three. Even among total selectors, identical real norms do not identify the prime image at a join. This is a statement about the specified coefficient flattening, not two competing values of the full mixed determinant.
