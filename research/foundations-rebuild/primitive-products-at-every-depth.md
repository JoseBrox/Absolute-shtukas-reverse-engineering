# Primitive products at every depth and the index of a product map

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/cbbaa01292c550771f76dd681cadf2fc230d3cf2/research/foundations-rebuild/primitive-products-at-every-depth.md).*

**AP-007.5c.** Work with the integral system reconstructed from the full-word volumes of [AP-007.4b](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7b9c5d8c062e58df98bb63eb7848e970abfc57fd/research/foundations-rebuild/prime-volumes-on-the-full-word-space.md) by [AP-006.14d](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md). We prove exact products at every prime for a generated primitive lift against **any** disjoint finite-level system, including systems with higher-precision witnesses. Both factors may involve arbitrarily many frames. We also obtain the total local index of a product of two maps. The proof uses [AP-007.5a](complementary-rows-on-the-physical-labels.md) and [5b](convolution-for-arbitrary-linear-systems.md). It retains the same averaged volumes and all their determinant inequalities.

## 1. Statement

Use the notation of [AP-006.2 §§1–4](../intrinsic-comparison/geometry-from-prime-power-tests.md#1-finite-tests). In the signed system take the ordinary limits and, if used, the same common subsequence of normalized copies as in AP-006.14d. Supports are disjoint sets of actual input positions. Use the generated rational geometry on these supports and its rank completion. At a prime $p$, $\Lambda U$ is the unique pure or primitive tower representing the rational subobject $U$. In $a$ rows it is a subobject of $O^a$ and has length $n r(U)$ modulo $p^n$. We write $(\Lambda U)_n$ for that reduction, $Q_n^a$ for the complete finite sort, $w_n$ for length. In particular $Q_n^a$ admits formulas computed at any higher precision and then reduced to $n$.

In an $a$ by $b$ array define $S\boxtimes T$ by requiring $S$ in each column and $T$ in each row. Over the generic point use the same definition with rational constraints. For $S\in Q_n^a$ from the first support and $U$ rational on the second,
$$
            w_n\big(S\boxtimes(\Lambda U)_n\big)=w_n(S) r(U).         \tag{1}
$$
This operation commutes with sums, intersections and integer matrix images on the first coordinate, including witness projection. Inverse images use the ambient $(\Lambda U)_n$ in each row. For rational $V,U$,
$$
            (\Lambda(V\boxtimes U))_n
                        =(\Lambda V)_n\boxtimes(\Lambda U)_n.         \tag{2}
$$

For an integer matrix $f$ on $V$ put
$$
                 I_p(f,V)=\ell(\Lambda(fV):f\Lambda V),
$$
the index in length units. There is no surjectivity requirement and the target may have extra rows. Then
$$
 \boxed{\quad I_p(f\otimes g,V\boxtimes U)
          =r(gU) I_p(f,V)+r(fV) I_p(g,U).\quad}                      \tag{3}
$$
The usual zero convention applies to an absent image. For finite presentations the indices have finite $\log p$ weighted sum by [AP-006.2 §5](../intrinsic-comparison/geometry-from-prime-power-tests.md#5-why-the-single-weighted-image-sees-successive-indices). Formula (3) also holds for extended nonnegative lengths. It is not in general a formula for the sum of *capped* indices. We give the capped calculation below.

## 2. At a single local functional

The local volumes are expectations with a word limit and a hub limit. Here is a precise way to retain the common sample in products. Fix $p$ and a countable family of labels and systems closed under the operations in use, including disjoint copies. A specified calculation uses only countably many inputs, including any sequences used for metric completion. Include the positive lists needed at every stage along the sequences below. One can treat any such family at once.

For each word length $l$ evaluate at a support sample of the simultaneous comparison law at $p$ the two tables
$$
        q_{l,h}(B)=P_p^*(T_l^\pm(B))-h\log D_l,\qquad h=1,2,\ldots
$$
on positive lists, including their shifts. Use the notation of AP-007.4b, allowing both hub orientations. For fixed coordinates these random variables are bounded uniformly in $l$ by the pivot and identity estimates and are measurable by the Gauss count formula. Take the weak limit of the joint laws along the given word ultrafilter on the product of those compact intervals. It exists by compactness. Every point in its support is a limit along an ultrafilter on pairs (word length, sample) projecting to the original word ultrafilter. Indeed for any neighborhood of the point the lengths on which that neighborhood has positive probability belong to the ultrafilter, by testing a continuous nonnegative function supported there. This gives the finite intersection property for the neighborhoods and the prescribed length sets.

At such a point $\alpha$ we may therefore evaluate all additional auxiliary tests needed for the proofs at that same ultrafilter. There is no requirement of a measurable choice of this extension. All recorded coordinates are determined by the point. In particular the limits
$$
                  f^\alpha(B)=m\lim_{h\to\infty}
                              \big(q^\alpha_h(B)-h\log m\big)         \tag{4}
$$
for $m$ rows are measurable limits, decreasing by hub transport and bounded above and below uniformly on each list. Their averages are exactly $f^\pm(B)$ by bounded convergence and the order of the two limits.

Every such extension of the table (4) satisfies the full matrix rules, disjoint product rule and complementary identity of AP-007.4b §§2–3 and AP-007.5a. Indeed the proofs of these rules work before expectations, with all errors uniform over the samples at fixed $p$. In AP-007.5a the changes of alphabet and mask arguments apply at every sample, and the opposite construction uses the very same sample. For second moments relative to the origin use domination of the integral switches by their geometric values on count projections. The latter have finite second moments by AP-007.3. Finally
$$
                       Z_{1/h}(B)=\exp(q^\alpha_h(B)/h)
$$
satisfies (2) of AP-007.5b. Products add in $q_h$ by the bounded tag argument at fixed $h$. The augmentation by $I_s$ is obtained by adding the two hub outputs of a block sum, so its increment in $Z_{1/h}$ is at most $m e^{s/h}$. The diagonal estimate at zero and the width limit $h$ give precisely this cost. The remaining assertion is monotonicity and convergence in (4). Thus **each component** has the convolution and maximum laws of AP-007.5b. No prime-height inequality at an individual sample has been used.

## 3. Conditional distributions in a bounded window

Pass to windows by [AP-006.14d §§2–4](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#2-two-point-rigidity-and-the-common-raise). We describe the limits carefully because a common raise changes the reference lattice.

At finite dilation $T$ a named input is the clipped lattice from (3) there. Before taking a common raise limit at $c$, replace each signed label $X$ in all expressions by $X+cD$ on its support, where $D$ is the discrete reading. This replacement includes $0$, hence also the origin, now $H=L_{cD}(0)$. A zero or full predicate may always be interpreted literally. Labels in a dilated expression include the dilation before the raise. On disjoint supports the two base lattices $H,H'$ give exactly $H\otimes H'$ on the union. The common support is used within each expression. Thus extension to the union in the first variable amounts to tensoring the entire presentation by the second base, including all its witnesses and floors. This uses the substitution rule of AP-007.5b §2. Normalized repetitions, when used, act separately on the supports before these operations.

For a finite-level formula $S$ in $a>0$ rows take its pullback $A$ between $H^a[-n]$ and $H^a$. This includes formulas using higher precision by adding the depth $n$ floor on reduction. At the component of §2 let $\mu_{S,n}$ be the law of **minus** the height of $A$ against $H^a$, multiplied by $a$. It is a positive measure of mass $a$ supported on $[0,n]$. In this convention the full row has depth zero, a missing row depth $n$. The component length is
$$
                   \int (n-z)\,d\mu_{S,n}(z).                       \tag{5}
$$
Reduction to $j\le n$ caps the depth at $j$, by the two-chain calculation. These measures are measurable in the component. Their integrals against $(u-z)_+$ at rational $u$ are given by the joins of $A$ with $H^a[-u]$, after subtraction of the floor volume. Include the corresponding lists in §2. The functions determine a measure of fixed mass on the compact interval and generate its weak topology by linear combinations and uniform approximation.

For a disjoint formula $T'$ in $b$ rows with pullback $B$ between the corresponding bounds, write $\mu=\mu_{S,n}$, $\mu'=\mu_{T',n}$. The two cylinders are $A\otimes(H')^b$ and $H^a\otimes B$. By (11) of AP-007.5b, now written for negative heights, their join has volume computed by the smaller depth. Thus by modularity the **intersection**, reduced at depth $n$, has length
$$
       \int\!\!\int (n-\max(z,z'))\,d\mu(z)d\mu'(z').                \tag{6}
$$
On the other hand $A\otimes B$ with the common floor added lies inside this intersection. By (1) of AP-007.5b it has length
$$
                  \int\!\!\int (n-z-z')_+\,d\mu(z)d\mu'(z').         \tag{7}
$$
We will use this latter product inside the volume lattice only. We do not need to name it as a new predicate in the finite language.

Here and below the same component is used in both measures. At the finite stage the component length of the image of the product in (7) under $f\otimes g$ is (7) with the measures of $fS,gT'$. Indeed the pullback of $fS$ is $fA$ plus the floor in its target rows. This is a full-row image using the additional identity on the floor, even if $f$ has deficient rank. Apply interchange to these two enlarged images. All terms with a floor factor lie in the output floor by integrality. This proves the assertion. Consequently the length of $(f\otimes g)(S\boxtimes T')$ lies between this last value and that value plus the difference (6) minus (7) for the inputs, by contraction of image distance.

We now take common limits in the laws of the measures. At the finite stage also record all the component lengths of formulas, including the distances needed, by (5). The space of measures of a fixed mass on a compact interval is compact for weak convergence. For any requested countable collection one can use sequences of positive stages approximating the final **averaged** lengths on increasing finite subcollections, with error tending to zero. First choose a normalized repetition index in the specified subsequence if used, then a sufficiently large dilation, and then a common raise large enough for these finitely many expressions. This is exactly the iterated limit of AP-006.14d, since each length is a difference of two matrix values plus a constant. Each stage can include all the identities and disjoint copies for the indicated finite tests. Unused coordinates may be filled arbitrarily within their compact bounds until included. Take a weakly convergent subsequence of the joint laws. Denote the resulting component by $\omega$.

In the limit the average of each (5) is precisely $w_n(S)$. The identities for reduction, (6), and the image bounds following (7) hold almost surely because their integrands are bounded continuous on the respective compact sets and the constraints are closed. Renamed copies have identical component measures since the tests are invariant under consistent permutations sample by sample. For (6) this gives
$$
     w_n(S\boxtimes T')=\mathbb E_\omega
       \int\!\!\int (n-\max(z,z'))\,d\mu^\omega_{S,n}(z)
                                             d\mu^\omega_{T',n}(z'). \tag{8}
$$

These assertions also apply in the completed sorts. Here are details. In the finite stages the absolute change in the integral of $(u-z)_+$ when a predicate is replaced by another is at most their unnormalized lattice distance, by modularity after adjoining the common depth $u$ floor. Each such floor integral lies in $[0,na]$ for $0\le u\le n$. For sequences approximating elements of $Q_n^a$ with summable successive distances, the limiting component distances have summable expectations, hence summable values almost surely. The component measures therefore converge weakly almost surely by the determining functions just given. Equivalent approximations give identical measures by using a common subsequence of summably small mutual distances. The operations used in (8) and the image bounds are continuous in the averaged distance. For a cylinder one pays at most the number of copies of the changed predicate times its distance, then uses contraction of meet and of images. Reduction is also a contraction. This proves the assertions including compatibility with all levels of any countable diagram of towers. The primitive representatives of §1 have approximations on their own supports by the saturation and completion construction in AP-006.2 §4. In particular no uniqueness of a law on auxiliary measures is needed.

## 4. Why a primitive lift has deterministic depth law

For $P=\Lambda U$ in $b$ rows, compatibility of its measures in §3 and $w_j(P_j)=j r(U)$ imply
$$
           \mu^\omega_{P_n,n}=q(\omega)\delta_0+
                                     (b-q(\omega))\delta_n           \tag{9}
$$
with the same $q$ at all $n$, almost surely. For $n>1$ the integrand
$$
                  (n-z)/n-(1-z)_+
$$
is positive on $(0,n)$ and zero at the endpoints. Its integral in expectation vanishes by comparing depths $n$ and one. Reduction identifies the remaining endpoint masses and $\mathbb E q=r(U)$.

Take a renamed disjoint copy $P'$. In (8) the two copies have the same $q$, so
$$
                w_n(P_n\boxtimes P'_n)/n=\mathbb E q^2.             \tag{10}
$$
The limit on the left is $r(U)^2$. Indeed call the two cylinder towers $L,M$. The length of their finite intersection is the sum of their lengths minus the length of their sum. All three of these latter systems are reductions of towers, since sums commute with reduction. By [AP-006.2 (7)–(8)](../intrinsic-comparison/geometry-from-prime-power-tests.md#4-elements-saturation-and-the-generic-point), division by $n$ and passage to the limit gives the rational rank of the intersection, namely $r(U)^2$ by generic disjoint independence. Here the generic result uses the signed grading of [AP-006.14b](../intrinsic-comparison/signed-grading-and-the-raised-volume.md) on the positive inputs from AP-007.3. We have **not** commuted intersection with reduction in this step.

Thus $q=r(U)$ almost surely. Substitution in (8) gives (1). The primitive lift of the generic intersection is the intersection of the primitive towers by AP-006.2 §4. Its reduction lies in the finite intersection and has the length of (1). This proves (2). For intersections with a fixed primitive cylinder, sums of images lie in the required sum constraint and intersection is literal. Modularity and (1) force equality on sums. For an integer matrix $f$ the kernel on the product is the product on the kernel. Subtract (1) for the kernel from (1) for the source. Rank-nullity gives the full length of the product on the image, so equality follows again by inclusion. For inverse image add the target constraint in the graph and project, or impose the rows directly inside the primitive cylinder. These proofs apply to completed sorts. They also give the corresponding operations on compatible towers by the decreasing-limit formula [AP-006.2 (6)](../intrinsic-comparison/geometry-from-prime-power-tests.md#3-from-finite-lengths-to-compatible-levels). At any fixed depth, a decreasing limit of the images of product constraints commutes with the fixed primitive factor by metric continuity.

## 5. Images and total index

For any two inputs in (8) with at least one a primitive reduction, (6) equals (7) almost surely. Indeed one depth takes only values zero and $n$. The image bounds of §3 thus give, with $P=\Lambda V$, $Q=\Lambda U$,
$$
  w_n\big((f\otimes g)(P_n\boxtimes Q_n)\big)
      =\mathbb E_\omega\int\!\!\int (n-z-z')_+
                    \,d\mu^\omega_{fP_n,n}(z)d\mu^\omega_{gQ_n,n}(z'). \tag{11}
$$
The two image measures need not be deterministic. In particular the expectation here is outside the product.

Write $L=fP$, $R=\Lambda(fV)$ and $a'$ for the target arity. The compatible depth measures of $L_n$ are the caps at $n$ of a measure $\mu_L^\omega$ of mass $a'$ on $[0,\infty]$. This follows either from the consistent restrictions to $[0,n)$ and the remaining mass, or by taking weak limits on the compactified half-line. The mass at finite depths is precisely $r(fV)$ almost surely. Indeed $L_n\le R_n$ gives the component length inequality at each depth, since the nonnegative excess of the join over $R_n$ has zero average. By (9) the right side is $n r(fV)$. Dividing by $n$ and letting $n$ increase bounds the finite mass by $r(fV)$, by (5). Its expectation is $r(fV)$ by the tower rank formula, so equality holds. Consequently
$$
             I_p(f,V)=\mathbb E_\omega
                     \int_{[0,\infty)}z\,d\mu_L^\omega(z).           \tag{12}
$$
Indeed $n r(fV)-w_n(L_n)$ increases to the index and is the integral with $z$ replaced by $\min(z,n)$ on the finite part.

Use these measures for both images in (11), writing $L'=gQ$. By (2) the source is exactly the reduction of the required primitive product. Its image has generic rank $r(fV)r(gU)$ by the generic product rule with images. Thus the product index seen at depth $n$ is
$$
       \mathbb E_\omega\int_{[0,\infty)^2}
                   \min(z+z',n)\,d\mu_L^\omega(z)d\mu_{L'}^\omega(z').
$$
Monotone convergence and the deterministic masses of the finite parts give (3). For example two copies of multiplication by $p$ on the full row have total index two and index one seen at depth one, in agreement with the cap on their sum.

This proves an exact action by primitive factors without imposing scalar independence on arbitrary torsion diagrams. It concerns systems on disjoint supports in the reconstructed geometry. No identification of this product with a specific map on the native sixteen-letter carrier is used.
