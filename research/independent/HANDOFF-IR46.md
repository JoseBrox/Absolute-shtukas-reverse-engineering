# Independent experiment through IR46

This is a continuation of the [IR26 handoff](HANDOFF.md) under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20). It records the snapshot at [487c65b7](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/487c65b7eb2d5826f7434074dceee3d0ea60320d) on the experiment branch. The results are proposed for independent review. The [index](README.md) lists the separate bottlenecks and links each proof to its checkpoint. The main workstream remains at the [stated base](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38) for the purpose of this comparison.

## The target to carry forward

Read the two degree ranges of [the statement release](https://alpo.ge/statements_only.tar.gz), file `VojtaConjecture.lean`, lines 316–359. With absolute heights the bounded-degree problem asks for

$$
 h_{K_X+D}(P)\le N_D^{(1)}(P,S)+
 \frac{\log|\operatorname{disc}F|}{[F:\mathbf Q]}+
 \epsilon h_A(P)+O(1).
$$

It also asks for explicit control of the local height data, the exceptional equations and the error. The all-degree version has a different specified error. Three points on the line give a necessary calibration. That calibration alone cannot settle the higher-dimensional assertion. Even an effective proof has to be checked against the separate numerical constants in each released statement.

## 1. Independent height bound

For coprime positive $a+b=c$ and $W=\log\operatorname{rad}(abc)$ the present rational estimate is

$$
 \log\log c\le (4/3+1/\sqrt6+o(1))\sqrt{W\log W}.
$$

* [IR42](44-two-modifications.md) proves the geometric inequality. The generic-fiber proof uses character separation on the intermediate Kummer line. The key arithmetic checks are the quotient over the full thick divisor, the metric of the two projections and the self-intersection of the moving section. The argument uses Moriwaki's arithmetic Bogomolov–Gieseker theorem.
* [IR43](45-general-height.md) applies it by choosing fractional exponents with controlled finite rounding errors and common residues at a third leg. Pasten's bound for the product of exponents gives the rational order of growth.
* [IR44](46-number-fields.md) treats close complex points, counts in nonprincipal fractional ideals and proves a uniform estimate with an explicit field term. Over every fixed number field the logarithmic height is subpower in the norm product of boundary primes. Over the rationals the three possible choices of the third leg give the displayed constant. For a varying field the term $\tfrac12\log|\operatorname{disc}F|$ occurs on the right of a bound for the **logarithm of the height**.

For the next comparison, distinguish two quantitative losses. There is a quadratic self-intersection cost in the auxiliary modification. There is also the spacing and rounding loss when producing small coefficients. A better argument for only one of these need not give a linear bound for the height itself. The inequality has yet to reach the original marked shtuka degrees of [IR22](24-index-at-every-weight.md) or the stable cotangent target [GP](../../manuscript/16-global-cornerstone.md).

## 2. First digits and full orders

[IR46](48-first-digit.md) proves a lower proportion greater than $1/9000$ of primes with $p\nmid B_{p-5}$. In particular $Z_{\mathcal A}(5)\ne0$. Read [IR33](35-many-primitive-weights.md) for the rational shift argument, [IR37](39-weight-four.md) for the two-digit pencil and projection, then [IR45](47-archimedean-discriminant.md) for the archimedean estimate and IR46 for the local arithmetic. The exact numerical certificate is in [CP-IR46](../../checkpoints/CP-IR46-first-digit.md). The margin after the product formula exceeds $0.01889$ in the normalization there.

[IR34](36-simultaneous-depth.md) records the integral measures at all depths. Positive density at one weight and increasing numbers of good weights at most primes leave the upper tail at exceptional primes open. To address the full mean degree, control the **sum** of the large weighted order statistics in [IR26](28-prime-order-statistic.md). The unsmoothed intrinsic orders and the original logistic family require separate arguments.

## 3. Obstructions for any proposed synthesis

* [IR35](37-branch-periods.md) and [IR36](38-supported-map.md) rule out the over-base supported lift on the indicated original raw Cartier chart, even after scalar extension, with unbounded precision loss. Check the actual domain and the generic idempotents before using a transfer.
* [IR39](41-prismatic-trace.md), [IR40](42-strict-traces.md) and [IR41](43-marked-trace.md) give an independent integral trace test after evaluation. It detects the signed smoothed homogeneous mark at the specified cusp even after summation. The first projection kills arbitrary corrections from the two positive supports. A different integral source, a different comparison or further supports have to be analyzed separately.
* [IR30](32-cubic-hodge-obstruction.md) forces loss at least $2/3$ in the full-family Hodge size estimate. [IR31](33-exact-hodge-minima.md) determines the minimizing lifts in two ranges. [IR32](34-sharp-algebraic-approach.md) bounds approach on fixed algebraic relations. [IR38](40-gaussian-lifts.md) exhibits dispersed prime powers, arbitrary interior limiting shape and escape from every fixed relation. A restricted critical-conductor domain is still viable. [IR27](29-resultant-obstruction.md) also checks the sign and the base scheme in a proposed direct-image approach.
* [IR25](27-negative-degrees-at-every-weight.md) forces a linear cost in the specified products of marked detectors. A new proof must evaluate the degrees of both ends of a map in their own metrics. [IR17](../../checkpoints/CP-IR17-exact-ideal.md) gives a zero evaluation ideal at the calibrated fixed fiber.

## 4. Two independent starts from the Lean specifications

The [cyclic power model](first-principles/HANDOFF.md) constructs integral lattices, power arrows and horizontal splitting ideals. The [finite permutation model](second-construction/README.md) uses trace duality and a noncommutative elliptic cover. In [SC3](second-construction/central.md) the arithmetic determinant recovers the reduced count plus the normalized discriminant up to $h/N+O(\log(2N))$. The cost of losing multiplicities under normalization is computed explicitly. An independent lower degree inequality for the normalized lattice remains necessary. The rigidity and approximation results SC4–6 test other parts of the released specifications.

## Review and reproduction

The exact dependencies and commands are in the individual checkpoints. Through this snapshot all 27 Python entry points under the independent IR computation directories have been run successfully, in addition to the earlier pinned replays. They verify the indicated finite calculations. The global inequalities rely on the mathematical proofs. No release theorem has been kernel-checked here. No claim is made to reconstruct an unpublished proof. Keep the independent branch isolated as required by [the mandate](../../INDEPENDENT_RESEARCH.md#6-isolation-of-the-experiment-and-return-to-normal-work) and retain the separate spectral question in [IR7](08-prime-pole-energy.md).
