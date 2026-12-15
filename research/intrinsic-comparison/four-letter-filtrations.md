# CP105-R/D. All filtrations of a four-letter alphabet and uniform arithmetic control

[Checkpoint](../../checkpoints/CP-105-star-saving-and-crossing-obstruction.md) · [Earlier scalar completion](planar-and-completed-tests.md) · [Integral parity model and determinant estimates](parity-powers-and-entropy.md)

**Subsequent obstruction.** [CP112-X](alphabet-obstruction.md) proves that the original unbalanced correlations below prevent extension to all permutations of two blocks and gives revised vectors for further tests. The within-block construction and the balanced arithmetic used in [CP112-G](gaussian-packets.md) remain valid.

This note solves the three-partition obstruction with a noncommuting construction for **all fifteen partitions** of the uniform four-point set and all their chains, allowing the entire permutation group of that set. It extends [T08](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/13f0107c7867357e07616d4e23a65e3d368a3204/checkpoints/CP-T08-noncommuting-entropy-filtration-and-joint-defect.md), which already solved the balanced three-line diagram. The new tests are unbalanced partitions, common rank completion, control by the number of blocks using all three lines in a diagram, and an exact failure of unrestricted power invariance at finite coefficient size. **Sections 6–7 repair the power law on all lists using whole blocks** by a new limit and prove a degree obstruction for that limit. The unrestricted source system remains open. Use the same [pinned project-zeros definitions](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P), M64137, M17294, M35644, M73749, M32461 and M33392.

## 1. The coefficient and the readings

Take $h=\log 2$, $s=H_{\rm bin}(1/4)$. On a four-letter set use the partition types, from less to more information,

- the trivial partition $0$ and the discrete partition $1$ of entropies $0,2h$,
- four singletons against triples $U_i$ of entropy $s$,
- three balanced pairs against pairs $B_l$ of entropy $h$,
- six pairs with two singleton classes $C$ of entropy $3h/2$.

Each $C$ refines exactly one balanced partition $B_{l(C)}$. In the trace-zero lattice $L\subset\mathbb Z^3$ of T08 take consecutive differences as basis. Give it determinant-one Gram matrix $3^{-1/2}\left(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\right)$. Mark the three primitive lines $e_1,e_2,e_1+e_2$. Any two distinct ones form a unimodular basis in every characteristic. The full $S_4$ acts on the three balanced partitions through $S_3$, implemented on $L$ by permuting the three coordinates. This is an integral isometry. The trace-zero coefficient is a primitive submodule of the three-point coefficient with the explicit real normalization just given.

Give each partition a vector $u_P$ in an auxiliary Euclidean space and a nonnegative amplitude $b_P$ with optional line $l$. Use mutually orthonormal vectors $e_*,e_0,e_i,e_C$ for the scalar coordinates (different from the lattice basis). Set
$$
 u_P=\frac{H(P)}{\sqrt{2h}}e_*+w_P,\qquad
 b_0=b_1=b_{U_i}=0,\quad b_{B_l}=\sqrt{h/2},\quad
 b_C=\tfrac12\sqrt{h/2}.
$$
The balanced and three-class partitions use $l$ and $l(C)$ respectively. Put $w_0=w_1=w_{B_l}=0$. To specify the other vectors write
$$
    R=s-s^2/(2h),\quad A=\sqrt{R/2},\quad B=s/(4A),\qquad
    w_{U_i}=A(e_0+e_i),\quad
    w_C=B e_0+\sqrt{h/4-B^2}\,e_C .
$$
Here $0<s<h$ ensures $B^2<h/4$. The construction is equivariant, including the independent Gaussian coordinates indexed by $i,C$.

On each chain all nonzero line amplitudes have the same orientation. The squared length of $(u_P,b_P)$ is $H(P)$, and for $P$ coarser than $Q$ the ordinary inner product within that orientation equals $H(P)$. The only intermediate comparisons to check are $U_i<C$ and $B_l<C$. For the former the contributions are $3s/4+s/4$ and for the latter $3h/4+h/4$. Thus successive increments of a chain are orthogonal with squared lengths the entropy increments.

