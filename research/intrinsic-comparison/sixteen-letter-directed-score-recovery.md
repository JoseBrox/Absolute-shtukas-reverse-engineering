# Directed recovery of selected unbalanced score comparisons

A [literal-sum rigidity test](sixteen-letter-discrete-sum-rigidity.md) shows that the original two-bit square cannot be repaired merely by renaming the discrete flag while keeping both literal bit covariances. This construction changes one of those covariances explicitly. It recovers the independent-increment law on a directed physical refinement chain, a comparable quarter-to-discrete law, and the corrected mixed split–quarter pair under an actual controlled relabeling. It does not give a new realization of the full unbalanced square.

## The physical partitions and the auxiliary scores

Use a reference literal four-bit frame on the [balanced integral carrier](sixteen-letter-balanced-product.md). Its sixteen word cells have equal rank and split primitively. Repeat the cells uniformly with independent magnitude lists for the four bits and independent signed lists for private variables $z_{i;j},w_{i;j}$. The original coarse upper and lower bit cells are unchanged. Symmetric mean-quantile lists normalized to variance one give independent Gaussian limits on this finite product scheme. The other balanced marks can be pulled back along the padding, but no arbitrary new comparisons with those marks are asserted.

Fix an anchor $i$, with score $a=b_i$. The three-class partition $C_{i;j}$ reports $i$ and also $j$ on the negative $i$-branch. The four-class partition $D_{j|k}$ reports $i$, $j$ on its negative branch and $k$ on its positive branch. Thus the anchor bit refines into $C_{i;j}$ and then into $D_{j|k}$. The quarter observation $U_k$ is the labelled physical event $i=+,k=+$ against its complement, and $D_{j|k}$ refines it. The auxiliary quarter score below does not have that event as its positive cut. In particular neither the anchor bit nor $C_{i;j}$ is declared comparable to this quarter.

In variance-one units put $p=H_{\rm bin}(1/4)/(2\log 2)$. On the negative anchor let $(R_j,S_j)=(b_j,z_{i;j})$, and on the positive anchor let $(R_j,S_j)=(z_{i;j},b_j)$. Set
\[
 P_j=a+\tfrac1{\sqrt2}R_j,\qquad
 D'_{j|k}=a+\tfrac1{\sqrt2}(R_j+S_k),\qquad
 U_k=p a+\sqrt2\,p S_k+\sqrt{2p-3p^2}\,w_{i;k}.
\]
These are primitive coordinate flags on the same finite lattice. Conditioning on any anchor level only exchanges independent equally distributed slots, so $a$, the $R_j,S_j$ slots and the private $w$'s have the indicated independent product law at each stage. The limiting pair laws below are therefore Gaussian, not just moment fits.

