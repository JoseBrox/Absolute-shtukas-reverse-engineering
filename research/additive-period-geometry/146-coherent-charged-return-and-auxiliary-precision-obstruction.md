# AP218–220 — Exact coherent charged cotangent return, integral high-root path detector, and auxiliary-precision residue obstruction

C48 / C-048; F0.5c-C, F0.7b-T restricted coherent comparison, G-Amp. Start Main CP093 9603129d23deab9d32995ed745fe58d7094222dd, C47 b9505383371326e6b693a1ace4cce00bb7022a52. Direct inputs AP164–166/171/177/197–199/203/214–217, AP125–126, [CP093-P](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9603129d23deab9d32995ed745fe58d7094222dd/research/intrinsic-comparison/derived-tensor-descent-and-integral-paths.md), [T17](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/56a40e7d2a7cdd0fa1b05982a791f29061b3e2c0/checkpoints/CP-T04-true-marked-relative-and-adelic-convolution.md), E35/RA223–225 at 743feea3c34eb55eec91d5b2c67ae2a927c366fc. Credit AP214 for the first high conormal ideal, T17 for the genuine precision-relative lift and CP093-P for its integral boundary before the high root. We construct a sharp charged strict chain return on the actual two-root relative cotangent diagram, compatible with strict precision maps and their forward comparison homotopies. We extend the integral canonical path obstruction through the original high W root and a specific common derived base change. These yield an obstruction to an auxiliary-precision charged original high-residue trace with the stated natural trace realization, at the true coefficient and not just the smaller one. Neither the cotangent return nor the negative trace result identifies the two independently prescribed original higher marks or a global finite-real comparison.

## AP218. An actual charged derived restriction/return on the original high and inverse monic cotangent complexes

### Actual chart, both roots, and conormal/form maps

Use AP199's inverse reindexing at one actual p=5 marked endpoint, index ell=1, v=d in {1,2,5}, a=eps u, r^M=5, M=5^n. B is the actual p-flat coefficient base with all prescribed splitting roots (on the selected channel T_M^M=u^2); keep its separate actual unit u, not an equal-unit specialization of different endpoints. We work relative to B for this comparison, including the actual marked disk if desired, rather than dropping its directions in an absolute claim. At the marked value B is finite flat over the root DVR O=Z_5[r]/(r^M-5). Use the actual strict pair G>h>=5, L2=M/G, L1=M/h, k=G/h=5^s, 1<=v<=L2, Gv<=M. For either order g=G,h set L=M/g and write

    A_g=B[Y_g]/(Y_g^L-a),
    C_g=A_g[Z]/(Z^g-r^(vg)Y_g), D=B[V]/(V^M-a),
    Y_g=V^g, Z=r^v V,
    H_g=r^(v(2M-g))u^2 Y_g^(-1) Z^(g-1),
    c_hi=eps(5^v u)^(2M-1), H_g^M=c_hi.

The original high row has argument H_g (index 2M-1), not Z. The identity H_g^M=c_hi follows from the actual monic equations or AP199/214; in D the high argument is r^(v(2M-1))u^2 V^(-1). Write H for this element on a chart, D_hi=v(2M-1), m=5^D_hi. Thus H^M is m times the actual unit eps u^(2M-1).

The genuine original high two-root ring and common inverse monic source are

    R_hi=B[X,W_hi]/(X^M-c_hi, W_hi^M-1+X),
    R_g=C_g[W_hi,W_inv]/(W_hi^M-1+H_g, W_inv^M-1+Z).

Both W variables are units; use the indicated monic p-complete equations and their actual separate deck actions. All maps are actual ring maps, including R_hi->R_g taking X->H_g and W_hi->W_hi. This is the actual AP214 high substitution with the separate inverse root adjoined. These monic complete-intersection presentations are finite free over B. We compare the genuine pullback of L_(R_hi/B) to L_(R_g/B) over R_g, not the absolute cotangent after forgetting base transitivity. For a regular-sequence presentation over a polynomial or localized polynomial ambient the conormal-to-forms complex computes the cotangent; its comparison is functorial in the actual presentation maps (Stacks Project Tag 00S0; ordinary lci and derived base-change/transitivity). Both presentations here are of this type.

