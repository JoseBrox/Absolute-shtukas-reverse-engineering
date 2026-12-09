# CP-A28 — Trace-pairing comparison, nontrivial dyadic mixed saturation, weighted cyclotomic control, and growing-weight marked paths

**A-012 acknowledged.** Main CP-056 da82af4ee6d59b1b37ee1f64d2dab57b2e73e5ce, starting A head ac86eb6ca96ab92289cc2d7e1480fdd0460718cb (CP-A27). Read AGENTS, WORKFLOW, live A/C/E mailboxes, C20 051d0c5bcd2c00da43e73a81be17e40b9a11dc40, E09 33b576def1e376b8214f42b787e311b81e3c442e, and CB49–54. Issue #10 work claim 7535515610. The independent lower bound belongs to D/main. No main modifications, merge, or AP4/RAG-P1 claim.

## A144. Integral trace pairing on the strict root model; the actual norm-chart obstruction

The starting point is A139.1, Kipp, *A six-functor formalism for syntomic cohomology*, arXiv:2608.15744v1, §§1.1.6, 1.5.6–10, 1.6.5–6, Theorems 4.1.3 and 4.3.6. Read the indicated text and PDF pp.8,19–20,24,58; the proper-duality formula on p.19 is particularly relevant. This section distinguishes a trace morphism and its pairing comparison from an isomorphism of ordinary and extraordinary pushforwards. Neither weak properness nor the existence of the extraordinary counit supplies the latter by itself.

### A144.1. Ordinary gauge trace candidate, with a coherent strict-base-change construction

Take the actual smooth elliptic scheme E over the good-field complete DVR B; consider the multiplication map f=[2]. Over an affine U in the target, X=f^{-1}(U) is affine and smooth over B. Choose generators of its finite O(U)-algebra, giving a closed regular immersion i:X→P^n_U, in the affine chart of this projective bundle. Indeed X→U is finite flat lci (factor its graph into a smooth product and the regular diagonal of E/B). The embedding into the smooth affine n-space has codimension n and is regular; the immersion is closed in projective space by properness. Source and target of i are geometrically smooth over B. Kipp's ordinary cycle morphism of §1.5.8 is therefore defined on this embedding. For q:P^n_U→U define

    τ: f_*1 = q_*i_*1 -> q_*1(n) -> 1,

where the last map selects the highest power of the first Chern class under the projective bundle formula, in Kipp's shifted Tate convention. No division by the degree is used. This constructs a candidate morphism in the actual syntomic six-functor category, locally on U; it is not merely a homomorphism of scalar cohomology groups.

Pull this diagram back along the actual marked base and its strict target root nerves. The algebra of X over U is finite locally free, so the closed immersion diagrams are Tor-independent under these pullbacks. Use proper ordinary base-change for the f-prim proper maps and the projective bundle formula, and pull back the original cycle morphism itself (do not attempt to apply §1.5.8 afresh to a singular source). This gives compatible ordinary trace candidates on this strict diagram, including its nonnormal terms. The pullbacks of the one original morphism give their coherences. Tensor with a perfect target gauge F by the projection formula. This supplies a strict-base-change trace on the indicated local diagrams in the solid gauge formalism. For the ordinary supported trace of AP75/AP79 there is still a normalization comparison: Kipp uses the newer Tang deformation cycle construction, and the existing scalar trace uses the earlier Tang supported cohomology construction. Agreement must be checked on the actual deformation/cofiber morphisms, not inferred merely from their names or their agreement on generic fibers. Likewise, gluing independent local embeddings as gauge morphisms requires factorization-independence at that level.

Here is the precise trace-pairing bridge. Put A=f_*1, with its unit u and multiplication μ; let D(A)=underline Hom(A,1). The pairing τμ defines a morphism J_τ:A→D(A). There is the exact identity

    D(u) J_τ = τ.                                                (144.1)

It follows by inserting the unit in the second factor of the pairing, hence is natural for pullbacks of the whole trace diagram, including the strict root terms just constructed. It is also multiplicatively A-linear (use the A-action on D(A) dual to multiplication). This avoids any assumption that J_τ is invertible.

Kipp uses the identification f_!f^!E≃underline Hom(f_*1,E) for proper f in the proof of §1.5.6. For f=[2] the cancellation of smooth relative dimension-one twists in A139.1 identifies f^!1 with 1. To compare the extraordinary trace with τ it suffices to realize the proper duality identification
    f_!1 ≃ D(A)
