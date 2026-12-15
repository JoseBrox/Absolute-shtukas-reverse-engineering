# CP104-P/R/D. Planar cuts, entropy filtrations and arithmetic degree

[CP-104](../../checkpoints/CP-104-artin-periods-and-arbitrary-stars.md) · [Arbitrary-star proof](arbitrary-star-laws.md) · [Integral reconstruction](residue-reconstruction.md)

## 1. The planar coefficients and the square

On a fixed finite set $V$ of distinct sites in the plane, $|V|\ge2$, assign an unordered bipartition $C$ into two nonempty parts the measure $d_C$ of the lines separating those parts, using $\tfrac12\,dt\,d\theta$ in the coordinates $n_\theta\cdot x=t$, $0\le\theta<\pi$. Ignore the lines hitting sites and discard zero coefficients. For every $S\subseteq V$ with at least one site,
$$
  W(S)=\sum_{C\ {\rm splitting}\ S} d_C
       =\tfrac12\int_0^\pi
        (\max_{x\in S} n_\theta\cdot x-\min_{x\in S} n_\theta\cdot x)\,d\theta.
$$
This is half the perimeter of its convex hull. Indeed the variation of the projection around a convex polygon is twice its range, and integrating the variation of each edge gives twice its length. For segments use the segment twice, giving ordinary distance. This is the known width formula, see [OpenAI's normalization](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L154-L179) and the references there to Bryant and Tupper. Put $D=W(V)$.

For the counterclockwise unit square $A,B,C,D'$ there are four singleton cuts of mass $a=1-1/\sqrt2$ each and the two cuts $AB|CD'$ and $AD'|BC$ of mass $b=\sqrt2-1$ each. The diagonal partition is not linearly separated. Indeed the two distances give $2a+b=1$, $2a+2b=\sqrt2$, and the total is two. The upper and lower bounds on each triangle in [CP104-S](arbitrary-star-laws.md) thus use the **same sizes** as restriction of the square measure.

## 2. A simultaneous comparison for crossing products

Here is a partial solution on the whole square and on any plane configuration. It includes both crossing wires at once, with arbitrary alphabet sizes. It is distinct from the additive-decomposition cost of CP103-C. For each cut write $u_{C,j}$ for the valuations of the nonzero Smith entries of the flattening, allowing fractions, and define
$$
     L(T)=\sum_C d_C\log\sum_j \exp(-\lambda u_{C,j}/D),
     \qquad L_0(T)=\sum_C d_C\log r_C(T).
$$
Use $-\infty$ at zero. This uses precisely the coefficient lattices and Smith data of CP103-R. The unvalued formula for shared-index products is classical, see the [integrated-cut calculation of OpenAI's arithmetic tensor geometry](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L520-L570) and its references to Zhou. The finite-place rule here uses a **single scale for the ambient configuration**.

**Proposition.** The two values are monotone under every allowed restriction, additive on tensor products and compatible with extension of local fields. The scalar term is $-\lambda v$. For every nonzero integral tensor,
$$
     L_v\le L_0,\qquad \sum_{v\ {\rm finite}} n_v(L_0-L_v)
                     \le\lambda h_\infty(T).
$$
For a block sum on the full configuration the required soft formula holds if and only if the positive branch profiles
$$
     \left(\sum_j e^{-\lambda u_{C,j}(T_b)/D}\right)_{b}
$$
are proportional as $C$ varies, ignoring zero branches. For a block sum on a proper subset with branches supported there, the additional minimum-order condition below applies. The value in this statement is computed in the **fixed ambient configuration**.

**Proof.** Each cut separately uses the matrix case of CP103-C. In particular tensor products form all pairwise sums of orders. For the height bound apply (7) of CP104-S at two sites of total length one with parameter $\lambda/D$ to each flattening and sum with weights $d_C$. Alternatively a single nonzero maximal minor at each cut bounds the sum of Smith orders, and the geometric mean of the singular values is bounded by the Frobenius norm. Every nonsplitting cut at a block sum on $S$ sees a vector, so its branch profile is the exponential of the minimum order with the common scale. If there are nonsplitting cuts and $|S|\ge2$, use the qualification below. For a full block sum each cut is block diagonal. The desired equality is then the equality case of
$$
 \sum_b\prod_C x_{Cb}^{d_C/D}\le\prod_C\left(\sum_b x_{Cb}\right)^{d_C/D}.
$$
Normalize each row to sum one and apply weighted AM–GM for each $b$. Equality requires identical normalized rows. ∎

**Subset qualification.** For the proportionality test just stated on a proper subset, one must also require that all nonzero branch minimum orders are equal, or that there is no nonsplitting cut. More precisely write $w=W(S)>0$, $m_b=\min v(T_b)$ and let $x_{Cb}$ be the above profile on a splitting cut. Then
$$
  L(\oplus_{b,S}T_b)
     =\sum_{C\ {\rm splitting}\ S}d_C\log\sum_b x_{Cb}
           -(D-w)(\lambda/D)\min_b m_b .
$$
The desired soft sum is at most this number by first replacing each $m_b$ by its minimum and then applying the preceding inequality with denominator $w$ on the splitting cuts. Equality requires equality in both steps. At a singleton the rule is maximum. These criteria include the unvalued case by putting all orders zero.

In particular a unit shared label of size $q$ on **any** $S$ has value $W(S)\log q$, and products of arbitrary such hyperedges obey all product and restriction tests, including any network of both diagonals and sides. A full common label with arbitrary scalar entries $z_j$ contributes $D\log\sum_j e^{-\lambda v(z_j)/D}$. Products of these two types still work. For two binary diagonal wires on the unit square the value is exactly $2\sqrt2\log 2$ in both readings. The formula can also handle synchronized block sums, for instance branches with the same cut ranks at all cuts up to a common factor and unit elementary divisors. Already the sum on the full square of the two separate adjacent pair labels on $AB$ and $BC$ (padded by trivial legs) fails proportionality at the singleton cuts. Thus this comparison cannot be the general solution. Ambient dependence also remains at finite places for nonunit entries on proper subsets.

## 3. Testing the regularized cost instead

Use all the $d_C$ in [CP103-C (1)](intrinsic-cut-cost.md). The regularized cost exists, is monotone, is subadditive on products, and has the upper block bound on the full set, by the same arguments there. It agrees with CP104-S on **every tensor supported on at most three sites**. In fact restricting cuts to that subset gives just singleton cuts (combine the identical ones), with the remaining cuts of rank one. On three sites the lengths are $(d_{ij}+d_{ik}-d_{jk})/2$ at $i$, using distances. The outer parameter $D$ can exceed the sum of these lengths. The lower bound survives because log-sum-exp is nondecreasing in its temperature, by the entropy variational formula. The upper type proof in CP104-S loses only $O(D\log(n+1))$ on powers, so the larger fixed temperature is harmless. One-site values are immediate.

**A full shared label with arbitrary entries.** This cost too gives $D\log\sum_j e^{-\lambda v(z_j)/D}$ for the full diagonal. Here is a proof allowing denominators in the lower test. Over a DVR, suppose a tensor is a unit diagonal of size $q$ plus entries divisible by the uniformizer, times $\pi^t$. In any exact sum over the fraction field of terms of rank one across some nontrivial cut, the number of terms is at least $q$. Extend scalars to an infinite residue field if needed, for example by the Gauss valuation on a rational function field. For two sites this is matrix rank. For three or more, consider the terms isolating the last site, say $r<q$ of them. Contract that site by an integral functional annihilating the $r$ vectors. Their common annihilator has an integral lattice reducing to dimension at least $q-r$ by Smith reduction. A generic element has at least $q-r$ nonzero coordinates modulo the uniformizer, by avoiding the finitely many proper coordinate hyperplanes there. Restrict the remaining sites to those labels. The reduced diagonal property persists with the same common order. Every term left still splits across a nontrivial cut. Induct. This also proves the ordinary field statement, and $r\ge q$ was immediate.

In a power take a type of diagonal words, of size $q$ and valuation $bt$ where $b=v(\pi)$. Restrict all sites to those words and reduce a decomposition modulo $\pi^{t+1}$. On each surviving summand use a Smith lift on a cut of smallest original rank $r_j$, then expand that lift as $r_j$ cut-rank-one terms. The sum is the target up to the allowed higher-order error. The lemma gives $\sum r_j\ge q$. The defining sum of exponentials therefore costs at least $q e^{-\lambda bt/D}$ before taking the logarithm. Maximizing over types loses at most a polynomial number of types compared with the diagonal upper bound. This proves equality after regularization. The argument works on a subset too, using the restricted cuts, increasing the outer parameter as above, and grouping the upper bound by types. This is the partition-rank proof for the diagonal adapted to the local precision question.

**A counterexample to the tree certificate.** At the unit square put, on two letters,
$$
       T_{abcd}=\delta_{ac}\delta_{bd},\quad
       S_{abcd}=\delta_{ad}\delta_{bc},\quad R=T-S.
$$
Both adjacent flattenings of $T$ are rank four. Across $AB|CD'$ the matrix $R=I-\mathrm{flip}$ has rank one in every characteristic, including two. Across $AD'|BC$, $S$ has rank one. Thus assigning the two terms to these two cuts costs only $1/4+1/4$ in the normalized sum of ranks used for the tree lower certificate. Moreover for $T^{\otimes n}$ expand $(R+S)^{\otimes n}$ and assign each word to the cheaper cut. The normalized sum is at most
$$
     4^{-n}\sum_{j=0}^n\binom nj4^{\min(j,n-j)}
           =\sum_{j=0}^n\binom nj 4^{-\max(j,n-j)}
           =O((n+1)^{-1/2})
$$
by the central binomial bound and a geometric sum in $|j-n/2|$. This rules out even a fixed positive replacement constant. It does **not** give an exponential saving or refute the regularized formula. At one copy the two summands pay the extra outer entropy in CP103-C. The missing lower bound must charge more than a single selected bad cut or allow subexponential losses with adequate uniformity. This is where the proof for arbitrary three-site tensors stops.


## 4. CP104-R. A complete model on products of finite alphabets

Use the [project-zeros modules](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P) of Alpöge, Anonymous and Claude, with the provenance limits in CP096. Compare [M64137](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64137.lean#L52-L201), M17294 `w159699`, M35644 `w058570`, M73749 `w895936`, M32461 and M33392. Here is the precise restriction. Fix countably many independent finite uniform alphabets. A finite input is a left-continuous finite-step increasing equivalence-relation filtration in M64137 `w892331` whose restriction to its finite supporting set is at each level a **product of partitions of individual alphabets**. Off the support impose equality at nonpositive levels and no condition at positive levels. Allow every partition and every chain within each alphabet, signed thresholds, arbitrary finite supports, permutations of isomorphic factors and independent relabelings within factors. Use only these renamings, including in powers. One can choose whole blocks as the alphabets at the outset. One cannot subsequently change the factorization at will.

**A faithful realization of one alphabet.** Order its partitions by increasing refinement. Write $H(P)$ for the Shannon entropy of the class of a uniform letter. It increases strictly on strict comparisons, since some positive mass splits. Put $H_{\rm top}=\log|\mathcal A|$. Choose a finite permutation-invariant family of monotone functions $h_e$ on the partition poset averaging to $H$ as follows. Perturb one intermediate value $H(P)$ at a time by either sign of a fixed number smaller than half the smallest strict comparison gap, giving both signs equal probability. Leave the endpoints fixed. Use $H$ alone if there is no intermediate partition. The vectors
$$
          u(P)(e,s)=\mathbf 1_{0<s\le h_e(P)}
$$
in the real Hilbert space with probability on $e$ and Lebesgue measure on $[0,H_{\rm top}]$ have squared norm $H(P)$ and inner product $H(P)$ for $P$ coarser than $Q$ when paired with $u(Q)$. Relabeling acts isometrically by permuting $e$. Distinct partitions are separated even at the same entropy. In fact all vectors except the zero endpoint are linearly independent. In a linear relation subtract the two sign components of the perturbation at $P$ to kill every other term, then handle the full partition. The one-letter alphabet contributes zero and has no information.

**Filtrations.** In each alphabet follow a chain from trivial to discrete, inserting missing refinements with tied thresholds if convenient. Give the increment from $P_{a-1}$ to $P_a$ the last level $t_a$ at which that refinement is imposed. These numbers decrease weakly. Put
$$
      v_x=\bigoplus_i\sum_a t_{ia}(u(P_{ia})-u(P_{i,a-1})).
$$
Ties telescope. Orthogonality of increments on a chain follows from the preceding inner products. Extending the support adds thresholds zero. The vector determines the filtration by independence and threshold differences, ignoring the vacuous one-letter coordinates. Positive scaling scales $v_x$. Disjoint `add` gives the direct sum, by the two signs in M64137's definition. The lift by $\rho$ on $I$ adds $\rho$ times the vector of full information on $I$. Thus common lifts preserve distances.

For a compatible pair in `w882850` all product partitions visited by the two filtrations on $I$ form one chain, since equivalence-relation inclusion for products is coordinatewise. Take the successive refinements of this common chain. Each increment has squared norm the increase in joint entropy by independence, and the two inverse entropy functions `v538031` on the corresponding entropy interval equal their respective thresholds, except at endpoints. Hence the inner product is exactly `w401833` and the Hilbert distance is `w368385`. This computation is required only on the indicated comparable chains. The Hilbert closure is explicit. Each factor is a finite union of closed cones of ordered thresholds, closed because the chain increments are nonzero and orthogonal. Take all square-summable choices of vectors from these cones. Truncation proves density, and coordinatewise convergence proves closedness.

On the countable product Gaussian probability space take the isonormal series $G(v)=\sum v_i Z_i$ in an orthonormal basis with independent standard normals. The series converges in $L^2$. The step at $a$ is the scalar subspace equal to the full field on $\{G(v_x)\ge a\}$ and zero elsewhere. Use the same events over every coefficient field. Joint normality gives M35644's two-step formula with any Cholesky factor of the Gram matrix, including singular matrices, and the M17294 chain formula by the preceding calculation. The convolution filtration of a sum of scalar random variables is the threshold of their sum, with the closed endpoint obtained by the left limit. Thus disjoint addition and lift have their actual joint meanings. The orthogonal actions preserve the Gaussian law and induce the required rank-preserving actions.

**Power test.** In [M73749 lines 228–241](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M73749.lean#L228-L241) take any positive copy counts $q_j$, disjoint input blocks, and disjoint moved copies by allowed factor renamings. For a finite list indexed by $i$, the Gaussian vector in the powered system is
$$
          \left(\sum_j q_j^{-1/2}\sum_{l=1}^{q_j}
                      G(U_{jl}v_{x_{ij}})\right)_i
$$
for the corresponding isometries. Its covariance is exactly $\big(\sum_j\langle v_{x_{ij}},v_{x_{i'j}}\rangle\big)_{i,i'}$, the covariance of the unpowered sums. The full joint law agrees. Hence for **every** matrix and every threshold list, the mean rank of the active columns agrees, proving the displayed power identity of M35644 in this domain. This uses all joint thresholds, not just individual norms.

**Rank completion.** For $K=\mathbb Q$ or $\overline{\mathbb F}_p$ and a fixed finite row set take measurable $K$-subspaces of $K^r$, identified almost surely. They have countably many values. Use pointwise sum, intersection, image, inverse image and rank $\mathbb E\dim S$. The metric $\mathbb E(\dim(S+T)-\dim(S\cap T))$ lies between the probability of disagreement and $r$ times it. Completeness follows by a subsequence with summable disagreements, which stabilizes pointwise almost surely. Finite-range maps on finite Boolean combinations of steps are dense. Indeed the countably many linear Gaussian readings span the Gaussian coordinates on the closed linear span used here, and threshold events generate the corresponding sigma field. Approximate a countable-valued variable first by finite range, then its events in measure by that generating algebra. Arbitrary joins can be obtained from countable subfamilies by choosing finite joins tending to the supremal mean dimension. For independent coordinate supports the row and column intersection construction of M17294 `w668941` gives the tensor product of the two spaces fiberwise by choosing adapted bases. Its rank is the product of ranks by independence, also for the completed subspaces measurable on the respective supports.

## 5. The same readings give the weighted comparison

On a finite spanning presentation $B$ of $r$ rows with the required unit columns, let $s_i=\beta_i+G(v_{x_i})$. For bases $I$ of the rational column matroid set
$$
   J=\mathbb E\max_I\sum_{i\in I}s_i,\qquad
   \Delta_p=\mathbb E\max_I\left(\sum_{i\in I}s_i-\operatorname{ord}_p\det B_I\right).
$$
All expectations exist. The unit of local cost here is one per power of $p$. Integrating the step ranks over the real threshold after subtracting $r\mathbf1_{b<0}$ gives exactly $J$ as in M17294 `w445076` by the greedy basis algorithm and integration of the selected scores. The singular-value counterpart at $p$ is the top exterior lattice with the indicated column weights.

These formulas satisfy the clauses of M64137 `w887255` with the domain and actions of Section 4, including `star` with zero slack. Here are the details.

- A diagonal has one basis and all Gaussian means vanish. Block diagonal determinants factor and a triangular block matrix has at least all choices combining bases of its diagonal blocks with unchanged determinants. Uniform raises add $r$ times the raise. Relabelings preserve the joint law, and adding a common disjoint context adds a centered common score to every column.
- Under an integral unimodular row change and an allowed column map use Cauchy–Binet. In a nonzero minor of the new matrix some old basis term has order at most the order of the new minor. The nonzero transition minor has a matching of columns. Along it the old scores are at least the new, since the filtrations agree and the shifts decrease. This proves monotonicity of both maxima. Nonzero column rescaling preserves $J$ and multiplication by $p$ with a simultaneous unit raise preserves $\Delta_p$. Also $\Delta_p\le J$. Positive scaling and convexity for $J$ follow directly. For the two columns of `pair` the expectation of the maximum is $\vartheta+\mathbb E(dZ-\vartheta)_+$ with $d$ the compatible distance.
- Select a maximizing basis $I$ for $J$ measurably, breaking ties in a fixed order. The inclusion probabilities are a subgradient in the shifts. For every $p$ the loss is at most $\mathbb E\,\operatorname{ord}_p\det B_I$, with only finitely many relevant primes. On $I$ give each permutation of rows against columns weight proportional to the absolute product of its entries. If $w^I$ are the matching marginals extended by zero, log determinant in absolute value is at most log permanent of the absolute entries, hence at most
$$
      C(B,w^I)=\sum_{ji:w^I_{ji}>0}w^I_{ji}(\log|B_{ji}|-\log w^I_{ji}).
$$
Indeed the entropy of the permutation is at most the sum of row entropies. Taking $w=\mathbb E w^I$, concavity gives the same bound on the mean with row sums one, the required subgradient column sums and correct support. This proves the estimate for all primes at once. The empty determinant is one.

This step extends the [finite column argument](finite-rank-defect-bridge.md) on the same Gaussian event space. No identification of this $\Delta_p$ with a different limiting local filtration is assumed.

## 6. CP104-D. Arithmetic degree and tails on these objects

Take the primitive lattice $\Lambda(S)=S\cap\mathbb Z^r$ in each rational fiber and put $f(S)=\log\operatorname{covol}\Lambda(S)$ with value zero in dimension zero. Use $\deg S=-\mathbb E f(S)$ on the admissible objects $\mathbb E f<\infty$, including all finite-range objects. Cauchy–Binet on a lattice basis gives $f\ge0$. At $p$ use the completed primitive lattice, and at the residue field reduce and extend scalars. Each calculation at finite precision is a CP103-R calculation on the actual coefficient labels. Saturation is monotone and compatible with sums on disjoint rows, relabeling and scalar events. It preserves dimensions after reduction. For any integral matrix $g$,
$$
      I_g=[\Lambda(gS):g\Lambda(S)] .
$$
The rank drop between the image after reduction and the reduction of the image is bounded by $\operatorname{ord}_p I_g$ since it counts positive Smith exponents. The local inclusion holds fiberwise for the same reason. Measurability follows from the countable rational subspaces.

**General map identity.** With $K=S\cap\ker g$, let $J_g$ be the volume expansion on $S\ominus K$, equal to one for zero dimension. Then
$$
          f(gS)+f(K)+\log I_g=f(S)+\log J_g.                 \tag{1}
$$
Indeed extend a primitive kernel basis to a lattice basis. After orthogonal projection off the kernel the remaining volume is the original volume divided by the kernel volume. Applying the map multiplies it by $J_g$ and gives an index-$I_g$ lattice in the saturated image. In particular all output heights and defects have finite expectation on admissible inputs since
$$
              0\le\log I_g\le Z_g=f(S)+r\log\max(1,\|g\|_{\rm op}).
$$
This also proves closure under joins, intersections and rational inverse images by using sums of row sets, differences, projections and kernels, clearing fixed denominators. For an inverse image use the kernel of $(x,y)\mapsto gx-y$ on full space plus the specified target and then project.

**Degree inequalities.** Nonpositivity, direct sum, reindexing and action invariance follow from the definition. Scalar events have degree zero and hence satisfy the binary-entropy lower bound. For ambient injective $g$ put $M=\max|g_{ij}|$ and $n_j$ the number of nonzero entries of output row $j$. For any $k$-dimensional input restriction,
$$
        J_g\le M^k\prod_j(1+n_j)^{1/2}.
$$
Indeed the product of the largest $k$ singular values of $g/M$ squared is at most $\det(1+gg^*/M^2)$, bounded by $\prod_j(1+n_j)$ by Hadamard. Handle empty input separately. Thus (1) gives the M33392 `w373349` inequality even with half the row penalty. For coordinate projection $J_g\le1$ and the kernel identifies isometrically with the remaining flat rows. This proves `cut` with zero added row penalty. The degree correction in each case equals $\mathbb E\log I_g=\sum_p\log p\,\mathbb E\,\operatorname{ord}_p I_g$ by nonnegative summation.

For `w626813` in M32461 start with the coordinate basis vectors selected by the scalar events in that fiber. Scan the additional integer columns in the prescribed order, keeping the ones that raise rank. A skipped column already belongs to the saturated lattice. A kept column contributes the index of the old primitive span plus the new column in the enlarged primitive span. The product of these stage indices is the absolute determinant of the selected final basis, since adjoining an independent vector preserves the old unsaturation index. Use the same matching argument as in Section 5 with these selected columns. The averaged column masses are exactly the initial event ranks followed by the successive mean rank increments, and one matrix pays every prime. There is no independence hypothesis on the events for this calculation.

**Unbounded Smith depth and large primes.** If the exponents are $a_{p,j}$, then the part of the total loss carried by $p>P$ or $a_{p,j}>h$ is bounded by
$$
         \mathbb E[Z_g\mathbf1_{\{Z_g\ge \min(\log P,h\log2)\}}].
$$
Indeed on every affected fiber a single nonzero term already reaches that threshold. This tends to zero as both cutoffs grow. For a family the same proof is uniform under uniform integrability of $Z_g$. For a fixed $g$ one can use the sharper variable $\log I_g$ itself. Along a sequence converging in rank metric, uniform integrability of the heights implies convergence of degrees and total defects for fixed maps, by truncation and the disagreement estimate. Finite mean alone does not give a uniform assertion. On an event of probability $1/n$ take the line generated by $(1,2^n)$, zero elsewhere, with projection onto the second coordinate. The mean log index is $\log 2$ although the spaces converge in rank to zero. For prime escape use $(1,p)$ with probability $1/\log p$ as $p$ tends to infinity through primes at least three. These examples have bounded mean height.

**Limitation forced by the source symmetries.** A commuting event realization cannot meet unrestricted renaming together with the chain and independence requirements. On two fair bits the three partitions given by the bits and their parity have entropy $h=\log 2$. Each pair is carried by a permutation of the four letters to the two independent bit coordinates. Thus the centered readings would be pairwise orthogonal of squared norm $h$. Each has inner product $h$ with the common full-information reading of squared norm $2h$, by the compatible-chain law. Projection onto their span would require squared norm at least $3h$. This contradiction uses only second moments. It explains precisely why choosing the factors at the outset matters. The complete rank and degree above do not extend by this argument to the unrestricted noncommuting geometry. No claim is made that the displayed admissible class coincides with every admissibility predicate in the release.
