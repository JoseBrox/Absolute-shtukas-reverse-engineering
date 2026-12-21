# A product degree on independent four-letter blocks

**AP-007.20e.** On independent copies of the three middle cuts of [20d](rational-projective-heights-inside-one-row.md) we construct an absolute determinant degree on **every** derived rational row relation. It admits arbitrary real row metrics and has the exact product, index, projection and map laws. For the elementary lists one can subtract $\tfrac14\log 2$ per half cut from the usual upper bound. This improvement is best possible uniformly.

The degree is the normalized log covolume with sign reversed. The metric on the rational coefficient space is forced **among determinant-one Euclidean metrics invariant under the physical permutations of the three cuts on each block**. We do not assume that every abstract degree is Euclidean. The form on one plane is the reference form in [CP106-D](../intrinsic-comparison/arithmetic-of-one-flag-and-two-subspaces.md) and [CP108-D](../intrinsic-comparison/anchored-flags.md). Here the three symmetric lines have positive log covolume. We keep the metric on the whole space through every restriction and prove the sharp calibration directly.

*Persistent’s proof, audited by Euler against the [pinned source](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4aa2acaf22bdcbe9ca3642601f9e3b1b1dadb2d0/research/foundations-rebuild/a-product-degree-on-independent-four-letter-blocks.md).*

## 1. Objects and metric

Take $k$ disjoint four-letter blocks, their three signed middle cuts in each block, and zero and full. In the notation of 20d use $D=2^k$ and $E=(\mathbb Q^2)^{\otimes k}$ with the tensor lattice $E_{\mathbb Z}$. A relation in $m$ rows has the form $S_W$ for $W\subseteq\mathbb Q^m\otimes E$. These are exactly the rational relations obtained using these predicates, scalar equations and existential witnesses.

Indeed, in [20d (2)](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths) each predicate uses one of the directions $e_1,e_2,-e_1-e_2$ in its own factor and the whole coefficient space elsewhere. The test calculation in 20d §2 does every rational operation in these coordinates, and conversely the matrix units construct every $W$. Write $P$ for a basis matrix of the primitive lattice of $W$. Put
$$
     Q=\frac1{\sqrt3}\begin{pmatrix}2&-1\\-1&2\end{pmatrix},
      \qquad Q_k=Q^{\otimes k},\qquad Q_0=(1).
$$
For positive definite row covariance $G$ define
$$
             f(S_W,G)=\frac{1}{2D}
                  \log\det\big(P^t(G^{-1}\otimes Q_k)P\big),
                    \qquad \deg=-f.                                \tag{1}
$$
This is independent of the basis $P$ and of the equations presenting the rational relation, since the relation determines $W$ by 20d. An integral model of finite total index in the primitive model adds that index in log units to (1). In particular using a different integral image with the same rational span need not give the same degree.

Any permutation of the three cuts occurs by relabeling the four letters. The integral matrices permuting the indicated three vectors act on the three directions. They also implement the change of graph coordinates on **every** rational row relation. In fact after this coefficient change the remaining isomorphism respects both axes and the diagonal, so acts by the same isomorphism on both copies of the residual object $A$. Such a simultaneous change commutes with every scalar matrix presentation. Apply this one factor at a time for $k$ blocks.

