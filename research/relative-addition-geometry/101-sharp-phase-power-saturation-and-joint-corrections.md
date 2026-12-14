# RA232–235 — Sharper integral annihilation, phase-power saturation, and joint target correction formula

E-047 / F0.5c-E and actual marked derived tests for F0.7b. Initial main CP094 5424fb5f2cf12c26c53321631d9df8d22c049423; starting E37 3c27f9d9a22d711433ffa152efd579efe1e1429a. Scope issue #11 comment 7703774213. Direct inputs E35/RA223–225, E37/RA229–231, CP091-M, T04/T17, CP093-P, C47/AP215–217 and CP094-P. C49 -> C50 e4ec1b1787affc14d02f1ce41d97a20221517689 refreshed: AP224–226 original high-unit scalar paths and high-root finite tensor/deck obstruction retained; not identified with the inverse-root paths of the construction here. T06/H16 and CP094 restricted native spectrum/true-metric results are not hypotheses of this syntomic proof.

This note improves the low-weight integral bound by using the actual cotangent coproduct splitting for derived reduction. A phase-power map of genuine monic pushout diagrams, with a new integral cross-symbol bound on its source, then gives a significantly enlarged sufficient chamber for **all four actual absolute larger-coefficient cups**. The increase of contact in that phase-power source is sharp for maps preserving the actual ordinary root-phase arrow. Finally we give a cochain-level construction of joint target corrections and their integral boundaries in the proven chamber, and an exact polynomial propagation law for the full prescribed relative/W classes. These are formulas in chain models of actual syntomic mapping diagrams, not explicit computations of arithmetic syntomic cocycles. Small/broad absolute saturation and the original two independently prescribed marked homotopies remain open.

## 1. RA232 — A sharper comparison-fiber exponent using the actual derived reduction

Use the actual coefficient notation of E37: M=5^n, r^M=5, V^M=a=eps u^ell, Z=r^v V, U=1-Z, with the original p-flat finite free monic first D at the marked value, including the actual finite free coefficient-splitting roots. In particular at the AP199 inverse factor ell=1 and v=1,2,5. Both original high W_hi and inverse W are genuine distinct root equations. We keep the original actual strict comparison G=kh, G=M/L2, h=M/L1>=5, k=L1/L2=5^s, L_i=5^Ni. Assume v>0, Gv<=M and ell prime to 5, as in CP091-M. The current proof of an annihilator applies somewhat more generally to the following actual monic pushout presentation.

For a positive integer d, c a unit times r^d in first D, and g=5^e>=5 with gd<=M, write

    P(g,c)=D[X]/(X^g-c^g), O(g)=D[T]/(T^g-1),
    R(g,c)=D tensor^L_(P(g,c)) O(g),

where X->c in D and X->cT in O(g). All algebras are p-completed as appropriate. These are literal monic maps, not a reconstruction from graded Hodge coordinates. Augment to D by T=1 and the compatible evaluation X=c, and retain the section given by first D. The actual original overlap K_g is R(g,Z) by E37's actual pushout equivalence. Below we will use R(g',Z^H) as a power-coordinate auxiliary diagram with explicit maps into K_G, not as the primary weighted trace source.

For the integral absolute formal syntomic functor S_w(R) use the conventions of E37. Write

    V_w(R,D)=fib(S_w(R)->S_w(D)).
    H_a(R,D)=fib(Lambda^a L_(R/Z5)->Lambda^a L_(D/Z5)),

where the map is after the actual augmentation (restriction of scalars to Z5) and the cotangents and derived exterior powers are p-completed. In H_a we have omitted the common Hodge-layer shift. V_2 has the actual diagonal vertical H^1 group A_g of E35–36 at the original chart. This fiber is NOT the precision fiber or original two-mark fiber.

### Actual monic homotopies extend to the auxiliary contact

The two elementary bounds of E37/RA230 are valid for R(g,c) with precisely the stated hypotheses, as follows. Resolve the evaluation D=P(g,c)/(X-c) by the actual two-periodic resolution using X-c and its complementary factor (X^g-c^g)/(X-c). Both monic factors are regular in D[X], and cancellation before imposing the monic relation proves exactness. Tensor with O(g). The resulting underlying D-module complex has terms O(g) and differentials, up to orientation,
    c(1-T), c^(g-1) N_g(T), N_g=1+...+T^(g-1).
