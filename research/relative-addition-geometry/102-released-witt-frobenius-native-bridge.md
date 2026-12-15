# RA236–240 — Released Witt-coordinate calculus, integral depth transport and native Frobenius/precision bridge

E-049, first post-release RAG checkpoint. Start main CP097 c3d9cb0018d18d7d152a397ba505eadb15a26a94; E38 20c6382730916f85a5c6bd999737b6d1acd3440a; issue #11 scope comment 7717968303. CP096's maintainer-approved pivot is operative: understand and refine the released rank/filtration/degree theory and its actual arithmetic operations. The old marked elliptic programme, including E38's saturation theorem, remains a separate collection of results, not a foundational prerequisite for the released proofs.

Source provenance: [official source index](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), [pinned unofficial mirror e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic). CP096 compared the manifest with the release; no independent unpacked-archive identity, new kernel replay or certification of the full dependency graph here. Source identifiers below describe actual fetched Lean declarations. No released source is copied into our repository. The mathematical arguments RA237–240 are direct proofs on explicitly typed finite/integral/derived domains; they are not claims of priority for classical Witt polynomial identities or a verification of all 41 released targets.

Refreshed C51 60e3871f4672cdc74dfb9677a310105dda2a0f1b (AP227–229, source reconstruction and finite highest-digit/interpolation rank); T08 13f0107c7867357e07616d4e23a65e3d368a3204 (T36–40, actual noncommuting entropy/defect model); H17 5a6782f1bb6a7ad990a58e5fae8afdfd4ecbb262 (actual earlier scoped equivariance/degree). These advances are complementary, not assumed as a proof of the local theorem here. CP097-L and C51's exact local annihilator-rank calculation identify an important next target: one coherent model of the released bounded null recursion and arithmetic rule, not just individual ideals or matrix ranks.

## RA236. Actual source operations: three distinct coefficients

### 1. Polynomial coordinates, not the Witt ring itself

For project-11 the identifiers refer to [the pinned source directory](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P). The decisive defining module is M36453, with supporting M28137 and M58801. For a finite label set I and positive integer depths d_l, its polynomial algebra v129527 is, in ordinary mathematical notation,

    P_d(K) = K[x_(l,j) : l in I, 0 <= j < d_l].

The index type is v973332. The normalized weight of x_(l,j) is p^(j+1-d_l) (w269440); site weights multiply this before summing monomial exponents (v957260). The five monomial support spaces with cutoff <=, <, >=, >, = are w271546, w240864, w360719, w518310, w548977. The unweighted <T slice w722469 and its dual w461399 are finite-dimensional. For ordinary field coefficients this is an ordinary polynomial algebra; do not identify it with W(K).

w300491 is a tuple of full p-typical Witt vectors over a coefficient ring. w317477 is the universal tuple over P_d, with the displayed coordinate indeterminates and zero entries at j>=d_l. Its first d_l coordinates represent the universal truncated Witt point. The map ev substitutes Witt coordinates. In w073250, the polynomial algebra is mapped into a second polynomial algebra over itself using **Witt addition** of the two universal points. Its coefficient in the second variables is D, a Hasse-type derivative, not the coefficient of ordinary coordinatewise addition. Translation v159054 uses actual Witt addition with a given point; w084218 is the inverse image of the strict high-weight support space under this translation. M28137's w162881 relates this to the simultaneous evaluated D conditions at all increment weights <= the specified threshold.

M58801 defines w401531 by applying, separately at each label, iterated Witt Frobenius to the deeper universal point and evaluating the shallower coordinate polynomials on it. If D_l>=d_l and the coefficient field has characteristic p, w979181 computes the formula

    x_(l,j) -> X_(l,j)^(p^(D_l-d_l)), j<d_l.

This preserves the normalized site degree. The ordinary polynomial lift w199037 sends the l-th ordinary variable to the first coordinate raised to p^(d_l-1); w856641 proves compatibility of this lift with depth transport. This is not a Teichmuller section. M28689 defines the derivative ideal w652669, and M58801 w930522 proves the indicated one-sided transport of that ideal. RA237 below strengthens the comparison in this precise algebraic domain, including mixed-characteristic integral coordinate polynomials.

M65465's w154664, w542921, w562632 and w439643 give the special label enlargement map and its compatibility with Witt coordinates and ordinary polynomial lifts. M81211 proves the underlying renaming/weight facts. These maps do not shift arithmetic places or identify different coefficient fields. They rename the actual polynomial labels.