The permutations preserve $Q$. On a plane, invariance of a symmetric form forces the three vectors to have equal length, hence forces a multiple of $Q$. For many factors, fixing the other coordinates in the two arguments gives an invariant bilinear form on the first plane. Its antisymmetric part vanishes by a transposition of determinant $-1$. Thus the form factors through $Q$ on that plane, and iteration proves uniqueness after determinant normalization. This proves invariance under the internal permutations and under reordering the blocks. Adding unused blocks tensors $W$ with their entire coefficient space, leaving (1) unchanged. The normalized replication in [AP-006.3 §1](../intrinsic-comparison/balanced-tests-and-all-physical-flags.md#1-binary-input) leaves the same three complementary directions on each replicated block, so also preserves (1) on the transported family.

## 2. Determinants, projections and nonnegativity

The formula adds on direct sums with block metrics. By [20d (4)](rational-projective-heights-inside-one-row.md#2-a-full-family-of-scalar-tests) and the ordinary tensor determinant identity, on disjoint blocks
$$
     f(S\boxtimes T,G\otimes H)
                     =r(T)f(S,G)+r(S)f(T,H).                        \tag{2}
$$
This includes systems formed by taking kernels and images before the product. For integral modifications the same identity follows from [AP-007.5c (3)](primitive-products-at-every-depth.md#1-statement) for image lattices, or [the index formula for independent finite-index modifications](lengths-and-indices-of-integral-products.md).

Take an integral row map $B$. Its charge $D(B,S)$ in the notation of [AP-006.5 §1](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md#1-statement) is the ordinary log saturation index of $(B\otimes I)P$ divided by $D$, by 20d (3). For $K=S\cap\ker B$, $T=BS$ the exact identity is
$$
 f(K,G)+f(T,H)+D(B,S)-f(S,G)
        = D^{-1}\log\operatorname{Jac}\big((B\otimes I)|_W\big).     \tag{3}
$$
Here the Jacobian uses the orthogonal complement of the kernel **in** the input space and the induced output metric. Take a primitive basis on the kernel and lift an integral basis of the actual image. Orthogonal projection off the kernel computes the remaining input volume. This proves (3), including the sign of the saturation index. Denominator clearing gives the rational version with signed index.

The log Jacobian divided by $D$ is at most the sum of the top $r(T)$ log singular values of $H^{-1/2} B G^{1/2}$ with fractional last multiplicity. Indeed every singular value repeats $D$ times before restriction. For coordinate projection take the corresponding covariance block in the output, making the projection a contraction. The restricted covariance on the kernel is the Schur complement. This proves the projection inequality with the actual charge and no additive loss. For a rational row isomorphism carrying the covariance along the Jacobian is one. Formula (1) is decreasing in covariance order and gives $-\tfrac12\log\det G$ on the full object.

For completeness the tensor lattice in $Q_k$ has no nonzero sublattice of covolume below one. This is the irreducibility argument used in [CP099-D3](../intrinsic-comparison/parity-powers-and-entropy.md). Here are details. In each dimension primitive sublattice heights have a minimum by discreteness of the integral exterior lattice. Let $\mu$ be the minimum log covolume per dimension over nonzero rational subspaces. For subspaces $V,W$ the sum of log covolumes on their intersection and sum is at most that on $V,W$. Project off the intersection and use the parallelepiped inequality followed by saturation of the sum. Thus the sum of any two minimizers is a minimizer. Sum the translates of one minimizer by all the triple permutations. The resulting invariant space is the full space. Indeed the commutant of these orthogonal actions consists only of scalars by the bilinear-form argument in §1, so there is no proper nonzero invariant orthogonal projector. The full determinant gives $\mu=0$. Repeated coordinate projection using (3) gives nonnegativity on every row sum at identity covariance.

These arguments use the actual primitive tower indices. In particular witness projections with nonprimitive image incur the charge in (3) even if some other presentation supplies the saturation.

## 3. Sharp upper calibration

Let $S=\bigoplus_i U_i$ be any elementary list made from the three designated middle cuts of each block, zero, and full. In particular this estimate is not asserted for arbitrary derived subobjects of rank one half. Write $u_i=r(U_i)$ and $b=\#\{i:u_i=1/2\}$. In particular the $b$ middle cuts can involve different factors, in arbitrary order, with repetitions. Then
$$
 f(S,G)\ \le\ \inf_{z_i>0}\left[
     \tfrac12\log\det(I+G^{-1}\operatorname{diag} z)
                       -\tfrac12\sum_i u_i\log z_i\right]
                    -\frac b4\log 2 .                                \tag{4}
$$
This improves the scalar elementary calibration of AP-006.5. Along with §2 it yields all the scalar rules there on these predicates by [20a §2](a-tensor-product-degree-from-asymptotic-column-tests.md#2-result-and-basic-rules).

It suffices to prove the estimate at $z_i=1$ for every row metric $R=G^{-1}$. Indeed scaling its two sides by $\operatorname{diag}(\sqrt z)$ in the congruence for $R$ adds $\tfrac12\sum u_i\log z_i$ on the left. Omit empty rows by taking a principal submatrix of $R$, which can only decrease $\det(I+R)$ by principal minor expansion. With the full rows first, write $R_F$ for their principal block and $R'$ for its Schur complement. Their contribution to $f$ is $\tfrac12\log\det R_F$, with the remaining metric $R'$, by the Gram determinant. Also
$$
              \det(I+R)\ \ge\ \det R_F\,\det(I+R')
$$
by adding the identity just on the remaining rows first. Thus assume all $b$ rows are middle cuts.

Work in orthonormal coordinates for $Q_k$. Set $N=bD$, $X=R\otimes I_D$, $c=2/\sqrt3$. Denote the selected half spaces in the coefficient space by $L_i$, their row sum by $L$, and the orthogonal reflections fixing them by $S_i$, with block diagonal sum $S_*$. Each selected primitive lattice has Gram determinant $c^{D/2}$ since the other tensor factors have determinant one. Hence
$$
         \exp(2D f)=c^{N/2}\det(X|_L).
$$
Restriction in this formula means orthogonal compression. Simultaneous rotation through a right angle on every plane factor, tensored together and repeated on all rows, commutes with $X$ and exchanges $L$ with $L^\perp$. The two diagonal compressions therefore have equal determinant. Reflection cancels the off-diagonal blocks, giving
$$
          \exp(4D f)=(c/2)^N \det(X+S_* X S_*).                      \tag{5}
$$

To bound the last determinant put $T=(I-X)(I+X)^{-1}=T_0\otimes I_D$. The identity
$$
  \frac{\det(X+S_* X S_*)}{\det(I+X)^2}
             =2^{-N}\det(I-T S_* T S_*)                            \tag{6}
$$
follows by multiplying the matrix on the right inside the determinant on the left by $I+X$ and on the right by $I+S_* X S_*$. No two different coefficient reflections need commute.

For every pair $i,j$,
$$
          D^{-1}\operatorname{tr}(S_iS_j)\in\{1,-1/2,0\}.
$$
The first case is equality, the second is the double angle of distinct directions in the same plane, and the third uses trace zero on independent factors. Thus
$$
 \operatorname{tr}(T S_* T S_*)=
      \sum_{ij}|(T_0)_{ij}|^2\operatorname{tr}(S_i S_j)
                  \ \ge\ -N/2 .
$$
Here $T_0$ is a symmetric contraction. So $Y=T S_* T S_*$ has operator norm at most one, and
$$
          \|I-Y\|_{\rm Frob}^2
             = N-2\operatorname{tr}Y+\|Y\|_{\rm Frob}^2\le 3N.
$$
The arithmetic-geometric mean applied to squared singular values bounds $|\det(I-Y)|$ by $3^{N/2}$. Combining (5) and (6) gives
$$
             \frac{\exp(4D f)}{\det(I+X)^2}
                       \le (c\sqrt3/4)^N=2^{-N}.
$$
Taking logarithms proves (4).

## 4. Sharpness and scope

Take one plane and two distinct directions. Let $R$ have eigenvalues $t,t^{-1}$ on $(1,1),(1,-1)$ respectively and let $t\to\infty$. The two primitive generators in their separate rows have Gram determinant
$$
     c^2\left[\left(\frac{t+t^{-1}}2\right)^2
                  -\frac14\left(\frac{t-t^{-1}}2\right)^2\right]
                         \sim t^2/4 .
$$
Thus $f-\tfrac12\log\det(I+R)\to-\tfrac12\log2$. Since (4) holds at the infimum, even the optimized bound cannot have a larger universal subtraction per middle cut.

On one designated direction at metric one the value is $\tfrac14\log(2/\sqrt3)$. The restriction to designated cuts in (4) matters: the derived direction $(1,3)$ in a single plane has value $\tfrac14\log(14/\sqrt3)$ at unit metric, greater than the $\tfrac14\log 2$ upper bound that (4) would give for a designated half cut. Deleting the other predicates simply restricts this same degree. Requiring in addition that a lone cut have zero height by a scalar probability convention would change the problem. The theorem does not impose that convention, identify unrelated choices of block decomposition, or calibrate new elementary paths outside the three per block. It does not assert existence of an absolute product degree on the unrestricted system of 20a.