Use the actual augmentation and norm/prefix bases from CP087-O/E37. The augmentation fiber is a direct sum of scalar blocks [c] and [c^(g-1)] in their respective degrees. Because c^g divides 5, multiplication by 5 on the actual underlying module augmentation fiber I has a chain nullhomotopy. This retains the full connective higher Tor.

Also L_(R(g,c)/D) is the base change along O(g)->R(g,c) of L_(O(g)/P(g,c)). Compute the latter on the ordinary O(g) by the actual relative cotangent triangle over D. The map on the monic relation generators sends the source X relation to c^g times the T relation, and dX maps to cT dlog T. In the cone rescale the dX generator by the unit T^(-1), and choose consistent orientations, obtaining

    [q_R -> (q_T,q_Z) -> omega],
    d q_R=(c^g,-g c^(g-1)), d(q_T,q_Z)=(g,c).

This is a free presentation of the genuine relative cotangent on O(g) and its base change to the whole animated algebra, not only the diagonal. Since c divides 5 and g is a positive power of 5, g/c is integral. Replacing q_T by q_T-(g/c)q_Z splits it into the blocks [c^g] and [c]. Both divide 5, so multiplication by 5 is zero on this actual cotangent as a derived module morphism. The same homotopies apply with any common finite flat monic extension of first D (in particular the actual inverse W cover); the underlying augmentation-fiber and relative cotangent arguments extend to finitely many common-D arms by the actual module tensor splitting and cotangent coproduct rule, as in E37. For such arms require each contact product gd<=M; use the maximum e for their characteristic-five Frobenius bound.

Consequently transitivity and its finite exterior filtration give the bounds of E37 on the absolute Hodge-layer differences:

    5^(a+1) id_(H_a)=0, a=0,1,2.

For a=0 this is I. For a=1 the two factors are I tensor_D L_(D/Z5) and L_(R/D). For a=2 the finite filtration has factors I tensor_D Lambda^2 L_(D/Z5), a tensor containing one relative cotangent, and Lambda^2 L_(R/D); the latter is a retract of the tensor square since 2 is a unit. The fiber of the base-factor term under augmentation is the displayed I tensor. In each step use the rule that the product of two scalar annihilators of the ends of a triangle kills the middle as a morphism. No assertion that the full S_w is a finite free complex is made.

### Separate the extra base conormal instead of charging it as an extension

Let F=F5 and R_5=R tensor^L_(Z5) F, D_5=D tensor^L_(Z5) F. The reduction of R is the derived ring reduction, NOT coefficient reduction of its syntomic complex. The natural coproduct formula for the absolute cotangent in the derived algebra pushout over Z5 gives

    L_(R_5/Z5)
      = (L_(R/Z5) tensor_R^L R_5)
         direct_sum (L_(F/Z5) tensor_F^L R_5).

Here the regular quotient Z5->F gives L_(F/Z5)=F[1] in the cochain shift convention (degree -1). This natural splitting is before Hodge-layer reduction, and the map from L_(R/Z5) induced by R->R_5 is the first-summand reduction. The same statement holds on D. Derived exterior powers in degrees a=0,1,2 respect the actual coproduct splitting. Exterior degree b of the shifted rank-one second summand is R_5[b] for b=0,1,2 (the divided power of a line). These assertions also hold after p-completion. In particular on the split diagonal fiber the induced Hodge-layer comparison is the map

    H_a -> direct_sum_(b=0)^a (H_(a-b) tensor^L F)[b]

given by reduction into the b=0 summand and zero into the others. Naturality of the coproduct formula is essential: this is a splitting of the derived diagram on R and D, not just independent isomorphisms of its endpoints. Therefore the exact comparison fiber in degree a has the following decomposition as a complex:

    fib(H_a->H_(a,5))
       = H_a direct_sum direct_sum_(b=1)^a
                             (H_(a-b) tensor^L F)[b-1].    (232.1)

Indeed the fiber of H_a->H_a tensor^L F is H_a (via multiplication by 5), and the other summands have zero map from the source. The additional summands are F5-linear and killed by 5. Thus the whole comparison fiber at degree a is killed by 5^(a+1), not the factor 5^(a+2) of the previous E37 estimate for a>=1. This is a graded-layer splitting; no splitting of the full derived de Rham filtration is assumed.

