# 65. Absolute shtukas with Witt operations

15 December 2026 · F0.7a and F0.7b · [Checkpoint](../checkpoints/CP-103-witt-frobenius-and-tree-comparison.md) · [C1](01-cyclotomic.md) · [Residue reconstruction](../research/intrinsic-comparison/residue-reconstruction.md) · [Simultaneous comparison](../research/intrinsic-comparison/tree-adelic-comparison.md)

[Chapter 66](66-adelic-bodies.md) develops the placed comparison on these labels. [CP109-W](../research/intrinsic-comparison/augmentation-face.md) shows why the augmentation filtration matters at a prime dividing the weight.

**Status.** A proposed replacement for the polynomial part of C1. The identities, rigidity and comparison statements below are mathematical claims with written proofs, pending independent review. There is no identification of the sought arithmetic base, no claim of uniqueness among all possible shtuka theories, and no global positivity axiom. We use classical big Witt vectors, symmetric functions and their Hall pairing. See [sources](../references.md#cp-103).

## CP103-W. One integral object and two modifications

Use the connected graded Hopf algebra
$$
 \Lambda=\mathbb Z[h_1,h_2,\ldots],\qquad
 H(t)=1+\sum_{j\ge1}h_jt^j=\prod_{j\ge1}(1-X_jt^j)^{-1},
 \qquad \Delta H(t)=H(t)\otimes H(t).
$$
Here the last product of series uses the same $t$. Weight is the subscript. The Euler coordinates $X_j$ are integral triangular generators. Write
$$
 P_i=[t^i]\,tH'/H=\sum_{j\mid i}jX_j^{i/j}.
$$
The $P_i$ are primitive and are polynomial generators over $\mathbb Q$. Identities of integral polynomial maps may therefore be checked in ghosts over $\mathbb Q$, then reduced. Ghost equality **in the residue field** would be insufficient.

For a finite free lattice $L$ with basis $e_a$ form $\Gamma(L)=\bigotimes_a\Lambda_a$ and set $H_x=\prod_a H_a^{x_a}$ for $x=\sum_a x_ae_a$. A linear map $B:L\to M$ sends $H_x$ to $H_{Bx}$, defining a covariant functor, independent of basis by composition. This is the coordinate algebra convention. A map of the represented spaces of curves has the opposite direction. Direct sums give tensor products of algebras. Tensor products of **coefficient lattices** are a different operation, recovered by the multilinear theorem below.

A curve in an alphabet $x$ is $\prod_i(1-x_it)^{-1}$. On alphabets define Witt multiplication $*$ by taking the alphabet of all products $x_i y_j$, and define $F_m$ by raising each letter to the $m$-th power. Each output coefficient is separately symmetric with integer coefficients, stable under adjoining zeros. The fundamental theorem of symmetric polynomials, with the triangular change from elementary to complete functions by series inversion, gives integral universal polynomials. Specialization to at least $D$ independent letters per alphabet is injective through weight $D$ over any field or $\mathbb Z$. The ghosts of the output are respectively $P_i(x)P_i(y)$ and $P_{mi}(x)$. Thus $*$ distributes over addition of curves (ordinary series product), with unit $(1-t)^{-1}$. Write $A_m=F_m^*$ for the operation on the coordinate algebra. It satisfies $A_p f\equiv f^p\bmod p$ for integral $f$, by the alphabet description. The pullback $V_m^*$ of Verschiebung sends $H(t)$ to $H(t^m)$, hence $V_m^* A_m$ sends $P_i$ to $mP_i$.

On each finite weight cutoff $D\ge1$ over $R=\mathbb Z[q,q^{-1}]$, keep **both** marked maps from the $\psi_n$-pullback, with $\psi_n q=q^n$. In the constant trivialization their matrices are given by
$$
 D_n(q)H(t)=H([n]_q t),\qquad
 B_n(q)H(t)=\prod_{a=0}^{n-1} H(q^a t),\qquad
 B_n(q)P_i=[n]_{q^i} P_i .
$$
Here $[n]_s=1+\cdots+s^{n-1}$. Both satisfy $\Phi_m(q)\Phi_n(q^m)=\Phi_{mn}(q)$, by the bracket identity for the first and enumeration of the exponents for the second. They commute as untwisted matrices at fixed parameters. The first is C1 on weights. The second requires the enlarged localization
$$
                 R\left[1/\prod_{i=1}^{D}[n]_{q^i}\right].
$$
Indeed $B_n h_i=[n]_{q^i}h_i+$ terms in lower generators, so it has a triangular inverse there. The bracket identity at every $q^i$ gives consistent localizations for composition. Already $n=D=2$ needs a factor vanishing at a primitive fourth root where $[2]_q$ is a unit. At $q=1$, $D_n$ acts by $n^i$ in weight $i$, whereas $B_n(1)H=H^n$ and $B_n(1)=V_n^*A_n$.

The second modification is forced among integral algebra maps by its action $[n]_q$ on $P_1$ and the endpoint relation
$$
                   B_n(q) A_m=A_m B_n(q^m).
$$
Apply the identity to $P_1$ for each $m$ and use torsion freeness. All identities involving weight-changing maps are on the tower, through the weights where defined. The $\Gamma(B)$ commute with these operations. The two modifications act in a single input of a multilinear law to give the output modification, by the ghost description of $*$ and homogeneity. Acting on several inputs multiplies the effects. One must retain the indicated $q$-endpoints when composing semilinear modifications.

**Proposed category.** Start with these towers, with the integral Hopf structure, Adams operations, the two modifications, and the metric below. Take degree-preserving Hopf maps commuting with Adams, with constant integral coefficients on the original lattices, extending over $R$ with the modifications. Allow separately additive homogeneous laws for tensor operations as in CP103-U. Keep the lattice before localization and take reduction of its entire tower. Large weight is part of the object. Marks such as translations and weighted flags live on the object and need not be automorphisms in this category. This specifies a concrete generated category and its residue version. The unqualified term absolute shtuka in this proposal refers only to this model.

## CP103-W, continued. Frobenius at the cyclotomic divisor

There is a converse to the endpoint construction. Begin with the integral matrices $B_m(q)$ and the universal curves, without supplying any $A_m$. Keep the **forward** matrix even at its bad divisor. Over $\mathbb Z[\zeta_m]$ specialize $q$ to a primitive $m$-th root and use the constant source coordinates at $q^m=1$. Then
$$
       \big(B_m(\zeta_m)H\big)(t)
        =\prod_{a=0}^{m-1}H(\zeta_m^a t)
        =\big(A_m H\big)(t^m),\qquad
       A_m h_j = B_m(\zeta_m)h_{mj}.
$$
Indeed on each letter the denominator product is $1-x^mt^m$. Thus all other degrees vanish, the surviving coefficients descend to $\mathbb Z$, and replacing $t^m$ by $t$ is unique. The identity gives the indicated map from weight $j$ to weight $mj$. It is independent of the primitive root. Reduction at a prime above $p$ when $m=p$ gives precisely $h_j^p$ since the product becomes $H(t)^p$. The calculation works integrally before reduction, including at a ramified divisor. The original $D_m$ kills every positive weight at this root for $m>1$.

Consequently CP103-U may be stated by requiring compatibility with the reindexed output of the integral cyclotomic modification. Its Frobenius operations can be constructed internally. The reindexing uses the distinguished curves, or equivalently their Verschiebung structure. Commutation with the unreindexed forward operators alone is insufficient. More precisely for unary degree-preserving Hopf maps between such towers commuting with $B_m(q)$, compatibility with $A_m$ follows already from compatibility with $V_m^*$ for each $m$. In fact $B_m(\zeta_m)=A_m V_m^*$ on coordinates, and $V_m^*$ is surjective through the required range since it sends $h_{mj}$ to $h_j$. Commute the map through this factorization and cancel the surjection. Conversely the classification below shows that integral and residue scalar matrices commute with Verschiebung.

This gives two routes to the same category, one by Adams operations and one by the integral modifications and the curve reindexing. It does not show that the curve marking follows from an abstract localized module, or that every proof requires $q$.

For the condensed realization of these same marked maps, the fixed-point cokernel, the first integral Witt carry, and a common change of coordinates preserving both composition laws, see the [condensed Witt guide](../research/condensed-witt/README.md). The [trace-and-norm construction](../research/condensed-witt/trace-norm-overlap.md) presents both maps from one finite free algebra and computes where its split presentation fails integrally.

The [marked composition comparison](../research/foundations-bridges/witt-marked-composition.md) identifies the first images on the literal $q=1$ fiber. Its [varying-parameter test](../research/foundations-bridges/witt-varying-middle-kernels.md) gives different first kernels at $q=1+e$ in characteristic $3$ at $e$-depth five. The completed composition is unaltered: the actual common terminal arrow kills the named difference.

On the supplied Laurent model, [proper-subset evaluation](../research/condensed-witt/proper-subset-evaluation.md) computes the last interpolation condition lost at each depth. The [conductor](../research/condensed-witt/proper-face-conductor.md) identifies the same condition over the Laurent ring and classifies the intermediate orders. A [normalized integral pushforward](../research/condensed-witt/integral-pushforward.md) recognizes the full order if it is defined on the entire candidate algebra. Its projective realization is an independent example. Recovery of this functional on an intrinsically defined overlap remains open.

The [integral adjoint of marked composition](../research/condensed-witt/composition-adjoint.md) uses the normalized functionals on the supplied finite algebras. In rank four modulo two, the adjoint remains nonzero even though its composite with the forward map vanishes.

## The local sectors and the earlier Hasse tests

Over $\mathbb Z_{(p)}$ use $Y_{k,j}=A_k X_{p^j}$ for $p\nmid k$ and $j\ge0$. Since
$$
 P_{kp^j}=\sum_{i=0}^j p^iY_{k,i}^{p^{j-i}},
$$
$Y_{k,j}=kX_{kp^j}+$ a polynomial in smaller indices. This follows over the rationals by comparison and is integral by construction. The leading coefficient is a unit. Every weight occurs exactly once. This gives the classical splitting into $p$-typical factors, compatibly with addition and multiplication by the displayed ghosts. In particular at fixed $k$ one gets the actual Witt carries, with weights $kp^j$. The changes have unit determinant locally. For $k=1$ the original digits occur without a change of weight.

Translate using Witt subtraction at an integral center. This retains a triangular filtered basis with the same associated graded. Transport $D_n$ in that basis. At $n=p$ modulo $p$ the order in $q-1$ of the resulting vector of a constant polynomial is $(p-1)$ times its minimum centered weight since $[p]_q=(q-1)^{p-1}$. This recovers [CP102-S](../research/intrinsic-comparison/cyclotomic-jets-and-seven-flags.md), including the use of partial weights by applying the dilation only in the selected variables. It also shows how to impose finitely many local center prescriptions of finite precision on a common integral object. Invert the triangular changes modulo the prescribed powers, then use CRT on the $X_i$ at each weight. This does not assert arbitrary infinite simultaneous lifting. The ordinary integer center $a$ is $(1-t)^{-a}$ with every ghost $a$.

An [external comparison on the one-letter Witt unit](../research/condensed-witt/one-letter-endpoint-content.md) applies Le Blanc's ordinary coefficient-content formula to the quotient of the two supplied forward outputs, at the center and at a primitive root. It also distinguishes the projected ghost-order conductor from the Smith factors of the original weight-two map. It neither recovers the marked lattice nor identifies the two general endpoint formulas.

## CP103-U. Classification, also at a finite residue cutoff

Take $r\ge1$ slots, each with a finite list of independent curves. An output through $D$ is a curve $G$ with constant term one, whose coefficient of $t^j$ is a polynomial homogeneous of weight $j$ **in each slot**. Require additivity in each slot for curve addition, as polynomial identities. Require for every prime $\ell$ that applying $F_\ell$ to all inputs gives $F_\ell G$ through $j\ell\le D$. Coefficients here are constant over $\mathbb Z$ or $\mathbb F_p$. Equality is polynomial equality, never just equality on the finite set of rational points.

**Theorem.** For one output the laws are precisely
$$
        G=\prod_{i_1,\ldots,i_r}
           (H_{1,i_1}*\cdots*H_{r,i_r})^{b_{i_1,\ldots,i_r}}.
$$
Over $\mathbb Z$ the coefficients $b$ are unique integers. Over $\mathbb F_p$ they are unique modulo $p^h$ where $p^{h-1}\le D<p^h$. Compatible residue laws at all weights therefore have coefficients in $\mathbb Z_p$. Each displayed law respects the two modifications in the single-input sense above.

**Proof.** Split each list by addition into curves supported in one component. Separate additivity reduces the calculation to one curve in each slot. Split each alphabet further into letters. On single letters $x_i$ the output is $g(t\prod_i x_i)$ by separate homogeneity. Conversely this determines the law, by additivity and the injective alphabet test. Frobenius compatibility gives, for $\ell$ prime to the residue characteristic,
$$
                     \prod_{\zeta^\ell=1}g(\zeta u)
                          =g(u^\ell)\pmod {u^{D+1}}.
$$
Indeed for any alphabet the left operation is $(F_\ell g)(u^\ell)$ by multiplying over roots, an integral polynomial identity, and only output weights up to $\lfloor D/\ell\rfloor$ enter. Work in a splitting extension if needed. Over $\mathbb Z$ use every prime.

Divide out the power of $(1-u)^{-1}$ matching the first coefficient. In characteristic $p$, whenever the next nonzero coefficient has index $p^j$, divide out the matching power of $(1-u^{p^j})^{-1}=(1-u)^{-p^j}$. These factors themselves satisfy all the identities. If the remaining series first differs from one at degree $d$ with a prime divisor $\ell$ invertible in the field of calculation, the left coefficient is $\ell [u^d]g$ and the right coefficient is zero. This is impossible. In characteristic zero apply this argument over $\mathbb Q$ after the integral first step. We have exhausted all indices. Uniqueness follows from the first nonzero coefficient of $(1-u)^{-b}-1$ at $p^{v_p(b)}$ in characteristic $p$, and at one in characteristic zero. The laws constructed from $*$ satisfy even the omitted Frobenius at $p$ by integral specialization. This proves both directions. ∎

Composition, including substitution on disjoint groups of slots, is ordinary matrix or multilinear composition on the coefficients, by distributivity and associativity of $*$. This gives the universal tensor product on labels over $\mathbb Z$ or $\mathbb Z/p^h$, and on compatible finite free systems over $\mathbb Z_p$. In particular an array is itself a law, and grouping at a site is represented by the tensor product of its label modules. Use dual labels for contravariant legs. There is no chosen lift of an array in the residue theorem. A $p$-adic exponent means its compatible truncations.

**Removal test.** Drop Adams compatibility. The operation $A_b V_b^*$ on coordinates, $b>1$, gives a homogeneous additive law commuting with both fixed-parameter modifications. Its ghost multiplier is $b$ on indices divisible by $b$ and zero otherwise. On one letter the series is $(1-x^bt^b)^{-1}$. For prime $b\ne p$ through $D\ge b$ this fails the $F_b$ test and cannot be a scalar power. Thus the modification cocycles alone leave spurious maps. Over $\mathbb F_p$ the weight cutoff for distinguishing $0$ from multiplication by $p^{h-1}$ is sharp.

## CP103-M. The real normalization and its determinant

Use a real parameter $q>0$ at the metric stage. On a single orthonormal label put
$$
 \langle P_\lambda,P_\mu\rangle_q
   =\delta_{\lambda\mu} z_\lambda\prod_{i\in\lambda}\frac{[i]_q}{i},
 \qquad z_\lambda=\prod_{i\ge1}i^{m_i}m_i!,
 \quad P_\lambda=\prod_{i\in\lambda}P_i ,
$$
where $m_i$ counts parts. Orthogonal labels give product forms. Equivalently give the copy of the real label space in mode $i$ its metric times $[i]_q$, take the symmetric algebra with monomial squared norms including the factorials, and tensor the modes. This construction is independent of orthonormal frame. Indeed the metric in symmetric degree $a$ is $a!$ times the tensor metric on symmetrized tensors. It gives $\Gamma(B)^*=\Gamma(B^*)$ on real spaces, using extension in the primitive coordinates.

We have the exact identity
$$
                  \langle A_m f,A_m g\rangle_q
                    =\langle B_m(q) f,g\rangle_q
$$
on the constant real fibers. For a partition, $z_{m\lambda}=m^{\ell(\lambda)}z_\lambda$ and $[mi]_q=[i]_q[m]_{q^i}$. Polarize and tensor. Among orthogonal-mode symmetric algebra metrics of this type, normalization of the first primitive to norm one forces all the others by taking $f=g=P_1$. This is an identity of forms, not an isometry between the metrics at $q$ and $q^m$. At $q=1$ the integral Schur basis is orthonormal. Indeed the Cauchy identity
$$
 \sum_\lambda s_\lambda(x)s_\lambda(y)
 =\prod_{a,b}(1-x_a y_b)^{-1}
 =\sum_\lambda P_\lambda(x)P_\lambda(y)/z_\lambda
$$
identifies the inverse Gram tensors. The first equality follows by expanding the Cauchy determinant by minors and dividing by the two Vandermondes, the second by exponentiating its logarithmic series. The Schur functions form an integral basis by unitriangular expansion in monomial symmetric functions. Only the fiber at one is used for the following arithmetic normalization.

**Volume theorem.** On pure weight $d>0$, if $B$ has positive singular values $\sigma_1,\ldots,\sigma_r$, the positive singular values of $\Gamma_d(B)$ are the multiset
$$
              \prod_{i=1}^r\sigma_i^{\ell(\lambda_i)}
          \qquad \left(\sum_i|\lambda_i|=d\right).
$$
Use the singular value decomposition and the orthogonal invariance just proved. A zero direction kills precisely monomials using that direction. In particular for an inclusion of rank $r\ge1$, the logarithmic volume ratio between source and image is multiplied by
$$
             c_{r,d}=\sum_{\sum_i|\lambda_i|=d}\ell(\lambda_1)>0
$$
where the ratio is image volume divided by source volume. Each label contributes the same exponent by symmetry. For an inclusion in a lattice, the index in the saturation is raised to this same power. To see the latter, use integral Smith bases, for which the ambient first $r$ labels give a direct summand in weight $d$. On their span compute the determinant in primitive monomials over $\mathbb Q$. This also works locally over $\mathbb Z_p$. A Euclidean lattice of covolume $V$ therefore has covolume $V^{c_{r,d}}$ in weight $d$, measured at $q=1$ relative to the integral polynomial lattice. Rank zero has zero log volume by convention. Applying the formula to a Hermitian metric uses unitary frames and the same absolute determinant convention per embedding.

Consequently any positive homogeneous weight recovers the original determinant degree on dividing by $c_{r,d}$. On pure tensors of the label spaces the product norm at weight one is exactly the Frobenius norm used in the adelic comparison. This result identifies a metric and the degree it actually computes. It does not repair a failure of a fixed determinant metric to realize an additive entropy degree on an unrelated diagram. [The next note](../research/intrinsic-comparison/residue-reconstruction.md) recovers the finite-place subobjects and costs.

## Scope of the proposal

The Hopf tower with Adams is rigid enough to force the coefficient category. Its residue version recovers more than reduction of the weight-one lattice, and the extra modification and metric have a precise normalization. The integral category has an equivalent description by free lattices. In particular an ordinary lattice proof can still replace the tower after reconstruction. Neither the rigidity identities nor the choice to use these objects implies a global comparison for arbitrary tensors. The comparison in CP103-T requires a separate proof.

## All finite placed arrays, and the difference between realization and proof

Fix a number field $K$ with an integral basis of $\mathcal O_K$. Give its label the bilinear multiplication law and a unit, and use based free $\mathcal O_K$-modules, viewed as finite integral labels with that action. Use $\mathcal O_K$-multilinear laws, checked by commutation with multiplication in each input. Invert nonzero integers for rational maps. There is a concrete identification of the following **whole finite operation system**, without any tightness or placement restriction.

1. An array on based $K$-spaces is an $\mathcal O_K$-multilinear law on their dual integral labels divided by a positive integer. Its value is in the coefficient label. Conversely evaluate a law on all dual basis tuples and divide by its denominator. By CP103-U each integral law is exactly a multilinear coefficient map, so both assignments are inverse and equality is checked after clearing denominators. An integral array is characterized by the existence of denominator one.
2. Products, local grouping, arbitrary linear maps, coordinate block sums on prescribed sets, permutations, trivial legs and contractions agree. This follows by multilinear expansion on the bases, using the coefficient multiplication law and ordinary addition of curves. A based tensor over $\mathcal O_K$ can be constructed directly on pairs of basis labels. This also realizes the balanced tensor by its universal property. At a finite place integrality of a linear map is membership of every coefficient in the specified component lattice, as in CP103-R. Denominators must be included in that test.
3. At each embedding take orthonormal coordinate bases for the individual $K$-legs. The norm on the resulting tensor is the square root of the sum of squared absolute values of its entries, by the weight-one form and the product metric. Keep the embeddings separately. Under extension $K\subseteq K'$ scalar extension takes each coefficient to its image. The ring inclusion is an integral unary law preserving multiplication and the unit. Changes of integral basis act by mutually inverse laws. Any finite array and finite collection of restrictions over $\overline{\mathbb Q}$ already occur at a finite level.

Thus for **all** finite placed tensors the existence statement A3 of the [OpenAI source](../references.md#cp-103) can equally be formulated on this rationalized system, with the original placement sets, operations, norms, absolute values and local weights. The place spaces are unchanged and reindexing all evaluation coordinates preserves pointwise convergence, hence also the Borel statement. As a conditional transfer, assuming that external theorem gives a functional here. This observation alone supplies no independent proof and does not identify any particular external choice with the explicit functions constructed in CP103-T. The latter have internal proofs on their smaller domain. Placement, integral bases or lattices, and the number-field multiplication are genuine marks. A global derived realization of the released comparison systems would require additional work.

## CP108-W. A comparison read directly on positive weights

On the integral tower, quotient each input separately by products of positive weights. At weight $d$ a law of arity $s$ gives $d^{s-1}$ times its coefficient array. Divide before reduction. In particular the Adams operation multiplies the linear quotient by its index while Verschiebung brings the generator back unchanged. The proof and a separate calculation on the **full** polynomial labels are in [CP108-W](../research/intrinsic-comparison/witt-placed-loss.md). At each two-site placement the initial slope of the local gap is the log image index at that prime divided by rank. Every positive weight recovers this slope after the indicated normalization. On the [complementary flag families](../research/intrinsic-comparison/anchored-flags.md) the same integral labels give a simultaneous bound, including a finite-scale limit for weights growing sublinearly in rank. The rank symmetry of [CP-S17-R](../research/intrinsic-comparison/ulam-rank-frobenius.md) has different hypotheses and does not recover the integral transport. See the [audit](../checkpoints/CP-108-support-audit.md) for the distinction.

## CP110-B/P. Planar comparison on the free coefficient part

[The finite obstruction](../research/intrinsic-comparison/planar-obstruction.md) and [the selection proof](../research/intrinsic-comparison/planar-selection.md) develop the earlier realization into a derivation on these free labels. They use OpenAI's compression, controller, finite spectrum, grid and code results. The simultaneous adelic existence theorem is not a premise. The proof gives a relative entropy correction and lets one tilt individual legs in the polynomial estimate. This is a source-dependent mathematical argument awaiting review. The unrestricted arithmetic field of flags and an independent replacement of the network construction remain open.

**Growth-graded comparison.** On finite-free labels in the packet category, [the top length inclusion](../research/intrinsic-comparison/witt-length-grades.md) is a natural isomorphism at its own growth grade. It gives a split normalized Frobenius, including at the bad primes, and a fixed-depth Smith formula. This is separate from the [ungraded natural retraction cost](../research/intrinsic-comparison/witt-natural-retractions.md), where the exact denominator can exceed the top-layer scalar already in degree two.

[CP-126](../research/intrinsic-comparison/witt-natural-retractions.md) gives the exact natural ungraded multiplier $m^d\prod_{p\mid m}p^{v_p(d!)}$ in all weights. This measures a linear natural left inverse on finite free labels; it is not the price of an unrestricted placed comparison.

[Coherent integral domains and their exact indices](../research/intrinsic-comparison/witt-coherent-domains.md) extend the unary backwards operation to primitive marks on the chosen carriers. Joint carriers must be distinguished from ordinary separated tensor slots. Their relation to the actual Beal Witt slot is only a residue shadow, not an exact comparison. [Depth-two jet computations](../research/intrinsic-comparison/depth-two-witt-jet-carries.md) provide a separate control on the actual carries.

[CP-146](../checkpoints/CP-146-beal-slots-and-taylor-buffer.md) separates the untilt CRT conductor of the actual Beal column from the project's coefficient Witt operations. The exact two-order-one pivot law exhibits a Frobenius coupling before the conormal layer. The finite Taylor calculation is a rank-preserving, buffered kernel comparison and does not produce the general analytic constructions.

[CP-150](../checkpoints/CP-150-paired-two-layer-beal-pivots.md) derives the exact paired Beal pivots after two lower-slot reads in the actual untilt rings. The second upper reading depends on the genuine thickening coefficients. For the slope $s=p$ the lower kernel leaves one scalar module simultaneously in all remaining receivers.

[CP-156](../checkpoints/CP-156-rational-a-even-beal-fibre.md) applies the shared untilt elimination to the actual rational A-even two-adic $D$ fibre of the pinned Beal paper. It computes its unique optimal weight and normalized saving after the source fee. The examples realize the rational fibre orders, not putative powered triples.

[CP-204](../checkpoints/CP-204-sharp-beal-shared-core-compression.md) bounds the loss of local Witt pivot sharing by a sharp pair-incidence sum for the actual Beal receivers. This supplies a finite common-core approximation of those readouts.

[CP-210](../checkpoints/CP-210-beal-finite-flag-transport.md) recovers the stated local weighted flag domains on finite cores from exact congruence data and gives matching-order height cost for a common integral lift.

[CP-216](../checkpoints/CP-216-actual-beal-native-finite-core.md) realizes a marked finite sixteen-coordinate chart on a saturated common Beal order. The inherited root is relative, not a simultaneous root of the constant uniformizer in different receiver slots.
