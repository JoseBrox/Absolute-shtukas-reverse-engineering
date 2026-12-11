# AKS14–17 — Intrinsic ramified logarithmic base, marked Galois relation, and rational-lift obstruction

F0.7a / F0.5c-D, CP-073. Pinned CP-072: 90641354e393c22cf600185b4acb3018f563c231. This advances the **local** base construction and exact scalar derived descent, not a global Weil-type arithmetic space. In particular an actual torsion KS-type class is obtained, but is not the primitive rational elliptic residual.

Throughout use cohomological grading and the Gabber logarithmic cotangent complex in derived pre-log rings, allowing logification. This is not a claim about a saturated log-prismatic site. A=Z_p, A^log has the divisorial log structure of p, and B=O_K for a finite extension K/Q_p has the divisorial log structure of its closed point. Use the actual rational cusp marks t_i=u_i p^{e_i}, u_i∈A^×, e_i>0. These include the root t and the two **original** endpoints t^p and 1-(1-t)^p on the domains of AKS11; at dyadic depth one only the root is used if the second mark is outside that domain. No modification of an endpoint is used in this note.

For references on log cotangent transitivity, derived coproducts, logification, regular log presentations, and filtered colimits see K. Hübner, *Logarithmic differentials on discretely ringed adic spaces*, §2, especially Proposition 2.1, Lemma 2.3 and Propositions 2.7 and 2.9 ([PDF](https://www.mathi.uni-heidelberg.de/~khuebner/Forschung/differentials.pdf)); the relevant statements were checked. Our FW conclusions use the pointed triangle in Z. Mao, [arXiv:2608.04487v3](https://arxiv.org/abs/2608.04487v3), Theorems 4.8–4.9, as in AKS2/6; the versioned statements were rechecked. They do not assert log-supported Nygaard comparison.

## AKS14 — Exact scalar derived-log and FW descent on the genuine finite ramified tensor nerve

Choose the maximal unramified coefficient ring W⊂B and a uniformizer pi, with Eisenstein E(T)=T^d+p a(T) over W. From AKS10 the absolute log cotangent over trivially logged A and the relative log cotangent over A^log have models

    L_B = [B --g_B--> B],           g_B = pi E'(pi),
    M_B = [B --h_B--> B],           h_B = d - pi a'(pi)/a(pi),
    g_B = -p a(pi) h_B.

The degrees are -1,0. Both differentials are nonzero and the log prime map sends dlog p to h_B dlog pi. The coefficient extension W/A is finite étale. In particular transitivity gives

    0 -> B/p -> H^0 L_B -> H^0 M_B -> 0.

The first map is the actual log prime class, not an abstract injection selected from a Smith form. At a tame extension h_B is a unit.

Form the cosimplicial derived pre-log coproduct of q+1 copies of B^log over A^log. Write it as script B^q, with underlying ring C_q=B^{⊗_A(q+1)}. The ring is the literal ordinary tensor ring by finite freeness, and the pre-log monoids are the derived pushouts (with logification if needed). In particular we do NOT replace C_q by its normalization, a product of fields, or an action groupoid. Its relative cotangent complex has the canonical natural decomposition

    Q_q = L^log_(script B^q/A^log)
        ≃ ⊕_(i=0)^q C_q ⊗^L_(B,i) M_B.

This follows from the universal property of coproduct derivations (or derived base change and transitivity). The relative derivation of a coproduct is the independent tuple of relative derivations of the factors. Cochain cofaces insert a factor with unit, transporting the indicated summand to the corresponding shifted slot; codegeneracies fold adjacent factors. Each term is an actual [C_q -> C_q] with differential the image of h_B from its indicated factor. Flatness of C_q over each factor justifies the displayed base change, even where the tensor ring is singular.

There is an exact contracting homotopy on the **underlying A-complex** of the unnormalized cosimplicial cochains Q. Choose an A-linear retraction epsilon:B->A of 1 (possible since 1 is primitive in the finite free A-module B). Write a tensor word with one M_B slot and ordinary B slots elsewhere. Remove the first B slot by epsilon, or send a word whose first slot is M_B to zero. This defines h:Q_q->Q_(q-1), with h=0 at q=0. For the cofaces delta_i we have h delta_0=id, h delta_i=delta_(i-1)h for i>0. Hence h d+d h=id for the alternating horizontal differential; the homotopy commutes with the internal complex differential, with the usual sign on totalization. The complexes are uniformly bounded in degrees -1,0, so no unbounded-product issue is hidden in this computation. Unnormalized and normalized cosimplicial cochains have the same totalization. Thus Tot Q=0. The homotopy need not be Galois-equivariant or metrically cheap; the equivalence furnished by the natural augmentation is canonical.

Let P_A=L^log_(A^log/A) and E_A=A^m denote the pulled-back marked logarithmic cotangents, with map e_i↦e_i dlog p in the following notation: the basis element with index i is mapped to the integer contact order e_i times dlog p. Set K_A=cofib(E_A->P_A). At each script B^q define the absolute and marked complexes using precisely the pulled-back marks and the actual log prime maps. By transitivity their relative comparison cofibers from P_A⊗C_q and K_A⊗C_q respectively are Q_q. Ordinary faithfully flat Amitsur descent for the base complexes (also given by the unit retraction in the augmented cochains) and Tot Q=0 therefore give the canonical equivalences

    P_A ≃ Tot L^log_(script B^bullet/A),
    K_A ≃ Tot K_(script B^bullet).

This is genuine ramified scalar derived logarithmic descent, with the derived relation retained. It holds for arbitrary finite extensions, including the wild good-field extensions in FL24. The finite relative different terms disappear here by an actual cochain contraction, not by deleting a determinant summand.

**Pointed FW version.** Use the Mao pointed FW triangle over reduction modulo p and its naturality (AKS6). The cofiber of the base-changed FW complex of A^log into that of script B^q is Q_q⊗^L_(C_q,psi) C_q/p, with psi the Frobenius of the reduction. Indeed the common pointed prime term cancels, leaving the relative log cotangent Frobenius base change. Here L_(Z_p/Z)⊗^L F_p=0 by flat base change and Z_p/p=F_p, so the use of absolute over Z rather than A causes no extra reduced ordinary base term. In particular the relative complex is the direct sum, with one distinguished slot, of base changes of

    M_B⊗^L_(B,psi_B) B/p = [B/p --(bar h_B)^p--> B/p].

This is a derived Frobenius base change of a finite free presentation; no flatness of Frobenius is asserted. The cofaces again insert units with shifted slots, and the mod-p retraction of 1 gives exactly the same contraction. Amitsur descent over F_p for the base-pointed complex then proves scalar pointed FW descent, also with the pulled-back marked maps and their cofibers. This is conditional on the cited FW cotangent theorem, not an identification of FW with a supported higher coefficient.

For a fixed perfect complex descended on the base, one can tensor the above finite-diagonal proof with that complex. This observation does not show that FL19/24's actual nonabelian supported coefficient, its two endpoints or theta ideal descend from such a complex. The log Nygaard comparison, actual higher cup maps and their descent remain required. In particular the present scalar contraction supplies a test in the literal tensor nerve for C, not a proof of intrinsic supported wild descent.

## AKS15 — Uniformizer-free local base over all finite extensions; completed relation line

Let B⊂D be rings of integers of embedded finite extensions inside a fixed algebraic closure of Q_p. Their total divisorial log structures and maps are intrinsic, regardless of choices of uniformizer or maximal unramified presentations. Write pi_B=pi_D^r u, u∈D^×; express the unit by a polynomial U over the maximal unramified ring of D. The degree-zero map is multiplication by j=r+pi_D U'(pi_D)/U(pi_D) in the indicated log frames. Naturality of dlog p gives

    j h_B = h_D (mod g_D).

Since g_D=-p a_D(pi_D) h_D, we have j h_B=h_D(1+p v) for some v∈D. In particular j is nonzero, and j g_B/g_D is a unit in D. This proves that the maps

    D/(g_B) -> D/(g_D),       D/(h_B) -> D/(h_D)

induced by multiplication by j are injective (zero relative source allowed), and that the relation-coordinate map in the finite free absolute log presentations is multiplication by the unit j g_B/g_D. The corresponding relative relation coefficient j h_B/h_D is a unit as well. This also follows for arbitrary choices of uniformizer on the very same field, giving a coordinate change by units. The displayed chain representatives depend on lifts, but the maps and their compositions in the cotangent category are induced by actual log-ring maps and hence are canonical. In particular, as long as both presented differentials vanish after residue-field reduction, the relation-coordinate transition is an isomorphism, not just for the pure radical tower. The difference in normalized log-different valuations is exactly v_p(j), retained in this comparison. It has not been renormalized away.

Now R=O_(Qpbar), with total log monoid R\{0}, and Rhat=O_Cp its p-adic completion. Take the filtered colimit of the finite embedded log rings, with their actual maps; common composita make this independent of uniformizers. The filtered-colimit theorem for the log cotangent and the preceding injections give, in degree zero,

    M=L^log_(R/A),       Mrel=L^log_(R/A^log)=M/M[p],
    M[p]=(R/p) dlog p.

These identifications use flatness of the valuation-ring extensions in the filtered system. Each finite cyclic module R/(g_B) injects into M. Every log differential is a finite linear combination of dlog's, and adjoining actual p-th roots shows p-divisibility of M. Arbitrarily high normalized valuations v_p(g_B) occur by AKS10 (start with A and take p-power roots of p). For each s>=1, the submodule killed by p^s is free of rank one over R/p^s: in R/(g_B) it is generated by g_B/p^s whenever v_p(g_B)>=s. The transition on these submodules is an isomorphism, since its coefficient on those generators is j g_B/g_D, a unit. Composita show that all sufficiently ramified fields give the same stabilized submodule, with no preferred generator.

The derived p-completion is consequently

    M⊗^L_R R/p^s ≃ M[p^s][1],
    M^wedge ≃ T[1],        T=lim_s (M[p^s], p).

Indeed p^s acts surjectively, and the transition between the kernels is multiplication by p, also surjective. No derived inverse-limit correction survives. Compatible choices of generators identify T with a free rank-one Rhat-module, and T/p^s T=M[p^s] canonically. The module T with its actual G_Qp-action is independent of all choices. At each finite precision the action is continuous for the discrete topology, since its elements are represented in finite fields with integral coefficients; the limit action is continuous. Multiplication by p identifies Mrel with M, hence canonically identifies the completed relative relation line with T. Under that identification the absolute-to-relative map of completed relation lines is multiplication by p. Equivalently the completed transitivity triangle is

    Rhat/p -> T[1] --p--> T[1] -> (Rhat/p)[1].

Thus one recovers the reduced-prime index without replacing the finite growing logarithmic different by a smaller metric. The finite transitions and the relative torsion modules were essential to the construction.

**Identify the line, rather than invent a new local period.** At finite B the ordinary differential module over A injects into H^0 L_B by d pi↦pi dlog pi; the cokernel is B/pi, by the Eisenstein derivative formula. Passing to the extension with a p-th root of pi kills the cokernel map (the log coefficient is p). Therefore the all-extensions log module M is canonically the ordinary differential module of R/A. The completed line is the classical differential Tate-module line. The following direct calculation fixes its integral normalization.

Choose compatible primitive p^n-th roots of unity zeta_n. With pi=zeta_n-1, the Eisenstein polynomial is Phi_(p^n)(1+T), degree d=(p-1)p^(n-1), and E'(pi)=p^n zeta_n^(-1)/(zeta_1-1). Thus the annihilator of dlog zeta_n=pi/(1+pi) dlog pi in M has valuation n-1/(p-1). This includes the zero first term at p=2,n=1. In the stabilized module M[p^n], the coordinate of dlog zeta_n has valuation 1/(p-1) for n large enough. The compatible sequence defines the canonical Galois-equivariant map

    Rhat(1) -> T,

extending dlog on Z_p(1). It is injective with image (zeta_1-1)T as an underlying lattice, and is a rational isomorphism C_p(1)≃T[1/p] (here [1/p] denotes localization, not a complex shift). The ideal is independent of the chosen primitive root. This is the known Fontaine differential normalization, recovered from the actual log transition, not a claim to have discovered a new period ring.

The intrinsic all-extensions base is a *local* base with the canonical Galois action and the canonical marked cotangent realization below. This does not construct an all-prime base with the required real comparison, nor identify the infinite log cover with a prismatic site. Its cyclotomic rational representation alone cannot be the original nonabelian higher coefficient.

## AKS16 — Actual marked Galois KS-type extension; exact Bockstein and obstruction to rational detection

Let K_R=cofib(R^m->M), the actual map sending the basis indexed by i to dlog t_i=e_i dlog p. Derived reduction mod p^s, using p-divisibility of M, gives

    0 -> M[p^s] -> H^-1(K_R⊗^L R/p^s) -> (R/p^s)^m -> 0,

and no other cohomology. Explicitly H^-1 consists of pairs (x,m) with x∈R^m, m∈M and p^s m=dlog(x) (where dlog(x) denotes the R-linear marked map), modulo pairs (p^s y,dlog(y)). Transition sends (x,m) to (x,p m). Choose compatible roots t_i^(1/p^s) in Qpbar; the elements m_(i,s)=dlog(t_i^(1/p^s)) satisfy p^s m_(i,s)=dlog t_i. They give compatible nonequivariant splittings. Hence derived p-completion gives the actual Galois-equivariant extension

    K_R^wedge ≃ H[1],
    0 -> T -> H -> Rhat^m -> 0.

The extension is free as an underlying Rhat-module, with an explicit continuous cocycle on the fixed basis. Its i-th cocycle is the sequence dlog(g(t_i^(1/p^s))/t_i^(1/p^s)), the image of the **actual** Kummer cocycle under Z_p(1)->T. Root choices change it by a coboundary. This proof retains both original marked maps; the relative groupoid of root choices before taking dlog is not identified with a global relative addition groupoid.

In fact the i-th class is the Bockstein of dlog t_i∈(T/pT)^G for the sequence 0->T --p--> T -> T/pT ->0. To check this, w_i=(m_(i,s-1))_(s>=1) belongs to T, since dlog t_i is killed by p; its first coordinate is dlog t_i and p times the displayed cocycle equals g w_i-w_i. Thus the class is e_i times the Bockstein of dlog p. It is killed by p and is independent of the unit u_i. For any finite extension L/Q_p, the standard Tate–Sen invariant calculation C_p(1)^{G_L}=0 (see Brinon–Conrad, *CMI summer school notes on p-adic Hodge theory*, Theorem 2.2.7) and AKS15 imply T^{G_L}=0. The Bockstein on invariants is therefore injective. The marked extension class has **exact order p if p does not divide e_i**, and vanishes if p divides e_i; the same remains true upon restriction to every finite extension of Q_p.

On the actual two marks t_1=1-(1-t)^p and t, AKS11 gives e_1-e=1. Their difference in this local cohomological realization is therefore a genuinely nonzero order-p Bockstein over every finite good field, including the dyadic case in the specified domain. At depth one at p=2 the root itself gives the nonzero class. The six marked-prime checks of AT-1 all apply. This is an intrinsic local KS-type relation in the specified derived-log base: it has a canonical cohomological class, not merely a primitive mod-p coordinate. No global KS or arithmetic degree result is implied.

**Important negative consequence.** The image class forgets all unit Kummer phases, and becomes zero upon rationalization. In particular no construction using only this Bockstein, via additive linear comparison into a rational coefficient, can recover the nonabelian/rational primitive elliptic residual of FL19. Nor can an additive map into a coefficient module of prime-power order at ell≠p carry it nontrivially; in particular this p=3 class cannot compute CB95's 2-adic marked bit at 3. The pre-dlog Kummer data and the actual two higher supported endpoints and cups must be retained for those tasks. The exact local class is substantial, but this factorization is also a rigorous limitation on its use for RAG/C/A.

## AKS17 — The AKS13 independent line fails even with arbitrary auxiliary denominators

Return to Q and the actual reduced set S of a primitive triple a+b=c. Put R_S=rad(abc), H=sqrt(a^2+c^2), and D_S=R_S^(-1) Z with real norm absolute value. Its independently given degree is log R_S. Use the AKS13 source E with primitive generator norm H^(-1) and the actual reduced FW residues alpha_p of its generator. Let

    s = sum_(p∈S) alpha_p/p  mod Z.

Here alpha_p uses any integer representative. Consider all rational maps E_Q->D_(S,Q) whose value y on the generator is integral in p^(-1) Z_p at every p∈S and has exactly the specified residue p y mod p=alpha_p. At other primes allow arbitrary denominators. If q is the least positive denominator away from S, then gcd(q,R_S)=1, qy∈R_S^(-1)Z and qy≡q s mod Z. The sum of finite positive log norms is log q, since there is no positive contribution at S. The real positive log norm is log^+(H|y|). Consequently the total positive budget is at least

    max(log q, log H + log dist(qs,Z)).

Here log 0=-infinity. If some residue is nonzero the distance cannot vanish for a coprime q. There is an **exact minimum** over all such rational maps given by minimizing this expression over all positive q coprime to R_S. For each q choose the centered representative qy of qs mod Z, whose actual auxiliary denominator divides q; this realizes budget at most the expression. The lower bound for each actual denominator proves equality of the minima, attained since log q grows. This is a fixed-residue lattice statement, not optimization over free scalar rescaling.

We prove an asymptotic lower bound even with these auxiliary denominators. Use squarefree triples (1,b,b+1), b≡2 mod4, and require every odd prime factor of b(b+1) to exceed X^(1/8), with X<b<=2X. Such triples exist for all sufficiently large X, by the following lower-bound sieve argument.

Use K. Ford, *Sieve Methods*, Spring 2023 lecture notes, Theorem 3.3 and condition Omega_0 (pp. 32 and 18, [PDF](https://ford126.web.illinois.edu/sieve2023.pdf)). We use the explicit lower-bound sieve level z^7.8 for dimension two as stated there, not a reproof of the numerical sieve constant. For the sequence b(b+1) with b≡2 mod4 in (X,2X], sieve only odd primes. For a squarefree odd d the CRT gives X_s g(d)+r_d terms divisible by d, X_s=X/4, g(p)=2/p, |r_d|≤O(2^omega(d)); at p=2 set g(2)=0. Thus the condition g(p)≤min(2/p,1-1/3) holds and the Euler product of (1-g(p)) for p≤z has order (log z)^(-2) by Mertens' theorem (the remaining convergent product is positive). For z=X^(1/8), the summed remainder through z^7.8 is O(X^0.975 log X)=o(X/log^2 X), using the elementary divisor-sum estimate. The cited sieve lower bound yields ≫ X/log^2 X values with no odd prime factor below z. Changing the endpoint convention of the sieve at z has no bearing on the bound (discarding the O(X/z+1) values divisible by a prime equal to z suffices). The extra condition that b and b+1 be squarefree removes at most O(X/z+sqrt X) values: for a prime l>z with l^2|b or l^2|b+1, the two residue classes each contribute ≤X/l^2+1, and l≤sqrt(2X+1). The prime 2 already occurs exactly once. Hence infinitely many squarefree pairs have the claimed roughness.

For this family the actual residues are -1 at p|b, +1 at p|b+1, as in AKS13. Thus

    s = -1/2 - sum_(odd p|b) 1/p + sum_(p|b+1) 1/p  mod Z.

The number of odd prime factors is bounded by an absolute C for large X, since each exceeds X^(1/8) and the product is at most (2X+1)^2. In particular dist(s,-1/2 mod Z)≤C/z. Every q coprime to R_S is odd. If q≤z/(4C), then dist(qs,Z)≥1/4, so the budget is at least log H-log4. Otherwise the budget is at least log q> (1/8)log X-log(4C). Uniformly over all such rational maps,

    positive comparison budget >= (1/8) log c - O(1).

The asymptotic family is proved using the explicit cited sieve input; no effective numerical onset is computed here. The real and finite norms are the AKS13 ones, unchanged. Thus arbitrary auxiliary denominators outside S cannot repair this specific independent line/residue-lift architecture. Even on this family, where the signed degree comparison itself has favorable slack, the positive norm budget is linear. Any proposed larger target that admits a genuinely cheap projection to this line preserving the same residues would inherit this obstruction by subadditivity of positive operator-norm budgets. We do not exclude a different target, a different comparison not inducing these residue maps, or a genuine higher/derived construction. There is no abc inequality proved or used.

## Consequences and limits

AKS14 gives unscaled descent of the scalar ordinary derived log and pointed FW complexes on the literal finite ramified tensor nerve. AKS15 gives the intrinsic local all-extensions base relation and its exact differential normalization. AKS16 supplies an actual nontrivial local Galois-equivariant marked extension, but identifies its precise torsion and information loss. AKS17 rules out the full rational auxiliary-denominator repair of the particular AKS13 independent target. These results change the next constructive priority: seek a pre-dlog, nonabelian marked comparison on a genuine global relative base, not another cheap scalar residue lifting.

The still-missing theorem is a uniform finite-real comparison on the **actual** FL19/24 supported higher coefficient with both original endpoints, primitive residual, pure source ideal, both marks and cups, and an independently defined degree target. A derived scalar cotangent comparison is not the log-prismatic Nygaard coefficient comparison; the latter and the actual relative addition groupoid/residual coupling remain open. No evaluation of CB95's bit, two-zero scalar, or concentrated prime tail is claimed. Carbon remains inactive. AP4, GP, RAG-P1, ULS-P1, F0.8, and the original acceptance criteria remain unchanged.

Verification: CP-073's standard-library exact finite tests in the linked computation are regression tests for cyclic transition, gauge, cyclotomic derivative, marked-model, tensor-word contraction and bounded CRT identities. They are not certificates of log-prismatic descent, the infinite Galois calculation or the asymptotic sieve. The proof uses the named external cotangent, Tate–Sen and sieve theorems; no independent full proof of these external inputs or Lean kernel certification is asserted.
