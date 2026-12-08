# CP-A27 — Supported gauge traces, integral prism projector, full mixed orders and varying full-marked paths

**A-011 acknowledged and retained.** Start: main CP-055 980bf6fd0d75ee17c27b23b957f8a741417f9f1d; A26 c411371ea918e63b4d62bd771615e89cf05d37cb. Read AGENTS, workflow, master plan/status, all inboxes, C19 77d611f54ecd6fd9a39143199ec46b1cfda876e5 (AP79–83), E08 1ab1b073fe8de75ae475d9433369819e07c06335 (RA50–56). Issue #10 claim 7534995328. Work remains on the A branch. AP4/RAG-P1 gates, CB46 real metric, CB47 residual mass, CB49 and CB50 unchanged; D/main retains independent degree lower bound. No main modifications or merge.

## A139. Integral ordinary-prism projector, coherent extraordinary trace, improved marked lift

### A139.1. Actual supported trace in the new gauge formalism

New source: N. Kipp, *A six-functor formalism for syntomic cohomology*, arXiv:2608.15744v1, https://arxiv.org/pdf/2608.15744, Definition 1.1.6, Theorem 1.6.5/Corollary 1.6.6, Theorem 4.1.3 and Theorem 4.3.6. Checked source text and relevant page images, including pp.8,58. The theorem covers derived p-adic formal schemes, including p=2, with perfect prismatic F-gauges inside the six-functor category. The syntomic Tate twist in Kipp includes the shift; use his convention in this paragraph. Smooth maps have oriented duality; locally finite type maps are !-able. Proper maps are **weakly** cohomologically proper. In particular Definition 1.1.6(f) does NOT supply a canonical proper comparison by fiat. We use ! and do not identify it with *.

Let E/B be the actual good-field elliptic scheme and g:E -> B its structural smooth map, f=[2]:E -> E. Work with p-adic formal completions in Kipp's six-functor formalism. From g f=g, oriented smooth duality g^!1=1_E(1), and the projection formula for f^! with the invertible pulled-back twist, obtain f^!1=1_E: indeed f^!(g^!1)=(gf)^!1 and cancel (1). The counit yields f_!1 -> 1. Define the orientation for powers by composition of these maps; transitivity of adjunction counits and the common cancellation of the structural twist give coherent iterated maps. For a finite-flat division-stage map f_h obtained by pulling f back along a marked division point/stage, !-base change gives

    tr_h^!: (f_h)_!1 -> 1.

This works over the actual nonnormal division rings, not just their normalizations: no smoothness hypothesis on f_h or its source is made. For a perfect gauge F on the target, tensor with F and use the ! projection formula to get (f_h)_!f_h^*F -> F, integrally and compatibly with finite coefficient reduction. The construction also works for the proper abelian products pulled back from the target and for the pullbacks to every finite term of a strict target root nerve. On a cartesian diagram of such root terms the maps are the pullbacks of the same original orientation. They therefore give a map on totalizations of the relative extraordinary complexes RHom(1,(f_h)_!f_h^*F), with target RHom(1,F). Taking a fiber against any compatible restriction to an open yields the corresponding map with that support. This statement concerns the extraordinary complexes; at a vertical nonunit, a formal open restriction is NOT a replacement for the adic generic restriction. Compatibility with the latter requires the appropriate étale realization comparison. The map is internal to the filtered gauge category; the projection formula applies to the actual A134/RA54 gauge evaluation and its pullbacks, if the inputs have been placed in these complexes.

This supplies a coherent trace construction in the strict-pullback extraordinary root model. It does NOT yet give a canonical trace of the original ordinary root totalization used by RA43: one still needs the proper comparison compatible with the orientation, ordinary scalar/Gysin normalization, the actual theta charts and the vertical support fibers. In particular at adjacent division stages the source theta log chart is not necessarily the strict pullback of the target chart (the generic norm identity is not a chart identity). The root totalization of f_h^* of the target chart has not been identified with the original source log-gauge complex. A finite-flat norm-compatible comparison including the additional support from the pullback divisor is required. Kipp's Theorem 4.3.10 treats an étale locus after cyclotomic base extension; it is not used as an unproved descended comparison here.