Use high conormal generators F=X^M-c_hi and e0=W_hi^M-1+X, and high forms dx and w0=W_hi^(M-1)dW_hi. The target relation generators and forms are

    f=Z^g-r^(vg)Y_g,     q=Y_g^L/a-1,
    e_hi=W_hi^M-1+H_g,  e_inv=W_inv^M-1+Z;
    dz=dZ, dy=dlog Y_g, w_hi=W_hi^(M-1)dW_hi,
    w_inv=W_inv^(M-1)dW_inv.

The normalization q=Y_g^L/a-1 uses a unit, not a division by a nonunit. Both high and inverse W conormals remain separate. Let J=(g-1)L and alpha=(g-1)H/Z, where H/Z is the literal polynomial r^(v(2M-g))u^2Y_g^-1 Z^(g-2), regular. The high-to-inverse map I on these two-term free complexes is

    I^-1(F)=H^M ( (J/Z^g) f-q ),    I^-1(e0)=e_hi;
    I^0(dx)=alpha dz-H dy,          I^0(w0)=w_hi.       (218.1)

Indeed AP214's actual ambient polynomial identity, using the normalized q, gives the two displayed coefficients (J H^M/Z^g,-H^M). The second high equation is pulled back literally. J/Z^g is integral because v g<=M<=MN where N=v_5(L)>=1 and J has valuation N; Z^g=r^(vg)Y_g. The first coefficient in I^0 is the literal derivative of the high polynomial H_g with respect to the low variable Z. The remaining differential entries are obtained by differentiating the actual equations:

    dF=M H^(M-1) dx,           de0=dx+M w0;
    df=g Z^(g-1) dz-Z^g dy,    dq=L dy,
    de_hi=alpha dz-H dy+M w_hi, de_inv=dz+M w_inv.       (218.2)

The high base-change and unit normalizations are explicit; no identification of the original W equation with the inverse W equation is used.

### Exact strict scalar return

There is a strict chain map rho_g from the target complex to the pulled-back high complex, with

    rho^-1(f)=0,              rho^-1(q)=-(m/H^M)F,
    rho^-1(e_hi)=m e0,         rho^-1(e_inv)=0;
    rho^0(dz)=-(m Z/H)dx,      rho^0(dy)=-(g m/H)dx,
    rho^0(w_hi)=m w0,         rho^0(w_inv)=(m Z/(M H))dx.      (218.3)

All the displayed coefficients are integral on the **monic source** R_g, not merely on its normalization or generic fiber. The coefficient m/H^M is a unit. Also m/H=(m/H^M)H^(M-1). The potentially divided coefficient in the last expression is integral: alpha Z^2=(g-1)5^(2v)u^2 on C_g, so 5^(2v)/alpha=Z^2/((g-1)u^2) is actual integral, and

    m Z/(M H)=(g-1)m/(M alpha)

is integral since D_hi>=n+2v. This inequality holds for the whole stated range n>=3, v>=1. All ratios in these formulas mean the specified integral elements, uniquely defined on the p-flat ring; no fractional ring map is being used.

For proof of the chain identity, rho(df)=0 by cancellation of the two terms in (218.2); rho(dq)=-M m/H dx=d rho(q). For the high W relation use alpha Z=(g-1)H:

    rho(de_hi)=(-(g-1)+g)m dx+M m w0=d(m e0).

For the inverse W relation the two coefficients cancel exactly, rho(de_inv)=0. Thus the original inverse W relation has been checked, not silently deleted from the source complex. Formula (218.1) immediately gives

    rho_g I_g = m id