### 2. Integer Witt evaluation and actual bounded vanishing

M36453 w664217 casts an integer to the full Witt ring over K. In particular it is **not** the Teichmuller lift of its reduction. For a field of characteristic p, W_n(F_p) is canonically Z/p^n: it has p^n elements and multiplication by p is Verschiebung composed with Frobenius, which is the identity on the F_p coordinates. Thus p^j has its first nonzero digit at position j<n, proving that the unital map from Z/p^n is injective and hence bijective. Functoriality embeds this ring into W_n(K). The integer 1+p and the integer 1 have the same first coordinate but different second coordinates when n>=2. M71008 w128737 takes the integer representative of a ZMod(p^n) element and casts that integer, which has a well-defined truncation by the preceding argument. Its seven-variable depth assignment has six sites of depth n and the last of depth one. M71008 w124998 sends the indicated polynomial cuts and translated vanishing spaces to dual annihilators; w850890 computes the directed dimension defect dim(A+B)-dim B. This is more data than ordinary evaluation in the residue field.

M41697 uses the actual factorization of the three integer linear quantities x,y,x+y, with auxiliary factor labels and relations evaluated by Witt substitution. M56484 w783971 is the **bounded linear image** of the relation-label polynomials having normalized weights between 1 and k, and its null recursion uses joins/intersections and products with the degree <=k slice. It is not simply an unbounded generated ideal. M35199 w071004 states vanishing on the actual integer Witt evaluation of that null space. C51/AP227–229 independently reconstructs the additive factorization, numerical hypotheses, recursion, local highest-digit/interpolation rank and directed annihilator-defect comparison. Our result below is on the depth, derivative, precision and Frobenius interfaces, not an independent reproving of C51's global common-prime rule. In particular exact extension of ideals is not sufficient to extend the entire bounded null recursion. The exact defining file of the special coefficient alias w080701.w702044 used in this part was not located in the import walk in this session. We use the inspected generic characteristic-p polynomial/field operations and integer lifts, not an asserted identification of that alias with the residue type of project-zeros.

### 3. Residue field and real digit profiles in project-zeros

See [the pinned project-zeros source directory](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P).

M22030 defines the actual residue pair as a ring map from the integer ring to w637941 P; M32461 defines this type as an algebraic closure of ZMod P. The residue kernel contains p. M22030 also defines the regular multiplication matrices, block evaluations, integer representative lift via a basis, and the ideal-norm weight normalized by number-field degree. In w347031 the Frobenius rank comparison raises the entries of a matrix over the algebraic closure to p-th powers and applies it to the **base-reduced subobject**. It is not a statement about twisting an arbitrary residue matrix but leaving an arbitrary residue subspace fixed.

M65951 v760493.w789077 constructs the residue extension; M83735 w322504.BaseChange.w266793 proves the Frobenius comparison. Its proof passes to the finite intermediate field generated by the entries, uses the base-field regular representation on copies of the input object, and the rank normalization in the reg field of M88240.BaseChange. M17221 contains the regular representation w506487 and its comparison w243546. M20829 assembles the field/Frobenius interface. The full source subobject system is not replaced here by ordinary subspaces; RA238 gives a finite integral lift of this particular ordinary regular-matrix mechanism.