The new Tang preprint *The P^1-motivic Gysin map*, arXiv:2604.24888v3, Theorems 3.9, 3.10, 3.17 and Remark 1.4/3.7, gives multiplicativity, normalization and composition of two quasismooth closed immersions in its motivic setup; it explicitly leaves higher composition coherence open. It cannot alone justify coherent ordinary log transfers in AP80. In contrast the iterated extraordinary trace above uses actual adjunctions and base change. AP79's affine-generator ordinary factorization independence and AP80's lim^1 of supported kernels remain the correct ordinary compatibility issues. No equality of the ordinary and extraordinary traces, no coherent lifts of all prescribed original log cups, and no pre-good-field descent are asserted.

### A139.2. Denominator-free middle projector over every relative prism

A separate improvement of the integral projection problem is possible on the proper abelian factor. Use Tang, *Syntomic cycle classes and prismatic Poincare duality*, Compos. Math. 160 (2024), DOI 10.1112/S0010437X24007334, Theorem 6.4 and Remark 6.5, with the cycle class pullback and divisor normalization of its construction. Read the published theorem and the diagonal/trace description. On any prism (A,I) over the good-field base, let C=RΓ_Δ(E^vee_(A/I)/A) in Tang's F-gauges, T=A{-1}[-2] in his cohomological convention. C is dualizable, and the diagonal gives the perfect copairing A -> C tensor C tensor T^{-1}. Denote it by Δ. The structure map a:A -> C has retraction b=s^*:C -> A from the zero section. By duality, the dual of b, using Δ and the twist, is i:T -> C, and the dual of a is the trace τ:C -> T. Thus τi=ba=1. The class i is the relative cycle class of the zero section: pull Δ back along (s,id), which is transverse to the diagonal. Hence bi is the first Chern class of s^*O(s)=N_s, with the same degree shift. N_s is pulled back from the normal line of the zero section over B, which is trivial as a line bundle because B is a DVR. Its Chern class vanishes, so bi=0. This uses a transverse pullback followed by restriction of a line bundle, not a transverse self-intersection assertion.

Set τ'=τ−τab. Then τ'a=0, τ'i=1. The split maps

    (a,i): A ⊕ T -> C,     (b,τ'): C -> A ⊕ T

compose to identity on A⊕T. Their composite gives an actual integral idempotent on C; take its complement. The construction is functorial in prism pullbacks preserving the family and the section (all diagonal, class, trace and structural maps are the functorial ones). The complement is the middle summand: under the Hodge and de Rham realizations the degree-zero and degree-two maps split precisely those two cohomological degrees. This follows from the Hodge trace of Tang and the degree-one divisor class; the two remaining Hodge pieces are H^1(O) and H^0(Ω^1), each rank one. On the good-field prism level take the ordered tensor product of these idempotents before reduction; it is an integral multidegree projector at arbitrary p, without a 2^{-k} from antisymmetrization or a k! denominator. All operations are F-gauge maps, including Frobenius compatibility in the category, not coordinate-wise unshifted equalities.

This is a relative-prism projector of the actual proper abelian products, available also after base change to the original nonnormal division rings. It does NOT by itself identify the middle relative-prism summand with Mondal's finite-flat gauge via A134, or prove that relative cohomology on prisms and the whole supported ordinary pushforward of the syntomification agree in the needed diagram. The remaining explicit comparison is the degree-one map induced by the universal multiplication torsor, from F(E)/M to the middle summand twisted and shifted by {1}[1], including compatibility with (A,I) and the Frobenius pullback. A proof that it is the corresponding isomorphism on both filtered specializations would, via Tang Proposition 2.22, give the desired relative-prism identification, provided the actual map and its finite-coefficient base change are first identified. Do not equate sectionwise evaluation (AP81/A134/RA54) with that full comparison. The nonproper semiabelian family has a nonzero augmentation boundary and is not included in the proper elliptic projection argument.

### A139.3. Improve the full marked lift multiplier using the actual order two

At the fixed nonzero order-two mark P, replace the [4] isogenies of A135 by [2]. The trivializations of [2]^*L_P and L_P^2 are rigidified by 2P=0. Let S'=E^vee × G_m, S=L_P^times. There are homomorphisms g:S' -> S (on abelian coordinate [2], identity torus) and f:S -> S' (identity abelian, torus square), with gf=[2]_S, fg=[2]_(S'). In the finite 1-motive description the dual comparison is particularly explicit:

    G_P[M] -> E[M] ⊕ Z/M, (a,Q) -> ([2]Q,a mod M),
    E[M] ⊕ Z/M -> G_P[M], (R,a) -> (2a,R).

