# CP085-S — Exact interval-rank criterion for rank-one arithmetic-surface modifications

BN-01/F0.5c, D-006. Refines Main's [CP084-S](112-plucker-width-surface-semistability.md) and Support's [S-Alex.4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/cddcb9bc282d7e141296f5f846d0efb9b2abfa6f/checkpoints/CP-S-Alex-partial-results.md). The latter gives an unrestricted finite HN search using polynomial elimination. On the narrow-character domain below we eliminate the Grassmannian search entirely for rank-one modifications, including repeated coefficient rows in IR42/44. This is generic-fiber mathematics, not an independent arithmetic degree inequality.

## 1. Two coordinate flags and the exact minimum width

Let K be any subspace of k^d over a field, and theta_1 <= ... <= theta_d real weights. Write K_[i,j] for its intersection with the coordinate subspace supported on [i,j], with dimension zero for an empty interval. Define the nonnegative integers

$$
n_{ij}=\dim K_{[i,j]}-\dim K_{[i+1,j]}-\dim K_{[i,j-1]}+\dim K_{[i+1,j-1]}\quad(i\le j).
$$

There is a basis of K with precisely n_ij vectors of support endpoints i,j, adapted simultaneously to all prefix and suffix subspaces. To prove this, induct on interval length. In K_[i,j] choose a complement to K_[i+1,j]+K_[i,j-1] and choose its basis. The intersection of the latter two spaces is K_[i+1,j-1]. By induction the shorter interval bases span those spaces with exactly the common selected basis on that intersection. Their union without repetition is independent. The complement adds n_ij vectors, each with both endpoints nonzero (otherwise it is in one of the shorter spaces). At [1,d] this is the desired basis. In particular every K_[i,j] is spanned by exactly the selected vectors whose support intervals are contained in [i,j].

Make the multiset of lengths theta_j-theta_i with multiplicities n_ij and sort it as w_1(K)<=...<=w_dim K(K). These are the interval widths of the two flags, not a choice-dependent metric. For any U of dimension r in K, CP084-S's width formula (S4) gives

$$
w_\theta(U)=\sum_{i=1}^{d-1}(\theta_{i+1}-\theta_i)
\big(r-\dim U_{[1,i]}-\dim U_{[i+1,d]}\big).
$$

The interval basis for U shows that this equals the sum of its basis interval widths: a vector contributes at exactly the cuts strictly between its endpoints.

Expand the adapted basis of U in the adapted basis of K. If a vector of U has interval [i,j], its coefficient support uses only K basis vectors with intervals contained in [i,j], because the K basis is adapted to both flags. The matrix of these coefficients has rank r. A nonzero r-minor has a nonzero determinant term, furnishing a matching to r distinct K basis vectors, each with interval contained in the matched U interval. Thus the sum of U widths is at least the sum of the r smallest K widths. Conversely the span of the r smallest K basis vectors has exactly that width, since the subset basis is still adapted to both flags. We have proved the exact formula

$$
\boxed{\min_{\substack{U\subset K\\ \dim U=r}} w_\theta(U)=\sum_{\nu=1}^r w_\nu(K).}
$$

No generic-position, distinctness or characteristic-zero hypothesis is needed for this linear algebra. Equal weights cause no exception.

## 2. Rank-one modification criterion without a Grassmannian search

Use CP084-S's geometric model and its condition 1-W_r>=r tau/d for every proper rank r. Suppose all m quotient rows A_j are nonzero rank-one rows with weights a_j>0, tau=sum a_j, and put c=tau/d. For every nonempty S subset {1,...,m}, set K_S=intersection_{j in S} ker A_j. Define

$$
D_c(K_S)=\sum_{\nu=1}^{\dim K_S}(c-w_\nu(K_S))_+.
$$

Then the elementary-transformed bundle E is geometrically semistable **if and only if**

$$
\boxed{D_c(K_S)\le\sum_{j\notin S}a_j\quad\text{for every nonempty }S.}\tag{IW}
$$