For the inverse-profile thresholds $t_a$ decreasing weakly on a chain from trivial to discrete form the sum of successive vector increments times $t_a$, as in CP104-R. Denote the result by $(u_x,b_x)$. The amplitude is nonnegative, because it is a sum of the intermediate amplitudes multiplied by nonnegative threshold drops. Only one line occurs when it is positive. Let $G$ be the standard Gaussian linear form on the scalar coordinates and $Z$ an independent standard normal. At this sample define a descending flag with weights
$$
                   G(u_x)+b_x |Z|,\qquad G(u_x)-b_x |Z|.
$$
Above both weights take zero, between them take the distinguished line, and at or below both take the whole space. Include equality in the upper step. If they coincide the line is irrelevant.

This is faithful on chains modulo ties. The coefficients of the private $e_i$ and $e_C$ recover the threshold drops at the indicated partitions, the remaining amplitude gives the balanced drop and its line, and $e_*$ then recovers the common shift. Equality of flags almost everywhere gives equality of the center and amplitude and, for positive amplitude, equality of the line.

## 2. Rank, actions and addition

Over $\mathbb Q$ or $\overline{\mathbb F}_p$ use measurable subspaces on the indicated Gaussian space, with expected dimension divided by two. All steps are taken over the very same samples. On $b$ independent four-letter alphabets tensor the coefficient spaces and use expected dimension divided by $2^b$. Allow any number of additional scalar alphabets of CP104-R. All statements about completion at a fixed coefficient size follow with the same proof by summable disagreement probabilities as in CP104-R. In particular these are actual completed subobject spaces. Use completed primitive lattices for the integral side. For the filtration parameters, each of the finitely many ordered cones maps by an isometry on that cone. Their finite union is closed in the distance from joint readings, since any Cauchy sequence has a subsequence in one cone. No assertion about a determinant degree on an unrestricted infinite tensor product follows.

Two flags split integrally in each sample. Reading a uniformly chosen split position replaces $|Z|$ by $Z$ for the first flag and either $Z$ or $-Z$ for the second according as the lines agree or differ. Hence the joint readings are normal, degenerate cases included, with covariance
$$
          \langle u_x,u_y\rangle+\epsilon b_x b_y,\qquad
             \epsilon=1\ \text{on equal lines},\quad -1\ \text{on distinct lines}.
$$
On every compatible chain the covariance is exactly the inverse-profile integral of M64137. For products use independent factors, product partitions and the common-chain argument in CP104-R. Positive scaling, shifts on whole factors, permutation of factors and arbitrary relabeling within factors have their prescribed effects. The convolution filtration on independent tensor factors has the summed weights in adapted bases. It is well defined by triangularity.

For an actual two-bit presentation, the pure first-bit positive reading is the flag of its balanced line and the second-bit reading uses the other line. In a common splitting their scores are $(X,Y)$ and $(Y,X)$ with $X=G(\sqrt{h/2}\,e_*)+\sqrt{h/2}|Z|$, $Y=G(\sqrt{h/2}\,e_*)-\sqrt{h/2}|Z|$. Choosing a random position gives two independent centered normals of variance $h$. For signed one-bit thresholds multiply the scores in this splitting by the signed threshold. A negative threshold reverses the order and uses the complementary bit in that presentation, precisely the nonpositive support convention of M64137. Adding the two thresholds gives the full chain with the larger threshold attached to its bit. In particular **every pair** among the three balanced lines sums to the same full-information flag. Each pair is independent in rank, while the three lines admit no simultaneous adapted basis. This is how the Bessel obstruction is avoided. For any diagrams generated separately on the two bit supports the joint splitting and the two independent normal coordinates also give multiplicativity of rank under the replicated row and column intersection construction. The independent product argument on whole disjoint factors uses the ordinary tensor product on each sample.