There is also a distinct real-profile construction. M19709 v873289 uses functions from the sample space to ZMod p and a shared measure; its w550038 proves support in [1,p) and total mass log p. M21443 w911996 has precision j indexed by functions with values in ZMod(p^j). It includes unit invariance, the precision-shear law sh, Gram factor min(j,j') times the integral of the product of the profiles, and mass j times the integral of the profile. M94873 w681938 gives the precise shear comparison: on a jointly uniform pair E,E', compare the sum of the two assigned objects before and after E -> E+κE', with E' unchanged; in sh, κ=p^i and j<=j'+i. M80197 w204390/w879770/w628150 verify that the up operation is compatible with ordinary reductions and with comparing functions equal modulo p^j. M37308 constructs a limit of approximating families, using the coherent data M75256. Theorem w187355 in M21443 requires **p>=7**. The finite elementary entropy/precision model below includes all primes, but is not a proof of that released theorem at p=5, nor an identification of the entire real-profile cone or of the measure defining w099946.

These distinctions matter: an ordinary polynomial coordinate lift, a p-adic Witt integer lift, a field-Frobenius rank identity, and a real-profile precision shear are four typed constructions. None is automatically a Frobenius lift of our ramified monic orders. We next make the precise available comparisons.

## RA237. Integral depth transport: filtered basis, exact derivative ideals, and finite-real charge

Let A be Z_(p), Z_p, or any algebra over Z_(p), including finite p-power quotients and our p-adic first-factor algebra. Fix depths d_l and D_l>=d_l, t_l=D_l-d_l, H_l=p^t_l. Write P_d(A),P_D(A) for the universal ordinary coordinate polynomial algebras. Keep the source normalized site degree p^(j+1-d_l) and target degree p^(j+1-D_l) at index (l,j). This rational multidegree is more informative than a single total cutoff. All statements on finite spaces are interpreted per multihomogeneous degree, or after a finite cutoff with all site weights strictly positive.

**Theorem.** The actual Witt-Frobenius depth map Phi:P_d(A)->P_D(A) is a multigraded split injection and makes P_D(A) free over P_d(A), with a specified ordinary monomial basis. It preserves all weighted cuts, induces exact inverse images of translated high-weight support spaces, and extends the derivative ideals by equality, not merely inclusion.

Proof. For one label, the universal ghost coordinates are

    w_j(X)=sum_(i=0)^j p^i X_i^(p^(j-i)).

The Witt Frobenius coordinate polynomials F_j satisfy w_j(F)=w_(j+1)(X). They are integral and F_j congruent X_j^p modulo p. To see the congruence and integrality directly, use F_0=X_0^p+pX_1. Inductively, if F_i≡X_i^p mod p for i<j, then F_i^(p^(j-i))≡X_i^(p^(j-i+1)) mod p^(j-i+1) by the binomial identity and induction on the exponent. The ghost recursion for p^j F_j is consequently congruent to p^j X_j^p modulo p^(j+1). This proves both properties in the integral polynomial ring. The same recursion proves raw weighted homogeneity of degree p^(j+1) when X_i has weight p^i. Iteration t gives degree p^(j+t) and reduction X_j^(p^t). No perfectness of the characteristic-p coefficient field is required: coefficient scalars are fixed by the coordinate-polynomial substitution. Witt addition and multiplication are the standard integral Witt coordinate laws; their compatibility with F and truncation also follows by comparing ghosts over the torsion-free universal polynomial ring and then specializing the resulting integral polynomial identities. Thus the finite coordinate maps here are the actual finite truncations of the released universal Witt operations, not substituted coordinatewise addition in mixed characteristic.

Define Phi by x_(l,j) -> (F^{t_l}X_l)_j. At the specified depths, these polynomials only use the displayed target variables, and normalized site degrees agree. In characteristic p this is exactly the M58801 formula. The maps of labels in M65465 commute with this construction whenever the depths of the identified labels agree.

Consider the following specified complement of ordinary monomials b: exponents in X_(l,j) for j<d_l are less than H_l; the exponents in the new digits d_l<=j<D_l are unrestricted. Denote the set by B. The map

    direct_sum_(b in B) P_d(A)[-deg b] -> P_D(A),
       (f_b) -> sum_b b Phi(f_b)                         (237.1)

is a multigraded isomorphism. Indeed in each multihomogeneous degree this is a finite integer matrix in the standard monomial bases. Reduction mod p is a permutation matrix, by unique Euclidean division of the shared exponents by H_l and free choice of the other exponents. The dimensions on both sides agree for the same reason. Therefore the integer determinant is a p-unit and the matrix is invertible over Z_(p), and over any A as above by base change. Take the direct sum of these isomorphisms; no completion or division by p is used. In particular 1 belongs to B, so the extension is faithfully flat, with an explicit split inclusion as a P_d(A)-module.

Consequences include exact contractions/preimages of extended ideals, and preservation of finite sums, intersections and kernels of modules by extension. These are simultaneous statements for a whole finite ideal/module diagram, not separate dimension comparisons. For a cutoff gamma using positive site weights omega, let wt(b) denote its degree measured by omega. Then

    rank_A P_D(A)_(<=gamma)
      = sum_(b in B, wt(b)<=gamma)
                       rank_A P_d(A)_(<=gamma-wt(b)).     (237.2)

The same holds for strict cuts and combinations of degree cuts with the complement shifts. If some site weight is zero, use the direct sum of finite multidegrees rather than claim a finite rank for the whole space. Over W_N(k) or Z/p^N the finite free weight blocks have exact lengths given by rank times N (over their unramified DVR), and the isomorphism is integral in every such precision. This is a genuine normalized degree comparison: it does not assert that the raw dimensions of the two cutoff spaces are equal without the displayed multiplicities. Renaming and disjoint independent sets of labels commute with the ring maps, and the complements for disjoint sets multiply. The chosen complement is not asserted invariant under arbitrary changes of coordinates.

For the derivative statement let Delta_d f be the actual Witt-additive comultiplication of the universal coordinate algebra, and write

    Delta_d f = sum_alpha D^d_alpha f tensor x^alpha.

The identity of polynomial maps from Witt additivity of F is

    Delta_D Phi = (Phi tensor Phi) Delta_d.

Therefore, for target increment variables Y,

    D^D_beta(Phi f)
       = sum_alpha [Y^beta] Phi(Y^alpha) Phi(D^d_alpha f).

Only source alpha of the same normalized site multidegree as beta can contribute. Conversely in each increment multidegree the coefficient comparison (237.1) admits the projection onto its b=1 column space and the corresponding source monomial coordinates. It recovers every Phi(D^d_alpha f) as an A-linear combination of D^D_beta(Phi f) of the matching multidegree. This uses the inverse of an actual p-unit matrix, not an inverse Frobenius on the coefficient ring.

For any nonnegative site weights omega, and any cutoff gamma, define J^d_gamma(f) to be the ideal generated by all D^d_alpha f with wt_omega(alpha)<=gamma; likewise at the deeper depth. The two coefficient comparisons give the exact equality

    J^D_gamma(Phi f) = P_D(A) Phi(J^d_gamma(f)).        (237.3)

The argument works even for an infinite index set of admissible derivatives: each individual polynomial is a finite sum and only the finitely many monomials in its increment expansion are nonzero. It also works simultaneously for multiple f's. By faithful flatness the contraction is exactly the original ideal. This provides a concrete strengthened local transport of the type appearing in M58801 w930522. It does NOT turn the bounded relation span of M56484 into an ideal or remove the cutoff on products in its null recursion.

There is also a pointwise version. Given any deeper Witt point y' over A (or after coefficient extension), let y be its actual truncated coordinatewise Frobenius image at the chosen depth shifts. Write tau for the polynomial translation by this point using Witt addition. The natural equality is tau_(y') Phi=Phi tau_y. Because Phi is a homogeneous injection preserving site degrees, a polynomial on the shallower side is in the inverse image of the target translated high-weight support space exactly when it lies in the corresponding source translated high-weight support space. This is an exact preimage statement, not an assertion that all deeper translated vanishing conditions come from the smaller space. It applies also with weights supported on a subset of labels as in M36453. We retain all Witt digits here.

