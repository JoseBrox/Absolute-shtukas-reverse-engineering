# CP120-S. Integral flags with adjustable quotient scores

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-120-all-primes-and-new-flags.md) · [Earlier rank reduction](harmonic-rank.md) · [Ordered comparison](shift-prices.md)

## 1. What changes

We give a different integral realization of an arbitrary finite number of opposite Gaussian flags on one tensor packet. The local letters are larger than the old planes. The three-color case preserves the limiting pair ranks, Gaussian regradings and independent refinement by nonnegative amplitudes. **It changes joint ranks.** In particular it is not a solution of [CP115-B](flag-balance.md) on the original letters. [CP120-R](radial-loss.md) now obstructs that condition in every positive characteristic.

The main feature is that one fixed collection of integral matrices admits many different auxiliary orderings of the ambient basis. The ordering is used only in proving rank estimates. Neither the matrices nor the actual marks change when a different estimate is needed.

## 2. A finite construction

Take $q\ge2$ colors, integers $m\ge3$, $L\ge2$, and a finite list $\mathcal D$ of tuples $d=(d_1,\ldots,d_q)\in(\mathbf Z/m)^q$. Use all tuples for permutation symmetry. Set
$$
     E=\mathbf Z^{\{0,\ldots,L-1\}^{\mathcal D}}\otimes\mathbf Z^{\mathbf Z/m}.
$$
Write $S_d$ for the forward shift in coordinate $d$ of the box, zero at its far face, and $P$ for cyclic shift by one on the last index. For color $i$ use the columns of
$$
               B_i=1+\sum_{d\in\mathcal D} S_d\otimes P^{d_i},
     \qquad    t(j)=\sqrt2\cos(2\pi j/m)                                  \tag{1}
$$
as an adapted basis, giving the column indexed by $(x,j)$ score $t(j)$. Order the basis by decreasing score for the upper filtration. The sum of shifts increases total box coordinate, so $B_i$ is unimodular by a finite geometric series. Every step is primitive. Uniform scores have mean zero and variance one. The scores are real labels only. The matrices are integral. Permuting colors acts by a single coordinate permutation on the box carrying the flags exactly to the permuted flags. Extra colors are allowed by letting $q$ grow with the stage and testing fixed finite lists.

**Auxiliary ordering lemma.** Fix any $d\in\mathcal D$. Order the ambient coordinate vectors by increasing $x_d$, then by any fixed tie order. Use the complete increasing flag of their successive spans. Write $T_i(x,j)$ for the induced score at that quotient in color $i$ over any field, as in [CP115-D §2](strict-tail.md). Under uniform choice of $(x,j)$,
$$
       \mathbf E|T_i(x,j)-t(j-d_i)|^2\le 16/L.                             \tag{2}
$$
Indeed at $x_d>0$ the column from $(x-e_d,j-d_i)$ has that row with coefficient one and all its other rows strictly earlier. Thus $T_i\ge t(j-d_i)$ there. Both lists have the same mean since induced scores on a complete flag give a permutation, with ties, of the scores of the original filtration. Their negative difference is supported on at most $1/L$ of the rows and has magnitude at most $2\sqrt2$. The positive and negative parts have equal means. This proves (2). In particular no pivot involving division by a large or field-dependent integer is used. It is important to allow the exceptional face. The argument does not assert that all three flags split in the coordinate basis.

The model scores $t(j-d_i)$ have Gram matrix
$$
             C_{il}=\cos(2\pi(d_i-d_l)/m).
$$
Hence every list of planar unit vectors is available to arbitrary accuracy in one geometry as $m,L\to\infty$. For nonnegative lengths $\lambda_i$ satisfying $\max\lambda_i\le\frac12\sum_i\lambda_i$, some such vectors satisfy $\sum_i\lambda_i v_i=0$. One proof is that the attainable lengths of a sum of planar vectors of given lengths form the interval from the positive part of twice the largest minus the sum to the sum. Add one vector at a time and use connectedness and the triangle inequality. Rounding directions and (2) give
$$
       \left\|\sum_i\lambda_i T_i\right\|_2
                \le (\pi/m+4/\sqrt L)\sum_i\lambda_i .                     \tag{3}
$$
This works simultaneously over every field. The auxiliary ordering may depend on the lengths.

## 3. Tensor packets and the rank theorem

