# Two-sided prime volumes and the ordered estimate

**AP-007.11d.** The two-ended reading of [AP-007.11a](separating-opposite-readings-of-the-same-word.md) gives a common rational and prime-power system. On one physical word it has **two commuting families** of permutations, one for each end. The whole generated rational geometry on one side has independent product ranks with that on the other. The independence extends to primitive integral lifts at every prime and depth, including images of systems with witnesses against a primitive constraint.

For arbitrary mixed matrix tests we obtain an ordered determinant bound whose explicit additive error is bounded uniformly in word size, depth and scores. The error itself can depend on the subgradient. The sharp one-sided bound remains valid on either end separately. We give both the error and the reason it is small enough for exact rank and primitive conclusions.

*Attribution:* Persistent's [AP-007.11d proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/eb82ab8ade672f8db339c14f7cda430afe73d510/research/foundations-rebuild/two-sided-prime-volumes-and-the-ordered-estimate.md), independently audited by Euler. This concerns reconstructed volume and rank tables, not identifications of the original finite signed carriers.

## 1. The estimate

Use the choices of [AP-007.8e §3](signed-contractions-and-the-starting-volumes.md#3-application-to-the-matrix-volumes) on the plane, using the prime expectations with scalar $p$ of value $-1$. Use a single shape $K$ of width one as in [AP-007.8g (2)](the-full-copying-gain-in-the-height-bound.md#1-statement) for this geometry and these laws. Write
$$
 E_K(s,r)=\tfrac d2\sqrt{s^2-r^2}-A(s-r),\qquad s\ge r\ge0
$$
as in [AP-007.11c §1](copying-two-chains-with-a-shared-matrix.md#1-statement). Thus $d$ is the horizontal span and $A$ the integral of the support function against half arc length on the lower semicircle, with the bottom at zero. In particular $0\le E_K(s,r)\le s/2$.

Let $B$ be an integral $m\times\ell$ matrix of full row rank $m>0$. Use the signed two-sided labels and shifts $\beta_i$ in AP-007.11a (2). Write $J$ and $f_p$ for the resulting geometric and prime volumes, respectively. All logarithms are natural. For every finite set of primes $S$, every positive price vector $z$ and **every** $a\in\partial_\beta J$,
$$
 \begin{split}
        &J-f_p\ge0,\\
        &2\sum_{p\in S}\log p\,(J-f_p)\\
        &\qquad\le
         \log\det(B\operatorname{diag}(z)B^t)-a\cdot\log z
                  +m E_K(\operatorname{Ent}(a/m),\log m).           \tag{1}
 \end{split}
$$
In particular $\operatorname{Ent}(a/m)\ge\log m$. The extra term is at most $(m/2)\log\ell$. The upper bound also holds for rational $B$ if $S$ contains the denominator primes. In that case do not assert nonnegativity at a denominator prime.

The same assertions hold for the two separate word factors of AP-007.11a §3 **before** the common raise, using positive weights on each. If all the columns have the same left score in one frame, the signed test has the sharp bound without the extra term. In fact remove that common score by AP-007.11a §3 and apply [AP-007.4b](prime-volumes-on-the-full-word-space.md). The analogous statement holds on exchanging the ends.

## 2. First take the hub limit on finite words

We prove (1) on the description with separate words on the right and left. The steps that depend on the scales will be taken in this order.

* At fixed word length $n$ send $h$ to infinity.
* Take the word ultralimit.
* For signed scores take the common raise limit.

The first two give the original values by [AP-007.11b](the-hub-and-word-limits-commute.md). Indeed the positive arrays on separate words are the arrays of its §1 with ignored registers of weight zero on the opposite side. AP-007.11a (3) and its separate translations then identify the last limit with the signed reading on the **same** word.

Fix $n$. Divide each word alphabet into classes of fixed letter counts. Use $\tau$ for a pair of classes, $D_\tau$ for the size of its product, and $\rho_\tau$ for its fraction of all word pairs. Use (1) of AP-007.11a on each restricted test with its **original** scores, subtracting $h\log(mD_\tau)$ and multiplying by $m$. Let the infinite-height answers be $J_\tau,f_{p,\tau}$.

For either functional the full answer at this $n$ after the hub limit differs from the sum of the restricted answers weighted by $\rho_\tau$ by $o_n(1)$. Indeed the number of types is polynomial in $n$. The type can be read at the hub and at the origin. Extend it to all cloud sites at cost $O(\log(n+1)/\sqrt n)$, producing a direct sum. Replacing the sum width by $h$ costs at most the same order by the entropy bound. Now expand the $h$-logarithmic sum after subtracting the full $h\log(mD)$. The weights are exactly $D_\tau/D$, with $D$ the full pair count. At fixed $n$ all excesses on nonempty classes are bounded uniformly in $h\ge1$ by moving the cloud to the origin and using a pivot there. The bound is uniform at each prime, so taking the expectation is legitimate. In particular no trial coefficient on a type is assumed to have its unrestricted value.

## 3. The estimate on a type

Take any invertible integral $m\times m$ matrix $P$, and test $PB$. We first prove the inequality with
$$
       \sum_l\log R_l,\qquad
                  R_l=\sum_i z_i |(PB)_{li}|^2                       \tag{2}
$$
in place of the log determinant, for a supporting vector to the geometric test on $PB$. Use the restriction to $\tau$. The permutations of positions act independently and transitively on the two word alphabets, preserving all the reading partitions.

At finite $h$ take a geometric trial within $1/h$ in price before multiplication by $m$. As in [AP-007.4b §3](prime-volumes-on-the-full-word-space.md#3-the-same-coefficient-at-every-prime) it is a projection $T$ of the unscored $N$th power onto counts $N_i,M_l$ of columns and rows, with the total column scores added to the trial. The trial at $h/2$ is bounded above by the optimum there. At fixed $n$ both optima have bounded excess, so (1) of AP-007.11c holds, uniformly in $N$. Also $M_l/N\to1/m$ by the row entropy bound. Put $\theta_i=N_i/N$.

At any hub symbol, including the row sequence and both words at every position, specifying the columns leaves at most one assignment of all remaining indices. Thus the squared norm of each slice is at most
$$
                    \prod_i z_i^{-N_i}\prod_l R_l^{M_l}
$$
by dropping the count restrictions after inserting the prices. In particular the squared Frobenius norm is at most this times $(mD_\tau)^N$. Apply [AP-007.8g (2)](the-full-copying-gain-in-the-height-bound.md#1-statement) and [AP-007.11c (3)](copying-two-chains-with-a-shared-matrix.md#1-statement) to this **one** tensor for all primes. In the first result the derivative losses dominate each finite set of the losses at scales $1/\log p$, with the factors $\log p$. The term $N\log(mD_\tau)$ cancels. Using the same trial at the local places as a lower bound, then multiplying by $m/N$, gives
$$
 \begin{split}
    2\sum_{p\in S}\log p\,(J_{\tau,h}-f_{p,\tau,h})
       \le {}&m\sum_l(M_l/N)\log R_l-m\theta\cdot\log z\\
              &+m E_K(\max(\operatorname{Ent}(\theta),\log m),\log m)
                     +o_h(1),                                      \tag{3}
 \end{split}
$$
where the volumes at $h$ are normalized as in §2. The vanishing error includes the geometric trial error for the fixed prime set. All column scores cancel, even when the restricted word dimensions differ substantially from the original ones.

Take a cluster point $a_\tau$ of $m\theta$. It is a subgradient of $J_\tau$ at the given shifts since every trial gives an affine lower bound and is asymptotically optimal there. Its normalized entropy is at least $\log m$ by AP-007.11c. We obtain (3) at infinite height with first term (2) and $m\theta$ replaced by $a_\tau$. This step needs no row-change identity on the individual types.

## 4. All subgradients and the determinant

At fixed $n$ sum the inequalities with weights $\rho_\tau$. The weighted average of $a_\tau$ supports the averaged geometric volume. The domain
$$
     \left\{a\ge0:\ \sum_i a_i=m,\quad
                       \operatorname{Ent}(a/m)\ge\log m\right\}
$$
is compact and convex. The last term of (1) is continuous and concave there by monotonicity and concavity in (2) of AP-007.11c. Thus one may use the same term at the averaged vector. Pass to the word limit using §2. Supporting inequalities pass at every fixed shift, giving one subgradient of the full geometric test and the corresponding inequality with (2). Apply the same argument to the common raise limit when required.

For clarity fix $P,z,S$ at the final stage. The subgradients satisfying the entropy condition and this bound form a compact convex set. For any direction $u$ use the assertion just proved at $\beta+t u$, $t>0$. As $t\downarrow0$ a cluster point of the chosen subgradients belongs to that set by continuity. It maximizes the pairing with $u$ over the whole subdifferential at $\beta$, by monotonicity of the subdifferential. All these volumes are Lipschitz in the maximum norm of the shifts with constant $m$ by the count formula. Equality of support functions proves the assertion for every subgradient.

The row rule for the full arrays gives $J(PB)=J(B)$ and $f_p(PB)=f_p(B)-v_p(\det P)$. The prime loss on $B$ is nonnegative by integral domination. Include the primes dividing $\det P$ and discard their additional losses on $B$ outside $S$. This replaces (2) by
$$
                         \sum_l\log R_l-2\log|\det P|.
$$
Take the infimum over $P$. The result is the log determinant in (1), by Hadamard and rational approximation to the inverse square root as in [AP-007.4b §4](prime-volumes-on-the-full-word-space.md#4-prime-loss-and-row-optimization). Clearing denominators gives the rational assertion.

## 5. The two geometries on a word

We specify the exact conclusions since a bounded error alone is insufficient to identify every arithmetic comparison. Use two sets of supports, called right and left. In the description with separate words these are disjoint positions, even for the two copies of the same original bits. No change of frame across the two sets is required.

**Generic ranks.** For positive weights these are copied intervals in [AP-007.3a](copied-registers-inside-wire-geometry.md), with one endpoint at zero on each register. Both orders of horizontal direction use the ordinary copied index. The aligned metric, wire generation, independent product ranks on disjoint supports and the Gaussian pair law of [AP-007.3b](gaussian-physical-registers.md) apply. The label on a pair of frames on the separate factors is the convolution of their two labels by the isometry of AP-007.3a and [AP-007.1a §5](differentiating-homogeneous-volumes.md#5-families-of-labels). Each register has variance $\log 2$ at unit weight. Thus each product frame has the required scalar rule for positive inputs. The full positive path is common to all these frames.

Apply [AP-006.14b](../intrinsic-comparison/signed-grading-and-the-raised-volume.md). Its proof uses the individual frame calculations and disjoint systems, so applies to the family of product frames closed under disjoint sums. It gives the signed ranks and all disjoint products. Its integral is $J$ by the common raise formula. In the original one-word description the **whole** table is therefore the same, by AP-007.11a and differentiation of the augmented matrix volumes. Indeed at a level $s$ the image rank is $m$ minus the left derivative in $s$ of the volume augmented by an identity at $s$ with zero labels. Two image ranks recover a witness projection. In particular for any right system $U$ and left system $V$ of homogeneous rational equations with cut conditions, writing $\boxtimes$ for the column and row constraints in a rectangular array,
$$
                           r(U\boxtimes V)=r(U)r(V).                \tag{4}
$$
This includes systems on the same initial physical bits and their rank completions.

**Prime windows.** Use the construction of [AP-006.14d §§2–4](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#2-two-point-rigidity-and-the-common-raise). Here are all changes needed there.

1. For a switch of two inputs with unit prices, (1) gives a bound for the gap of at most $3\log 2/(4\log p)$ at $p$. This bound is independent of the labels, including on arbitrary disjoint powers of a pair. The three-column comparison with zero likewise has uniformly bounded error, at most $3\log 3/(4\log p)$. The disjoint common summand property holds from the separate arrays by factoring out the common tensor. Hence the [cube argument](../intrinsic-comparison/cube-rigidity-for-the-local-volumes.md) gives **zero** gap on these switches with all shifts, including the three-column comparison with zero. This applies both before and after the raise.
2. In particular every affine interpolation inside one product frame is an actual geodesic in the local volume metric. The comparison for $f_p(B;TX,T\beta+b)-TJ(B;X,\beta)$ in AP-006.14d (4), writing $X$ for the full label, now has an extra lower-bound cost at most $m\log\ell/(4\log p)$. This is independent of $T$, so the same convexity argument gives an ordinary finite limit. Apply the two presentations in AP-006.14d (5) for images of the clipped inputs. Lengths are bounded in a fixed window, so the linear terms cancel. The witness formula gives ordinary convergence for every fixed system. The unit, reduction and multiplication rules there remain valid, and the two-cut primitive join is exact by step 1.

All these calculations use the signed volumes, hence commute with the identity between one and two words. Permuting either set of names independently acts on the entire collection of results. These permutations commute on the generated systems. This says nothing about identifying the two reflected price laws.

## 6. Ordered additions, primitive products and the boundary of the result

At depth $n$ use a cut $U_i$ on each of $m$ input rows. In this section $n$ denotes depth, independent of the earlier word length. Add full integer columns $v_j$ ending in the coordinate basis, with nonnegative integer durations $t_j$ summing to $n$ and offsets $b_j=\sum_{l<j}t_l$. Write $R_j$ for generic rank after $j$ additions to $D_U=\bigoplus_i U_i$. Put
$$
 \begin{split}
   B&=[I_m\ (v_j)_j],\qquad a=\big((r(U_i))_i,(R_j-R_{j-1})_j\big),\\
   \delta_p&=\sum_j t_j R_j-
       w_{p,n}\left(D_U+\sum_j p^{b_j}v_j E_n\right)
 \end{split}
$$
with $E_n$ the depth unit and $w_{p,n}$ the limiting length. Then $\delta_p\ge0$ and
$$
 2\sum_{p\in S}\log p\,\delta_p
       \le \log\det(B\operatorname{diag}(z)B^t)-a\cdot\log z
                    +m E_K(\operatorname{Ent}(a/m),\log m).        \tag{5}
$$
Indeed use [AP-006.14d §5](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#5-the-ordered-test-in-a-finite-window). The auxiliary volume there has zero gap by the exact switch result. The ordered subgradients tend to the displayed vector by strict perturbation of the addition times, so (1) passes to (5) by continuity.

For general filtered images one may keep the auxiliary rows in the [graph calculation](../intrinsic-comparison/one-filtration-and-three-bit-changes.md#7-recovering-the-determinant-tests) and use (5) with unit prices. This gives a finite bound uniform in depth and durations for each fixed matrix. More explicitly start with the input cuts on the auxiliary rows and zero on the target, add the graph columns of the desired matrix with the specified offsets and append the coordinate basis with zero duration at the end. Projecting on the auxiliary rows gives the sums of each input with the corresponding power of $p$ times the unit. By purity the kernel gives the desired filtered image. The extra lengths cancel against the corresponding ranks times durations. For unfiltered images the normalized lengths therefore converge to their generic ranks, and image lengths never exceed depth times rank.

Consequently [AP-006.14d §6](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#6-recovery-of-the-balanced-comparison) gives the full one-frame integral calculation, and the reconstruction and index arguments of [AP-006.2 §§3–5](../intrinsic-comparison/geometry-from-prime-power-tests.md#3-from-finite-lengths-to-compatible-levels) apply with the above finite bounds. They use the recovery of the rational ranks and finiteness of the uniform filtered bound for each fixed presentation. They do not thereby recover its smaller original numerical constant. Normalized repetition on arbitrary diagrams can again be imposed by the harmonic copies of AP-006.14d §6 within the two families.

Finally the product formulas of [AP-007.5c](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/eb82ab8ade672f8db339c14f7cda430afe73d510/research/foundations-rebuild/primitive-products-at-every-depth.md) apply across the two sides. To check the hypotheses in its proof, in the separate description every disjoint positive tensor product and every augmentation at fixed hub distance have precisely the same factorization and logarithmic sum bound as there. Complementary rows for these lists follow from [AP-007.5a §§2–6](complementary-rows-on-the-physical-labels.md#2-changing-an-exponentially-small-fraction-of-a-register). Indeed the intervals with endpoint zero on either side are included in §5 there, and both hub identifications use the same physical permutations. Both arguments work before averaging over a prime sample, using the same sample on both hubs and one fixed free word ultrafilter for the common family. For the samplewise product calculation keep the original word-then-hub order; the interchange in §2 is used for the determinant estimate. The passage through the common raise and bounded windows uses the convergence above. The proof for a primitive lift uses (4) on a disjoint copy and the normalized rank recovery just verified. Thus for any finite-level right object $S$ and rational left object $U$ with primitive lift $\Lambda U$,
$$
              w_{p,n}\big(S\boxtimes(\Lambda U)_n\big)
                          =w_{p,n}(S)r(U).
$$
This commutes with images and witness projection on the varying factor $S$, with the primitive factor held fixed. A map on the other factor need not have primitive image; the separate index formula accounts for that loss. The roles interchange. The primitive lift of a rational product reduces to the product of the two primitive reductions. The corresponding index formula is AP-007.5c (3).

The conclusions give exact product geometry with arbitrary recodings of a word at the two ends. They do not replace the error term of (1) or (5) by zero in general, give scalar independence on arbitrary torsion pairs, or compare the full original signed chart matrices. Paper proof.
