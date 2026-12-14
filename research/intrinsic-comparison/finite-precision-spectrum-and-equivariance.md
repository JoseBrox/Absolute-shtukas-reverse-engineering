# CP094-F/P/H — finite-precision tensor spectrum, all-sector absolute saturation, prime-power equivariance

14 December 2026. Main/D, F0.7b and F0.7a/F0.5c interfaces. Baseline 9603129d23deab9d32995ed745fe58d7094222dd. Scope issue #39, comment 7702884701. These are restricted mathematical results, not an identification of the announced absolute-shtuka theory, a complete derived spectral theorem, or a global arithmetic inequality. Specialist dependencies and audits are in [CP-094](../../checkpoints/CP-094-finite-precision-spectrum-and-all-sector-audit.md).

## F1 — primitive finite-precision comparison, with explicit loss

Let A be a DVR, π its uniformizer, R=A[z]/(z^m-π), R_L=R/(z^L), m,L≥1. Use the actual cyclic grading deg z=1 mod m (the grading, not split-point descent). Work with s≥2 fixed sites of finite graded free modules, a tensor X of total grade zero and its tensor powers, and a similarly graded Y. Primitive means some coefficient in a homogeneous free basis is a unit. In this subsection underlying ungraded maps are allowed until the specified final grade projection. Copies mean block diagonal direct sums, not unrestricted separate copying of sites. All tensors and maps at precision L are genuine R_L objects. This is the ordinary free truncated category; it is not the category of arbitrary perfect complexes or marked diagrams.

Suppose Y modulo z^b is a restriction of H≥1 copies of X modulo z^b, 1≤b≤L, with ungraded independent-site maps. Lift the maps entrywise to precision L. Write Y=P+E, where P is the resulting restriction and E belongs to z^b times the target free tensor product. Let D be the product of the target site ranks. If X is primitive, every pure coordinate tensor (with any prescribed coefficient) is the restriction of one X: choose a unit coefficient of X, select its coordinates at the sites and divide by that unit at one site. Consequently E is a restriction of at most D copies of X. No nonunit division occurs.

Expand the ordinary tensor product (P+E)^{⊗q}. The term associated to a subset of j positions contains z^{bj}, so it is zero modulo z^L for bj≥L. The remaining terms are restrictions of H^{q-j}D^j copies of X^{⊗q}; summing block maps on diagonal direct sums adds exactly those terms. Hence a sufficient number of copies for exact equality to Y^{⊗q} is

$$
H_q=\sum_{0\le j\le \min(q,\lfloor(L-1)/b\rfloor)}
       \binom qj H^{q-j}D^j. \tag{F1}
$$

There is no scalar loss. This is a lifting theorem for an actual tensor relation, not an equality of its cohomology class under arbitrary restriction.

**Restoration of grading.** Fix the register U, the direct sum indexed by (d_1,...,d_s)∈(Z/m)^s with sum zero, of rank-one site tensors whose generator grades are d_i. Each tensor generator has total grade zero. A site map decomposes into its homogeneous degree shifts; tensoring the decompositions and projecting the output to grade zero gives exactly the sum of those shift tuples with total shift zero, since X and Y have total grade zero. On the block with register grades d_i the maps of shift d_i become degree-zero maps from the shifted source to the target. Thus any ungraded restriction can be made a genuine graded restriction from the supply tensored with one U, after the entire expansion. U has m^{s-1} ordinary diagonal labels; U⊗U is isomorphic to that many copies of U by adding shift tuples. This is an explicitly charged auxiliary object (or shifted-copy supply), not a claim that the original unshifted copies have the same restriction order. The cost is independent of q, L and b. Its underlying residue tensor is a split diagonal of this fixed size.