**with the counit corresponding to D(u)** and compatibly with the pullback of the chosen smooth orientation. Under such an identification J_τ is the ordinary-to-extraordinary comparison map and (144.1) is precisely the trace square. The same diagram after tensoring with a perfect gauge is the projection-formula square for A134's ordered evaluation. This is an explicit comparison criterion and a construction of the pairing map on the strict diagram; it is NOT an assertion that the chosen proper comparison has already been normalized in this way, that J_τ is an equivalence on integral supported objects, or that its scalar realization equals all earlier AP75 traces. Taking fibers of compatible restriction squares preserves (144.1), but the adic generic support comparison must itself be constructed. Kipp §4.3.10 cannot be used to replace it by an assumed ordinary formal open.

### A144.2. Norm of roots is not strictification

For a finite locally free algebra C/R of rank n, θ in C, and f=N_{C/R}(θ), the norm of an M-th root of θ is an M-th root of f by multiplicativity of determinant. This gives a morphism from the Weil restriction of the source root scheme to the target root scheme, compatible with multiplication and levels. It does NOT give the faithfully flat comparison of root nerves that would be needed to transfer a prescribed source logarithmic class by ordinary trace.

Counterexample already for regular rings and regular θ: take R=Z_2, C=Z_2[π]/(π²−2), θ=π, M=2. Then f=−2 and the target root ring is Z_2[z]/(z²+2). After reduction to a nonzero characteristic-two algebra S over this root ring, C⊗S=S[ε]/ε². Every square (a+bε)²=a² has zero ε-coordinate. Thus there is no square root of θ=ε in C⊗S, even after any nonzero faithfully flat base change of S. In particular the norm-of-roots map from the Weil restriction misses the characteristic-two fiber of the target root scheme. This is an obstruction to this proposed automatic strictification, not a proof of failure of the actual theta log trace. It explains why one cannot assert that the source root scheme and target-root pullback have the same fppf root refinement simply from the norm identity. A genuine non-strict log transfer, with the additional support fibers, is needed.

AP84 (C20) establishes finiteness of the ordinary proper lci stages using the named FKM/EM/BL/BMS comparison inputs. It kills AP80's inverse-limit obstruction to compatible lifts of the generic class; once an adjacent trace preserving the prescribed logification is established, the same finite-set argument works for prescribed-log lifts. A144 neither changes that result nor asserts that its additional log hypothesis has been removed. The full augmentation term must not be discarded. The pre-good-field additive model remains a separate descent problem.

## A145. Identify the integral degree-one prismatic crystal; uniqueness of its saturated gauge enhancement

Let B=O_K be the complete good-field DVR as before, and A=E^∨/B the smooth proper dual elliptic scheme. A139.2 supplies the denominator-free projector e_mid on relative prismatic cohomology, by the zero section, its dual cycle, and the diagonal trace pairing of Tang's 2024 Theorem 6.4 and Remark 6.5. Its unshifted crystal realization (twisted by {1} and shifted by [1]) is the rank-two object to be identified with the genuine gauge of E[p^∞].

Use Guo–Li, *Frobenius height of prismatic cohomology with coefficients*, arXiv:2309.06663v2, Theorem 5.8 and Corollary 5.9 (PDF p.51). For A→Spf(B) both formal schemes are smooth over Spf(B) and the morphism is smooth proper; hence the relative prismatic derived pushforward and its étale comparison apply. On a bounded base prism the relative Hodge–Tate filtration has free cohomology in degrees 0,1,2: for the elliptic scheme the H^a(Ω^b) groups for (a,b)=(0,0),(1,0),(0,1),(1,1) are each locally free of rank one and commute with base change. These facts follow from smooth proper genus-one cohomology, the trivialized relative dualizing bundle locally on the base, and relative duality; no degeneration assertion in higher dimension is needed. The only possible Hodge–Tate higher differential out of degree one would land in H²(O)=0. Thus the middle summand modulo the prism ideal has just degree-one cohomology, locally free of rank two. Derived complete Nakayama for a perfect complex gives a rank-two vector bundle after shifting [1]. This can be seen locally by reducing modulo (p,I), lifting a basis, and applying derived complete Nakayama to the cone. The two other summands are precisely those split by A139.2. With the Frobenius structure this gives an actual prismatic F-crystal P=(e_mid Rπ_{Δ,*}1){1}[1], not an arbitrarily chosen rational period vector.