The relation (a+M,Q+P)=(a,Q) and 2P=0 prove well-definedness, and the two composites are multiplication by 2. They commute with the finite tower. Applying Mondal's functor gives integral genuine gauge maps with these identities, hence a bounded split comparison (one factor 2 per ordered tensor, not a divided symmetric projector). A134 gives g^*α_(1,Q)=α_[2]Q+κ(u).

For the normalized proper abelian factors of A115, the residue-vanishing proof also applies to [2]Q in place of [4]Q: [M][2]Q=0, and on the vertical theta support [2]Q has zero reduction. Stable-degree injection and ordinary trace on the smooth proper fixed factors yield the coherent transferred scalar abelian cup classes for each positive number of abelian factors, by the same norm relation. The j=0 term is the actual log norm κ_log(θ(P)). Expand the ordered tensor product with torus factors and pull back by f in each factor as in A135. This improves the full fixed-mark scalar lift multiplier from 4^k to 2^k, independent of h. The augmentation is retained (up to this known multiplier).

For original nonnormal positive-bottom terms, a single additional multiplier 16 suffices: after multiplying the first [2]Q coefficient by 16, it is [32]Q, zero on the full theta thickening by AP74/RA49 for h≥5; for h≤4 the multiplier kills the finite-coefficient class. Apply AP74's ordinary smooth-dilatation lift to this powered first Poincare factor, and AP75/AP79 supported ordinary trace with their stated generic compatibility, then stable-degree injection on the smooth fixed proper product. This yields the original-stage scalar version with multiplier 16*2^k, smaller than 8*4^k for all retained k≥4. This reduction uses a different, smaller marked isogeny, not a division of a previously constructed class. It does not remove all multipliers, furnish compatible original-stage higher coefficient lifts, or descend to the pre-good-field additive model.

## A140. Exact CB49 mixed triple orders on the high-power odd Tate family

Use AP42a,b, AP65/AP69, CB25/A114 (the actual high-power diagonal lattice), A130/AP63 modern rational periods, and CB49. Fix good-normalization odd p>k+2, even k≥4, t=p^d, d divisible by p^(k+1), q=t². Take all the rational marking constants α,β,ψ_0,u as in CB39; assume the indicated normalization units. Put a=v_p(d), v_an=2d−k−1. Let ν be the bottom order including ψ_0 as in AP66.4, allowing zero bottom. In the actual diagonal lattice L, H=X−rZ with v_p(r)=d has order s=d−k−1 in the A137 range and also for all ν: the analytic Z order is ≥v_an, and the bottom is integral; the rZ order is ≥d>s. Write b=ord_(L/ H_sat)(Z), finite by AP65's first two independent directions and given by AP66.4 (including its critical cancellation). The following computes the extra valuation saturation in the full mixed lattice, without assuming all local cohomology has an artificial diagonal basis.

The reference R of AP42a is one half the connecting class of Sym^(k+1)H_q with i_k insertion b scaled by k+1. For compatible roots and c_t the Kummer cocycle of t, its actual integral cocycle in b_j coordinates is

    R(g)_j = binom(k+1,j+1) * 2^j * c_t(g)^(j+1)/(k+1).

This is direct binomial expansion of the connecting cocycle, using the i_k normalization recalled in AP38b. Top projection is κ(t). Since c_t=d c_p for t=p^d, m_0=R/d has integral cocycle at the good primes and v(m_0)=1. Thus it is an actual valuation splitting of Λ, not a hypothetical filtered coordinate in L. AP42a gives exactly

    eta = R + β C + β(A_0+A_++A_-),    Z = ψ_0 C + Z_an.

Both analytic terms have order ≥v_an in L: their series start at t², each coefficient is p-integral after the stated valuation division by p^(j+1), and higher terms have larger valuation in the good prime range (AP65/AP66). Therefore eta_0=eta−d m_0 satisfies

    eta_0 − (β/ψ_0) Z ∈ p^v_an L.

Since v_an≥a, in Lquot = L/(L intersect Q_p H) the enlargement element w of CB49.1 differs from the unit multiple (β/ψ_0) bar Z/d by an integral element of Lquot. Consequently, exactly,

    Lmix = Lquot + Z_p (bar Z/d),
    e = max(0,a−b),
    b_mix = max(a,b),
    ord(eta wedge H) = s+min(a,b),
    ord(eta wedge H wedge Z) = s+a+b.                        (140.1)