**A genuine finite-real cost of the specified complement.** Local invertibility at p is not global integral invertibility or a real isometry. For a single label with source depth 2, target depth 3 and t=1, put

    y0 = x0^p+p x1,
    y1 = (x0^(p^2)+p x1^p+p^2 x2-y0^p)/p.

At normalized weight 1 the target monomials are x0^(p^2-pj)x1^j (0<=j<=p) and x2. The indicated complement comparison has columns y0^(p-j)x1^j (0<=j<p), y1, x2. Replace x0^p by y0-px1 in this finite homogeneous block; this triangular monomial-basis change is unimodular over Z. In the new coordinates, eliminate the y0 terms and p x2 from y1 by column operations. Its coefficient on the missing x1^p is

    C_p = 1+(-1)^p p^(p-1).

All remaining columns are coordinate columns. Thus the Smith list is 1 repeated p+1 times and |C_p|. All lower normalized weights have unimodular complement blocks: there is no y1 or x2, and the possible exponent of x1 is <p so the change from x0^p to y0 is triangular with unit pivots in each degree. For the entire <=1 slice the only nontrivial Smith factor is therefore |C_p|. The least positive integer clearing the rational inverse of THIS comparison matrix is |C_p|, prime to p. For p=2,3,5,7 it is respectively 3,8,624,117648. A different integral choice of complements might use Bezout to improve this; the exact index is not a universal lower bound for all splittings. In the displayed Euclidean coefficient bases the forward operator norm is at least p^p, from the coefficient of x1^p in y0^p. In general the product of the coefficient l1 norms of the finitely many Witt polynomials bounds the corresponding monomial columns, and ordinary adjugate/determinant bounds charge the inverse in each finite degree. These are honest costs of this concrete integral comparison, NOT its optimal real norm and NOT the project's true adelic Hodge metric. The theorem is local at p and does not provide free global adelic extension.

