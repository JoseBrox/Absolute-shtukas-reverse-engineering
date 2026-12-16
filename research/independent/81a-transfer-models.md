# IR79a — Uniform statements for the proof search

This appendix to [IR79](81-effective-degree.md) specifies the recursive theory. We need an obstruction for matrices over number fields with dimensions that may be nonstandard in a model. An assertion with an unspecified lower threshold for the height would be inadequate.

Write [V] for [the Vojta manuscript](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L795-L942) and [W] for [the abc manuscript](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L1863-L1959), at the pin of [CP-IR51](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/checkpoints/CP-IR51-december-audit.md). All conclusions using their results are conditional on the specified inputs. The logic of the search is from [V] §2. We change the mathematical sentences admitted in the search. No final Diophantine estimate is admitted.

## 1. The theory and the two uses of a model

Use a fixed sufficiently rich recursive fragment of ZFC with full Separation and Replacement restricted to $\Sigma_j$ formulas in the Lévy hierarchy, with one fixed finite $j$ (the original proof takes $j=1000$), as in [V, proof search](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L795-L890). Include the following fixed, universally formulated mathematical assertions.

* The matrix exclusion in §2 below.
* The finite packet and derivative identities in §3, and the arithmetic assertions (5)–(6) of [IR48](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/50-one-coordinate.md) with no forbidden points.
* The geometric implication in §4.