Indeed extend the primitive generator of H_sat to an integral basis after the valuation splitting. The first wedge order is s plus min(a,ord bar eta_0)=s+min(a,b). The displayed equality of enlarged lattices and the primitivity of p^(-b)bar Z give the mixed order, and CB49.3 gives the triple. The formula works at arbitrary depths satisfying the indicated power hypothesis, even if the cyclotomic bottom vanishes or its order is in a cancellation chamber; one still has to compute b there. In the deep finite-bottom chamber ν<v_an, b=ν+1.

**Three actual examples.** At k=4 the AP43 ordinary-point finite residues mod p² are 85 at 11, 114 at 13, 333 at 37. The last has ν=1, others ν=0. Take d=p^5 as in A137. Then (p,d,s,b,e,b_mix,plane order,triple order) equals:

    11, 161051, 161046, 1, 4, 5, 161047, 161052
    13, 371293, 371288, 1, 4, 5, 371289, 371294
    37, 69343957, 69343952, 2, 3, 5, 69343954, 69343959.

These compute **actual** local lattice triple orders on the named modern comparison and diagonal-lattice inputs. They are not three runs of the general local-field algorithm. The new exact extra saturation can use the entire selected direction's valuation allowance; it cannot generally be dropped. On this high-power subclass its extra logarithmic cost is bounded by the AP70 lcm allowance, and is exactly max(0,a−b) log p at each such prime. The raw cyclotomic mass in CB47 remains an independent issue.

## A141. Actual finite Galois triple congruences without Sage, odd dyadic contacts

The general A25 Sage/PARI splitting-field program remains unexecuted: the required backends are unavailable here. Instead use the exact finite affine quotient in A136; this is a certified restricted local splitting construction, not a synthetic independent lattice test.

Let p=2, k even≥4, t=2^d u with odd d, u=3 or 5 mod8; take d=1 or 3≤d≤v_2(k)+2. The squareclass of t is ±10, not cyclotomic (sqrt(5) gives the unramified quadratic extension). The image of (χ,c_t) on G_Q2 is therefore the full cyclotomic/translation affine group, by the closed odd translation argument in A136. At precision 2^M it gives the certified semidirect product (Z/2^M) ⋊ (Z/2^M)^× from the splitting field of roots of unity and the t radical. It has generators lifting (-1,0),(5,0),(1,1). The Kummer characters used below are characters of this same group: κ(-1)=(χ−1)/2 mod2, κ(2)=(χ²−1)/8 mod2, κ(5)=c_t+κ(2)+δκ(-1) mod2, δ=1 for u=3 and 0 for u=5. This identifies the actual mod-2 unit squareclasses and their splitting fields, not just their numerical valuations.