At stage $n$ take any finite tensor product of copies of (1) with all directions, $m,L\to\infty$, and nonnegative position weights $w_l$ with $\sum w_l^2\to1$, $\max w_l\to0$. Use the same color on each factor in that color's filtration, multiply the local scores by $w_l$ and add before taking an upper cut. Simultaneous permutations of colors are allowed separately at each position. The central limit theorem gives the standard normal law by uniform boundedness of local scores. No particular relation of the three growth rates is needed. We use $b$ for the resulting tensor rank.

Take any fixed scalar space $V$ over a field with $q$ filtrations $V_i(t)$ given by bases with masses $u_{ij}\in[0,1]$, as in [CP117-R §1](harmonic-rank.md). The step at $t$ uses weights at least $t$. Write $A_i$ for the corresponding sums of basis vectors tensored with the packet cuts at $F^{-1}(u_{ij})$. Use full and empty for the endpoints. Write $d(W)=\sum_i\int_0^1\dim(W\cap V_i(t))\,dt$. Then
$$
        \lim b^{-1}\dim\sum_i A_i
                =\min_{W\subseteq V}\{\dim W+d(V)-d(W)\}.                 \tag{4}
$$
For arbitrary scalar columns in a color take $V_i(t)$ spanned by the columns active there. Process them in decreasing mass order and retain new independent vectors. This does not change the actual image since the steps are nested. Full scalar columns can be included as another constant color. All rows and colors in (4) are fixed before the limit, without any universal bound on their number.

**Proof.** We supply the changes to the maximum proof of CP117-R and the argument for the larger number of colors. Let $k(u)$ be the limsup normalized kernel for the sum on the color images, taking the supremal limsup over all admissible arrays of this construction with these scalar bases. Equivalently a maximizing sequence can be chosen by diagonalization, with errors in variance and maximum weight at most $1/n$ and local parameters at least $n$. The function is Lipschitz in the sum of absolute changes of masses by the marginal normal convergence and intersection of steps. Every sequence with convergent masses is bounded above in limsup by its value there. The lower bound $\max_W(d(W)-\dim W)$ on the kernel holds along every sequence by restricting the sources to $W$. The upper bound will prove convergence.

For any $0<\delta<1$ and any Gram matrix $C$ of planar unit vectors one has
$$
  k(u)\le\mathbf E k(u'),\qquad
  u'_{ij}=F\left(\frac{F^{-1}(u_{ij})-\sqrt\delta\,Z_i}
                             {\sqrt{1-\delta}}\right),\quad Z\sim N(0,C),   \tag{5}
$$
with endpoints fixed. Take a prefix of total variance tending to $\delta$. Apply the auxiliary ordering on each of its factors with the same rounded directions. For a single quotient the remaining flags are shifted by the induced scores, by splitting that auxiliary flag with each color separately. The associated graded map can only lose rank. Iterating this argument gives the expected upper bound over independent uniform quotients as in CP115-D (2). The joint shifts tend to $\sqrt\delta Z$ by (2), centering, boundedness and the scalar central limit theorem on every linear combination. The remaining weights rescaled to variance one are again admissible. Compactness of the mass cube and the sequential upper bound justify passing to the expectation. This use of a supremal limsup avoids imposing an exact self-similarity hypothesis on the array.

When $d(V)=\dim V=r$ and $d(W)\le\dim W$ for all $W$, put $\lambda_i=\sum_j I(u_{ij})$ with $I=\phi\circ F^{-1}$ extended by zero at the endpoints. These lengths satisfy the polygon inequalities. Indeed the list $1-u_{1j}$ padded by zeros **majorizes the concatenation of all the other lists**. Their totals agree. For $k\le r$ take the span of the basis vectors of the $k$ largest other entries, of dimension $l\le k$. The degree from the other colors on it is at least their sum, and the first contributes at least the sum of its $l$ smallest weights by the dimension formula. Thus the chosen sum is at most the $l$ largest deficits of the first list, and hence at most the $k$ largest. Larger prefixes are immediate. By concavity of $I$ and symmetry $I(x)=I(1-x)$, this gives $\lambda_1\le\sum_{i>1}\lambda_i$. Repeat with each color. Concavity follows by $I''=-1/I$ in the interior, and the majorization implication by comparing sums of $(x-t)_+$ and interpolating piecewise linearly.

Here are details of the maximum step so that the scope of (4) is explicit. Induct on $r$. If a proper nonzero $W$ maximizes $e=d-\dim$, splitting along $W$ bounds the kernel by the sum of the two kernels for $W$ and $V/W$. Their maxima are $e(W)$ and zero, since quotient excess is the difference of excesses. The scalar bases for intersection and quotient filtrations can be fixed in the prescribed order, also through ties.