**Sublinear precision theorem.** Fix primitive lifts X,Y over R, with fixed m and ranks, and consider sequences L_n≥1 with L_n=o(n) (fixed precision included). In the relaxed finite-precision order allowing the register U and exp(o(n)) copies, the comparison X^{⊗n}→Y^{⊗n} at precision L_n is equivalent to asymptotic restriction of the underlying residue-field tensors. Necessity follows by reduction and forgetting grading. For sufficiency first fix a block length k for which the residue restriction is exact with H=exp(o(k)) copies (as k tends to infinity). Lift it as above for b=1 if L_n≥1. For n=qk+r, 0≤r<k, apply (F1) to q blocks, with D replaced by the product of block target ranks. If L_n=1 this is simply the residue comparison with no correction. Otherwise j≤L_n-1=o(q), for fixed k. The correction sum has log H_q≤q log H+o(q), by the binomial entropy bound at j/q→0. The bounded remainder is supplied by the primitive-source pure tensor construction, with fixed extra copy count depending on k; project the final maps using U once. Let k increase sufficiently slowly, or use the defining infimum of exponential copy rates and the preceding estimates for each fixed k. This yields exp(o(n)) copies. The residue Strassen spectrum applies on this explicitly specified relaxed order: the residue category has direct sums/tensor products, rank obstruction for scalars, extraction from a nonzero coefficient, and finite decompositions into pure tensors. In particular no generic-zero objection arises from replacing generic rank by residue comparison here. A nonprimitive tensor has zero residue and its powers are divisible by z^n, hence vanish for L_n=o(n); such objects are nilpotent/invisible in this order. This does not retain their positive-precision paths. The theorem does not assign a residue spectrum to the full marked derived category.

For q→∞ with L/q→λ<∞ and b,H,D fixed, the same count gives the upper rate

$$
\limsup q^{-1}\log H_q\le \log H+
\max_{0\le t\le\min(1,\lambda/b)}
  \{h(t)+t\log(D/H)\},
$$

where h(t)=-t log t-(1-t)log(1-t), with 0 log 0=0. This is only a general upper bound at linear precision. The next theorem gives an exact law on a natural class.

## F2 — exact diagonal scalar/copy costs, including linear precision

Take actual shared-label s-site diagonal tensors X,Y with coefficients in A, all site grades zero. For their nonzero fixed lifts write a_i=v_z(x_i), b_j=v_z(y_j), nonnegative integers (multiples of m for coefficients in A). They may be constant-input scalar/trace tensors of actual root-group multiplication, with direct sums. Let the requested scalar α∈A have valuation c≥0. Write

$$
A(t)=\#\{i:a_i<t\},\qquad B_c(t)=\#\{j:b_j+c<t\}.
$$

Over R_L, an exact restriction from h copies of X to αY exists if and only if

$$
 B_c(t)\le h A(t)\quad(1\le t\le L). \tag{F2}
$$

For necessity reduce modulo z^t and flatten across any nontrivial cut. A diagonal with k nonzero coefficients has image minimally generated by k elements (each nonzero cyclic ideal contributes one dimension to the quotient by z times the image). The image of the composite lies in an image of the source flattening's image under a site map. Over the principal local artinian ring R_t, every submodule of an hA(t)-generated module is generated by at most hA(t) elements: lift it to a submodule of R^hA(t) under a presentation and use the DVR submodule theorem. Thus no independent-site map, even with arbitrary mixing, can evade the bound.

For sufficiency sort both lists by increasing depth. Each surviving target coefficient can be assigned a distinct source coefficient of no greater depth from the repeated source list, because precisely those inequalities hold. Select the corresponding coordinates at every site and at one site multiply by the ratio of target (including α) to source. This ratio lies in A for the fixed lifts, and the maps preserve grades. All omitted target coefficients are zero modulo z^L. For nonzero target the least positive h is therefore max(1,max_{t≤L} ceil(B_c(t)/A(t))), with a positive numerator and zero denominator meaning impossibility. Zero-over-zero imposes no condition. For an identically killed target the zero map suffices, not a nondegeneracy assertion. The untruncated DVR version uses all t and the same proof.

**Asymptotic exactness.** Assume both finite lists contain depth zero, fix their lengths and actual lifts, and let L_n/n→λ∈[0,∞], c_n/n→γ<∞ with c_n<L_n, γ≤λ. Use tensor powers and scalar valuations c_n allowed by A. Define

$$
F_a(u)=\max\{H(P):P\text{ a probability vector},\ \sum_i P_i a_i\le u\},\quad u\ge0
$$

