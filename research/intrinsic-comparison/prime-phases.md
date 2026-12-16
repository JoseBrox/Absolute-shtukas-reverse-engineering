# CP117-F. A canonical fixed-prime limit and the fate of the flat resonance

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-117-harmonic-projection.md) · [Projected operator](harmonic-projection.md) · [Original flat obstruction](flat-divergence.md)

Fix a prime $p$. We prove existence of the harmonic residue rank limit without a variance assumption. We give a convergent calculation from finite matrices and scalar normal probabilities. It replaces the flat subsequence analysis at a prime by a uniform distribution of logarithmic weights. It also excludes the **single large summand mechanism** of CP116-D in this decomposition. Interactions of many small summands remain, so this is not a proof of vanishing torsion.

## 1. Statement

Use the tensor product of planes with common positive weights $w_l$, axes and diagonal, three arbitrary lists of fixed thresholds, and any fixed scalar array over $\overline{\mathbf F}_p$. Take the normalized dimension of the sum of its marked column images as in [CP117-R](harmonic-rank.md). We allow any fixed finite list of such readings. They include the kernel $k_{\mathbf F_p}$ of the four-cut map by elimination and subtraction of known input dimensions. Put
$$
      \theta_l=\log_p(w_l)\bmod 1,\qquad
      \mu_n=\sum_l w_l^2\delta_{\theta_l}.
$$
Ignore zero factors, which just repeat the array. Suppose $\max w_l\to0$, $\sum w_l^2\to1$ and $\mu_n$ converges weakly on the circle to a probability measure $\mu$. Then **every such rank converges and the limit depends on the weight sequence only through $\mu$**. In the harmonic case $\mu$ is uniform, and the limit is effectively approximable for rational cutoffs and computable finite-field inputs. No complexity bound is intended.

Indeed for $w_l=(lH_n)^{-1/2}$ the phase is a translate of $-(\log l)/(2\log p)$ modulo one. Replacing the sum with weights $1/l$ by integration with $dx/x$ costs $O_p(1)$ before division by $H_n$ on each fixed Lipschitz test, uniformly in the translate. This follows on each unit interval by a derivative or Lipschitz bound of order $l^{-2}$. The integral averages a periodic function over an interval of growing length. The conclusion transfers in mean to the actual random common packet by the sorted comparison in CP117-R §3. It applies also to infinitesimal arrays with the same limiting phase law after any relabeling of tensor positions.

## 2. Rounding and a single phase

Fix a finite partition of the circle into short arcs with endpoints of zero $\mu$ mass. Choose a representative $\theta$ in each arc and round each weight to a number in $p^{\theta+\mathbf Z}$ using the short signed displacement from its phase. For maximum arc length $\delta$ the squared coefficient error is at most $(p^\delta-1)^2\sum w_l^2$. The limiting variance $v$ within a bin is the integral of $p^{2(\theta-\theta_l)}$ against $\mu$ on the bin, with that signed displacement. Discarding a bin of zero limiting variance has negligible effect. In each column's splitting a uniform word gives exactly the squared coefficient error as mean square score change. Thus the limsup fraction of changed words per threshold is bounded by
$$
             2t/\sqrt{2\pi}+(p^\delta-1)^2/t^2                 \tag{1}
$$
for $t>0$, using the original normal limit. Sum over columns for the rank estimate. This proves it suffices to treat a fixed number of exact phases with infinitesimal weights. For the uniform distribution all the bin variances are explicit elementary integrals. Take the mesh to zero only **after** the fixed-bin limit.

In one bin choose a small fixed $h\in p^{\theta+\mathbf Z}$. Write all weights as $s p^i$, $0\le i<\ell$, where $s$ is the smallest weight and $L=p^\ell=h/s$ tends to infinity. Let $V$ denote the natural algebraic $\mathrm{SL}_2$ representation in characteristic $p$. Regard each plane with weight $sp^i$ as the $i$th Frobenius twist $V^{(i)}$ with torus weights scaled by $s$. This is an exact simultaneous description of the three flags. The conjugating matrices for the axes and diagonal can be taken over the prime field and are unchanged by twisting. Weight decompositions are for the algebraic torus over the algebraic closure, not just for its finite group of rational points.

