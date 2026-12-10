# AKS9–13 — Ramified prismatic base charts, primitive coupled log direction and the finite-real obstruction

F0.7a / F0.5c-D, CP-072. Pinned CP-071: f1a735fc8bcd888c02f332cba043c35c1f5d503e. This is a construction of compatible **local** arithmetic base charts and actual marked cotangent maps, not a global Weil-type space. It addresses AKS6's lost relation direction and AKS5's independently bounded degree separately; it does not identify a torsion base differential with FL19's primitive cohomology residual.

## AKS9. A ramified prism tower with genuine different-endpoint maps (proved)

Let k be a finite perfect residue field of characteristic p, W=W(k), and let E(T)=T^d+p A(T) be an Eisenstein polynomial, A(T) of degree less than d, A(0) a unit. Choose compatible roots pi_n with pi_(n+1)^p=pi_n and E(pi_0)=0. Put q=p^n, D_n=dq, E_n(T)=E(T^q), A_n(T)=A(T^q). Write

    P_n = (W[[T_n]], (E_n(T_n))),  phi(T_n)=T_n^p,
    B_n = W[T_n]/(E_n(T_n)) = O_{K_n}.

Use Witt Frobenius on W. Each E_n is Eisenstein, so B_n is the complete DVR with uniformizer pi_n and absolute ramification D_n. These are bounded Breuil–Kisin prisms (Bhatt–Scholze, *Prisms and prismatic cohomology*, [Example 1.3(3)](https://www.math.uni-bonn.de/people/scholze/prisms.pdf), pp. 2–3 of the preprint, inspected; see also Definition 1.1 and Proposition 1.5). Indeed delta(E_n) has unit constant residue, E_n is regular, and the complete prism condition holds. The ring-direction maps P_n -> P_(n+1), T_n -> T_(n+1)^p, identity on W, are actual maps of delta-rings carrying the specified ideal exactly onto the next ideal. They are finite free of rank p on the ring and quotient: group the series by T_(n+1)-exponent mod p. Compositions are strict. Give each quotient the log chart N -> B_n, 1 -> pi_n; on the monoid the transition multiplies by p. These are coherent relative Frobenius-scaling maps preserving the characteristic-zero embeddings and the actual prism ideals. For k=F_p the ring transition has the same formula as Frobenius with a changed target ideal. For general k it fixes W, hence is the relative variable-power map, not absolute Witt Frobenius; an absolute semilinear version must twist the coefficient polynomial. In particular do not assert that the endomorphism phi on one P_n preserves its ideal, or that B_n has an absolute log Frobenius endomorphism.

Every finite extension of Q_p can be used as initial K_0 by taking its maximal unramified subfield and an Eisenstein uniformizer; in particular this construction is available over the actual good fields of FL20/23. No Galois action on a chosen radical tower, functorial independence of uniformizer, equality with the actual intrinsic coarse log-prismatic site, or descent to the original wild model follows. A groupoid for gluing different uniformizers/roots and actual ramified Cech intersections remains necessary.

## AKS10. Exact logarithmic different, marked cones, and surviving relation (proved)

In the following computation the log cotangent is over W with trivial log structure, unless a vertical log base is expressly specified. Since B_n is finite over W, use the ordinary log-polynomial presentation with regular relation E_n (localize where A_n is a unit). The log cotangent is the complex

    C_n = [ B_n --g_n--> B_n ],  g_n = pi_n E'_n(pi_n),

in degrees -1,0. This is the same regular log-presentation calculation as FL25, now with the actual ramified field. Set

    h_n = D_n - pi_n A'_n(pi_n)/A_n(pi_n),
    g_n = -p A_n(pi_n) h_n,
    delta_n = v_{pi_n}(E'_n(pi_n)).

The second identity follows by substituting pi_n^D_n=-p A_n(pi_n). The valuation of the ordinary different is delta_n by the monogenic different formula. Consequently

    v_{pi_n}(g_n) = delta_n+1,
    v_{pi_n}(h_n) = delta_n+1-D_n.

In particular the latter is nonnegative. The vertical base with log generator p has cotangent [B_n --p--> B_n] after pullback; its log morphism sends p to pi_n^D_n times the unit -1/A_n(pi_n). Use this very unit (not an independent formal monoid equality). The induced chain map to C_n has degrees -1,0 given by -1/A_n(pi_n), h_n. Indeed the relation of the vertical chart maps to -E_n/A_n, and the log differential of its generator is h_n. The first coefficient is a unit; cancellation in its cone gives the relative log cotangent over (W,p) as [B_n --h_n--> B_n], up to an overall sign of the presentation. Thus the absolute log length delta_n+1 splits into the reduced-prime length D_n and the actual logarithmic ramification length delta_n+1-D_n. These are intrinsic lengths of the specified complexes, not a declared positive degree.

The exact derivative formula in the tower gives

    delta_n+1 = p^n(delta_0+1) + n D_n,
    (delta_n+1-D_n)/D_n = (delta_0+1)/d - 1 + n.

For example, the last expression starts at zero for a tame initial extension and increases by exactly one at every radical step. It is the normalized log-different contribution in units of log p. This is a growing **determinant** charge on this tower; it does not contradict FL24's uniform evaluated comparison over its fixed good field, nor imply that every coherent descended coefficient must pay the entire tower charge. It precludes simply dropping this relative cotangent term when using these very determinant lines. A proposed normalization by p^n requires an actual comparison of lattices: the multiplication index is nD_n, exactly the term removed.

For multiple actual rational marked coordinates t_i=u_i p^{e_i} (u_i in W^*, e_i positive), use a log-polynomial source with one monoid generator t_i for each coordinate. Pull back its free logarithmic cotangent to B_n. The natural map of rank m into C_n in degree zero is the row (e_i h_n); this follows using the actual log unit u_i(-1/A_n)^e_i and monoid exponent D_n e_i. The relative cone is

    K_n = [ B_n^{m+1} --(g_n,e_1 h_n,...,e_m h_n)--> B_n ].

For w_n=min(D_n, min_i D_n v_p(e_i)), its H^0 torsion has length v(h_n)+w_n. Its H^-1 is free rank m, with projection index D_n-w_n in the marked source B_n^m. Proof: factor h_n out of the row and note g_n/h_n=-p A_n is p times a unit. The image of the row has valuation v(h_n)+w_n. Projection is injective since g_n is nonzero and its image is the kernel of the row (e_i h_n) modulo g_n. These two lengths sum to delta_n+1. If any e_i is a p-adic unit (or the set of contacts contains two consecutive integers), the free projection carries exactly one normalized prime and the remaining torsion is precisely the log different. If every e_i is divisible by p, the free projection is primitive but its missing charge remains in H^0.

These cone presentations are compatible with the **actual** marked section lifts to the log-polynomial ambient rings: use t_i -> u_i(-T_n^D_n/A_n(T_n))^e_i. They compose under T_n=T_(n+1)^p. The relation E_n maps to E_(n+1), the suspended source log coordinates are unchanged, and dlog T_n maps to p dlog T_(n+1). The chain maps K_n⊗B_(n+1) -> K_(n+1) are therefore degree -1 identity on all m+1 coordinates, degree 0 multiplication p; the differential commutes since g_(n+1)=p g_n and h_(n+1)=p h_n under the embedding. This is different from the proper integer-thickness contractions in AKS6, where the relation coordinate was killed.

After derived residue-field pullback (using Frobenius-twisted reduction for the FW comparison), the differential is zero at all n>=1 since h_n is divisible by p. Hence for n>=1 the transition is an isomorphism on H^-1=k^{m+1}, zero on H^0=k. By AKS6 (on the Mao pointed log FW input) the same holds for the **underlying relative** FW cofiber on these charts. In particular the ordinary derived relation coordinate can be preserved along a genuine Frobenius-scaling prism tower. This statement concerns the relative cone, not the absolute FW pointed class; it does not produce a rational period or a nonzero global comparison by passing to the residue-field colimit. The growing log different and the need for the full equivariant ramified nerve remain binding.

## AKS11. Primitive base differential from the actual two lifts and root (proved)

Use the actual small rational cusp coordinate t=p^e u, u a p-unit, on the root Legendre moduli section; write t_0=t^p and t_1=1-(1-t)^p, the two distinct FL4 lifted values. For odd p and e>=1, or p=2 and e>=2, the binomial expansion gives

    t_1 = p t V(t),     V(t) = (1-(1-t)^p)/(p t) ∈ 1+p Z_p,
    v_p(t_0)=pe,        v_p(t_1)=e+1.

The last power t^{p-1}/p in V has valuation (p-1)e-1; the other nonconstant terms have valuation at least e. In particular V is a unit on the stated domains. At p=2,e=1 the formula need not be a unit and t_1 may even be zero; use the root alone, whose contact is one.

In the reduced log base S_1 of AKS2/3, the three pulled-back log cusp directions have H^0 FW coefficients e, pe, e+1 in the canonical basis d^flat(p); the unit term disappears because d(p)=0. Therefore the difference of the root and second lift with the specified order t_1 minus t is exactly the primitive coefficient 1 at **every** contact in the stated domains. This is still true when p divides e. It is a nonzero common-base operation on the direct sum of the three pulled-back moduli log lines, using their specified cusp frames, not a canonical subtraction of arbitrary global line sections. At the exceptional dyadic contact e=1 the root already supplies 1. These frames are those of the selected three-cusp moduli charts; a unit change of local cusp equation does not alter the reduced FW coefficient, since a unit has zero log differential on S_1. No choice of a fake marked relation is used.

On a common ramified B_n chart the ordinary log coefficients of these same three maps are e h_n, pe h_n, (e+1)h_n. The difference is h_n, not a primitive unit when the log different is positive. The marked relative cone in AKS10 has w_n=0, free projection index length D_n, and torsion length v(h_n). At reduced level over its residue field the base direction vanishes if h_n is nonunit; the actual relation survives as in AKS10. This exactly isolates the normalization and ramification needed to move the primitive reduced-prime differential through the actual wild local chart. It is not a new scalar normalization of the whole FL19 object. Retain the three local coefficients and common bottom, actual nonabelian phase, both cup constraints, and original localization map. FL19's arithmetic residual is not proved to equal this base differential; its ordinary global coefficient obstruction still applies.

A fixed common chart S_r for all three marked values requires r|e and r|(e+1), hence r=1. By AKS4 there is no fixed-chart absolute log Frobenius at precision p². This provides a concrete reason to use different endpoint prisms/log deformation groupoids instead of requiring a simultaneous fixed-chart lift of all original maps.

## AKS12. Actual local logarithmic comparison of the modified second endpoint (proved on FL3/16 connection input)

The following refines the marked groupoid test at the actual cusp rather than pretending that the FL4 two endpoints have the same characteristic monoid map. On the chart t=p w (p odd), over the p-adic completion of Z_p[w] and with log generators p,w, write

    Z=t^{p-1}/p=p^{p-2}w^{p-1},    V=V(pw),
    t_0=p t Z,   t_1=p t V,        t'_1=Z t_1=t_0 V.

V is an integral polynomial in w, reducing to 1 mod p. Thus both original t_0 and t_1 define log chart maps to the cusp; they have different log exponents. The third map t'_1 has the same monoid exponents as t_0 and differs by the principal unit V. The chart t=4w also gives these factorizations at 2 in the domain e>=2, with V=1-2w and Z=2w. The correction divisor has at the original arithmetic contact the exact length

    v_p(Z)=(p-1)e-1.

In particular the principal ideals (t'_1)⊂(t_1) have quotient length (p-1)e-1, including the dyadic chart. A comparison that restores this literal contact ideal after this modification must account for its divisor; this is not a theorem that every alternative derived comparison pays that cost. It is important that t'_1 is not the original second endpoint.

For odd p, FL3's actual Legendre Gauss–Manin connection extends in the selected cusp parameter t with basis omega,eta and logarithmic operator D=t∂_t:

    nabla_D omega=(eta-t omega)/(2(t-1)),
    nabla_D eta=t(eta-omega)/(2(t-1)).

Use the actual local Legendre model with parameter t, and the stated rational-form/logarithmic extension. In another cusp coordinate retain its change of elliptic model and possible splitting twist; no global rational isomorphism of all three curves is inferred. The operator is integral on the small p-adic cusp disc, and the eta coefficient of nabla_D omega is a unit. Its trace is zero.

Write l=log_p V and s=v_p(V-1)=v_p(l) (infinite if V=1). The analytic logarithmic Taylor isomorphism between the two equal-monoid evaluations t_0 and t'_1 is

    T(e at t'_1) = sum_{j>=0} l^j/j! * (nabla_D^j e at t_0).

Indeed exp(l)=V, so the scalar Taylor series is the multiplicative translation t->t V. The connection form is analytic and integral in the log direction; the convergent Taylor series gives the transport and its inverse by reversed endpoints (the product rule, Taylor cocycle, and trace-zero cup identity). Every term with j>=2 is divisible by p^(s+1) for odd p, using v_p(j!)<j-1; hence the Hodge leakage is exactly s. For ordinary symmetric degree k and Hodge step j, the same lower-shear argument as FL3 gives exact leakage s+v_p(j): factor T by upper triangular matrices and a lower shear of that order. In a crossing from omega exponent r>=j, at least r-j+1 copies of the shear occur; the binomial numerator contains j and v_p(i!)<=i-1, while r=j,i=1 gives equality. These are actual evaluated pure connection/Hodge comparisons on the modified endpoint pair, not original raw divided Frobenius or a supported Nygaard comparison.

The leakage order is explicitly

    s=e                       (odd p, except p=3,e=1),
    s=1+v_3(1-u)              (p=3,e=1),
    v_2(V-1)=e-1              (p=2,e>=2).

For odd p>=5 the term -(p-1)t/2 is the unique least-valuation nonconstant term; for p=3 use V=1-t+t²/3; for p=2 use V=1-t/2. The dyadic last formula is a **unit** calculation, not an integral Gauss–Manin transport theorem at 2. That requires the actual good model and supported coefficients of FL24. The exact mod-p normalized unit digit (V-1)/p is also determined by the formula.

At AT-1 (96,119,215), with the actual small FL4 coordinates, the computed rows (p,e,v(t_0),v(t_1),v(Z),v(V-1),(V-1)/p mod p) are

    (2,5,10,6,4,4,0)
    (3,1,3,2,1,2,0)
    (5,1,5,2,3,1,4)
    (7,1,7,2,5,1,1)
    (17,1,17,2,15,1,15)
    (43,1,43,2,41,1,11).

The nonzero reduced difference in AKS11 survives all six, even where the normalized unit digit vanishes. The primitive base direction and the equal-monoid Taylor leakage are genuinely different invariants. Neither is theta(c_3) of CB95. Retain FL4/19's nonmatching generic Galois coefficients: this analytic log comparison on a modified endpoint is not a Galois map between the original lifted fibers.

## AKS13. An independently metrized reduced-degree line exists, but its naive integral FW lifting is expensive (proved)

This is a finite-real construction and obstruction, not a proposed identification of the Weil space. Over Q with reduced set S of primes let R=prod_{p∈S}p. Define the rational line D_S=Q with lattice R^{-1}Z and its independent real norm |·|. Its arithmetic degree is log R. At a local active p, send y∈p^{-1}Z_p to (p y mod p) d^flat(p) in the reduced log FW module of AKS2. Globally these maps give the exact sequence

    0 -> Z -> R^{-1}Z -> direct sum_{p∈S} F_p d^flat(p) -> 0.

Surjectivity follows by CRT, and the kernel is Z. This realizes all the reduced prime directions by a rational line with precisely the desired independently known degree. It does NOT produce an intrinsic arithmetic cotangent or an additive splitting of the torsion quotient.

Fix the source E=x^*Omega^1_{(P^1_Z,{0,1,infty})/Z}, with the independent Euclidean tautological dual metric of FL25. Let e_E be the primitive generator dual to (a,c), ||e_E||=1/sqrt(a²+c²); write omega=dx/[x(1-x)], whose evaluation is c e_E. At p|a the local log frame dx/x equals b e_E; at p|b the local log frame dlog(1-x) equals -a e_E; at p|c the frame dlog(1/x) equals -b e_E. These coefficients are p-units at the respective contacts. Consequently the actual reduced FW map sends e_E to the respective contact exponent divided by this unit, in the canonical basis d^flat(p).

If a rational linear map f:E_Q -> D_S is integral at every finite prime and reduces to this marked FW map under the preceding residue maps, put y=f(e_E). For residues alpha_p∈F_p in those bases, the condition is

    y ≡ sum_{p∈S} alpha_p/p  (mod Z).

Here take any integer representatives for alpha_p; this expression is well-defined modulo Z. This is an exact simultaneous lift criterion: all such maps exist as lattice maps (E is free), but all differ in y by an integer. The least possible real operator norm over these maps is

    sqrt(a²+c²) dist(sum alpha_p/p,Z).

This condition cannot be replaced by an arbitrary scalar optimization as in AKS5.

There are infinitely many primitive squarefree triples (a,b,c)=(1,b,b+1), b≡2 mod 4, for which the displayed distance is at least 3/8. Indeed at each p|b we have e=1 and alpha_p=-1, and at each p|c, alpha_p=+1 because b=-1 mod p. Hence

    y ≡ -1/2 - sum_{odd p|b}1/p + sum_{p|b+1}1/p  (mod Z).

For rigor choose any sufficiently large fixed P (e.g. P>=100). Let M be the product of odd primes <=P. Take b in the single progression b≡2 mod4, b≡1 mod M. Neither b nor b+1 has odd prime factors <=P, and 2 occurs exactly once in b. Among the first J positive b in this progression, writing X=O_P(J) for the largest b+1, the number with a square factor q² at q>P is at most

    2J sum_{q>P} 1/q² + O_P(sqrt(X)).

Indeed each divisibility condition occupies at most J/q²+1 terms, since q is prime to 4M, and q<=sqrt(X). The sum over all J terms of the tail sum of reciprocals of prime divisors of b(b+1) is at most

    2J sum_{q>P}1/q² + 2 sum_{q<=X}1/q
    <= 2J/P + O_P(log X).

Markov's inequality bounds the count with tail sum >1/8 by 16J/P+O_P(log X). Together the discarded proportion is at most 18/P+o(1)<1. Thus infinitely many of these b are squarefree together with b+1 and have tail sum <=1/8. This elementary sieve argument does not assume any prime-pair theorem. For these triples the distance from -1/2 modulo Z is at most 1/8, so the distance to Z is at least 3/8.

Every such integral marked map f has log^+||f_infty|| >= log c+log(3/8), a **linear** height cost. Yet the signed degree in the sense of AKS5 is not the obstruction: deg(D_S)=log R=log b+log c is larger than deg(E)=1/2 log(1+c²), so the signed degree comparison itself has ample slack. The local residue matching forces large positive real norm despite that slack. This refutes the proposed integral CRT realization as a uniformly affordable canonical base differential, even on triples for which the target height inequality is far from tight. It does not exclude other real metrics, a different base object, nonintegral auxiliary comparisons (their finite costs must be retained), higher extensions, or the actual AKS11 coupled detector. It also does not establish a lower bound for all possible rational lifts with arbitrary auxiliary denominators. In particular the chosen D_S remains a useful independent target benchmark, not the sought intrinsic Weil-type cotangent.

## Consequences for F0.7a and the actual coupled object

AKS9/10 supply an explicit compatible local prismatic base and its exact differential cost, with a retained derived relation; AKS11 supplies a primitive local coupled base operation at all contacts; AKS12 obtains a genuine equal-monoid Taylor comparison of the pure Legendre connection on a modified endpoint and records the exact discrepancy with the original second endpoint. Together these give typed new local comparison tests for C/A/E. They do not construct the full FL19 integral marked coefficient, identify both original cups or theta-support ideals with a logarithmic FW/Nygaard class, solve the original wild descent, or construct the required independently metrized global base.

AKS13 gives a concrete finite-real obstruction rather than another circular degree definition. The next missing lemma is a common nonzero **arithmetic** comparison whose source retains FL19/24's genuine higher supported coefficient (both endpoint arrows, original pure ideal, full mark and cup data), whose local base operation specializes to AKS10–12 with ramification and divisor costs, and whose independently defined finite-real realization supplies AKS5's small positive-norm bound. The root/second-lift primitive scalar is not a substitute for the actual residual; the CRT line shows why a rationalization by residues is inadequate. A global groupoid/diagonal must do more than glue fixed integer charts or forget the relation and unit. Keep F0.7a and F0.5c co-primary, and keep the exact marked CB95 and prime tail CB96 work in parallel. No AP4, GP, RAG-P1, ULS-P1, abc, Vojta or spectral theorem is promoted.

Verification: standard-library exact finite checker and output in [CP-072](../../checkpoints/CP-072-arithmetic-base-ramified-prisms.md). The universal assertions follow from the displayed proofs on the named inputs, not an inference from finite tests. No Lean certificate or independent specialist review.
