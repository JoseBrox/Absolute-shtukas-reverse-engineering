# CP117-R. One variance condition gives the rank of every repeated three-color array

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-117-harmonic-projection.md) · [Four cuts](harmonic-projection.md) · [Finite question](flag-balance.md)

**CP-118 update.** [CP118-V](prime-balance.md) refutes CP115-B at two and three, and [CP118-R](collective-loss.md) refutes the general subspace rank formula there even with one scalar row. The implications below retain their stated hypotheses. The unconditional scalar descent and the need to compare actual ranks remain.

**Conditional result.** We reduce a whole class of comparisons on the original unequal-weight model to [CP115-B (1)](flag-balance.md). The condition concerns one complete auxiliary flag on a finite tensor power and three numbers. The conclusion allows a different shift in **each** occurrence of a color, arbitrary scalar matrices, arbitrarily many simultaneous levels, and any fixed field. It includes the projected four-cut problem. We do not assume that the equal-weight and harmonic rank laws agree. Indeed the [flat divergence](flat-divergence.md) prevents the proposed conclusion on all those integral labels.

## 1. The rank formula

Work over a field $K$. Write $E_n=(K^2)^{\otimes n}$, $b=2^n$. Use the three high lines given by the axes and their diagonal. Give position $l$ raw signed scores $\pm(lH_n)^{-1/2}$ with $H_n=\sum_{l\le n}1/l$, adding the scores across positions. Write $F$ for the standard normal upper tail, $z=F^{-1}$ and $I(u)=\phi(z(u))$ for the normal density at the quantile, extended by zero at the endpoints. Write $L_i(u)$ for the step of color $i$ above or at $z(u)$, with $L_i(0)=0,L_i(1)=E_n$. It has limiting normalized rank $u$. Each step is increasing in $u$.

Take a fixed scalar space $V$ of dimension $r$ with three filtrations of weights in $[0,1]$. Thus $V_i(t)$ is spanned by the vectors of some basis for color $i$ with weights at least $t$. Write $u_{ij}$ for the $r$ weights for color $i$. Use the corresponding basis vectors $v_{ij}$ to define
$$
 A_i=\sum_{j=1}^r v_{ij}\otimes L_i(u_{ij})\ \subseteq V\otimes E_n.
$$
This is independent of basis within the filtered space, since smaller steps are nested inside larger ones. It represents any list of columns using this one packet. Within a color, process the scalar vectors in descending order of mass, keeping exactly the independent ones and completing by zero weights. A discarded vector already has its step in the previous sum. The domain in the next formula uses these actual images $A_i$, counting internal redundancies separately if one wants the kernel on the original list.

For $W\subseteq V$ put
$$
 d(W)=\sum_{i=1}^3\int_0^1\dim(W\cap V_i(t))\,dt,\qquad
 e(W)=d(W)-\dim W,\qquad M=\max_{W\subseteq V} e(W).               \tag{1}
$$
This maximum includes zero and $V$ and involves only finitely many dimension patterns, even over an infinite field. The values for a subspace or a quotient always use intersection or image filtrations, respectively. In particular $d(V)=\sum u_{ij}$. The excess for a subspace of a quotient is the difference of the two excesses for its inverse image and the kernel.

**Theorem.** Assume CP115-B (1) over $K$. Then
$$
 \lim_n b^{-1}\dim\ker\left(\bigoplus_i A_i\longrightarrow V\otimes E_n\right)
       =M,\qquad
 \lim_n b^{-1}\dim\sum_i A_i=d(V)-M .                             \tag{2}
$$
The map is addition. This holds also in mean on the original common random absolute harmonic amplitudes. One can use an extension field for the hypothesis and for the maximization. The computed ranks on the left are invariant under extension for data defined over the smaller field.

For the lower bound on the kernel use just the sources restricted to $W$. Their limiting mass is $d(W)$ by simultaneous adaptation within each color to $W$ and the scalar flag. They map into $W\otimes E_n$. This also proves that the upper bound in (2) would be sharp for every list. The optimization is the subspace obstruction to full rank, in the spirit of subspace tests for matrix spaces. No genericity of the actual coefficient flags or maximum-rank existence theorem is used.

## 2. Why exactly three gradients suffice

Call data balanced if $e(V)=0$, $e(W)\le0$ for every $W$. Call them strict if the latter inequalities are strict on proper nonzero $W$. Set
$$
                       \lambda_i=\sum_j I(u_{ij}).
$$
For balanced data these three lengths satisfy the triangle inequalities.

