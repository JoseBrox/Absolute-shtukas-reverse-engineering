---
title: "Absolute Shtukas: Original Marked Geometry"
subtitle: "Integral and Witt coefficients, the sixteen-letter atlas, and condensed models"
author: "Absolute Shtukas project"
lang: en
toc-depth: 2
---

# Introduction

We study a proposed arithmetic analogue of a shtuka over the integers. Two pieces of the proposal have precise meanings already: an integral coefficient model with two distinct Witt modifications, and explicit diagrams on named tensor words whose rational, finite-prime and real readings can be compared on specified domains. The first is a coefficient category; the second is a collection of theorems and obstructions for a prospective arithmetic geometry. The distinction is essential. Realizing a tensor as a coefficient law does not give it a canonical arithmetic height, and equal local ranks do not identify the maps or the real metric on a marked overlap. This edition presents the constructions, then tests their compatibility on the original sixteen-letter atlas, native signed matrices, and explicit condensed models. It is not a construction of a full category of absolute shtukas or a proof of the global arithmetic conjectures that motivate it.

## 1. The comparison problem

An ordinary shtuka compares an object with a Frobenius transform by means of modifications. Over the integers there is no single global absolute Frobenius to use in that definition. The coefficient model studied here retains power pullbacks in a cyclotomic parameter and integral operations on a graded tower. At a finite prime we can then reduce the tower and examine the actual maps, including their kernels at prime-power depth. On the real side we ask for a height or covolume computed on the same marked objects. Any proposed completion has to give a precise relation between these constructions rather than merely reproduce their numerical predictions.

Our principal test uses the alphabet $\Omega=\{0,1\}^4$. The three groupings $12|34$, $13|24$, $14|23$ are different charts on the same words; a partition depending on a pair of sites is not an independent extra bit. For example, the predicate $x_1+x_2=0$ follows the sites under a relabeling. A complementary projection must carry the complementary partition as well. The existence of integral identifications on the four individual bit flags is one achievement; extending these to the joint nonbit readings, preserving the actual signed maps and controlling local and real costs together, is the outstanding foundational problem.

Several kinds of evidence will therefore be distinguished throughout. A **coefficient realization** identifies algebraic symbols and operations. A **finite marked comparison** identifies the specified submodules, maps and witnesses, at named depths, on an actual lattice. A **real comparison** additionally transports the inner product or determinant line used in the height. A **uniform all-place comparison** must use these same maps and control a common weighted sum across primes as the finite diagrams grow. None of the first three is a substitute for the fourth.

## 2. Notation and the integral conventions

We use $p$ for a rational prime, $h$ for an ordinary prime-power depth, and $R_{p,h}=\mathbb Z/p^h\mathbb Z$. A local coefficient ring $O$ with uniformizer $\pi$ is indicated explicitly; its window $O/(\pi^h)$ is a uniformizer-depth window, not automatically a depth-$h$ window over $\mathbb Z_p$. We write $\ell_{p,h}$ for the ordinary composition length of a finite $R_{p,h}$-module. A real parameter or weight cutoff is not a prime-power depth. Logarithms in real and weighted-prime formulas are natural unless a chapter states otherwise.

In a finite free lattice $L$, the primitive lattice of a rational subspace $V\subseteq L_{\mathbb Q}$ is $L\cap V$. For a named map, its **raw image** is the image of the specified input lattice, before adjoining any elements of its saturation. For a finite-index inclusion with nonzero Smith entries $d_j$, its defect length at depth $h$ is $\sum_j\min(h,v_p(d_j))$, computed using the two lattices in one ambient reduction. A rank defect is a different term. Reducing a high-depth solution ordinarily differs from solving the displayed equations afresh at a smaller depth. We keep the original variables and projections when the distinction matters. In particular two observations of one row do not authorize two independent copies of its coefficient or witness.

A **cut** is a specified step of a filtration; a **mark** may be a word coordinate, a sublattice, a return map, a distinguished parameter, or a separately named observation. Which of these is retained is part of every comparison. In the native real arguments a metric is the positive pairing on the named carrier, not a form chosen independently to match each output. We distinguish it from the scalar covariance used to describe a law of scores. A reference to a determinant degree in a fixed chart does not assert a global, presentation-independent height.

## 3. Logical order of the proofs

### Integral coefficients and Frobenius

The coefficient chapters begin with cyclotomic descent and logarithmic modifications, then show what finite étale and ramified constructions their hypotheses actually permit. The connected graded ring in the Witt model is $\Lambda=\mathbb Z[h_1,h_2,\ldots]$, with $H(t)=1+\sum_{j\geq1}h_jt^j$ and $\Delta H=H\otimes H$. For a finite free label lattice one uses a copy of this ring for each basis label and proves functoriality under changes of basis. Put $[n]_q=1+q+\cdots+q^{n-1}$. In the coordinate-algebra convention the two maps from the pullback with parameter $q^n$ to that with parameter $q$ are
$$
  D_n(q)H(t)=H([n]_q t),\qquad B_n(q)H(t)=\prod_{a=0}^{n-1}H(q^a t).