## RA238. Actual integral unramified rank transport and the ramified obstruction

Let k/F_p be a finite field extension of degree f, O=W(k), O_N=W_N(k), R_N=Z/p^N. The finite unramified coefficient O_N is free of rank f over R_N. Witt Frobenius sigma is an automorphism of O_N fixing R_N. For a finite R_N-submodule U of R_N^a use its actual base extension U_O in O_N^a. For any matrix A over O_N,

    sigma(A) U_O = sigma(A U_O).                       (238.1)

Here sigma acts semilinearly on the whole ambient module, but preserves U_O because its generators are prime-base vectors. Thus images, inverse images, sums and intersections in any finite diagram in which the matrices are all twisted together have the same finite lengths; the p-power filtration is preserved. Base extension is exact and faithfully flat, with dimensions or lengths over R_N multiplied by f. Dividing by f gives precisely the ordinary finite normalized length; at N=1 this is the finite ordinary rank analogue of M83735. More explicitly if rho is the regular multiplication representation in any integral unramified basis and S is the matrix of sigma, then

    rho(sigma(a)) = S rho(a) S^(-1)

for every a in O_N, since both sides act by sigma(a) after conjugation. Applying block copies to the matrix A gives actual R_N-linear conjugacies and equality of the finite Smith lengths. This is the integral finite version of the regular-representation normalization in M22030/M17221/M83735. It gives more than mod-p rank equality on this domain, but no comparison of the whole abstract rank system or its real degree.

If the starting subspace is an arbitrary k-subspace instead of a prime-base one, the fixed-input statement is false. For alpha in k not fixed by p-Frobenius, take U=k(1,alpha) and the row (alpha,-1). Its image on U is zero, whereas the entrywise twisted row (alpha^p,-1) has nonzero image. One must twist U as well, or restrict to the actual base-defined inputs. This is a necessary typing condition for using the released law. It is not a counterexample to that law.

For a number field at a prime at which its integer ring is unramified, the completed integer ring is a finite product of these unramified DVRs. Their residue embeddings into an algebraic closure give maps into the unramified Witt lift by functoriality of Witt vectors (the unique unramified lifts of the embeddings). The product of the embedded values is the local norm, by the regular representation of the unramified étale algebra, and agrees with the rational integer norm on integral elements. This explains the typed unramified instance of the lifted norm product in the number-field variant M56484 w763284; we do not prove existence of its common auxiliary prime or every global height hypothesis. It also explains why using the full integer lift rather than merely the first Witt digit is necessary at precision N.

**Obstruction on the actual ramified monic chart.** Let O' be the root DVR of the preceding project, r^M=p, M=p^n>=p, and D a nonzero finite free O'-algebra of the actual monic type (in particular p-flat, with r a nonunit and the period roots integral). Write D_N=D/p^N and D_1=D/p. For N>=2 there is no unital ring map W_N(D_1)->D_N compatible with the first Witt coordinate on reduction modulo p. Indeed the Teichmuller element [bar r] in W_N(D_1) has Mth power zero by multiplicativity. Its required image is r+pb; the latter equals r times a unit since p/r is in (r) and the finite p-adic coefficient is local over its root DVR in the sense that this ideal is in the Jacobson radical. Its Mth power is p times a unit, nonzero mod p^N by freeness over O'. Contradiction. More generally, for 0<d<M the element [bar r^d] is killed by the power m_d=ceil(M/d). Any lift of bar r^d has r-depth exactly d, and its m_d-th power has depth d m_d in [M,2M), so cannot vanish mod p^2. The argument includes the endpoint d dividing M.

Similarly there is no ring endomorphism D_N->D_N lifting absolute Frobenius of D_1, N>=2: the image of r would be r^p+pb, divisible by r^min(p,M), hence its Mth power divisible by p^2. But a unital endomorphism fixes p, contradicting r^M=p. This is not an obstruction to a residue-field Frobenius automorphism on an unramified coefficient factor, possibly extended fixing r when the other equations permit it; that automorphism is not the absolute Frobenius on the nilpotent ramified residue algebra. Nor does it forbid Witt-vector-valued evaluations in W_N(D_N) or prismatic constructions with a different lift ring. It forbids the specified naive identification of the released lift ring with the original ramified coefficient. The obstructions already at p^2 are stronger than comparison of reduced field ranks.

## RA239. Genuine monic phase-power specialization and exact derived precision loss