**Power test.** On products of whole disjoint factors take the copied presentations and their relabelings as in CP104-R. If the simultaneous list uses at most two orientations on each original factor, the entire list has a common unimodular splitting there. Taking a random split position gives a joint Gaussian vector for the list. Its covariance is unchanged by summing $q$ independently relabeled copies with the factor $q^{-1/2}$ in M73749. Hence the law of the whole active-column pattern agrees and the rank of the resulting join agrees for every matrix, in every characteristic. The statement also works for split bit supports when all presentations and copies respect the same two-line splitting on each common factor.

## 3. An actual failure with three orientations

Do not extrapolate the preceding comparison to all powered lists. Take the three balanced inputs, equal threshold zero and a one-row matrix of three ones. On a single copy the join of all three steps equals that of the first two, sample by sample. Its mean rank is $3/4$ by pair independence.

On two independently sampled copies, with the same three labels replicated in both and scores divided by $\sqrt2$, the join of the first two still has mean rank $3/4$. On the event
$$
       X_1+X_2>0,\quad X_1+Y_2<0,\quad Y_1+X_2<0
$$
each of the three steps is its high-line tensor square. They span dimension three instead of two, since $e_1^{\otimes2},e_2^{\otimes2},(e_1+e_2)^{\otimes2}$ are independent even in characteristic two. The event has positive probability, for example near $X_i=1,Y_i=-2$. In fact it has probability $1/6$. The center sum and the two absolute differences in the unscaled inequalities are proportional to $\sqrt2 Z_0, |Z_1|, |Z_2|$ for independent standard normals. Equivalently before ordering there are four pair sums of two independent draws per block. Exactly one is positive on the event. For one prescribed positive corner write the inequalities as $U_1+V_1>0$, $U_1+V_2<0$, $U_2+V_1<0$. These say $U_2<-V_1<U_1<-V_2$, a strict ordering of four iid continuous variables with probability $1/24$. There are four disjoint choices. Off this event at zero or four high positions no gain is possible. At two positions the step is a high line in one factor tensored with a full factor, so two lines already fill it. At three, the two distinct codimension-one spaces span the whole. Thus the powered mean rank is exactly
$$
                         3/4+1/24=19/24 .
$$
This disproves unrestricted M35644 power invariance **for the proposed model**, not for all noncommuting realizations. Any repair preserving these exact one-copy and independent two-copy incidences is impossible. In particular an exact intertwining action for more renamings cannot repair it by changes of integral basis.

## 4. Degree and weighted estimates

Keep the tensor lattice and normalized determinant metric. For a rational row subspace in each sample let $f$ be log primitive covolume divided by coefficient rank. The normalized tensor lattice is stable by [CP099-D3](parity-powers-and-entropy.md), using irreducibility under the product of the three-letter permutation groups. Thus $f\ge0$ on row products as well by successively projecting off rows. Use $\deg=-\mathbb E f$ where integrable. The exact kernel, Jacobian and index identity of CP104-D applies before dividing by coefficient rank. Projection and injection therefore obey the same degree bounds, with the cut inequality having no additive penalty. Primitive image reduction and all local index formulas apply unchanged. Scalar events again have degree zero.

For a **single** new four-letter step with rank fraction $u$ the line contributes $\lambda_0/2$ per sample on which it is the step, where $\lambda_0=\tfrac14\log(4/3)$ is the log length of a primitive marked line. Thus $\mathbb E f\le\lambda_0\min(u,1-u)\le H_{\rm bin}(u)$. The same argument applies with scalar contexts. For arbitrary products the CP099-D3 determinant estimate for elementary steps through 583 factors and the CP099-D2 weighted estimate through 145 factors still hold: on each sample the filtration is a sum of two ordered weights per factor, with the very same Gram–Schmidt remainders $\exp(\pm\lambda_0)$, irrespective of how those ordered weights arose. Ties can be resolved by a linear extension of the replacements by higher letters, giving the same triangular basis calculation. In particular the elementary bound needed by CP099-D1 gives the simultaneous column estimate throughout the first range.

More precisely the log volume at threshold $z$ measured in standard deviations is
$$
   \lambda_0\sum_i\mathbb E[\operatorname{sgn}(Z_i)\mathbf1_{\{Y\ge z\}}],
   \qquad
   Y=\frac{\sum_i(G_i(u_i)+b_i Z_i)}{\sigma},\qquad
   \sigma^2=\sum_i(\|u_i\|^2+b_i^2)