If a balanced point as above has positive $k$, choose $\eta>0$ small and maximize
$$
        k-\eta\sum_{ij}u_{ij}(1-u_{ij})-N(d(V)-r)^2
$$
on the ordered cube with the proper subspace inequalities. Along a subsequence as $N\to\infty$ the maximizers approach a balanced point with positive $k$ and strict proper inequalities by induction. Only finitely many dimension patterns occur, so there is uniform proper slack there. Some weight is interior, since at endpoints alone the constraints force directness of the active constant sources. Write $D=d(V)-r$. Move a cluster of weights tending to the same interior value in one color by the common amount that corrects $D$. This costs $|D|$ in sum distance and preserves the orders and slack. Maximality gives $N D^2\le (1+\eta)|D|$. The corrected lengths close a polygon, and the change in lengths is $O(|D|)$ by bounded derivative near that cluster. Choose those closing directions in (5) at the uncorrected point.

For fixed large $N$ each new mass has expectation its old value and $(u'_{ij}-u_{ij})/\sqrt\delta\to I(u_{ij})Z_i$ in mean square by Taylor expansion, with endpoints fixed. The probability of leaving the proper constraints is $o(\delta)$ by slack and Gaussian tails. Subtract the maximizing inequality from (5), divide by $\delta$ and let $\delta\downarrow0$. This gives
$$
      \eta\sum_{ij} I(u_{ij})^2
             \le N\left|\sum_i\lambda_i v_i\right|^2=O(N^{-1}),
$$
impossible at the interior cluster. Finally if only zero maximizes $e$, raise the masses toward one until the first nonzero tie. The kernel there vanishes and bounds the original one. If only $V$ maximizes, decrease toward zero until the first smaller tie. The image there fills in limiting rank and the original one is no smaller. This proves (4).

## 4. Operations and checks

* There is an optional exactly self-dual version. At every site use $E\oplus E^\vee$ with the unimodular hyperbolic pairing, giving the second summand the dual bases with negated scores. The orthogonal of a closed upper step at $a$ is the strict upper step at $-a$. Use the given quotient ordering on the first summand and its dual in reverse order on the second. The latter induces precisely the negatives of the former scores in reverse order, as seen by adapting the two flags together in each color. Means, marginal variance and the joint second moments in (5) are unchanged. Thus the whole proof applies. This is a separate choice of local label with identical limiting arithmetic by [CP120-U](shift-universality.md).

* Two different colors are opposite in the limiting ranks by (4) in one scalar dimension. Their entire paired Gaussian law is countermonotone by the intersection ranks. Triple addition has exactly the dimension obstruction at every fixed set of thresholds. At equal mass $1/3$ the rational and all primary kernels vanish in normalized units by Smith form. In the [projected four-cut test](harmonic-projection.md) the two-row scalar columns have masses $u,1/2,1/2,1-u$. The coincident scalar line has mass $1$, the other two lines have mass at most $1$ each and the total is two, including in characteristic two. Thus this kernel and all its fixed-depth costs vanish as well.
* Arbitrary changes of the common infinitesimal weight list preserve (4). For the stronger conclusion about all generated expressions and truncated prices use harmonic weights. Give all copies the same local box at each stage. The [CP111-R §1](replicated-degree.md) sorted matching of a fixed nonnegative unit vector of replica amplitudes times the harmonic list to the padded original list has vanishing squared error. The same tensor permutation serves every color, and local relabelings are integral permutations. In a single color's splitting the mean squared score error is exactly the squared coefficient discrepancy. Mark disagreement is bounded by the mass of a shrinking band and Chebyshev's bound, taking the stage limit before shrinking the band. Zero coefficients give genuine tensor padding. Thus the refinement preserves ranks, distances and every fixed-modulus cost on all finite generated expressions by [CP111-D §1](column-degree.md). Several disjoint packets can be refined independently. For common random absolute harmonic coefficients first apply the [sorted comparison](pascal-boxes.md) to deterministic ones, conditioning on the amplitudes. This argument uses a common amplitude list within a packet.
* For a fixed number of independent copies, uniform word sampling in a tensor splitting gives their product law. In particular Gaussian scores sum with the stated variances, and independent refinements commute with disjoint tensoring. A common color permutation on one copy acts on every input using it. The model does not identify a cut using an arbitrary new function of several alphabets with a color of one of them.

The [ordered proof](shift-prices.md) prices arbitrary differently shifted occurrences on this same packet. The [product proof](shift-products.md) specifies how far the comparisons extend when the matrix mixes several packets. Changing the local lattice letters is essential to these claims.