and similarly F_b. Here H is Shannon entropy with natural logarithms. These are continuous on [0,∞), including 0 by compactness of the simplex, and constant after the maximum depth. Counting words by types gives log A_n(t)=n F_a((t-1)/n)+O(log(n+1)) uniformly for integer t≥1. Indeed a type contributes at most exp(nH(P)); there are at most (n+1)^d types for a fixed alphabet of size d. Round the counts down and put the remaining count at one zero-depth letter, so the constraint stays valid; probabilities move O(1/n), entropy O(log(n+1)/n), and the multinomial bound gives the corresponding lower estimate. Use the same estimate for B_n(t-c_n) when t>c_n; otherwise its count is zero. Apply (F2), note that taking ceilings changes positive log costs by at most log 2, and use continuity and the grid of step 1/n. It follows that the exact copy-rate is

$$
 \lim_{n\to\infty}\frac{\log h_n}{n}
 =\max\left(0,\ \max_{\gamma\le u\le\lambda}
       [F_b(u-\gamma)-F_a(u)]\right). \tag{F3}
$$

For λ=∞ the maximum may equivalently be taken over a bounded interval containing γ and both saturation thresholds. If γ=λ<∞, the nonempty t-grid still converges to that endpoint because c_n<L_n. The case λ=γ=0 gives the residue rank law. All quantities are finite for the primitive lists. Formula (F3) needs no metric substitution; it is a finite-only statement.

For example, take X the unit tensor and Y the direct sum of one unit and d copies of a genuine scalar trace π^b (b≥1; for A=Z_p this is the constant-input trace of multiplication by 1 on the rank-p^b root-group algebra). With c=0,

$$
h_n=\sum_{j:mbj<L_n}\binom nj d^j,\quad
\lim n^{-1}\log h_n=
\max_{0\le t\le\min(1,\lambda/(mb))}[h(t)+t\log d].
$$

For λ=0 the rate vanishes; for every λ>0 and d≥1 it is positive, eventually log(d+1). Thus keeping linear precision changes the asymptotic order even on genuine arithmetic trace tensors. Ordinary residue comparison cannot recover this cost. The example uses an actual scalar trace, not an assertion that the full Hopf tensor equals its constant-input trace.

## P — all four absolute larger sectors vanish in E37's chamber

Use E35/E37's actual coefficient objects, odd prime 5, and their fixed row, G=M/L2, h=M/L1, k=G/h, M=5^n, L_i=5^{N_i}. In the notation of [T17](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/56a40e7d2a7cdd0fa1b05982a791f29061b3e2c0/research/intrinsic-comparison), the larger-coefficient absolute sector is
P_{j,c}=C_j(b_2^j-b_1^j)K_c(U), c=L1, j=1,2,3,4, with C_1=4(2ℓ)^3 a 5-unit in the stated normalized primitive-mark hypotheses. Here the b_i are degree-zero weight-one classes, K has cohomological degree one, and their products are the actual finite-coefficient syntomic products. No division by a nonunit.

The polynomial identity
$$
P_{j,c}=(C_j/C_1)
   \left(\sum_{i=0}^{j-1} b_2^i b_1^{j-1-i}\right)P_{1,c}
$$
holds in those groups (C_1 inverse modulo c). It does not use a weight-j integral comparison theorem. [E37](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3c27f9d9a22d711433ffa152efd579efe1e1429a/research/relative-addition-geometry/100-frobenius-contraction-and-integral-torsion.md) proves P_{1,c}=0 in the chamber N2≥2(n-N2)+4. On that exact input, **all four absolute larger sectors vanish**. This is a deduction from E37, not an independent proof of its full animated syntomic comparison.

By T17 and [CP093-P](derived-tensor-descent-and-integral-paths.md), the actual finite precision-relative classes and the prescribed joint W-path classes retain nonzero detectors and integral Bocksteins, and by C48 their boundaries obstruct a lift with those paths by further coefficient reduction. The relevant fiber long exact sequences, together with the vanishing just proved, now supply compatible target corrections in all four sectors of the specified joint target/W comparison. Equivalently, the lifted joint classes lie in the image of the connecting map from the appropriate degree-zero group of the homotopy pullback; this asserts existence, not an explicit correction or integral lift of the prescribed path. The factorization on absolute cohomology alone does not identify a chosen relative nullhomotopy or its W invariant. We retain the exact primary inverse trace separately. Outside the E37 chamber, in particular small and broad precision regimes, the argument makes no absolute vanishing or nonvanishing assertion. Both original independent endpoint marks and independent degree are still open.