Use the same representation theory as [CP116-D §2](flat-divergence.md). Specifically use [Sutton, Tubbenhauer, Wedrich and Zhu, Example 2.2(d), Remark 2.11, Propositions 3.3(a) and 3.4(a)](https://arxiv.org/pdf/2105.07724#page=11) at $q=1,\ \ell_{\rm paper}=p$. We write $T(v-1)$ for the indecomposable tilting module of highest weight $v-1$, and $[L]=z^{L-1}+z^{L-3}+\cdots+z^{1-L}$. Pad the bin by $T(L-1)$, with character $[L]$ and all scores of absolute value below $h$. The padded tensor is tilting. To see this, write $T(L-1)$ as the product of the $\ell$ twists of $T(p-1)$, starting with twist zero. Process from largest exponent downwards. At each step $T(p-1)\otimes M^{(1)}$ is tilting for tilting $M$, by the tensor product formula on each indecomposable. Tensoring with all the untwisted copies of $V$ at that step preserves the property. This padding avoids assuming that an arbitrary Frobenius twist is tilting.

## 3. Compressing the individual summands

Take the decomposition into $T(v'-1)$ with probability proportional to total dimension, counting multiplicities. Put $a=\lfloor v'/L\rfloor$. For $a\ge1$ the tensor product theorem gives
$$
   T(v'-1)=T(a-1)^{(\ell)}\otimes R,\qquad
   \operatorname{ch}R=[L]\prod_{i<\ell:r_i\ne0}
                           (z^{r_i p^i}+z^{-r_i p^i}),           \tag{2}
$$
up to isomorphism, where $r_i$ are the base-$p$ digits of $v'\bmod L$. The character follows by the signed-digit formula of the cited propositions or by multiplying the lower digit factors. The weights of $R$ have absolute values below $2L$. Drop its scores, retaining its dimension as multiplicity. For $a=0$ drop all scores, which are below $h$ in absolute value. Thus the compressed bin uses the ordinary $T(a-1)$ at scale $h$ when $a\ge1$ and a trivial label when $a=0$. The tensor factorization in (2), not just the character, identifies the simultaneous flags.

For several bins take independent dimension-weighted choices. Before padding, giving the padding factors zero scores just repeats the original inputs. Turning on padding changes all scores in each flag by at most $\sum h$ in that flag's splitting. Dropping the lower factors in the module decompositions next changes scores by at most $2\sum h$ in a possibly different splitting. Hence the total rank error for each column is at most the sum of the two band masses, respectively of radii $\sum h$ in the unpadded distribution and $2\sum h$ in the padded one. The second is bounded by the mass of radius $3\sum h$ in the unpadded distribution. The latter distribution tends to a centered Gaussian of variance the sum of the fixed bin variances. Thus for fixed bins the limsup error tends to zero effectively as all $h$ tend to zero. This argument only uses closeness separately for each input flag, since changing a sum of images costs at most the sum of their rank distances.

## 4. Recovering the law of the retained integer

Let $P_n(u)$ be the torus weight probabilities of the padded bin before scaling by $s$. Let $\pi_n(k)$ be the **subprobability** of the torus weight $k$ on the compressed modules with $a\ge1$, taking dimension weights as above and omitting the $a=0$ cases. Write $q_n(u)=P_n(u)+(P_n(u-1)+P_n(u+1))/2$. Then for every integer $m\ge1$,
$$
 Lq_n(mL)=\pi_n(m)+\tfrac12\pi_n(m-1)+\tfrac12\pi_n(m+1).       \tag{3}
$$
Indeed in (2) condition on a compressed weight $k$. The original weight is $kL+\sigma+U_L$, where $\sigma$ is a symmetric sum of independent signed digit terms with $|\sigma|<L$ and $U_L$ is uniform on the $L$ weights of $[L]$. The smoothed kernel of $U_L$ multiplied by $L$ is one at integer distances strictly less than $L$, one half at the two endpoints, zero beyond. Thus $k=m$ contributes one and $k=m\pm1$ each contributes one half by symmetry. Omitted modules have largest weight at most $L-2$ and cannot contribute.

By conditioning instead on the unpadded word, the left side in (3) tends to
$$
        \Pr\big((m-1)h<G<(m+1)h\big),\qquad G\sim N(0,v),        \tag{4}
$$
since the padding itself supplies $U_L$ and the bin has positive limiting variance $v$. This uses the ordinary central limit theorem, without a local limit hypothesis at the lattice spacing.

The dimension-weighted laws of $a$ are tight with a Gaussian tail at fixed $h$. For $a\ge A\ge1$ the full summand has $v'\ge AL$ and leading digit term $M>v'/2$ (or $M=v'$). By the signed character formula its weight is uniform on $[M]$ translated by a symmetric shift. For $M\ge4$ at least one eighth of its weight mass lies at absolute weight at least $M/4$ by using the sign of the shift and the outer part of the interval. Consequently the limiting upper tail probability at $A$ is at most
$$
                  8\Pr(|G|\ge Ah/8-h)                            \tag{5}
$$
by removing padding. The right side may be capped at one.

Every subsequential law gives a symmetric summable $\pi$ solving (3) with (4) on the left. It is unique. The difference on nonnegative integers solves $x_{m+1}+2x_m+x_{m-1}=0$ for $m\ge1$, so is $(-1)^m(c+dm)$ and must vanish by summability. The dimension-weighted mixture of $T(a-1)$, $a\ge1$, is itself determined by $\pi$. For a direct proof truncate to $1\le a\le A$. The character columns at nonnegative weights $0,\ldots,A-1$ are triangular with highest coefficient one before division by dimension. Dimensions are at most $2A^2$ by the signed formula, since the number of sign choices below the leading digit is at most $2^{\lfloor\log_p A\rfloor}\le A$. Thus the inverse on probabilities has entries bounded by $2A^2(A-1)!(2A^2)^{A-1}$ by cofactors. Tail errors from (5) beat this growth. Sending $A$ to infinity recovers all probabilities and assigns the remaining mass to $a=0$. This proves convergence of the compressed law, including in total variation.

There is an effective version. Use (3) backwards from two consecutive negligible values of $\pi$, bounding their errors by (5) since a weight $k$ requires $a\ge |k|+1$. The homogeneous recurrence propagates the endpoint errors at most linearly in the distance. Use a sufficiently distant endpoint for the requested accuracy on $0,\ldots,A-1$, then use the character inverse bound and (5). Normal probabilities can be enclosed by integrating Taylor bounds on compact intervals with the usual Gaussian tail bound. At fixed finite cutoffs in the computation one can take $h=p^{j/M}$ with integer $j,M$ and rational thresholds, so comparisons of the finite scores including ties are algebraic. To compute ranks on $T(a-1)$ one may even avoid explicit idempotents. In the split additive group of tilting modules that module is the ordinary tensor power $V^{\otimes(a-1)}$ minus an integral combination of smaller such powers, by triangularity of characters and uniqueness of the decomposition. **Unnormalized** ranks of our marked arrays are additive on module direct sums and invariant under the module isomorphisms. Hence these finite signed expansions can be used one bin at a time, before dividing by the dimensions. No claim of efficient numerical convergence is made.

For fixed rounding, any subsequential limits of the original rounded ranks therefore lie within the explicit error of the same compressed limit. Sending the padding scales to zero proves uniqueness. Sending the mesh in (1) to zero proves the theorem, and the estimates give arbitrarily accurate finite problems for the harmonic case.

## 5. Which part of the flat obstruction disappears?

In CP116-D a single large twisted factor acts against a residual score range, giving a kernel of fixed relative size on the selected summands. In this decomposition let $D_j$ denote the largest absolute scaled weight in the **entire** summand chosen on bin $j$, including its lower digits. For any fixed $\epsilon>0$ the argument of (5) gives
$$
 \limsup_n \Pr(\max_j D_j\ge\epsilon)
       \le 8\sum_j\Pr(|N(0,v_j)|\ge\epsilon/8-h_j).
$$
For $m$ equal arcs and the harmonic law $v_j\le p^{2/m}/m$. Take $h_j\to0$ first, then $m\to\infty$. The right side tends to zero exponentially in $m$ at each fixed prime, by the Gaussian tail bound. In this decomposition any one twisted tensor factor has maximum absolute score bounded by the largest absolute weight of the summand containing it, since the extrema of the tensor factors add. In particular a positive dimension fraction with one factor of fixed macroscopic size does **not** survive these arbitrarily accurate harmonic approximations. A point mass in the phase law has no such estimate.

This proves a precise distinction from the flat argument. It does not imply a bound on the kernel of the product of all the small factors, a comparison with the rational kernel, or summability over $p$ or deeper primary layers. The dependence of the mesh on $p$ in (1) also prevents a uniform-prime inference. These are separate questions about the limiting ranks, despite their existence at each fixed prime.
