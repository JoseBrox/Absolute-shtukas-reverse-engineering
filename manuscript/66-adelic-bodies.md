# 66. Arithmetic comparison on filtered Witt labels

Historical baseline: 15–16 December 2026, CP-122 · Later work in §§18–19 · F0.7a / F0.7b · [Integral objects](65-witt-frobenius.md) · [CP-109](../checkpoints/CP-109-adelic-bodies.md) · [Source guide](../references.md#cp-109)

**Reader orientation.** Sections 1–3 give the common subtheory of CP-109. Sections 5–16 record the successive tests and the replacement by integral shift packets. Section 17 states the CP-122 boundary and records later case studies. [Section 18](#18-three-finite-comparisons-and-an-external-packet-tensor) brings together the tagged overlap, marked interval, and external packet results. [Section 19](#19-from-equation-scores-to-marked-checks) separates the equation-first reconstruction from the current marked tests. A result available on filtered labels is not automatically a theorem of a fully realized absolute-shtuka category. The [status ledger](STATUS.md) distinguishes proved scopes, conditional transfers and independent review.

## 1. What should the theory remember?

A placed tensor has a value that varies with the positions of its legs. A filtration assigns scores to possible inputs. Record how much the value can change when **both** vary. A slope records a response to each position and each score. Its local cost is the largest shortfall of the local value below that linear prediction. A common slope lets us add losses over different primes even when the primes see different tests.

For instance, take the three columns $(1,0)^t,(1,n)^t,(1,2n+1)^t$ of equal score. Every basis has absolute determinant at least $n$, yet their determinants together have gcd one. The local cost of spanning the plane is zero at every prime. Selecting one basis before taking local costs would introduce a divergent error here.

The proposed arithmetic object consists of the integral label and its Witt operations, its marked primitive subobjects, their degrees and local lattices, and the following compatible data on arrays built from them. For positions and rewards $z$, retain a compact convex body $K$ of slopes and, at each local realization, a nonnegative closed convex cost $c$ on it. Evaluate by
$$
          H(z)=\max_{g\in K}g\cdot z,\qquad
          P_\lambda(z)=\max_{g\in K}(g\cdot z-\lambda c(g)).
$$
The body records geometric possibilities. The costs decide how much of them survives integrally. A scalar has one slope and pays its actual valuation. Products add slopes, minimizing the sum of costs over the decompositions. Identifying sites projects the body and takes the cheapest lift. Direct sums mix slopes and add a positional contribution of mean width times entropy. A restriction valid for the whole parameter family can only discard slopes or increase their costs.

[CP109-P](../research/intrinsic-comparison/adelic-bodies.md) proves these statements and gives a precise test for the global budget. Subject to the structural and order rules there, OpenAI's A3 comparison on constants is equivalent to the following requirement for every integral polynomial tensor and every fixed slope. The sum of expected local costs is at most the optimized Archimedean norm cost for its exponent component. The supremum over local tests lies **inside** the expectation. The proof goes through a unique supporting point, tensor powers, extraction of one coefficient and approximation of the rest of the body. The unrestricted existence direction uses the released theorem. The next construction is independent of it.

## 2. A common subtheory with an explicit inverse

Let $B$ have $r$ rows of full rank and attach filtered labels of rank $b$ with primitive adapted bases $c_{ia}$. Use the actual integral map with columns $B_i\otimes c_{ia}$. On one realization its scored pivot values $d_1,\ldots,d_N$, $N=rb$, have prefix sums given by the best corresponding minors, subtracting their local orders. For the geometric list use zero penalty. The whole calculation is the two-site function
$$
                 F(w)=w\log\sum_{j=1}^N e^{d_j/w}.
$$
At zero distance take the largest pivot value. The following readings have proofs on the same labels.

| Reading | Data recovered | Proof |
| --- | --- | --- |
| Finite distance | The two-site tensor rules and a bound saving half a column entropy | [CP109-F §§2–3](../research/intrinsic-comparison/filtered-bodies.md) |
| Maximal positional slope $\log N$ | The full-base allocation and its minimum local determinant cost | [CP109-F §4](../research/intrinsic-comparison/filtered-bodies.md) |
| $r(F(w)-w\log N)$ as $w\to\infty$ | The geometric rank integral $J$ or the local scaled-lattice determinant $\Delta_p$, in units with $v_p(p)=1$ | [CP109-F §§1, 4](../research/intrinsic-comparison/filtered-bodies.md) |
| Strict priority on column groups inside that face | Sum of the successive lengths in the saturated quotients, including the prescribed initial steps | [CP109-F §5](../research/intrinsic-comparison/filtered-bodies.md) |
| Forget the choice of basis inside each ordered flag | Exactly the feasible tail allocations of Support's answer to Ulam, allowing movement of mass to lower scores | [CP109-U](../research/intrinsic-comparison/continuous-allocations.md) |
| Take any positive Witt weight, then the augmentation filtration | The locally optimized comparison, with the partition normalization, and recovery of the original finite-distance function | [CP109-W](../research/intrinsic-comparison/augmentation-face.md) |

Here the weighted and successive comparisons in the Alpöge–Anonymous–Claude programme and Ulam's ordered heights use a distinguished face of a placed value. One can reverse the last reading. On the maximal-length part of a single Witt weight the pivot multiset consists of unordered repeated sums. Successively stripping off the sums of the known largest entries recovers every original pivot. Passing from the full tower to a single determinant would lose this inverse.

**What comes from absolute shtukas?** The integral Witt operations specify the input, the filtration that removes nonlinear contamination, the normalized Frobenius transport and the repeated-weight reading. The polar equivalence uses convexity and the coefficient extension. The entropy inequalities and the solution of Ulam's two height questions also have proofs independent of Witt operations. The theory connects them by realizing the data and the operations. It has not made each ingredient a consequence of Frobenius alone.

## 3. A stronger estimate and a boundary

Let $\nu$ be *any* admissible ordered allocation on the measured labels in [CP109-U](../research/intrinsic-comparison/continuous-allocations.md). For separately totally unimodular adapted bases one transport $w$ with its group masses satisfies
$$
 \sum_p\log p\ \sup_{\phi}
 \left(\sum_i\int\phi_i\,d\nu_i-\Delta_p(\phi)\right)
 + \mathcal E
 \le \sum_{ji} w_{ji}\log(|B_{ji}|/w_{ji}).
$$
The regradings $\phi_i$ are arbitrary increasing in the weak sense and integrable, separately at each prime. The explicit $\mathcal E\ge0$ is an average of half the difference between binary entropy and the normalized log binomial coefficient. It is positive whenever a group is partially selected with positive probability in the lift used. This is stronger than testing one set of shifts with an existential choice of subgradient on this domain. The full unrestricted field hypotheses of the released programmes have not been established here.

A major obstruction concerns the **integral label itself**. [CP109-G](../research/intrinsic-comparison/four-directions.md) studies four complementary inner directions attached to three middle marks. In coordinates the fourth is the graph of $A$ relative to the axes and the diagonal. The six integral pair splittings coexist exactly when $\det(tI-A)$ is integral with unit values at zero and one. For a rational scalar fourth direction a deficiency of at least a quarter of the outer dimension survives at 2 across the pair tests even after amplification. One cannot replace the lattice independently on every face and then assume the answers glue.

Taking $A^2-A+I=0$ on a rational plane gives a working seven-mark label of dimension eight. On this fixed object the corrected degree agrees with the earlier all-lower and two-refinement prescriptions. Controlling the change of volume after complex scalar extension, including on complementary minors, leaves an injection margin greater than $0.003$ per nonempty output row. Whether the replicated harmonic diagrams have the required kinds of fourth directions is an actual question about their ranks.

## 4. Earlier construction programme at CP-109

Sections 5 and 6 update these priorities.

1. **Determine which integral labels are possible.** Extract the four inner marks on positive-mass harmonic components by rational row tests. Measure the multiplicities of scalar types, the matrices passing CP109-G1 and the residual part. A positive scalar mass obstructs exact pair splittings on that component. Either change the local model with explicit accounting for the missing index, or exhibit a replacement preserving the required rational tests. Prove agreement on mixed deletions independently of the choice of a parent.
2. **Construct the field operations on these same labels.** Preserve independent replication across interacting blocks, different amplitudes and product-alphabet relabelings. Use [CP108-R](../research/intrinsic-comparison/independent-blocks.md) as a negative control. Use the prefix contraction to complete scaled lattices, then check primitive transports, residue ranks and uniform prime tails. Agreement of ranks at one prime at a time does not control the total cost.
3. **Close the placed construction under arbitrary local maps.** Begin with the two crossing wires of [CP105-P](../research/intrinsic-comparison/hall-crossing-obstruction.md), arbitrary maps at their endpoints and auxiliary shared sites. Prove that the body and cost after restriction are independent of presentation, preserve the product rule and obey the same global budget. The body of a built expression is known. Extending it through arbitrary planar maps without importing A3 is open. Do not replace crossings by independent cut ranks.
4. **Prove the comparison survives the limits used by applications.** Control the augmentation cutoff when rank and weight grow together, then analytic window descent and the period and Frobenius tests in the [master plan](../MASTER_PLAN.md). Only after those estimates can the entropy savings be counted toward stronger arithmetic conclusions.

These are sufficient obligations for the proposed route. No claim is made that every theory of absolute shtukas must solve them in this order.

## 5. Subsequent comparison on the same labels

[CP-110](../checkpoints/CP-110-planar-and-replication.md) derives the [planar comparison and entropy bounds](../research/intrinsic-comparison/planar-selection.md) on free Witt labels using [specified network and geometric results of OpenAI](../research/intrinsic-comparison/planar-obstruction.md). No adelic existence theorem is assumed. The [replicated seven cuts](../research/intrinsic-comparison/seven-replicas.md) after sign coarsening force a nonzero index at 2. [Packet arithmetic](../research/intrinsic-comparison/packet-arithmetic.md) retains it under arbitrary deletions. The [applications](../research/intrinsic-comparison/orders-and-packets.md) give joint order bounds and improve the conditional Artin tolerance.

In the polar formulation, the size of each positional response now forces an entropy lower bound on that leg. This can rule out the squared-entry distribution of the array itself. The smallest relative entropy required to repair the distribution is deducted with factor one half from the Archimedean budget. On formal polynomial arrays the new bound allows independent coordinate tilts at infinity. The proof of existence handles arbitrary local restrictions of crossing expressions on free labels, using the external technical inputs in CP110-B. Determining the resulting value on a general crossing, identifying it with other valued optimizations and transporting it to completed fields are separate problems.

For the seven-cut arithmetic the example after sign coarsening has half its dimension in a rational scalar type. This gives a reason to remember the indices on restriction. A rule using only the isomorphism class of each separate rational pair cannot give the old split answers simultaneously. The corresponding raw incidence problem is reduced to one harmonic sequence by CP110-R.

## 6. The test that controls the degree

Consider adding an integral column to a rational span. Saturate the new span and record how much of its primitive lattice the old lattice and the column missed. If a sequence ends at full rank, add these losses. The test asks whether the initial binary entropies and a single transport through the columns can pay the sum. [CP111-D](../research/intrinsic-comparison/column-degree.md) shows that in integral rank limits this test already supplies a degree with exact projection cuts. It suffices to control the losses modulo each integer with a common bound. There is no separate requirement that the real determinant volumes of elementary steps stay bounded.

The proof of exact cuts uses many copies. Fill the kernel rows of one copy jointly with the projected rows of the preceding copy. When the kernel rows fill, their own losses have been charged together with exactly the loss in projecting the old lattice. The projected rows are then ready for the next copy. Only the two ends carry extra costs. Division by the number of copies removes them. This is what allows the [replication argument](../research/intrinsic-comparison/replicated-degree.md) to use the smallest limiting heights of nearby representatives and still preserve additivity.

[CP111-P](../research/intrinsic-comparison/priority-rays.md) reads the same losses from the placed two-site law. The original profiles on the identity columns are made steep about their thresholds. The ordinary columns receive descending priorities. An extra identity at zero supplies a bounded alternative. Modulo a prime power whose exponent is the priority spacing, the resulting scaled matrix separates into the actual successive quotients. The next difference of truncated lengths bounds the remaining error. On the harmonic chart the discrete-partition lift adds one common scalar to every input, so it leaves this test unchanged and makes the underlying profiles positive.

This identifies the outstanding estimate for the degree on that chart. It is proved for lexicographic sign thresholds at arbitrary widths. On the raw harmonic inputs it remains open. The [current programme](../MASTER_PLAN.md) puts this comparison and the missing changes of alphabet ahead of a full classification of seven-cut incidences.

## 7. A rank obstruction and a working arithmetic family

The column estimate does not control which relabelings are possible. On a grid of sixteen letters the first row and first column define independent quarter events. Both fit into the same eight-element cell of a partition with two other cells of size four. The four-letter construction originally prescribed very high correlations with this partition for both events. [CP112-X](../research/intrinsic-comparison/alphabet-obstruction.md) shows that the resulting sum exceeds the Cauchy–Schwarz bound for the convolution of the two independent readings. It also gives an obstruction using only quarter events and a possible change to the original residual vectors. A global construction has to establish the rank laws on overlapping alphabets before relying on them.

The balanced marks have a separate arithmetic construction. In [CP112-G](../research/intrinsic-comparison/gaussian-packets.md) the third middle cut is an integral graph between the two halves of the word lattice. Keep the original basis on the half where the two other arms have their variable cuts, and transport it across the graph. Every marked subspace then splits into planes carrying three primitive lines. This gives the actual prime lengths and a quadratic comparison for arbitrary scalar maps between packets. The scores are summed before taking cuts. [CP112-M](../research/intrinsic-comparison/modulus-stability.md) quantifies the cost of moving all three cuts at a fixed modulus.

In the [periodic calculation](../research/intrinsic-comparison/gaussian-periods.md), two coordinate marks select the active planes. The third, diagonal mark converts two polynomial entries into their difference. An integral quotient over the polynomial ring then gives every periodic specialization including the primes dividing the period. This is one complete arithmetic test of the common labels. The unrestricted rank extension, large-modulus estimate and full placed comparison remain separate obligations.

## 8. The effect of changing the factorization

A permutation of four bits can change which two bits make up each four-letter factor. [CP113-X](../research/intrinsic-comparison/sixteen-letters.md) handles that operation on a single integral object. A spanning tree on five vertices gives four independent bits and a basis for the sum-zero lattice. Two triangles meeting at one vertex give independent four-letter factors. Different trees describe the same lattice. This lets us measure intersections involving several factorizations before taking the limit.

What fails beyond those symmetries is particularly informative. If two pairs of partitions have the same tables of class intersections, a permutation of letters carries one pair into the other. The [product example](../research/intrinsic-comparison/quarter-corrections.md) predicts different covariances on just such a pair of tables. Their difference comes entirely from the positions of two coefficient flags. A compatible change of alphabet needs new mixed pairings even if each single-factor law has been checked.

The price estimate also has a useful separation. For [three moving chains](../research/intrinsic-comparison/moving-arms.md) the common integral coordinates make every quotient form a coordinate or a difference of two coordinates. A determinant expansion pays all prime costs without a starting entropy term. For [one arbitrary cut per arm](../research/intrinsic-comparison/three-cut-cost.md), the same estimate pays the split part. The remaining log index is a scalar multiplicity times the log order of one saturation quotient. Its truncated lengths have to fit in the **one** entropy budget, with truncation before the limit. A proof for that group would cover every repetition of the triple. It would leave the many-cut and mixed-frame problems.

## 9. Two ways to obtain the Gaussian readings

[Random coefficient subspaces](../research/intrinsic-comparison/random-flags.md) allow an actual permutation to carry the product pair of §8 onto the other one, with a simultaneous integral change of basis. A separate disjoint-quarter test fails. The change works because the rank of an unbalanced observation can vary from position to position. Its expected value still recovers entropy.

The same mixed charts admit flat and harmonic weights. Both give Gaussian pair laws. On three balanced arms, the [flat law](../research/intrinsic-comparison/flat-triples.md) has a particularly strong arithmetic property. With equal absolute weights the rows left by the two opposite cuts occupy consecutive layers of the Boolean lattice. On each ballot label the third arm is ordinary binomial interpolation. Consecutive differences have unit pivots, so the extra saturation group vanishes, at every prime and every depth.

With harmonic weights the remaining rows are a weighted interval. The [reflection argument](../research/intrinsic-comparison/reflected-cuts.md) bounds the proportion of additional relations over any prime field. A rational lower bound matching the reflected Gaussian tail would force this proportion to vanish at every fixed modulus. [Products of Pascal matrices](../research/intrinsic-comparison/pascal-boxes.md) give an independent way to estimate the rational ranks and truncated indices. The distinction between the two laws matters because the pair laws by themselves do not determine ranks of sums of three marks.

## 10. Why the rational shortcut fails

The inequality suggested in §9 goes in the wrong direction for unequal harmonic weights. [CP115-D](../research/intrinsic-comparison/strict-tail.md) pairs positions $j$ and $2j$ and filters each four-dimensional tensor by a complete flag. The three induced scalar scores have the usual one-arm variances. Their **sum** has smaller variance than one arm. Spending a small fraction of the total variance this way decreases the upper tail by more than can be lost when a residual pair crosses the boundary of the low region. Consequently every harmonic rational relation limit is strictly below the flat value there.

The arithmetic question concerns the difference between the relation counts over a residue field and over the rationals. A common upper bound still has value, as shown by the [improved prices](../research/intrinsic-comparison/gap-prices.md). For zero cost one can instead try to drive every fixed-characteristic relation count down to the elementary dimension bound. [CP115-B](../research/intrinsic-comparison/flag-balance.md) would achieve this if finite flags can make a specified weighted sum of quotient scores arbitrarily small in mean square. At equal masses a flat choice cannot do that, whatever the auxiliary flag. The finite problem remains open.

## 11. Why a second threshold matters

An arithmetic degree prices cuts. A weighted comparison must also allow a whole list of levels to compete across columns. [CP116-S](../research/intrinsic-comparison/ordered-separation.md) exhibits the distinction even for independent Gaussian scores. Each threshold sees at most one expensive interval. An ordered basis uses all those intervals and loses arbitrarily much at one prime.

On the flat packet there is a positive construction. Follow the cuts of three flags as they enter in any one order. Two singly marked lines can become a plane with three distinguished directions. When it splits again, the two resulting lines each carry two marks. They cannot be used to start another such plane. This gives a small integral model for the entire order. Each individual change preserves the index of the actual arithmetic map. [CP116-P](../research/intrinsic-comparison/ordered-paths.md) proves the resulting joint estimate with half the row entropy, even when columns reading different packets interact. [CP116-L](../research/intrinsic-comparison/ordered-limits.md) passes to all ordered allocations and gives the precise conditional transfer to harmonic weights.

A single column repeated with another shift creates a new problem. At a fixed level the diagonal flag can now contribute nested cuts $U\subset U'$. With $Y,Z$ the other two zero cuts, project onto $Y$ along $Z$. The arithmetic of $U\to E/U'$ under this projection detects an obstruction invisible to every three-cut snapshot. On the flat word lattice [CP116-D](../research/intrinsic-comparison/flat-divergence.md) finds a fixed positive proportion of lost rank whenever a prime power lies in a particular window. For a fixed prime $p$ the window occupies a fraction proportional to $1/\log p$ of logarithmic precision. The arithmetic weight $\log p$ cancels this factor. The resulting total cost is infinite even with only the first residue level.

The same three-cut comparisons can therefore coexist with failure of the ordinary degree inequality for four rows. The [next test](../checkpoints/CP-116-ordered-paths.md) asks for the cost of the same projected map on unequal harmonic weights, including its possible rational kernel. Any common construction must handle this map or explain how its own integral realization changes the arithmetic.

## 12. What unequal weights change

A prime detects how the tensor scores are distributed between successive powers of that prime. For slot weights $w_l>0$ of total squared mass one, put mass $w_l^2$ at the fractional part of $\log_p w_l$. Equal weights put all the mass at one point. Harmonic weights approach the uniform distribution because their squared masses are proportional to $1/l$. [CP117-F](../research/intrinsic-comparison/prime-phases.md) proves that in the infinitesimal limit the resulting distribution determines the rank of each fixed marked column array modulo $p$. This uses the decomposition of algebraic tilting modules. In the harmonic approximations the probability that a single factor carries macroscopic score tends to zero at each fixed prime.

For the projected fourth cut, reducing the map modulo $p$ increases its normalized kernel dimension by exactly the normalized number of generators of its $p$-primary torsion. Thus it matters how close the residue rank is to the rational rank. [CP117-P](../research/intrinsic-comparison/harmonic-projection.md) resolves one position at a time until the running diagonal score passes half the threshold in absolute value. The remaining map then has full possible rank. Counting those branches gives the ordinary price at all moduli through $\log M=24$. Many small factors could still act together, and the sum over all primes and depths is open.

There is a reason to return to the [finite variance problem](../research/intrinsic-comparison/flag-balance.md). When a color occurs at several levels, every threshold of that color moves by the same amount on a quotient of the auxiliary flag. Thus the relevant first derivatives add within each color. [CP117-R](../research/intrinsic-comparison/harmonic-rank.md) proves that the three resulting coefficients satisfy the triangle inequalities where the rank estimate is critical. The same variance hypothesis would therefore compute the ranks of arbitrary shifted arrays on one harmonic packet. [CP117-D](../research/intrinsic-comparison/scalar-descent.md) separately prices the necessary changes of the scalar lattice. The rank formula over extensions of the residue fields would then remove all remaining ordinary charges and yield a compatible degree on this system. This implication does not yet extend to arbitrary interacting independent products or to all ordered tests.

## 13. Why the variance route stops at the small primes

The finite flag condition in §12 fails at two and three. Frobenius makes all weights on a geometric progression of ratio $p$ behave like equal weights for the three-cut relation dimension in the infinitesimal limit. A single translate of this progression approximates an arbitrary list surprisingly closely. [CP118-V](../research/intrinsic-comparison/prime-balance.md) quantifies the resulting obstruction for every auxiliary flag, including over extension fields. At equal coefficients the three induced scores cannot sum to a variable of arbitrarily small variance.

There is a direct rank consequence. Take three thresholds for which the input proportions sum to one. The dimension count would allow no relations. [CP118-R](../research/intrinsic-comparison/collective-loss.md) proves a strictly positive fraction at both small primes. At three equal thresholds that fraction exceeds $0.012$ in characteristic two. Whether those relations cost anything depends on how many are already present over the rationals. A theory with a finite allowance can accommodate some positive loss.

[CP118-M](../research/intrinsic-comparison/one-modulus.md) asks for the largest common modulus to which a tensor power of a capped presentation can be approximated by a single integer matrix with exponentially small relative rank. The discounted precision is always a lower bound and its supremum is the exact torsion price. This develops [Support's finite-place test](../research/intrinsic-comparison/serious-finite-places.md) prompted by the [Serious Integers proposal](../checkpoints/CP-118-small-primes-and-crossings.md). The open comparison concerns this price on the same integral objects.

The crossing example separates three requirements. For the cluster tensor on a rectangle of sides three and four, the two diagonal wires cost $10\log 2$ in total under the [full plane rules](../research/intrinsic-comparison/serious-crossed-wires.md). With only four fixed sites, four copies admit the [Serious Integers Laurent construction](../research/intrinsic-comparison/serious-integral-jets.md) over the Gaussian rationals for crossing sizes ten and seven. Yet at those sizes [an exact four-copy map fails modulo four](../research/intrinsic-comparison/dyadic-crossing.md). A common theory must specify both its allowed movements and its integral costs. The planar price alone cannot decide the fixed-site question.

## 14. Separating a common rank loss from torsion

In an addition map of marked lattices write $r_0$ for the normalized rational relation dimension and $r_{p,h}$ for the kernel length modulo $p^h$ divided by $h$ and the packet dimension, each after taking the packet limit. Use a common subsequence for the rational value if needed. The difference $h(r_{p,h}-r_0)$ is the normalized $p$-length charged through depth $h$. A fixed positive difference **before** multiplication by $h$, persisting for arbitrarily large $h$, violates every finite allowance.

[CP119-H](../research/intrinsic-comparison/primary-phases.md) proves that each fixed-depth value exists on the harmonic words. It depends on the distribution of $\log_p w$ modulo one with masses $w^2$. The mechanism uses Frobenius twists at adjacent scales. A residue change of basis can decrease the score of a word in one factor only with a coefficient divisible by $p$. At depth $h$ such decreases in $h$ factors contribute zero. This controls the movement of cuts even when the number of factors grows. The extra argument is needed because an exact modular decomposition need not lift integrally.

For three balanced harmonic cuts, [CP119-P](../research/intrinsic-comparison/persistent-loss.md) proves $r_{2,h}>0.014$ with a common lower bound strictly above that number. Thus a successful finite-price realization on these labels must retain a positive rational relation space. In fact $r_0$ must equal every $\lim_{h\to\infty}r_{p,h}$, and the sum of the remaining layer costs must fit the budget. The same test applies to the two-row presentation of the projected fourth cut, with its own ranks.

[CP119-Q](../research/intrinsic-comparison/two-scale-rank.md) evaluates a family for which this compatibility fails. Use two weights in ratio two with equal variance shares. At the balanced point about $63.61\%$ of the binary kernel is already rational. Every fixed odd-primary reading agrees with the rational calculation. The remaining binary loss persists at all depths and has infinite price on two explicit columns. Both this family and the harmonic family have Gaussian one-color scores. Their phase distributions at two are different. Any comparison transferring between these models must address that difference on the integral labels.

## 15. What changes when the local letters can realize different couplings

The original plane model has an obstruction at every prime. For three balanced cuts, [CP120-R](../research/intrinsic-comparison/radial-loss.md) bounds $r_{p,\infty}$ below by $c/\log p$. Rounding to several phases and then conditioning a rational chain calculation on a common Gaussian radius gives the bound. At every finite triple [CP120-R2](../research/intrinsic-comparison/radial-merging.md) proves strict excess over the dimension count at infinite depth exactly when every pair sum of thresholds is positive. There is still a rational quantity to subtract. At equal masses a working ordinary comparison on the original labels must retain more than $1.85\%$ rational relations.

[CP120-S](../research/intrinsic-comparison/shift-flags.md) changes the local letters. The ambient basis has a box coordinate and a cyclic label. Each color matrix is the identity plus a sum of forward shifts with color-dependent rotations of the cyclic label. It is integral with determinant one. Ordering by any one box direction exhibits the chosen rotation on all but a small face. Different orderings therefore realize different score correlations without changing the actual flags. A polygon inequality controls how to choose those correlations at each step of the rank argument. It gives the scalar subspace rank formula over every field, including for different thresholds on repeated colors.

This has two arithmetic consequences on the same labels. In [CP120-V](../research/intrinsic-comparison/shift-prices.md) the priced determinant at a prime is computed by minimizing over a lattice in the scalar row space. At a minimum two residue rank inequalities recover the part inside that lattice and the part outside. Selecting scalar columns along a rank path then gives a common entropy bound over all primes, with independent interleavings. In [CP120-U](../research/intrinsic-comparison/shift-universality.md) every fixed scalar description requires only a finite set of primes and depths for its limiting price, even after primitive intersections and projections. Thus the rational kernel equals the infinite-depth kernel at every prime here. This leaves real arithmetic information at the finite layers, measured for example by [congruence classes of directions](../research/intrinsic-comparison/direction-price.md).

The same shifts are multiplications by units in a truncated ring. Positive integer substitutions on its generators compose and lift the corresponding Frobenius at primes. Substituting on the units or taking their ordinary powers gives the same limiting rank and arithmetic data on the specified language. The separate linear Witt quotients recover the matrix arrays at every positive weight. Together with [CP120-X](../research/intrinsic-comparison/shift-products.md) this gives an ordered two-site comparison and an exact-cut degree on interacting products with one distinguished unrestricted packet. At CP-120 it remained to compare two unrestricted packets and implement changes of alphabet mixing their letters. Section 16 records the subsequent scoped advances.

## 16. Independent products and the domain of the degree

Two shift packets can now grow independently, with no bound on one size in terms of the other. In each column choose a color on either or both factors, then a down-set in their mass coordinates. This places a cut on a sum of scores on exactly the same footing as a cut on one factor. The ranks are computed by optimizing over finite flags, with no order of limits to choose. In [CP121-H](../research/intrinsic-comparison/uniform-shifts.md) the uncertainty from repeatedly splitting a scalar space is controlled by the total squared movement of the proportions of the levels. This is bounded independently of the scalar dimension. [CP121-U](../research/intrinsic-comparison/product-universality.md) then gives the same uniformity for the local arithmetic minimum. Even a single finite rational witness near the supremum controls all large prime powers by Smith form.

Agreement at infinite depth gives no rate for summing the remaining layers. For this, [CP121-P](../research/intrinsic-comparison/permutation-flags.md) constructs integral flags for the rational test with a direct calculation of successive real lengths. They can be used one factor at a time because the actual local determinant maximum dominates the simulated one. Individual selections need not decrease in the mass order. The sum of the selections in one color does decrease, which permits summation against prefix lengths. In [CP121-T](../research/intrinsic-comparison/product-prices.md) this gives a single transport across primes. For two unrestricted packets the ordinary successive test charges at most
$$
                 -\tfrac12 u\log u-(1-u)\log(1-u)
$$
per starting row of mass $u$ and half the residual entropy. The endpoints have cost zero. Thus one degree with exact projection cuts exists on the generated system. With more factors there are quantitative bounds depending on which factors each starting row uses.

[CP121-X](../research/intrinsic-comparison/alphabet-descent.md) identifies these calculations between product descriptions even when a permutation mixes the letters. One can glue along scalar Gaussian scores. On sixteen letters this suffices for the three names in the earlier crossed test. The complete frames require further identifications over shared bit flags.

There is also a reason to specify the domain of the degree. In the complete generic lattice consider one subspace made by joining lines of different integer slopes over a sequence of positive-rank pieces. After projection each slope can force a different prime to occur in the image defect. [CP121-C](../research/intrinsic-comparison/completion-boundary.md), following Support/S's audit of Ulam.ai, shows why a single annihilator cannot be required for every such projection. On packet sequences the generic fibre instead kills objects of normalized rational rank zero. Fixed-depth arithmetic still sees them. The comparison above supplies the separate finiteness theorem on the generated rows. [CP121-A](../research/intrinsic-comparison/ulam-second-audit.md) records the precise questions addressed and their provenance.


## 17. Evaluation, degree and the CP-122 boundary

The contributors' results in [CP-122](../checkpoints/CP-122-support-triage-and-comparison-corrections.md) sharpen tests on actual presentations. We thank Charles Hoskinson for the original level-one comparison (PR 22), jet-order correction and matching/evaluation arguments (PR 23). See [attribution and source record](../README.md#research-contributions). In particular:

- [CP122-L](../research/independent/minimum-level-audit.md) bounds the sum of log operator norms over the places for rational-order-linear cyclotomic maps using a divisibility-minimal active conductor. The level-one conclusion needs the short-section hypothesis; positivity of degree alone does not give it. This constrains a different kind of change of level from CP121-X's physical alphabet action.
- [CP122-M](../research/intrinsic-comparison/evaluated-matching.md) gives leading-exponent tests of injectivity after evaluation and a detector-dependent mismatch bound. A small composite rank error does not by itself certify matching on the actual lists. On the specified two-root characteristic-zero model the improved concentration bound is $40/43$. These tests can be used to audit a proposed realization, not to assume its existence.
- The [corrected IR79a jet test](../research/independent/81a-transfer-models.md#4-a-geometric-implication-with-supplied-numerical-parameters) requires $2\omega A\ge2ms+2$ on the supplied numerical parameters. The transfer still depends on its named external hypotheses. [CP122-Q](../research/independent/quadratic-ramification-torsion.md) checks Hoskinson's single-prime lower result for Gras's Conjecture 7.2 and extends it to several prescribed primes in the same real quadratic fields. This is a separate arithmetic theorem, not a deduction from the incomplete general foundation.

**Precise next target.** On sixteen physical letters indexed by four bits, write the complete chart systems of CP121-X as $12|34$, $13|24$ and $14|23$. A joint model must identify their shared bit flags and compare the non-bit flags in mixed expressions. It must preserve the required primitive maps, ranks, local arithmetic, and chain and product identities, or prove a comparison from revised auxiliary data that recovers the intended source statements. The [merged-quarter example](../research/intrinsic-comparison/quarter-product-obstruction.md) rules out retaining the entire frozen package of older laws under the specified relabelings. The induced identifications must compose around the three-chart cycle. The construction should produce one finite-real comparison with the common arithmetic degree on the generated domain, not separate choices of degree on chart overlaps. This is stronger than CP121-X §6, which glues an isolated crossed triple over the discrete score only. [CP123-B](../research/intrinsic-comparison/common-bit-atlas.md) gives the common integral bit overlap, preserving each chart's limiting rank and fixed-depth arithmetic, but it does not settle the mixed tests or finite-real comparison. The [parity triangle and star](../research/intrinsic-comparison/sixteen-letter-parity-relabeling.md) force different three-way ranks under the original local law even when the pair ranks agree. On actual unbalanced singleton marks, a [different integral example](../research/intrinsic-comparison/sixteen-letter-three-profile-gauge.md) preserves pairwise profile readings while the three-way arithmetic charge grows. Neither test supplies the required joint model. A [revised balanced integral model](../research/astra63/B-007-G-009-balanced-spectator-restriction.md) gives the prescribed unrestricted triangle and star zero-cut ranks and the refined discrete-quotient comparisons. On this model, restricting the triangle to both spectator bit cuts produces defect $1/24$ rather than the required $1/48$, despite both individual restrictions agreeing. Its failure is on a marked rank operation, not a prime-dependent determinant. A subsequent [exterior-algebra model](../research/intrinsic-comparison/sixteen-letter-exterior-balanced-model.md) realizes all fifteen upper zero cuts and the two spectator restrictions together. The primitive tree decomposition separates the triangle and spectator factors at each prime, including the refined discrete quotient of one triangle at a time. This does not identify the whole signed score system. Nor does it give the product of complementary triangle diagrams. A [six-cycle obstruction](../research/intrinsic-comparison/sixteen-letter-complementary-triangle-obstruction.md) excludes exterior powers of partial quotients by graph cycle relations. A retained Hamiltonian cycle forces a positive mixed distributivity defect. For summands avoiding those cycles, the average joint triangle-plane rank is at most $9/28$ times the average spectator mismatch, contradicting the original values $1/36$ and $1/12$. The [balanced integral product](../research/intrinsic-comparison/sixteen-letter-balanced-product.md) now realizes the full scalar and plane tables of two complementary triangle diagrams on the same marks, together with the spectator laws and uniform independent four-bit cuts. Intrinsic filtrations refine both discrete quotient flags simultaneously on fixed rational grids. An [eleven-observation signed model](../research/intrinsic-comparison/sixteen-letter-eleven-label-signed-product.md) gives shared commuting bit projections and recovers the selected leakage for the actual carried partitions. It redesigns the old signed maps while retaining their positive product tests. [Fixed positive maps](../research/intrinsic-comparison/sixteen-letter-balanced-arithmetic.md) have uniform finite and real bounds over the grid refinements, but generated sums and intersections can have arbitrarily large index. Neither the full signed atlas nor the unbalanced and total arithmetic comparisons follows.

The [two-packet comparison](../research/intrinsic-comparison/product-prices.md) already gives a common ordered transport with row-entropy coefficient $1/2$ for one packet per column and [an improved coefficient below $0.56105$ for mixed columns](../research/intrinsic-comparison/dyadic-two-packet-price.md), and the ordinary test gives exact projection cuts. [The quadratic coefficient $1/2$ now holds for genuine mixed columns](../research/astra63/B-005-G-007-quadratic-two-packet-price.md) when at least one tensor factor has at most two active flags. Opposing that pair maximizes all compatible prefix ranks and leaves one-factor arithmetic comparisons on the other factor. For [three one-step flags](../research/astra63/B-006-G-008-three-flag-entropy-deduction.md) in one factor, a plane decomposition gives an explicit entropy deduction on the previously known quadratic domain; general flags are not covered. [CP121-U](../research/intrinsic-comparison/product-universality.md) proves agreement of the rational and all infinite-depth readings on the new expression language; it does not identify the original harmonic rational kernel or show finite primary support on arbitrary products. The next estimates concern exactly these distinctions. The completion repair in CP121-C has its own generic-rank and fixed-depth quotients; it does not imply a finite price for arbitrary completed maps.

The unrestricted construction must moreover realize actual normalized Witt and Frobenius operations and arbitrary placed restrictions on the joint labels. The CP110-B inputs and CP109-P existence dependency remain explicit. Only after transport through the analytic and arithmetic tests can one deduce new unrestricted global applications from this proposed foundation. The [operative master plan](../MASTER_PLAN.md#operative-programme-after-cp-121-and-cp-122) records these gates. The new general proofs in CP-121 and CP-122 await independent review; exact tests constitute controls, not proof certification.

**Crossing benchmark.** The [fixed-site jet construction](../research/intrinsic-comparison/si-fixed-site-rate-one/README.md) of artuskg gives supremal crossed-wire rate one on four fixed legs. The [coefficient-ring extension](../research/intrinsic-comparison/si-fixed-site-universal-jets.md) works simultaneously away from two, and the dyadic field case is direct. This does not identify a mixed local price or supply a native marked comparison.

**Mixed rows after the bit overlap.** [Nonconflicting parity rows](../research/intrinsic-comparison/disjoint-parity-sheets.md) admit the two-packet comparison even when the marks are presented in different physical frames, and [single comparable mixed chains](../research/intrinsic-comparison/mixed-bit-chains.md) retain their increment laws. In contrast, [the shear diagnostic](../research/intrinsic-comparison/mixed-price-gauge.md) preserves those chain constraints and the individual frame data while making the total mixed price diverge. Quantitative control therefore depends on the choice of joint identifications.

[CP-124](../checkpoints/CP-124-crossed-tests-and-integral-refinements.md) compares a distinct tagged atlas with the untagged overlap. The tags can repair the specified crossed pair but cannot also preserve the full comparable-chain law and physically recharted independence. The tagged arithmetic still has support-dependent price bounds in the stated domains; these do not supply a coherent joint answer on all frames.

At fixed rational grids [the generic block witness](../research/intrinsic-comparison/finite-grid-witness.md) gives finite prime support and a Smith bound for the full limiting layer sum. For the [balanced local reduction comparison](../research/intrinsic-comparison/balanced-local-reductions.md), finite total primary length is not needed for the dimension and defect identity at a fixed depth. These are complementary restricted statements, not a general torsion bound on the completed category.

[Finite limiting depth](../research/intrinsic-comparison/finite-grid-depth.md) now holds at each exceptional prime for a fixed rational product-grid presentation. The proof quantizes fixed-depth image lengths using a tame mixed-characteristic construction. No uniformity over grid refinements or conflicting crossed frames is inferred.

**Reciprocal restrictions on the balanced carrier.** For the two fixed physical heads with masks $1,2$ and shared partner $3$, the [complete original calibrated lattice](../research/intrinsic-comparison/sixteen-letter-fixed-reciprocal-comparison.md) has commuting integral retractions onto the two literal heads. Each preserves its seven carried marks and restricts to an integral isomorphism on the common partner. The three zero-tail exterior geometries alone do not admit such a comparison even after [mixing all original exterior components](../research/intrinsic-comparison/sixteen-letter-exterior-inventory-obstruction.md). The mixed rank-234 construction pairs them with eleven original degree-two graph charts. Its full partner maps have rank 103, with unimodular determinant, and the actual annihilator dual gives unit restrictions of rank 131. Twelve legitimate placements cover the exterior multiplicities exactly and leave positive graph weights compatible with the earlier graph comparisons. Together with the untouched components this proves the comparison on all eight original template types, with no change to the original marks or normalized positive weights. Base change gives the same comparison at every prime and fixed depth. The theorem does not impose a simultaneous comparison for all partner choices or establish a real comparison on the generated signed and unbalanced diagrams.

On the isolated original comb with the fourth bit absent, [three anchored isomorphisms and two commutators](../research/intrinsic-comparison/sixteen-letter-pure-comb-sharp-defect.md) force at least two missing ranks per copy in the fourth restriction, and an integral example attains the bound. The [mixed-component comparisons](../research/intrinsic-comparison/sixteen-letter-shared-head-balanced-tensor-blocks.md) are not subject to that isolated bound.

**Graph components.** On $5{,}016/5{,}040$ of the original [degree-one orbits](../research/intrinsic-comparison/sixteen-letter-degree-one-graph-natural-companions.md) and $4{,}920/5{,}040$ of the original [degree-two orbits](../research/intrinsic-comparison/sixteen-letter-degree-two-graph-natural-companions.md), one retraction $q_1$ gives $P_3,P_5,P_7\to X_1$ as integral isomorphisms in each genuine sign and commutes with the literal natural companions $q_2,q_4$. Neither their own partner isomorphisms nor maps across the excluded orbits are asserted. A [whole-carrier obstruction](../research/intrinsic-comparison/sixteen-letter-natural-companions-full-atlas-obstruction.md) then shows that the literal restrictions to a carried mark cannot be isomorphisms on the original atlas with both companions natural, even for an arbitrary integral first head. The argument does not constrain a changed companion. An [integral coupling to existing coordinate masks](../research/intrinsic-comparison/sixteen-letter-exceptional-graph-coordinate-released-companion.md) gives all three first-head units on the remaining 24 degree-one quartets in both signs by changing $q_4$ and keeping $q_2$ natural. The original weights suffice, with the remaining coordinate shear orbits intact. On the repaired packets the two other partner restrictions have unequal dimensions. A [calibrated scalar complement](../research/intrinsic-comparison/sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.md) makes $q_4:P_5\to X_4$ an integral unit on the enlarged exceptional packets (rank $20$ and true dual rank $24$), leaving $q_2:P_3\to X_2$ rectangular. No fourth-head isomorphism on the untouched graph and coordinate components is inferred. The [clean degree-one comparison](../research/intrinsic-comparison/sixteen-letter-degree-one-clean-orbit-sharp-boundary.md) separately gives all four specified restrictions on $564/840$ disjoint original physical orbits in each sign. It also gives sharp rational upper ranks on eight other decorated classes with the first head fixed, not with arbitrary redesigned heads. The [remaining second-head rank discrepancies](../research/intrinsic-comparison/sixteen-letter-degree-one-clean-orbit-fourth-head-unit.md) force coupling beyond the separately unused graph and coordinate pools. A [mixed tied-square packet with five graph pairs](../research/intrinsic-comparison/sixteen-letter-mixed-five-graph-pairs-full-two-head-comparison.md) gives full integral first-head restrictions at $P_3,P_5$ and the fourth-head restriction at $P_5$ (ranks $146$ and $150$ in the two orientations). This reuses a signed graph type from the exceptional repair as an alternative allocation. Its second-head restriction remains rectangular. The [comparison on all 24 exceptional packets](../research/intrinsic-comparison/sixteen-letter-exceptional-marked-projection-all24.md) gives a surjective projection onto the old marked target, but the joint marked comparison still has a one-dimensional deficit. A [larger comparison with arrows in both directions](../research/intrinsic-comparison/sixteen-letter-exceptional-second-head-cross-returns.md) adds three primitive second-head directions in each sign without losing these companion isomorphisms; the full marked second-head map is still not an isomorphism. The [joint conjugation on four more clean classes](../research/intrinsic-comparison/sixteen-letter-degree-one-joint-first-fourth-conjugation.md) adds 96 original cosets with all four isomorphisms, bringing the covered degree-one weight to $11/14$ per sign. The second head remains rectangular on those four classes.

**Other partner choices.** On the [three original coordinate rows](../research/intrinsic-comparison/sixteen-letter-coordinate-all-partners.md), one marked integral retraction per physical head handles all seven partners, and all four commute. The [comb, tied tensor-square and third exterior classes with fourth normal bit present](../research/intrinsic-comparison/sixteen-letter-three-heads-original-tail-present.md) admit three commuting retractions for every partner, without changing any template. No analogous simultaneous result is known on the whole original lattice. [Directed retractions](../research/intrinsic-comparison/sixteen-letter-directed-signed-retractions.md) on the original carrier let three axes have the fourth as a partner direction. A separate [rank-1,656 mixed summand](../research/intrinsic-comparison/sixteen-letter-two-complete-axes.md) has all four commuting retractions, all fourteen partner isomorphisms on two axes and one further isomorphism on a third. In a separate [rank-6,384 comparison](../research/intrinsic-comparison/sixteen-letter-calibrated-third-axis-comparison.md), changing one cut and its annihilator dual reduces all six deficient third-axis coranks from 900 to 896 at fixed ambient rank; there are still only fifteen full partner isomorphisms. A [corank obstruction](../research/intrinsic-comparison/sixteen-letter-functorial-tensor-obstruction.md) excludes obtaining the full tensor comparison merely by inducing every map from pure retractions in the stated odd-characteristic model.

**Transporting the quarter observation.** Under one original recoding that fixes the negative anchor sign, the [quarter obstruction](../research/intrinsic-comparison/sixteen-letter-reversed-quarter-obstruction.md) shows that the two native own-bit Gaussian pair laws and the disjoint spectator pair law violate a quotient-rank inequality by more than $1/624$. For the two physical recodings fixing their negative anchor signs, a separate test uses just two joint negative sign products. A shared transported quarter cut cannot also have its native Gaussian upper-cut law with the literal bit. The deficit in normalized rank exceeds $1/400$; the proof also bounds the error allowed when the two quarter cuts are only close in rank. With fine negative-band products and just the native quarter–discrete Gaussian pair, more than $1/1000$ normalized rank lies in the literal double-negative lower tail and the auxiliary upper cut. These statements exclude specified simultaneous laws, not a revised source comparison.

**An exact native four-cell comparison.** In the [revised comparison](../research/intrinsic-comparison/sixteen-letter-four-cell-native-complete.md), the original two roots and all four actual sign cells are retained. The auxiliary pair has the full native Gaussian law at the prescribed correlation, with exact finite conditional marginals before passage to the limit. In the three nonquarter cells the appropriate conditional quadrant inequalities are proved for every pair of real thresholds: the positive mixed columns stochastically dominate the full mixed first-score marginal, and the negative allocation is obtained by an ordered calibration with strict prefix capacities. In the positive quarter the [opposite ordering of the literal scores](../research/intrinsic-comparison/sixteen-letter-antitone-quarter-lifting.md) imposes the lower Fréchet joint upper count, so auxiliary quadrant order there is unnecessary. The rational finite realization gives both rooted carries and the exact one-sided image-length comparisons at every prime and depth for the stated separate upper cuts, sign-cell contexts and carried disjoint spectators. These are not two-sided identities or comparisons with fine cuts of the anchor. The [stricter four-cell criterion](../research/intrinsic-comparison/sixteen-letter-four-cell-feasibility.md), which retains conditional independence of the literal scores in every cell, imposes an additional quadrant requirement in the positive quarter and is not solved by this result. The original own-bit pair laws cannot all be kept under the [original comparison](../research/intrinsic-comparison/sixteen-letter-reversed-quarter-obstruction.md).

**Comparisons on overlapping edges.** On a designated physical triangle, the [conditional quantile construction](../research/intrinsic-comparison/sixteen-letter-common-coordinate-conditional-comparison.md) retains the actual common first coordinate and both rooted transports. In the nonquarter cells it gives maximal upper intersections for two edges of the same reference type; for a negative edge at threshold $d$ and a mixed edge at threshold $e$, it gives the literal intersection on $e\le d$. Exact fine cuts are obtained by refining fixed coarse bins using the sign-conditioned binomial distributions. The construction changes the dependence of the auxiliary second coordinate on the literal fine sum; it does not give the full two-edge joint law or arbitrary mixed thresholds.

The [full native positive-root mixed-star comparison](../research/intrinsic-comparison/sixteen-letter-full-native-positive-root-mixed-star.md) now recovers the full Gaussian score pair on a single edge and the exact joint law of the three mixed second coordinates on actual three-negative words. The [two-edge obstruction](../research/intrinsic-comparison/sixteen-letter-positive-root-identical-first-coordinate-obstruction.md) shows why two overlapping mixed edges cannot simply share the same first score. The [common nonquarter construction](../research/intrinsic-comparison/sixteen-letter-common-nonquarter-scores-all-sign-words.md) works on all sixteen sign words. It preserves the full literal vector of nonquarter second scores, opposite marked products, and the native first–second score law on $U\ge5$. The [larger native region](../research/intrinsic-comparison/sixteen-letter-native-right-and-thick-left-retention.md) retains the whole right tail from $U\ge3.42$ and more than $7.92\%$ of every far-left tail, while keeping all one-edge quadrant comparisons. The [full second-score comparison](../research/intrinsic-comparison/sixteen-letter-full-second-score-panels-with-quarter-exteriors.md) restores every adjacent second-score law by changing the actual quarter first-score rule. It keeps native quarter joint measures in both exterior ranges and the earlier one-edge inequalities; the native center and arbitrary adjacent first–second score comparisons remain open.

Every equal cutoff for two mixed edges admits a [site-symmetric comparison](../research/intrinsic-comparison/sixteen-letter-all-root-mixed-equal-cuts.md) on sufficiently fine physical stages. Separately, on every [one-negative word](../research/intrinsic-comparison/sixteen-letter-one-negative-mixed-star.md), the three mixed second coordinates have the exact literal joint law. Both keep the carried rooted reads and disjoint products. The second assertion concerns second coordinates only, not the joint law of all marked scores. On one-positive words the [common score interval](../research/intrinsic-comparison/sixteen-letter-three-negative-three-sixteenths-band.md) preserves the native first-coordinate cuts $[-3/16,0]$ and the exact joint mixed second-coordinate law, not the joint law of all marked scores.

**Obstruction before arithmetic.** [CP-127](../research/intrinsic-comparison/quarter-product-obstruction.md) gives a positive sixteen-letter countertest to preserving all the frozen local readings under arbitrary physical relabeling plus comparable-product laws. It does not use a Hilbert-space Gram for the flags; it uses only the rank convolution inequality. This forces a change in the unbalanced local entries but leaves the established coordinate-overlap comparison intact.

**One finite integral witness.** On a fixed rational grid [CP-128](../research/intrinsic-comparison/finite-grid-joint-witness.md) realizes the chosen finite list of exact rational and local readings on one finite model. The construction is simultaneous across primes and depths, but not a uniform finite-real comparison or a solution to the nonlinear chart obstruction.

[CP-129](../checkpoints/CP-129-revised-chart-and-local-rewards.md) gives a noncommuting partial repair of the merged-quarter test, but proves the limitation of independent edge residuals at the next calibration. On fixed rational grids the integral witness also gives all anchored determinant valuations for the chosen sources. This makes no claim about real covolumes for the joint witness.

[The tagged two-site Gauss comparison](../research/intrinsic-comparison/gauss-tagged-rows.md) identifies actual local pivot measures and bounds their adelic loss by weighted successive integral indices on one prescribed finite-grid object. It does not identify the general three-site or multicloud tensor comparison.

[CP-133](../checkpoints/CP-133-polynomial-gauss-and-adelic-phases.md) gives the exact formal Gauss spectra and a height bound for polynomial two-site rows on the specified scaffold. A single matched-radii specialization can preserve all finite-place valuations, but its complex norm or phase average does not follow from that integral control. The positive and negative phase tests are stated separately.

For a fixed polynomial catalogue the [small-mean phase construction](../research/intrinsic-comparison/small-mean-skolem-phases.md) combines exact finite Gauss readings with the archimedean torus mean for regularized rows. The analogous assertion for singular log norms or prescribed fixed-depth arcs does not follow and can fail. This still leaves the source's moving analytic comparisons open.

[CP-136](../research/intrinsic-comparison/euclidean-companion-atlas.md) puts exact fixed-scaffold finite Gauss values and regularized Euclidean row averages on the same integral companion matrices. It also shows that these models need not carry the two-sided inverse gauges that a varying-input comparison would require.

[CP-138](../checkpoints/CP-138-cyclotomic-opposition-and-phase-cuts.md) replaces the abstract cyclic three-color grid projection test by a finite cyclotomic lattice. Each pair gives an integral opposite splitting; on its block unions the third flag has maximal split ranks, hence unit Smith factors. The same atlas works through every prime power and a strict integral $S_3$ action permutes its color names. The projector algebra identifies exactly which invariant cuts this specific core permits. Neither that construction nor the exact lower bound for rational approximation to literal archimedean phase cuts gives the missing general mixed comparison.

[CP-139](../checkpoints/CP-139-cyclotomic-balanced-bits.md) places this balanced projection and convolution geometry over the actual sum fibers of four finite bit scores. All three matchings share literal masks and a strict site action. The primitive projection and opposite-edge tensor tests work at every prime power; one adjacent-edge pair is explicitly noncommuting. These are not the full mixed maps, and the displayed cyclotomic cores need not agree as full flags after coarsening.

[CP-140](../checkpoints/CP-140-nested-and-saturated-grids.md) proves the existence of compatible refinements for the cyclic three-color projection language, preserving all previously pinned raw arithmetic after amplification and scalar extension. Saturated prime-conductor evaluation flags give a separate quadratic-size explicit model for an individual grid. Neither assertion implies uniform sizes along a refining tower or the unrestricted mixed sixteen-letter comparison.

[CP-141](../checkpoints/CP-141-colored-cyclotomic-quotients.md) identifies actual same-color quotient arrows on the fixed-conductor saturated towers. The mixed arrows have matching primitive kernels and Smith readings in either order, but a scalar discrepancy cannot be normalized away on the three named squares while fixing all prescribed flag images in this tower.

[CP-143](../checkpoints/CP-143-graph-discriminant-and-finite-symmetry.md) adds a factor-equivariance diagnostic on four complementary half-flags. An even cycle of cross-ratio differences reads the underlying monogenic derivative as actual Smith data. Each finite symmetric stage of the indicated family has a bad prime although its normalized sum of all finite-prime losses tends to zero. The half-flags here are not the prescribed physical charts.

[CP-144](../checkpoints/CP-144-weighted-parity-and-two-row-tests.md) computes the complete prime-depth profile for a weighted sum of positive parity and literal mask flags in the binary balanced atlas. It includes a sharp extra dyadic charge beyond the coefficient valuations. Its separate finite two-row census uses total unimodularity; it does not extend the one-row formula to arbitrary mixed arrays.

[CP-145](../checkpoints/CP-145-symmetric-summed-prices.md) gives simultaneous positive Smith layers with a summed log-prime estimate, uniform corrected local determinant penalties, and regularized row means on a common symmetric polynomial supported scaffold. It keeps rank differences outside the summation over Smith layers, and does not infer a uniform full real degree for changing physical charts.

[CP-147](../checkpoints/CP-147-glazer-kummer-estimates.md) provides restricted moving relation-frame bounds and an exact embedding metric on the dyadic prime-radical orbit. A point-height budget alone does not force transversal simultaneous Hodge frames. The arithmetic comparison controls every odd-prime integer depth on the explicit order, without asserting a maximal-order comparison at two.

[CP-148](../checkpoints/CP-148-refining-cube-symmetry.md) extends the symmetric supported scaffold to a compatible system of rational cuts and actual coordinate bit toggles. Invariant third half-flags have a sharp finite tradeoff between the two literal parity projections, with primitive image at every prime in the sharp examples. This is not arbitrary physical alphabet descent.

[CP-149](../checkpoints/CP-149-parity-torsion-realization.md) realizes arbitrary prescribed finite groups in actual mixed parity cokernels on four sites with growing row count and totally unimodular coefficients. The exact four-edge construction distinguishes its full torsion from a prescribed summand; the small-row computation separately identifies the onset of odd torsion in that finite class.

[CP-152](../checkpoints/CP-152-nonlocal-crossed-repair.md) obtains a true nonlocal adjustment on the literal bit coordinates. One chart is integrally conjugated without changing its own readouts; the two indicated crossed comparisons acquire identical limiting two-score laws and identical Smith prices within that fixed scalar-test language. No triple or full physical compatibility follows.

[CP-153](../checkpoints/CP-153-fixed-sheets-and-escaping-prices.md) controls all fixed-test layers for Gaussian refinement of a fixed parity sheet, uniformly over thresholds. The contrasting moving-core examples use bounded graph operators and agree on exact rational comparisons and eventual local precision, while positive summed loss escapes in prime or depth. This gives a precise reason to retain the separate tail gate.

[CP-154](../checkpoints/CP-154-simultaneous-crossed-constraints.md) tests reuse of hidden phases across the whole indexed crossing orbit. The normal scrambling class has a sharp restricted feasibility limit; a larger asymmetric phase matches all indexed covariances on one family. This second statement is only a covariance calibration, not joint cut or Smith equality.

[CP-157](../checkpoints/CP-157-shared-graph-defect-sector.md) constructs two simultaneous split defects with the earlier singleton covariance table left intact. The defects have an exact sharp feasible disk when the marked flags split together in the stated way. The later-edge completion is obstructed if it omits the earlier private factors in this particular allocation; the unrestricted completion remains open.

[CP-159](../checkpoints/CP-159-row-uniform-prices-and-triangle-escape.md) bounds normalized total raw TU torsion on the fixed parity sheet while explicit triangle sequences still produce positive pure prime and depth tails. In one prime-escape family the rate approaches a specified Mahler-measure lower bound, not an optimal total price.

[CP-160](../checkpoints/CP-160-finite-crossed-two-level-table.md) matches a complete two-level crossed intersection table on an explicit finite literal-bit model. Both complementary cases use the same commuting phases. Its arithmetic equality holds at every prime and depth at those levels; the Gaussian refinement question remains open.

[CP-162](../checkpoints/CP-162-parity-height-and-primitive-prices.md) extends the fixed parity sheet's total price to nonunimodular integer scalar arrays with a sharp maximal-minor term. Declared primitive kernel/output charges use bordered raw control stacks and their actual integral torsion, not saturation after reduction.

[CP-164](../checkpoints/CP-164-joint-kummer-orbits.md) gives an arithmetic source benchmark where the exact local evaluation lattices alone do not characterize a common Galois frame. The finite composite orbit imposes quadratic-character compatibility, with an exact quotient-visible index after monomial maps.

[CP-165](../checkpoints/CP-165-crossed-threshold-refinement-and-obstructions.md) gives exact compatible threshold refinements of the engineered coarse crossed pair, and certifies incompatible interior cuts even under independent contrast-local invertible gauges. This delineates the scope of the earlier finite table.

[CP-166](../checkpoints/CP-166-triangle-price-bounds-and-pure-depth.md) bounds normalized graphical triangle tails by \(\log3/24\) and the total by \(\log3/12\), and gives improved fixed-prime depth blocks. The allowed columns and normalization are essential.

[CP-168](../checkpoints/CP-168-stable-kummer-coupling-and-higher-characters.md) gives stable visible constraints for the restricted inverse-limit Kummer family. A nonrational constant yields a mixed cubic obstruction, so the quadratic code cannot be imposed on general bases and radicands.

[CP-169](../checkpoints/CP-169-kummer-character-base-and-divisors.md) tests relative coupling over cyclotomic constant fields using the full character group, and extends the comparison to a genuine geometric function field by saturated divisor orders.

[CP-170](../checkpoints/CP-170-earlier-private-star-quartets.md) fits the singleton quartets and designated other-edge paths on one three-edge star using an earlier-private overlap. Later own-edge split signs remain open and impose a genuine additional variance demand.

[CP-171](../checkpoints/CP-171-pinned-six-edge-depth-transfer.md) gives exact large-depth arithmetic on an actual six-edge residual sheet with specific coordinate pins, and determines which added edge supports lose charge. The residual pins are not asserted to be calibrated Gaussian marks.

[CP-173](../checkpoints/CP-173-parity-only-six-edge-alias-transfer.md) carries the unpinned triangle torsion profile to six active parity edges by exact alias attachments. No auxiliary coordinate pins are used.

[CP-174](../checkpoints/CP-174-crossed-private-repair-and-triangular-boundary.md) repairs a missing interior crossed test by changing private scalar geometry inside physical cells. Its triangular-radical obstruction rules out a different, larger class of cross-cell changes as the cause of the improvement.

[CP-175](../checkpoints/CP-175-star-late-split-obstruction-and-optimal-partial-fit.md) shows that the singleton-star model itself must change to complete its own-edge signs. A rank-convolution test rules out four signs, and an integral old-private reader attains three on each late edge.

[CP-176](../checkpoints/CP-176-picard-obstructions-and-shared-optimal-kummer-rows.md) separates divisor, Picard and constant obstructions and constructs common minimum-size evaluations attaining each primewise Smith optimum on specified elliptic products. This is a positive common-frame test despite pointwise gluing failures.

[CP-177](../checkpoints/CP-177-graphical-k4-upper-and-dyadic-delay.md) bounds the graphical vacancy sector by a four-color determinant argument and obtains a one-layer dyadic transfer guarantee for specific opposite-word pins.

[CP-179](../checkpoints/CP-179-canonical-dyadic-delay-sharpness.md) shows that the one-layer guarantee for the canonical pinned vacancy map is sharp for its image. The target itself retains full depth in the example.

[CP-180](../checkpoints/CP-180-elliptic-evaluation-conditioning-and-height.md) gives a uniform finite-adelic inverse denominator on the common elliptic rows. Finite-prime integer replacements preserve the local lattices; a diagonal ordinary-integer realization over all primes is impossible.

[CP-181](../checkpoints/CP-181-star-local-signs-with-rank-three-flags.md) changes the fixed singleton star and obtains all four local signs for each selected late split via private rank-three flags. The outgoing mixed zero demands a noncommuting correction and does not follow.

[CP-182](../checkpoints/CP-182-six-edge-simultaneous-primitive-price.md) distinguishes identical raw bordered Smith data from actual primitive output on one six-edge core. The additional information is the declared constraint and its interaction with a literal residual-word control.

[CP-183](../checkpoints/CP-183-star-outgoing-rank-obstruction.md) strengthens CP-181: arbitrary changes to the outgoing split cannot repair the fixed singleton model. With independent late-private directions the entire stated common-borrowing reweighting family is obstructed.

[CP-184](../checkpoints/CP-184-crossed-finite-repair-and-gaussian-local-control.md) goes beyond coarse score bands with true-mesh signed local control of finitely many crossed ranks, alongside a separate exact two-cut coarse repair. Neither establishes global law equality.

[CP-186](../checkpoints/CP-186-faithful-algebraic-elliptic-samples.md) realizes the exact generic elliptic phase orbit on faithful low-degree samples. Cover degree and local analytic rank still have to be checked independently.

[CP-187](../checkpoints/CP-187-primitive-price-information-obstructions.md) gives explicit same-profile counterexamples even when both raw Smith lists are kept, with a saturation-projection exact sequence explaining the missing information.

[CP-188](../checkpoints/CP-188-geometric-common-rows-and-base-field-obstruction.md) extends minimum common evaluation rows to rational function lists on the indicated varieties over Q. Quadratic base codes need not retain the same minimum, already for pure cyclotomic observations.

[CP-189](../checkpoints/CP-189-active-visible-crossed-covariance.md) escapes the contrast-blind covariance obstruction with actual commuting integral phases. It explicitly separates this repair from equality of crossed joint laws.

[CP-190](../checkpoints/CP-190-star-graph-reader-correction.md) corrects the graph-reader step of CP-170, CP-175 and CP-181. Their positive combined-star constructions are unproved; the rank bounds are useful with separately verified pairing data.

[CP-191](../checkpoints/CP-191-relative-primitive-filtration.md) identifies a single marked relative filtration sufficient to recover all primitive layers, and bounds the refinement precision and relative tails.

[CP-192](../checkpoints/CP-192-fixed-scalar-graph-reader-repair.md) supplies a corrected fixed-reader construction with independent scalar axes, recovering the scoped singleton and local-sign star results with changed parameters, but not the outgoing mixed charts.

[CP-194](../checkpoints/CP-194-native-refinement-and-relative-primitive-price.md) carries the marked relative and primitive price through strict native pullback and bounds inserted-grade changes. The moving-prime example rules out dropping the prime-support control.

[CP-195](../checkpoints/CP-195-exact-transport-and-projective-compression.md) separates local Smith certificates from exact named phase transport. A projective observer has cheaper individual packets, but the common connected cover and separate period rank cannot be dropped.

[CP-196](../checkpoints/CP-196-crossed-extreme-tail-match-and-finite-mismatch.md) matches the corrected extreme tails on both readings and exhibits an explicit ordinary finite cut that still differs.

[CP-197](../checkpoints/CP-197-nested-native-prime-escape.md) derives the exact moving-prime age correction and shows on one nested genuine native tower that inherited-grade equality is not enough for prime tightness.

[CP-198](../checkpoints/CP-198-repaired-borrower-families.md) redoes the whole-family scalar exclusion after the graph-reader repair, and constructs a different-weight local fit that passes the necessary outgoing inequality without claiming an outgoing zero.

[CP-200](../checkpoints/CP-200-multiquadratic-shared-smith-optimum.md) shows that a translation axis gives enough local basis flexibility to restore simultaneous minimum-cardinality Smith evaluations in the rational-constant multiquadratic comparison.

[CP-201](../checkpoints/CP-201-factored-elliptic-transport-packets.md) separates factoring the actual phase packets from changing the observation lattice. A common arithmetic source can serve separate target packets, but any measurement transfer between them still requires proof.

[CP-202](../checkpoints/CP-202-true-gaussian-twenty-joint-crossed-cuts.md) makes the true Gaussian finite-rank repair simultaneous on twenty explicit cuts, while keeping covariance and extremes. Its held-out rank obstruction is for the stated gauge family, not a general no-go.

[CP-203](../checkpoints/CP-203-native-dual-refinement-rigidity.md) rules out native prime escape when the true dual evaluation is perfect on a common inherited ambient. Its diagonal defect gives explicit control of all relative-price changes.

[CP-205](../checkpoints/CP-205-native-six-edge-symmetry-and-tightness.md) distinguishes a common relative line twist with genuinely all-edge escape from an unshifted symmetric four-site tensor with sharp grade persistence.

[CP-206](../checkpoints/CP-206-dense-finite-gaussian-cut-steering.md) permits an arbitrary finite translated cluster alongside the previous exact cuts. The sharp spectator-controlled loss of steering radius separates the finite theorem from a full-law limit.

[CP-207](../checkpoints/CP-207-power-free-boxes-and-height-boundary.md) compares exact local Smith root counts with labelled finite box density for the product and a nonlinear determinant. The box placement and coefficient scale cannot be discarded.

[CP-208](../checkpoints/CP-208-native-pair-frame-inheritance.md) isolates the role of the inherited crossed tensor identifications in prime-depth tightness, with an explicit wrapped counterexample when just the objects inherit.

[CP-209](../checkpoints/CP-209-higher-cyclotomic-character-capacities.md) strengthens common evaluation capacity beyond odd binary characters and identifies the limit of combining minimal pure cyclotomic bases.

[CP-211](../checkpoints/CP-211-countable-translated-gaussian-cut-balancing.md) passes from finite translated-cluster steering to one countable family compatible with all the previous tested cuts. It leaves a finite held-out discrepancy and does not identify distinct physical contrast tags.

[CP-212](../checkpoints/CP-212-native-antipodal-two-edge-obstruction.md) is a structural obstruction to the full two-bias carried-bit calibration in the specified native scalar-core rules. It does not negate the selected local paths or claim a no-go for changed observations.

[CP-213](../checkpoints/CP-213-bounded-strip-obstruction.md) gives a quantitative finite grid obstructing fixed bounded-rectangle exhaustion for the guarded sum-blind class. This is compatible with countably many exact clusters escaping in translated strips.

[CP-214](../checkpoints/CP-214-quadratic-order-ideal-heat.md) distinguishes normalized heat on a fixed marked determinant from the ideal-squarefree predicate after base change. Exact equal-height heat counterexamples require preservation of the prime-ideal labels.

[CP-215](../checkpoints/CP-215-nonsymmetric-native-escape-and-self-tensor.md) separates exact inherited pair factorizations from exact inherited self-tensors. The latter restore prime tightness under the stated bound without transitive site symmetry.

[CP-217](../checkpoints/CP-217-noncommuting-bit-extraction.md) leaves scalar bit extraction by a genuine finite rank packet, but its independent two-edge enlargement does not satisfy the split subtotal.

[CP-218](../checkpoints/CP-218-two-sided-visible-quantile-lanes.md) repairs the previous negative witness while retaining the positive calibrations. Its new central witness keeps the compact obstruction for the stated broader class.

[CP-219](../checkpoints/CP-219-three-by-three-marked-smith-strata.md) gives exact marked determinant strata with canonical residue forms and exhibits mixed information invisible to either full Smith or disconnected pair data.

[CP-220](../checkpoints/CP-220-native-opposite-single-edge-obstruction.md) derives the carried flag rather than assuming third-flag additivity, reduces the obstruction to one edge plus a witness, and proves an angular lower bound for the resulting bit-covariance loss.

[CP-221](../checkpoints/CP-221-beal-algebraic-receiver-capture.md) realizes any finite list of attained value and conormal pivots at a fixed prime in one actual finite algebraic order. This extends arithmetic capture, not the monic graded structure or uniform height control.

[CP-222](../checkpoints/CP-222-native-anchors-and-determinant-cup.md) identifies a finite tightness certificate in the existing balanced projections; a separate rank-sixteen example keeps the determinant cup and integral relation composition but still has prime escape.

[CP-223](../checkpoints/CP-223-nonadditive-carry-and-minimum-variance.md) gives a primitive integral adjacent carry with strictly nonadditive covariance and a separate one-bias quartet. At the sharp structural variance, shared graph branches still cannot meet the adjacent opposite-bias tables if each edge reduces the spectator.

[CP-224](../checkpoints/CP-224-witt-ramified-triangle-phase.md) determines the precise triangle phase choice on actual symmetric marked charts; numerical pair jets and the phase bit recover the determinant depth, whereas separate pair isometry classes do not.

[CP-225](../checkpoints/CP-225-central-and-held-out-gaussian-calibration.md) extends the named true-Gaussian limit to central cuts, a finite bridge and the former held-out tail cut without losing covariance or the prescribed countable tail vector. A new held-out guard only restricts the displayed family.

[CP-226](../checkpoints/CP-226-native-operation-support-checklist.md) gives a finite rational feasibility test based on actual marked operations, including maps with positive old exponent. Exact graded Witt ring laws impose stronger conditions than the normalized primitive label maps.

[CP-227](../checkpoints/CP-227-beal-cross-prime-algebraic-patching.md) patches actual local Beal cores into one finite free characteristic-zero order. Exact marked pivots require the propagated kernel equations; matching every congruence alone does not ensure a common algebraic zero.

[CP-228](../checkpoints/CP-228-exterior-deconvolution-tail-obstruction.md) cancels the independent Gaussian exterior and finds incompatible conditional tail exponents. The scoped obstruction survives closing the visible gaps and a uniform family of weak limits.

[CP-229](../checkpoints/CP-229-primitive-flags-exterior-restrictions.md) gives exact exterior readouts for the signed physical graph fragment at every prime, including literal coordinate projections. It separates these compatible ideals from the new kernel vectors that a nonflat receiver deletion can create.

[CP-230](../checkpoints/CP-230-four-slot-all-prime-cycle-phase.md) upgrades the marked comparison to four slots with fixed common coefficients: at most one square phase per prime and depth remains, and cycle consistency exactly governs whether those marks glue.

[CP-231](../checkpoints/CP-231-directed-native-projections.md) computes the exact native commutators of all six directed balanced projectors, solves the corresponding refinement inequalities and gives a marked prime-escape example despite unit commutator factors.

[CP-232](../checkpoints/CP-232-beal-graph-kernel-deletion.md) computes actual kernel transport for all six finite Beal graph marks and shows exactly how one additional conormal map can obstruct it, even when the specialized exterior ideals agree.

[CP-233](../checkpoints/CP-233-shared-triad-two-edge-calibration.md) keeps the forced split centers but changes the actual singleton grading, realizing the named shared-orientation two-edge covariance table. This does not settle other split orientations, mixed maps or uniform prime costs.

[CP-234](../checkpoints/CP-234-actual-witt-operator-boundaries.md) distinguishes exact finite Witt lifts from exact inherited native pure powers, and computes the named cyclotomic Adams endpoint on the actual native generators.

[CP-235](../checkpoints/CP-235-gated-and-reflected-tail-rigidity.md) tests genuinely different far modes. A gate preserves the known extreme residual laws but changes the original saddle; a different exponent argument excludes the broader sign-matched and one-sided reflected class.

[CP-236](../checkpoints/CP-236-weighted-beal-row-kernel.md) computes the exact restriction defect for a measured non-scalar Beal row, not just for a graph map after adding a test operator. A marked wedge across the shared conductor determines descent when the local kernels are primitive lines.

[CP-237](../checkpoints/CP-237-terminal-fan-and-pentagon-phases.md) extends the phase analysis to two-terminal fans and genuine five-slot integral examples. Here a full determinant may constrain several signs nonlinearly, even when every proper numerical reading agrees.

[CP-238](../checkpoints/CP-238-three-edge-star-and-compound-test.md) realizes one common 37-mark covariance table on three incident edges. No independent fill repairs the older even-carrier design; a new carrier does. Carrying a free bit on the singleton, rather than the split, gives an explicit failed comparison beyond the named table.

[CP-239](../checkpoints/CP-239-relative-native-frobenius-square.md) constructs genuine relative Adams–Verschiebung maps on the typed root charts and computes the exact defect when the independent restriction comparison is required to commute.

[CP-240](../checkpoints/CP-240-prime-witness-and-root-norm-jets.md) gives sharp prime-witness complexity for exact determinant lengths and a separate native comparison: numerical root norm jets determine the restricted determinants of a supplied form at a sharp precision.

[CP-241](../checkpoints/CP-241-beal-weighted-profile-restrictions.md) gives one coherent family of weighted receiver restriction arrows and computes which intermediate kernel-defect classes disappear on reaching the final profile.

[CP-242](../checkpoints/CP-242-literal-bit-star-and-independent-carries.md) repairs the carried-singleton failure of CP-238 on a new shared carrier. It verifies all listed independent coordinate-bit carries while preserving the original two-level physical bit scores, not merely their covariances.

[CP-243](../checkpoints/CP-243-cartesian-root-square-normalization.md) gives exact marked restriction over the Cartesian coefficient product and computes the index and rank lost when it is replaced by one normalized root.

[CP-244](../checkpoints/CP-244-beal-kernel-conductor-depth.md) identifies the needed precision for actual weighted kernel diagrams and computes the exact lower-receiver image for consecutive tails in the verified fixed-prime family.

[CP-245](../checkpoints/CP-245-sparse-beal-conormal-limits.md) extends the explicit consecutive lower conormal image to sparse receiver tails. Periodic tails have finite algebraic shifts; an aperiodic tail instead gives a finite test for each input.

[CP-246](../checkpoints/CP-246-shared-rank-and-leading-tail-limits.md) separates genuinely rank-blind reflection obstructions from a shared-rank-dependent mode that matches both leading deconvolved tails. Leading tails alone no longer settle the ordinary joint-law comparison.

[CP-247](../checkpoints/CP-247-cartesian-mark-and-multi-root-boundaries.md) keeps the actual reindexed Frobenius controls on the Cartesian ladder and shows why that does not retain every primitive parity mark. The tracked branch calculations also identify genuine higher-depth costs from several root directions.

[CP-248](../checkpoints/CP-248-star-parity-and-orientation-boundaries.md) adds three genuine graph parity flags to the literal star, and isolates concrete failures beyond the named table in compound parity carries and the other centered split orientation.

[CP-249](../checkpoints/CP-249-native-root-marks-and-saturation.md) determines when the marked root pairings recover line-diagonal relative lengths and gives an actual coherent counterexample when line maps do not span the primitive plane integrally.

[CP-250](../checkpoints/CP-250-sparse-continuity-and-triadic-beal.md) separates finitely many marked conductor tests from simultaneous recovery of the whole module, and gives a new actual weighted triadic family with a sharp bounded-depth anchor.

[CP-251](../checkpoints/CP-251-subleading-mean-diagnostic.md) distinguishes the actual leading-tail-balanced phase by a subleading conditional mean discrepancy, with an exact logarithmic rate.

[CP-252](../checkpoints/CP-252-coherent-cartesian-parity-presentation.md) describes the actual Cartesian parity mark with two coherent generators and computes the torsion in its ordinary and derived self-tensor, even when the degree-zero comparison cannot detect it.

[CP-253](../checkpoints/CP-253-glazer-marked-orbit-selector.md) rederives a quantitative finite Glazer orbit-row lemma and selects the actual rows by bounded computation in a marked common radical algebra. The analytic witness and induction-strength question remain separate.

[CP-254](../checkpoints/CP-254-fixed-star-parity-gap.md) strengthens the compound parity boundary to arbitrary flags satisfying the named standalone tests on the fixed literal star. A finite integral certificate measures the remaining gap.

[CP-255](../checkpoints/CP-255-one-source-dyadic-triadic-anchor.md) realizes both finite weighted source kernel diagrams from one arithmetic fibre by a common connected order and explicit integral local gauges. It preserves their defects without identifying the pure local brackets.

[CP-256](../checkpoints/CP-256-nonuniform-parity-star.md) keeps the original physical bit cuts and changes the residual law to add a quartet of singleton parity carries. It shows separately which split/split comparison this repairs and which mixed tests still fail.

[CP-257](../checkpoints/CP-257-glazer-projected-jet-and-compression.md) computes the least arithmetic precision for supplied projected Glazer jets and a sharp width bound in the actual Laurent anticommutator template, without claiming the missing simultaneous packet comparison.

[CP-258](../checkpoints/CP-258-three-prime-beal-pivot-witnesses.md) shows that the connected mixed model preserves completed pivot minima but can fail to supply a global upper minimizing column. Two rational coefficient pieces suffice, sharply, for the explicit three-prime fibre.

[CP-259](../checkpoints/CP-259-competing-gaussian-activations.md) computes the leading Gaussian rare response of competing common-rank activations. It exhibits exact leading cancellation but distinguishes the displayed phase by a faster conditional mean test.

[CP-260](../checkpoints/CP-260-branch-control-and-normalization-tail.md) separates scalar normalization prices from the actual projected primitive kernel defect. On exactly inherited scalar branches the normalized cost persists by at least one half, sharply.

[CP-261](../checkpoints/CP-261-two-orientations-on-literal-edges.md) realizes both split orientations on two actual adjacent edges and, separately, on a disjoint matching. The root-grade test determines a different arithmetic requirement on the very shears used by those covariance comparisons.

[CP-262](../checkpoints/CP-262-both-orientations-literal-star.md) realizes the named 111-mark table with both split orientations on all three incident edges. The corresponding unshifted native packets test all four site slopes, but that does not construct general inherited price control.

[CP-263](../checkpoints/CP-263-many-prime-beal-pivot-factors.md) gives actual common source families at any prescribed finite extra prime set and determines exact component and ramification requirements when the actual dyadic three-slot sequence replaces a pair.

[CP-264](../checkpoints/CP-264-glazer-packet-compound-fragment.md) proves a restricted arithmetic packet comparison with exact joint and graded loss. The actual dyadic Beal link supplies a precise comparison after retaining its weighted kernel marks; its raw receiver projections do not.

[CP-265](../checkpoints/CP-265-beal-upper-lifts-and-graph-pivots.md) keeps the actual source weighted row while comparing literal marked lifts. Physical dual restrictions give an exact mixed pivot with a one-valuation connectedness loss.

[CP-266](../checkpoints/CP-266-both-orientations-and-standalone-parity.md) relocates actual primitive packets to add all three standalone outer parity marks to the both-orientation adjacent and star charts. It does not imply parity-carry closure.

[CP-267](../checkpoints/CP-267-one-literal-chart-for-all-six-edges.md) realizes the named two-flag rank and covariance comparisons on all six physical edges in a single primitive integral chart. It keeps both split orientations and listed independent carries; the wider marked alphabet and prime-depth transport problems remain.

[CP-268](../checkpoints/CP-268-named-parity-branch-budget.md) computes the true branch loss of a named integral parity mark and separates its equal-grade persistence from strict unequal-grade examples at moving primes.

[CP-269](../checkpoints/CP-269-alpoge-powerful-parts-packet-grades.md) recovers the finite prime-depth overlap step in the released powerful-parts argument and isolates the global radical input that this arithmetic comparison does not yet supply.

[CP-270](../checkpoints/CP-270-mixed-beal-matching-law.md) computes the relative physical matching law on the actual dyadic mixed Beal test. A simultaneous relabeling preserves it, while a relative one can change the number of pieces needed for true marked witnesses.

[CP-271](../checkpoints/CP-271-actual-shear-branch-kernels.md) shows that the native zero-slope check on a selected branch cannot certify transport of the actual original shear flags. Single-flag and mixed kernels have exact finite defect measures.

[CP-272](../checkpoints/CP-272-fixed-six-edge-parity-boundary.md) verifies that the named all-six covariance chart is correct and proves that its exact fixed ledger cannot simply acquire any standalone parity. The capacity argument applies to the wider stipulated upward-shear family, not to all redesigned carriers.

[CP-273](../checkpoints/CP-273-all-six-graph-readout-enlargement.md) preserves the external mixed graph reads of the literal all-six chart by an explicit marked enlargement. It has different minimum sizes for actual column transport and actual covector pullback.

[CP-274](../checkpoints/CP-274-all-six-coordinate-restriction.md) realizes the exact supported coordinate restrictions and actual site permutations on one indexed all-six chart. The restriction maps preserve the displayed marked cuts, not just numerical equalities.

[CP-275](../checkpoints/CP-275-bilateral-moments-and-moving-rank.md) distinguishes arbitrary finite moment agreement from a fixed-law match, and a moving integer rank cutoff from genuine escape in score coordinates.

[CP-276](../checkpoints/CP-276-all-six-disjoint-parity-products.md) relocates actual packets to keep all six edge comparisons while adding two disjoint parities and their listed product marks. This gives a concrete finite enlargement beyond the original 207 observations, without compound parity closure.

[CP-277](../checkpoints/CP-277-priced-native-repairs.md) repairs the actual all-six cyclotomic statuses by two different priced operations. The old marks require explicit saturation; a branchwise unit alone is not the true native repair.

[CP-278](../checkpoints/CP-278-robust-and-asymmetric-parity-boundaries.md) gives a quantitative finite-rank repair for near-pinned parity and excludes overlapping supports in the named asymmetric upward-carrier family.

[CP-279](../checkpoints/CP-279-triangular-literal-contraction.md) gives exact all-prime restrictions distinguishing the internal triangular packet and external selector, and a sharp noncommuting boundary for fixed-depth versus summed arithmetic loss.

[CP-280](../checkpoints/CP-280-coordinate-native-repairs-and-ports.md) makes the repaired native chart and compensated external graph reads commute with supported coordinate restrictions. The proof retains the inherited discarded coefficient line and distinguishes rank overhead from a torsion charge.

[CP-281](../checkpoints/CP-281-overlapping-standalone-parity-triangle.md) realizes a triangle of overlapping standalone parities by reversing actual packets. It separately establishes a finite bound on the wider signed-direction carrier, not a general parity impossibility.

[CP-282](../checkpoints/CP-282-alpoge-envelope-and-restriction.md) improves the elementary multiplier in the pinned powerful-parts argument conditional on the same external radical lower bound, and gives exact marked deletion maps separately from parity merging.

[CP-283](../checkpoints/CP-283-primitive-folded-alphabet-rechart.md) gives a genuine non-coordinate folded rechart for a supported part of the disjoint parity atlas. Its primitive spectator maps compose, but their fibers are not identical and the old singleton diagram is not equivariant under the full pure symmetry.

[CP-284](../checkpoints/CP-284-supported-parity-detector.md) separates a genuine retained carry from supported spectator deletion and measures the exact inherited and recomputed readout on one global weighted branch.

[CP-285](../checkpoints/CP-285-signed-direction-sharp-parity-count.md) reduces any proposed four standalone parities in the stipulated signed-direction carrier to two exact support cases with incompatible budgets. The earlier triangle attains the sharp count.

[CP-286](../checkpoints/CP-286-folded-external-graph-readout.md) computes the exact external graph-read closure of the actual nonmonomial fold, including a sharp two-port augmentation and the dependence on the chosen matching anchor.

[CP-287](../checkpoints/CP-287-signed-direction-parity-support-shapes.md) classifies the exact attainable standalone parity support shapes in the signed-direction family and identifies an ordinary-incidence relaxation under which the classification remains unchanged.

[CP-288](../checkpoints/CP-288-disjoint-parity-fold-branch-budget.md) calculates true folded high, middle and dual branch costs and the actual external graph correction with exact integer Smith controls.

[CP-289](../checkpoints/CP-289-parity-product-abc-reduction.md) separates an exact multiplicative parity read from native shear equivariance, and recovers and tightens the elementary many-term abc frame reduction under its original hard input.

[CP-290](../checkpoints/CP-290-signed-fold-atlas.md) constructs exact signed and gauged four-chart alphabet transitions with sharp retained own phases and literal nonpure overlaps, while ruling out gluing all identical partition names.

[CP-291](../checkpoints/CP-291-folded-read-atlas-beal.md) computes a minimal external read atlas under the oriented pure folded group and compares actual marked Beal graphs before and after deliberately changing the last external observation.

[CP-292](../checkpoints/CP-292-folded-triangular-detector.md) compares the folded section and projected triangular detectors, gives a precise passive-observation failure, and bounds the true absolute and composite carry prices sharply.

[CP-293](../checkpoints/CP-293-path-parity-payload-threshold.md) quantifies an ordinary-row payload threshold for the path parity obstruction, allowing arbitrary amplitudes on a small exceptional support without claiming sharpness.

[CP-294](../checkpoints/CP-294-glazer-positive-logarithmic-witnesses.md) records an exact positive logarithmic witness and winding-lattice comparison with Glazer, including explicit sharp conditioning and a genuine barrier to generalizing the semialgebraic reduction.

[CP-295](../checkpoints/CP-295-graph-generated-triangular-observer.md) identifies optimal graph-generated observations for the actual triangular detector and separates dyadic all-six completion, triadic compressed completion and the signed escape.

[CP-296](../checkpoints/CP-296-signed-fold-equivariant-quotients.md) gives the canonical signed-fold quotient, distinct dyadic and triadic section/complement budgets and actual fixed-color Smith profiles under the two folded lifts.

[CP-297](../checkpoints/CP-297-folded-two-port-gluing.md) constructs the minimal integral two-port state, proves its supported matrix closure and detects a free defect in unrestricted mixed restriction.

[CP-298](../checkpoints/CP-298-path-active-overlap-threshold.md) gives exact active-only and mixed ordinary/active robustness thresholds for the parity path under a specified nonresonant palette.

[CP-299](../checkpoints/CP-299-star-parity-payload-threshold.md) quantifies ordinary-payload robustness of the star exclusion through a certified enlargement to source-compatible target rays.

[CP-300](../checkpoints/CP-300-gauged-overlap-triangular-detector.md) gives a transported and sharply stationary detector comparison on the genuine gauged chart overlap, including one global branch with different 2 and 3 section results.

[CP-301](../checkpoints/CP-301-common-two-anchor-gauge.md) extends the chart atlas to both anchor choices with genuine signed braid relations and strengthens the intrinsic old-phase retention and supported projection bounds.

[CP-302](../checkpoints/CP-302-signed-gauged-typed-external-reads.md) computes exact minimal typed read registers and triadic defects on actual signed and gauged charts, with separate scopes for full and sparse graph data.

[CP-303](../checkpoints/CP-303-stationary-signed-native-spectrum.md) computes the sharp one-anchor stationary hull, alternate actual spectra, an exact Beal phantom-kernel contrast and native observer-side price.

[CP-304](../checkpoints/CP-304-openai-contact-and-beal-spectral-readouts.md) makes one original Schanuel contact test effective and realizes an actual Beal mean as a marked integral spectral read with a sharper elementary envelope.

[CP-305](../checkpoints/CP-305-resonant-path-overlap.md) constructs an actual local resonance and proves a quantitative global obstruction for the specified half-rich parity path.

[CP-306](../checkpoints/CP-306-beal-shape-sensitive-height.md) sharpens the elementary combination of the source’s marked Beal height inequalities and gives an actual finite-projection obstruction on its three-full family.

[CP-307](../checkpoints/CP-307-full-72-gauged-chart-overlaps.md) classifies all actual overlaps of the original 224-mark orbit, distinguishing the signed coordinate change from literal matching exchange and numerical partition aliases.

[CP-308](../checkpoints/CP-308-full-six-disjoint-quarter-products.md) adds actual disjoint-quarter convolution products, extends the gauged atlas intersections, and computes the exact nonpure core stable under all declared ray retractions.

[CP-309](../checkpoints/CP-309-fixed-scalar-bipolar-receiver.md) derives and attains sharp rank and gain bounds for a fixed scalar bipolar receiver under both actual signed anchors.

[CP-310](../checkpoints/CP-310-sharp-gauged-overlaps-and-projection-eligibility.md) proves the exact optimality of the tracked chart overlaps and determines common cut eligibility for any specified family of ray projection ports.

[CP-311](../checkpoints/CP-311-active-private-native-lattice-and-branch-budget.md) realizes the actual active private detector using true pre-branch packet images and computes exact least native hull, observer and hidden-loss budgets.

[CP-312](../checkpoints/CP-312-common-quarter-product-graph-observers.md) constructs the minimal real cross-color observer on the common product chart and an exact sparse one-color triadic obstruction and repair.

[CP-313](../checkpoints/CP-313-resonant-path-star-physical-count.md) separates local resonance from global realizability using exact physical word counts and capacity of actual matched roles.

[CP-314](../checkpoints/CP-314-three-tag-common-product-detector.md) attains the full stationary three-tag detector under both actual projected reads and quantifies the sharp rank-two section loss.

[CP-315](../checkpoints/CP-315-beal-effective-marked-ratio-windows.md) gives a primitive-recursive uniform bound for the marked real ratio-window witness on the actual source elliptic family.

[CP-316](../checkpoints/CP-316-beal-good-prime-pivot-optima.md) derives exact original good-prime pivots and sharp opposite local effects realized simultaneously on actual marked Beal fibers.

[CP-317](../checkpoints/CP-317-three-ray-tag-primitive-graph-observers.md) computes exact primitive and sparse graph observer costs for the actual three-tag phase and compares full typed versus weighted projected retention.

[CP-318](../checkpoints/CP-318-resonant-frozen-m-retiming.md) builds a resonant atlas at the genuinely frozen original numerical covariance and identifies the fixed-mass obstruction.

[CP-319](../checkpoints/CP-319-port-stable-product-catalogue.md) classifies the port-stable common observations under genuine two-block factor and linear-factor hypotheses.

[CP-320](../checkpoints/CP-320-beal-shared-opposition-chart.md) joins actual Beal real opposition readouts and arithmetic fibres on one integral chart and identifies the exact linked Witt restriction cost.

[CP-321](../checkpoints/CP-321-frozen-m-retiming-and-payload.md) classifies genuine retiming at frozen original numerical comparisons and computes the exact available ordinary payload budget.

[CP-322](../checkpoints/CP-322-paired-bipolar-rank-five-detector.md) constructs and verifies a single paired bipolar phase, preserving marginal projected profiles and old joint kernels on declared primitive subobjects.

[CP-323](../checkpoints/CP-323-nonlinear-common-port-extension.md) finds actual mixed nonlinear extensions to 244 marks, with twelve common projection-stable flags, and independently tests the ninth mark and a restriction boundary.

[CP-324](../checkpoints/CP-324-sharp-invariant-word-family.md) certifies sharp finite nonlinear completeness under explicit invariant-partition and sector-score hypotheses.

[CP-325](../checkpoints/CP-325-near-frozen-m-parity-repair.md) excludes exact near-original-mass parity repair when the true site Gram and old allocation remain prescribed.

[CP-326](../checkpoints/CP-326-native-two-q-ports.md) computes exact two-port native marginals, branch-order defects and a universal joint-image obstruction.

[CP-327](../checkpoints/CP-327-five-nonlinear-port-interactions.md) gives an independent actual nonlinear catalogue check and a stronger old-comparison obstruction to mixing specified extensions.

[CP-328](../checkpoints/CP-328-nonlinear-ninth-native-branch-sections.md) identifies genuine nonlinear support cuts for the branch detector, prices its real source retraction hulls and computes the native rank-five paired dual obstruction.

[CP-329](../checkpoints/CP-329-beal-protective-linked-orders.md) constructs division-free protective marked bases, computes minimal successor repairs and gives a genuine tame coefficient comparison.

[CP-330](../checkpoints/CP-330-moving-nonlinear-ray-common-orbits.md) constructs genuine movable nonlinear orbits and an explicit minimal active-factor enlargement retaining all old physical projection ports.

[CP-331](../checkpoints/CP-331-invariant-independent-partition-catalogue.md) classifies all physically independent pairs in the full catalogue of individually invariant partitions.

[CP-332](../checkpoints/CP-332-frozen-m-modulated-ordinary-payload.md) certifies genuine frozen-numeric nonconstant-shear families and computes their exact optimal ordinary payload budget.

[CP-333](../checkpoints/CP-333-beal-successive-witt-root-tower.md) constructs exact protective successive-deletion and root-refinement orders and computes sharp linked D/X ranks in the named models.

[CP-334](../checkpoints/CP-334-second-active-nonlinear-orbit.md) adds a second actual moving nonlinear orbit on the same active register and computes a sharp distinction between compatible and universal private ports.

[CP-335](../checkpoints/CP-335-active-rank-four-bipolar-boundary.md) constructs the genuine no-new-tag bipolar phase and proves exact physical-ray and retained-private-rank obstructions.

[CP-336](../checkpoints/CP-336-third-active-reveal-five-orbit.md) constructs the third genuine active orbit with exact full table tests and separates old physical from new private restriction counts.

[CP-337](../checkpoints/CP-337-modulated-frozen-m-parity-boundary.md) proves the broader variable-gap parity boundary and its rare-cohort refinement using exact checked endpoint estimates.

[CP-338](../checkpoints/CP-338-conditional-all-port-catalogue.md) classifies independent nonlinear conditional output patterns using exact table and genuine rank inequalities with independent signed reads.

[CP-339](../checkpoints/CP-339-beal-common-literal-root-and-carry.md) gives a joint integral literal-root chart with exact rank, carry and nested receiver-deletion limits.

[CP-340](../checkpoints/CP-340-three-more-active-orbits.md) constructs three simultaneous active orbits and identifies the required comparable angle on the existing private register.

[CP-341](../checkpoints/CP-341-balanced-full-block-product-port-catalogue.md) rules out the stronger balanced-product family with an exact disjoint-sector variance certificate, not an assumption of separate factor stability.

[CP-342](../checkpoints/CP-342-six-local-walsh-graphic-geometry.md) builds a genuine primitive six-edge local rank arrangement with exact forest and restriction criteria.

[CP-343](../checkpoints/CP-343-localized-low-private-joint-lift.md) computes a genuine localized dyadic low-section obstruction and its least typed repair across all phase orders.

[CP-344](../checkpoints/CP-344-beal-literal-carry-tower-minimal-freeness.md) computes exact carry-tower minimal ranks and the genuine dyadic virtual-arm nonflatness under explicit native conditions.

[CP-345](../checkpoints/CP-345-local-walsh-alphabet-folds.md) classifies exact additive fold defects and genuine descent for the local six-edge Walsh module.

[CP-346](../checkpoints/CP-346-local-walsh-fold-restriction-composition.md) classifies the local fold-restriction square and gives explicit minimal torsion and composition examples.

[CP-347](../checkpoints/CP-347-comparable-orbit-mixed-cross-star-sections.md) computes exact joint source and intrinsic dual costs on the newly activated genuine middle–bottom graph.

[CP-348](../checkpoints/CP-348-local-walsh-fold-finite-depth.md) computes exact additional marked overlap at every p-adic depth, including primitive full-image cases.

[CP-349](../checkpoints/CP-349-active-overlap-cone-and-seventh-orbit.md) constructs six more genuine nonlinear flags and gives a sharp overlap cone and a rejected candidate with explicit old comparisons.

[CP-350](../checkpoints/CP-350-local-k4-paired-folds.md) constructs and proves least exact paired fold repairs on the actual local Walsh slots with old nonlinear cutoffs.

[CP-351](../checkpoints/CP-351-mixed-native-carry-separated-marks.md) computes exact carry obstruction and independent-mark lower bounds and connects them to a genuine local Walsh restriction defect.

[CP-352](../checkpoints/CP-352-localized-active-orbit-paired-comparison.md) computes exact paired and coherent receiver costs on actual localized nonlinear grades, keeping marginal gains separate.

[CP-353](../checkpoints/CP-353-primitive-ternary-compound-mark.md) constructs and verifies a genuine primitive ternary compound without asserting an unavailable factorization.

[CP-354](../checkpoints/CP-354-star-walsh-effective-depth-product.md) gives exact tensor effective-depth recovery and separate marked counterexamples to using only whole or local Smith profiles.

[CP-355](../checkpoints/CP-355-double-tagged-hecke-carry-foreign-frobenius.md) constructs the exact double-tagged relative carry grid and identifies sharp foreign Frobenius and absolute coefficient boundaries.

[CP-356](../checkpoints/CP-356-active-cyclotomic-total-fold.md) constructs an actual all-prime cyclotomic rank-five fold and its sharp rank-six boundary when retaining more of the active diagram.

[CP-357](../checkpoints/CP-357-overlap-six-section-paired-carry.md) computes sharp genuine nonlinear section comparison helper ranks and nonduplicated native lift charges.

### CP-359. Marked local overlaps and one primitive relation

[Three charts on the actual active six-slot comparison](../research/intrinsic-comparison/three-chart-active-marked-atlas.md) recover the Walsh restrictions and split coordinate cuts over any coefficient ring, with one relation that appears exactly when the two distinct anchor components survive. The linear atlas distinguishes genuine overlap gluing from an additive alphabet fold, which can collapse the intersection and introduce a dyadic defect. [One typed old observation](../research/intrinsic-comparison/reveal_six_hidden_symmetry.md) recovers the physical arm decomposition in the specified word support. The actual global mixed metric, private reductions and carry maps are not supplied by these linear arguments.

### CP-360. A common word anchor and the limits of folded restrictions

The [literal all-plus anchor](../research/intrinsic-comparison/literal-marked-interface-and-common-anchor.md) gives commuting restriction maps for the old word ports while preserving the separately named targets. This does not imply a corresponding identity for weighted projections. For the distinct cyclotomic rank-five quotient, the [reverse-cut defect](../research/intrinsic-comparison/frozen-m-active-total-fold-reverse-cuts.md) is a free line exactly when its Walsh component misses every zero anchor. [The finite-depth calculations](../research/intrinsic-comparison/local-walsh-coherent-depth-towers.md) distinguish discrepancies that survive a compatible prime-adic tower from classes present at individual levels but killed by reduction.

### CP-361. Local-source comparisons and relative coefficient tests

Each result keeps its original marked scope and states the comparison that remains missing.

- [Schanuel contact precision](../research/intrinsic-comparison/schanuel-contact-precision.md). Sharp denominators for divided, ordinary and mixed pivots on a supplied chart.
- [Schanuel ordinary lifts](../research/intrinsic-comparison/ordinary-integral-schanuel-pivots.md). A residue test and exact first pole in the stated ramification range; it does not construct the chart.
- [Glazer local jets](../research/intrinsic-comparison/glazer-identity-jet-frame.md). An explicit common selected input and local jet precision, not a result at arbitrary prescribed inputs.
- [Glazer rational slices](../research/intrinsic-comparison/prescribed-coordinate-finite-separation.md). Forced collisions for fixed rational coordinates, followed by one freely selected input in the remaining coordinates.
- [Alpöge local cap](../research/intrinsic-comparison/many-term-clipped-radical-baseline.md). The exact clipped finite-place expression with a necessary baseline mark; the height implication still requires the source hypothesis.
- [Mixed marked carry](../research/intrinsic-comparison/mixed-marked-orbit-carry-rank.md). Sharp orbit-weighted rank for the specified linked receiver and retained sign marks.
- [Relative Adams cut](../research/intrinsic-comparison/relative-adams-width-cut-charge.md). The repair commutes with the marked width cut, but individual charged layers need not.

### CP-362. Frozen outputs and signed width cuts

On [the actual frozen CP-357 receiver](../research/intrinsic-comparison/frozen-named-receiver-obstruction.md), no nonzero coefficient-linear output transport intertwines both named arrows; this does not force the source map to vanish. In [the actual signed width comparison](../research/intrinsic-comparison/actual-sign-width-depth-image.md), taking the integral depth-three annihilator before reading either sign gives zero after the cut. In the reverse order the inherited abstract charge has the full sign-ring direction. The two embedded reduced charges vanish.

### CP-363. Labelled transport, nonsplit charge and the divided read

The [A-cycle charts](../research/intrinsic-comparison/true-a-cycle-receiver-transport.md) preserve both receiver arrows on the actual selected branch with its transported private complement; the exact stationary hull and core costs measure what is lost by forgetting the chart tags. In the [first nonsplit cubic](../research/intrinsic-comparison/actual-cubic-orbit-sign-width-descent.md), the width charge descends, but the trace does not remember the full common residue. The [fixed divided Schanuel read](../research/intrinsic-comparison/native-divided-w-read-and-ordinary-repair.md) has a placement on seven existing neutral rows after adding degree operators explicitly. Its ordinary degree-six pole at 3 requires a five-line fractional repair, and the specified inherited color restriction retains one line. These are three scoped comparisons, not a simultaneous nonlinear native chart.

### CP-364. Two cycles, higher return, and degree action

The [two-cycle selected branch](../research/intrinsic-comparison/two-cycle-selected-branch-atlas.md) has nine distinct marked input charts. The correct mixed orders agree, but a stale true section can produce false gains of two or three layers; the old phase does not thereby support a new true detector. [Higher foreign return](../research/intrinsic-comparison/higher-foreign-orbit-adams-return.md) gives exact return periods and keeps the full linked residue. On the [neutral rows](../research/intrinsic-comparison/neutral-divided-degree-operation.md), old maps preserve the degree labels; the divided shift needs a new cross-row operation. The ordinary and divided repairs differ.

### CP-365. Shared literal reads and their stationary limits

The [two matching frames](../research/intrinsic-comparison/two-physical-matchings-marked-overlap.md) have a literal common projected branch with exact reciprocal signs. Their supported projections do not commute, and retaining the literal cuts needs a larger support. The [relative Adams rank formula](../research/intrinsic-comparison/equivariant-repaired-orbit-carrier-rank.md) is attained for the specified repaired base and sign-return requirement; the literal invertible lift and a compatible quotient to the original abstract signs fail. A [divided logarithm](../research/intrinsic-comparison/marked-divided-logarithm.md) is realized on one marked word with higher Witt coefficient reads. Its naturality across general word maps requires a new multiplicative endpoint, not the old additive merge.

### CP-366. Three named edges, a maximal quotient, and a varying pivot

The [actual overlap triangle](../research/intrinsic-comparison/three-matching-labelled-triangle.md) forces one reciprocal mismatch and an odd literal return, and separates the stationary parity hull from the fully cut support. The [signed common quotient](../research/intrinsic-comparison/maximal-compatible-signed-quotient.md) retains the first jet but cannot remain unchanged by tensoring with the repaired order. The [varying divided pivot](../research/intrinsic-comparison/varying-divided-pivot.md) is computed through degree six on a fixed cue; its revised endpoint map is coherent but differs from the old linear transport of the named input.

### CP-368. Signed residues and corrected word-arrow controls

On [the actual marked sign chart](../research/intrinsic-comparison/physical-sign-swap-and-coefficient-norm.md), one-sided physical transport can break a linked residue without changing its coefficient norm. On the [corrected pivot chart](../research/intrinsic-comparison/corrected-pivot-fold-and-average-controls.md), literal masks, fold and duplication keep different exact effects. A rational averaging example detects order on a restricted integral probe; it does not supply an old weighted receiver.

### CP-369. Embedded gluing and two marked comparison tests

The [six marked charts](../research/intrinsic-comparison/six-cover-compression-cycle.md) share a cycle of actual coordinate drops. With $I_k=U^kR$ the compatible image is $I_4^3\oplus I_5^3\oplus I_7$; placing the drops in strict supported lines deletes the last summand. Full site transport enforces different equalities. The signed reciprocal evaluation detects the shared $I_7$ defect in the correctly normalized targets, and all finite embedded sections are reductions of integral sections.

On the [first actual cubic](../research/intrinsic-comparison/cubic-norm-deck-augmentation.md), norm and pure coefficient-deck cocycle determine a unit up to the three base cube roots; a minimal deck-covariant residue mark separates them while preserving the physical sign comparison. On the [actual weighted star–Walsh test](../research/intrinsic-comparison/weighted-star-walsh-divided-pivot.md), a placed divided log goes through the original fold but its forcing after re-evaluation is nonadditive. Weighting before nonlinear evaluation and re-embedding a normalized result give different finite-depth thresholds.

### CP-370. Full pointwise incidence, descended residues and a height comparison

Using [all 24 pointwise-marked states](../research/intrinsic-comparison/all-pointwise-marked-compression.md), the actual difference map splits into twelve marked port squares and the connected whole graph. The 25 total-coordinate periods decompose into twelve local and thirteen global tests. The six-chart restriction splits, but a tuple satisfying all square tests need not satisfy the global ones.

In the [actual primitive-27 refinement](../research/intrinsic-comparison/higher-orbit-norm-descent-marks.md), total norm and the twisted cross-deck cocycle determine independently writable descendants up to a diagonal ninth root of unity; one optimal multiplicative residue label suffices. Separate child cocycles instead leave three independent cube-root choices. Three independent observable conditions recover the descended locus.

The [same-fibre comparison](../research/intrinsic-comparison/many-term-same-fibre-height-and-overflow.md) works on rational four-term tuples from the actual capped radical construction. It proves an exact clipped-height relation on explicit positive-density progressions, computes the shortest annihilator on the same height-preserving tail, and shows why any finite observation can miss arbitrary overflow. The global source inequality is not derived.

### CP-371. Setwise reversals, unit widths, and absolute height

On the [96 setwise arrows](../research/intrinsic-comparison/all-setwise-marked-compression.md), a fixed literal first word removes reversal signs from the compression equation without division by two. Combining literal gluing with full chart transport is a stricter intersection with a genuine transient dyadic lift defect.

The [original and repaired width guards](../research/intrinsic-comparison/raw-and-repaired-width-norm-guards.md) detect different multiplicative unit information. The raw cubic guard is additive and splits the raw width cut; linked repaired images retain a divided-half test for the existence of linked raw lifts. The sharp detector sizes are for ordinary group homomorphisms, not for a purported simultaneous physical return.

On [the chosen rational source fibre after field extension](../research/intrinsic-comparison/height-and-cap-after-number-field-change.md), the absolute shortest relation is the same even for arbitrary number-field coefficients. The cap can drop by up to three times the log root-discriminant increase, attained in a tame tower. This preserves the scoped height comparison but does not prove its general source condition.

### CP-372. Bit-patch gluing, refined marked norms, and a Gaussian source fibre

On the [placed setwise atlas](../research/intrinsic-comparison/literal-bit-pasting-on-setwise-cover.md) locally liftable fixed bit patches have one extra obstruction precisely when their union completes one or two of the three complementary pairs. The two old reciprocal weights detect the same shared arithmetic defect.

In the [two actual centered refinements](../research/intrinsic-comparison/refined-raw-width-guard-transport.md), the raw cubic read $h$ becomes $A-h$ at one step, for an additive invariant $A$. The marked backward norm consequently requires the inverse coordinate change, which cancels only after two steps. The extra read cannot be removed by a uniform additive recentering.

The [Gaussian fibre](../research/intrinsic-comparison/gaussian-same-fibre-capped-height.md) preserves the full product point while split prime ideals carry asymmetric marked states impossible by rational scalar extension. The exact shortest relation and positive-density capped height comparison are proved in this fibre. Finite marked records still do not determine unseen overflow.

### CP-373. The first multiplicative envelope of the marked atlas

For the [declared scalar slot product](../research/intrinsic-comparison/slot-product-and-marked-pasting.md), on a marked pair of weight $k$ the generated total corrections are $J_k=2I_{2k}+I_{k+7}$. Local closure then pasting only matches totals modulo $J_4$; closure after global pasting requires the long totals to agree modulo $J_5$ as well. Their exact difference is $(J_4/J_5)^2$. Homogeneous spans of any one degree still paste. Old normalized reciprocals retain a factor of $U^k$ in this product, and adjoining a scalar unit gives a separate dyadic condition.

### CP-374. Repairing the short overlap and testing the relative log

On the [placed atlas](../research/intrinsic-comparison/unsplit-long-residue-repair.md), two actual short comparisons of the incident long totals modulo their own correction ideal recover precisely the globally generated nonunital algebra. A full short pair provides a canonical additive reference for the smaller correction; after cutting away that total, the absolute tag retains genuinely necessary information. The additive section is not an algebra section at 2 or 3.

For [Glazer’s second multiplication template](../research/intrinsic-comparison/glazer-integral-log-nuisance-lattice.md), a marked identity sample permits exact comparison of ordinary, cleared, and divided relative-log lattices. The exact substitution kernel is larger than the uncorrected integral nuisance images. The additional rows needed for the actual two-input projection are fewer than those needed for the ambient kernel. This is a declared finite read with fixed geometric cutoff, not a proof of global availability or a source theorem.

### CP-375. Copy reads, linked descent, and an effective comparison stage

On the [placed setwise atlas](../research/intrinsic-comparison/projected-read-pasting.md), each old column-copy read alone forces all twelve physical slots to have the same value if its outputs are to paste. Pointwise overlaps or transported tags allow separate short and long values. Local weighted admissibility is a distinct, weaker condition than fixed physical pasting.

In the [primitive-27 split orbit](../research/intrinsic-comparison/split-linked-unit-width-descent.md), truly descended repaired tuples have a linked raw lift exactly when their anchor does. Descending only the shared reduced data leaves extra independent differences between children and, at the larger width, a divided-half defect. The joint trace and cross-deck comparison retains information that per-child decks alone miss.

For [supplied Gaussian-rational graph inputs](../research/intrinsic-comparison/glazer-gaussian-threshold-gap.md), grouped squared comparisons either cancel exactly or have a primitive-recursive gap. This provides a stage bound on the scoped strict-failure tests against a rational or exponential-rational threshold. It does not choose inputs or cover a free period slot.

### CP-376. Stationary operators, chosen lifts, and a relation circuit

The [stationary slot algebra](../research/intrinsic-comparison/stationary-slot-operator-algebra.md) classifies a common linear matrix on every chart of the placed atlas. Before taking a finite quotient, the generated algebra permits precisely block-circulant matrices with a typed row-sum congruence. At bad primes some additional matrices act nontrivially on the finite sections and do not lift, while other nonlifting matrices have no new effect on sections.

For [chosen raw lifts](../research/intrinsic-comparison/chosen-raw-lift-descent.md), descent of the repaired value only guarantees that good lifts exist. The exact raw obstruction remembers horizontal comparisons and an anchor sign comparison. A canonical affine mean fixes the horizontal comparisons, while the actual sign swap rules out an equivariant choice of vertical correction.

On [one supplied Gaussian graph](../research/intrinsic-comparison/gaussian-graph-relation-fibres.md), exact relation fibres give one coefficient model at all primes if the frequency labels are retained. Cutting the supports can break gluing already at the first three-point fibre. Actual exponential equality and equality of the finite Taylor surrogate are distinct even on this circuit.

### CP-377. Nonlinear slot operations, the coefficient lift gate, and an exact third pivot

On the [placed atlas with literal cuts](../research/intrinsic-comparison/cut-natural-slot-polynomials.md), stationarity and cut descent together force a single wordwise function at each weight. In the integral polynomial case the original equalizer allows only common affine operations, while the generated algebra allows higher slotwise powers with controlled pair totals. Finite stages permit new actions that do not lift integrally.

For the [actual monic coefficient order](../research/intrinsic-comparison/monic-coefficient-frobenius-gate.md), ordinary Frobenius lifts at the unramified primes. At the bad primes the obstruction already appears at the first mixed-characteristic depth, and a residue-compatible action preserving marked arithmetic is not the same test as an absolute lift.

On a [genuine good-prime X flag of OpenAI's Beal source](../research/intrinsic-comparison/beal-x-third-pivot.md), extending the same slot by one power of the Fontaine parameter gives a third pivot. Two named choices of the weight have identical first two pivot outputs and different third ones. This is a declared local width extension, not a third-layer gain in the source.

### CP-378. Variable operators, a changed source order, and a ramified flag

On the [placed overlap atlas](../research/intrinsic-comparison/chart-dependent-overlap-operators.md), varying the matrices by chart produces genuinely more operations while preserving fixed physical gluing. The integral image accounts for every finite effective linear-equalizer action, but finite actions on the generated algebra can still see extra short corrections. A declared weight-changing comparison keeps a separate reciprocal obstruction.

The [relative monic power map](../research/intrinsic-comparison/relative-twisted-monic-order.md) uses the source equation (V^7=6^p), not (U^7=6). It has a finite-index coefficient image and an exact discrepancy on the scaled long marks. The larger scaled receiver cannot be substituted for the embedded source without losing information about this defect.

The [actual Beal D short flag](../research/intrinsic-comparison/beal-d-third-pivot.md) extends the same local input by a third width. At minimal ramification contact, a unit correction ceases to be absorbable but remains below the leading effect on the numerical pivot. The third read still distinguishes some weights with the same first two numerical outputs.

### CP-379. Fixed and transported views on the same named loop

The [marked return comparison](../research/intrinsic-comparison/two-views-on-the-marked-return.md) separates an old literal shortcut from the genuine ordered site return. On the true return, the two full pair records require independent short and long first values and, in the generated algebra, a short-versus-long total correction. On a *physically matched* pair the two typed relative readings are compatible, but not generally equal as unscaled numbers. Bad-prime annihilators and the changed-source scaled overflow give exact limits on what can be recovered after cuts or normalization.

### CP-380. Real cut quotients and Gaussian all-frame proximity

For the [declared reciprocal-coordinate norm](../research/intrinsic-comparison/real-quotients-on-literal-cuts.md), literal bit cuts have explicit best extensions. Nested real quotients agree, and the ordered return is an isometry only with the carried mask and weights. Recovering a best extension in the placed integral equalizer is a separate problem: the sharp universal scalers are 444, 555 and 666 according to the number of kept words. The metric denominator can introduce a branch above 37; the primitive finite stationary equation may first fail after earlier compatible-looking depths.

On the [Gaussian four-term simplex](../research/intrinsic-comparison/gaussian-all-frame-proximity.md), optimizing actual condition-260 frame choice and set cost produces the clipped arithmetic exactly. The inequality follows independently when a single leg is squarefree off the marked dyadic prime, and the least coefficient for the originally admitted three branches is attained. Bounded translations preserving finite selected marks can defeat stable recovery of the sharp source slack even with close real data. The general height comparison remains open.

### CP-381. Exact discrete and finite receivers, and a bounded rational surrogate

The [all-embedding Hermitian norm](../research/intrinsic-comparison/discrete-all-embedding-cut-metric.md) gives exact minimum extensions on the old and generated placed atlases for monic-lane observations. Orthogonal lanes and integral cyclotomic difference probes reduce the two problems to parity and residue minima. A moved mask is isometric; a held mask can prevent the transported lift from minimizing in its own new fibre.

The [relative balanced-half graph](../research/intrinsic-comparison/relative-balanced-half-graph.md) reduces across the genuine changed source at 2 and 3. Native, embedded and saturated receivers have different dimensions and first-failure depths. A finite solution of a fresh half equation is not always an actual reduction of a balanced real lift.

For the [actual Gaussian circuit](../research/intrinsic-comparison/gaussian-toric-rational-surrogate.md), a rational torus surrogate preserves all bounded relations and actual complex conjugation with explicit primitive-recursive size. Strict inequalities need a separate error budget. The finite family of chart refinements is compatible, but exact Gaussian-rational coherence already fails on a dyadic denominator tower. No global selected-input Schanuel result follows.

### CP-382. Compatible optimizers, balanced marks, and reciprocal flags

[Cyclotomic metric probes](../research/intrinsic-comparison/cyclotomic-cut-probe-gluing.md) must satisfy both families of triangle identities. Exact opposite failures in the old and generated placed models are visible on the specified one-word cyclotomic inputs. The result uses the declared all-embedding metric, not an arbitrary norm.

[Balanced long marks](../research/intrinsic-comparison/balanced-absolute-long-marks.md) give exact native, embedded and saturated absolute receivers with their fixed-cut ambiguity. In the actual generated sections, two independent contrasts survive even if the old balanced reference is supplied. At dyadic depth four saturation also introduces a new diagonal reference change, a distinct phenomenon.

The [actual reciprocal Beal D flags](../research/intrinsic-comparison/beal-d-reciprocal-flag-interface.md) transport the same weighted Fontaine column and all successive declared kernels. An X comparison at equal contact needs a different marked input, and forgetting the short opposition sign produces a separate exact carry threshold for a declared linked lower shear. These are not new terms in the source gain.

### CP-383. Cyclic metric gluing, exact literal recovery and two real places

For [quintic observations](../research/intrinsic-comparison/quintic-cyclic-metric-gap.md) the five circle cuts compute the old metric excess. A regular pentagon gives its supremum, approached but unattainable on integral placed data. In the generated algebra separately minimizing common residues can fail before the omitted entries are lifted.

[Literal tag recovery](../research/intrinsic-comparison/literal-recovery-of-balanced-tags.md) separates how much is observed from which word is observed. At the specified triadic depths even retaining every word except the complementary short coordinate fails; observing the compatible cut one step deeper is a sharp alternative.

On the [real quadratic source simplex](../research/intrinsic-comparison/real-quadratic-all-frame-proximity.md) the omitted coordinate wins at one real place, changing the measured height. The exact all-frame quantity and thin-strip sieve prove the source inequality on a positive-density restricted family, not the general comparison.

### CP-384. Coupled probes, competing cut minima, and visible Newton walls

[Coupled cyclotomic probes](../research/intrinsic-comparison/coupled-cyclotomic-metric-probes.md) share one two-dimensional rounding shift. The coupling overhead beyond the three separate row optima is sharply bounded, and actual generated references can fail to agree before any hidden fills are chosen.

The [actual d and e cuts](../research/intrinsic-comparison/joint-balanced-literal-cuts.md) give different tests for sharing a total, minimizing their union, and gluing their global optimal extensions. Native and embedded finite marks compare differently from the full triadic diagonal.

The [two-site polynomial Gauss analysis](../research/intrinsic-comparison/polynomial-gauss-finite-scale-walls.md) gives exact curvature and reduced intercept. Equal genuine selected surviving tensors need not determine the positive-scale native value. A literal deformation makes an otherwise silent price wall visible and separates the actual finite read from residue matching alone.

### CP-385. The metric gluing problem on the two positive masks

The [actual five-word union](../research/intrinsic-comparison/two-mask-optimizer-gluing.md) pins a unique old lift. Matching the two local optimal totals does not ensure that they match this union total. The exact metric loss splits into two squares; the closest quotient-metric repair preserves the shared physical word while the visible-coordinate repair generally moves it. Primitive finite conditions can have extra dyadic solutions that are not simultaneous arithmetic reductions. In the discrete generated metric, even the correct inherited residue can fail to recover the prescribed opposite representatives.

### CP-386. Incident pure stars and fractional marked reductions

The [actual pure star](../research/intrinsic-comparison/incident-third-color-fixed-depth.md) splits four binary coordinates by a single integral shear on sixteen named word fibres. This preserves the specified leaf retractions but not the old literal anchor projector. On the full CP123 placement the literal crossed endpoint has a positive native parity-image defect, including on its restricted intersection; this is a fixed-depth result, not a simultaneous all-prime price bound.

The [periodic Ulam comparison](../research/intrinsic-comparison/ulam-fractional-primitive-graph.md) uses actual monic lane shifts to retain the marked optimizer graph at finite phases. The coherent dyadic ghost is transient along the tower; the shifted selected-colon obstruction is a distinct fractional pulse. The original periodic specialization is pure, not refuted by failure of the intrinsic finite equalizer.

### CP-387. Pure pair graphs, two arithmetic clocks, and literal periods

The [four-site pure graph receiver](../research/intrinsic-comparison/four-site-parity-graph-receiver.md) classifies the raw integral sums by token components, keeping the dyadic Smith factor distinct from a free restriction defect. The pure highs split simultaneously exactly for forests; requiring the old joint steps gives exactly star forests. Imposing literal support after summing need not agree with imposing it on each input. This is a synchronized sixteen-word result, not a simultaneous calibrated model of all mixed flags.

The [two retimed coherent reads](../research/intrinsic-comparison/coherent-weight-retiming-receiver.md) distinguish agreement at common precision from extension to one coherent section at the larger precision. Retaining separate marked clocks preserves the original two readings; the common cut loses a finite kernel. Advancing the long clock can force a stricter test than the overlap sees.

The [literal-period exponential comparison](../research/intrinsic-comparison/glazer-typed-period-slice.md) uses the supplied Gaussian labels and rational periods to recover exact bounded exponential-only relations, keeping the original lifts for integer period winding. The integral torsion-field inclusions are saturated, but selected Gaussian spans of roots of unity need not be: the first denominator with a failure is 105. This is not a native derivation of the general Glazer selection or mixed-polynomial result.

### CP-388. Four star overlaps, generated retiming, and three growing overflows

The [four-star incidence comparison](../research/intrinsic-comparison/four-star-incidence-descent.md) uses the synchronized word slate but distinguishes the local sum in each anchored chart from its named shared pair. True integral overlaps leave a dyadic class, and reducing those overlaps is not the same as recomputing them at finite depth. In the higher occupancy sectors the true complex is exact, whereas the smaller prescribed pair overlaps lose free relations.

The [generated five-word comparison](../research/intrinsic-comparison/generated-retiming-master.md) has a different master-lift criterion from the old two-equation graph. Raw generated reads glue when their coarse overlap agrees; independently retained short reference tags can see a stricter difference. Transporting the tag with the long reference and rescaling it with the short read are distinct operations.

The [real quadratic joint-overflow family](../research/intrinsic-comparison/real-quadratic-joint-overflow.md) admits moving cylinders with non-squarefree marked powers growing on all three factors. A uniform sieve on the actual two-place strip proves a restricted optimized height inequality without assuming the general source theorem. The measured-tail threshold is checked separately.

### CP-389. Carried spectator cuts, product clocks, and an actual tripod

The [carried spectator cover](../research/intrinsic-comparison/carried-star-spectator-descent.md) uses actual grade cuts on synchronized old registers. Two individually exact cuts leave a shared-word obstruction before their union is computed. Two named cross overlaps account exactly for the difference between the sum of those cut complexes and the literal union complex.

The [retimed product comparison](../research/intrinsic-comparison/retimed-generated-operation.md) keeps the native nonunital product. The retiming powers add when multiplying; reusing the input powers for the output changes its physical and tagged value. The span of genuine products is distinct from the outputs of a single product, and some relative tags can be read one precision at which the whole product is not yet available.

The [three-site Gauss comparison](../research/intrinsic-comparison/gauss-marginal-tripod.md) uses actual integral site maps and declared primitive pair contractions. Identical marked pair tensors can keep the same geometric value while losing different arithmetic prices. Complete collapsed cut data and literal contractions are separate tests; neither is an arbitrary reconstruction from all contractions.

### CP-390. Active descriptor transport and two economical receivers

The [active descriptor atlas](../research/intrinsic-comparison/active-descriptor-transport-atlas.md) transports the actual ordered packets across the three matching charts. The joint source-and-target receiver is primitive, and its symmetry admits a section after inverting two but still not at two. Literal strict support and projection have different images; no simultaneous calibration of the old mixed atlas follows.

The [power and carry comparison](../research/intrinsic-comparison/witt-graded-product-power.md) separates the slotwise power from the first additive carry and compares the genuine changed source. Retaining full numerator words and retaining only their sum have different exact precision thresholds for the short relative tag.

The [mixed tripod receiver](../research/intrinsic-comparison/tripod-hidden-price-receiver.md) recovers the split joint Gauss value by a single balanced marked contraction at a rescaled clock. Other contractions can leave exactly identical pair price curves even if the tripod differs, and the active coefficient histogram describes what remains necessary when different polynomial exponents compete.

### CP-391. The full active comparison has a fourth, decisive grade

The [shared-source four-grade atlas](../research/intrinsic-comparison/common-active-filtered-comparison.md) retains the actual three matching windows on 168 named physical rows. The foreign compensation rows appear at a grade strictly between the source and its own low target. Any two full flags split, whereas all three have a free distributivity obstruction over every field. Before compensation the simultaneous low readings also have a separate dyadic Smith factor; the actual compensation row restores the missing read. A smaller nonsymmetric aggregate and a larger symmetry-preserving one give different exact descent guarantees. The declared local Euclidean comparison illustrates the finite-versus-real distinction, without choosing a universal adelic metric.

### CP-392. A fixed old quarter mark and a finite presented sensor

The [fixed physical quarter comparison](../research/intrinsic-comparison/fixed-quarter-mark-three-matching.md) uses the original singleton and carried bit on the shared active rows. The flags can have equal ranks and identical separately projected supports while the true mixed intersection loses a primitive direction. Its genuine source shear changes target with the incidence sign. This is not a relabelling of the previous common product's grade.

The [finite window sensor](../research/intrinsic-comparison/window-sensor-joint-mark-fixture.md) applies the actual labelled seed presentation to the three dependent marks of one native descriptor. Shallow linear and quadratic data hide the joint carry; the labelled seed-bearing quadratic coefficient recovers it at the exact deeper cutoff. The traced and deduplicated sensors differ, and the finite construction makes no assertion about the source's limiting window price.

### CP-393. A supported chart repair and two precision tests

The [multiphase atlas](../research/intrinsic-comparison/multiphase-active-atlas.md) recovers the individual actual grade cuts on a word-labelled presentation of each shared-source packet. Additional copies of the source keep the maps to each chart faithful on its own support. This is different from finding a single basis of the original flags or preserving their mixed intersections.

The [third-digit receiver](../research/intrinsic-comparison/third-digit-graded-receiver.md) gives exact finite observations on the monic retimed source. Keeping the embedded relative mark retains a triadic product contribution that the saturated receiver cannot see. This does not produce a same-ring Frobenius.

The [real cubic comparison](../research/intrinsic-comparison/real-cubic-two-deletion-places.md) derives the optimized height inequality on a restricted family in the real cubic subfield of the seventh cyclotomic field. Two independently placed real coordinates can contribute to the loss from deleting a term, with a matching sharp supremum. The exact sieve and the source height gate are separate from the finite fixture.

### CP-394. Hidden endpoints, persistent Witt carries and a cubic sensor

The [mixed-intersection receiver](../research/intrinsic-comparison/multiphase-mixed-intersection.md) separates two problems. One can align the labelled copies of a common source without recovering endpoint information lost by projecting each chart first. On the named literal masks the retained-coordinate record is exact, with a different example involving two projections on distinct words.

The [all-digit calculation](../research/intrinsic-comparison/all-digit-native-mark-sparsity.md) uses the genuine Witt polynomials on the placed monic rails. Dyadic addition keeps a predecessor carry at every level, whereas the embedded triadic product has only a finite list of nonzero digit marks. Reading an earlier combined output is not the same as retaining its operands.

The [cubic window test](../research/intrinsic-comparison/window-sensor-chart-assignment.md) aligns the actual labelled seed observation across a declared sum of packets. Two assignments with the same aggregate source and the same quadratic data differ in the cubic read. This is a finite coefficient comparison, not the limiting window price.

### CP-395. Rotating physical marks and sharp finite records

The [rotating-quarter comparison](../research/intrinsic-comparison/rotating-quarter-common-record.md) tests different actual carried marks on the same packet. Separate arm projections can allow all six target directions while no common full row realizes them. A single linear record reflecting the indicated intersections cannot forget even one direction of the original packet. This does not rule out more general shared constructions.

The [dyadic supplement calculation](../research/intrinsic-comparison/dyadic-filtered-linear-supplement.md) determines what extra information a fixed linear reader needs once part of a persistent Witt carry is already visible. The answer depends on which coefficient actions are allowed and on separately specified cutoffs for the two words.

The [window packet comparison](../research/intrinsic-comparison/window-packet-multiset-cutoff.md) calculates the least raw and cubic residue precisions for unordered packets of a given size. Actual source-power truncation, multiplicity-preserving trace and deduplication are different observations; none is identified with the limiting price theorem.

### CP-396. A common numerical cutoff and two different observations

The [global grade record](../research/intrinsic-comparison/tag-mixed-global-grade-record.md) isolates a physical source sector at one common threshold, even if the single receiver can mix packet tags. A record retaining labelled words and a record retaining only sums on physical words have different exact size requirements.

The [periodic scalar lift](../research/intrinsic-comparison/periodic-scalar-tag-lift.md) separates the pointwise minimum needed to retain a shifted dyadic tag from a compatible receiver under the actual phase cuts. Scalar extension adds a difference that cannot be omitted at earlier stages if its later descendant is to survive.

The [positive projection comparison](../research/intrinsic-comparison/regular-positive-projection-condition.md) gives exact local conditioning at supplied positive real points and a native projection where an unchanged regular graph determinant does not prevent a critical point. No global selection or general source theorem is inferred.

### CP-397. Prime-depth and real least lifts on the same words

The [global projected word calculation](../research/intrinsic-comparison/global-projected-word-metric.md) starts from actual common-grade stage intersections and sums literal words. A single bit conjunction allows only dyadic torsion, while genuine unions of target words allow cycle obstructions at 3, 5 and 7. The calculation bounds the dyadic exponent as well, with named sharp examples.

The same carrier, measured in the declared orthonormal metric, has exact real and integral lift costs: equal splitting gives the real optimum, and balanced integer entries give the least integral lift at fixed source totals. On the named triangle the torsion of ordinary word attainment and the arithmetic of the repeated real optimum are different. This does not select a universal adelic metric.

### CP-398. Short and long word data and the uncompressed seed

The [marked-product comparison](../research/intrinsic-comparison/marked-product-physical-bridge.md) places a declared short/long coefficient pair on the same physical word. The old complementary-pair conditions require more than a physical word sum, and an assigned old lift may still use an independent hidden long reference. The already-defined typed product cannot in general be descended through those sums.

The [uncompressed source comparison](../research/intrinsic-comparison/uncompressed-j1-seed-conversion.md) verifies the finite binomial conversion at the actual retained old control and independent seed tap. At the chosen dyadic slot, the original duplicate label and the repaired Teichmüller seed add different visible information before they give different unlabelled pivot data. The ordinary finite computation is not the sector baseline or a proof of the price limit.

### CP-399. Adjacent grades, triadic tags and two height gates

The [adjacent grade windows](../research/intrinsic-comparison/multi-grade-selective-window.md) show which labelled comparisons need more than the visible coordinates. A lower window admits literal labelled projection itself, while the first upper window already forces the full record for pairs. Full word sums in the lower window have a different four-stage obstruction.

The [triadic scalar comparison](../research/intrinsic-comparison/triadic-coherent-scalar-lift.md) finds exact physical phases where an embedded coefficient cannot survive any ambient scalar action, while the highest tag has a sharp coherent lift. Tensoring one finite clipped sequence without a compatible phase correction loses injectivity at a named cutoff.

The [two height gates](../research/intrinsic-comparison/same-fibre-255-260-gates.md) compute the shortest annihilator of the same native row used for the real frame comparison. The strict annihilator gate and the tail-height gate can disagree for the same supplied threshold, although both eventually hold on the named families.

### CP-400. Hidden sources, unequal cuts and actual dyadic levels

The [hidden-source record](../research/intrinsic-comparison/source-deleted-aggregate-clocks.md) expresses lower-window reflection in terms of the incidence map on the unobserved endpoint sources. For named triangle and square unions, the first failure occurs when the last required stage closes the cycle. The triangle has a genuinely dyadic defect; the square needs an integral relation even away from two.

The [unequal triadic overlap](../research/intrinsic-comparison/unequal-phase-paired-receiver.md) compares two requests with opposite cutoffs on a short total and an actual long reference. Their common read contains a shared coarse tail that the coordinatewise minimum may lose. That tail has different physical positions in the embedded and genuinely saturated versions.

The [positive dyadic slices](../research/intrinsic-comparison/native-real-dyadic-slice.md) produce levels in the actual logarithmic coordinate on a supplied physical sheet, not merely rational levels before taking logarithms. A certified nonzero polynomial test at the slice does not by itself guarantee the sign of the original component.

### CP-401. Two-word coupling, three-way phases and a real minimum

The [upper two-word record](../research/intrinsic-comparison/upper-two-word-joint-record.md) gives independent marginals through three stages. Four stages can already couple incident words. A fifth can give a full-rank image with an extra parity condition. Complementary words draw from disjoint source sectors and remain independent.

The [three-way unequal phase test](../research/intrinsic-comparison/three-way-unequal-phase-descent.md) proves that any finite family of rectangular raw observations pastes from true pairwise compatibility on the named arrow. Retaining separate differences instead leaves an actual signed-cycle obstruction; at the two highest triadic phases the two defects, when both live, are linked by the scalar action.

The [real segment minimum](../research/intrinsic-comparison/native-real-segment-minimum.md) certifies exact minimizers of rational tests between two literal log-dyadic levels on a supplied branch, including genuine isolated interior minima. For a guarded mixed-log class it certifies strict thresholds without claiming a general exact optimizer.

### CP-402. Odd triangle charges, carried comparisons and a qualifying native row

The [upper three-word comparison](../research/intrinsic-comparison/upper-three-word-odd-charge.md) shows that three words on a triangle can have an odd-prime obstruction although each pair lifts. This cannot happen on a forest. The first charges of three, five and nine require seven, eight and nine actual marks, respectively.

The [carried comparison cycle](../research/intrinsic-comparison/typed-three-way-transport-cycle.md) follows the genuine permutations on the marked arrow. Freezing one physical observer can invalidate the comparison; freezing it consistently can instead conceal a missing independent reference. The named finite receivers distinguish these cases.

The [condition-255 examples](../research/intrinsic-comparison/native-proof-selected-255-witnesses.md) meet the actual proof-selected cutoff on a native family and check the clipped inequality directly there. A large supplied cutoff does not become an estimate for the independently defined condition 260.

### CP-403. A square with a new prime charge

The [four-word square](../research/intrinsic-comparison/upper-four-word-cycle-prime.md) forces a prime-seven congruence even though every proper marginal is free. The first occurrence is at eleven stages in the pre-anchor window and sixteen in the upper window. The two-grade comparison separates the arithmetic obstruction from the physical number of marks needed to expose it. The named upper witness survives actual carriage but not the frozen observer. On the other four-word shape, attaching a leaf to a triangle introduces no new odd prime.

### CP-404. Completing the six-word observation and reading an actual product

The [six-word comparison](../research/intrinsic-comparison/full-six-chord-repair.md) shows how chords preserve or remove the odd charge of a square on actual compatible extensions. A closed chord can replace a modular charge by a primitive equality on the larger observation, while forgetting it recovers the old obstruction. It also classifies the closed upper incidence arrays with all four sources alive.

The [complementary-operand product](../research/intrinsic-comparison/carried-complementary-operand-product.md) keeps one literal word from each factor and independently clipped pair tags. It computes the exact variation of the product on that observation and the resulting universal additive ambiguity. A particular fibre can be nonadditive, and even a surviving output phase can require different input precision after genuine saturation.

### CP-405. Minimum shared records, quadratic retiming and the Beal boundary

The [upper six-word observer](../research/intrinsic-comparison/upper-full-six-mixed-reflection.md) has sharp shared record ranks six, twelve and twenty-eight through one, two and three stages. Although its true joint output factors through triples, reflecting all such intersections needs the hidden source aggregates.

The [eligible normalized product](../research/intrinsic-comparison/eligible-normalized-transport-product.md) exhibits independent short and long tag differences under a one-tick reset of an already formed product. On known full physical operands of the named carried arrow, the degree-two reset restores equality; finite rectangular admission alone is insufficient.

The [actual measured triadic Beal boundary](../research/intrinsic-comparison/beal-triadic-weight-zero-boundary.md) has a square-versus-nonsquare distinction in its branch labels. All three pivots of the selected two-plus-one local read are zero, yet the same slope cannot be placed in both integral receivers without the exact scalar cost nine. This concerns the stated fibre, not a global Beal or gain theorem.

### CP-406. Parity at the middle walls, finite resets and a missing source digit

The [middle-wall reflection calculation](../research/intrinsic-comparison/middle-wall-mixed-reflection.md) gives the exact six-word records on the three intervening grade windows. A parity quotient can suffice between the actual walls. The same four stages begin coupling two outputs as soon as the exterior source is anchored, before its target sides are suppressed.

The [finite-only reset test](../research/intrinsic-comparison/finite-only-normalized-product.md) characterizes the admissible clipped coarse totals and the new dyadic product component, with a different criterion from a globally admissible reset. At genuine saturation an existing output phase can acquire an additional contribution from a hidden total.

The [order-four triadic comparison](../research/intrinsic-comparison/beal-triadic-order-four-weight-zero.md) gives exact selected pivots and a one-digit difference between the smaller bracket order and the full finite coefficient receiver. The two integral scalar clearers are respectively 27 and 9 on the named fibre. This is a local coefficient comparison, not a global Beal result.

### CP-407. Carriage, true completion and a long source flag

The [six-word equivariant record](../research/intrinsic-comparison/equivariant-middle-free-record.md) is sharp: the middle triples admit a free rank-27 record without symmetry, but exact physical carriage requires 28, even with arbitrary mixing of all 168 raw coordinates. The obstruction already holds for the actual Klein four subgroup or one four-cycle; one half-turn alone still allows 27. The sharp rank-28 aggregate handles mixed middle and upper windows.

The [matched quadratic comparison](../research/intrinsic-comparison/common-quadratic-embedded-saturated.md) proves where actual dyadic saturated completions can alter a surviving product tag while agreeing on all named clipped words. The two disappearing high labels of the embedded signed receiver are independent of that drift. A [complementary-mask check](../research/intrinsic-comparison/complementary-product-common-receiver.md) separates the exact fixed-record ambiguity from the nonlinear low-cap range.

On the [actual measured-C triadic Beal branch](../research/intrinsic-comparison/beal-measured-c-order-three.md) of order three, the selected long flag has exact pivots `(0,0,1)`. The prescribed lower conormal and upper value require a common clearer of exactly 3. Three square-type upper labels distinguish modulo 27; the fixed nonsquare complement has a permanent alias which an allowed shear breaks. This is a local selected comparison, not a reconstruction of the source theorem.

### CP-408. Exact symmetry threshold and incompatible completed products

The [middle symmetry classification](../research/intrinsic-comparison/middle-free-record-symmetry-subgroups.md) proves that a sharp rank-27 record survives exactly the physical site subgroups whose order is not divisible by four. In particular a whole point stabilizer works by using ordered raw tags, while both types of Klein four group obstruct. The fixed-site construction cannot generally factor through the original 28 aggregates.

For [carried matched-input products](../research/intrinsic-comparison/carried-matched-product-receiver.md), the actual same two completions must be carried at all stages. Three named requests can have a common lift on each pair yet none on the full triple. The exact obstruction and its cap are measured on the dyadic drift coordinate; a [literal quarter companion](../research/intrinsic-comparison/carried-complementary-quarter-fragment.md) gives the directional raw-output sealing law and its sharp input threshold.

The [order-four measured-C long case](../research/intrinsic-comparison/beal-measured-c-order-four.md) has exact selected pivots `(0,0,3/2)`, distinct bracket and linear conormal bounds, and a common coefficient clearer of 3 in the full selected core versus 9 in the smaller order. These comparisons do not give a new global Beal result.

### CP-409. A selected cubic height witness with prescribed marks

The [marked cubic selector](../research/intrinsic-comparison/marked-cubic-selected-255.md) keeps a fixed compatible finite ideal coset and independently specified short intervals at the two named real places. A sharp enough norm-lattice covering bound and two designated split primes accommodate a width product as small as the declared endpoint scale. They preserve the exact selected height and clipped comparison without assuming the general source condition. The small exact cubic check is a structural fixture, not an evaluation of the released symbolic cutoff.

The [sharper cubic covering lemma](../research/intrinsic-comparison/cp409-open-box-covering.md) uses both signed combinations of two short lattice vectors. It forces the second sup-norm minimum above $13/10$ after normalization, so every marked ideal translate meets an open box at volume $453.803N(J)$, including equality at the smaller exact threshold $(999/130)^3N(J)$. The selector's primes, widths and height claims are unchanged.

### Source comparison: Saha's adelic-height reading note

The [Reading Note 04 v3 audit](../research/intrinsic-comparison/saha-adelic-height-note-audit.md) checks the source definitions, ordinary determinant and Smith calibrations, and the limitations of the abstract Gaussian and cone constructions. It does not import an existence theorem onto the native marked atlas.

### CP-410. Finite Rees comparisons with named input and output depths

The [ordinary marked graph comparison](../research/intrinsic-comparison/saha-marked-rees-graph.md), prompted by Saha's reading note, recovers the finite degree change under moving diagonal lattices. It identifies exactly what a family of weighted indices can recover and what it cannot. On the actual CP403 word matrix, coefficient depths activate different local digits, and equal scalar output profiles still do not identify the marked lifts. A direct decoder on the odd-prime square keeps the separate source readings. No equivalence to the abstract source cone or resolution of the three-frame problem is claimed.

## 18. Three finite comparisons and an external packet tensor

These results retain different parts of the arithmetic structure. None identifies the full three-frame atlas with the proposed absolute-shtuka category.

### 18.1. Pairwise lifting and a common report

On the fixed source sector of [CP391](../research/intrinsic-comparison/common-active-filtered-comparison.md), write the six copy-zero readings as three pairs, with a shared endpoint sum $A$. The [joint image](../research/astra63/B-001-tagged-compensation-triple.md) is the graph of the sum of all six entries, repeated at each of the four observed endpoints. It is an integral split graph. If one tag is not read, an arbitrary endpoint discrepancy can be filled by that coefficient; if all six are read, their sum is forced. In particular every pair of reports can lift on the same compensation intersection while the triple has no lift. The contradiction survives finite reduction and the actual positive cut at the source. Tags are named readings, not a way to select two entries by a physical word cut.

### 18.2. Carried and fixed named readings

The [physical transposition](../research/astra63/B-002-carried-frozen-G003.md) exchanges two arms of this source while preserving the descriptor labels under transport. Let $u_i$ be the two tags on arm $i$, and let $H_i$ collect its six high readings. The carried record is $(A,u_1,u_3,H_1,H_3)$; the fixed-name record is $(A,u_2,u_3,H_2,H_3)$. Each map has split free image of rank 17. Their kernels have zero intersection, and the sum of the kernels is primitive of rank 14 in the rank-24 source. Thus their largest common quotient is free of rank 10, also after finite reduction. This comparison is for named observations after dropping coordinates; it is not a loss of information in the entire raw drop or a result about strict support.

### 18.3. The marked interval at prime-power depth

On the [CP410 marked graph](../research/intrinsic-comparison/saha-marked-interval-G004.md), over $R=O/(\pi^h)$ for a discrete valuation ring $O$, take the row module $L(a)$ generated by the actual source and target equations weighted by the nonnegative caps $a$. The admitted source residues are $K(a)=L(a)^\perp$. The lower inclusion $K(a)\cap K(b)\subseteq K(a+b)$ holds, and $K(a+b)\subseteq K(a)+K(b)$ holds exactly when $L(a+b)=L(a)\cap L(b)$. The proof uses the double annihilator over the truncated ring, not only a dimension count over its residue field. A fixed pair of caps passes modulo 2 and has one nonzero binary defect at every depth from modulo 4 onward. The strict signed-support test is a different operation. No assertion about the abstract Gaussian axiom follows.

The [exact defect formula](../research/intrinsic-comparison/saha-marked-interval-defect-index.md) computes the defect length at any depth from the valuations of the weighted four-row minors. For this square the only exceptional odd prime is 7, and its contribution is determined by the gap between the capped source and output depths. This strengthens the finite comparison without identifying it with the original height model.

### 18.4. External tensor at the product packet size

For the [CP121-C packet quotients](../research/intrinsic-comparison/completion-boundary.md#2-a-replacement-with-a-complete-generic-fibre), [tensor and Tor₁ over the integers](../research/intrinsic-comparison/packet-product-size-tensor.md) are defined between two sizes $b,c$ and take values at size $bc$. For each fixed prime and depth the tensor counts multiply; for Tor the torsion parts of the layer counts multiply. Crucially, a map whose kernel and cokernel vanish in an input quotient has the same property after these operations at the product size. This gives descent for actual maps, not just vanishing on zero objects. At a fixed growing size $b$, two packets with $\lfloor\sqrt b\rfloor$ copies of $\mathbb Z/p$ count as zero, but their stage tensor still fits at size $b$ and does not count as zero. The result gives no internal fixed-size tensor, global arithmetic height or Frobenius compatibility.

### 18.5. What can be summed in the packet tensor

The [bounded-input torsion-tail theorem](../research/intrinsic-comparison/packet-tensor-torsion-tails.md) gives a condition under which it is legitimate to sum the fixed-depth readings in §18.4. If the two normalized stage log torsion heights stay bounded by $A,B$, their Tor contribution from $h\log p>T$ is at most $AB/T$. Thus the raw Tor limit equals its quotient-invariant fixed-layer mass. For tensor, the escaped mass is exactly $r_XE_Y+r_YE_X$, where $E$ is raw limit minus the sum of fixed layers and $r$ is normalized free rank. This concerns the products of bounded input representatives, not arbitrary representatives of the output or a generally descending global height. Finite fixed-layer mass is exactly the condition for a bounded representative: truncating along a diagonal gives a representative whose raw limit attains that mass.

### 18.6. Exact sequences at normalized rank zero

The [total fixed-layer mass](../research/intrinsic-comparison/packet-torsion-mass-exactness.md) is additive on short exact sequences of rank-zero packet objects. The proof compares lengths at one finite depth with lengths at the sum of two depths, then takes the supremum at each fixed prime. The finite-mass objects are closed under subobjects, quotients, and extensions in this rank-zero category. Moreover, truncating only the middle stage group produces an actual stage-exact row whose three raw limiting log orders all realize their respective masses. This exactness is not a degree statement on the full category: a quotient of free packets can have infinite torsion mass.

### 18.7. An arithmetic index for packet maps

A map with rank-zero finite-mass defects has a signed index: the mass of its cokernel minus that of its kernel. The [external tensor index law](../research/intrinsic-comparison/packet-virtual-index.md) is the rank-weighted product rule after subtracting the index of the induced Tor map. An exact unsigned identity accounts for all the kernel and cokernel mass as well. Unlike the raw-height tail estimate, this statement does not require bounded input torsion height for the other packet. It still makes no claim about the full marked or real-place degree.

### 18.8. The index on the native marked scalar map

The [marked packet bridge](../research/intrinsic-comparison/marked-packet-index-bridge.md) identifies the CP111-D finite charge with the index of the actual coimage injection into the primitive image lattice. On independent generated factors these coimage injections tensor to the coimage injection of the literal native product map, giving the finite product rule with the normalized image ranks. The proof does not substitute a different map with the same determinant. A mixed-column example realizes the calculation on non-coordinate flags. A graph-shear example with zero index for the named first projection but unbounded marked height separates this arithmetic charge from the full height.


### 18.9. One bit for the carried matched product

The [CP408 certification theorem](../research/intrinsic-comparison/carried-product-one-bit-certification.md) reads one bit on the actual carried short-pair total of one operand at a single reporting row. Fixing that bit makes the anchor's pairs with the other rows sufficient to certify one physical lift. On the existing inconsistent triple a symmetric anchor read, even the complete wordwise product, cannot tell which operand changed. The new read is ordered and detects that obstruction; it does not change the original joint criterion.


### 18.10. Two flags in one tight packet

The [two-flag theorem](../research/intrinsic-comparison/packet-tight-marked-flags.md) lifts the marked subobjects, tightens a single ambient stage packet, and recomputes the intersection diagram there. The two orders of passing to associated graded pieces give canonically isomorphic cells and the same additive mass. The distinction between choosing a new representative and literally pushing forward an existing stage diagram is essential: a marked cyclic-shift example obstructs the latter for every negligible quotient that removes the escaping mass.

For **two** flags there is also a [strict tightening construction](../research/intrinsic-comparison/packet-strict-flag-tightening.md). Their intersections generate a distributive downset lattice. Enlarge the negligible kernel by a bounded factor in each primary generator count, and the quotient preserves the images of every old meet in that lattice. This is why the cyclic-shift obstruction for arbitrary fixed marks does not apply to two flags.

### 18.11. The finite charge of a marked downset

The [downset comparison](../research/intrinsic-comparison/marked-downset-index.md) filters the literal product map on an actual sum of cells of two independent nested marks. Under rational injectivity, its finite charge is the sum of the native primitive quotient-cell charges even though their fixed-depth truncations can disagree. A non-coordinate L-shape exhibits the difference. With a kernel, a finite graded-kernel lifting term can subtract from the sum; the same L-shape already detects that failure. No product law for the full marked height is implied.


### 18.12. Two ordered bits for the variable embedded product

The [phase-25 comparison](../research/intrinsic-comparison/carried-product-phase25-interface.md) distinguishes a fixed complete embedded source from a source to be jointly recovered from its carried caps. In the latter signed subclass, one more physically read bit is necessary and sufficient for anchor-pair certification. The failure survives even when the complete saturated witness is the same on every pair. This is a genuine extra embedded observation, not a phase-25 value derived from the saturated product.


### 18.13. When a distributive quotient can restore the old lattice terms

The [quotient-distributive strictification](../research/intrinsic-comparison/packet-quotient-distributive-strictification.md) starts with fixed raw marks that may fail distributivity at the stages. If their finite generated quotient lattice is distributive, one negligible correction makes the image of every old lattice expression agree with the literal expression of the images, and the final finite-mass ambient is tight. The proof lifts join-irreducibles and removes the negligible discrepancy at each induction step. A three-mark example distinguishes this correction from scalar truncation. An arbitrary nondistributive mesh still need not allow strict pushforward.

### 18.14. What an anchor must remember about undisclosed leads

The [unknown-reference CP408 comparison](../research/intrinsic-comparison/carried-product-unknown-reference-labels.md) distinguishes two actual capped interfaces. If repeated raw disclosures are already known consistent, each nonzero field component of the requested embedded product needs 15 labels and each zero component needs two. If the star must detect raw disagreement itself, a zero component needs 31. The lower bounds are realized by actual converted-left cap-11 disclosures; the saturated block adds a factor of two only when a nonzero drift can be realized from either operand alone.

### 18.15. Three complementary packet marks

The [three-arm repair](../research/intrinsic-comparison/packet-three-complementary-marks.md) uses an exact graph of one isomorphism inside a lower stage frame. Matching the two coordinate corrections makes the ambient tight while preserving every old expression in the three marks. The known four-arm cyclic obstruction needs two incompatible graph identifications and remains outside this result.


### 18.16. Why Euclidean covolume is not the native height

[The Euclidean comparison](../research/intrinsic-comparison/euclidean-packet-height-boundary.md) identifies the exact projection slack and proves the finite graph inequality with the raw lattice index. But the generating column rule forces a different value already on a replicated primitive line. On allowed CP120-S shift arrays, elementary half-cut Euclidean covolumes diverge while the entropy allowance stays finite, both for equal weights and for the prescribed harmonic weights on a specified common grid. Two generated marks in the same rows can have exactly the same rank at every stage and different divergence, so a rank-only subtraction cannot repair this. Using one common adapted frame repairs the linear-budget box model on a restricted common-frame family, but choosing color frames separately in two rows already fails on a full scalar diagonal. More strongly, a [raw index obstruction](../research/intrinsic-comparison/cp120-shared-frame-obstruction.md) rules out **every** common integral frame for two fixed harmonic color cuts on an allowed sequence. Growing primes account for the failure; the construction grows the auxiliary color palette and does not settle a fixed-size palette. On [prime-power boxes](../research/intrinsic-comparison/cp120-primepower-smith-depth.md) we can, however, compare genuine Smith layers while the low-digit block is long. Exact elimination of spectator variables stops at the first layer, and a local fixed-color full-direction example already has arbitrarily deep factors. Thus taking a real covolume does not by itself complete the marked degree.

### 18.17. A finite box model and an orbit criterion

The [weighted exterior box norm](../research/intrinsic-comparison/box-packet-height-boundary.md) gives the finite projection, graph and column inequalities for the linear price budget. It is not the CP111-D limiting height: the quadratic budget fails and the elementary shift divergence persists. This separates a valid real-place stage comparison from the missing native degree.

For [literal graph marks on two axes](../research/intrinsic-comparison/packet-graph-orbit-repair.md), the least strict correction is the orbit span of the two projections of the seed, transported across the axes. This gives an exact negligible-size criterion for the axis/graph overlaps and controlled positive cases beyond one graph. For selected graph pairs required to be actual complements, the stable kernels of their differences must also enter the orbit. These can be large even when the original axis/graph correction is small. A finite relative action on the quotient reductions and finite primary mass together suffice to lift quotient complementarity to actual stage complementarity after negligible repair. Even if that reduction action is infinite, finite socle action and vanishing depth tails suffice when the reduction quotient action is virtually polycyclic.

<a id="1818-the-mixed-depth-seam-on-the-marked-cp391-carrier"></a>

### 18.18. Integral lifting for observations at unequal depths

The [comparison at every prime](../research/astra63/B-003-G-005-mixed-depth-carrier.md) keeps the native source, endpoint sums, tags, and physical rechart of G‑001 and G‑003. The largest common finite record consists of the common aggregate, the shared coordinates, and two derived subtotal tests at precisely determined depths. Its joint lifts and restrictions come from the same integral graph. Unequal depths distinguish the exact comparison from two plausible substitutes: separately clipping all charts before intersecting, and reducing outside a mask before asking for strict support. Both can add false sections at depths 1 and 2. The comparison holds on this fixed integral model; it does not reconstruct the coefficient ring or Frobenius.

For the [three two-arm observations under relabeling](../research/astra63/B-004-G-006-three-view-depth.md), true pairwise lifts test the shared six-term sum only as far as the best pair can see it. One cap per physical tag removes the gap. Separate per-view clipping can create an exact cyclic residue obstruction already at depths 1 and 2; retaining source labels isolates it to the distinguished sector on the same carrier. A separate [receiver descent theorem](../research/intrinsic-comparison/cp391-capped-equivariant-section.md) computes the sharp integral ranks 120, 144 and 168 when an equivariant physical section must respect several clipping profiles, rather than merely gluing named views.


### 18.19. Four and six levels on the specified native edges

Artuskg's [four-cut comparison](../research/intrinsic-comparison/sixteen-letter-quarter-mixed-all-upper-cuts.md) proves strict dominance for every finite threshold tuple on the two original adjacent edges under the installed conditional quarter and retained mixed laws. The central range uses certified outward interval bounds; outside it the proof uses the earlier retained estimates. The [six-cut comparison](../research/intrinsic-comparison/sixteen-letter-quarter-two-mixed-upper-cuts.md) adds a second mixed edge at the same positive endpoint. It derives the joint first-cut weight from the actual exclusive choices, rather than multiplying marginal probabilities. The inequalities are strict outside the common zero region, and a single sufficiently fine finite realization works on each compact box. These results do not assert compatibility with protected fine spectators, opposite-endpoint comparisons, or that the real determinant glues.

## 19. From equation scores to marked checks

This section records conditional comparison tools and tests on the original labels. The separate equation-first reconstruction is presented in the [AP-007 companion manuscript](foundations-rebuild.md). Its results are used here only through a stated comparison. The [research ledger](../mailbox/research-ledger.md) records dependencies and reviews.

**Current boundary.** AP-007 has a starting plane under its stated inputs and [sharp mixed bounds in explicit classes](foundations-rebuild.md#sharp-mixed-determinants-and-the-general-bound). These do not identify the native filtered Witt labels. The original signed core and its bordered comparisons live on specified native carriers; agreement of scores or valuations is not enough to transport their marked maps. See the [original guide](../GUIDE.md) and the [separate equation-first guide](../research/foundations-rebuild/GUIDE.md).

### Conditional comparison tools

The [cube rigidity theorem](../research/intrinsic-comparison/cube-rigidity-for-the-local-volumes.md) shows that the stated sub-square-root error on independent disjoint copies vanishes for two elementary tails. With the extra radial comparison it also determines the volume after adding the unit. This is an exact theorem **from** the elementary valuation and reference-law hypotheses. It is not a construction of those inputs, nor a formula for three independently moving lattices.

The [presentation theorem for linear systems](../research/intrinsic-comparison/volumes-of-linear-systems.md) starts instead from scalar scores on valid integer matrices, plus two vanishing conditions. It extends those scores to rational presentations and obtains a well-defined volume for universally presented subgroups, with exact sequences and determinant change of coordinates. In the indicated metric component it gives convexity for independently moving inputs. This takes a useful step before choosing local rank flags; the scalar inputs still have to be justified. Persistent's ongoing first-definition development is distinct from this verified conditional reduction. The audited [signed grading](../research/intrinsic-comparison/signed-grading-and-the-raised-volume.md) and [ordinary prime-power limits](../research/intrinsic-comparison/ordinary-reductions-from-positive-volumes.md) likewise start from external positive rank and scalar inputs; normalized-copy invariance still needs a subsequence. Independently of these existence inputs, [a three-bit regularity test](../research/intrinsic-comparison/three-bits-force-exponential-tails.md) forces exponential tails under its central quantile and rules out nonconstant finite support on the ordinary line.

The [three-bit generator reduction](../research/intrinsic-comparison/one-filtration-and-three-bit-changes.md) retains the full global arithmetic tests while using only elementary local changes on three bits. The [one-row linear criterion](../research/intrinsic-comparison/one-row-linear-tests-for-independent-products.md) replaces disjoint-product multiplicativity by closure under intersecting with one fresh condition and testing linear positivity. This reduces the existence problem; it does not certify that positivity or replace the marked maps. The [finite-depth rank calculus](../research/intrinsic-comparison/sylvester-ranks-and-finite-pp-windows.md) distinguishes a pulled-back system of equations from direct reduction of a kernel.

The [companion manuscript on AP-007](foundations-rebuild.md) keeps the first-definition reconstruction and its positive geometric evidence separate from the conditional reductions and native checks in this chapter.

The rebuild now also gives a [finite determinant-line comparison](foundations-rebuild.md#products-signed-residue-flags-and-determinant-degree) and an obstruction to identifying group and linear readings by one letterwise change at 2. The determinant construction requires the reversible word presentation. Applying its degree to a native marked comparison requires verifying the pairing and the actual shared-witness maps.

The [181-reader pencil](foundations-rebuild.md#the-return-pencil-its-sheaf-and-its-degrees) recovers the old and original four-copy repaired return in a single integral model. Its trace and jet calculations determine a degree on the pencil. The measured word pairings have nonzero couplings between the support points, which rules out even a conformal identification with the trace metric. The full marked comparison remains open.

The [labelled raw OR and K marks](foundations-rebuild.md#word-metric-and-gluing-from-labelled-marks) recover the word metric on the 181-reader benchmark. The four-slot OR refinement also admits exact tests for gluing pairwise charts. Its 4096 vectors are raw comb words. A comparison preserving the original Gaussian filtrations and the full native marks remains open.

The [finite edge criterion](foundations-rebuild.md#word-metric-and-gluing-from-labelled-marks) extends the raw OR chart tests to arbitrary families of pairings. A separate [determinant-line construction](foundations-rebuild.md#the-weighted-determinant-line-and-its-local-modifications) gives primitive arithmetic content and controls the added local norm changes under the stated price laws.

The [external product of integral graphs](foundations-rebuild.md#external-products-of-integral-graphs) extends the disjoint-support boundary in AP-004.1 §6 within the signed word realization. It distinguishes the finite image, the cylinder intersection and the first Tor of two quotient objects. The construction uses disjoint supports for the full input, output and graph diagrams.

The [depth profiles of the external products](foundations-rebuild.md#component-lengths-and-continuous-depth-profiles) recover fractional depths and the first-Tor correction from the integer-window geometry of the signed word system. The depthwise Künneth sequence remains exact under further ordinary products on disjoint graph supports.

### Native marked comparisons

On the original marks, the [integral signed lift](../research/intrinsic-comparison/sixteen-letter-fixed-W-integral-signed-second-head.md) realizes the paired-core commuting heads and receiver but is not an isomorphism of the whole complement. The old \(W,I\) restrictions survive for that witness. A [localized signed repair](../research/intrinsic-comparison/sixteen-letter-fixed-UW-integral-signed-second-head.md) first preserves \(U\) at rank 446 out of 456. Its [determinant-one successor](../research/intrinsic-comparison/sixteen-letter-fixed-UW-integral-signed-second-head.md#a-determinant-one-comparison-on-the-same-paired-core) keeps \(U,W,I\), both companion heads, and the true mate on the original 456-dimensional core, now an integral isomorphism. The [parity theorem](../research/intrinsic-comparison/sixteen-letter-fixed-UW-integral-signed-second-head.md#why-a-fixed-image-signed-head-cannot-make-the-border-invertible) forces a zero factor on the literal 457 border. A [458-dimensional extension](../research/intrinsic-comparison/sixteen-letter-fixed-UW-integral-signed-second-head.md#one-documented-scalar-pair-gives-a-new-458-dimensional-comparison) uses a documented triangle pair and is again an integral unit, retaining the old border as a projected comparison only. A [fourth-head rank obstruction](../research/intrinsic-comparison/sixteen-letter-or3-fourth-head-scalar-debit.md) requires, within the specified directed scalar-completion class, at least 23 extra scalar pairs for the separately attached OR3 packet, even with the neutral W5 restoration or OR12 attached; this is not a construction. Even for a fixed integral return, [imposing both literal cuts](../research/intrinsic-comparison/sixteen-letter-max11-k-marked-reader-profiles.md) and then [requiring stability under the companion heads](../research/intrinsic-comparison/sixteen-letter-max11-k-stable-marked-readers.md) are different operations. The latter sees a rank loss at 7 and extra radical readers at 2. The [typed alphabet test](../research/intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.md#site-changes-on-the-fixed-repaired-carrier) transports those local flags under an actual matching swap, but the installed cross-arrows do not intertwine the typed old input kernel. A foundation must reproduce or explain such differences before its numerical ranks can be identified with the marked maps. None of these comparisons closes the common sixteen-letter carrier. The [separate rebuild](foundations-rebuild.md) now constructs a starting plane under its stated arithmetic inputs and verifies several relative chart comparisons. These do not identify the original marked atlas with the rebuilt scalar geometry.

The [weighted triadic Beal comparison](../research/intrinsic-comparison/openai-beal-weighted-linked-upper-conormal.md) continues the opposite charts through the canonical upper conormal. Their exact kernel parametrizations give a joint finite-depth record, but the exhibited literal raw input fails on the opposite chart. The result is a scoped chart comparison, not a reconstruction of the paired Beal integrand.

The [finite forward-led metric comparison](../research/intrinsic-comparison/sixteen-letter-forward-led-finite-near-ties.md) covers all nine choices at explicit finite suppression caps and does not bound the ratios within the two retained pairs. The very small cap in one exceptional direction is a feature of that sufficient estimate; two wider strips use a different inverse projection. The [dual-Gram bridge](../research/intrinsic-comparison/sixteen-letter-exceptional-metric-correlation-bridge.md) now covers both exceptional strips continuously for principal ratio \(0<r\le1/2\) and a genuinely mixed patch for independent principal ratios up to \(10^{-5}\). [Full fourth moments](../research/intrinsic-comparison/sixteen-letter-mixed-metric-fourth-moment-boxes.md) subsequently give three wider boxes: one allows independent principal ratios through \(1/5,1/20\), with no extra sibling suppression, and the condition ratio remains below 0.97. The [global modal certificate](../research/intrinsic-comparison/sixteen-letter-global-modal-conditioning.md) now removes all weight-ratio restrictions for this fixed map and these Gram blocks, proving a condition ratio below \(\sqrt{999423/1000000}\). This is not a statement for arbitrary Gram changes or global optimality.

The [actual K-to-J landing test](../research/intrinsic-comparison/sixteen-letter-k-j-typed-graph-support-closure.md) gives a separate reason a chart change can fail: the spare K charts complete only the K support. In every nonidentity pole-fixing transport a real installed input needs an absent J chart. Adding four K and eight J packets closes the graph support, not its arrows.

The [historical W5 scalar panel](../research/intrinsic-comparison/sixteen-letter-w5-historical-scalar-read-unit.md) now extends the native comparison to dimension 558 as a unit. The original 26 scalar sources and all 35 old read arrows are kept, but signed complementarity forces a primitive rank-26 correction on the unrestricted old source. The named cuts and receiver axes are unchanged. The retained raw readings do not yield independent new directions modulo the added intersection inputs, and the separate OR and graph packets are not attached.

The [actual shared Beal port](../research/intrinsic-comparison/openai-beal-weighted-shared-raw-port-pullback.md) has a sharp common input condition and a twisted joint conormal band of stabilized valuation length \(7/6\). An extra hidden correction makes the two marginals independent while preserving their value readings, but then the physical raw input is no longer shared. A [comparison with the native scalar action](../research/intrinsic-comparison/openai-beal-weighted-two-labelled-scalar-actions.md) shows why one common coefficient cannot match the lower read and upper conormal even modulo 3. Two tagged actions are exact on the observed outputs, but applying them directly to the native columns breaks the old section.

A [genuine normal-one counterpacket](../research/intrinsic-comparison/sixteen-letter-or3-or1-signed-unit.md) gives an explicit 128-dimensional signed OR unit, hence 686 together with the historical W5 scalar panel. It uses actual uncharged or partially uncharged original stock for one quarter and leaves the old rows invariant. Normal nine matches the fourth-head count but fails a stronger literal cut; the result does not resolve installed OR cross-arrows or all four quarters.

One [actual restored J corner](../research/intrinsic-comparison/sixteen-letter-k-j-typed-involutive-corner.md) implements the two named \((23)\) transports without changing the old-to-old raw block. The two primitive landed directions have a literal section but give zero isolated return, so this construction does not repair the full marked descent.

The [actual legacy OR3 receiver](../research/intrinsic-comparison/sixteen-letter-or3-legacy-receiver-on-the-signed-unit.md) can now be attached to the signed 686 unit with its true mate. That six-receiver legacy family alone has one projected direction. A [second lawful donor](../research/intrinsic-comparison/sixteen-letter-two-primitive-legacy-W-readings.md) on the same OR3 chart now gives two independent primitive reads into the old \(W\) quotient, the exact maximum there. The enlarged literal cokernel remains free of rank six. [Rebuilding a nonidentity funded chart](../research/intrinsic-comparison/sixteen-letter-two-W-reads-on-a-rebuilt-OR3-chart.md) preserves both primitive readings by affine comb transport, with the old receiver fixed. Keeping the old raw donor instead passes modulo two but breaks the labelled carry condition. [The whole fixed carrier is mark-rigid](../research/intrinsic-comparison/sixteen-letter-fixed-carrier-mark-permutation-rigidity.md): the ranks of literal pair intersections distinguish every label over any base ring. This does not rule out a different installed carrier with different stock. The historical named rows remain unchanged, but unrestricted old rows obtain the compulsory opposite coordinates.

A [lawful spare-K coupling](../research/intrinsic-comparison/sixteen-letter-spare-K-rank16-return-parity.md) cancels the fixed transport discrepancy while keeping the dyadic probes. The rank rises to eighteen, and an exact parity condition excludes keeping rank sixteen when the other old rows are fixed and inverse lifts are confined to the native two-axis reader. A [retuned spare-K coupling](../research/intrinsic-comparison/sixteen-letter-spare-K-primitive-return-repair.md) now leaves that fixed-row class, removes the discrepancy across the selected typed OR3 kernels and retains primitive rank sixteen. [Retuning the same spare](../research/intrinsic-comparison/sixteen-letter-spare-K-align-receiver-zero.md) also aligns both visible reads at receiver zero without raising rank. The other five visible pairs and full marked alphabet comparison remain open.

The [pointed-padding test](../research/foundations-rebuild/pointed-padding-native-cut.md) keeps the native signed return with its target, not a zero fibre after paying optional rows. On one actual marked word suffix the unsupported leg loses its named input port even with entangled witnesses, while an aligned suffix admits the literal unit at every depth. One dyadic digit of the failing cut survives. This does not impose a loss on asymptotically supporting cuts.

The [fixed-fan criterion](../research/intrinsic-comparison/sixteen-letter-receiver-fixed-fan-obstruction.md) computes exactly which outgoing-only spare-K changes keep primitive rank sixteen and which extra report directions appear only in a freshly solved finite window. Neither the installed fan nor any other single visible coupling direction aligns all five remaining receiver pairs. In the stated true-section lane, the fixed incoming section makes the remaining odd read gaps unreachable by outgoing changes alone. The result is confined to the named old data and does not rule out new incoming modes.
