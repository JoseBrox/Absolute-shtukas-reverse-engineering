# AP221–223 — Exact homotopy return ideal, coherent exterior nullity, and the surviving finite tensor line

C49, continuation of live C-048; F0.5c-C, restricted native F0.7b-T and G-Amp. Main CP093 9603129d23deab9d32995ed745fe58d7094222dd unchanged at start; C48 8870557a9c5b0fb93742a390e9175f6d9c420efd. Direct inputs [AP218–220](146-coherent-charged-return-and-auxiliary-precision-obstruction.md), AP199/214, T17/CP093-P and CP093-N at their stated scopes. New dependency heads E36 f4cf6739a407e88b07954423598fbe4c41ce2fe1, T05 4c75035a1efdb96cfb416befb430fb48fd3285bd: E36's actual target torsion candidates and unresolved absolute saturation are separate; T05's native costed category and its distinction between modular, exact marked, and derived orders are relevant for the realized comparison below. No use of an external comparison theorem as a premise.

AP218 gave a sharp STRICT scalar return on the actual two-root relative cotangent diagram. Here we compute the optimal scalar return up to homotopy on that SAME diagram, rather than assuming strict sharpness is a derived obstruction. We also prove a stronger coherent nullity theorem for its derived exterior comparisons in every weight >=2. This theorem concerns the relative cotangent functor, not arbitrary higher syntomic operations. The ordinary finite tensor comparison behaves differently: it retains a primitive form line. This supplies a concrete costed native comparison and negative control for a purported realization of the original higher marked map solely by relative cotangent exterior operations.

## AP221. Actual homotopy return ideal at weight one

### The same actual arithmetic diagram

Use the marked-value chart of AP218 with p=5, M=5^n, r^M=5, n>=3, actual depth v=d in {1,2,5}, actual endpoint unit u, sign eps, and inverse row V^M=a=eps u, Z=r^v V. The original high coordinate is H of row 2M-1, not Z. Keep the actual coefficient-splitting B over the root DVR O=Z_5[r]/(r^M-5), finite flat with the indicated monic bases; do not identify the different original Frobenius endpoint units. For the actual strict pair G>h>=5, G/h=k, L_2=M/G, L_1=M/h, Gv<=M, write g=G or h (or any of the intermediate strict orders satisfying gv<=M, 5<=g<M) and L=M/g. Use AP218's actual rings

    A_g=B[Y]/(Y^L-a), C_g=A_g[Z]/(Z^g-r^(vg)Y),
    H=r^(v(2M-g))u^2 Y^-1 Z^(g-1),
    R_g=C_g[W_hi,W_inv]/(W_hi^M-1+H,W_inv^M-1+Z).

The original high Cartier and high W source is R_hi=B[X,W_hi]/(X^M-c_hi,W_hi^M-1+X), mapping X->H. Set

    D_hi=v(2M-1), mu=H^M=c_hi=eps u^(2M-1) 5^D_hi,
    lambda=M H^(M-1), t=M lambda=M^2 H^(M-1).
    
In particular

    H Z=5^(2v) u^2,
    lambda=mu (M/5^(2v)) u^-2 Z,
    t=mu (M^2/5^(2v)) u^-2 Z.                    (221.1)

These identities are on the monic ring itself. Fractions here refer to actual integral elements where asserted integral, or computations in the localization at 5; no fractional ring map. All actual high and inverse W roots, their independent actions and the actual precision transitions are retained. The comparisons are R_g-linear after the actual derived pullback from R_hi and relative to B, not identifications of the full absolute or log cotangent. All exact scalar contractions to O below are at the specified marked-value free monic chart (the displayed strict maps also extend to the stated p-flat parameter bases).

Write P_hi for the pulled-back high cotangent complex and Q_g for the inverse-source cotangent complex. In degrees -1,0 their genuine free presentations, in the bases of AP218, have differentials

    d_hi = [[lambda,1],[0,M]],
    d_g = [[g Z^(g-1),0,alpha,1],
           [-Z^g,L,-H,0],
           [0,0,M,0],
           [0,0,0,M]],
    alpha=(g-1)H/Z.

Here the high relation basis is F,e0, the forms dx,w0, the inverse relation basis f,q,e_hi,e_inv and forms dz,dy,w_hi,w_inv. In particular q is the normalized relation Y^L/a-1 and dy=dlog Y. Both root variables are units; w denotes W^(M-1)dW. Both two-term differentials are injective: their determinants are M lambda=t and M^3 Z^(g-1), regular since the monic equations make H and Z regular and the base is p-flat. Thus both complexes are actual finite free resolutions of their degree-zero coker modules.