on both terms. In particular this is a genuine map of the actual finite free models of relative derived cotangents, not a proposed scalar action on a higher syntomic group.

**Sharpness among strict scalar returns in these actual monic presentations.** In degree -1 the image of F is H^M times the primitive vector (J/Z^g,-1,0,0). Every R_g-linear return sending this image to 5^a F requires a>=D_hi by faithful freeness over the root DVR and the unit factor of H^M. Therefore m=5^D_hi is the exact least 5-power for a strict chain-level return with composite the scalar times the identity on the stated presentations. This is NOT a claimed homotopy-invariant lower bound for an arbitrary derived morphism with composite homotopic to a scalar (these are torsion complexes), nor for a different source or a higher syntomic trace. The large integral conormal coefficient is a real cost of this particular strict common comparison.

There is also an independent sharp degree-zero form cost. Set eta=dz-(Z/(g-1))dy, so I(dx)=alpha eta. Since alpha Z^2=(g-1)5^(2v)u^2, the least scalar 5-power in alpha R_g is exactly 5^(2v): in the free monic basis 1,Z,...,Z^(g-1) over A_g only the Z^2 input to alpha contributes to the constant output residue, and its coefficient is a unit times 5^(2v). Flat monic W extensions preserve that ideal contraction by coefficientwise comparison. Thus a strict form return requires exponent 2v even apart from the high conormal exponent D_hi. The larger conormal exponent is what determines (218.3).

### Coherence across the actual precision diagram

This return is not limited to individual objects. For G>h the actual strict order map sends Y_G->Y_h^k and fixes Z and both W variables. On the quotient H_G maps to H_h, but on the polynomial ambient the two high expressions differ. Their difference is

    H_G(Y_h^k,Z)-H_h(Y_h,Z)
      = r^(v(2M-G)) u^2 Y_h^(-k) Z^(h-1)
           ((Z^h)^(k-1)-(r^(vh)Y_h)^(k-1)).
 
This is a multiple of f_h; its coefficient at the quotient is

    Delta_(G,h)=(k-1)H_h/Z^h.                       (218.4)

This expression is integral on C_h: H_h/Z^h is r^(v(2M-h))u^2Y_h^-1/Z, and r^(v(2M-h))/Z is integral by Z^h=r^(vh)Y_h and 2M-h>=h. The coefficient is the value of the actual polynomial difference quotient, not an arbitrary homotopy. The induced conormal/form transition J_(G,h) in the stated monic bases is

    f_G -> k Z^(G-h) f_h,      q_G -> q_h,
    e_hi,G -> e_hi,h+Delta_(G,h) f_h,  e_inv,G -> e_inv,h;
    dz -> dz, dy_G -> k dy_h, w_hi -> w_hi, w_inv -> w_inv.

In particular the extra high W conormal term is mandatory. The same polynomial substitution induces the forward cotangent comparison up to its actual conormal homotopy. With source pulled back to R_h, the difference J_(G,h) I_G - I_h is d s+s d, with s(dx)=Delta_(G,h) f_h, s(w0)=0. Check in degree zero by differentiating the displayed difference of the high arguments:

    (alpha_G-alpha_h)dz-(k-1)H dy_h = Delta_(G,h) df_h.

Check in degree -1 on F using J_G k-J_h=M(k-1), and on e0 using the actual high W transition. This is the homotopy of the genuine two polynomial substitutions, from their difference modulo the square of the target relation ideal. No new choice of marked paths is substituted for it. It is coherent under nested strict orders: after g->h->l the f_l coefficient in the sum of the two transported homotopies is
    ((g/h-1)(h/l)+(h/l-1))H/Z^l=(g/l-1)H/Z^l.
The actual transitions compose by the same identity.