$$
including scalar factors with zero amplitude. The sign of a uniformly chosen letter gives the displayed unsorted normal. For $\sigma=0$ the step is full or zero. By CP099-D4 the largest ratio to binary entropy is attained at zero. Thus in any finite dimension the exact criterion for a given filtration at **all thresholds** is
$$
        \frac{\lambda_0}{\pi}\sum_i\arcsin(b_i/\sigma)\le\log 2.
$$
This is also a sparsity-independent sufficient domain for the successive-column theorem when every starting elementary input passes the test. An unbounded number of factors with sufficiently small amplitudes is allowed.

## 5. Uniform Smith tails for diagrams supported on boundedly many triples

There is a stronger result than a fixed-dimension bound for the local arithmetic. Fix a finite template of rational row maps, sums, intersections, images, inverse images, column joins and local defect measurements by fixed integral maps. Feed it finitely many elementary product steps as above. The total number of four-letter factors may be arbitrarily large. Call a factor exceptional for this list if **all three** distinct line orientations occur among the inputs with positive amplitude there. Suppose at most $c$ factors are exceptional.

On the other factors take one common integral adapted basis for the entire list on each sample. All elementary spaces then split as a direct sum over words of those ordinary factors. On each word the remaining space is an elementary step in the exceptional factors with a shifted threshold. The template respects these direct sums, including saturated lattices and integral inverse images, since the base changes are unimodular, and fixed row maps commute with the coefficient changes. All subsequent local indices are sums of indices from templates on at most $2^c$ coefficient positions. In a fixed tensor basis each possible elementary step on these positions is spanned by a subset of a finite collection of integral vectors, with only finitely many orientations and orders. There are finitely many possible inputs on each word, hence finitely many resulting lattice inclusions and Smith forms. This proves:

- The primes and the Smith exponents that occur have a common finite bound depending only on the template and $c$. They are independent of total tensor dimension, shifts and cutoffs. The prime-weighted log indices divided by coefficient dimension are uniformly bounded, hence uniformly integrable. This can coexist with an unbounded total index.
- For the successive-column comparison, use CP099-D1 on every word separately if $c\le583$. Even if the original determinant elementary estimate fails on the entire tensor product, averaging the wordwise weights and using entropy concavity proves the same arithmetic inequality. The initial ranks and successive increments average exactly. No uncontrolled real change of metric enters a prime index.
- For the two full-basis maxima $J,\Delta_p$ of CP099-D2 the separated columns split into these same words using adapted unimodular bases. In each word the scores have only acquired fixed group shifts from the split factors. Maximization separates because full bases use exactly the dimension of each word. Average the supported subgradient matrices of CP099-D2 with $c\le145$ and apply concavity. Thus the weighted inequality also holds with arbitrarily many ordinary factors. This statement concerns the comparison inequality. A decomposition by a nonisometric basis is **not** a formula for the original determinant degree.

In the complete fixed-coefficient model, for general measurable admissible spaces one retains the integrable estimate of CP104-D with normalized heights. Uniform convergence of total defects at growing depth and prime bound follows for families with uniformly integrable height. Without additional hypotheses the previous thin-event counterexamples still apply in a trivial coefficient summand. A general comparison across unbounded numbers of exceptional factors and an action mixing different four-letter blocks remain missing.

## 6. Repairing the power law by a common sequence of weights

There is a way past Section 3 on the entire four-letter block category. The finite tensor in that example has to be replaced, including its **one-copy** triple incidence. The following construction uses the same model from Sections 1–2 on smaller factors. It proves exact power invariance for every finite matrix on the resulting completed system, including arbitrarily many exceptional blocks. We do not pass its real degree to the limit.