Contract the high unit pivot naturally: use F_*=F-lambda e0 and dx+M w0. The latter is the differential of e0 and gives a contractible direct summand. The remaining high complex is

    A=[R_g F_* --(-t)--> R_g w0]                      (221.2)

in degrees -1,0. This contraction is integral, natural under the actual strict precision maps (H is common), respects the root frame and retains the original high W relation through F_* and w0. The actual forward map I_g after this inclusion of A is the chain map

    i_g(F_*)=s_g=mu((J/Z^g) f-q)-lambda e_hi,
    i_g(w0)=w_hi, J=(g-1)L.                           (221.3)

It is strictly natural across the precision diagram: AP218's actual forward polynomial homotopy sends w0 to zero, so its restriction to A is zero. Equivalently verify the conormal entry under the actual G->h map: the f_h coefficient of the difference is
    mu(k J_G-J_h)/Z^h-lambda (k-1)H/Z^h=0.
The extra high W conormal term in that transition is essential for the cancellation. This is a contraction of the specified chain diagram and its actual polynomial homotopies, not permission to change independent marked paths.

### Exact image of all derived returns

For any R_g-linear derived map Q_g->A, the composite with i_g in the derived category is multiplication by a unique class in R_g/(t). Conversely the following is its exact attainable ideal:

    { r i_g : r in Hom_Der(R_g)(Q_g,A) }
        = (mu,lambda) R_g / (t) .                    (221.4)

This includes all derived returns, not just ones strict on the original high two-term basis.

Proof. Since both complexes are finite free resolutions of discrete modules, Hom in degree zero is ordinary Hom of the cokernels. In the cokernel of Q_g eliminate dz by the genuine inverse-root relation dz+M w_inv=0. A map to R_g/(t) assigns w_hi->a0, w_inv->b0, dy->c0 modulo t. The full remaining relations, including high W, are

    L c0=0,
    g M Z^(g-1)b0+Z^g c0=0,
    M a0-M alpha b0-H c0=0                       mod t.

Since t/L=M g H^(M-1) is integral and L is regular, the first gives c0=(t/L)y modulo t. In the second one can factor the regular g M Z^(g-1); t/(g M Z^(g-1))=L H^(M-1)/Z^(g-1) is integral on the monic order (H contains Z^(g-1)). Hence

    b0=-Z H^(M-1)y + (L H^(M-1)/Z^(g-1))z           mod t.

In the last relation cancel M, retaining its quotient t/M=lambda. Using alpha Z=(g-1)H, the possible a0 are exactly

    a0=mu y + (J mu/Z^g)z + lambda w                  mod t.

Here J/Z^g is integral by gv<=M and L>=5. Thus the ideal is contained in (mu,lambda)/(t). Every value mu y+lambda w occurs by choosing z=0 with the displayed b0,c0. This proves equality. The composite is a0 since (221.3) sends the surviving high form to w_hi. The division steps use regular factors and their actual integral quotient of t; they are not divisions by nonunits on killed modules. Each such Hom map is realized in the derived category by the actual free resolutions.

### Exact root-DVR and rational-prime scalar costs

Use (221.1) and the monic Z-basis of C_g (and the common monic W bases). The ideal of attainable integral representatives is

    I_g=(5^D_hi, 5^(D_hi+n-2v) Z) R_g,

with unit factors harmless. Its scalar contraction to O is

    I_g intersect O = (r^A_g), 
    A_g=M D_hi+min(0,M(n-2v)+vg).                    (221.5)

Indeed only the input Z^(g-1) to multiplication by Z contributes to the constant Z-residue, with coefficient r^(vg)Y; Y is a unit. The other basis monomials cannot change that constant coefficient. This remains true with both monic W roots (coefficientwise) and the specified free B bases. On the saturated common D with V^M=a and both W equations, Z=r^v V; the identical Hom computation gives the root-DVR scalar contraction of exponent

    A_sat=M D_hi+min(0,M(n-2v)+v).

The exact difference A_g-A_sat is v(g-1) if n<2v, and zero otherwise, since gv<=M. This is an ordinary root-DVR ideal-valued cost; r powers need not themselves be invariant scalars in the native frame. No uncharged globalization of the fractional ideal is inferred. The rational-prime 5-power optimum is the same on the monic and saturated charts:

    E=D_hi+min(0,n-2v+1).                             (221.6)