We give a restricted actual comparison with the earlier native chart, rather than identify the whole released Witt-coordinate apparatus with an old mark. Use the actual p=5 inverse row of E38, with its finite free p-flat first D, r^M=p, c=r^v V and V a unit. The following algebraic calculation works for any prime on monic charts with these hypotheses, but only the previously constructed p=5 rows are claimed here as the specified historical arithmetic rows. Let g=p^e, H=p^t divide g, g'=g/H>=p, and gv<=M. Denote

    P(g,c)=D[X]/(X^g-c^g),
    O(g)=D[T]/(T^g-1),
    R(g,c)=D tensor^L_(P(g,c)) O(g),

where X maps to c and to cT, respectively. All needed p-completions are understood. By the actual chart identifications in RA229/233 this is the monic overlap, not its ordinary reduction.

The actual phase-power map of RA233 is
    R(g',c^H) -> R(g,c)
with X'->X^H, T'->T^H and first D unchanged. Both maps from the source monic relation ring into the two factors respect the equations. This is a map of derived pushouts and of the full simplicial bar models. E38 proves the sharp contact cost: one cannot replace the source c^H by a unit times r^d with d<Hv while preserving the indicated normalized phase-conormal map. In particular compression of the root order by H is not a free precision operation.

There is now a literal specialization of the Witt depth diagram to this actual monic diagram. In each ordinary monic bar term take the universal evaluation into that term's coordinate algebra at the Witt points [X_i], [T] and [c], with [a] denoting the Teichmuller point (positive coordinates zero). These are Witt points over the actual ring, not an assumed inverse map W_N(D/p)->D/p^N. Multiplicativity and the genuine identity F^t([a])=[a^H] show that evaluating Phi at these target points gives exactly the source evaluation transported by the phase-power map. At the two faces X->c,cT the equality holds by multiplicativity, at the norm-group relation it holds by the literal monic equation, and it is natural under every bar face and degeneracy. Equivalently the two composites on every universal polynomial coordinate agree. Include [c^H] as the source first-factor constant when comparing these evaluations; the base D remains fixed as a ring. Reduction to characteristic p gives the actual first-coordinate power map in M58801. Thus there is a typed realization of the released depth operation on the Teichmuller locus of this **specified** native phase-power diagram. It is not the integer evaluation on arbitrary integer points, nor the Witt evaluation of all auxiliary vanishing relations. The actual strict precision maps and the common genuine flat root extensions commute with these maps when H divides their phase orders and the original base units are retained. The original inverse W^M=1-c and separate high root W_hi stay unchanged, not W^M=1-c^H. Nothing here identifies their marked homotopies with an arbitrary released Witt coordinate or a field-Frobenius map.

**Exact map on the full derived underlying modules.** The actual monic periodic resolution of D over P(g,c) has scalar polynomial maps X-c and (X^g-c^g)/(X-c). Both monic factors are regular before imposing their product, which proves exactness by cancellation in the polynomial algebra. After tensoring with O(g) choose the orientation with alternating maps c(1-T), c^(g-1) N_g(T), where N_g=sum_(i=0)^(g-1) T^i. The source has the corresponding resolution with g',c^H. The actual semilinear comparison is, in every even degree, evaluation T'->T^H, and in every odd degree that evaluation times c^(H-1) N_H(T). On the monic resolution before tensor this is the complementary first-factor ratio (X^H-c^H)/(X-c); it lifts the identity of D, with compatible maps in all degrees. The two equalities

    (1-T) N_H(T)=1-T^H,
    N_H(T) N_(g')(T^H)=N_g(T)

prove the chain identities and identify the map on the entire derived tensor. This is not a claim that the ordinary periodic resolution models all commutative animated-ring operations strictly.

In the even term use the basis 1 and w_i=1-T^i for 1<=i<g; in the odd term the basis N_g and P_i=1+...+T^(i-1) for the same i. Multiplication by 1-T takes P_i to w_i and kills N_g; N_g acts from the even term by sending 1 to N_g and the w_i to zero. Consequently the augmented fiber splits into the scalar augmentation blocks [c] and norm blocks [c^(g-1)] in the corresponding degrees. The map on the first type of block sends source i to target Hi, with upper multiplier c^(H-1) and lower multiplier 1. The map on the norm block has upper multiplier 1 and lower multiplier c^(H-1). This follows from the above identities and from N_H(T) P_i(T^H)=P_(Hi)(T). All indices Hi of source augmentation blocks are distinct and in 1,...,g-1. Thus on integral homology the precise augmentation-block map is

    D/c^H -> D/c,       reduction, for the g'-1 selected positions,
    kernel cD/c^H,      with g-g' missing target positions D/c;

on the norm line it is

    D/c^(g-H) -> D/c^(g-1),     multiply c^(H-1),
    injective, cokernel D/c^(H-1).

The diagonal D in degree zero is unchanged. Equivalently, integral H_0 is D plus g-1 copies of D/c, positive even H groups have the augmentation blocks, and odd H groups the norm line. Since c is a regular element, all the displayed exact kernel/cokernel formulas hold even if D has several generic components. If D has rank R over the root DVR, the root-lengths divided by R of the augmentation kernel and cokernel are respectively (g'-1)(H-1)v and (g-g')v, and the norm cokernel length is (H-1)v. Divide by M for normalization in p-valuation units. This is an exact integral defect, not merely a generic rank difference.

**Both parities after actual coefficient reduction.** For N>=1 each scalar block [a] with a=c^j as here is a free two-term resolution and a divides p^N. Modulo p^N its lower homology is D/a, while its upper homology is Ann_(D/p^N)(a), identified with D/a via multiplication by p^N/a. The chain comparison just computed acts on these identifications as follows: for an augmentation block with source a=c^H, target b=c, the upper multiplier c^(H-1) takes the source annihilator generator p^N/a to p^N/b; the lower map is the same reduction D/a->D/b. For a norm block a=c^(g-H), b=c^(g-1), upper multiplier 1 takes p^N/a to c^(H-1) p^N/b, and the lower map is the same injection by c^(H-1). Thus the displayed defect formulas hold in the corresponding additional parity too; the unmatched blocks remain unmatched. No coefficient Tor term has been discarded. This is a precise charge for the actual native specialization of the Witt power operation that is invisible in generic vector-space rank. The geometric residue-point evaluation of the ramified coefficient sends c to zero, T to 1; it cannot detect any of the positive homology or the marked phase. We do not assert that base change of the DERIVED overlap to a residue field has no higher Tor, or that the released abstract rank system forgets every such invariant. Rather the specific field-point rank detector cannot recover this derived precision diagram. The unramified extension law of RA238 and the full ramified comparison here have different hypotheses.

## RA240. Exact finite elementary digit shear, joint entropy defect, and min precision kernel

Let O' be a root DVR with r^M=p and finite residue field of cardinal q=p^f (the case M=1 is unramified). Let D be a finite free algebra of rank R over O', as in RA239. Fix N and the finite additive group A_N=D/p^N. Its quotient by r^a has q^(Ra) elements for 0<=a<=MN. Take two independent uniform variables E,E' in A_N. The relevant finite space can be realized using independent finite coordinates of the source M64137 sample-space type, whose coordinate sizes run over all integers >=2; unused coordinates are immaterial. This is a genuine ordinary setoid-entropy model, not an assertion that it realizes the entire completed source system.

For thresholds a,b and an integer i>=0 compare the two observations

    P=(E mod r^a, E' mod r^b),
    Q=(E+p^i E' mod r^a, E' mod r^b).

They have the same uniform distribution, since the elementary shear is an automorphism of the finite additive ambient. Each observation has q^(R(a+b)) classes. Their common refinement records, in addition to P, the increment p^i E' mod r^a. After fixing P this additional variable ranges uniformly over

    (r^(b+Mi) D + r^a D)/r^a D.

Its cardinal is q^(R max(0,a-b-Mi)). Thus the common refinement has entropy exactly

    R log(q) (a+b+max(0,a-b-Mi)).

The two equivalence relations coincide if and only if a<=b+Mi; both have equal entropy even when they differ. In the convention of M64137 the entropy of an equivalence relation is expected minus log of its class density. For these uniform quotient maps all class densities are the reciprocal of the number of classes, so the formula is exactly that definition. Dividing the additional entropy by R f M gives the per-coefficient, normalized defect

    max(0,a-b-Mi) log(p)/M.                            (240.1)

For a=Mj and b=Mj', the equality threshold is j<=j'+i, exactly the precision inequality in M21443's sh. With M=1 it is a literal elementary finite unramified precision calculation; with M>1 it sharpens the threshold to fractional ramified contacts rather than replacing them by their floors. The source's completed profile law has more hypotheses and more structure, and p>=7; our equality of elementary finite setoids does not prove that law or extrapolate its construction to p=5. The p=5 calculation is an independent finite model and test.

The same calculation gives the exact **joint** finite defect. Take independent uniform tuples of first and second variables and thresholds a_l,b_m, with a matrix A=(A_lm) over D. The two observation maps differ by E -> E+A E', fixing the second variables. The additional conditional variable is the image of the actual cut map

    direct_sum_m r^(b_m) D/p^N
              -> direct_sum_l D/r^(a_l),  u -> A u.

Thus the extra entropy is the logarithm of the cardinality of this single image. Equality holds precisely when every A_lm r^(b_m)D is contained in r^(a_l)D. This follows by independently varying each kernel coordinate of the fixed second observation. The size of the image can be computed by the finite module/Smith lengths over the root DVR, using the actual matrix on the coefficient lattice. Summing the image sizes of the individual entries need not give its cardinal. The joint formula is a local precision counterpart of the requirement in CP097/T08 to carry the same nonaligned matrix across all operations; it is not the full global all-prime entropy inequality or a substitute for the degree construction.

For completeness, on one uniform variable E take the nested equivalence relations of reduction modulo p^j. Their entropy is H_j=R f M j log p. For the actual elementary step F(Y) of M64137, the entropy inverse-coordinate function is 1 for 0<h<=H(Y) and 0 for H(Y)<h within the ambient entropy interval (endpoint h=0 is immaterial for integration). This follows directly by taking the supremum of levels at which the entropy of the step remains at least h: the step is discrete at nonpositive levels, equals Y for 0<t<=1 and becomes indiscrete afterwards. The integrated product of two such nested step coordinates is therefore min(H_j,H_j'). Dividing by R f M yields min(j,j') log p, and scaling the step lengths by constants multiplies this Gram value by their product. This realizes the elementary one-profile min-precision factor and mass of the digit laws. It does NOT identify arbitrary gamma profiles, the measure w099946, or the real cone operations of M21443 with this finite model. In particular equality of one Gram factor is not the released existence theorem.

## Verification, scope and continuation

[Exact Python/SymPy checker](check_e39_witt_bridge.py) and [output](output_e39_witt_bridge.json). Executed locally, Python 3.13.5, SymPy 1.14.0; committed source and output verified byte-for-byte against the executed local files (SHA256 2fda9a33a936c522384c0813c45928039e97ef411de6aaf023f7c14fbc8c6e32 and a443eb828364e39999dcfb43d685d6d669c2a1cdcdd83ae41c8312bab82d6dc4). Reproduce:
    python research/relative-addition-geometry/check_e39_witt_bridge.py

10,376 exact diagnostics counted, including independent ghost recursion and basis coefficient/determinant checks in 146 grades, exact Smith blocks for p=2,3,5,7, actual addition and Hasse coefficient identities, regular-representation conjugacy and finite lengths on degree-two unramified coefficient rings, full cyclic-prefix identities and the derived block lengths, enumerable finite unramified digit shears and ramified obstruction depth checks. The integral basis/derivative theorem and all root-DVR statements follow from the symbolic proofs, not extrapolation. This is neither a Lean kernel replay nor computation of the full syntomic, entropy-profile or abstract rank system.

Main deliverables for E-049: precise source decoding at the indicated modules; exact integral lift and strengthening of the Witt depth/derivative-ideal comparison; typed unramified finite Frobenius comparison; actual native monic Teichmuller specialization with complete underlying Tor and contact costs; sharp finite elementary joint digit-entropy shear. C51's bounded null-space and rank realization, T08's noncommuting entropy model, CP097's defect bound and the old E38 saturation results remain independent at their scopes. No comparison theorem for the full released existence/degree package, no global true metric bound for these polynomial comparisons, no new kernel certification, and no claim that the historical independent W marks are required for the released proof.

Next: use the simultaneous multigraded free complement and the exact joint cut map to treat the **bounded** relation-span/product/intersection recursion and its dual annihilator ranks on one common finite diagram, with the actual normalization and costs of M64596/M67108 w903476. Coordinate C51's highest-digit finite rank and T08's noncommuting model. Extend beyond the Teichmuller locus to actual ramified Witt-coordinate evaluations only through a correctly typed lift ring or prove a precise obstruction; the direct ramified lift is excluded. Compare the resulting finite joint defect and real charges to CP097/T08's degree. Preserve E38 and the genuine old marks as independent refined invariants, not mandatory gates. No qualifying new major theorem alert.