**Domain.** Use finitely supported products of the four-letter chains and scalar chains, disjoint supports consisting of whole blocks, permutations of blocks of the same kind and all independent relabelings of their alphabets. In the [power data M73749, lines 228–241](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M73749.lean#L228-L241) allow a separate positive integer $q_j$ for every disjoint packet, arbitrary such moves to pairwise disjoint new supports and the specified scaling $1/\sqrt{q_j}$. The same moves are used across columns. A support here can contain arbitrarily many blocks. Unrestricted bijections of a product alphabet mixing its blocks are excluded. We work over a fixed countable coefficient field, including $\mathbb Q$ or $\overline{\mathbb F}_p$. The finite matrix calculation works over any field using the same measurable operations on countably many values at each stage.

**Replication lemma.** Let $H_n=\sum_{l=1}^n1/l$ and $w^{(n)}_l=(lH_n)^{-1/2}$ for $1\le l\le n$, zero afterwards. Replace each coordinate by $q$ copies divided by $\sqrt q$, written consecutively, obtaining $R_qw^{(n)}$. Then
$$
 \|R_qw^{(n)}-w^{(n)}\|_2^2
       \le 2(H_{qn}-H_n)/H_n\le 2\log q/H_n.                      \tag{2}
$$
In fact both vectors have squared norm one. The new entry at $l\le n$ is $(q\lceil l/q\rceil H_n)^{-1/2}\le w_l^{(n)}$. The squared difference is at most the difference of the squares. The lost mass is exactly the mass of the new tail, at most $(H_{qn}-H_n)/H_n$. This treats every fixed integer $q$ along the **same** sequence. No simultaneous subsequence choices are required.

**Finite systems.** At stage $n$ use $n$ independent copies of each original block. Replace its flag by the tensor convolution on the copies with weights $w_l^{(n)}$, and use independent Gaussian variables between copies. The same coefficient tensor and the same normalization are used for **all** the flags in a diagram. A simultaneous relabeling acts on all replicas. For each pair the ordinary two-flag splitting at each copy shows that the joint Gaussian law is unchanged, since $\sum_l (w_l^{(n)})^2=1$. The chain, scale and disjoint addition identities hold on the nose. Lifting a whole block by its discrete-information filtration adds the same scalar Gaussian reading to all its positions and preserves distances. The independent intersection law of Section 2 holds for spaces on disjoint supports. This includes finite diagrams under row operations, intersections and sums, regardless of how many orientations occur.

**Limit.** For row objects use the expected dimension of the symmetric difference in the subspace lattice, namely
$$
        d(U,V)=r(U+V)-r(U\cap V),
$$
with $r$ the expected dimension divided by coefficient dimension. Permit arbitrary finite supports by padding with full unused coefficient spaces. Take bounded rowwise products of these metric spaces over $n$, quotient by zero limiting distance along one free ultrafilter, and complete. All statements here could instead be constructed by a common diagonal subsequence on countably many rational data followed by continuity. The ultrafilter version avoids any choice of a separability class of extra subobjects. A finite join or meet is 1-Lipschitz in each argument, by dimension and modularity. The image or inverse image under a fixed row map also has this property by passing from intersection to sum and bounding the quotient dimension. Hence all these operations, ranks, identities of finite diagrams and moving actions descend. Bounded increasing joins exist by metric completeness and the rank difference formula for nested subspaces. For an arbitrary family use the directed finite joins and choose an increasing sequence with ranks approaching their supremum. The limit contains every member and is the least such upper bound. Independent products extend on the closed subspaces generated on their respective supports. The represented steps are left continuous by the normal law for nonzero variance, with the deterministic convention at zero variance. Filtration convolution on a pair of disjoint flags agrees with the limit of finite rational-grid joins, with a threshold buffer tending to zero. Indeed restricting scores to a compact interval loses at most the two Gaussian tail masses. Rounding both scores down on that interval changes the sum by at most twice the mesh. The sum has the same normal law at every stage, or is deterministically zero, in which case include zero exactly. This also handles the passage from flag addition at finite stages to addition in the completion.

**Power theorem.** For any fixed diagram in the domain, its entire finite lattice calculation on the powered columns has the same limiting rank as on the original columns. In particular this gives the matrix join identity of [M35644, lines 22–39](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M35644.lean#L22-L39).

To prove it, undo the prescribed moves on each copied support. At finite $n$ identify the copied tensor with the tensor on $q_jn$ small copies per original block in packet $j$, permuting their positions into the order in (2). Pad the original tensor identically, using zero weights on extra copies. These are simultaneous identifications, independent of the column, and preserve the expectation and the integral lattices. In one column, the original and copied versions now split **together**. On a random split position of a sample the two scores $X,Y$ have the same normal law of variance $\sigma^2=\sum_j\sigma_j^2$, with $\sigma_j^2$ the contribution from packet $j$. Their difference has variance
$$
       \mathbb E|X-Y|^2
          =\sum_j\sigma_j^2\|R_{q_j}w^{(n)}-w^{(n)}\|_2^2 .
$$
For $\sigma>0$ the two threshold subspaces at any common cut have distance at most
$$
      2\eta/(\sigma\sqrt{2\pi})+\mathbb E|X-Y|^2/\eta^2
$$
by bounding the probability of a disagreement first near the cut and then away from it. This tends to zero by choosing $\eta$ tending to zero slowly. For zero variance they coincide. Thus the discrepancy of any fixed calculated rank tends to zero by the Lipschitz estimates. No joint splitting of different columns has been used. In particular convergence to zero of the discrepancy holds along the full sequence even if the limiting ranks extracted from that sequence might depend on the choice of ultrafilter.

For the three balanced lines the completed system still cannot be commuting. Their joint rank on each pair gives two independent variance-$h$ scores, and the same full score of variance $2h$ pairs with each with covariance $h$. In a commuting realization the three scores are orthogonal in $L^2$. The full score would have squared norm at least $3h$ by projection. Thus the limit genuinely retains noncommutativity. It is not asserted that the triple join has the finite-stage value $3/4$ or $19/24$. Its invariance under replication now follows without knowing its numerical value.

## 7. Exact arithmetic boundary of this repair

For diagrams with at most two orientations per block across the full list, the splitting used in Section 5 has zero exceptional factors even after the preceding replacement. All stages have the **same** joint distribution in a common random split position, including all columns at once, by Gaussian stability. Consequently the wordwise integral comparisons and uniform bounds on primes and Smith depths in Section 5 pass to this limit. For general lists one can still take fixed-precision normalized ranks on the approximating integral presentations. Existence of these numbers does not justify passing sums over depths or primes.

There is a quantitative obstruction to extending the same determinant metric to the full repair. In the single balanced direction with threshold zero, the mean negative degree from Section 4 is
$$
       \frac{\lambda_0}{\pi}\sum_{l=1}^n
                     \arcsin(w_l^{(n)}/\sqrt2)
       \ \ge\ \frac{\lambda_0}{\pi\sqrt2}\sqrt{n/H_n}.
$$
It tends to infinity at constant rank $1/2$. This defect already occurs on one elementary step, although its primitive lattice has no intrinsic saturation defect. Thus it is a separate issue from prime tails. Moreover **every** nonnegative unit-vector scheme with sorted weights $w$ satisfying $\|R_2 w-w\|_2\to0$ has divergent $\ell^1$ norm. Indeed the first-coordinate difference forces $w_1\to0$, and $1\le w_1\|w\|_1$. Changing the decay rate will not repair the determinant proof on the product metric. This does not imply divergence of actual local index losses. A new degree, a different integral model or a direct estimate on those losses is needed.

## 8. Uniform arithmetic comparison of the two presentations, even with three orientations

Although Section 7 excludes the old determinant proof, Section 6 controls more than geometric rank. Here we compare a diagram with its powered version, **both at the same stage $n$**. We do not bound either of their total degrees by this comparison.

Fix the replication data, the column lists, the thresholds and a finite diagram template. Put $\epsilon_n=H_n^{-1/2}$. The discrepancy of Section 6 for an elementary step is in fact $O(\epsilon_n)$ uniformly in its threshold. For equal positive score variances $\sigma^2$, put $A=(X+Y)/2$ and $D=X-Y$. These are independent normals since the pair is jointly normal with equal marginal variances. The variance of $A$ tends to $\sigma^2$. A disagreement implies $|A-t|\le |D|/2$. Integrate the bounded density of $A$ conditional on $D$ and apply (2) to $\mathbb E|D|$. Zero variance again gives equality.

**Local lengths.** For a fixed prime $p$ and depth $k\ge1$ use submodules of the free row objects over $\mathbb Z/p^k$ and normalize length by $k$ times the common coefficient rank $d$. For a pair of submodules use the normalized length of sum minus that of intersection as distance. The same Lipschitz proof as for ranks works verbatim by additivity of length. On elementary steps the distance is the fraction of different positions in the **common unimodular** one-column splitting. Thus every fixed simultaneous diagram over this ring has expected normalized length discrepancy $O(\epsilon_n)$ with constant independent of **both** $p$ and $k$. The estimate remains valid if a rational subdiagram is first evaluated, intersected with the integral lattice and then mapped to the finite quotient. The primitive lattice of the rational intersection reduces to a common submodule of length $k$ times its rank, since it is a direct summand of the ambient free lattice over the local integers. This proves the claimed contraction from rational rank distance to normalized length distance even when reduction does not preserve rational intersections.

For example, consider the matrix from a direct sum of primitive input steps into a fixed free row space by the integral column maps. Write $a_{p,j}$ for the valuations of its nonzero Smith entries at a sample. Its truncated defect is
$$
      D_{p,k}=d^{-1}\mathbb E\sum_j \min(k,a_{p,j})
           = k\,\mathbb E r_{\mathbb Q}(\mathrm{im})
                   -d^{-1}\mathbb E\ell(\mathrm{im}\bmod p^k),
$$
where the rational rank is divided by $d$ and the finite image is the image of the reduced map. The two versions of $D_{p,k}$ differ by at most $Ck\epsilon_n$. The same holds for any fixed sum of such measurements. For the untruncated sum this statement would require tail control. In particular any lists of primes and depths satisfying
$$
      \sum_{p\in S_n} k_{p,n}\log p=o(\sqrt{H_n})
$$
give vanishing discrepancy of the **unnormalized-in-depth**, prime-weighted truncated defects. This permits $S_n$ and all the included depths to grow, even with every block exceptional. The result is a comparison of the two truncations at each stage. It does not assert convergence to an integrable limit.

**Weighted maxima.** Compare also CP099-D2's $J,\Delta_p$ for the original and copied presentations with any fixed spanning row matrix and full bases, including the unit columns for the lower bound. On the common padded sample set use one common adapted integral basis within each column for the two versions. This is possible because the two scores are obtained by changing the nonnegative weights on the same small flags. A zero weight simply makes the corresponding order immaterial. The full determinant list, including its valuations and dependencies, is then identical for both presentations. This use of adapted bases preserves $\Delta_p$: changing an ordered basis within every cumulative primitive step is triangular by score blocks with invertible integral diagonal blocks. In a minor expansion the replacements have at least the original scores and the coefficients are integral. The ultrametric inequality, followed by the inverse change, gives equality of the maxima. Padding by independent full factors does not change the normalized values, by the direct sum argument of Section 5.

For each full basis its score change divided by $d$ is at most the sum, over all groups, of the average absolute changes of their scores. Taking maxima costs no extra factor and taking expectation gives
$$
  |\mathbb E J^{\rm copy}-\mathbb E J|
    \ \vee\ \sup_p |\mathbb E\Delta_p^{\rm copy}-\mathbb E\Delta_p|
   \le \sum_i \mathbb E|X_i-Y_i|
   \le \sum_i\left(\sum_j\sigma_{ij}^2\,
                   \frac{2\log q_j}{H_n}\right)^{1/2} .
$$
Here $i$ indexes columns and $j$ disjoint packets. The shifts cancel, so the estimate is uniform in them. The real maxima are bounded above in expectation by the sum of the positive score means (positive parts before averaging), and the fixed unit columns give a common lower bound for the local maxima. Thus each prime's expected weighted functional has a finite ultralimit with the power identity. The same argument controls the difference of the aggregate gaps on $\sum_{p\in S_n}\log p=o(\sqrt{H_n})$. As before this does not supply the missing estimate on the aggregate gap itself.