Indeed both relevant positive fractional offsets vg/M and v/M have ceiling one. The least exponent annihilating the high complex (221.2) is

    A=D_hi+2n-2v+1,                                  (221.7)

by the same contraction of the principal ideal (t) to O. In particular A-E>=n>0, so the optimal scalar composite is genuinely nonzero integrally on the high coker. It is not a vacuous scalar annihilator. The strict result of AP218 was D_hi. For the actual v=1,2 and n>=3 it remains optimal up to homotopy; for v=5 it improves only when 3<=n<=8, by 9-n powers of five. Example M=125, v=5, g=25 or5: D_hi=1245, E=1239, A=1242. Even this improvement is far above the actual coefficient exponents N_1,N_2<=n.

The optimal rational-prime return is coherent on the actual strict precision diagram. If E=D_hi, compose AP218's coherent strict return with the high contraction. If E<D_hi, set m'=5^E and omega=m'/lambda, an actual integral element of R_g. In fact (221.1) gives omega=(unit)*5/Z, and 5/Z=r^(M-vg)Y^-1 Z^(g-1). The actual map Q_g->A sends

    w_hi -> m' w0,  dz,dy,w_inv ->0;
    e_hi -> -omega F_*, f,q,e_inv ->0.

It is a strict chain map by M m'=t omega, and its composite on (221.3) is m' id on both terms. It commutes strictly with the actual precision maps: omega is common, all other relevant coefficients are common, and the extra f_h term in e_hi is killed. Thus (221.6) is the exact least coherent scalar up to the specified natural high contraction (indeed already exact objectwise). It is invariant for the actual native root-frame actions. This map is not an ordinary monic trace, an original source-ideal map, or either of the two independently marked higher homotopies.

## AP222. A sharp natural annihilator of the inverse cotangent and coherent nullity of ALL its higher relative exterior comparisons

There is a different much smaller invariant of the actual inverse complex Q_g itself. In the displayed two-term presentation its least scalar 5-power nullhomotopy is exactly 5^(2n)=M^2. The actual integral homotopy from degree 0 to degree -1 is

    K_g=M^2 d_g^-1 =
      [[M L/Z^(g-1),0,-L(g-1)H/Z^g,-L/Z^(g-1)],
       [M Z,M^2/L,H,-Z],
       [0,0,M,0],
       [0,0,0,M]].                                    (222.1)

Both identities d_g K_g=K_g d_g=M^2 id follow by substitution into the genuine two-root differential. The entries are integral even on R_g: L/Z^(g-1)=(L/Z^g)Z is integral since gv<=M<=M v_5(L), and L H/Z^g is integral by the same divisibility. This is an actual nullhomotopy, not merely a bound on the determinant or torsion length. It is sharp: the inverse-root form column of d_g^-1 has q coefficient -Z/M^2. A scalar 5^(2n-1) would require -Z/5 to be integral, false in the actual monic basis. Since d_g is regular and invertible after inverting 5, any homotopy of the scalar must be this rational inverse times that scalar; the argument also proves exactness in the derived category. The sharpness persists on the saturated common chart since 0<v<M. K_g is natural on the precision arrows: after inverting 5 the chain identity for J gives J^-1 K_G=K_h J^0 (here J^-1 denotes the DEGREE -1 component of the precision map, not an inverse). Both sides are integral, hence agree on the actual common p-flat target. This checks the actual extra high W term as well, not a split-point replacement. The homotopy remains defined after all derived coefficient reductions.

### Natural Euler homotopy on the genuine exterior complexes

For exterior weight b>=1 use the actual free divided-power/exterior model of a two-term cotangent complex (shifted to degrees 0,1 for this computation). Its weight-b terms are the appropriate homogeneous parts of Gamma(P) tensor Lambda(Q), P the relation module, Q the form module. The differential is the degree-one derivation given by d_g on P and zero on Q, with d Gamma_i(x)=Gamma_(i-1)(x) d_g x. This is the standard two-term locally free model of the derived exterior powers, as already used in AP219; the sign convention is the same after the fixed shift. No factorial is inverted at bad weights.

Extend K_g on Q to a degree-minus-one graded antiderivation S_g, zero on all divided powers of P, acting on exterior generators by K_g. It respects the exterior relations since relation generators have shifted degree zero. Then

    d S_g+S_g d = b M^2 id                           (222.2)