We use exactly the integral low-weight comparison of Antieau–Mathew–Morrow–Nikolaus (AMMN), [On the Beilinson fiber square](https://arxiv.org/abs/2003.12541), [March 27, 2020 primary PDF](https://www.imo.universite-paris-saclay.fr/~matthew.morrow/Antieau%2C%20Mathew%2C%20Morrow%2C%20Nikolaus%2C%20On%20the%20Beilinson%20fibre%20square.pdf), Theorem 6.17 (55), pp.43–44. In weights 1<=w<=3, the fiber of integral syntomic restriction to derived ring reduction equals the fiber of the absolute Hodge-truncated derived de Rham restriction, shifted [-1]. The base for both de Rham truncations is Z5, not F5 for the reduced one. As in RA230, use the natural equality first on p-complete polynomial rings and extend by animation in the p-complete derived category; Bhatt–Lurie [Absolute Prismatic Cohomology](https://arxiv.org/html/2201.06120v1), Propositions 7.4.6 and 7.4.8, give the formal syntomic functor and its sifted-colimit property. Finite cotangent exterior truncations, derived base change and finite fibers preserve the needed sifted colimits. This does not impose an ordinary qsyn hypothesis on the animated ring. We rechecked the AMMN PDF theorem and proof pages and BL HTML statements in this session.

Take its diagonal relative fiber. By (232.1) the comparison-fiber filtration in weights w=1,2,3 is killed by 5^(w(w+1)/2). On the residual ring the actual two-sided bar proof of RA229 still applies to R(g,c): in each degree Frobenius^e sends every X_i to c^g, T to 1, and coefficients to their g-th powers. It factors through the actual diagonal on the entire simplicial diagram. AMMN Lemma 6.19 (p.44) and the formal animated extension then give the annihilator 5^(we) on the residual vertical syntomic complex. The two comparison ends of the triangle are now bounded as derived morphisms, hence

    5^(w e + w(w+1)/2) id_(V_w(R(g,c),D))=0,
    for w=1,2,3.                                       (232.2)

The full integral weight-two exponent improves from 2e+4 to 2e+3. Weight three improves from 3e+8 to 3e+6. This is a sufficient bound, not an optimal-exponent calculation; we have not established a bound of this form in weights four or five by this comparison. The proof holds with the actual common W extensions and common-base multiple arms as above. It retains all higher Tor.

## 2. RA233 — Actual phase-power compression with a paid contact, and its sharp obstruction

Suppose G=5^e, H=5^t divides G, g'=G/H>=5. Consider the power coordinate c=Z^H in first D. There is a genuine map of animated algebras over D

    R(g',Z^H) -> R(G,Z)=K_G.                          (233.1)

On the monic diagram it is induced by X'->X^H from P(g',Z^H) to P(G,Z) and T'->T^H from O(g') to O(G). The first maps to D and the second maps to the actual intermediate root algebra commute with these substitutions, since X'=Z^H and X'=(ZT)^H respectively. Their relations map to the original monic relations: (X')^g'-(Z^H)^g' maps to X^G-Z^G, and (T')^g'-1 maps to T^G-1. Thus (233.1) is the map of actual derived pushouts. It can equivalently be read on the whole simplicial bar, so it is not a map chosen from pi_0. The contact product on the source is g' H v=Gv<=M, as required in RA232.

If H also divides h and h'=h/H>=5, use the same maps on the lower monic diagram with h'->h. The four maps of actual monic diagrams commute, hence so do their maps of animated overlaps and strict precision restrictions. They commute with common base change adjoining the actual inverse W^M=1-Z. In this auxiliary diagram the Kummer unit is **still U=1-Z**, not 1-Z^H. The purpose of the auxiliary chart is to carry the true phase-power comparison with this exact first-factor unit. It is not a different primary weighted factor or a source with an asserted normalized trace back to B.

There is an exact obstruction to removing the paid contact. More generally let c'=r^d times a first-D unit, d>0. A map R(g',c')->R(G,Z) over D, commuting with the actual ordinary phase-root arrow T'->T^H and the diagonal, exists if and only if

    d >= H v.                                        (233.2)