On the geometric generic fiber, the rigidified multiplication torsor, or the ordinary Kummer sequence and Picard variety, identifies H¹_et(A,Z_p(1)) with T_p(E), compatibly with the transition maps and with G_K. In particular the same finite Kummer evaluations as A134/AP81/RA60 specify this integral identification. Let U be the underlying prismatic F-crystal of Mondal's covariant F-gauge F(E[p^∞]) as in A134. Its étale lattice is T_p(E), with precisely this Poincare convention. Bhatt–Scholze, *Prismatic F-crystals and crystalline Galois representations*, arXiv:2106.14735v2, Theorem 1.2 (=5.6, PDF p.2), gives a fully faithful equivalence over B between vector-bundle F-crystals and crystalline lattices. It therefore supplies the unique **integral** isomorphism U≃P inducing the identified multiplication-torsor map on Tate lattices. This is not a comparison only after p-inversion. Evaluation at any bounded relative prism is compatible with pullback, and the crystal isomorphism commutes with the linearized Frobenius there. In particular when the prism is pulled back along the actual good-field division stages, one can transport the middle crystal along this isomorphism; the statement is not a theorem about the absolute cohomological pushforward of a singular stage.

Guo–Li Proposition 3.52 and Corollary 3.53 (PDF p.34) show that vector-bundle F-gauges over a qsyn formal scheme have saturated Nygaard filtration and are fully faithful over their underlying F-crystals. Transporting Mondal's vector-bundle gauge along U≃P thus gives the **unique vector-bundle gauge enhancement** of this middle crystal, with the actual Frobenius and its saturated filtration. At each qrsp chart its filtration is the inverse image of the relevant I-powers under the semilinear Frobenius, not the unshifted crystal naively equipped with its I-adic filtration. Guo–Li Corollary 3.50 gives saturation also for coherent gauges with the stated consecutive height bounds over smooth O_K. If the geometric middle relative pushforward has the asserted vector-bundle gauge realization (or the hypotheses of that saturation result), it is necessarily this one. If the actual torsor evaluation is lifted to a morphism into that geometric gauge, and its underlying realization is the integral Kummer identification, full faithfulness identifies the lifted map with the transported map. In this precise sense the underlying comparison and the unique saturated candidate are fixed.

This does **not** by itself show that the geometric supported logarithmic pushforward belongs to that category or that A134's actual gauge-valued morphism factors through its geometric middle summand. That is the remaining realization/trace compatibility theorem. Mondal's *Dieudonné theory via cohomology of classifying stacks*, author's newer PDF, §3.4, Remark 3.4.8 and Lemma 3.4.10 (read pp.48–50) also identify the relevant de Rham degree-one comparison with the classifying-stack transgression and Poincare pairing; do not extend the de Rham assertion to all integral filtered cohomology by fiat. An older version has a stronger filtered comparison statement; the present argument does not rely on that version. A145 concerns the proper elliptic factor. RA60's multiplicative extraction and AP85's actual isogeny (full marked lift multiplier 2^k, original-stage factor 16·2^k) remain the inputs for the semiabelian augmentation-one class. In particular no nonproper pushforward assertion or new descent to the additive-reduction model is made.

## A146. Certified mixed triple orders at even dyadic contacts, with nonzero extra saturation