on homogeneous weight b. On a form generator this is d_g K_g; on Gamma_i(x) it is Gamma_(i-1)(x) K_g d_g x = i M^2 Gamma_i(x). The Leibniz rule on the product proves (222.2), with all Koszul signs. Thus S_g divided by the unit b/5^v_5(b) is a natural homotopy killing 5^(2n+v_5(b)) on the actual exterior complex. It is natural because K_g was natural, and all operations use genuine graded bases and their actual transitions. This is a sufficient annihilator, not asserted optimal for each higher exterior of Q_g.

### Nullity of the actual forward derived exterior map

Set

    q_0=D_hi+min(0,n-2v).

By (221.1) and (221.3), the entire conormal column s_g of the contracted high forward map is divisible by 5^q_0 in the monic presentation, uniformly on the strict precision diagram. The degree-zero column is the primitive form w_hi. The genuine b-th derived exterior of the cyclic high complex (221.2) has just two terms, Gamma_b(F_*) and Gamma_(b-1)(F_*) w0, with differential -t (up to the fixed exterior shift sign). Its actual comparison into the exterior of Q_g is

    Gamma_b(F_*) -> Gamma_b(s_g),
    Gamma_(b-1)(F_*) w0 -> Gamma_(b-1)(s_g) w_hi.     (222.3)

The comparison is strictly natural after contraction, including the canonical polynomial comparison paths checked in AP221. By the divided-power scaling identity (222.3) is 5^((b-1)q_0) times an actual integral chain map for every b>=2. Dividing by that common factor termwise gives a chain map because the target free terms are p-flat; the divided map is natural on the same diagram by equality after inverting 5, then p-flatness. This is division of explicitly divisible module coefficients, not division of a cohomology class.

For the actual n>=3 and v in {1,2,5}, q_0>=2n+1. Consequently for b>=2,

    (b-1)q_0 >= 2n+v_5(b).

Compose the divided chain map with the normalized homotopy of (222.2), multiplied by the remaining nonnegative scalar power. This gives an explicit integral natural nullhomotopy of (222.3). The original high contraction is a natural equivalence (its discarded pivot is contractible); the given forward polynomial homotopy is zero on the inclusion of that contracted complex. Thus the result holds on the actual precision comparison diagram with those specified homotopies, not merely on its homology groups or independently at split points.

**Theorem.** For every b>=2 the forward map of relative derived exterior powers of the high two-root cotangent to the inverse two-root cotangent is nullhomotopic on the actual monic common chart, compatibly with the actual strict precision arrows, and remains so after derived coefficient reduction or derived base change. This is a theorem for the realized relative cotangent comparison, with its original high and separate inverse root relations. It is not a theorem about the original higher syntomic gauge, its independent Frobenius/source maps, absolute/log cotangent operations or all possible derived realizations.

In particular the least 5-power for a homotopy scalar return of this exterior comparison is exactly 5^A, with A from (221.7): the map is zero in the derived category, and the high exterior cyclic complex has the same differential t and scalar annihilator as (221.2), in its shifted degrees. The zero return realizes this least exponent, but the scalar composite is identically zero in the derived category. There is NO nonzero homotopy scalar return of this higher exterior comparison at any integral weight b>=2. This distinguishes the strict exponent b D_hi of AP219 from the derived situation. It does not erase the actual matched termwise quotient charges or higher conductor Tor of that construction; a nullhomotopic map need not have zero termwise quotient or zero cone. Our explicit coherent homotopy splits the cone as a derived module diagram into the target and the shifted source, not a cancellation or a splitting of the original marked syntomic complexes.

## AP223. Finite-only primitive form extraction and the genuine tensor control

The preceding exterior nullity should not be mistaken for an obstruction to every genuine higher native tensor power. Fix c=5^N dividing M (including both actual output coefficients), and use actual derived coefficient reduction of the perfect complexes over R_g. The contracted high complex A/c has zero differential because t is divisible by c, with its two separate free terms F_* and w0. In (221.3) the entire conormal column s_g is zero modulo c, since q_0>=n, whereas w0 still maps to w_hi. The coefficient of w_hi in the inverse differential is M in the genuine high W relation and zero elsewhere, hence is zero modulo c. Therefore the map

    Q_g tensor^L Z/c -> (R_g/c) w0[0],
    w_hi -> w0, other form and relation generators ->0