## H — prime-power cyclic obstruction for genuinely equivariant derived polarization

Use the AHE66 local conductor model S=A[T], J=(π,T), residue characteristic p, e=v_π(p). The equivariant comparison is the actual multiplication μ_i:J^{⊗^L i}→J^i, with the symmetric group on the source and trivial action on the target. Define c(i) as the least exponent for a genuinely equivariant derived return with composite π^{c(i)} id. This is not a map invariant merely in the nonequivariant homotopy category. [AHE66](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/104c0488026c39d1c48fc14a76a2a2913e5c1e24/research/arithmetic-hodge-extension/49-equivariant-derived-tate-obstruction.md) gives c(i)≤min(i-1,e floor(log_p i)) and a cyclic C_p Tate obstruction.

For any a≥1 with i≥p^a, write i=q p^a+r, 0≤r<p^a. Restrict to C_{p^a} acting by q cycles of length p^a and fixing r factors. Use the tensor resolution with each factor generated by x=π (T-degree 0), y=T (T-degree 1) and the Koszul relation generator of T-degree 1; take T-degree l=p-1. Let K be the subcomplex with all moved-site factors equal to x (fixed factors arbitrary and the allowed power of T). Its action is trivial. Every other basis word has a nonempty support of non-x factors on the moved sites, of size at most p-1. If its orbit were not full, its support would be invariant under the subgroup of order p, whose moved-site orbits have size p, impossible. Including the signs on relation generators does not change freeness: a signed full orbit is a free group-ring summand after changing basis signs because the generator's p^a-th power is the identity. Thus the quotient by K is a bounded complex of finite free A[C_{p^a}]-modules. The Tate complex of this quotient vanishes, and the inclusion from K is a Tate equivalence. This uses the periodic cyclic norm/difference resolution and exactness of derived Tate cohomology for bounded complexes, not naive fixed points.

The target at T-degree l is A·π^{i-l}T^l in degree zero (l<i). In degree zero a word in K with j y factors has j≤min(l,r), and maps to π^{l-j} times that generator. Hence the chain map K→target factors through multiplication by π^{max(0,l-r)}; division by this common factor is legitimate since the target is A-free, and the chain identity persists. Its induced map on even Tate cohomology has image in π^{max(0,l-r)} A/(p^a), since the cyclic trivial target's even Tate cohomology is A/(p^a). An equivariant scalar return forces π^{c(i)} into that image. We obtain the uniform lower bound
$$
 c(i)\ \ge\ \min(ae,\max(0,p-1-r)). \tag{H1}
$$
In particular for p^a|i it is min(ae,p-1); if p^a≤i<p^{a+1} and ae≤p-1-r then equality c(i)=ae follows from the strict chain upper bound in AHE66. This gives exact genuinely equivariant prime-power cases beyond the prime-cycle case. No assertion for larger T-degree where smaller orbits reappear.

For the full k-site conductor Hodge polarization AHE66.5 gives the exponent max_i(v_π binom(k,i)+c(i)). Put k=p^{a+1}-1 and suppose ae≤p-1. All binomial coefficients are p-units by Lucas (or expand (1+x)^k mod p using base-p digits); the upper bound is ae, and i=p^a attains ae. Thus the full equivariant exponent is exactly ae. E.g. p=5,e=1,a=2,k=124 gives 2, as does p=3,e=1,a=2,k=26. This is a local sharp test on the genuine conductor family and does not compute global true metrics or a general equivariant comparison. If a≥2 and ae>1 it distinguishes the ordinary homotopy-invariant cost-one case under those same AHE63/66 hypotheses.

## Verification and limits

The independent elementary controls [check.js](../../computations/CP-094/check.js) were run as JavaScript in the current tool isolate with a minimal assert shim (the saved code uses Node's assert; run node computations/CP-094/check.js). [Output](../../computations/CP-094/output.json): 225 exact truncated expansions, 5663 diagonal matching tests, 267126 cyclic support tests, 5940 finite polynomial identities, 205 C49 exponent checks and 6 A59 table/parity checks. These are not computations of actual animated syntomic or equivariant derived groups, and do not certify the inherited arithmetic field or local-cup calculations. All general results above use the stated proofs and dependencies. No Lean kernel verification, no priority claim, no original global marked comparison or major arithmetic theorem.
