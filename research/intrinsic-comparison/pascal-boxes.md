# CP114-H. Arithmetic reduction of harmonic triples to products of Pascal matrices

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-114-random-flags-flat-triples.md) · [One weight class](flat-triples.md) · [Reflection bound](reflected-cuts.md)

**Subsequent result.** [CP115-D](strict-tail.md) proves strict separation of the harmonic and flat three-arm relation dimensions throughout the open low region. The proposed lower bound at the flat tail therefore fails for harmonic weights. See [CP115-A](gap-prices.md) for updated arithmetic ranges.

The flat calculation can be used on unequal weights at the cost of retaining several layer indices. Here is a sufficient arithmetic problem for the **original** harmonic model. The number of indices needed for a fixed relative precision is logarithmic in the stage length. The resulting matrices can still be large. The proof gives inequalities in the correct direction at every modulus.

## 1. The finite reduction

Group the tensor positions of [CP114-R (1)](reflected-cuts.md) by absolute weights $w_j$, of multiplicities $n_j$, for $1\le j\le m$. Use the actual word interval $\mathcal R$ and down-set $\mathcal D$ of that note. Thus for count vectors $k,l$ the row and column conditions now depend only on $w\cdot k,w\cdot l$. Write $N=\sum n_j$. For $0\le s_j\le n_j/2$ retain the subbox
$$
     s_j\le k_j,l_j\le n_j-s_j,\qquad
     k\in\mathcal R,\ l\in\mathcal D .
$$
Use the matrix and multiplicity
$$
 P_s(k,l)=\prod_{j=1}^m\binom{k_j-s_j}{l_j-s_j},\qquad
 b_s=\prod_{j=1}^m\left(\binom{n_j}{s_j}-\binom{n_j}{s_j-1}\right).
$$
A binomial coefficient outside its natural range is zero. Let $T_s$ be the torsion of its cokernel, also defined for empty row or column sets. Then the original projected matrix $A$ and extra group $T$ satisfy
$$
 \operatorname{rank}_{\mathbf Q} A=\sum_s b_s\operatorname{rank}_{\mathbf Q}P_s,
 \qquad
 \ell_M(T)\le\sum_s b_s\ell_M(T_s)
 \quad\text{for every }M,                                      \tag{1}
$$
where $\ell_M(G)=\log|G/MG|$. The full log-order bound follows as well.

**Integral triangular form.** Use the product of the integral ballot bases of [CP114-G §1](flat-triples.md) separately on each layer tuple. In one group formula (1) there still holds as a formula for the output function $b_{J,k}$, even if $J$ is too large to label an output basis vector. When $k\ge l$, failure of that label condition implies $n-k<|J|$. Every vector in the output basis then has smaller label size. Thus the product matrix is triangular by total label size. At equal size there is no mixing and the diagonal blocks are precisely the $P_s$ with the stated repetitions.

**Rational splitting.** The equality of ranks needs a separate proof. For one group of size $n$ let $E$ send a subset to the sum of its one-element extensions, and let $D$ be its transpose. On size $k$, $DE-ED=(n-2k)I$ by counting. Thus $E$ below the middle is injective by taking inner products. For each $s\le n/2$ choose a rational basis of $\ker D$ in degree $s$. Its size is $\binom ns-\binom n{s-1}$. Each basis vector $v$ gives the chain $v_i=E^iv/i!$ with
$$
 Dv_i=(n-2s-i+1)v_{i-1}.
$$
The vectors remain nonzero through $i=n-2s$ and vanish at the next step, by the recurrence and the positive definite inner product. At a fixed layer different starting degrees give orthogonal subspaces by moving powers of $E$ to the opposite side as $D$. Within one starting degree the maps are injective throughout the indicated range. The dimensions telescope to the layer dimension. The inclusion operator from $l$ to $k\ge l$ is $E^{k-l}/(k-l)!$, hence gives precisely the Pascal coefficients in these chains. Tensor over groups. This proves rational splitting, without claiming the change of basis is integral.