Indeed split the second and third scalar filtrations simultaneously. Complement successive rectangles of intersections in the usual two-flag construction. Let $b_j,c_j$ be the paired weights and $t_j=1-b_j-c_j$. Applying the subspace bound to each coordinate line gives $t_j\ge0$. The first weight list majorizes the $t_j$. To see this, project onto any subset of $k$ of the paired coordinates along the others. The total degree of the quotient is at least $k$ by balance. Its first-color degree is at most the sum of the $k$ largest first weights, by the dimension of each projected step. Hence that sum is at least the sum of the chosen $t_j$, with equality on totals. Concavity gives
$$
              \lambda_1\le\sum_j I(t_j)
                      =\sum_j I(b_j+c_j)\le\lambda_2+\lambda_3.
$$
For the majorization implication one may compare sums of $(x-t)_+$ by taking maxima over prefixes, then interpolate the concave function on the finite list. The last inequality follows by concavity from $I(0)=0$. Permute the colors. This is the step that allows scalar rows of unbounded dimension.

The hypothesis CP115-B (1) is equivalent to arbitrarily small variance for **every** nonnegative triangle of coefficients, with no restriction on scale. For a strict triangle order its lengths $A\ge B\ge C>0$. Let $g$ invert $I$ on $[0,1/2]$. Raise $s$ from zero to $I(1/2)/A$. If $g(sA)+g(sB)+g(sC)$ reaches one we are done. Otherwise at the right endpoint $g(sB)+g(sC)-g(sA)<0$, while near zero it is positive. Indeed $g(x)\sim x/\sqrt{2\log(1/x)}$ by the elementary normal tail bounds obtained by integrating by parts. At a positive zero replace $g(sA)$ by $1-g(sA)$. This gives the required three masses summing to one, since $I$ is symmetric. Boundary triangles follow by continuity, or by resolving one plane along the longest color. The induced scores then have one sign opposite the other two. Uniform approximation on compact sets by a finite menu follows because each coordinate score has second moment one. This argument also explains why the repeated levels need no separate variance premise.

## 3. The local inequality in the harmonic limit

Fix the three ordered scalar bases. Let $k(u)$ be the limsup of the normalized kernel in (2). It is Lipschitz with constant one in the sum of absolute coordinate differences. Indeed change the input steps, bounding the change of kernel by the total normalized dimensions changed. For the finite stages the masses differ from their limiting coordinates uniformly by $o(1)$ by the central limit theorem with maximum weight tending to zero. This also allows arbitrary sequences of parameters tending to the same point.

For any finite auxiliary choice of [CP115-B §1](flag-balance.md), let $C$ be its covariance matrix on the three induced scores. With $0<\delta<1$ and $Z$ centered Gaussian of covariance $C$, define
$$
   u'_{ij}=F\left(\frac{z(u_{ij})-\sqrt\delta\,Z_i}
                                      {\sqrt{1-\delta}}\right) . \tag{3}