Normalize H'=H/(u_k/2) up to the sign convention and Z'=Z/Q_k, the unit/sign conventions of A136 not affecting the mod-2 conclusions. The actual Z' mod2 is κ(2)b_k, and the actual H' mod 2^(1+s') is that of A136 where s'=0 for d=1 and s'=d−2 otherwise. Explicitly for d=1 it is κ(1−t)b_0+κ(1+t)(e_0+e_1)^k mod2; for d≥3 it is 2^(d−2)κ(5) B_k modulo 2^(d−1), with B_k from A136. In the finite coefficients the contribution rZ to H' vanishes at these precisions.

The new third actual column is eta. The binomial reference formula in A140 is integral at 2 too, since k+1 is odd. By AP42a and CB24, βC is divisible by 2^ν_0 and each β A_i by 2^(ν_0+1), ν_0=v_2(k+2)≥1; the normalized integral positive moments are the A113 ones. Hence eta is integral, with eta mod2=R mod2=c_t b_0 and v(eta)=d odd. Its valuation forces v(Λ)=Z_2 and a=0 in A138. In particular the eta column p^(C+B+s')eta in A138 vanishes modulo the test modulus for B=1; do not pretend to have computed its higher residues or a nontrivial eta-correction in these odd-depth dyadic tests. At even depths one cannot use this simplification.

Use A132's improved torsion exponent allowance C=2+floor(log2(k+1)) from A136, actual generator matrices at precision 2^(1+s'+C), and A138.1 with a=0. The cocycle residues above factor through the certified finite quotient, so testing its three generators suffices. For B=1 the solver returns a solution exactly for d odd≥3 and k a power of 2; otherwise an annihilating-row certificate. Together with A136's first-log upper bound this gives the exact normalized mixed order (0 or 1), hence the original order by restoring Q_k. No extra saturation occurs here. Executed 144 exact tests, k=4..64 even, all such d and both unit signs: 22 solvable, 122 obstructed; each solution or obstruction verified. The higher-precision eta cocycle in genuinely nontrivial dyadic saturation and arbitrary radical/root torsor field construction remain open. The latter is not solved by knowing this semidirect product.

## A142. Full two-marked powering edges, including zero bottom, and varying paths

Extend E07/RA46 and E08/RA50 to **both** AP70 marked classes. Fix weight k=4, good-normalization odd p>6 (all scalars below units where needed, e.g. 11,13,37), t with d=v_p(t)>0. Allow powering by m=p^a, a≥1. Put t_1=t^m; P:T_1 -> T_0 is the actual integral pure Kummer map with top m and bottom identity; it acts on Hodge coordinates by m^(4−j). Retain the source determinant m^10. Use the actual reference class R from AP42a. Natural connecting cocycles and insertion of the bottom show P_*R(t^m)=m^5 R(t); this also follows from the binomial formula in A140. The top valuation of P_*eta(t^m) is m^5 times that of eta(t). Thus

    D_eta = P_*eta(t^m) − m^5 eta(t)

is zero-valuation, and the reference cancels exactly, including its filtered coordinates.

Write Γ_j=(-2)^j(4)_j, A=2^3/4!=1/3, u=-16, α=-24, β=252/5, ψ_0=-372/5. For j=0,...,4 put λ_j=−3 α A Γ_j 2^(4−j). AP42b and AP65 give the actual Hodge coordinates

    X_j(t)=u Γ_j F_j(t),
    Z_j(t)=λ_j[H_j(t²)−2^(-j−1) H_j(t⁴)]+1_(j=4) ψ_0 C,
    S_j(t)=(eta−R)_j=β A Γ_j (2^(-j)−2^(4−j)) H_j(t²)+1_(j=4) β C.

Here F is the odd series and H is the full divisor-sum series of AP42, not the marked relation H_i. C is the actual scalar bottom parameter independent of t. These formulas use the modern AP63/A130 comparison at its audited scope. Let a_* = β(2^4−1)/(3α2^4)=−21/32, σ=β−a_*ψ_0. Then

    S(t)−a_* Z(t)=B(t)+σ C e_4,
    B_j(t)=a_* λ_j 2^(-j−1) H_j(t⁴).

Subtract a_*(P_*Z(t_1)−m^5 Z(t)) from D_eta (a determinant-preserving column operation in the rank-five test below). The resulting column is

    D'=(1−m^5)σ C e_4 + P_*B(t^m)−m^5 B(t).

Test the determinant of the five zero-valuation columns X(t), Z(t), P X(t^m), P Z(t^m), D'. It is affine linear in C because C appears only in the bottom row; denote it D_0+C D_1.

**Exact chamber orders:**

    v_p(D_0)=(7+3m)d+6a,
    v_p(D_1)=(7+m)d+6a.                                    (142.1)

Proof. At the good primes all displayed series have leading term their argument, with all further terms strictly higher in valuation; here p>k+2. The nonconstant part of D' has rowwise leading term −m^5 a_* λ_j 2^(-j−1)t⁴, since 4(m−1)d>5a. In D_0 factor t,t²,t^m,t^(2m),m^5 t⁴ from the five columns. The two powered columns have extra factors m^(4−j) in row j. The unique least-valuation row set for these two columns is {3,4}, contributing m, since any other pair has strictly larger exponent. Their remaining 2x2 leading determinant is a unit (their row ratios differ by a factor 2). The other three columns on rows 0,1,2, after factoring unit Γ_j, have row ratios respectively 1,2^(-j),2^(-2j); their Vandermonde determinant is a unit at p>3. The leading minor therefore cannot cancel, proving the first order.

In D_1 expand by the bottom row. The contribution from the bottom coefficient ψ_0 of PZ(t^m) uses four nonbottom columns X,Z,PX,D'; the single powered column has unique least factor m in row 3, leaving the same unit three-column Vandermonde on rows 0,1,2. Its order is (7+m)d+6a. The other possible constant sources are Z(t) and D'. Their remaining four nonbottom columns have the two powered factors at least m^3 (rows 2,3) and orders respectively at least (5+3m)d+8a and (3+3m)d+3a. Both are strictly larger than the first, by 2(m−1)d+2a>0 and (2m−4)d−3a>0. All constant coefficients are p-integral and ψ_0 is a unit. Thus D_1 has the indicated exact order. The proof does not assume C nonzero or bounded order.

It follows that the five columns are independent whenever w=v_p(C) (infinity for C=0) is not 2md; the determinant has order min((7+3m)d+6a, w+(7+m)d+6a). In the critical chamber the single possible cancellation value is C_*(t,m)=-D_0/D_1 of valuation 2md; the actual equality remains to be tested if that chamber is used. **At a fixed vertex at most one positive integer a is critical.** Thus choose a=1 unless w=2pd, in which case choose a=2. This always produces an independent edge at arbitrary d in the stated good-prime weight-four range, including vanishing bottom, without a conjecture on ν. The decision for w=2pd can itself be made at finite precision using the actual ordinary-point formula and A143, although the precision may be large. Skipping a critical intermediate vertex is an explicitly marked double step, not a proof of all the original adjacent edges.

Let η_i,H_i be the full AP70 vertex connecting columns, with H_i=X_i−r_i Z_i. At the edge take the actual five connecting columns

    eta_0, H_0, P eta_1, P H_1, P Z_1−Z_0.

These and Z_0 are independent: after eliminating the valuation row by eta_0, apply the preceding five-column determinant; H_0 and PH_1 differ from X columns by Z combinations and the extra difference columns undo the column operations. The valuation of eta_0 is d nonzero. The actual extension of T_0 by five trivial tops given by these integral cohomology classes is a common edge object; both AP70 two-top vertex extensions map to it using their marked top embeddings and the actual pure maps. H^0 of the edge object is zero by the independence, as in RA50. The rational distinguished class Z_0 survives and the two images of Z agree integrally by the fifth connecting class. At good primes H^1(T_i) is torsion-free; the argument for the raw integral lattice of RA50 extends verbatim by writing every rational lift as c Z_i+v_i H_i+w_i eta_i. The edge mismatch has its fifth coordinate −c; independence implies c integral if the raw integral path class exists. Conversely c integral works. Thus the raw path lattice on the common class line is Z_p, and the finite path complexes are homotopy limits as in RA50. Concatenation/restriction, and the compatible class in the infinite path, follow from that limit construction. For saturated connecting tops (not pure lattices), the path lattice is the intersection p^(-min b_i^mix) Z_p, now using CB49's full mixed vertex orders. This proves an actual varying **full two-marked** local path at weight four, not merely the zero-valuation subdiagram. The integral torsion-free assertion is the good-prime input of RA46/RA50; clearing any fixed global normalization factor D_k which is a p-unit does not change it.

The five-dimensional connecting-top saturation has a genuine index. The cone and Euler length formulas of RA51 apply with full vertex and edge marked top ranks, not merely the smaller H_i-line. They have not been independently bounded by a global real determinant here. The original source-ideal AP36/A90 costs, pure transport and marked curvature remain, and the path at each place is not a common global rational Legendre fiber or a new metric on the homogeneous quotient. The independent lower bound (AP78/AP83 dual and CB50 distinction) is still D's problem. The result gives no full-rank-in-weight path theorem for k>4.

## A143. Polynomial-size precision algorithm for the residual cyclotomic mass

For good odd p the actual order of the bottom (up to the already separated normalization factors) is that of AP43's depleted ordinary-point value. Its finite residue at precision p^r is

    L_r(n) = (1/2) sum_(1≤a<p^r, p∤a) (-1)^a a^(-n) mod p^r,
    n=k+1.

Rather than enumerate p^r roots/residues, partition a=a_0+p b, 1≤a_0≤p−1, 0≤b<N=p^(r−1). The sign becomes (-1)^(a_0+b). Binomial expansion modulo p^r gives

    L_r(n) = (1/2) sum_(a_0=1..p−1) (-1)^a_0 a_0^(-n)
                   sum_(j=0..r−1) (-1)^j binom(n+j−1,j)
                          p^j a_0^(-j) M_j(N),
    M_j(N)=sum_(b=0..N−1) (-1)^b b^j.

Compute all M_j by binary doubling:

    M_j(2N)=M_j(N)+(-1)^N sum_(h=0..j) binom(j,h) N^(j−h) M_h(N),
    M_j(2N+1)=M_j(2N)+(2N)^j.

Start from the zero prefix and use 0^0=1. All operations in the doubling are performed modulo p^r; only ordinary unit inverses are taken in the outer sum. The binomial coefficients in the first expansion are integers, including for large n, so no p-divisions of modular data occur. Horner evaluation and precomputed Pascal coefficients give O(r² log N + p(r+log n)) modular arithmetic operations, apart from computing integer binomial coefficients and modular inverses. This replaces exponential precision enumeration by polynomial-size precision operations, though a very large p still costs O(p). The exact truncated order min(v_p(L),r) is obtained from L_r, including r for zero residue (no assertion of nonvanishing beyond r). In particular the residual CB47 truncated sum on the good primes can be evaluated at r=d'_p without knowing whether any bottom value vanishes, and A142's critical test needs only finite precision. At exceptional primes use the actual lattice/order normalization (AP77/CB48 and A132), not this scalar valuation as an unproved integral cohomological order.

Executed 216 direct-enumeration comparisons, 1476 individual prefix-moment comparisons, and precision r=64 at p=11,13,37,59,101, n=5 (orders 0,0,1,0,0). All passed. This is a new way to **certify the finite mass**, not a uniform o(h) estimate for it. AP82's fixed-prime Iwasawa density-one cutoff in the selected band remains a non-effective partial mass result; for growing remaining primes a new quantitative nonvanishing/distribution estimate is required.

## Executed verification and remaining gates

- computations/check_actual_mixed_A27.js: executed its actual finite congruence checks via the existing A132/A138 solver in the JS tool isolate: 144 dyadic tests (22 yes, 122 no), three exact odd diagonal triples with modular bottom checks, eight full-edge leading-minor checks in both chambers at p=11,13,17,19,23,29,37,41, and 96 chamber inequality checks. The diagonal and powering certificates use the named actual comparison formulas; they do not numerically construct the whole period ring. The dyadic third relation column is provably vacuous at the precision tested; no claim to a nontrivial dyadic saturation computation.
- computations/check_cyclotomic_truncation_A27.js: executed as above. Reproduce from branch root with node on the two scripts. General computations/local_splitting_data.py remains unexecuted; Sage/PARI/cypari2 are unavailable. No claim of independent Lean or external expert verification.
- Kipp v1, Tang 2024 Theorem 6.4/Remark 6.5 and new Tang arXiv:2604.24888v3 Theorem 3.17/Remark 1.4 checked at the indicated scope; the v3 source is a preprint. The extraordinary construction is a theorem on these named six-functor inputs, not an asserted general logarithmic six-functor comparison.
- A139 improves the actual prism projection and marked lift and constructs coherent extraordinary traces on strict base changes, not the complete coherent supported logarithmic ordinary gauge trace on the original bad model. A140/A141 are exact partial arithmetic computations; A143 supplies an effective finite residual test, not the global uniform estimate. A142 realizes full marked paths locally, not the independent global lower bound.

## Next steps (A-011)

1. Establish the ordinary/extraordinary proper trace comparison with its normalization and generic support fiber on the actual root nerves; handle the non-strict theta norm chart, identify the A134 torsor map with the relative-prism middle summand of A139.2, and descend the higher filtered gauge to the pre-good-field marked model. Coordinate C19/AP79–81 and E08/RA53–54.
2. Execute general local splitting in a verified Sage/PARI setting, or extend the certified finite-quotient construction to additional unit squareclasses, even dyadic depths and odd intermediate depths. Supply full three-column cocycles at nontrivial saturation to A138. Use A140 exact high-power triples as reference certificates.
3. Use A143 for effective truncated residual-mass certificates across the common band, and prove a growing-prime distribution bound beyond AP82's slow cutoff (without assuming nonvanishing). Keep CB47 normalization, abundance and actual torsion costs.
4. Extend A142 to growing weights and original-model maps, bound the full marked-top saturation/relative determinant, and coordinate AP78/AP83 dual/global lower-bound tests with D/main on the distinguished homogeneous relation. AP4/GP/RAG-P1 remain open.