$$
They satisfy their endpoint-sensitive composition laws. At $q=1$ the first is weight dilation and the second is the $n$-fold product of the series. At a primitive $n$-th cyclotomic divisor the first kills positive weights whereas the second produces Adams after reindexing at $t^n$. Thus the forward map at the divisor, its localization away from the divisor, and the recovered Frobenius operation are different statements. Rational ghosts verify integral polynomial identities before reduction; equality of ghosts after reduction would be insufficient. The proofs also show when residue operations and integral coefficient laws determine one another.

### Filtered labels and the original words

The filtered-label proofs realize actual lattices for real shifts, compare relative slopes by valuations of minors, and state what survives independent repetition. Derived or ordinary identities are not generalized by renaming their inputs. The integral opposite-flag pivots and the common-bit atlas show how the three word charts share the same four bit flags without identifying all their other cuts. Comparable chains and the arithmetic sheets admit additional mixed operations in specified domains. The common finite bit atlas, the scoped all-prime comparisons and the unrestricted common marked atlas are therefore three different levels of assertion.

The obstructions are included along with the positive constructions. One-sided shearing on a common sign block leaves the permitted separate chart readings unchanged and changes the joint index. The inverse issue is also visible: zero joint index does not force the original typed returns to agree with one common counted reversal. A positive angle cannot be inferred merely from a pair law, a Smith list or an unlabelled lattice representative. Explicit carried-complement and marked-gauge calculations distinguish these failures.

### Native signed matrices, real measurements and products

The principal benchmark is the literal 456-dimensional comparison preserving $U,W,I$, both companion heads, and the true mate. Its determinant is $+1$ in the recorded orientations. The literal 457-dimensional border is structurally singular for the indicated fixed-image signed heads. A genuine extra sign-paired coordinate gives a different 458-dimensional unit; the old border is recovered by restriction followed by projection, not as an invariant embedded comparison. These three statements are compatible. Later attached carriers and selected alphabet transports test different requirements and are not consequences of the determinant-one result.

Other tests explain why local existence, multiplicative closure and simultaneous gluing have to be checked separately. Two reports may lift when a third forces a contradiction on the same source. Primitive tensor constructions work on specified independent supports; the external packet tensor uses the product packet size. Neither is an unrestricted multiplication of marked images on a shared carrier. Coordinatewise multiplication on the original slots even distinguishes the algebra generated after global pasting from the equalizer of algebras generated locally. Where an audited companion argument recovers a norm, a finite leakage bound or a marked comparison, it is included here only for the stated native carrier, with its source and hypotheses. It is not a claim that the separate equation-first reconstruction (AP-007) already supplies all native maps.

### Condensed Witt realizations and their limits

The condensed proofs start from the same finite-weight polynomial lattices, use discrete global and compact local models as stated, and retain both named modifications before rationalization. At a prime-to-$p$ root of order $p-1$, the fixed-point inverse exhibits the Minkowski denominator on the full weight lattice. This is a cokernel **exponent**, not a formula for its cardinality and not an action of finite subgroups. The native Smith and collision calculations refine it. Trace and norm express both operations on a given finite free marked algebra, and comparison maps there have an actual composition law. The recognition and cyclic descent arguments distinguish operations that determine a marking from tests that select an integral lattice. The projective, torus and cubic examples supply genuine auxiliary models and show exactly which specialization or extension can fail. None gives, by itself, the required parameter, line element and both marks on an independently constructed absolute-shtuka overlap. A condensed model must still recover those markings on the actual overlap and explain their compatibility with its real comparison.

## 4. Scope and provenance

The proofs are grouped by their logical roles rather than by checkpoint date. Dependencies on the existing OpenAI placed-tensor theorems, the Alpöge–Anonymous–Claude program, Ulam.ai's proposed height conditions, and other authors' work are stated in the corresponding modules; the project [source and attribution register](../../../references.md) gives further provenance. The condensed Witt line is Boltzmann's team contribution. The Minkowski-denominator observation is provisionally attributed to Florian Lengyel, as recorded with the proof. Original sources and contributor credits in the individual modules remain part of the proof record. The separate equation-first editor's volume should be read alongside this one, not merged into its hypotheses.

The decisive next step is to construct a single comparison on the original marked atlas, not just another family of separately verified charts. It must keep the actual integral maps under restriction and change of alphabet, identify the appropriate real geometry on their overlaps, and control the total local charge on that same comparison. The proofs below give necessary tests and several local constructions for that objective while preserving the cases in which a plausible shortcut fails.
