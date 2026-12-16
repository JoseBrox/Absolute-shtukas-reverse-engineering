# 66. Arithmetic comparison on filtered Witt labels

15 December 2026 · F0.7a / F0.7b · [Integral objects](65-witt-frobenius.md) · [CP-109](../checkpoints/CP-109-adelic-bodies.md) · [Source guide](../references.md#cp-109)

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
