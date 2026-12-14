# CP-C44 — Compatible broad refinements, actual addition carry and true phase-specific output tests

C-044 / F0.5c-C / F0.7a-R / F0.7b-T / G-Amp. Initial Main CP088 892a78a4d96190986512de07efebb37f242a85eb; start C43 d201088aab0768046c80f195e9a6bd89069ecfff; scope issue #8 comment 7684520713. Read CURRENT/C-044, CP088-O/R/T, CP087-P/O, AP197/200/203–205, RA211–213 and the pinned scalar norm/Hodge and q-Witt graph inputs. Publication refresh Main 3fe39185e2eed1923e1a927bb6f2b238c837d42f: C-044 remains operative and T-001/F0.7b-M is separately launched. Initial A53 d67fb8c452c1c76f5038dfa4ca5bcde2099ae44b, E31 f459923bd819db32f0e5e1d8be22ff8099b9bc75, H10 6873cd3c3e6d40fdf73f2e603abfa503a5868fa7, S12 5b2ac5dcf9c37bebf5e12a5f479dc422884e8ba2, S-Dyn e0a9b916c838b321e10769211b99b2e700853399. Publication dependencies E32 8c119e439dd3316fc788bbf5f0b279b4babcc877 (actual proof and checkpoint read), A working head 343827c8791fa3de6c7f4da51c60044989c66c3e (mixed scalar/ray conjugation diagnostic, no new digit result asserted here), H10 unchanged, Support S-Struct 61b4c4a9e1a50ae7f3fc137f5b025bf09d9dcbf8 and priority reassessment, T initial 3fe39185e2eed1923e1a927bb6f2b238c837d42f. Frozen IR79 unchanged. Credit E32 for independent overlapping fixed-output refinement, transported Ext and wrapped order/relative transfer. Preserve separate T-001 constructive ownership. No main edit, integration, or self-approval.

## 1. AP206 — Actual broad homotopy compatible with root AND output refinements

[Proof](../research/additive-period-geometry/139-compatible-broad-refinement-and-surviving-tails.md).

