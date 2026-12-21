# A short guide to the new foundations

The original project starts with sixteen named words and tries to put all their readings into one arithmetic geometry. The new approach, called **AP-007**, reverses the order: give systems of equations a consistent numerical score, recover a geometry from those scores, and then ask whether it contains the original named objects. The last step matters. Two models can give the same numbers while disagreeing about which map sends one labelled input to another.

## Why call it geometry?

A **test point** is a place where we can act on its own part of the array. A **wire** between two points shares a bit: it allows 00 and 11, not 01 or 10. Its price defines the distance. Put one wire from A to B and another from B to C. At B, keep only equal bits and sum over that bit. The result is a wire from A to C. Separate wires’ prices add, and acting at B cannot raise the price. This is the [triangle inequality](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3284-L3293). Points at zero distance can be identified.

The inequality alone does not determine the price of sharing **one bit among three points**. If the three sides have length one, keeping just two copies of the shared bit shows a lower bound of 1, and building it from two wires shows an upper bound of 2. The [Euclidean planar price](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2444-L2460) is exactly 3/2. A starting plane supplies compatible prices like this, not just distances between pairs.

<details>
<summary>Optional example: same ranks, different prices</summary>

At that same triangle, put the three edge wires in **separate blocks**: in each block one pair shares a bit and the third vertex has a fixed label. Compare this with one label shared by all three vertices that can take five values. Splitting any vertex from the other two gives matrix rank $2+2+1=5$ for the three-block example, and rank 5 for the common label.

