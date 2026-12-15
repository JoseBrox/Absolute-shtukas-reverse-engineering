# CP111-R. A single replicated degree from ordinary column tests

Main/D · F0.7a / F0.7b · [Column criterion](column-degree.md) · [Reading it on tensors](priority-rays.md)

**Theorem.** Take the raw harmonic model of [CP105-R §§1, 2, 6, 8](four-letter-filtrations.md) on any finite supports from countably many interchangeable independent four-letter blocks. Use all products of their chain profiles, signed or positive, with unrestricted thresholds, sums on disjoint blocks, the whole-block permutations and independent alphabet moves of that model. Use as elementary rows the original steps, with zero and full. On each stage use its actual common lattice, saturation in that lattice, and [CP111-D (1)](column-degree.md) for all prime costs.

The following are equivalent for $\gamma=1$, and likewise with the stronger residual allowance for $\gamma=2$.

1. The ordinary successive-column estimate CP111-D (2) holds on elementary rows.
2. There is a system satisfying CP111-D including the graph and exact cut rules, unchanged by restrictions of lists, all the above moves, and **simultaneous independent replication on all generated subspaces**. Each block may even be replaced by finitely many disjoint copies with arbitrary fixed nonnegative amplitudes of squared sum one, separately relabeled. The replacement is common to the expressions compared. Equalities of subspaces and the degree descend through different such presentations.

Only the implication to existence is difficult. Item 1 is **open** in this generality. It is an inequality on ranks and losses, without a metric, a degree, tail convergence or assumptions that integral splittings for individual faces glue. We give its precise finite-modulus and placed-tensor versions below and in [CP111-P](priority-rays.md). The implication separates the arithmetic obstruction from independent powers. Changing labels by a permutation mixing different letters across a product of blocks is outside the model.

## 1. Refinements act on the integral rank data

An elementary reading on one block in the CP105 chart has scalar Gaussian center plus the two scores $\pm b|Z|$, with one of three primitive lines high. The zero amplitude convention gives a scalar flag. Different profiles on the same block use the same underlying Gaussians and lattice. Across blocks use tensor convolution of the scores. At stage $n$ each block is itself convolved from $n$ independent copies with weights
$$
     w_l^{(n)}=(l H_n)^{-1/2},\qquad H_n=\sum_{l\le n}1/l .
$$
Clearing a permutation or a relabeling on a copy is a simultaneous integral identification, equivariant on the common sample space. We use homogeneity only for nonnegative factors.

For a fixed refinement $c=(c_1,\ldots,c_m)$, $\sum c_j^2=1$, the ordered coefficient vector on the refined block is the decreasing rearrangement of $c\otimes w^{(n)}$. After zero padding,
$$
  \left\|(c\otimes w^{(n)})^\downarrow-w^{(n)}\right\|_2^2
       \le \frac{2(1+\operatorname{Ent}(c_j^2))}{H_n}.            \tag{1}
$$
This is the counting argument of [CP110-R §1](seven-replicas.md) applied to the squared weights. Importantly, the same permutation serves **every** profile on this block, even with different centers, amplitudes, orientations or thresholds. In a single column's own integral splitting a uniform word restores Gaussian signs. Thus coupled scores have equal variance and their difference has variance at most the original variance times the largest squared error in (1). For positive variance the average of the two scores is independent of their difference and has variance at least half the original variance. The probability of threshold disagreement is at most the largest coefficient error divided by $\sqrt\pi$, by the bounded normal density. For zero variance the steps agree. Tensor permutations and common Gaussian couplings are used across columns. A simultaneous adapted frame for three flags is unnecessary.

Telescoping rank contractions gives the result for all finite expressions. The fixed-modulus contractions of CP111-D §1 apply also after rational saturation. Hence the refinement induces an isometric embedding on generated rank classes preserving **each** truncated cost. It preserves (1) of CP111-D by taking a supremum after the equality. No comparison of stage totals is made. The same rank argument works over a fixed residue field on the corresponding reduced marks. In particular these assertions about the rank and truncated arithmetic data are unconditional.

## 2. Why a second limit is needed

An isometric embedding of the rank data need not be a symmetry of an additive height selected by compactness. One cannot independently choose a new degree after every replication. Nor does rank convergence imply convergence of volumes. We use only lower bounds for local charges under small changes of input, and the zero slack in CP111-D (4).

Assume item 1. Take a single height $h$ from CP111-D invariant under finite whole-block permutations and independent alphabet moves, a locally finite group. Write $\mathcal G$ for the generated subspaces. For each integer $N$, refine **each** original block into $N$ fresh blocks with weights $w^{(N)}$. The countably many fresh blocks are identified with blocks in the original universe, disjoint for distinct old blocks. This gives an embedding $E_N$ by §1. The original stage limit in $n$ has already been taken for every fixed $N$.

Choose a free ultrafilter $\mathcal V$ in $N$. Put
$$
 \bar h(S;t)=\inf\left\{
     \lim_{\mathcal V} h(T_N;t):
     T_N\in\mathcal G,\quad
     \lim_{\mathcal V}\delta(T_N,E_NS)=0\right\}.
 \tag{2}