On the actual fixed-index positive row use M=5^n, r^M=5, b=r^v, Z=bV, V^M=a, L|M, g=M/L, Y=V^g and the AP197 order C_g. Retain the actual unit periods and the full root-times-deck action. For geometric refinement M'=mM and simultaneous output refinement L'=a_out L|M', with both multipliers powers of five, set g'=mg/a_out, r=(r')^m, V=(V')^m, Z=z^m, Y=(Y')^a_out. The honest monic maps induce on the actual CP087-O ordinary exterior/divided-power models
    T -> (T')^m,
    e -> z^(m-1) N_m(T') e',
    gamma_i -> (a_out z^(mg-g'))^i gamma_i'.
The pre-overlap free resolution proof factors the actual difference of mth powers and its complementary polynomial, and uses the actual new monic relation. These maps compose strictly. This generalizes the fixed-output refinement independently proved in RA214 to simultaneous output change. Keep the two distinct original second-root equations W_old^M=1-z^m and W_new^M'=1-z by their actual common monic flat extension. This is a comparison of the underlying scalar/ordinary overlap diagrams, not an identification of the two second-root trivializations; see AP208.

For the strict fixed-M transition G=kg to g, with c=k Z^(G-g), k=5^s, work at the actual coefficient modulus 5^P with 2s>=P. In particular P=N_1 and N_1>=2N_2 satisfy this. The broad cyclic-algebra-linear nullhomotopy of the high ideal restriction can be taken to be the single actual entry
    H((1-T)gamma_1)=(c/Z)e gamma_1,
and zero on the other degrees. The quotient c/Z means the integral polynomial k Z^(G-g-1) before reduction. Well-definedness follows from the norm annihilator of the augmentation generator and k²=0; the degree-two and degree-three identities give dH+Hd=F on the high ideal, and all higher images vanish. This is the special explicit broad case of S12.5/CP088-O, also independently obtained by E32.

**Additional refinement compatibility:** suppose the two outputs refine by a_1,a_2 and the geometry by m; G'=mG/a_2, g'=mg/a_1, k'=G'/g'. At a COMMON coefficient precision P for which both k² and (k')² vanish, the literal strict transition and the above homotopy commute with the actual refinement maps: the two refined homotopy coefficients agree because k a_1=a_2 k', with common z-exponent mG-g'-1 and common N_m(T') factor. The high ideals map into high ideals and the natural cones of their inclusions map to the targets by F,H. Consequently the factorization through the free low DG quotient can be chosen compatibly in the derived cyclic-algebra-module category under these simultaneous refinements. This does not assert a base-change equivalence of the low quotients along cyclic algebra maps, a multiplicative splitting into the full target, or a comparison at increasing coefficient moduli without passing to a common precision. The actual refinement and nested strict-transition identities are retained; they are not the two original Frobenius arrows.

**Actual survival of higher individual-overlap terms.** At fixed output a_out=1, on a closed residue-field base change the even-degree map sends (1-T)gamma_i to (1-(T')^m)gamma_i' for every i>=1, a nonzero vector by independence of the actual cyclic monomials. Both free complex differentials are zero there for g>=5. These survive every further fixed-output refinement. Thus the individual fixed-output refinement cannot factor through a bounded perfect ordinary module complex (or an intermediate with bounded derived residue-field homology). A bounded nonflat intermediate with unbounded derived residue-field homology is not excluded. E32 separately proves injection of the positive odd homology maps before finite reduction, on its actual flat left-coefficient extensions. Do not equate compatible bounded STRICT output transitions with a bounded individual root tower.

The actual relative cotangent transformation on AP203/RA213's three-term presentation has degree-two coefficient a_out z^(mg-g'), middle matrix diag(a_out,m z^(m-1)), and degree-zero coefficient m. Its chain identities use a_out g'=mg, and the maps come from the actual monic equations. The group-character identity cotangent map is (a_out,m). The old finer phase is the a_1-th power of the refined finer phase under the actual coefficient reduction; its full conormal coefficient is transported to L_2' A_ell, not A_ell. These are ordinary cotangent/character maps, not a divided Frobenius formula.

### Exact inherited phase and its extraction cost

For the primitive phase at the finer output A_ell=128 ell³, the actual ordinary phase-coordinate map from P_Z=[D --Z--> D] into K_G has lower vector 1-T^(g A_ell) and its canonical geometric-prefix upper lift. Its strict norm projection has coefficient A_ell (CP087-O/RA211). Under FIXED-output geometric refinement the source becomes P_(z^m), and the transported upper norm coefficient is
    z^(m-1) A_ell.
It is not the primitive coefficient of a newly recomputed lift from P_z. All allowable ordinary reduced lifts from the thick old source can change that projected coefficient by (k,Ann(z)) modulo z^m; the free cyclic prefix and norm basis calculation proves both necessity and sufficiency for this projected coordinate. With M'=mM, the sharp residual depth is
    delta_m=min(mv,M's,max(M'P-v,0)).
The generated residual cyclic submodule has exact r'-length max(0,delta_m-(m-1)v-M' v_5(A_ell)) per coefficient rank; its scalar order follows by ceiling the remaining length divided by M'. For all actual primitive low contacts v=1,5,2 and the low-contact inverse factor, the residual has order 5 and length v in r'-units, hence normalized v/M'. It vanishes on the thin new quotient D'/z if m>1, but survives in the old thick annihilator. This independently agrees with RA215.

On these low contacts the actual ideal (z^(m-1))/(z^m) is isomorphic to D'/z. Its coefficient-extraction map cannot extend to any D'-linear ambient map D'/z^m->D'/z inducing a nonzero return on that ideal, since every such map annihilates z times the ambient module. If realized by division on the corresponding free ambient lattice, the exact fractional scalar denominator is z^(m-1), with normalized charge (1-1/m)v/M. This is a local extraction test, not a global metric or positivity theorem. Refinement alone does not amplify the additive order of the inherited torsion class.

## 2. AP207 — Actual common monic source for mixed row refinement and exact raw cost

[Proof](../research/additive-period-geometry/140-wrapped-refinement-common-monic-order.md).

For fixed L and actual higher mixed index ell'=ell+2M j0, 0<=j0<m, let v'=v+2Md j0, actual q_nome=(5^d u)². With M'=mM and refined V', Z'=r'^v' V', the old raw coordinate is Q=r'^(mv)u^(-2j0)(V')^m. The relation is (Z')^m=q_nome^j0 Q, not an integral inverse to a nonunit nome on the raw order. On A'_L with Y'=(V')^(mg), the actual common order is
    H=A'_L[Q,Z']/(
         Q^g-r'^(mv g) u^(-2j0g)Y',
         (Z')^m-q_nome^j0 Q).
The monic basis Q^i(Z')^j, 0<=i<g, 0<=j<m maps diagonally to the (V')^(mi+j) basis, with exponents mvi+v'j. Thus this is the exact smallest order containing the old coordinate and literal new order (with the common lower unit-root algebra). The shortest-path proof gives the same minimum without division by the nome. Old Y=u^(-2j0g)Y', and the actual reduced weight sections agree including their top labels and unit-root wraps. The norm on this common monic degree-m source over the base-changed old C_g is the actual
    Norm(1-Z')=1-q_nome^j0 Q.
The normalized trace and projection formula on the pinned regular monic tests carry the actual reduced weighted factor to the corresponding shifted old one. The complete RA192 theta distribution and reference/monomial terms are separate given input. Retain old and new W roots and the actual shifted norm-root torsor if j0!=0. Even for j0=0 the norm unit is not the equality of old and new root powers.

Exact normalized p-valuation comparison cost per rank M' from literal new C_(mg) to H is d j0(g-1), with maximum elementary exponent 2d j0(g-1). The residual D'/H length per rank is [mv(g-1)+v'(m-1)]/(2M'), with conductor r'^[mv(g-1)+v'(m-1)] D'. At modulus 5^P both adjacent derived quotient lengths, before extra root ranks, equal
    mL sum_{i=0}^{g-1} min(P,2d j0 i).
For j0>0 their per-rank lengths tend to P at fixed P and growing g; at P=1 each is M'-mL. Common W and splitting extensions give their actual free rank multipliers. This is a genuine changed monic source with exact coherent costs, not a computation of its full several-step normalization Tor or a cheap original support inverse.

E32/RA216 independently proves this construction for m=5, and further gives the fixed-contact relative weighted difference trace with both terms/cross correction, partial normalization carrying the broad low overlap, and persistent Tor of the final degree-five scaled normalization. Retain these additional actual results and do not infer a splitting of the composite full overlap. AP207 gives the arbitrary pure-power fixed-output version. The wrapped source and AP206's pure same-index comparison are different diagrams.

## 3. AP208 — Exact q-Witt addition carry and its Kummer norm correction

[Proof](../research/additive-period-geometry/141-qwitt-addition-and-kummer-norm-correction.md).

F0.7a-R/G-Dyn2 bounded test. At one degree-five unwrapped geometric refinement let M'=5M, X=r'^v V', v_5(X)=v/M'>0. On an actual marked-value root integer DVR evaluation C use the pinned first q-Witt ghost graph HQ1. Its genuine multiplicative Teichmuller lifts have addition defect
    tau_5(X)+tau_5(1-X)-1=V_5(S(X)),
    S(X)=(X^5+(1-X)^5-1)/5=-X+2X²-2X³+X⁴.
The two ghosts are (5S,0). By actual graph membership, this element is divisible by 5^j in the q-Witt order iff S∈5^j C. Since v_5(S)=v/M', the exact content is floor(v/M'). Thus at every v<M' the addition defect is NONZERO modulo five in the actual q-Witt order, although both separate ghost residues modulo five are zero. This is a concrete loss of addition under the specified purely multiplicative Teichmuller lift or separate ghost model, not a proof of nonexistence of every enriched additive realization.

The actual monic norm is Norm(1-X)=1-X^5=1-Z. Replacing it by a fifth power has precise correction
    R(X)=(1-X^5)/(1-X)^5=1-5S(X)/(1-X)^5.
At any actual finite Kummer coefficient L the class correction is K_L(R). With W_old^M=1-X^5, W_new^(5M)=1-X and their reduced roots w_old,w_new, one has
    (w_old/w_new^5)^L=R(X).
This is an actual Kummer torsor of the same addition polynomial, not equality of chosen powers. Keep the norm and both separate root-deck paths. On the ordinary unit locus the pinned monic norm and projection formula (adjoin y^L=x, then Norm(1-y)=1-x) supply the genuine ordered Steinberg cup relation with the stated paths. On the log chart the simple log-form projection has the corresponding zero wedge. Neither is an assertion that the original independent integral total-support higher Steinberg homotopy has been constructed.

On the ORIGINAL UNSPLIT ambient Laurent chart B'[V'^±1]^_5 before adjoining W or imposing V'^M'=a, the class of R in H^1_fppf(mu_(5^N)) has exact order
    5^max(0,N-min(N,floor(3/4+v/M'))).
The proof uses the actual depth M'+v and primitive leading residue V' in the imperfect residue field F_5(V'). Powering R remains in the deep principal-unit range, adding M' at every step. A root yielding this leading residue cannot have any shallow powering step, since it would require V' to be a fifth power. This gives precisely the displayed root threshold, and the convergent principal-unit log/exp supplies sufficiency. At shallow v/M'<1/4 the correction has full order despite being 1 modulo five. We do NOT infer this Kummer order after finite root specialization or adjoining W. The q-Witt carry calculation itself holds on the actual indicated finite integer DVR evaluation. This is a bounded addition/root test with actual equations and exact costs, not a global Witt/absolute-base equivalence.

## 4. AP209 — Genuine visible true torsion product, robust chamber and same-output stop test

[Proof](../research/additive-period-geometry/142-true-phase-chamber-and-same-output-test.md).

On the actual ordinary defect group diagram of AP204 retain T^G=1 and H^M=1 for the W-deck parameter. The genuine weight-four first-bottom torsion phase at L_1 is [T^(g A_ell)], and the actual L_1-root path difference is [H^g]. Their product has the true relative mixed divided-conormal coefficient L_2 A_ell u_T u_H, not the ordinary augmentation Ext coefficient A_ell. Put a_ell=3 v_5(ell), s=N_1-N_2, k=5^s and S=D/(Z,k). Its exact projected scalar order is
    5^max(0,min(s,ceil(v/M))-N_2-a_ell).
Before reducing by k use N_1 instead of s. The actual finite torsion product is killed by 5^max(0,s-a_ell); whenever the projected image before k has that full order (e.g. ell prime to five and v>M(N_1-1)), this proves that exact order of the actual product on the specified ordinary defect chart. It is not the original full supported two-mark cup.

Using RA212's actual ordinary reduced-lift changes and AP204's relative Hodge Kummer primitive changes, the sufficient path-independence condition on this detector is MN_1-v>=min(v,Ms). Simultaneous nonzero true coefficient and that robustness condition hold EXACTLY in the contact chamber
    M(N_2+a_ell)<v<=MN_1/2.
Proof: if v>=Ms, robustness forces v<=MN_2, impossible for true visibility. Otherwise the minimum is v and the two conditions reduce to the displayed chamber; its strict lower bound implies s>N_1/2. This concerns the two actual sufficient tests, not a classification of all syntomic homotopies.

**New actual nonzero true product:** M=625,N_1=3,N_2=1,G=125,g=5,k=25,d=1,ell=627, v=627. The row is actual positive odd and prime to five. Its true projected mixed coefficient has order five on S; therefore the true finite torsion-section product on this ordinary defect chart is nonzero (full order at most 25). It survives the specified Hodge primitive changes on this detector. The factor L_2 is retained. At exactly doubled schedule N_1=2N_2 no such simultaneous robust true visibility occurs.

**Same-output limitation:** AP198's actual forward monic weighted factor has null integrated output if v>L_1(N_1+1/4). Consequently nonzero robust true coefficient AND nonzero forward factor output require
    g(N_2+a_ell)<N_1+1/4.
This is necessary, not sufficient for arithmetic trace nonvanishing. It fails for every minimally strict broad jump N_1=2N_2+1 when g>=5. In particular the M625 example has v=627>125(3+1/4), so its actual forward weighted factor trace is null. The genuine nonzero defect cup is NOT a nondegeneracy certificate for that integrated output. The necessary nonzero low-contact inverse-factor trace from IR40/RA204 has v=d, where this true Hodge detector is zero. Do not exchange these outputs and call the result amplification. Moreover v=d ell<2d M on all actual moving rows. If N_2>=2d, every indicated true mixed conormal coefficient is zero, even before k reduction. Hence increasing both output exponents cannot indefinitely amplify this particular true detector on actual bounded normalized contacts.

The exact same-output trace identity on a pulled-back fixed class multiplies by the actual monic degree (projection formula); at finite 5^r order this can only reduce the scalar order, whereas the genuine changed norm argument recovers the prescribed output. Direct sums or torsion tensor copies do not increase its scalar order. These are actual finite divisibility and extraction constraints, not a new independent finite-real inequality or a nonexistence theorem for all trace-specific operations.

## 5. Verification and precise outstanding work

Exact checker: [check_c44_refinement.js](../research/additive-period-geometry/check_c44_refinement.js), [executed output](../computations/CP-C44/output.json).

    node research/additive-period-geometry/check_c44_refinement.js

Executed in isolated ECMAScript with exact bounded integer arithmetic and BigInt aggregates/binomial coefficients. Counts: 147 simultaneous refinement squares, 71 broad homotopy squares, 310 cyclic prefix checks, 48 finite even-tail witnesses, 210 transported Ext-depth tests, 104220 wrapped basis tests, 324 return-cost checks, 84 exact norm-correction numerator depth tests, 62250 actual odd-index phase/contact tests. Total 167664 diagnostic cases (the 1275 minimally strict broad stop tests are included in the phase count). The root-refinement and phase tests use n<=5, both output levels with g>=5 and refinements in the specified powers of five; wrapped cost tests use n=2..4 and m=5,25; numerator tests use t=0..3, M'=25,125,625 and the indicated positive depths. Proofs are symbolic for all stated ranges. The tests do not compute a prismatic stack, a full original higher gauge, an actual real regulator, or a Lean certificate. Inherited AP164/165 monic trace/norm, AP194/204 multiplicative Hodge/weight-one torsion correspondence, and HQ1 q-Witt/Wagner inputs are used at their pinned scopes; no fresh end-to-end certification of them. E32's separate exact tests and proof credited, not rerun here.

This round advances the actual pure-power/strict ordinary transition and mixed common source and gives a genuine addition carry and a nonzero TRUE torsion product on its stated defect test. However, the two ORIGINAL source-ideal/Frobenius maps and both independent marked homotopies have not been identified on a common trace-specific higher supported object. The finite-real output inequality and the same-output nondegeneracy beyond the displayed negative tests remain missing. We have not proved either original marked operation factors through the compatible low comparison, and we retain the actual higher Tor and W-deck paths. S-Struct's small phase roof has not been imposed on these maps; respect Support's priority reassessment rather than start another general structural programme. No new arithmetic capped-weight incidence bound on the ORIGINAL logistic family was obtained. A-044 owns the unresolved scalar bit; no repeated scalar-transfer search.

### Ordered next steps

1. **Highest — C-044/E-042:** construct a trace-specific higher supported comparison with actual old/new W norm paths and correct true phase coefficient, and supply both original endpoint/source-ideal arrows and their prescribed homotopies. Use the compatible broad pure-power ordinary diagram, E32's wrapped monic/relative operation and the precise AP209 output window; do not identify their precision restrictions with the original two marks.
2. Seek actual same-output nondegeneracy or precise obstruction beyond the visible divided-conormal detector, on the low-contact nonzero inverse-factor output or a verified surviving mixed total output. The minimally broad forward-factor example cannot supply it. Preserve all raw return, nome-wrap, second-root correction, derived and metric costs; no uncharged amplification by refinement.
3. Continue the arithmetic capped weighted incidence bound of AP196 on the actual original logistic witnesses, independently of A's concentrated family. Do not treat the geometric tail cutoff as arithmetic prime scarcity.
4. With D/E/H seek an independent finite-real inequality on the same actually realized marked output. Supply AP206–209's genuine diagrams and addition tests to T-001 as possible concrete inputs without duplicating its multipartite charter. No promotion or merge.