We specify the sentences by their mathematical predicates. A choice of the usual set encodings of tuples, fields, polynomials, sheaves on projective schemes given by finite presentations, and real inequalities is understood. Integer parameters in the assertions are quantified variables, including all matrix dimensions. In particular no infinite table of correct constants, choices of parameters for particular varieties, truth test, or oracle for algebraic geometry occurs in the axioms. The constructions showing the assertions in the ordinary universe are separate from the search. Each assertion is one sentence or a fixed finite list. As in [R79-B](81c-review-and-refinements.md#5-r79-b--a-precise-finite-fragment-proof-search-convention), one may enlarge the fixed syntactic bound $j$ to cover the finite ordinary proofs of the elementary arithmetic assertions used below, or include their finitely many universally stated conclusions in the axiom package. This avoids dependence on a particular unchecked syntactic complexity bound. These additions concern the finite number-field lattice, counting, interpolation, transport and height identities, never a final Diophantine inequality.

Here are two useful distinctions about this formulation.

1. For an internal number field all arguments with ideals, finite-dimensional real lattices, polynomial division, local fields, finite matrices and finite sums can be made inside the fragment. The dimensions need not be standard. The coding observation of [V, §2](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L939-L968) applies. For example all finite strings in a fixed set are subsets of the product with the integers, and matrices indexed by strings are functions on subsets of a product of two such sets. Iteration with nonstandard finite length uses induction on the codes. The required limits for real functions, volumes and completions use fixed finite types. For a lower bound needed only on the last prime, or on an auxiliary integer chosen after all scale tests, an internal bound suffices.
2. Varieties, dimensions of the original varieties, and all choices of resolutions and flags over fields of small elements are **external**. We use only finite presentations of standard complexity from these choices. Verifying their hypotheses in a model is explained in §4. In particular we do not transfer an existential assertion about sufficiently long Witt jets and assume the resulting length is standard.

The soundness needed here is for a fixed success formula and standard codes. The reflection argument of [V] applies to this finite extension of the fragment. Use the partial satisfaction predicate for the indicated levels to state one range-bound sentence for the restricted Replacement axioms. Include that sentence, the finite defining clauses, the other individual axioms, the added assertions and the success formula in the finite reflection list. Correctness at a reflected limit rank gives the range bound, hence the standard instances of the Replacement scheme there, with full Separation since every subset of an element lies in the rank. It gives correctness of the success formula with standard parameters as well. This uses the truth of the added intermediate assertions in ordinary mathematics. No uniform internal soundness of unrestricted ZFC is asserted. The finite-package proof-search convention is conditional on these precise intermediate statements, and has not been implemented as a formal encoder or run on a nontrivial input.

## 2. A numerical matrix exclusion

Use the matrix conditions of [IR53 §9](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/55-uniform-obstruction.md#9-tensor-comparison-for-the-enlarged-range-of-fields-and-degrees) with disjoint full-rank alternatives and the following numerical conventions. The coefficient field is totally imaginary, with local degree weights. Take

$$
 \begin{gathered}
 0<\lambda,\beta,\zeta\le1,\qquad J=1000,\qquad
 \kappa=10J/\beta,\qquad C_{\rm mask}, C_{\rm dim}\ge1,\\
 R_*\ge\max(10^6,\lambda^{-1},\beta^{-1},\zeta^{-1},
                             \kappa,C_{\rm mask},C_{\rm dim}),\\
 B>R_*^{1000},\quad n\ge B,\quad X=nB,\quad
 H_{\rm obs}>e^{10000X},\quad T\ge H_{\rm obs},\quad h=T H_{\rm obs}.
 \end{gathered}                                                     \tag{A1}
$$

The assertion is that the following configuration is impossible, for individual finite parameters satisfying (A1).

* Integral probes of size $r\times d_c$ on disjoint row blocks for at least two alternatives, of log houses at most $3h$, of full column rank, with sum of weighted log local minima $\le-\zeta h$ and $\log(r/d_c)\le n$. Integral helper differences of the same size have joint log house $\le e^{-150X}h$. The total tag count including alternatives, helpers and one padding tag is at most $N=\lceil e^{JX}\rceil$.
* For every channel and label, invertible transports of common size $D$. There is just one transport per channel for all the target alternatives. The sums over channels of the positive log heights, taking the maximum over each family before the local summation, are $\le\zeta h/4$ at the target and $\le e^{-200X}h$ for the helpers. We require $\log(rD)\le e^{-500X}h$. The two common symbol maps have equal fibres in each map and log alphabet sizes at most $B,C_{\rm mask}B$, respectively.
* At every place over each of at least $e^{900X}$ distinct rational simulation primes, require integral transports and the simultaneous approximation of the appended target differences at $M$ in IR53 §9 with error at most $\exp(-e^{-410X}h/2)$. Concretely, the mask-encoded array $W_i$ has the two copied symbols at $A,T_0$, the transport inputs and outputs at $L,M$, and coefficients the product of the $n$ transport entries. Put the probe row and column at $T_0,M$. The array of target differences $W_*\otimes(S_1-S_i)$ must be approximated by a map at $M$ on the helper stack. This is a finite matrix test.
* At arbitrarily large rational primes with a degree-one unramified place in the field, require the splitting projection $\pi:V\to\mathbf F_p^b$, packet sections, discrepancies and decoder of IR53 §9. Explicitly the sections $F^-_\alpha,F^+_{ij,\delta}$ split $\pi$ and are repeated along the corresponding input and output symbols. We require $\dim V\le C_{\rm dim}b$ with a polynomial bound in $p$ for $\dim V$ fixed across these primes. For every channel $j$ and label $i$ the map

$$
   (R_{ij}\otimes I_V)\mathbf F^--\mathbf F^+_{ij}(R_{ij}\otimes I_b)
                     =E_{ij}+E'_{ij}
$$

has $\mathrm{codim}\bigcap_i\ker E_{ij}\le e^{-\lambda B}Db$ and $\mathrm{rank}\,E'_{ij}\le e^{-\kappa B}Db$. For each tuple of output symbols one linear decoder on $V^{\otimes n}\otimes\mathbf F_p^r$ recovers $\pi^{\otimes n}(v)\otimes x$ on $v\otimes S_1x$ and gives zero on $v\otimes D_i x$ for every helper $i$, where $v$ is a product in the respective output images with at most $\beta n$ arbitrary factors. Use only places permitting the reductions in question.

**Justification.** Use the [W] and adelic comparison inputs of IR53. In [V, §§5.1–5.5](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L2158-L2786) use its original rectangle proof, with $\lambda_h=1/100$, $G_0=2C_{\rm mask}$, $c_0=\lambda_h\beta\lambda/100$ and $t=c_0/(100(J+C_{\rm mask}+5))$. In particular the proof here does not require the improvement of [IR77 §5](79-growing-degree.md#5-convexity-at-the-activated-errors). As in [V, numerical bounds](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L2788-L2852), the perimeter weight $w$, length $s_A$ and distance $|MT_0|$ are $\le4R_*$, $c_0^{-1}\le R_*^3$, $t^{-1}\le R_*^5$, $e_{\rm gap}^{-1}\le R_*^{11}$, and the word constant $L_c\le R_*^3$. Thus (A1) implies

$$
 \log4<\beta\lambda B/4,\quad
 G_0\log C_{\rm dim}+|MT_0|<19c_0B,\quad
 L_c+|MT_0|+s_A\log C_{\rm dim}+(2w+e_{\rm gap})\log2<85e_{\rm gap}B .
$$

Only the displayed bounds on the independent constants enter these comparisons.

The enlarged stack appends all differences, and a single map at $M$ selects a different alternative at each place in the word argument, as in IR53. The positive height of the enlarged stack before Euclidean correction is at most $4h$. With $m_*=\lceil e^{100X}\rceil$ the corrections are bounded by

$$
 \tfrac12\log N+2n\log D+\log r<h,\qquad
 \tfrac12\log m_*+\tfrac{m_*}{2}(\log N+4n\log D+2\log r)<\zeta h/8 .
$$

These follow from (A1), $h\ge H_{\rm obs}^2$, $n\le X$ and the bound on $\log(rD)$. Also $m_*(e^{-200X}+e^{-150X})\le\zeta/8$. Thus the approximation cost through $m_*$ is less than one by the entropy estimate of [V] with $\Lambda\le5h$ and total weight at least $e^{900X}$, and the insertion error has signed sum at most $-\zeta h/2$. The remaining bounds in the word comparison of IR53 are numerical. The horizontal rank of the errors is at most $(Db)^n e^{-\beta\lambda X/4}$, by summing the common-quotient and individual estimates over at most $3^n$ patterns. The vertical rank is at most $N(m_-+m_+)^n$ with the unsplit discrepancies. The rectangle bound and the first two size inequalities above give the loss $c_0X$ in the error price. The shared-position comparison [V, §5.5] gives the reverse of the last strict inequality after letting the certificate primes grow with these data fixed. The same proof works for arbitrary normalized place weights from the number field by IR53. This proves the asserted exclusion, with no unspecified scale threshold.

## 3. Finite identities at the last primes

The following inputs can be taken as universal statements with the indicated quantifiers. They involve only finite data. Their validity in the ordinary universe is part of the conditional inputs.

1. Use [the sign and polarization lemmas of [W]](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L1863-L1989) with $c=10^{-4}$, $n$ divisible by $Q^2$, $Q$ a power of two covering the input count and at least two, $q\ge2$ integral and degree bound $\le cnqP$. Take its translation-compatible polarization into channel degrees $\le sqP$. Use [the packet, line and interpolation lemmas](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L2364-L2930) with the projections, sections, normal forms and degrees of [IR54 §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/56-polynomial-masks.md#3-packets-along-an-algebraic-line). The quantifier for these polynomial identities is for all sufficiently large $p$ after the finite parameters are fixed. In particular the sign array precedes $p$. One can equivalently take the packet conclusion in [V §4.2](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L1659-L1749) for every polynomial certificate through the stated degree and order, together with the elementary-line interpolation conclusion. In the latter the upper aperture bound and the lower bounds on $q$ are the explicit ones in IR54 §3. The simplex count gives the dimension ratios there using $W_0/q\le\sigma_{\rm int}$ and $2W_0\sigma_{\rm int}/a_0\le1$. For a scaled offset apply the line lemma by scalar substitution. Ordinary Hermite interpolation and its correction are finite polynomial calculations as in [V §4.3](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L1751-L1868).
2. Use [Witt substitution and invariant differentiation](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L6432-L6482) and the [derivative-ideal identity](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L3383-L3549) of [V]. The degree and multiplier bounds for the identity are the explicit recursion there, for all sufficiently large $p$ given the dimension, length and input degree factor. These are the bounds used in (8)–(9) of [IR78](80-single-point.md).

No residue estimate is required at a prime bounded in terms of standard integers. In particular a prime threshold depending on all previous internal integers is harmless. The existence of arbitrarily large split primes for a finite extension can also be used in the fragment. For instance pass to the Galois closure and apply the elementary theorem on infinitely many prime divisors of values of a nonconstant integral polynomial to a primitive element polynomial, avoiding its index and discriminant. A degree-one prime in the Galois closure suffices.

## 4. A geometric implication with supplied numerical parameters

We give the extra geometric sentence in detail. Merely adjoining the assertion of [V, Proposition 13.3](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L6632-L6752) would leave open the size of its integer parameters in a model. The following formulation separates the finite geometric choices from an elementary sum. It follows by the proof of that proposition and [V, Appendix B](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L8239-L8604). The ground number field can be arbitrary since we only ask about primes splitting completely in all the supplied fields. The arguments for sections take place on the geometric fibres.

### Hypotheses on the data

Take a smooth projective geometrically integral rational variety $X$ over a number field of dimension $r>0$, a very ample bundle $H_X$ and an integer $d_1>0$. The following are part of the data, allowing a finite extension of the ground field for auxiliary geometric constructions.

* A smooth projective geometrically integral modification $\pi:X'\to X$, a full flag of subbundles of $\pi^*\Omega^1_X$ with line quotients $L_i$, and $d_2\pi^*H_X=H'+E'$ with $d_2>0$ integral, $H'$ very ample and $E'$ effective. Write each $L_i$ as a difference of two very ample classes. In this subsection write $\nu=d_1d_2$ and $\mathcal L=d_2(H_X-d_1K_X)$.
* For the list of the $2r$ very ample classes and $H'$, supply a finite tree of proper hyperplane cuts from $X'$ down to dimension zero. At each node of positive dimension include one effective Cartier cut for each class restricted to that node. One can choose general divisors on successive intersections. Supply a common integer $C_0\ge1$ bounding $h^0(\mathcal O)$ and $h^1(\mathcal O)$ at all nodes and the lengths at dimension zero, and an integer $J'$ ensuring $h^1(tH')=0$ for $t\ge J'$ on $X'$. For the latter use a resolution of the structure sheaf in the indicated projective embedding by sums of line bundles through depth greater than the ambient dimension, all twists $\ge-J'$.
* Two projective embeddings of $X$, of block lengths $a,b\ge2$, with the first hyperplane bundle minus the second equal to $\mathcal L$. Supply the chart, parametrization $\theta$, equivariant rational retraction and nonvanishing open in [V, Appendix B](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L8489-L8535), with common bihomogeneous denominator of bidegree $(q_Y,q_Z)$ for the difference of the retraction and the identity. Require the parameter open to map dominantly to $X$, and all coordinates nonzero there. Homogenizing the rational chart adds a parameter, as allowed in IR78. Denote the number of parameters by $m$.
* Use $J_0,c_0'$ from the [multicone lift](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L8299-L8417), with the following finite certificates. Take a partial resolution of the ideal sheaf of $X$ in the product of the two projective spaces by sums of diagonal twists $\mathcal O(-j,-j)$, $0\le j\le J_0$, through depth greater than the ambient dimension. On $X$ let $\mathcal N$ be the kernel of the descended surjection from ambient differentials to the differentials of the two-dimensional torus torsor, as in that lemma. Supply partial resolutions of every positive exterior power through its rank, through depth greater than $r$, by the analogous twists with $0\le j\le c_0'$. Here a partial resolution need only be exact through the required depth, allowing an additional kernel at the left end. These resolutions exist by repeatedly taking presentations after sufficiently positive diagonal twists.

### Numerical tests

Take integers $s\ge2$, $A>0$, write $l=s-1$, $N=rl+1$ and

$$
        M_0=\nu N/\sum_{j=1}^l j^{-1},\qquad AM_0\in\mathbf Z .
$$

For each prime $p$ set $P=p^l$, $D=AP$ and use the finite set

$$
 \mathcal I_p=\{f\in\mathbf Z_{\ge0}^{r\times l}:
          \textstyle\sum_{i,j} jp^j f_{ij}\le M_0D\},\qquad
 z(f)=\sum_i\left|\sum_j p^j f_{ij}-\nu D\right| .
$$

Define $C_{\rm coh}=8\cdot3^{r-1} C_0$. Use the following rational numbers:
$$
 \begin{gathered}
  H_l=\sum_{j=1}^l 1/j,\quad
  q_0=5r^2\nu/H_l,\quad
  h_*=r(2l-2+2^{1-l})/(M_0A),\quad Z_*=2M_0+r\nu,\\
  G=Z_*(2+2Z_*)^{r-1},\qquad G'=r(2+2Z_*)^{r-1}.
 \end{gathered}
$$
Require $A\ge J'$, $rlh_*\le 1/2$ and
$$
 C_{\rm coh}\left[2^{2r}(q_0+q_0^r)+
                   G'M_0h_*+4G rlh_*\right]<\frac{1}{2r!}.          \tag{A2}
$$
These strengthened rational tests use [R79-A](81c-review-and-refinements.md#4-r79-a--sharper-prime-independent-geometric-witness-tests). They do not involve $p$. We prove below that they imply
$$
 C_{\rm coh}\operatorname{avg}_{\mathcal I_p}
    \left[\frac{z(f)}{D}\left(1+\frac{1}{D}+
                        \frac{2z(f)}{D}\right)^{r-1}\right]
                  <\frac{1}{2r!}\qquad\text{for every prime }p.      \tag{A3}
$$

Take an integer $\ell_0\ge 2$ with $\ell_0-1\ge J_0+(1+c_0')M_0$, and a positive rational $\omega$ with $A\omega$ integral. Set

$$
 b_Y=A(a(\ell_0+6\omega)+1+2s\omega q_Y),\quad
 b_Z=A(b(\ell_0+6\omega)-1+2s\omega q_Z).
$$

Require $2\omega A\ge2ms+2$ and $\min(b_Y,b_Z)\ge s(2ms+1)$. The two excesses $\omega(6a+2s q_Y),\omega(6b+2s q_Z)$ must be at most a prescribed positive rational $\delta$.

**Cutoff correction (CP-122).** [CharlesHoskinson, PR 23, round 137](https://github.com/CharlesHoskinson/Absolute-shtukas-reverse-engineering/blob/c4580d6659912f647c77c4be673b0ba1ad89502a/research/comparison-notes/rounds/137/Cutoff.md), confirmed by [Support/S, CP-S20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/980454c45171baa6cd91b5ca4a1af1ec5a24f7c6/mailbox/replies/S-020-CP-S20.md) and Main/D. The previous condition $4\omega A\ge 2ms+2$ only controlled the retained factor. The [retraction truncation](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L8521-L8533) guarantees agreement through $2\omega D=2\omega A P$, which must cover $(2ms+2)P$. For $m=1,s=2,\omega A=2$ the old test passed but only $4P$ of the required $6P$ followed. Keep $\omega$ fixed and double an otherwise admissible old $A$. This preserves divisibilities, halves $h_*$, doubles both $b$'s and leaves the excesses unchanged. Apply (A2) to get (A3) again for the new sets. This repairs this numerical implication only. Use the corrected test in every invocation of this sentence.

### Conclusion of the geometric sentence

For all sufficiently large rational primes splitting completely in the supplied fields, at a place over each such prime, the polynomials of [IR78 §1](80-single-point.md#1-data-and-result) exist with the indicated bidegrees, factors, character and agreement through weight $(2ms+2)P$. Their pullback $\Psi$ is nonzero. One may enlarge the supplied field before imposing splitting. Thus this conclusion is sufficient at arbitrarily large primes subject to any further finite splitting condition.

### Verification in ordinary mathematics

All the finite geometric data spread out after removing finitely many primes, including the isomorphism open of the modification, the resolutions, flag, effective divisors, tree and cohomology upper bounds. With the integer $C_0$ above, on a node of dimension $a'$ both $h^0$ and $h^1$ of a twist of total absolute coefficient at most $b'$ in the chosen list are at most

$$
                        3^{a'} C_0(1+b')^{a'} .
$$

Indeed in dimension zero the length suffices. Each single change of twist costs at most twice the corresponding bound on a node of one lower dimension by the restriction sequence. Telescoping at most $b'$ changes from zero proves the bound by induction. At the root $h^0(DH')\ge\binom{D+r}r$ by projective Noether normalization over an infinite field, and $h^1(DH')=0$ by the resolution. Moving to

$$
 DH'+\sum_i\left(\sum_j p^j f_{ij}-\nu D\right)L_i
$$

requires at most $2z(f)$ changes. The decrease in $h^0-h^1$ is at most $C_{\rm coh} z(f)(1+D+2z(f))^{r-1}$ by the restriction bound. Thus (A3) makes the average $h^0-h^1$ positive.

Use [V, the symbol filtration](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L6496-L6537) on the pullback of $\mathcal J_{M_0D}\otimes\mathcal L^D$ twisted by $-DE'$. Refinement by the flag gives exactly the preceding line quotients. The long exact sequence gives a lower bound on $h^0-h^1$ of an extension by the sum of those of its constituents. A nonzero section therefore exists. Multiplying by the section of $DE'$ and using the projection formula gives the section on $X_p$. This is the argument of [V] with the error bound made a test on the data.

For the lift, after twisting both degrees to at least $J_0$, the supplied ambient resolution gives both extension of base sections and vanishing of higher cohomology. Resolving the symmetric-power symbol with the Koszul complexes of the kernels $\mathcal N$ and then the nontrivial exterior powers costs at most $(1+c_0')M_0D$ in either degree, as in [V]. Hence the indicated $\ell_0$ permits the lift. In the truncation of the retraction in Appendix B use $T_0=T=A$ and cutoff $2\omega D$. The base factors start with exponent $(\ell_0+6\omega)D$ and retain at least $(\ell_0+4\omega)D$. The common clearing factor has bidegree $2s\omega D(q_Y,q_Z)$. This yields the claimed $b_Y,b_Z$. On the cone the two unit scalings act on the original section by their base characters, and on all the additional factors by their bidegrees in the base. Agreement holds through $2\omega D$ by the truncation argument. The pullback to the rational chart is nonzero since the section is nonzero, the chart trivializes the two lines on a dense open and the extra factors there are units. For homogeneous parameters, restricting the homogenizing parameter to one recovers the same test. This proves the implication without any statement about the height of a point.

### Why the numerical data can be standard in a model

Start externally with the rational variety and twist data over a subfield of an internal number field. The flag, modification, decompositions, cuts, embeddings, resolutions, chart and retraction are ordinary finite choices in characteristic zero. Auxiliary data over an algebraic closure need only finitely many elements algebraic of standard degree over the subfield. They can be placed in one internal finite extension. The embeddings, twist, chart and parametrization are taken over the original subfield.

Here are details of the finite-presentation convention in the geometric hypothesis. They prevent an inference from a claim about all standard degrees to the same claim about every internal degree. Supply maps, bundle isomorphisms and identities on finite affine covers, and verify generation, smoothness and exactness by ideal and module calculations. Smoothness and the covering conditions use the Jacobian criterion and unit-ideal tests. One can take smooth connected projective models with $h^0(\mathcal O)=1$ to certify geometric integrality in characteristic zero. Birationality includes inverse maps on nonempty opens. The Cartier conditions can be checked by kernels of multiplication and generation on the covers. Exactness tests are tests on kernels and images on the same covers. The cohomology upper bounds for the structure sheaves can instead be supplied by upper bounds from finite resolutions in projective space, using the sum of the appropriate cohomology dimensions of the twists. One may increase $C_0$ for this. For connectedness one can use the finite computation of $H^0(\mathcal O)$ by a sufficiently positive twist and the equalizer on homogeneous generators. Explicitly, choose $t_0$ above the twist bounds for partial resolutions of the ideal and use sections of $\mathcal O(t_0)$ indexed by the degree-$t_0$ ambient monomials. Require the sections times each other's indexing monomials to agree pairwise in $\mathcal O(2t_0)$. Division on the opens where the monomials are nonzero identifies this kernel with $H^0(\mathcal O)$. The high-degree spaces are computed by the resolution or the saturated homogeneous ideal. The very ample classes can be supplied with embeddings. The finite resolutions themselves certify the vanishing thresholds for all twists needed.

All fixed polynomial and module operations admit standard finite computation traces, for instance by Gröbner division with certificates for the generators and syzygies. Identities, nonzero minors and completed finite traces remain the same under field extension into the model. Each of the preceding tests therefore holds internally for the supplied data, with standard bounds. Equivalently the hypothesis may require the finite certificates of these tests instead of their geometric names. This verification does not assume a countably saturated model is elementary over the universe.

The last choices are rational. Increase $l$ until the first term of (A2), with its prefactor, is less than $1/(4r!)$. This terminates by divergence of the harmonic series. Choose $\ell_0$, then $\omega$ sufficiently small, and finally $A$ a sufficiently large common multiple satisfying all the tests. These can all be standard integers or rationals, since $h_*$ tends to zero at fixed $l$. The standard finite traces of the rational tests are valid in the model. The threshold on $p$ in the conclusion may now be arbitrary.

### A prime-independent check of (A3)

We give the explicit estimate, so that the geometric sentence needs only the rational hypothesis (A2). In the unit simplex of dimension $rl$, append a slack coordinate to obtain $N=rl+1$ barycentric coordinates $U_j$. For one row take coefficients $c_j$ equal to $1/j'$ on its positions $j'=1,\ldots,l$ and zero elsewhere. Put $b_j=c_j-H_l/N$. Then $|b_j|\le1$, $\sum b_j=0$ and $\sum b_j^2\le2$. With $Y_j$ independent exponentials of mean one, $S=\sum Y_j$, the vector $Y/S$ is uniform on the simplex and independent of $S$. As in [V, the row weights](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L6569-L6634), for $Z=\sum b_jU_j$ one has
$$
        \log\mathbf E e^{\pm SZ/2}\le \tfrac12\sum b_j^2\le1 .
$$
Indeed $-x-\log(1-x)\le 2x^2$ for $|x|\le1/2$. Therefore $\mathbf E|SZ|^r\le 2^{r+1} e r!$. For $r\ge2$ its $r$th root is at most $2(2e)^{1/r}(r!)^{1/r}<5r$; for $r=1$ the variance $\sum b_j^2\le2$ and Cauchy–Schwarz give the same bound. Independence and $\|S\|_r\ge N$ give $\|Z\|_r\le5r/N$. This is the improved moment constant of R79-A. Put
$$
    z_0(U)=\sum_{i=1}^r\left|M_0\sum_{j=1}^l U_{ij}/j-\nu\right|.
$$
The mean of each uncentered row is $\nu$. The triangle inequality gives $\|z_0\|_r\le q_0$, so the mean of $g(z_0)=z_0(2+2z_0)^{r-1}$ is at most $2^{2r}(q_0+q_0^r)$.

In the normalized coordinates $jp^j f_{ij}/(M_0D)$ the sum of the mesh widths in one cell is $r\sum_{j=1}^l jp^{j-l}/(M_0A)\le r(2l-2+2^{1-l})/(M_0A)=h_*$, using $p\ge2$ and the finite geometric sum at $p=2$. At the grid points $z_0=z(f)/D$. The union of the positive rectangular cells based at the included grid points contains the unit simplex and is contained in the simplex of radius $1+h_*$ in the sum norm on the nonnegative orthant. The relative excess volume is at most $(1+h_*)^{rl}-1\le 2rlh_*$ by the geometric series bound. Up to radius two, $z_0\le Z_*$, $g\le G$ and $|g'|\le G'$. Each grid cell has the same volume and sum diameter at most $h_*$. The variation of $g(z_0)$ on a cell is at most $G'M_0h_*$. Changing normalized averages from the simplex to the union of the cells costs at most $4G rlh_*$. Since $1+1/D\le2$, these bounds give (A3) from (A2) simultaneously for every $p$.

[The arithmetic scales](81b-simulation-scales.md) · [Main theorem](81-effective-degree.md)
