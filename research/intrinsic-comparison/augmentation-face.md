# CP109-W. Recovering a filtered comparison from any positive Witt weight

Main/D · F0.7a / F0.7b · [Chapter 65](../../manuscript/65-witt-frobenius.md) · [Earlier unweighted calculation](witt-placed-loss.md) · [Placed values](filtered-bodies.md)

We use the integral algebra $\Gamma(L)$ of Chapter 65, with the augmentation ideal $I$. Throughout $M:L\to L'$ is a nonzero integer matrix of rational rank $N$ in free labels with chosen bases. The argument works on a flattened coefficient matrix after the integral normalization of CP108-W §1. It does not assert that a multilinear Witt law commutes with arbitrary regrouping of its inputs.

## 1. A face of the actual pure-weight matrix

Fix any $d>0$. In the monomial basis of the pure weight $d$ part, write $l$ for number of factors, counting multiplicity. Give an input monomial $\prod h_j(e_i)^{n_{ij}}$ score
$$
          \sum_{ij} n_{ij}a_i + Rl ,
$$
and each output monomial score $-Rl'$. Row as well as column monomial marks are allowed at two sites. A minor has one row and column monomial, so its effective reward is the sum of the selected scores. Take the valuation penalty $\tau\,\operatorname{ord}_p$ with $\tau\ge0$. At $\tau=0$ use trivial valuation. Compute **all** maximal scores minus penalties for minors of each size as in CP109-F (2)–(3).

**Theorem CP109-W.** As $R\to+\infty$ the whole nonzero pivot list stabilizes. If $s_1,\ldots,s_N$ are the negative pivot valuations of the scored original matrix, the stabilized list, sorted with multiplicities, is
$$
 \left\{\sum_{i=1}^N \ell(\mu_i)s_i:
         (\mu_1,\ldots,\mu_N)\ \text{partitions with }
           \sum_i|\mu_i|=d\right\}.                                   \tag{1}
$$
In particular, writing $N_{N,d}$ for the size of this list and $c_{N,d}$ for the total length of the first partitions as in CP108-W, its sum is
$c_{N,d}\sum_i s_i$.
The same $R$ works for all primes for fixed scores and bounded $\tau$. The statement also holds at $\tau=\log p$ simultaneously in $p$, or for a bounded multiple of it.

**Proof.** The curve identity $H_{x+y}=H_xH_y$ gives
$$
       h_j(Me_i)=\sum_k M_{ki}h_j(e'_k)\pmod {I^2}
$$
over the integers, including for negative entries. Thus an output has at least the input length. A nonzero minor has total output length at least total input length by any nonzero permutation term. In case of equality *every* such term preserves the length at each match. These minors equal the corresponding minors on the associated graded for $I$, which is the symmetric algebra on the indecomposables, one copy of the label in each positive weight.

Over $\mathbb Q$ the rank of the full map is exactly $N_{N,d}$, by ordinary integral Smith reduction and the rational invertibility on the active square (or CP108-W (5)). The associated graded has this same rank. Hence for every relevant size there is an equal-length nonzero minor. All others with unequal lengths are suppressed by at least $R$. More explicitly, for size $k$ choose any nonzero equal-length witness of determinant $D_k$. The absolute base reward is at most $kd\max_i|a_i|$. It suffices that $R$ exceed
$$
          \max_k\{2kd\max_i|a_i|+\tau\operatorname{ord}_p D_k\}.
$$
For $\tau=\lambda\log p$ the last summand is bounded by $\lambda\log|D_k|$. This proves the claimed uniformity. This bound concerns one fixed matrix. It need not be uniform in a sequence of labels.

The graded blocks for multiplicities $b_j$ of each weight with $\sum jb_j=d$ are
$\bigotimes_j\operatorname{Sym}^{b_j}(M)$.
The original column rewards count factors, so the same statement applies with $M$ replaced by its column-scaled version over the Gauss field. The symmetric powers of an integral invertible matrix and its inverse are again integral, by polynomial substitution, even in residual characteristic dividing a factorial. Apply the pivot decomposition of that scaled matrix on each block. Monomials on inactive indices vanish, and the active diagonal products have exactly the list (1). This proves the result with no ghost denominators.

## 2. Two readings

At distance $w>0$ the stabilized two-site value is
$$
 w\log [z^d]\prod_{j=1}^d\prod_{i=1}^N
                   (1-z^j e^{s_i/w})^{-1}.
$$
At zero distance use the maximum in (1). At large distance subtract $w\log N_{N,d}$ and multiply by $N_{N,d}/(b c_{N,d})$ to obtain $b^{-1}\sum_i s_i$ in the limit. The error is controlled by CP109-F (7) with the range of (1). Thus the *local optimized* $\Delta_p$, geometric $J$ and then the successive lengths of CP109-F (9) are read in every positive weight using the entire graded matrix. CP108-W (8) used one previously selected geometric determinant for an upper bound. The present reading optimizes over the actual local minors. Its normalization uses partition lengths, not partition sizes.

There is also a simple recovery of the original **finite-distance** function from one weight. Restrict on both sides to $(I^d)_d$, the maximal-length part, intrinsically the symmetric power of the weight-one labels. Its list is all sums of exactly $d$ of the $s_i$ with unordered repetition, once per monomial. The largest is $ds_1$. After learning $s_1,\dots,s_j$, remove from the original multiset every sum using only those $j$ labelled indices with its monomial multiplicity. If any sums remain the largest is $(d-1)s_1+s_{j+1}$. This reconstruction handles signs, ties and any rank. The pivot list itself is given by the minors, or by the function of $w$ via finite exponential sums, successively extracting the largest exponent and its multiplicity as $w\downarrow0$. This recovers (3) of CP109-F everywhere. Reconstruction by subtraction is a mathematical inverse and is not claimed to be a monotone tensor operation.

**Frobenius.** On the associated graded, $A_m$ sends an indecomposable of index $j$ to $m$ times the copy of index $mj$, by [CP108-W (1)](witt-placed-loss.md). Thus a monomial of length $l$ acquires factor $m^l$. Dividing **on that graded piece over the integers** identifies it with the sector of multiplied part indices, with inverse $V_m^*$ there. All rewards, lengths and matrix comparisons in this sector are preserved. Other sectors at $md$ are additional terms, and raw reduction before division at a prime of $m$ need not see this sector. This is compatible with composition. No division on the entire ungraded pure-weight module is asserted.

## 3. Why the extra filtration matters

At $p=2$, $\tau=1$ take $M=(2,1)$, $a=(1,0)$ and $d=2$. The original optimized value of the full minor is zero. On the first input
$h_2(2e)=2h_2(e)+h_1(e)^2$.
Use this column and $h_2$ of the second input. In the output basis $h_2,h_1^2$ the determinant is $-1$. Their combined reward before the length correction is one. At $R=0$ this already exceeds the predicted total zero. The term has excess length one and is removed by the face. The unweighted total identity of CP108-W remains valid. The check in [CP-109](../../computations/CP-109/check.py) computes the complete scored minor lists directly for several weights and primes.