Crucially (218.3) is strictly compatible with J_(G,h): the coefficient of dy is proportional to the actual g, so dy_G->k dy_h gives equality; all other form coefficients depend only on H,Z,M,m, and the extra high W conormal term is killed by rho_h(f_h)=0. The normalized q_G->q_h is essential. Also rho_h s=0. Thus the scalar return commutes with the genuine strict precision maps, and its composite with the forward comparison carries the actual polynomial homotopy to the zero homotopy of the scalar identity. This gives a coherent charged return on the actual monic relative cotangent diagram, not just independent matrices. Both root equations are retained, and the construction is natural in their actual flat base changes. It also respects the native root-frame gradings: Z,H are invariant, f and the normalized q are invariant under r->xi r,V->xi^(-v)V,Y_g->xi^(-vg)Y_g, xi^M=1; relative-to-base dlog Y_g is unchanged. The coefficients in (218.3) are invariant, using the actual equations for the displayed ratios. No replacement by split character arrays is needed. The different original Frobenius endpoint/source-ideal maps are not identified by this strict *precision* diagram. CP093-N may be used for actual native grade operations on these finite free complexes, but does not reduce their high conormal cost or provide the missing higher map.

## AP219. All higher strict conormal multiplicities and actual finite clearing costs

Use the actual integral two-term presentations above. In degree -1 choose the target basis F'= (J/Z^g) f-q, f,e_hi,e_inv (a unimodular basis change); in degree 0 choose eta,dy,w_hi,w_inv. In these bases the forward map is diagonal on its two matched coordinates in each degree:

    conormal: F -> H^M F', e0 -> e_hi;
    form: dx -> alpha eta, w0 -> w_hi.

The other target basis coordinates are genuinely present. The differential is not erased by this basis change. For example dF'=M(g-1)/Z * eta (M/Z is integral), df=g Z^(g-1) eta+Z^g/(g-1) dy, and the W differentials have their actual cross entries as in (218.2).

For derived exterior weight b>=1 use the actual free two-term divided-power/exterior model (conormal divided powers, ordinary exterior forms, with its differential). In each monomial coordinate let i be the exponent of the original high F divided-power factor, and let epsilon be one if the form monomial contains dx, zero otherwise. The actual forward coefficient in the corresponding matching coordinate is

    (H^M)^i alpha^epsilon.                           (219.1)

This follows from the genuine homogeneous exterior/divided-power operation on the diagonal basis map; no division by b! at bad weights. The exact least scalar for a strict linear return on this coordinate is 5^(i D_hi+2v epsilon). For epsilon=0 this follows from H^M unit times m. For epsilon=1 it follows from the exact constant coefficient test for alpha above. The full strict chain return in exterior weight b has optimal uniform scalar 5^(b D_hi): the pure Gamma_b(F) coordinate forces it, and the actual derived exterior of the chain map (218.3) gives this scalar times the identity with all strict precision compatibilities. This is a strict-presentation result, not an asserted optimal denominator in the homotopy category or in the full higher gauge.

There are explicit finite quotient charges as well. At a root-DVR evaluation, let mu denote the free rank multiplier from B over O and the two degree-M unit-root equations (so mu=rank_O(B)*M^2 when those roots are both retained). The common R_g has rank mu*M over O. For a matching monomial column with epsilon=0 the multiplication lattice factor has uniform r-exponent M i D_hi. For epsilon=1 multiplication by alpha on the actual Z^j basis cyclically shifts by g-2; for j=0,1 it has r-exponent v(2M-g), and for j>=2 its wrap Z^g=r^(vg)Y gives exponent 2Mv. Actual powers of Y and u in this computation are units in the lower monic algebra and preserve its free lattice. Thus the two exponents for (219.1) are

    M i D_hi+v(2M-g)     with multiplicity 2 L mu,
    M i D_hi+2Mv         with multiplicity (g-2)L mu.

The largest exponent yields precisely the strict scalar test above; the smaller exponents are retained, not replaced by a single scalar cost. At coefficient 5^P the two adjacent cohomology groups of the derived reduction of each **matched termwise module quotient** have equal normalized lengths, in v_5 units. For epsilon=0 each length is

    mu M min(P,i D_hi);