is an actual strict chain map, split by w0->w_hi. It is natural on the precision diagram and respects the native grades; the original extra high W conormal term is in degree -1 and does not change it. Composing with A/c->Q_g/c gives exactly the projector onto the high surviving degree-zero line, not the identity on the contracted high complex. In the other direction the original high conormal summand in degree -1 is killed. Hence no nonzero scalar homotopy return on the entire finite high complex is possible: a composite is zero on that free degree-minus-one cohomology, while any nonzero rational-prime scalar modulo c acts nontrivially there. This is stronger than an argument with a termwise matrix only. The finite form extraction is a genuine map of this finite coefficient diagram.

No integral return of the full Q_g->A can reduce to this primitive projector after composition with i_g: in degree zero its composite coefficient lies in I_g by AP221, all of which is divisible by 5^q_0. For an integral chain representative with cyclic high source/target, equality of the two composite scalar entries follows by the regular differential t, so the entire composite reduces to zero at c|M. This statement concerns the composite, not an assertion that every integral return map vanishes after reduction. The finite-only form extraction is therefore not a disguised low-cost integral scalar return.

For every b>=1 the genuine derived tensor power of A/c->Q_g/c over the actual R_g/c factors through the single tensor of the degree-zero line, with primitive splitting by the tensor power of this actual projection. Indeed A/c is the split sum of its degree-minus-one and degree-zero lines; the comparison kills the first and is a split inclusion on the second. Exactness of derived tensor and the displayed actual free models give the assertion, including all graded tensor signs and genuine permutation action. The surviving pure form tensor w_hi^{tensor b} is nonzero and split, of scalar additive order c, as witnessed by the actual tensor projection. The kernel summands of the high source containing at least one degree-minus-one factor are genuinely present; they are not deleted from the native derived tensor. This control is valid at every finite c|M, including the true L1. It is consistent with AP222: the exterior of a rank-one degree-zero line is zero in weight b>=2, whereas its tensor powers are not. Thus there is no inference of a general tensor nullity or a general ATG comparison from the relative exterior theorem.

This is a restricted actual native diagram of costed maps with torsion and precision paths, rather than a new gauge construction. In particular the finite form line comes from the original high W relation, not the independent inverse W path. It must not be identified with the weighted primary arithmetic trace (AP177/197/199, IR40's nonzero mod-five evaluation), nor with the canonical precision-relative vertical class of T17/CP093-P. Those are actual scalar supported syntomic operations, whereas the above is a relative Hodge comparison. No original independently marked Frobenius/source maps or independent global metric have been supplied.

## Consequences for the actual marked problem and boundaries

AP220's earlier obstruction to delayed ordinary residue return still requires its specified derived base-change/trace compatibility. Here we sharpen a different question: even allowing all homotopy returns rather than strict retractions, the actual high-to-inverse RELATIVE Hodge cotangent comparison cannot carry a primitive nonzero exterior-sector signal, and its weight-one coherent scalar cost remains too large. A proposed original marked realization via this particular exterior comparison must therefore account for additional absolute, log, or higher mapping-spectrum information. This does not show that the full original marked realization necessarily factors through this comparison. E36's genuine torsion candidates and absolute saturation question remain open at their stated scope. T05's native restriction category can use the actual maps and nullhomotopies on this diagram, but the finite tensor control and exterior nullity prohibit substituting an unmarked modular quotient for the original costed derived comparison.

No new independent finite-real inequality or nonzero actual higher supported return to B is obtained. Retain the distinct primary integrated inverse-factor trace, actual high and inverse W roots, determinant norm path, full conductor Tor and AP199/AP207 costs. The original logistic AP196 scarcity was not improved; it remains separate from A's residual. Next: construct an actual finite higher marked operation with genuinely new (not this exterior functor) arithmetic comparison data, or prove that the required original realization forces the AP220 compatibility obstruction. Do not retry integral/higher-coefficient reduction of the prescribed canonical path, the excluded ordinary second projection, or the forward-window route.

Verification: node research/additive-period-geometry/check_c49.js. The corresponding exact function was executed in the ECMAScript V8 isolate and its source committed for standalone Node replay (not claimed Node execution). Checks rational Laurent matrices in H,Z and integrality by actual monic exponent reduction; root-DVR contraction by enumeration of monic basis factors; explicit smaller coherent return and precision naturality; independent divided-power/exterior derivation calculation of the Euler identity on every monomial at weights 1..5 for the actual first strict pair. See CP-C49 for counts and ranges. This is algebraic verification of the matrix and homotopy identities, not computation of syntomic spectra or an independent review of inherited proofs. Standard relative cotangent/transitivity and derived exterior models as in AP218–219/T17; no new general syntomic trace or external tensor theorem used.