Their prices differ. Separate blocks combine by exponentiating at the triangle's scale $3/2$, adding, and taking the scaled logarithm again. Thus the first price is $1+\tfrac32\log_2 3\approx3.377$ bits; the common label costs $\tfrac32\log_2 5\approx3.483$ bits. Equal cut ranks are not enough to determine a placed price. This is the tensor example underlying [Ozawa's knot construction](https://hexagonmath.org/2612.04735v1), not a claim about the topology.

</details>

## 1. Start with equations, not with a space

Imagine two variables, $x$ and $y$. Require $x+y=0$, but read out only $x$. Over the rationals, every value of $x$ is possible: $y=-x$ supplies the missing variable. Add $y=0$ and the readout is forced to zero. The first readout has **rank** one (one independent direction); the second has rank zero. A variable you can choose to make the equations hold, without keeping it in the answer, is a **witness**.

Write $A$ for the rows of equations and $B$ for the rows we keep as outputs. The rebuild starts with a real score $J$ for a matrix whose columns carry labels (which input is being used) and shifts (where its reference level is set). It calls this score a **volume**, but it is not ordinary Euclidean volume or a count of solutions. It obeys rules such as additivity for separate systems and invariance under invertible changes of rows. The score for the readout with the constraint $A\mathbf x=0$ is computed by scoring the stacked rows $[A;B]$ and subtracting the score of $A$ alone (in the theorem’s full presentations). It is the same idea as subtracting the information already accounted for by the constraints. The theorem has to prove that a different presentation of the same readout gives the same answer.

## 2. Turn a change in score into a rank

Think of a **cut** as keeping what is still visible at a chosen threshold. Append a reference copy of each output direction and move all these copies through the threshold together. If a direction is already supplied by the system, the extra reference makes no marginal contribution there. An otherwise missing direction contributes at unit rate.

Here is the one-direction model. If the original direction has height $t$ and the reference has movable height $s$, the score is $\max(t,s)$. Its slope just to the left of $s$ is zero for $s\le t$ and one for $s>t$. So one minus that slope reads exactly whether the direction is present at the cut. In the actual theorem, with $m$ output directions, the rank is $m$ minus the left slope of the score after the reference columns are added.

A **window** is a finite interval between two reference levels. Work inside the interval, divide measured lengths by its width, and compare with a shifted or rescaled interval. The proof uses exact scaling and compatibility under taking restrictions and outputs to show that the recovered ranks do not depend on the chosen window. This is what lets one recover ranks of whole systems with witnesses, not just ranks of individual columns. It requires the stated score laws and regularity assumptions; arbitrary scores do not determine a geometry.

## 3. Read the arithmetic on the same labels

Rank over a field misses divisibility. Multiplication by $2$ on the integers has rational rank one, just like multiplication by $1$. But modulo $4$ its image is only $\{0,2\}$, and $2x=0$ has the hidden solutions $x=0,2$. Reduce those two solutions modulo $2$ and both become zero. Solve the equation afresh modulo $2$, and both residues are possible again. That is why the project keeps track of **prime-power depth**: depth $h$ at a prime $p$ means working modulo $p^h$, and solving again can differ from reducing solutions.

In the rebuild, the same labelled arrays used on the geometric side also supply the data for the scalar volumes at each prime. The geometric comparison uses real measurements; the prime measurements see divisibility. A shared array is stronger than finding a separate example at each prime. It still does not identify the original integral maps, which must preserve the named inputs, outputs, and their pairings, not just the scores.

## 4. What’s proved, and what would move the project forward?

- **Proved from the score laws:** the rank-recovery theorem. The project also has constructions of these scores using all words in the word arrays, rather than a balanced subset.
- **The starting plane is now constructed.** This is a flat two-dimensional configuration of test points. Earlier proofs took it as input to obtain compatible prime measurements and a rational matrix comparison. [Finite replacements](constructing-prices-by-finite-replacements.md) construct the prices, and a [disk limit](a-disk-from-four-arithmetic-prices.md) builds the plane from them. The proof still uses exact arithmetic comparison rules and an integral coefficient identity; it does not assume the released plane theorem. For other technical routes, see the [roadmap](PLAN.md).
- **On the original objects:** [the 456-dimensional comparison](an-independent-determinant-one-comparison-fixing-u-w-and-i.md) now matches all three sets of named outputs and has determinant one, so it is invertible over the integers. This construction is given the original labels, two companion maps, and the target readings. The next step is to derive those inputs from the scores rather than supplying them. [One exact test](a-held-signed-entry-as-a-free-integral-parameter.md) shows why this matters: every named linear test in the stated interface can agree while an unanchored reading varies. Naming one original source direction makes the difference visible. Separately, the [labelled OR3 bridge](a-labelled-bridge-at-two-and-seven.md) reproduces the different prime effects at 2 and 7 with its K/core boundary supplied. That benchmark does not identify its core with the original 456-dimensional model.

**Why matching the scores is not enough.** Two integral comparisons can agree on the specified outputs yet [differ on one signed reading](a-held-signed-entry-as-a-free-integral-parameter.md). The [original finite word labels](two-oriented-ports-from-the-original-finite-words.md) identify what to read, but even [the allowed word operations](fine-word-paths-do-not-select-the-held-reading.md) do not select its value. On the separate OR3/K test, [agreement pair by pair can fail around a cycle](different-receiver-overlaps-and-the-cycle-obstruction.md), and [testing one receiver at a deeper power of a prime](mixed-depth-sharing-between-rebuilt-or3-charts.md) can reveal a mismatch. Those are exact tests on specified finite charts, not a rule for every change of chart.

**Where the comparison is now sharp.** A *flag* here is the nested family of cuts of one score. When one end uses [two such flags](scalar-disintegration-from-residue-ranks.md), even with different recodings, the mixed determinant bound has no extra error. A wider class of [translation-compatible readings](reversing-quotient-flags-by-finite-duality.md) also has the sharp bound at the original odd-prime values. Neither statement gives the sharp bound for every mixed family at the original value at 2. [A new test at 2](residue-lifts-and-the-binary-exterior-algebra.md) changes the individual pieces of the tensor while keeping their reductions modulo 2 fixed. The resulting limit lies below both versions of the binary comparison. Bounding the loss for this common limit would suffice for the original comparison; that bound is still open.

**When a lattice determines a real volume.** Reversing a word map gives its transpose, so two word points pair by equality. On the line generated by the sum of two distinct word points, the generator pairs with itself to give 2. Its norm is $\sqrt 2$, and the index of the resulting lattice in the ordinary dual is 2. [The determinant-line construction](integral-relations-and-their-determinant-lines.md) extends this calculation to reversible finite systems with shared variables. Whether the degree descends to the measured limits remains open.

**What the curve keeps.** On the [181-reader example](the-integral-pencil-of-the-181-readers.md) the old return and its repair fit in one integral family. Its curve recovers the two maps and [gives a determinant degree](integral-jets-and-the-degree-of-a-comparison.md). The word metric also pairs the endpoint volume forms with each other. That pairing is nonzero, while the curve's trace metric makes it zero.

**Which labels recover the metric.** The [raw block marks](recovering-the-word-metric-from-the-marks.md) recover the 181-reader word metric and its nonzero endpoint pairing. A larger [four-slot model](the-three-pairings-and-the-dyadic-obstruction.md) has 4096 raw word vectors. Its three pairwise charts glue only when the edge order agrees and the relevant bits at 2 vanish.

**What the determinant measures.** Fix how often each column of a matrix may appear when selecting bases from many copies. [The resulting determinant line](the-determinant-line-at-fixed-column-multiplicities.md) has a primitive lattice at every prime and a limiting real norm. Its height [bounds the extra cost](prime-modifications-of-the-weighted-determinant-line.md) when the columns carry the stated geometric and prime measurements.

**Why the product needs a torsion term.** Modulo $p^2$ the multiples of $p$ meet in one digit and multiply to zero. The [derived product](derived-products-of-integral-relations.md) records the missing digit as first Tor of the quotient objects. This lets the geometry [track changes of integral model](lengths-and-indices-of-integral-products.md) on disjoint word positions.

**Reading between integer depths.** The cyclic quotient $O/p^nO$ contributes one direction below depth $n$. [Repeated products](recovering-the-local-laws-from-integral-products.md) recover the corresponding depth profile even when no cyclic decomposition is given. [Ordinary tensoring and first Tor](the-depth-of-the-torsion-correction.md) then use these profiles to track the surviving torsion.

**What the finite comparison now builds.** [The four coordinate poles](a-common-marked-or3-k-comparison-on-all-four-poles.md) share one signed comparison when the original boundary is supplied. [Six eligible links into that boundary](the-six-graph-landings-of-a-marked-or3-port.md) can now be solved from the marked equations and the prescribed graph-only support, without their coefficient table. We still need to derive which links to use, the rest of the boundary, and how the resulting marked maps follow from the rebuilt scores.

The new foundation is therefore a way to derive much of the geometry from fewer starting descriptions. It is not yet a replacement for the original construction or a proof of the project’s global number-theory goals.

**Next read:** [the original sixteen-word guide](../../GUIDE.md) for what the model must preserve; [the slope theorem](differentiating-homogeneous-volumes.md) for the proof; [the companion manuscript](../../manuscript/foundations-rebuild.md) for the mathematical story; [the roadmap](PLAN.md) for the remaining work.

**What the source comparison can tell us.** [Alpöge’s proof](alpoge-real-finite-compatibility-source-audit.md) bounds the total finite loss using a real charge for the same sequence of equations. That is not the same as recovering angles or lengths on the original word space. The native tests at 2 and 7 show why both kinds of information matter.

**One proposed real model is ruled out.** [The four-letter test](balancing-flags-in-finite-von-neumann-algebras.md) fails even if the cuts are projections in a finite operator algebra and their sizes are measured by a trace. Using a trace to measure coefficients is a different idea and is not ruled out.

**Why integer shifts can determine real ones.** [The volume reconstruction](continuous-volumes-from-integer-shifts.md) takes many copies of the whole system and rounds the total shift only once, so the rounding error per copy goes to zero. [Recovering the named tests](recovering-the-labelled-rays-from-one-integral-table.md) still needs their mixed integral products; independent depth readings of each input are not enough.

**An exact bridge, and its limit.** [The constant-cut example](a-native-column-chain-for-the-Alpoge-comparison45.md) accounts for the two different finite defects in one matrix: the twelve dyadic probe bits and the two stable losses at 7. [The real test](one-mixed-pairing-missing-from-the-native-pencil45.md) exhibits different angles between the endpoint forms even with the whole scalar norm profile fixed. The finite comparison and the missing real measurement are now separated.

**Equations do not have to add rounding error.** [One common calculation](one-common-integral-power-for-witnessed-images46.md) rounds the whole system and imposes its constraints afterwards. The error depends on the number of outputs, not the number of equations. The calculation itself can still get larger with more equations.

**What if the local shifts come in steps?** [The phase construction](phase-filtrations-and-interchange-of-real-systems.md) averages a common position within the actual step. It still lets us combine independent supports before or after eliminating rational witnesses. Averaging unrelated phases or mixing primes is not the same operation.