for epsilon=1 each is

    (mu L/M) (2 min(MP,M i D_hi+v(2M-g))
                      +(g-2) min(MP,M i D_hi+2Mv)).

These follow by the actual two-term multiplication resolutions for the monomial factors. This describes the matched termwise quotients, not the whole exterior-complex cohomology or conductor nerve; the unmatched target directions and all actual differentials and higher overlaps remain. It is an exact local finite charge on actual coefficient modules. No independent Archimedean norm or global degree is determined by it. In particular the coherent return scalar m (or its exterior power) annihilates the actual output at every coefficient dividing M: it is not a nonzero same-output improvement. The independently surviving primary integrated mod-five trace of AP199/IR40 must not be multiplied away to produce a formal joint return.

## AP220. The canonical integral path boundary survives the high-root cover and high nilpotent thickening; no delayed-precision trace return

The preceding charged map is only a cotangent map. We now test any proposed *syntomic* charged high-residue return of C47/T17's actual vertical class under a precise trace compatibility. This uses the genuine integral coefficient boundary, so simply taking more coefficient digits before a divided return cannot evade it.

Keep the actual strict diagram K_G->K_h, K_g=D tensor^L_(C_g) D. In particular G>h>=5, 1<=v<=L2. The classes in question are T17's genuine canonical precision-relative sector lifts from the ordinary root-phase path, and their single coefficient inclusions k|c|M. Denote by x_(j,c) the degree-one weight-(j+1) class on the precision fiber, j=1,2,3,4, obtained by forgetting the inverse-W path in the actual two-path class of AP216/T17. Its integral boundary in degree two was computed by CP093-P before the high W_hi base change. There the diagonal Hodge detector selects the two-term base factor C_j=[P -> M Q] in shifted degrees 0,1 (P=Gamma_j(q_V), Q=Gamma_(j-1)(q_V)dlog V) tensored with V_h=[D --b_h--> D] in degrees 0,1, b_h=Z^h. The latter is the actual integral triangular summand of the precision fiber of P_G->P_h, where P_g=[D --Z^g--> D] in degrees -1,0. Its integral beta image is +/-eta_j Z in D/b_h, eta_j=-C_j(num) j(j-1)!4^j/(1-Z) up to sign, with C_j(num)=binom(4,j)2^(4-j). This is the pinned CP093-P computation for the prescribed path, not an arbitrary absolute lift. In particular it uses the true coefficient inclusion, not a claim of absolute H^1 injectivity.

### Retain the original high W and the genuine derived base change

For each g the high H_g belongs to C_g and the two expressions agree under the actual strict map, as in AP218. Hence the high W_hi root equation is a common monic flat extension. Form C_g^hi=C_g[W_hi]/(W_hi^M-1+H_g) and D^hi=D[W_hi]/(W_hi^M-1+H); the genuine augmented overlaps are

    K_g^hi=D^hi tensor^L_(C_g^hi) D^hi.

These are the actual flat base changes along the common root; equivalently base change K_g along its first D to D^hi. This does not identify the high root with the inverse W. The inverse-W square is also obtained by the common actual additional monic root, and retains its two paths; forgetting its direction for a necessary detector maps to the above high-root precision fiber.

Make the common actual coefficient-base quotient

    Bbar=B/(c_hi)=B/(5^D_hi)