**Truncation.** For any integral matrix $B$ of rational rank $r$ the truncated log order of the torsion of its cokernel is $r\log M-\log|\operatorname{im}(B\bmod M)|$. In triangular form the cardinality of the image is at least the product of the diagonal image sizes. Project first onto an outside row block with only its diagonal contribution and then use the image of the remaining columns in the kernel. Induction applies to rectangular blocks as well. This proves (1).

Equivalently normalize each box by $D_s=\prod_j(n_j-2s_j+1)$. The weights $2^{-N}b_sD_s$ sum to one by the chain count. A single-group box in the orientation of CP114-G has zero cost. For several groups the box is a product evaluation matrix on a **weighted** strip. In general its torsion does not vanish. The weights $(1,1,1,1,2)$ and thresholds $(1,1,1)$ already force such a contribution by (1).

## 2. Why geometric bins suffice for the raw harmonic problem

For one normalized harmonic packet order the actual absolute coefficients decreasingly. They can be replaced **for each fixed modulus in the limit** by
$$
                      a_i=(iH_N)^{-1/2},\qquad 1\le i\le N.
$$
For one block this is exactly the [sorting lemma of CP113-X §4](sixteen-letters.md) applied to $V_i=Z_i^2$, using $(\sqrt x-\sqrt y)^2\le |x-y|$. The expected squared Euclidean discrepancy tends to zero. For any fixed finite vector of packet amplitudes of squared sum one, first do this separately, then sort the deterministic scaled lists by [CP111-R (1)](replicated-degree.md). Equivalently compare both to the padded one-block list and use $H_{q n}/H_n\to1$ for a fixed number $q$ of blocks. The same simultaneous tensor permutation serves the three arms after clearing local relabelings. Padding by zero coefficients is harmless.

For $\epsilon>0$ round each $a_i$ down to the next value of $a_1(1+\epsilon)^{-j}$ for integer $j\ge0$. At most $2+\log N/(2\log(1+\epsilon))$ distinct values occur. The extra squared discrepancy is at most $\epsilon^2$. A uniform word in each arm's own splitting gives mean squared score error equal to the squared coefficient discrepancy. For a fixed cutoff, disagreement is bounded by the probability of lying within a buffer $b>0$ in the original Gaussian plus the squared error divided by $b^2$. The former is at most $2b/\sqrt{2\pi}$ in variance-one units. Thus the rank discrepancy vanishes on taking the stage limit, then $\epsilon\downarrow0$, then $b\downarrow0$. This proof does not assume the rounded normal law at each fixed precision. Exact endpoint conventions are allowed. The same estimate works conditionally on independent displacements.

For the projected group one can work directly with the sum of the three primitive marks. Its truncated cost is its normalized rational sum rank times $\log M$ less the normalized log size of the image of the three marks modulo $M$. A change of marks of total rank distance $\eta$ changes each term by at most $\eta\log M$, using their primitive intersections before reduction. This is the contraction of [CP111-D §1](column-degree.md). It works in dual coordinates as well. One may perturb rounded cutoffs infinitesimally to remove ties while retaining the closed steps. Preserve the strictly low pair-sum signs by taking perturbations small enough. On boundary regions use CP113-G directly.

Consequently, for the low and dual-low samples of a normalized packet the following bound suffices for [CP113-T (5)](three-cut-cost.md):
$$
 \sup_{M\ge1}\limsup_{\epsilon\downarrow0}\limsup_{N\to\infty}
    \mathbb E\sum_s\frac{b_s D_s}{2^N}\,
                  \frac{\ell_M(T_s)}{D_s}
   \ \le\ \sum_{i=1}^3 H_{\rm bin}(r(U_i)).                      \tag{2}
$$
Use zero on split samples, and actual pre-repetition averaged ranks on the right. The bound is **open**. It is sufficient, since (1) can overestimate torsion. In particular failure of (2) would not refute the original test. Precision is taken to zero before the supremum in $M$. The cost of the approximation itself grows with $\log M$, so it cannot justify a uniform full-stage estimate by simply taking one mesh. A rational lower bound at the tail in CP114-R would be another sufficient route. In contrast with torsion, the rational ranks in (1) are exact.