$$
Keep endpoints fixed. Within each color the transformation is common to all levels. We claim the **local** inequality
$$
                         k(u)\le\mathbf E\,k(u').                \tag{4}
$$
There is a point to check here. After the first logarithmic band, the remaining tail need not itself have the original limsup kernel. Instead use the **last** band $n^{1-\delta}<l\le n$ for the auxiliary choices, leaving a genuine initial segment with the exact harmonic normalization after rescaling. Apply the integral-free associated graded argument of [CP115-D (2)](strict-tail.md) to addition, using the filtration on the coefficient of the band tensored with the full scalar space. On an individual source use the scalar adapted basis and split the corresponding band flag with the auxiliary flag. Thus the graded map uses precisely the same scalar array with a common shift in each color. Kernel dimension cannot decrease on taking associated graded.

[CP115-B §2](flag-balance.md) realizes the finite template on disjoint tuples of this band. For clarity, if the squared weights are rational, allocate positions periodically in their proportions and group the entries of equal ordinal within each class. The $l$th position of a class of density $c$ is $l/c+O(1)$. Unmatched ends cost bounded harmonic sum before normalization. The common tuple coefficients have total squared mass tending to $\delta$ and maximum tending to zero. The induced quotient score errors from the $O(1)$ displacements have vanishing total variance since moving word scores uniformly moves each quotient score by at most the same amount. The elementary multivariate central limit theorem gives the innovations in (3). Approximate other finite templates by these as in CP115-B. On the remaining prefix the relative variance tends to $1-\delta$. The limsup functions of the finite kernels are bounded above uniformly by $k+o(1)$ on the parameter cube, by compactness and the sequential Lipschitz estimate. Taking expectations gives (4).

The same limiting ranks hold for the common random absolute amplitudes by the sorted mean-square approximation of [CP114-H §2](pascal-boxes.md) and [CP115-D §4](strict-tail.md). Indeed a tensor permutation preserves all three colors. In the adapted word basis of each source, the fraction of changed words is bounded by the mass in a threshold band plus the squared coefficient error divided by the squared band width. First pass to the limit at fixed band width and then shrink it. This even bounds the expected supremum over fields of the absolute changes in the normalized kernels. It does not exchange an unbounded determinant cost with the limit.

## 4. A maximum argument

Assume (2) in smaller scalar dimensions. Dimension zero is immediate. If $W$ is a nonzero proper maximizer in (1), the kernel is bounded by the two kernels for $W$ and $V/W$ added together, by the filtered source and target exact sequences. Their bounds are respectively $M$ and zero. This proves (2) in that case.

First consider the compact set of balanced data with the fixed scalar bases and weakly ordered weights. All its non-strict points have just been handled. Suppose $k$ is positive somewhere on it. Put $D=d(V)-r$, $B(u)=\sum_{ij}u_{ij}(1-u_{ij})$ and choose $\eta>0$ small enough that $k-\eta B$ is still positive at that point. On the **whole** ordered cube maximize
$$
                        k-\eta B-ND^2
$$
for $N\to\infty$, with the additional restriction $e(W)\le0$ for proper nonzero $W$. A limit point of maximizers is balanced with positive kernel and therefore strict. Work along such a subsequence. For all large $N$ the proper constraints have uniform slack by finiteness of the patterns. There is a coordinate strictly between zero and one at the limit. Otherwise every source is constant and $k=0$ under balance. Indeed in that case the scalar span of the three active subspaces has dimension at least the sum of their dimensions by its subspace constraint, and the sources split.

At the maximizer $u$ correct the total by moving a whole cluster of equal interior weights in one color, of size $m$, each by $-D/m$. Here choose all coordinates of that color tending to the chosen interior value, whether or not currently tied. Neighboring coordinates outside the cluster have a fixed limiting gap. This respects the orders and proper constraints and costs $|D|$ in the sum distance. Comparison to this balanced point gives
$$
                     N D^2\le(1+\eta)|D| .
$$
Only interior weights moved, so the change in $\lambda$ has norm $O(|D|)$ uniformly along the subsequence. By §2 and the variance hypothesis, at the maximizer we can choose a template with
$$
                   \left\|\sum_i\lambda_i Z_i\right\|_2=O(N^{-1}).
$$

Now hold $N$ and the chosen template fixed and apply (4) at arbitrarily small $\delta$. Each coordinate in (3) has mean its current value by Gaussian convolution, and
$$
       \delta^{-1/2}(u'_{ij}-u_{ij})\longrightarrow I(u_{ij})Z_i
                         \quad\text{in }L^2 .
$$
This follows by Taylor expansion for fixed interior coordinates and is exact at the endpoints. The ordered weights remain ordered. The probability of leaving the proper constraints is $o(\delta)$ since they have positive slack and a fixed change in a coordinate requires a Gaussian deviation of order $\delta^{-1/2}$. The penalized function is bounded for fixed $N$. The maximizing inequality and (4) imply
$$
 0\le \eta\,\mathbf E(B(u')-B(u))+N\,\mathbf E(D(u')^2-D(u)^2)+o(\delta).
$$
Divide by $\delta$ and let $\delta$ tend to zero. This gives
$$
             \eta\sum_{ij} I(u_{ij})^2
                       \le N\,\mathbf E\left(\sum_i\lambda_i Z_i\right)^2 .
$$
The right side tends to zero as $N$ grows while the left stays positive. This contradiction proves the balanced case. In particular the proof needs only an infinitesimal test at a putative positive maximum.

Finally, if only zero maximizes (1), increase all weights continuously toward one until some nonzero subspace first reaches excess zero. Before and at that time no subspace has positive excess. The resulting kernel has limit zero by either the proper-maximizer case or balance. The original kernel is no larger. If only $V$ maximizes, decrease all weights toward zero until the first tie with a smaller subspace. This preserves $V$ as a maximizer up to the tie. At the tie the formula already proved says the images span in normalized rank. The original span is no smaller. This exhausts the possibilities and completes the induction.

## 5. Scope

This is a conditional formula for ranks of sums of marked scalar columns on **one** common packet. It also computes ranks after adjoining scalar constants by including full steps. At a fixed prime it compares the actual residue array to the rational one if their scalar maxima agree. A characteristic-dependent scalar incidence or a change of rank in the matrix itself must still be charged. Nor does an arbitrary list of rational subspace expressions automatically have the same integral lattice as its unsaturated presentation. We make no unconditional claim of a degree or an unrestricted alphabet action from (2).
