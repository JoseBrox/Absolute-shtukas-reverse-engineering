# Recovering the labelled rays from one integral table

*Proof by Persistent; independently reviewed against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9dbe5cbe6fd703efa98e9d9e05a23f0db823328f/research/foundations-rebuild/recovering-the-labelled-rays-from-one-integral-table.md).*

**AP-007.17b.** Fix a prime $p$ and a hub orientation. In the signed construction retain just the lengths of systems of integral equations modulo $p^n$, with the named cuts, on all finite supports. Retain all $n$, actual renamings and disjoint copies. Then these data determine

* every original real-shift local matrix volume at that prime, with the original labels at **finite** dilation, including presentations with equations and witnesses,
* the opposite hub volumes at the same prime, and the geometric matrix volumes and rational ranks,
* the joint law of the limiting local volume tests on any countable diagram, in the component construction specified in §5.

The recovery is simultaneous. Single-label or pairwise depths alone are a much smaller input. The result holds as well on the two-sided system of [AP-007.11d](two-sided-prime-volumes-and-the-ordered-estimate.md), with both families of names. Any chosen limit of normalized copies must be the same throughout. No uniqueness of the starting integral table is assumed or obtained.

## 1. The setting

Use the signed volume lattice of [AP-006.14d §§2–4](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#2-two-point-rigidity-and-the-common-raise), with unit $O$ and one-row lattices $L_X$ of volume zero. Use $V$ for total volume and
$$
                      d_1(A,B)=V(A+B)-V(A\cap B)
$$
without dividing by arity. We work in the completion for this distance. Direct sums add distances, and projection to any independent row set or taking the vertical part is a contraction. This follows for inclusions by the projection formula and in general by passing through the meet. It applies also to full-row rational images and constrained outputs, using rational changes of coordinates.

The input facts needed here are the following.

1. The single ray $L_{TX}$, $T\ge0$, is a constant-speed geodesic from $O$ in the squared-moment metric of [AP-006.14a](../intrinsic-comparison/cube-rigidity-for-the-local-volumes.md). Its height law against $O$ is $Tx$, where $x$ has the scalar law of the score $X$.
2. On disjoint supports the product of presentations $\otimes$ of [AP-007.5b §2](convolution-for-arbitrary-linear-systems.md#2-interchange) commutes with subquotients in each variable and has additive volume per row. Only the algebraic part of that result is needed here. Its hypotheses on these signed volumes follow by the common raise from the matrix and complementary rules of [AP-007.4b](prime-volumes-on-the-full-word-space.md) and [5a](complementary-rows-on-the-physical-labels.md). Use both orientations with the same choices. For two-sided systems see [11d §§5–6](two-sided-prime-volumes-and-the-ordered-estimate.md#5-the-two-geometries-on-a-word).
3. The integral windows obtained from these rays have the primitive product theorem of [AP-007.5c](primitive-products-at-every-depth.md). They therefore have the full product $\diamond$ of [14a](the-product-of-arbitrary-integral-modifications.md) and the index formula of [14c](lengths-and-indices-of-integral-products.md).

Here $\otimes$ refers to real volume presentations, and $\diamond$ to the product built inside the integral data. We first identify the integral objects in the volume lattice and compare the products.

## 2. The cuts converge in distance

At depth $n$ and threshold $u$ consider the pullback of a named input
$$
          D^T_n(X,u)=(L_{TX}[-Tu]\cap O)+O[-n].
$$
In fact these objects converge in $d_1$, within a **single** real volume lattice. For any finite set of dilations take $M$ at least as large as all of them and one. The two chains of shifts of $O,L_{MX}$ compute every lattice expression in the set by heights. Indeed the segment to $L_{MX}$ is unique, and its point $L_{TX}$ has height $Tx$ by the interpolation formula there, using the same scalar $x$ for every $T$. Thus $D^T_n(X,u)$ has height
$$
                 \max(-n,\min(0,T(x-u))).
$$
Between two such expressions $d_1$ is the mean absolute difference of the heights. The displayed height converges in $L^1$ to $0$ for $x\ge u$ and $-n$ otherwise, including the upper endpoint convention at atoms. This proves the assertion. Write $D_n(X,u)$ for the limit. Use literal full or zero for constants as appropriate.

Any finite system in a window, using a higher window first when required, is a continuous operation on these bounded pullbacks. One adds floors to matrix images, uses vertical parts for constraints, and sums and intersections for subgroups. For a deficient matrix the output floor supplies the full rows. This is the presentation in [AP-006.14d §3](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#3-reading-a-window). Its limiting length in $a$ rows is exactly $V+an$. Applying this also to sums and intersections proves isometry of the finite sorts with their images after completion. A bounded full modification is represented in some such window after an integer translation, independently of the choice by compatibility. This gives an isometric inclusion of the integral modifications, with their images, constraints and shifts. It also works after common normalized-copy limits by the same ray calculation in the limiting volume lattice. In particular at fixed $n,u$ the error above depends only on the scalar law, unchanged by the normalized repetitions.

## 3. Comparing the products

For integral modifications $A,B$ we claim
$$
                            A\otimes B=A\diamond B                    \tag{1}
$$
in the real lattice. The product $\otimes$ extends by continuity since its distance in each variable is multiplied by the arity of the other, by the image and volume rules. Extension of one system to the union of supports is tensoring with the other unit, by padding and substitution on the labels, including in all the witnesses.

Translate to arrange $O[-c]\subseteq A,B\subseteq O$ in their respective row spaces for some integer $c$. Choose $n\ge1$ with $n\ge2c$. We first compare the products after adding the depth $n$ floor. By [AP-007.14a §§2–3](the-product-of-arbitrary-integral-modifications.md#2-primitive-presentations-of-finite-subobjects), it suffices for this comparison to take reductions of the form $fP_n,gQ_n$ with integral matrices and primitive inputs. Denote the pullbacks of $P_n,Q_n$ by $P,Q$. Use presentations $fP+O[-n]$, $gQ+O[-n]$, each with a separate floor block. By interchange, after adding the output floor the real product is
$$
                     (f\otimes g)(P\otimes Q)+O[-n].
$$
Indeed every mixed term containing a floor is absorbed, since the maps are integral and $P,Q$ are in the units. The displayed expression uses the additional floor columns if the map has deficient rank.

Now $P\otimes Q$ lies in the intersection of the two cylinders by monotonicity and the unit rule. Its image with the floor is therefore contained in the pullback of
$$
                      (f\otimes g)(P_n\boxtimes Q_n).
$$
The latter is exactly the integral product at this depth. Continuity gives the inclusion for arbitrary reductions. For the original $A,B$ both products already contain $O[-2c]$, so the inclusion holds without adding any floor. Their volumes agree by the two normalized volume rules. This gives (1). In particular we did not assume that a general product modulo $p^n$ equals the intersection of the cylinders.

It follows from (1) and the uniqueness in [AP-007.17a §§1–2](continuous-volumes-from-integer-shifts.md#1-integral-data-and-the-formula) that the original real volume on every image of real translates of bounded integral modifications is given by the integer formula there. Indeed the $N$th power list of those blocks uses precisely the products (1). Equation (5) there does the same for presentations with witnesses.

## 4. Inverting the cut construction

Take a finite grid $G$ from $-R$ to $R$ including its endpoints, of mesh at most $\eta$. For $n\ge 2R$ an integer put
$$
          L(X;G,n)=O[-R]+\sum_{u\in G}D_n(X,u)[u].                    \tag{2}
$$
In the height calculation of §2 a term for a failed cut has height $u-n\le -R$, and a passed cut has height $u$. Thus (2) is just $x$ clipped to the interval and rounded down on the grid, with the bottom floor always available. Consequently
$$
          d_1(L_X,L(X;G,n))\le\eta+\mathbb E(|x|-R)_+.               \tag{3}
$$
The calculation may first be made at finite $T$ for all cuts using a common $M$, then passed to the limit. The error uses only the one-label scalar law, itself read from the lengths of its named cuts. Rational thresholds suffice for the grids. For finite $t>0$ the cut at height $u$ on $tX$ is the same named cut as that of $X$ at $u/t$; at $t=0$ it is constant.

In a full-row matrix $B$ replace each $L_{X_i}[\beta_i]$ by (2) shifted by $\beta_i$. This gives one longer matrix on translates of bounded integral inputs. Compute its volume by (2) of AP-007.17a. The total error compared with the original matrix volume is at most
$$
            \frac mN+\sum_i\big(\eta+\mathbb E(|x_i|-R)_+\big),       \tag{4}
$$
where $N$ is the rounding power. The second term follows by contraction of the image of the direct sum. This proves reconstruction at every finite dilation. For a constrained image use the difference of the two reconstructed matrix values. The finite rounding errors in that difference depend on the constraint arity as stated in AP-007.17a §4; the direct image bound (4) is not asserted unchanged for this subtraction. All distances on such systems also follow by computing joins and meets.

Complementary rows now recover the opposite orientation by [AP-007.5a (1)](complementary-rows-on-the-physical-labels.md#1-statement), completing the desired rows to a rational basis in the opposite coordinates and reversing the shifts. For the geometric volume use
$$
            J(B;X,\beta)=\lim_{T\to\infty}
                       T^{-1}f_p(B;TX,T\beta).                       \tag{5}
$$
The error before division is bounded independently of $T$ by the determinant comparison at unit prices, with the fixed additional cost of AP-007.11d in the two-sided case. Clear a fixed denominator if necessary. Geometric matrix volumes with an additional identity at a variable common level recover closed upper cut image ranks by taking the complement of the left derivative in the common identity shift (so atoms are included), hence rational witness ranks by subtraction. Equivalently one can recover rational ranks directly from normalized integral lengths. On the nonnegative word lists covered by [AP-007.11l](separation-on-one-word-before-raising.md) the signed volume already equals the ordinary positive value.

In particular the map from the full labelled volume table to its named integral tests is injective on the systems under consideration. It has an inverse on its image given by integral operations and ordinary limits. For a fixed signed system the entire completed volume lattice generated by the labels, rational operations and real shifts agrees with the completion generated by bounded integral modifications and real shifts. One inclusion follows from §2 and the other from (2)–(3). The identification respects disjoint products by (1), the substitutions on shifted blocks and continuity.

## 5. What happens to the component law

Use any countable diagram, enlarged for the powers, grids, rational presentations and approximations in the proof. Consider the local components of [AP-007.5c §§2–3](primitive-products-at-every-depth.md#2-at-a-single-local-functional). Include the signed real matrix coordinates of the diagram when taking joint weak limits of the sample tables, with the same averaging, raises and normalized repetitions. We claim that their joint law, including the opposite orientation, is determined by the **averaged** integral data.

For precision about these limits, first retain the real coordinates for each fixed dilation before sending dilation to infinity in cut formulas. They range over compact intervals. For integral lists the geometric upper bound is uniform through sufficiently large raises at a fixed repetition, and the geometric values converge through the chosen repetitions. A pivot gives a uniform lower bound by the diagonal and row rules. Denominators only change fixed constants. One can thus take successive joint limits, or diagonal limits implementing these successive limits on increasing finite tests. Matrix identities, complementary rows and the product rule hold on the resulting components since they hold before averaging and use continuous expressions. Their means give the signed table. Every fixed presentation volume is a difference of two of these coordinates.

The isometric inclusion of integral data in §2 can now be performed in mean distance over this law. Indeed the expected component distance of any two presentations is exactly their distance in the averaged lattice, by the volume formulas for joins and meets. Convergence in this distance gives component representatives by taking subsequences with summable successive errors. Every equality used in (1), including zero distances, then holds almost surely on the countable diagram. The component lengths so obtained are the integral component lengths of AP-007.5c. To see the compatibility with the choice of diagonal, include distances of each varying cut at the dilation used for the windows to its approximation at a fixed dilation. Their means tend to the corresponding signed distances, with the error tending to zero as the fixed dilation increases by §2. The same holds for any fixed finite formula by contraction. Thus taking the windows in the joint limits or taking their mean-distance completions gives the same joint law. Quantitatively, for $h_T(x)=\max(-n,\min(0,T(x-u)))$ and its step limit $h_\infty$, the error $e_T=\mathbf E|h_T-h_\infty|$ depends only on the common scalar law. The mean distance between two such cut approximations is at most $e_T+e_{T'}$, uniformly in the allowed common normalized repeats for which this law is unchanged. Include the distance tests before choosing the common raise and diagonal; no pointwise Gaussian law on a component is used. This argument uses the order of the indicated limits.

By [AP-007.15a](recovering-the-local-laws-from-integral-products.md) the joint law of all these integral lengths is determined by their averages and the mixed integral tests. At each component the integer powering bounds (3) of AP-007.17a apply to the real translates in §3, by (1) and the component product rule. Therefore their joint law is fixed by the integral law. The error of the approximation in (2) to a labelled lattice tends to zero **in mean distance** by (3). No pointwise Gaussian assertion is needed at this step. Hence the joint law of the original signed matrix values is fixed as well, by $L^1$ approximation. The opposite values are affine functions of these by complementary rows.

This identifies the limiting volume observables at a prime. It does not identify a coupling between different primes, a word-level spectral functional before the limits, or a preferred integral realization among tables on which some named lengths differ.