Indeed by CP084-S nonconstant Pluecker tuples cannot destabilize on this domain. A constant U pays exactly the rows not vanishing on U. If E is semistable, take a width-minimizing r-subspace of K_S; its actual paid row cost is at most sum_{j notin S}a_j. Hence rc-sum_{nu<=r}w_nu(K_S)<=that sum for every r. The maximum over r, including r=0, is D_c(K_S), as the widths are sorted. Conversely for any U take its actual set S of vanishing rows. If S is empty its cost tau alone suffices. Otherwise rc-w_theta(U)<=D_c(K_S), proving CP084-S's criterion. Each K_S is proper since every row is nonzero. This also handles K_S=0. In particular no artificial full-spark assumption is made.

All interval dimensions are computed directly as (j-i+1)-rank(A_S restricted to columns i,...,j), where A_S stacks the indicated rows. Thus for fixed m this is a polynomial number of exact matrix-rank computations in d, rather than a constructible Grassmannian search; for variable m there are at most 2^m subsets. Arbitrary higher-rank quotient maps are outside this simplification (their restrictions can have intermediate ranks). Without the narrow-character hypothesis, use S-Alex.4's nonconstant Pluecker search.

## 3. Exact two-row test on the actual IR42/44 coefficients

Take the actual rows (1,...,1) and (lambda_1,...,lambda_d), all lambda_i nonzero, of weights alpha,beta, respectively. Put c=(alpha+beta)/d and g_i=theta_{i+1}-theta_i. Each single-row kernel has the interval widths g_1,...,g_{d-1}: the interval dimensions are interval length minus one on every nonempty interval. Thus the two singleton conditions reduce to one:

$$
\sum_{i=1}^{d-1}(c-g_i)_+\le \min(\alpha,\beta).
$$

For the common kernel the right side of (IW) is zero, so every interval width of a nonzero vector in that kernel must be >=c. Equivalently

$$
\min\left(\{\theta_j-\theta_i:i<j,\ \lambda_i=\lambda_j\}
\ \cup\ \{\theta_{i+2}-\theta_i:1\le i\le d-2\}\right)\ge c ,
$$

where the minimum of the empty set is +infinity. A two-coordinate kernel vector requires equal coefficients; any three columns have rank at most two and hence support a nonzero kernel vector. Conversely a vector supported on at least three indices has width at least the least consecutive triple width. This proves the claimed exact condition, including identical rows, repeated nonadjacent coefficients, and d=2.

For equally spaced characters with gap Delta and d>=3, **no adjacent repetition** of lambda suffices for the improved CP084 spacing condition

$$
\Delta\ge\max(c/2,c-\min(\alpha,\beta)/(d-1)).
$$

All coefficients need not be pairwise distinct. An adjacent repeated coefficient instead requires Delta>=c. This is the precise replacement for a generic full-spark claim in the actual two-row counting argument.

A further application to IR43/44 must establish the actual selected coefficient pattern or pay its interval deficit. In particular repeated rounded exponents can form long runs of equal lambda: a count of labels alone does not bound the number of runs. No new universal height exponent is inferred. The arithmetic surface still needs the actual integral quotient maps, full vertical intersection, Hermitian metrics and Bott–Chern terms of IR42/44/S03.2. The independent CB100 degree remains open.

**Verification.** Run node computations/CP-085/check_interval_width.js. The independent exact finite-field calculation tests 330 ambient spaces, 2,600 subspaces, 637 minimum attainments, and 1,467 two-row slope comparisons in 163 families (117 with repeated coefficients). Integer modular rank computations and rational slopes by exact cross multiplication. This is a finite check of the new linear algebra, not formal verification of arithmetic surface theory.

## Arithmetic refinement proposed in CP-S10

[S10.4](S10-integral-tensor-comparison.md#s104--the-integral-and-hermitian-two-flag-decomposition) proves an exact determinant identity for a single projective Hermitian lattice with these two coordinate flags. The rational interval blocks have an intrinsic minimum integral index, a finite torsion correction and an archimedean principal-angle correction. For a rank-one row in standard metrics their total is the sum of adjacent-pair projective heights minus the full row height; for monotonically ordered pure powers this is at most (d-1)log(2)/2, with no finite correction. Generic interval ranks alone cannot recover either charge. This proposed refinement retains, rather than replaces, the obligation to use the actual modified bundle metrics and vertical data of IR42/44. [Full audit](../../checkpoints/CP-S10-arithmetic-tensor-foundations.md).