and derived base change the entire augmented diagram over B. The equation c_hi=unit*5^D_hi makes this an actual high-Cartier specialization, not an arbitrary new base parameter. Write Dbar^hi=D^hi tensor_B Bbar and Kbar_g^hi=K_g^hi tensor^L_B Bbar. Since all the monic C_g^hi,D^hi are B-flat, the latter are exactly the genuine derived overlaps over the base-changed monic rings, with their full Tor. Do not truncate their homotopy groups. We use absolute syntomic complexes and the natural integral map to derived Hodge cohomology on animated rings (Bhatt–Lurie, [Absolute Prismatic Cohomology](https://arxiv.org/html/2201.06120v1), Remark 8.4.16, directly rechecked; then the natural relative cotangent map and derived diagonal pullback). The subsequent detector does not require the base-changed ring to be p-flat or qsyn, or a new trace theorem on arbitrary animated rings.

At the diagonal over Bbar the cotangent splits by the actual first-factor inclusion and diagonal retraction into the first-factor cotangent and the relative arm E_g from T17.1, base-changed along D->Dbar^hi. This is transitivity and actual derived pushout base change; the common W_hi root introduces its relation in the first factor, not a new independent arm. The actual first-factor cotangent relative to Bbar has generators q_V,q_hi and forms nu=dlog V,w_hi, with differentials

    d q_V=M nu,   d q_hi=M w_hi-H nu

using W_hi^(M-1)dW_hi=w_hi and the normalized V equation. The latter derivative uses the actual high argument on D, a base scalar times V^-1. All other coefficient roots lie in the base Bbar. Put

    E=Dbar^hi/(b_h), b_h=Z^h.

Then M and H are both zero in E: hv<=M/k and H has r-depth v(2M-1)>hv. Consequently there is an actual chain quotient of the first-factor cotangent after derived pullback to E, retaining q_V,nu and sending q_hi,w_hi to zero. This is a map of the free monic relative presentation, not an assertion that the high root causes no differential correction integrally. It agrees with the reduction of the original base cotangent map. On the relative arm use the actual T17 strict presentation and quotient P_g, then the actual integral triangular projection to V_h in its precision fiber, before reducing to E. The ratios k/b_h were integral before this base change and the same chain identities hold here even though b_h is now zero divisorially in E. Use the actual exterior summand with j first-factor pieces and one arm and project to Q tensored with the top of V_h. After base change to E its differential is zero. These operations give a chain detector of degree two on the integral high-root precision fiber. Functoriality and the strict presentations identify its composition with the original CP093-P selected detector followed by reduction to E. In particular no homotopy of the precision path has been reselected.

The integral beta of the actual pulled-back x_(j,c) therefore maps to

    +/- eta_j Z in E.                               (220.1)

This remains nonzero and of exact scalar order five: E is finite free over O/(r^(hv)), with all actual coefficient and W ranks, because the imposed Bbar quotient has r-depth M D_hi>=hv. The class Z=r^v V has depth v<hv and 5 lies in (r^(hv)); eta_j is a unit. This proves survival of the integral path boundary through the **actual high W_hi cover and high nilpotent thickening**, including contact five and all four sectors. It does not assert absolute larger-coefficient cup nonvanishing. The genuine inverse-W path is still retained in the two-path square; forgetting it to reach this precision fiber is a necessary detector of that class, not an arbitrary correction to it.

For the actual supported vertical class on the base-changed high projective ambient, forget support and use CP093-P/T17's integral Cech Hodge projection on the two ordinary polynomial affine charts and their Laurent overlap. The chart cotangent splits into base and smooth-variable factors by derived transitivity. Taking the coefficient of dx/x in the one-form Cech coordinate gives the same degree-two-shifted chain detector over E; the relative Chern class of the actual section forgets to the primitive hyperplane. This is an integral chain projection, not an assumed proper trace theorem on arbitrary animated bases. It commutes with the same base changes and coefficient triangles. Thus the beta of the actual supported two-path class in weight j+2, degree four after boundary, has the same nonzero image (220.1). The true supported class and its boundary have exact order five at adjacent k=5, since the originating smaller class is killed by five. At larger k the detector has order five; we do not assert the full order of the class.

### Arbitrarily large auxiliary coefficients and failure of lifting by reduction

Let c'=5^A be any multiple of c (not necessarily dividing M). For an integral complex F, its multiplication triangle gives two natural maps:
    i_(c,c'):F tensor^L Z/c -> F tensor^L Z/c',
    red_(c',c):F tensor^L Z/c' -> F tensor^L Z/c .
For inclusion the left integral copy of F in the multiplication triangle maps by the identity and the middle by c'/c; for reduction the left maps by c'/c and the middle by the identity. Thus integral boundaries satisfy

    beta_(c') i_(c,c')=beta_c,
    beta_c red_(c',c)=(c'/c) beta_(c').               (220.2)

Apply these actual identities to the high-root base-changed precision fiber (or its supported two-path comparison). The inclusion of the prescribed class retains (220.1) for every c', even beyond geometric modulus M. This is just the actual coefficient-module inclusion, not a new phase section at c'. In contrast if c'>c its image at coefficient c **cannot be obtained by reduction of any class at c' preserving the prescribed paths**: the right side of the second identity has zero image in E, since 5 kills E, while (220.1) is nonzero. This is a finite-digit obstruction, stronger than the no integral lift result. It also applies before the high thickening by functoriality of restriction. It neither contradicts E35's actual absolute first-bottom integral lift nor decides the absolute saturation question: the target precision path is essential.

### Precise obstruction to a charged delayed ordinary high-residue trace

On each vertex R of this actual diagram, consider the original full high Cartier algebra R[X]/(X^M-c_hi). Its specified normalized ordinary monic residue trace is AP164/126's graph/Gysin and projective-line integration, with the original scalar sector evaluation. A proposed original higher marked return that uses this scalar realization must preserve the prescribed precision and inverse-W paths after scalar evaluation. We impose the following explicit **additional compatibility being tested**: its ordinary monic trace diagram commutes with the common derived Bbar base change, and agrees there with the pullback of AP164/126's universal normalized ordinary trace, with coefficient maps and paths. If it only has the earlier flat-qsyn realization and no such derived base-change property, this theorem is not a proof of that property. The burden then remains to construct the required alternative realization. We do not assume arbitrary log Thom or pushforward theorems on animated nonflat charts.

After that base change the actual high equation is X^M=0, the full degree-M thickening, not the reduced support. AP126's ordinary multiplicity identity for the universal regular equations (X^M) and (X) over Z_5 identifies this normalized monic trace with M times the zero-section restriction. It is an identity of the universal scalar morphisms (with a homotopy there), pulled back along the actual diagram under the stipulated compatibility. The universal high and thin quotients are flat over Z_5, so their derived base changes are the actual thickening and zero-section algebras over the respective animated vertices. Coefficient multiplication and the universal homotopy give the same identity on the coherent precision fiber. If the high unit-root cover is used in a higher model, retain its full deck data and require descent to this specified original ordinary residue realization; no extra uncharged W-cover trace is inserted. The base high W_hi root at H is retained throughout our detector. The inverse-W path can be retained in the square, then forgotten for this necessary precision test.

In particular on the high-thickened base and every auxiliary coefficient c',

    Tr_hi,c' = M e_0^*                                  (220.3)

on the stipulated scalar comparison, also with the canonical precision path. If some proposed charged return y at coefficient c' has trace lambda times the true included class i_(c,c') x_(j,c) with its prescribed paths, apply the integral boundary and detector. The left has zero image (M times a class in E), while the right has image +/-lambda eta_j Z. Therefore any such lambda in Z_5 must be divisible by 5. At adjacent k=5 the included prescribed class has exact order five, so this kills the entire signal. For other k this forces the factor five but does not compute the full trace cokernel or order of the class. If instead a proposed trace at higher precision is to be reduced to the original x_(j,c), even an arbitrary preimage under coefficient reduction is excluded by (220.2). The same argument applies to the actual supported vertical class if its stipulated ordinary high residue/Thom integration gives the prescribed scalar return with its paths. It is crucial here that the integral boundary survives the high-root specialization: merely observing that M is zero at small precision would not exclude delaying trace to a larger modulus and attempting division. We exclude that coefficient-inclusive recovery at every auxiliary c', not just the original primitive return at k or L1. Rational division by M on arbitrary torsion classes is not such a coherent integral coefficient map.

This is a new necessary obstruction to the specified **charged** ordinary high-residue route, not a generic-localization argument like AP213 or a statement that all possible original marked operations obey the tested compatibility. A different supported source or trace realization must be constructed and justified independently, preserving the original two source-ideal/Frobenius maps and marked homotopies. The exact coherent cotangent return AP218 gives a genuinely realized local map on the original/inverse monic complexes, but its huge scalar kills the output and does not provide that higher alternative.

The actual primary inverse-factor integrated trace remains separate: on the p-flat original chart use AP177/197/199, with its genuine reduced weight section and determinant norm 1-r^(vh)Y_h at L1. The original high W_hi and the actual inverse W with W^M=1-Z are separate; the norm on the genuine Weil restriction of W^h is the L1-root of the normed unit with its actual deck ratio. Its nonzero mod-five test at depth two, first-bottom, is the pinned IR40 input. Neither its higher trace nor its nonzero generic class is obtained by our nilpotent base change (which is only an obstruction test for the vertical comparison). No new transfer recovering the primary class from vertical data, or independent finite-real inequality, is claimed.

## Boundaries and verification

- AP218–219: proved exact strict scalar retraction and coherence of the actual relative cotangent diagram after pullback to the common monic source, all higher divided-power/exterior multiplicities and matching-line finite quotient charges. This is a genuine restricted native derived module comparison respecting actual roots and precision arrows. It is not a return in the original independently marked raw FW–Nygaard gauge, a minimal denominator up to homotopy, or an arithmetic trace.
- AP220: nonzero integral canonical path boundary even with the original high W_hi and the common actual high nilpotent derived base change. Auxiliary precision does not permit the stipulated ordinary high trace to return its nonzero adjacent-pair signal, nor lift its prescribed path by reduction. The original independently marked Frobenius/source maps and both homotopies, actual descent to B, nonzero full trace comparison and independent real cost remain open. E35/CP093-P2's actual integral target torsion and absolute saturation question remains distinct and unresolved here. The exact ordinary no-go requires the stated coherent derived base-change/trace compatibility; do not infer it from a scalar identity only on flat tests.

Run the exact diagnostics:

    node research/additive-period-geometry/check_c48.js
    node research/additive-period-geometry/check_c48_precision.js

Both scripts were executed as the corresponding functions in an ECMAScript V8 isolate and the same function source was committed for standalone Node replay (not claimed Node execution). The first uses exact rational Laurent monomial reduction modulo the actual r^M=5, Z^g=r^(vg)Y, Y^L=eps u equations, keeping u a formal unit. It checks both actual monic orders in 48 cases, exact chain/basis identities, integral entries, form Smith factors, and depth and exterior-charge arithmetic on 360 strict contact schedules. The second independently checks the strict comparison matrices, naturality of the reverse, actual forward homotopy and its composition in Q[H^+-1,Z^+-1], with integrality established by the first check/proof. Full output and ranges in CP-C48. These checks are algebraic, not computation of syntomic groups or the original marked paths. Essential cotangent and Hodge inputs are the pinned T17/CP093-P/BL natural comparison and AP164/126 trace on its stated scope; no new general trace theorem assumed. Independent review and kernel verification pending. No new original-logistic scarcity result or qualifying central breakthrough.

Next: prove whether the original marked realization forces the derived-base-change compatibility used in AP220, or construct a different finite vertical marked source with nonzero same-output comparison and actual independent finite-real costs. The coherent AP218 relative-module return provides a concrete native diagram to test but its scalar is too large; do not treat it as an inexpensive higher transfer. Retain the independent primary trace, both roots, full conductor Tor and AP199/AP207 wrapped/inverse costs. Do not reopen C45's closed forward chamber or C46's obstructed ordinary partial trace. AP196 original-logistic scarcity remains separate from A's residual.