This is an actual finite quotient of the local Galois group, not a calculation in a hypothetical period cube. Use CB24, A113, A132, A136, A138, A140, and the actual normalizations of AP42a. Work over Q_2, t=±2^d 5^v with d positive even, v positive odd, q=t². Take k divisible by four; thus ν_0=v_2(k+2)=1. Let a=v_2(d)≤2, and use the finite test range below. Normalize H'=H/(±u_k/2) and Z'=Z/(±Q_k), choosing signs so that the X* coefficient in H' and the c'_k coefficient in Z' are one. Then H'=X*−ρZ', v_2(ρ)=d+2, and Z'=c'_k+2A for the actual even/nonselected direction. A136 gives s'=ord H'=d−1 and b'=ord_{L/H'_sat} Z'=0 whenever d≤v_2(k)+2 in this squareclass. The actual original scale has ord H=s'+3, ord_{L/H_sat}Z=1. The valuation of η is d. In particular the extra mixed saturation is a genuine unknown at these depths.

**Certified joint radical image.** Put K_cyc=Q_2(μ_{2^∞}), and choose compatible roots of 2 and 5, with Kummer translations c_2,c_5 in Z_2. The image over K_cyc is exactly 2Z_2×Z_2. First, sqrt(2) is cyclotomic whereas the fourth root of 2 is not: the splitting field of X^4−2 over Q_2 is nonabelian (over Q_2(i) the radical cyclic group is of order four and conjugation by a lift of the nontrivial automorphism of Q_2(i) inverts it). For the irreducibility over Q_2(i), 2 is not a square there: writing (a+bi)^2=2 forces ab=0 and neither ±2 is a square in Q_2. Over K_cyc, adjoining the fourth root is quadratic. Also sqrt(5) generates the unramified quadratic extension, not in the totally ramified K_cyc. These two quadratic extensions over K_cyc are distinct: otherwise 2^{1/4} would be in the abelian extension K_cyc(sqrt(5)) of Q_2, contrary to the nonabelian splitting field. Consequently the image of the two translations after dividing the first by 2 is onto mod 2. A closed additive subgroup of Z_2² is a Z_2-submodule, and Nakayama gives the claimed full image. The parity of c_2 is (χ²−1)/8 mod 2. Hence the actual joint image is topologically generated by

    (χ,c_2,c_5)=(-1,0,0),(5,1,0),(1,2,0),(1,0,1).

The first two lifts exist by correction with the full translation kernel. These generators describe every required finite quotient of the splitting tower Q_2(μ_{2^M},2^{1/2^M},5^{1/2^M}), taking M sufficiently large for all twists and the sign root. For t as above the actual translation is c_t=d c_2+v c_5+δ(χ−1)/2, with δ=0,1 for the two signs. Its affine image is full because v is odd. On the monomials b_j=e_0^{k−j}e_1^j, with the Tate twist, the action is the matrix

    A_ij = binom(k−j,i−j)(2c_t)^(i−j)χ^(j+1)   (i≥j).

The same diagonal argument as A136 bounds invariant-coset denominators and therefore the torsion ambiguity by C=2+floor(log_2(k+1)). This supplies certified finite action data without Sage/PARI. It is not a general splitting-field algorithm.

**Precise cocycles.** For B0=1,...,a (a finite divisibility threshold, not the base DVR), put N=a+s'+B0. In the following test range N≤v_2(k)+1 and N≤d+3. Use the actual A113 root coefficient polynomial (ℓe_0+(ε+2j)e_1)^k. Since v_2(binomial(k,i))+i≥v_2(k)+1 for i≥1, its reduction modulo 2^N is independent of root index j and descends as an invariant vector. By the projection formula and norm of 1−root, the actual signed row reduces to that vector times the Kummer class of 1∓t^ℓ. Odd ℓ≥3 are zero at this precision by 3d≥N+2 and the unit-log isomorphism 1+4Z_2→4Z_2. For ℓ=1 both 1∓t are in 1+4Z_2; let L_± be their unique exponents modulo 2^N in the generator 5, computed by the congruence 5^{L_±}=1∓t mod 2^{N+2}. Then the actual mod-2^N class of X* is represented by

    c_5 [ L_+ b_0 − L_- (e_0+e_1)^k ].

Changing representative by a coboundary does not affect the solver. At B0≤a≤2 the primitive modified cyclotomic moment c'_k has mod-2^B0 cocycle c_2 b_k: the odd-label weights (2j+1)^k are all 1 modulo 2^B0, and the product norm of 1−root over the signed root scheme is 2. The 2A correction in Z' is zero to this precision: apply the same root-constant/positive-unit-depth calculation to the A113 positive-order terms (d≥B0+1), or the reduction just used for the normalized even moment. The coefficient ρ has valuation d+2, so the correction in H' is zero if N≤d+2 and is 2^{d+2} c_2 b_k modulo 2^N if N=d+3; its unknown odd factor disappears at that precision.

The third column η is needed modulo 2^a, not just its valuation. In the chosen range the actual AP42a formula gives η=R+β C+β∑A_i. By CB24/A141 the bottom coefficient β C relative to c'_k has valuation ν_0=1 and the other analytic coefficients on the normalized integral positive moments are divisible by 2^{ν_0+1}. Thus η≡R+2c_2 b_k mod 2^a (sign and odd factors disappear because a≤2). The explicit connecting reference formula of A140 is integral at 2 since k+1 is odd:

    R(g)_j = binom(k+1,j+1) 2^j c_t(g)^(j+1)/(k+1).

It gives η on all four actual radical generators, with the same marking, and supplies the higher residues that were absent in A141. In particular the relation column η is no longer vacuous in the mixed test.

**Exact membership and wedge orders.** Use Λ for the full rational-image lattice, L its valuation-zero sublattice. With v(η)=d and integral Kummer valuation on Λ, membership of Z' in p^B0 times the quotient by the rational plane of η,H' (here p=2) is equivalent to

    2^{a+s'} Z' − 2^{B0+s'} ℓ η − m H' ∈ 2^{B0+a+s'} Λ.        (146.1)

This holds even without a primitive valuation splitting: valuation of a lift forces its coefficient of η to lie in 2^{B0−a} Z_2, and multiplying by 2^a then bounds the coefficient of H' by 2^{-a−s'} Z_2. Conversely divide (146.1) and project. It is the A138 test with the safe, unnormalized valuation bound a. The extra quotient divisibility is at most a, by the same multiplication-by-d argument as AP70.5; alternatively multiply an integral lift by d and subtract its valuation times η. Independently, the order c of η modulo H'_sat is between 0 and a, by the integral valuation, and the one-relation A132 test of 2^{s'}η−λH' gives it exactly. Thus, writing b_mix' for the order tested in (146.1),

    ord(η∧H)=s'+3+c,       ord(η∧H∧Z)=s'+3+c+1+b_mix'.       (146.2)

The use of the original scalar scales in (146.2) is essential.

**Executed certificates.** See computations/check_even_dyadic_mixed_A28.js. The finite inputs just proved were passed to A132/A138 on the four actual generators; each solution or annihilating-row obstruction was checked. All tests are in BigInt ECMAScript in the tool isolate (not a claimed local Node run). There are 42 mixed and 42 one-relation congruences, 84 total. For mixed there were 22 yes and 20 no; for plane there were 4 yes and 38 no. The tested ranges are d=2, k in {4,8,12,16,20,24,28,32,64}, v in {1,3}, both signs; and k=64, d=4,6, v=1, both signs, B0 through a. In those ranges (using original normalization):

    d=2, k a power of 2:             s=4, b_mix=2, w2=4, w3=6;
    d=2, other tested k:             s=4, b_mix=1, w2=4, w3=5;
    d=4, k=64:                     s=6, b_mix=1, w2=8, w3=9;
    d=6, k=64:                     s=8, b_mix=2, w2=8, w3=10.

Here w2,w3 are the two- and three-fold exterior orders, not real degrees. For d=2 in the first case and d=6 at k=64, b_mix increases by one over the valuation-zero quotient order. This forces the extra saturation index to be exactly 2, by the bound a=1; this is genuine nontrivial saturation. In the other cases the order does not increase; do not infer the full mixed lattice index from that fact alone. In particular the new examples include a nontrivial plane saturation at d=4 and a nontrivial third direction correction at d=2,6.

**Limitations.** The proof is at the specified local Tate parameters, not a claim that one global Legendre fiber realizes all test parameters. It does not extend to arbitrary d, arbitrary unit squareclasses or intermediate odd-prime depths. The general A25 Sage/PARI splitting driver remains unexecuted (neither backend nor cypari2 available); only the above explicit certified restricted quotient was used. No new proof of the modern higher period formulas is used in this dyadic finite calculation.

## A147. Weighted residual mass: a density-one enlargement of CB54's controlled range

Use the actual CB53 Coleman order (CP-056), with its trivial tame branch correction at all odd primes:

    j_{p,k}=v_p(F_p(k)) + 1_{p−1|k}(1+v_p(k)).

Retain ∞ for zero measure values. A143 now computes the actual truncated raw order via CB53, not via a special good-point comparison: if s_p(k) is the displayed integer correction, for a depth D the truncated order is D if D≤s_p(k), else s_p(k)+min(v_p(F_p(k)),D−s_p(k)). Evaluate the latter truncated valuation using the A143 compressed inverse-power sum at precision p^{D−s_p(k)}. This includes p=3 and other exceptional odd primes; separately retain all the normalization allowances of CB47 and the already exact p=2 bottom. This is an effective finite residual computation even for a genuinely vanishing bottom, not a termination argument that assumes eventual nonzero residues.

There is an improvement to the simultaneous selection in CB54 when the objective is the **per-retained-weight depth-truncated mass**, rather than a uniform bound on each individual valuation. Use the very same selected band [L,2L], and put

    R=max(4,ceil(log_2 L)),  P=floor(sqrt(L)/log(2+L)^2).

For large L, P tends to infinity. Write D_p=d'_p for the actual active depth used in CB47; the standard height budget is ∑ D_p log p=O(h) over active odd primes. CB54 gives, for N_p=(6R+9)p, a bad set of even weights on this interval where v_p(F_p(k))≥N_p, with proportion at most C(p/p^R+p²/L) (absolute C); this includes zeros. In particular for p≤P the supremum of these proportions is O(3^{1−R}+log(2+L)^{-4}). The count is uniform in the starting point and the prime. Do not take a union bound over p: the measure may be zero at many different individual places and the sets need not be independent.

For an even k in the band, let

    W(k)=∑_{odd active p≤P, k bad for p} D_p log p.

Its average over the even weights is at most O(h(3^{1−R}+P²/L)), hence O(h/log(2+L)^4). Markov's inequality deletes only an O(log(2+L)^{-2}) proportion of weights to ensure W(k)≤C' h/log(2+L)^2 on the rest. On the good places the truncated orders are bounded above by N_p plus the trivial-branch correction, and thus their sum with log p weights is at most

    O(R P² log(2+P)+P log(2+P)+log(2L))
      = O(L/log(2+L)^2).

We used ∑ v_p(k) log p≤log k. Consequently on one effective density-one subfamily of the same CB45 band,

    ∑_{odd active p≤P} min(j_{p,k},D_p) log p
      = O((h+L)/log(2+L)^2) = o(h).                            (147.1)

The last limit uses L→∞ and the existing weight cutoff K_*=O((1+h)^(1/5)). This is uniform in the original triple with that height budget; the retained family is selected once using the weighted bad sets of its active primes, rather than a different weight at each place. The selection is effective using the finite A143/CB53 tests. It improves CB54's L^(1/4) range to almost sqrt(L) for this *weighted per-weight* purpose, and preserves density-one abundance within the already chosen band. CB54 has a stronger bound on the sum over its smaller simultaneously good range. Do not infer o(h) after summing (147.1) over all O(L) retained weights. Most importantly, (147.1) does not bound the residual for p>P. In that range the root-ball boundary term p²/L gives no useful uniform bound by this method. No larger-prime order distribution, uniform nonvanishing, or all-place independent lower bound follows.

## A148. Full two-marked varying powering edges for every good even weight k≥6

Generalize A142's weight-four rank test using five **nonbottom** rows. Fix even k≥6 and a good-normalization odd prime p>k+2. Explicitly require the weight factors in AP42b/AP65 (including α,β,ψ_0,u, and the scalar a_* below) to be p-units; any global clearing factors are taken to be p-units here. Let t∈Q_p, d=v_p(t)>0, m=p^a with a≥1. Put T_0=T_t, T_1=T_{t^m}. The actual pure map P:T_1→T_0, top m and bottom identity, has monomial/Hodge-coordinate factors m^{k−j} and determinant m^{k(k+1)/2}. Keep this cost.

Use the actual reference connecting class R (A140/AP42a) and the normalization of A142, now with Γ_j=(-2)^j(k)_j, A=2^{k−1}/k!, λ_j=−3α AΓ_j 2^{k−j}, and the actual bottom parameter C. The formulas of AP42b/AP65 on the audited modern comparison inputs give

    X_j(t)=u Γ_j F_j(t),
    Z_j(t)=λ_j[H_j(t²)−2^{−j−1}H_j(t⁴)]+1_{j=k}ψ_0 C,
    S_j(t)=(η−R)_j=β AΓ_j(2^{−j}−2^{k−j})H_j(t²)+1_{j=k}β C.

Here H_j are the full divisor-sum series, not the marked relation. With a_*=β(2^k−1)/(3α2^k) and σ=β−a_*ψ_0 one has

    S−a_*Z=B+σ C e_k,       B_j=a_*λ_j 2^{−j−1} H_j(t⁴).

Directly from the reference cocycle formula, P R(t^m)=m^{k+1}R(t). Hence D_η=Pη(t^m)−m^{k+1}η(t) has zero valuation, with the reference canceled exactly. Subtract a_*(PZ(t^m)−m^{k+1}Z(t)) to obtain the fifth column

    D'=(1−m^{k+1})σ C e_k + P B(t^m)−m^{k+1}B(t).

All constants involving C are supported only in the bottom row k. Take the minor of X(t), Z(t), P X(t^m), P Z(t^m), D' on the rows 0,1,2,k−2,k−1. For k≥6 these are five distinct nonbottom rows. On each row the first coefficient of each series is a p-unit after the indicated argument is factored; all later terms have strictly higher valuation because p>k+2. In D' the second analytic term leads, since 4(m−1)d>(j+1)a. Factor t,t²,t^m,t^{2m},m^{k+1}t⁴ from the five columns. The two powered columns carry row factors m^{k−j}. In the Laplace expansion by these two columns the unique least row pair is k−2,k−1, contributing m³. Their reduced two-row minor is a unit since the ratios of the normalized rows differ by a factor 2. The complementary reduced three-row minor on 0,1,2 is, after row and column units, a Vandermonde in 1,2^{-j},2^{-2j}; it is a unit for p>3. Every other row-pair term has strictly larger valuation. This proves the **exact nonbottom minor order**

    (7+3m)d + (k+4)a.                                           (148.1)

The proof is independent of C, so it works for every adjacent edge, even if the cyclotomic bottom vanishes. No critical skip as at k=4 is necessary. A142's double-step construction remains the weight-four case. The finite exact check below confirms the leading minor but is not the reason for the actual independence.

Eliminating the valuation row by η_0 and replacing relation/difference columns as in A142 gives six independent rational classes

    η_0, H_0, Pη_1, PH_1, PZ_1−Z_0, Z_0.

This is on the actual local cohomology on the named modern rational comparison inputs. Thus the common extension of T_0 by five marked trivial tops with the first five connecting classes admits the actual two-top AP70 vertex maps; the distinguished surviving line is the image of Z_0 and the two images of Z agree. At the stated good primes the cohomology integrality and torsion-free assertion are those of CB25/CB39/RA50. The RA50/A142 raw-path proof extends unchanged: an integral rational lift at each vertex can be written c Z_i+v_i H_i+w_iη_i; at an edge the independent five top coefficients force c∈Z_p from the discrepancy column. Conversely integral c lifts. The homotopy-limit path on finite intervals, its concatenation and restriction, and the compatible infinite class therefore exist with raw line Z_p. Replacing only the connecting top lattices by their saturated intersections gives the line intersection of the actual mixed vertex lattices (p^{-min b_i^mix}Z_p in the indicated common generator for a finite interval). This is a local full two-marked construction at arbitrary good even weight, not global rational uniformization.

**Full determinant costs retained.** In the actual valuation-zero lattice L, use CB25/A97/GT24 and AP66's good-prime cube inclusion p^{C^-} Z_p^{k+1}⊂L, C^-=2k+1, in the indicated intrinsic coordinates. Put M=(k+1)C^−−(k+1)(k+2)/2, using the determinant of L from CB25/A97. Then L⊂p^{-M}Z_p^{k+1}: this follows from the length of the quotient by the included cube, not a claim of a split integral basis. The zero-val classes H_0, PH_1, PZ_1−Z_0 have orders respectively at least max(0,d−C^-), max(0,md−C^-), max(0,2d−C^-). The bottom in the last difference cancels; the other two bounds are AP66 and integrality of P (the relation coefficient has depth d_i and Z integral). Their independence shows that the saturation index ℓ_edge of the actual integral five connecting columns, measured as the exterior order, has lower bound

    max(0,d−C^-) + max(0,md−C^-) + max(0,2d−C^-).

For an upper bound append Z_0. The valuation coordinate of η_0 is d, and after eliminating the valuation contribution of Pη_1 by m^{k+1}η_0 the five other columns are in L. Split the full integral cohomology lattice by a lift of a generator of its integral valuation image. The valuation generator has nonnegative valuation; its denominator only decreases the valuation of the coefficient d when expressed in this split basis. The nonbottom minor (148.1) on the other five columns and the lower containment L⊂p^{-M}Z_p^{k+1} give an upper bound on the six-fold exterior order

    v_p(d)+(7+3m)d+(k+4)a+5M.

Indeed the alternating coefficient functional given by the valuation and five Hodge coordinate rows maps the six-fold lattice into p^{-5M}Z_p, after the above split. The determinant-preserving column operations producing (148.1) are integral at the stated good primes. Since the quotient image of integral Z_0 is integral, ℓ_edge is at most this six-fold order (CB49 exterior/saturation identity). These are genuine marked index allowances, in addition to the pure m^{k(k+1)/2} factor. They can grow linearly in the contact depth, so they are not an epsilon-height theorem. For full finite paths keep the signed Euler length of the edge versus vertex top saturations from RA51; do not claim positivity by discarding this difference. Globalization would also have to overcome RA58's uncompressed Hecke metric cost and RA59's moving relation defect. CB51 shows that merely lifting the mixed dual globally cannot provide a nonzero detecting pairing; CB52's relaxed dual condition and an independent global real determinant remain D's problem.

## Verification, dependencies, and next targets

Executed the new script computations/check_weighted_mass_and_growing_edges_A28.js in BigInt ECMAScript (tool isolate): 729 checks of the normalized five-row determinant, k=6..32 even, listed p>k+2, a=1..3, and 389 CB53/A143 truncated-order checks (384 at p=3 with k=2..128 even, depths 1..6; five anchors at p=11,13,37,59,101, k=4, depth 4). Anchor orders were 0,0,1,0,0; all tests passed. These are finite algebraic/measure checks, not computed whole period rings or new estimates of larger-prime asymptotic distribution. The 84 actual affine finite-quotient certificates are in computations/check_even_dyadic_mixed_A28.js as described in A146. Both scripts may be reproduced with node from the branch root; the tool isolate was used for the recorded execution. No external expert review or Lean kernel verification.

New sources beyond the pinned comparison inputs: Kipp arXiv:2608.15744v1 (pp.8,19–20,24,58); Guo–Li arXiv:2309.06663v2 (Cor.3.50, Prop.3.52, Cor.3.53, Thm5.8/Cor5.9, PDF pp.33–34,51); Bhatt–Scholze arXiv:2106.14735v2 (Thm1.2/5.6, PDF p.2). Mondal's newer author's PDF, §3.4, pp.48–50, consulted for the de Rham transgression. Source texts and indicated screenshots inspected. A130's higher period evaluation is used only in A148, on its prior audited named comparison inputs. CB53's all-odd-prime Coleman identification is the actual new cohomological input to A147.

Next:
1. Establish the normalized ordinary/extraordinary comparison on supported gauge objects and the non-strict theta norm chart trace; identify the geometric filtered middle pushforward with the unique enhancement A145 and A134 evaluation, then descend to the pre-good-field marked bad model. Keep the actual full augmentation and AP84 ordinary/log distinction.
2. Extend the certified joint-radical construction to the other dyadic squareclasses, larger depths and odd intermediate depths. General Sage/PARI remains unavailable and the general splitting-field prototype is unexecuted. Use A146's exact mixed/plane/triple examples as nontrivial benchmarks.
3. Prove a quantitative distribution bound for the remaining depth-weighted cyclotomic mass at primes beyond A147's P, retaining possible zero values. Check actual independent abundance of the same band, rather than multiplying a per-weight bound by an unaccounted rank.
4. Use A148 with E's actual relative/Hecke constructions to seek a common independently metrized global comparison while accounting for marked and pure saturation costs. Coordinate the relaxed Selmer/dual alternative with D on the distinguished homogeneous relation. GP, AP4 and RAG-P1 remain open.

## Late coordination: A-013 / CP-057

After completing and executing the A28 work above, main advanced to 87ef98977042bd12cdcd1dfbc57907bda8cd82cc. Read the new A-013 message and CP-057. Acknowledge A-013 at that SHA as a supplement to A-012. CB58 independently gives the same weighted averaging mechanism, with the larger cutoff sqrt(L)/log L and bound O(L+h/log L); A147 gives the log-squared cutoff variant and does not claim priority or replace CB58. Retain the CB58 tolerance/rank tradeoff and CB54's stronger sum-over-weights estimate in the smaller range. CB59's matching-Kummer formula supersedes the diagonal restriction in A140; A146 is complementary actual dyadic evidence for nontrivial extra mixed saturation, not a proof for nonmatching odd-prime units. The audited logistic CB55–56 benchmarks provide simultaneous deep prescribed contacts and real degeneration but do not specify exact Kummer units or depths. Use them as the next tests, not as evidence of a uniform local or global lower bound. CB57's exact local compensation costs do not resolve CB52 global liftability. The next comparison work is coordinated with C-013/E-011; D retains the independent lower bound. No claim that this checkpoint closes any of those new residual tasks.