For sufficiency if this holds, c'/Z^H is integral, and use X'->(c'/Z^H) X^H, T'->T^H, which respects both literal monic evaluations and equations. No low-contact hypothesis on the source beyond the displayed monic presentation is required for this sufficiency; when applying RA232 we use d=Hv.

For necessity even a proposed such map after derived reduction mod 5 is constrained by the actual relative cotangent at the diagonal over D_5. The natural shifted relative phase conormal q_T has, before reduction, the cone presentation of RA232. Mod 5 the q_T cycle has exact annihilator ideal (c'^g') in D_5 on the source and (Z^G) on the target: the differential from q_R is c'^g' q_T (respectively Z^G q_T), while the q_Z->omega block is separate. The actual ordinary phase arrow on the monic equation T'^g'-1 maps its normalized relation generator to that of T^G-1 with coefficient one. This remains true under mod-5 derived base change and diagonal restriction. In particular compatibility of the cotangent square forces the source q_T class to map to the target q_T class, independent of choices of chain representatives for maps of the full cotangent. Then c'^g' must annihilate the target class in D_5/(Z^G). If dg'<Gv<=M it does not, by the root-DVR coefficient exponents and the actual finite free first D. Hence (233.2) is necessary. This uses the genuine phase-arrow compatibility, not just that the ring map induces T'->T^H on pi_0. It is a no-go for a specified uncharged diagram, not for every possible operation on a single cup.

For a linear comparison of this indicated quotient of the finite Hodge diagram carrying its normalized phase conormal to lambda times the target conormal, the necessary and sufficient scalar ideal for this quotient is generated by

    r^max(0,Gv-g'd)   (modulo 5).                      (233.3)

Indeed the condition is lambda c'^g' in (Z^G) modulo 5. It is sufficient on the actual two-term quotient [c'^g']->[Z^G] by choosing its raw map with coefficient lambda c'^g'/Z^G before reduction when divisible, and then reducing. For d below the threshold the least rational 5-power clearing is 5, which kills the primitive mod-five conormal signal. No claim that this scalar chain map lifts to an algebra map or a full syntomic restriction. This gives a precise finite native marked cost test: phase compression must pay the contact H v, or lose the primitive detected phase. The construction (233.1) attains the exact contact threshold without a scalar clearing. It does not divide the separately charged high Cartier/inverse return.

## 3. RA234 — Integral cross-symbol on the smaller actual power diagram and enlarged saturation

Let h=5^nu, G=kh, s=log_5 k>=1, and choose H=5^t with 0<=t<nu and h'=h/H. Write R'=R(g',Z^H), g'=G/H=k h'. Work before W. On its ordinary truncation the actual unit S=T' has S^g'=1, and x=S-1 satisfies

    Z^H x=0, r^(Hv) x=0, 5x=0.

These follow from the literal two monic evaluations and the low-contact bound. The ordinary ring is finite semilocal at the marked value, including all actual coefficient roots. Define the actual integral weight-two cup
    Y'=K(S) cup K(1-Z) in H^2 S_2(R').

We claim
    5 Y'=0 if t=0;   H Y'=0 if t>=1.                 (234.1)

For t=0 this is E35/RA223. Here is a proof for arbitrary t that uses the actual powered annihilator rather than asserting the earlier Z x=0 on the auxiliary chart.

Use the actual symbol map from Milnor K_2 of the ordinary truncation to H^2 of integral syntomic cohomology on the animated ring, justified in RA223 by the universal integral Steinberg identity on the regular punctured polynomial chart and the actual animated unit comparison. That proof works for this monic pushout as well: weight-one integral unit classes depend on the component of a unit, and the Steinberg identity is pulled back from the regular universal ring, not from an unproved splitting of the ordinary truncation. Make the same common unramified quadratic extension of Z5, so the semilocal ring is 5-fold stable (residue fields at least F25). The ordinary Milnor K_2 and Quillen K_2 then agree by the classical van der Kallen–Maazen–Stienstra presentation. Use the Dennis–Stein identities D1–D3 and the unit-symbol comparison in Morrow, [K2 of localisations of local rings](https://arxiv.org/html/1205.0860v1), Theorem 3.7 and section 3.3, rechecked at the primary HTML. Descend the resulting identities by injectivity of cohomology restriction under the actual prime-to-five quadratic Galois cover as in RA223.

If xy=0 and 1+y is a unit, then {1+x,1+y}=<x,y> by D2 and the unit-symbol formula (the <x,1> term is zero). The identities D1/D2 show this symbol is additive in the first argument on the annihilator of y. If 5x=0, it is therefore killed by 5.

In fact for every b in D the symbol {S,1+5b} is zero. Its Dennis–Stein representative is <x,5b>=<x,r^M b>. By D3 it equals <x r^M,b>+<xb,r^M>. The first term is zero; the second is M<xb r^(M-1),r>, by expanding the second power using D3. That is zero too, since x annihilates r^(Hv) and M-1>=Hv (g' Hv=Gv<=M and g'>=5). All symbols used here are defined: their relevant products are zero or their second entries are units. In particular this is a genuine elimination of the principal-unit correction on this diagram, not the assertion that a principal unit 1+5b has a fifth root on D.

For H=5^t with t>=1, the actual units satisfy
    (1-Z)^H/(1-Z^H) in 1+5D
by the binomial identity mod 5. Both denominators and numerators are units since Z is topologically nilpotent. Thus
    H {S,1-Z}={S,(1-Z)^H}={S,1-Z^H}.
For the remaining symbol use x Z^H=0 and the actual unit V:
    {S,1-Z^H}=<-x V^H,r^(Hv)>
             =Hv <-x V^H r^(Hv-1),r>.
The last symbol is killed by 5 using 5x=0 and its first-slot additivity on the annihilator of r. Since 5 divides Hv, the displayed product is zero. This proves (234.1) after applying the genuine integral symbol map and prime-to-five descent. The estimate does not give the exact order of Y' for t>0.

### Absolute saturation using the smaller monic phase

Keep the same original coefficient k and Kummer unit U, but on R' define the actual smaller first-bottom phase cup
    P'_(1,k)=4 C_1 [S^(h')]_k cup K_k(U),
    C_1=4(2ell)^3.
The coefficient G'=g'=k h' primitive class 4 C_1 [S]_(g') cup K_(g')(U) has full integral boundary 4 C_1 Y', by the genuine coefficient boundary for a torsion root times the reduction of an integral Kummer class. Its reduction to k is P'_(1,k); its integral boundary therefore has multiplier h'. Choose

    t=floor(nu/2),  H=5^t,
    h'=5^(nu-t),   g'=5^(s+nu-t).

Then nu-t>=max(1,t). By (234.1) the entire integral boundary of P'_(1,k) is zero. Consequently it lifts to a genuine integral class Pi' in H^1 V_2(R',D), after subtracting the first-factor pullback of its diagonal restriction. The split diagonal argument is exactly that of E35. This is a lift of the entire actual finite cup on this auxiliary source, not a lift of just a Hodge component.

Under (233.1) the class P'_(1,k) goes to the actual original P_(1,k), because S^(h') maps to T^h. Thus the image of Pi' is an actual integral lift Pi of the entire original smaller cup. The proven bound (232.2) on Pi' gives a uniform bound on this specific integral lift of the original class:

    5^B Pi=0,     B=2(s+ceil(nu/2))+3.                 (234.2)

In particular we do not need to assert that all of the original integral group A_G is killed by 5^B. The improved full-group bound of RA232 on A_G itself is 5^(2(s+nu)+3), which is generally larger. The improvement in (234.2) uses the actual phase-power factorization AND the integral boundary calculation on its smaller source.

Let c=L1=k L2 (now c denotes the coefficient modulus). The genuine coefficient inclusion sends the smaller absolute cup to P_(1,c)=red_c(L2 Pi). Therefore:

    If N2 >= 2(s+ceil(nu/2))+3,
    P_(1,c)=0 on the actual original animated overlap.  (234.3)

More generally its actual scalar additive order divides
    5^min(s,max(0,B-N2)).
Here the bound s comes from the actual inclusion of the smaller coefficient, and the other from (234.2). This is an upper bound, not an exact order outside the vanishing range. CP094-P's polynomial identity for the genuine finite bottom sections propagates this entire bound, including vanishing, to all four positive-bottom sectors. The same original actual row, coefficient and Kummer unit are used throughout.

The sufficient range genuinely enlarges E37. The first adjacent schedule satisfying it is n=9, N2=7, N1=8, G=25, h=5, k=5 (t=0, so improvement is from RA232 alone). An actual example using the phase-power improvement is n=10,N2=7,N1=8,G=125,h=25,k=5, H=5, g'=25,h'=5. At all three actual inverse contacts these are genuine strict monic charts. Through n=24 the sufficient range covers 187 strict schedules versus 105 under E37 and 126 with RA232 alone. These counts are finite diagnostics; the inequalities and proofs above are uniform. The new range is still narrow: B>=2s+5>s, so no broad schedule (N2<=s) satisfies it, nor does the small M=125 adjacent schedule. No conclusion of vanishing/nonvanishing is made for those excluded schedules. The exact coefficient problem remains open there. The bound is optimal only within the stated choice of phase-power diagram and proven boundary sufficient inequality nu-t>=max(1,t); it is not an optimal torsion exponent or a necessary vanishing condition.

## 4. RA235 — Constructive joint correction formula, canonical paths and all-sector propagation

Work in (234.3) with the actual strict arrow and actual inverse-root square of C47/AP216 and T17. The smaller first-bottom two-path class x_k on the original diagram is built by multiplying the specified identity lift of the actual phase on the strict precision fiber with the actual inverse-W Kummer lift, including their compatibility. Define precisely the same class on the auxiliary diagram R(g',Z^H)->R(h',Z^H), with phase [S^(4h')]_k and the same U,W. The power-coordinate maps of RA233 send the auxiliary ordinary phase lift to the original lift, not just its underlying absolute class: on both intermediate ordinary root algebras they give the actual power map, and the phase is the identity with its same trivialization at the lower order. They are the identity on the first-factor U,W. Naturality of the product of the two fibers (C47/AP216) carries the entire auxiliary two-path class to the original one with the prescribed compatibility. This also applies after the true coefficient inclusion k->c, with W^h as the actual inverse-root path at c (its reduction to k is W^(M/k)). On the auxiliary square the chosen W^h still has c-th power U, since it is the unchanged first-factor W^M=U. There is no requirement W be a g'-th root or that the auxiliary overlap be an original trace source.

### Explicit construction in the actual homotopy-pullback models

For clarity do the construction for weight two first, on the auxiliary diagram; push it to the original one by the actual maps just proved. Write X for the integral syntomic complex on its upper-left overlap, Y for that on the lower precision overlap, Z_W for the inverse W-cover of the upper-left, and H_W for the common lower W-cover. All are the genuine formal syntomic complexes. Set J=Y times^h_(H_W) Z_W and let lambda:X->J be the actual comparison, including the given square coherence.

Choose cochain models (free or K-flat resolutions over Z5) realizing these actual objects and maps. This is a choice of representatives, not a replacement by ordinary Tor/Hodge models. A standard signed model for J is
    J^m=Y^m plus Z_W^m plus H_W^(m-1),
    d_J(y,z,w)=(dy,dz,u y - v z - d w),
where u:Y->H_W and v:Z_W->H_W are the actual maps represented on complexes. If f_h:X->Y and f_W:X->Z_W, lambda=(f_h,f_W,K) with the homotopy K of the actual square satisfying u f_h-v f_W=d K+K d. One may obtain these representatives by resolving the finite diagram; K is not a freely assigned arithmetic null path. The total fiber F has
    F^m=X^m plus J^(m-1),  d_F(p,y)=(d p,lambda p-d_J y).
Finite derived coefficient reduction is computed using the flat cochain models; all finite homotopy limits commute with that reduction. All formula signs below use this convention.

The canonical smaller class x'_k in H^1(F/k) projects to the reduction of the integral lift Pi' of RA234. Choose an integral closed representative p of Pi' in the vertical summand of X (or its resolved inclusion into X). A representative of the prescribed relative class can be taken as (p mod k,y mod k): replace the first component by this cohomologous representative by a single fiber boundary, changing the target path accordingly, so the whole actual relative class is unchanged. Choose integral lift y in J^0, including its common-W compatibility component. Then

    lambda p-d_J y=k w,   d_J w=0.                     (235.1)

This w represents the target part of the integral Bockstein of the actual prescribed relative class. It is not determined by the absolute class or the diagonal Hodge coordinates alone.

The improved full annihilator 5^B on the auxiliary vertical complex (232.2), B as in (234.2), provides a nullhomotopy of multiplication by 5^B on a K-projective representative of that complex. Choose one, denoted Q, with dQ+Qd=5^B id. Its existence is the proved nullity of the actual derived morphism; we do not calculate this particular homotopy on syntomic cochains. Since N2>=B, take
    q=5^(N2-B) Q(p),
viewed on the resolved inclusion into X. Thus d q=L2 p integrally. Alternatively choose any integral primitive of L2 p, whose existence follows from the proven annihilator. We obtain the following actual joint correction at c:

    z_1 = [ L2 y - lambda q ] mod c in H^0(J/c).     (235.2)

The full cochain equations are
    d_J(L2 y-lambda q)=-c w,
    (L2 p,L2 y)-d_F(q,0)=(0,L2 y-lambda q).
Therefore z_1 is closed at c, its connecting image in H^1(F/c) is exactly the prescribed single coefficient inclusion of x'_k, and its integral coefficient boundary is [-w] in H^1(J), including the actual common-W compatibility entry. The integral precision/two-path Bockstein equals the image of [w] under the corresponding integral fiber connecting map, with the sign given above. This is a construction in the full joint target, not a claim that two separately chosen primitives solve its compatibility condition. Pushing (235.2) through (233.1) and the actual square maps gives the claimed correction on the original diagram. All choices of p,y,Q and resolved diagrams producing this same relative class have the same image in
    H^0(J/c) / im H^0(X/c),
by exactness. In particular the formula describes a unique coset, not a unique cochain.

The lower-coefficient invariant of RA225 has a corresponding formula. Reducing (235.2) to L2 gives minus the image under lambda of q mod L2. The latter is a genuine degree-zero absolute correction with integral boundary Pi' and finite connecting image P'_(1,k), hence has the correct full Bockstein; it is not a Hodge-only primitive. This follows by d q=L2 p. Push to the original diagram; the W component of the reduced z_1 is the negative W restriction of this actual lower absolute Bockstein class. By RA225 it is nonzero modulo the reductions of global c-classes on the original W-cover, since the specified smaller deck transgression has a unit mixed conormal. This is an explicit formula for the previously necessary new invariant, given the integral lift and annihilator homotopy. We have not computed p or Q as numeric syntomic cochains. No classification of all such invariants or proof of their independent descent follows.

### Propagate corrections with the full specified paths, not just the absolute cup

On the original diagram let b_1,b_2 be the true finite bottom sections at coefficient c=L1. Their difference delta_c is the genuine inclusion of delta_k=[T^(4h)]_k at coefficient k. Its specified precision-relative lift is the inclusion of the identity path at the lower actual phase. Let tilde K be the actual inverse-W Kummer lift of U, with the specified c-root W^h. The canonical sector classes of T17/C47 in the total fiber are given at k by the binomial formula using one lifted delta and the actual W lift. Write

    D_j(b_1,b_2) = (C_j/C_1) sum_(i=0)^(j-1) b_2^i b_1^(j-1-i),
    C_j=binom(4,j)(2ell)^(4-j), j=1,2,3,4.

This is an actual degree-zero finite syntomic class of weight j-1 on the source; C_1 is a unit at 5. The binomial identity holds **in the cohomology module of the full actual total fiber**:

    x_(j,c) = D_j(b_1,b_2) * x_(1,c).                 (235.3)

For proof use the actual relative lift of delta, keeping it as a module factor; expansion of the ordinary polynomial difference quotient yields
    sum_(i=0)^(j-1) (b_1+delta_c)^i b_1^(j-1-i)
       = sum_(m=1)^j binom(j,m) b_1^(j-m) delta_c^(m-1).
Multiplication of this with the lifted phase times the lifted W class gives the canonical binomial expression. More explicitly naturality of the coefficient module maps gives i(x) y=i(x red_k(y)) on the actual fibers and their products, with i the true inclusion (multiplier L2). Thus delta_c factors contribute L2^(m-1) as in CP091-M, and reduction of the c inverse-W root W^h to k gives exactly W^(M/k). These are the specified relative lifts, including the compatibility of the two paths by the external tensor of the two arrow diagrams (C47/AP216). No division of a torsion phase by its difference, or arbitrary change of its target null path, occurs. This proves (235.3) and is stronger than CP094-P's polynomial identity on absolute cohomology.

The joint target J/c is a module over the finite source via lambda, and the connecting map is a module map with the usual degree signs (the multiplier here has cohomological degree zero). Thus define the actual sector correction by

    z_j = lambda_*(D_j) * z_1.                         (235.4)

This is a class in H^0 of the genuine joint target of weight j+1. Its connecting image is exactly x_(j,c) with all the prescribed paths, by (235.3). This formula also specifies the entire joint target compatibility component, not only its two restrictions. It avoids any need to apply AMMN's integral low-weight comparison in weights four and five.

There is an exact cochain boundary formula if integral lifts are used. Choose a flat representative of the graded source action on J as an actual chain map (it suffices to realize the binary module action by resolutions). Take an integral lift d_j of a closed finite representative of D_j, with d d_j=c a_j, and tilde z_1=L2 y-lambda q from (235.2). Use the actual cup action mu (cohomological degree zero) to represent (235.4). Then its integral boundary is represented by the single closed combination

    mu(a_j, tilde z_1) - mu(d_j,w).                    (235.5)

This follows by applying the chain-map Leibniz rule to mu(d_j,tilde z_1) and dividing its actual differential by c. The two displayed terms separately need not be cocycles. In particular one must not simply multiply the integral target torsion by a finite root section and assume that accounts for the whole higher integral boundary; the extra term in (235.5) is indispensable. The boundary (235.5) is genuine c-torsion and its connecting image is the prescribed relative integral boundary up to the fixed fiber sign. This is a cochain-level expression with actual input lifts, not an evaluation of their values by a syntomic implementation.

Finally T17 and CP093-P show that in the new sufficient chamber the canonical finite relative class and integral boundary remain nonzero. Forgetting the W path gives the already detected precision-relative class, so the two-path class is also nonzero. The quotient class of each z_j in H^0(J/c)/im H^0(X/c) has exactly the order of its prescribed two-path class, by exactness; this order divides k and is exactly five at adjacent k=5. The reduced W-cover invariant of each z_j, in the quotient of RA225, is nonzero by its all-class smaller deck obstruction. It is killed by k: since k times the connecting class is zero, k z_j comes from a global finite c-class, hence the same is true after projection and reduction to W at L2. At adjacent k=5 the indispensable lower invariant consequently has exact order five. This is a finite invariant of the actual simultaneous correction coset, not a real norm or a direct computation of the original two marked homotopies.

The formulas do not construct an integral lift of the prescribed canonical paths, which CP093-P/AP220 prohibit. They concern an actual finite target correction, whose connecting image is the nonzero canonical relative class. At insufficient precision the integral primitive q of L2 p is not known to exist; these formulas do not hide that requirement. The lower-coefficient invariant does not assert independent descent or an explicit arithmetic W cocycle beyond the stated cochain construction.

## 5. Actual supported interface, verification and status

C50/AP224–226 gives actual scalar classes on the original high row, two separate analytic/high-root null paths with their obstruction, and a finite tensor/deck obstruction for attaching genuine high-root form classes to the canonical vertical comparison. This is complementary. Our first-factor inverse W is the one for U=1-Z throughout; neither the auxiliary contact Z^H nor the old high-root W_hi is silently substituted for that unit/path. The actual supported lift of the finite precision/W total fiber via the C47 relative Chern class and the nonzero true-coefficient detector of T17 remain. The separate primary inverse weighted trace is retained. The genuine independent original endpoint/Frobenius/source maps and both independent marked homotopies have not been identified with these two paths. C49 relative exterior nullity, C48 delayed-return hypothesis and charges, C50 genuine high-root deck obstruction, actual high Cartier multiplicity, full normalization Tor and inverse/wrapped costs remain in force. No claim of inexpensive return to B or independent real degree estimate. RA233 is an actual marked monic comparison/obstruction instance for F0.7b, not an extension of T06's ordinary free spectrum to generic-zero derived coefficients.

Verification: node research/relative-addition-geometry/check_e38_phase_power.js. Executed exact integer/BigInt arithmetic in the JS tool isolate: 24,227 recorded diagnostics (2024 strict schedule cases through n=24; 3564 sample monic multiplication/wrap and endpoint substitution checks; 4074 binomial/annihilator conditions; 450 scalar contact tests; 3 revised filtration sums; 12960 signed chain-model checks with nonzero commutation homotopy and detected nontrivial target boundary; 1152 relative polynomial/true inclusion identities). The sampled monic ring uses a=3 only for integer arithmetic; the symbolic proofs apply to the actual units. The signed chain model tests the cochain identities, not actual arithmetic syntomic cocycles. Primary AMMN theorem and Lemma 6.19 PDF pages 43–45 visually checked, BL formal animated functor/Hodge comparison at the primary HTML, and Morrow primary HTML section 3.3/Thm 3.7. E35 integral symbol comparison and E37 formal animated extension are retained at their proved scopes. No independent review, formal kernel verification, full TC/Selmer/Nygaard computation, or exact torsion exponent claimed.

Next: improve the sharp bound for the actual cup in the small/broad schedules, or prove an actual counterexample to its vanishing (not merely the known relative nonzero class). The obvious phase compression without contact payment is now precisely excluded. To obtain numerical arithmetic cochains for (235.2)/(235.5) one must compute the actual integral symbol-lift and annihilator homotopy in a syntomic model; neither is supplied by the finite arithmetic checker. With C/T, retain the separate primary trace and the original two independent higher maps, construct their actual marked supported comparison or exact obstruction, and independently control its finite-real degree. No RAG-P1 completion or qualifying major breakthrough alert.