$$
Use the same row sort, fixed prices and arbitrary generated lifts. Extended limits are allowed inside the braces. The coordinate lower bound and the finite construction from elementary rows in CP111-D §4 give finite bounds independent of $N$ for the canonical lifts of any fixed expression. Indeed the graph and cut bounds depend only on the matrices, prices and number of starting rows after dropping nonnegative charges. The definition therefore gives finite values independent of the expression.

**Descent of the inequalities.** For any lifts as in (2), limiting ranks agree. At every fixed modulus the local readings of each map converge along $\mathcal V$ to those of $S$, by §1. Their full cost has lower limit at least that of $S$ by taking the supremum afterwards. All operations in CP111-D send lifts to lifts. Apply each inequality to a lift of the input, replace limiting output heights by their infima and finally take the input infimum. This proves (3), (4) and (G) there, including the case of zero rank increments. Unit-price nonnegativity, reindexing and common dilation follow directly. Elementary upper bounds use the canonical lifts. Direct sums give $\le$ by independently chosen lifts for the two terms. For $\ge$ apply the descended (4) to the direct sum. Its coordinate image and kernel are exactly the summands, with zero projection defect. This is the use of **exact** cuts. A fixed per-row cut error would survive this passage.

**Independent replications.** Let $R$ be any allowed simultaneous refinement on a fixed expression. The outer profiles of $E_N R$ on one original block have weights $c\otimes w^{(N)}$. By a permutation and independent moves $\sigma_N$ on the fresh blocks match these in sorted order to the $N$ used by $E_N$, with the rest padded. The matching extends to a finite permutation, since we work with a finite expression. Distinct original blocks can be matched at the same time. Now
$$
       \lim_{N\to\infty}\delta(E_N R S,\sigma_N E_NS)=0
$$
with the convention that $\sigma_N$ moves the unrefined list to the sorted slots of the refined list. Indeed matched blocks carry the same inner flags. For an individual profile the joint reading in its splitting across fresh blocks is a weighted sum of independent normals, at every inner stage. Thus the proof of (1) and the threshold estimate apply again with $N$ in place of $n$. Arbitrary fixed row expressions follow by contraction.

Taking $T_N$ to $\sigma_N T_N$ now gives a bijection of the two sets of lifts in (2) preserving every height, using the inverse for the reverse direction. Thus $\bar h(RS;t)=\bar h(S;t)$. The same proof includes plain moves. The choice of $\mathcal V$ and of an initial height need not give a unique answer. The assertion is one simultaneous choice on the entire domain, including every deletion, any number of interacting directions and different independent replication counts. This finishes the equivalence.

## 3. Exact remaining finite-modulus test

Use $S_0=\bigoplus U_j$, remaining capacities $c_j=1-r(U_j)$ and increments $d_i$ as in CP111-D. For positive $a_i$ put $t_j=(\sum_i |v_{ji}|^\gamma a_i^\gamma)^{1/\gamma}$. The one inequality still required is
$$
 \lim_{\mathcal U}\mathbb E\, b^{-1}
      \sum_i\log |Q_{v_i}(S_{i-1})/M Q_{v_i}(S_{i-1})|
       +\sum_i d_i\log a_i
 \le \sum_j H(r(U_j))+\sum_{j:c_j>0} c_j\log t_j .               \tag{3}
$$
Here $M$ is an arbitrary **single integer**, including products of prime powers. All actual $Q$'s on the left are at the finite stage. The identity
$$
 b^{-1}\log|Q_v(S)/M Q_v(S)|
 = r(S+vW)\log M-b^{-1}\log|(\Lambda(S)+vL)\bmod M|
$$
uses stage ranks on the right. First saturate the preceding rational state, then reduce. A sum of separate inequalities for prime powers with a new budget for each prime would not suffice.

By CP111-D (5) and directed monotone limits, (3) for all such data is equivalent to item 1. It suffices to use positive rational prices, rational profile breakpoints and rational thresholds in each fixed chain cone, and full termination enforced by appended coordinate columns. Indeed the rank distance on a nonconstant elementary step tends to zero under this approximation by the joint reading on its chain and the absence of atoms. Retain the constant zero profile and its exact endpoint convention separately. All terms for fixed $M$ are continuous in these rank distances. If an original list fills only in the limit, appended columns have zero limiting increments and zero fixed-modulus cost. Send their prices to zero last. Thus (3) is a countable family of concrete asymptotic inequalities. It is not a finite algorithm for deciding them.

### Scope of the reduction

* A uniform bound on the full sums **before** the limit would be sufficient. It is stronger than needed. One need not prove uniform integrability of prime tails to obtain the degree from (3).
* A violation for one modulus with a strict limiting margin rules out the combined system with the successive test on these particular rank and lattice data. It does not rule out a different integral realization or the weaker degree alone.
* No scalar, residue or Witt computation forces (3) merely by supplying the ingredients on the left. The [priority-ray calculation](priority-rays.md) identifies precisely which two-site estimate would suffice. The simultaneous degree does not give the full weighted comparison of arbitrary scored flags by itself.