The declared directed chain has independent increments $a,R_j/\sqrt2,S_k/\sqrt2$ of variances $1,1/2,1/2$, giving the original [comparable-chain increment rule](mixed-bit-chains.md) on this chain with its auxiliary discrete flag. The quarter has variance $2p$, and $\operatorname{Cov}(U_k,D'_{j|k})=2p$, as required for their comparable pair. For both $k=j$ and $k\ne j$,
\[
  \operatorname{Cov}(P_j,U_k)=p .
\]
This is the corrected mixed entry $s/2$, with $s=2p$ in these units, rather than the frozen merged entry $3p/2$ from the [incompatible package](quarter-product-obstruction.md). The full pair law for the crossed and local entries is the same. A spectator outside the named sites and private slots remains independent.

## Exact carried maps and scope of recovery

For fixed $i$, a permutation of the other sites acts on their full physical slots when $a>0$, on their $z_{i;\cdot}$ slots when $a<0$, and on their $w_{i;\cdot}$ slots everywhere. It fixes every $R_j$, permutes the $S_k$'s, fixes $P_j$, and carries $U_k,D'_{j|k}$ to their corresponding destinations. On physical words it is the actual controlled permutation; the upper and lower word spaces are carried by the permutation, not replaced. These maps compose for the fixed anchor. Ordinary coordinate permutations carry the directed construction to the other choices of sites; no coherence of different rooted actions on all flags is claimed.

The comparable chain law and the two stated pair laws therefore transfer their fixed scalar-map readings: at a threshold level, each coordinate sees a fixed integral scalar matrix with inactive columns deleted. There are finitely many distinct matrices for each fixed input matrix, so the exact Smith reads at each prime and depth, the normalized summed index bounds, and the finite Euclidean template estimates follow on these declared coordinate lists. The stage isometries use the displayed product bases. This gives no bounds for arbitrary mixtures with the underlying oblique balanced flags.

## Which original laws are changed

For $k=j$, the auxiliary score is $D'_{j|j}=a+(b_j+z_{i;j})/\sqrt2$. Its covariance with the actual second bit is $1/\sqrt2$, not one. Its second summand's zero mask differs from the original $b_j$ zero mask on rank fraction $1/4$ in the limit. Reversing the anchor uses a different private slot and gives a flag at squared rank-pair distance $4-2\sqrt2$; the two directed discrete flags are not identified. The actual bit flags and signs have not changed. The [sum rigidity](sixteen-letter-discrete-sum-rigidity.md) explains why retaining both native comparable covariances would instead force the literal sum back.

The auxiliary quarter covariance with $b_k$ is $p/\sqrt2$, not $p$. Consequently the literal nested comparison $P_j+b_k$, $j\ne k$, has quarter covariance $p+p/\sqrt2$, short of $2p$. Using the rotated fine score $b'_k=(b_k+z_{i;k})/\sqrt2$ recovers the Gaussian comparable covariance $2p$ in the auxiliary nested comparison since $P_j+b'_k=D'_{j|k}+R_k/\sqrt2$ with an independent final increment. But $b'_k$ is not the literal spectator flag. This is a proof of transfer for the stated directed auxiliary comparisons, not of the original signed square, the full quarter score law, or a common sixteen-letter unbalanced model.

## Retaining more of the literal data on one branch

For one distinguished split $j$ at a fixed anchor, use $R=(b_j+z_{i;j})/\sqrt2$ on the negative branch and $R=z_{i;j}$ on the positive branch. On the negative branch give every competing quarter $k$ the **same** slot $S_k=(b_j-z_{i;j})/\sqrt2$; on the positive branch let $S_k=b_k$. Use $R,S_k$ in the preceding scores. In the Gaussian limit the conditional pairs $(R,S_k)$ are independent with the stated variances, since the negative choice is an orthogonal transformation of a Gaussian pair. At finite stages this preserves the stated covariances, not exact Gaussian independence after the rotation.

On the entire negative branch $D'_{j|k}=a+b_j$ and $P_j=a+(b_j+z_{i;j})/2$. The actual rooted permutation now fixes the negative-branch bit and private slots other than the $w$'s; the $w$'s follow the quarter names and the positive bit slots still permute. It carries the selected $P_j,U_k,D'_{j|k}$ comparisons as above. This retains the literal negative-branch discrete score for a distinguished split without dropping its competing quarter comparisons. It does not construct one family of $U_k$'s valid for all distinguished splits: on the negative branch they depend on $j$, and for $k\ne j$ their independence from the disjoint bit $b_j$ fails. The construction deliberately changes the positive-branch discrete data.

There is also a variant of the nested comparison that retains the **actual upper and lower zero cuts** of the spectator. For $j\ne k$, keep the spectator score $b_k$ on the positive anchor. On the negative branch write $\epsilon=\operatorname{sgn}(b_k)$ and let $g=F_{|N|}^{-1}\circ\Phi$, where $F_{|N|}$ is the standard half-normal distribution function. Mix the fine scores $\epsilon g(\epsilon z_{i;k})$ and $\epsilon|q|$, with $q$ independent, so that the conditional covariance of the replacement $\widetilde b$ with $S_k$ is $\mu=\sqrt2-1$. This is feasible because the first option's covariance is $\mathbb E[Zg(Z)]\ge1/4+1/(4\sqrt2)>\mu$, by integration by parts and the bounds $g'(Z)\ge1/2$ for $Z\ge0$, $g'(Z)\ge e^{-Z^2/2}/2$ otherwise. Both options have the same actual sign as $b_k$ and are standard normal and independent of $(a,R_j)$ in the stated limit. Thus $P_j+\widetilde b$ has covariance $2p$ against $U_k$ while retaining the actual spectator zero cuts.

It does not recover the joint Gaussian comparable pair. More generally, suppose the replacement keeps $b_k$ on the positive branch, is conditionally standard normal and independent of $R_j,w_{i;k}$, and $(S_k,\widetilde b)$ is conditionally invariant under simultaneous sign reversal. Put $c(a)=\mathbb E[S_k\widetilde b\mid a]$. The target covariance forces $\mathbb E[(1-c(a))1_{a<0}]=1-1/\sqrt2>1/4$, while $c(a)\le1$ and the upper-branch value is one. Conditioning on $a$ gives
\[
  \mathbb E[U_k(P_j+\widetilde b)^2]
       =2\sqrt2\,p\,\mathbb E[(-a)(1-c(a))1_{a<0}]>0 .
\]
This excludes a centered Gaussian pair in this sign-symmetric carrier. Neither this replacement nor the earlier rotated $b'_k$ is carried to the naively renamed site spectator by the same rooted permutations. They are directed covariance or pair calibrations with their stated limitations, not a simultaneous physical signed refinement.

## A one-sided transfer back to the literal sum

Use the distinguished-split variant and compare $D'_{j|j}$ with the original $D=a+b_j$ on the very same coordinates. On the negative anchor they are equal. On the positive anchor the auxiliary score can be chosen to match the literal marginal **at every finite stage**. On the $n$-by-$n$ grid of $(b_j,z_{i;j})$, sort the values $(b_j+z_{i;j})/\sqrt2$ and match them in order to the $b_j$ list with each entry repeated $n$ times. Use the same deterministic local order of indices for ties in every carried copy. For fixed $b_j$, the resulting matched score is nondecreasing in $z_{i;j}$. The conditional survival probability given $z_{i;j}$ is therefore nondecreasing. Its pairing with the upper indicator of $P_j=a+z_{i;j}/\sqrt2$ is at least the product of their marginal probabilities, which is the literal overlap on that anchor level. Thus the finite-stage overlap ranks satisfy
\[
  r(P_{>t}\cap D_{>d})\le r(P_{>t}\cap D'_{>d})
\]
with equality of the separate cut ranks. Monotone matching is the one-dimensional squared-distance optimal coupling. Both the unmodified normalized sum and the bit law converge in $L^2$ to the same standard Gaussian, so the matching correction tends to zero in $L^2$; the prescribed auxiliary Gaussian pair remains the limit. The matching rule uses the same local indices when the actual site is carried, and does not change the underlying word cells.

## Fixed arrays on the two flags

Let a fixed integer scalar array have columns labelled by either $P$ or $D$, with arbitrary thresholds and with all columns acting on the same target rows. For fixed prime and depth, on a coordinate where the scores of the two flags have levels $i,j$, let $A_i,B_j$ be the submodules of the target generated by their respective active columns. The two sequences are nested. The image length on the coordinate is $f(i,j)=\ell(A_i+B_j)$, where $\ell=\log_p|\cdot|$. This function is submodular. If $i\le i'$, $j\le j'$, the crossed intersections $A_{i'}\cap B_j$ and $A_i\cap B_{j'}$ both lie in $A_{i'}\cap B_{j'}$, and their intersection is $A_i\cap B_j$. The module length formula gives
\[
  \ell(A_{i'}\cap B_{j'})+\ell(A_i\cap B_j)
     \ge \ell(A_{i'}\cap B_j)+\ell(A_i\cap B_{j'}).
\]
Using $f=\ell(A)+\ell(B)-\ell(A\cap B)$, the mixed finite differences of $f$ are nonpositive. Expand $f$ as a sum of marginal terms and mixed differences times upper-rectangle indicators on the two finite level grids. Since the literal and auxiliary score marginals agree and all auxiliary upper-rectangle ranks are at least the literal ones, the normalized literal image length is **at least** the auxiliary one. Over $\mathbf Q$ the proof is identical with dimension. The same finite comparisons hold after the actual controlled permutation; both score flags and the auxiliary rank-matching rule are carried.

If the rational spans of all columns assigned to $P$ and of all columns assigned to $D$ intersect trivially, the rational image dimension is additive at every level. The two models then have identical normalized rational rank by the equality of margins. Subtracting the image lengths from $h$ times that common rank proves the literal truncated Smith loss is **at most** the auxiliary loss at every prime and depth. Taking full depth and summing with weights $\log p$ proves the same comparison of total finite-place index on this class of maps. The requirement concerns the complete rational column spans, and is stronger than requiring individual columns to be primitive. Without it there is no general direction for the torsion comparison, since the rank may change too.

For one column on each flag the analogous one-sided bound on log covolume of the raw real image holds in the displayed orthogonal coordinate metric: the volume of the lattice generated by two columns is at most the product of their individual volumes, including the collinear case by the gcd. This argument makes no general real claim for arbitrary many-column arrays.

These are inequalities about original literal maps, not equality of score laws. They give a source lower bound whenever one is available on the calibrated auxiliary image, and an index upper bound in the transverse case. They neither identify the auxiliary discrete flag with the balanced carrier's earlier discrete quotient, whose physical partition label may coincide, nor give a transfer for a third flag or for a full signed or unbalanced tensor product.

### Retaining the other literal columns in these tests

The finite comparison can also include fixed columns on the actual anchor flag and any raw spectator independent of the two score slots used in the rank sort. Condition on the anchor level and on those raw spectator coordinates. The positive-branch association argument and the marginal identity hold in each such slice, and the negative-branch comparison is an equality. The added columns have a fixed generated submodule $C$ on the slice. Subtract its length and apply the same submodularity proof to the images of $A_i,B_j$ in the target modulo $C$. Summing over the slices gives the image-length and rank comparisons with the actual retained anchor and spectator columns. For the finite-place index comparison the two rational column spans must be transverse **after** quotienting by the contextual rational span, in every possible slice. No comparison for a third unbalanced score sharing the slots of the two flags is implied.

There is a strict transverse example. At $P>9/2,\ D>41/10$, the [Boolean tail test](../astra63/G-011-boolean-gaussian-tail.md) forces the literal overlap to be smaller than the source-comparable auxiliary one by more than $10^{-6}$ in limiting normalized rank. On the fixed columns $(1,0),(1,p)$, for a prime $p$, each singleton image is primitive and the joint primitive cokernel is exactly $\mathbf Z/p$. The raw finite-place cost of the literal pair is therefore smaller than the auxiliary cost by more than $10^{-6}\log p$, and its image-length advantage at precision $p^h$ is greater than $10^{-6}$ for every $h\ge1$. This is an inequality on literal original maps, not a reconstruction of the missing native joint Gaussian law.

For bare rationally transverse arrays there is also a real analogue in the declared orthogonal metric. Choose orthonormal bases adapted to the nested rational spans of each column family separately. At a score cell the raw covolume of the sum is the product of the two separate covolumes times the square root of the corresponding Gram determinant of the concatenated bases. By transversality this Gram matrix is positive definite, and its log principal determinants are submodular (orthogonal projection gives the Hadamard–Fischer inequality). The same finite summation argument then bounds the literal raw log covolume below by the auxiliary one. It does not give a comparison of saturated covolumes, a quotient metric with arbitrary contextual columns, or an ordered real degree theorem.
