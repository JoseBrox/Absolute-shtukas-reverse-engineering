# AP227–229 — Released additive vanishing calculus and exact finite Witt jet comparison

C-051; CP-C51; post-release F0.7b. Baseline main c3d9cb0018d18d7d152a397ba505eadb15a26a94 (CP097), C50 9f27755f5d952b7c66e4b7881cf335d6250b277e. The CP096 strategic pivot supersedes the earlier marked elliptic assignment. This note does not assert that the released theory factors through those earlier objects.

## 0. Provenance and proof status

The following source identifiers refer to [the pinned unofficial Alpöge–Anonymous–Claude source mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P), commit e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92, Arithmetic/project-11/src/P/Mxxxxx.lean. CP096 records the official archive and report provenance and checksum manifest comparison. I inspected the actual mirror text of the six assigned modules and the operative dependencies listed below. The official archive/report endpoints were not accessible in this turn; no new archive identity check, full dependency audit or Lean kernel replay was done. No third-party source is copied into this repository. The mathematical reconstruction in AP227 is a reading of the released argument, not our independent proof of its global foundations. AP228–229 are direct elementary proofs and exact finite realizations of specific interfaces in that argument. They do not prove a comparison with the full released degree or with OpenAI's arithmetic tensor geometry.

## AP227. Source-level reconstruction: the polynomial vanishing engine

### A. Which polynomial ring, filtration and operators?

Let p be prime, K a field of characteristic p, I a finite label set, and d_l positive digit depths. Put

    P = K[X_(l,j) : l in I, 0 <= j < d_l],
    wt_omega(alpha) = sum_(l,j) omega_l p^(j+1-d_l) alpha_(l,j).

The unweighted case has omega=1. Use P_(<=b), P_(<b), P_(>=b), P_(>b) for the corresponding monomial-support spaces; weights on a subset T of labels use omega=1_T. All unweighted bounded spaces are finite-dimensional. In M36453 these are respectively v129527, v957260, w271546, w240864, w360719, w518310. The normalized highest-digit weight at each label is one; earlier digits have smaller weight. This is a polynomial ring in Witt **coordinates** over K, not the mixed-characteristic Witt ring W(K).

Let x_l denote the universal Witt vector with those digits and zeros thereafter (w317477). Define evaluation ev_z by substituting the digits of a Witt point z. Translation is tau_z F(x)=F(z+x) using actual Witt addition. The operator D_alpha F is the coefficient of h^alpha in F(x+h), again Witt addition, not ordinary coordinatewise addition. These are M36453: ev, v159054, w073250, D. The high-vanishing subspace J_T(z,b) is tau_z^(-1)P_(1_T,>b), M36453:w084218. The polynomial lift of a polynomial f on the original labels is

    hat(f) = f(X_(l,0)^(p^(d_l-1)) : l in I).

This is M58801:w199037, not the Teichmuller section. At equal depth m+1, an ordinary homogeneous f of degree delta has normalized weight delta. At an integer point z its evaluation is f(bar(z_l)^(p^m)); M03901:w636162 implements this evaluation. Thus one must retain both the ordinary polynomial lift and the actual Witt substitution of integer relations. Confusing the two loses the higher digits.

The finite dual of P_(<N) is a ranked space of observables (M36453:w722469,w461399,w181772). A translated high-vanishing constraint, or a degree constraint, gives the annihilator of its intersection with this cutoff. In M35199:w440257,w465421 the polynomial evaluation of a formal lattice expression reverses meet and join: formal join is polynomial intersection and formal meet is polynomial sum. M28137:w073237,w125098,w831546 verify the annihilator correspondence, and w222513 supplies a rank inequality using an independent polynomial subspace. This makes precise why a joint family of constraints is relevant; a list of individual degrees is not enough.

### B. The actual arithmetic input is a factorization of all three additive terms

Start with pairwise coprime positive a,b,c with a+b=c. M41697 uses labels X_0,X_1 and W_v,U_(v,e) for v=0,1,2 and 0<=e<r. Let L=(X_0,X_1,X_0+X_1). The three relations v748800 are

    rho_v = L_v - W_v product_(e=0)^(r-1) U_(v,e)^(e+1).

They are evaluated as Witt-vector relations. M63695:w533247 supplies the actual integer factorization behind w475321. For each prime with exponent nu>0 in x, take q=ceil(nu/r), h=floor(nu/q), put that prime to power q in U_(h-1), and put its residual power nu-qh in W. Here 1<=h<=r. The elementary inequality

    r(h-1)q >= (r-2)nu-r

gives

    sum_e e log U_e >= (1-2/r)log x - log rad(x).

The U_e for a given x are pairwise coprime, and the factors of different original terms are coprime too. This is the actual additive factorization, not a local theta monomial or the old three-point marked equation. M53227:w970533 constructs w177155 by applying it to a,b,c. The height budget uses J=4 log c; tau_0=log a/J, tau_1=log b/J and tau_l=1/4 on the other labels.

The first-stage divisors are the lifts of U_(v,e) with powers

    g_(0,v,e) = max(0,e D - 4(m+1)^2(e+1)).

There are also trivial factors of power zero. The second stage uses L_1,L_2 with power 3kappa+2, and trivial factors elsewhere. M41697:v485645,v495401,w911179 gives the precise degree thresholds

    gamma_0 = D(tau_0+tau_1)+(N-2D)/4,
    gamma_1 = (2kappa+1)/2.

Under the numerical hypotheses in w551207 and w391297, M53227 proves that a hypothetical small-radical triple in w177155 has the required degree slack gamma_j+1/k <= sum_f g_jf log u_jf(z)/J, together with the original height, relation, coprimality and degree hypotheses. None of these global hypotheses is imposed by our small finite example below.

### C. The exact two-stage vanishing expression

Let R_k be the image, under substitution of the Witt relations rho, of the relation-label polynomial space of weights between 1 and k inclusive. It is a bounded linear subspace, **not an unbounded generated ideal**. For an ordinary integer polynomial u_jf, let V_jf=hat(u_jf)^g_jf. The M56484:w783971,null recursion, specialized in M41697:w174628, is

    N_0 = 0,
    N_(j+1) = N_j +
       [P_(<=k) intersect P_(tau,<=gamma_j)
          intersect intersection_f ((K V_jf + R_k + N_j) P_(<=k))].

Products of subspaces denote spans of products. In particular intersections precede passing to the eventual evaluation; independently finding a witness for each stage without checking its membership in this common subspace is not sufficient.

Here is the source's mechanism producing a nonzero *formal polynomial* in N_2.

1. The auxiliary two-variable space w096497 in M41697 has total normalized degree <=N and separate coordinate degrees <=N-D. It also imposes the divisibility conditions w530030 of M01690 for all three linear directions and 1<=e<=r. Their concrete meaning: after a Witt Hasse derivative of index alpha, substitute one of the Witt maps (u^e t,z), (z,u^e t), (u^e t-z,z), respectively. The normalized exponent of u_0 in every surviving monomial must be >= the specified threshold minus (e+m+1)wt(alpha). The threshold in w096497 is (e-1)D-(e+m+1)(4m+3). M53904 and M58921 supply the auxiliary-polynomial existence interface, culminating in w838412: an ordinary nonzero homogeneous h, degree delta<=kappa, whose lift is in the product of w096497 with the space of normalized degree <=delta. I traced this interface and its use; I did not independently verify every auxiliary existence/counting lemma.
2. M77618:w121350 supplies the actual substitution into the factor labels: the variable u is the chosen U_(v,e); t includes the other factors and W_v, with the appropriate exponent labels. The relation error is precisely rho_v in the relevant Witt component. The substitution has bounded weighted-degree enlargement (the bound r^2+1). M12917:w591879 expands by actual Witt addition in that error; terms with Hasse-index weight >=1 belong to the bounded relation-space product, and the terms of index weight <1 have the required bottom-digit divisibility. This yields the common first-stage inclusion w898583 for every chosen factor. M10113:w441499 proves w996287 by the two coordinate caps and 0<=tau_l<=1/4. It is essential that the factorwise witnesses lie in the same ambient expression.
3. For the second stage, put B=(X_1(X_0+X_1))^(2kappa+1). For each L_i, i=1,2, there is a homogeneous decomposition

       B = h q_1 + L_i^(3kappa+2) q_2,

   with degrees 4kappa+2-delta and kappa. The elementary degree calculation behind this step can be checked without assuming h coprime to L_i. Write h=L_i^s h', with s<=delta<=kappa and h' prime to L_i. Divide B by L_i^s. For h' of positive degree, the two coprime homogeneous generators of degrees delta-s and 3kappa+2-s have a complete degree-d piece of their ideal whenever d is at least their degree sum minus one: the only kernel of the map from the two complementary homogeneous spaces is given by the obvious syzygy, so the dimensions sum to d+1. Here d=4kappa+2-s meets the bound. If h' is constant the assertion is immediate. Multiply back by L_i^s. M34862:w483675 applies the lifted decompositions, using w088942 and w542028 and the stage-one inclusion; the total normalized degree and tau-weight bounds hold for B. It proves hat(B) in N_2 (w747859). This is a genuine two-stage polynomial vanishing certificate; not an assumed height inequality.
4. The decisive global vanishing assertion is M56484:v285448, formulated equivalently as w071004 in M35199. On its stated arithmetic inputs it selects p>k avoiding an arbitrary specified nonzero M of controlled height and makes **every** F in N_2 evaluate to zero at the integer point. M03901:w986210,w378110 applies it with M=bc. But

       ev_z hat(B) = (bar(b) bar(c))^(p^m(2kappa+1)) != 0.

   This is the contradiction (since p does not divide bc). The ordinary factorization and this evaluation are independent of any earlier elliptic relative-cotangent obstruction.

### D. Where rank, length, degree and the common auxiliary prime enter

The difficult step is the simultaneous vanishing assertion, not the final nonzero evaluation. The exact interfaces inspected are:

- M67108:w877795. The length function on formal expressions is nonnegative, satisfies a triangle bound and a bound for meets in the second argument. Write a=t(z,T,a0), B=join_i t(w_i,T0,c0) with T0 subset T and T0 nonempty. The upper predicate tests vanishing at z of all F of unweighted degree <(1+3 epsilon)N whose translated T0 order at every w_i exceeds (c0-a0-2 epsilon)N; it concludes len(a,B)<=1/k. The lower predicate requires a0>=3 epsilon, nonempty T, admissible expression K of size <=k, and one F nonzero at z such that all FG, G of degree <3 epsilon N, lie in the polynomial interpretation of K at cutoff <N. It concludes len(a,K)>=1. This is not a bound merely on evaluation of one polynomial. AP228 gives a direct finite realization of these predicates.
- M67108:w903476. For a rule r, with mu_f=dp(r.z,f.varpi) f.g, the actual degree comparison is

       (sum mu_f - r.gamma - u) len(A_r,K_r)
       <= sum mu_f (len(A_r,P_f)+len(A_r,t(r.z,{f.varpi},r.theta))) + eta.

  Here A_r and K_r are the actual expression data of the rule. The height-normalized dp values and the joint lattice expressions appear together. It is this inequality, with controlled errors and parameter slack, that is needed in addition to the elementary length predicates.
- M64596:w182208 is the intermediate ranked-lattice comparison structure. It includes local rank-relative transport, nonnegative correction io on joins/intersections, a potential Psi with approximate supermodular inequality (w853319), and the combined degree/length estimate w060706 under the stated incidence conditions. The approximation w784696 controls the ranks of the same expressions after transport, with error proportional to expression size. These are substantive simultaneous conditions, not consequences of a collection of separate Smith indices.
- M67108:w779380 obtains the length interface by a scaled rank-relative expression in the actual G.w634623 construction, with shrinkage parameters and the window (k+1)F^2<=sigma, sigma^3<=p. The released theorem is instantiated at M02305:w457980. M56765:w763049 combines this with the arithmetic rule interface (w861263); M86123:w941036 uses the first nonvanishing new summand (M43231:w265788), constructs the multiplied witness in the enlarged polynomial diagram and compares lower length >=1 to upper length <1 from the rules (M67705:w073883). M86123:w461425 implements the restricted common-prime transport. I have traced this call chain and the exact predicate directions; I have not independently derived the native rank approximation, the full degree construction, or the effective global auxiliary-prime existence.
- M44363:w157367 makes the prime quantifiers explicit. The first auxiliary prime q avoids M and is chosen before the admissible y, exponents e_l and relations rho, after the initial factor data. Then p avoids qM, exceeds k, and must work for **all** representatives z with q^(e_l) z_l = y_l mod p^n. This is one common p, not a different prime for each relation or monomial. M56978:w167399,w602794 prove the exact denominator-clearing step: for rho(y_l/q^(e_l))=0 rational, take D=max over its monomials of sum_l e_l alpha_l. Clear by q^D and use the simultaneous congruences; since p does not divide q, p^n divides rho(z). The integer-cast Witt evaluation then has its first n digits zero (compare M43231's congruence compatibility). M00169:w126023,w213371 passes from the restricted transport to v285448 using enlarged variable and auxiliary factor data. This transport step is not achieved by proving that the polynomial relation holds at a fixed good prime chosen without the required arithmetic estimates.
- M35315:w292493 assembles the global arithmetic systems G.w148654, w811547 and w378748 and the scale and auxiliary-system construction, then applies w062420 of M24522. M12451:w269760 and M95433:w586686,w053171 connect this to the two-stage vanishing argument. M51623 is the final composition: w398142, w319647 and w230949 are the rational and number-field abc wrappers (statements in M23522). This completes the source-level outline but is not an independent kernel certification. CP097's more detailed audit of the released global rank/degree and Frobenius structure is a separate input, not a theorem proved by this local note.

## AP228. A direct finite Witt-polynomial realization of the length predicates

The following theorem is proved directly here using the same actual digit operations (M36453) and dual expression interpretation (M35199). Its purpose is to isolate the part of the proof that can already live in a concrete finite native space, from the degree/transport interface still needed. It does NOT identify this finite normalized rank with the specific transported length of w779380.

### Translation and Hasse identities

For each label the universal Witt addition polynomials S_j are integral and homogeneous of weight p^j when both sets of inputs carry weights p^i. Homogeneity follows inductively from the ghost identity sum_(i<=j) p^i S_i^(p^(j-i)) = ghost_j(x)+ghost_j(h). These polynomial identities hold before specializing to characteristic p. Thus in the normalized weights for each label, the expansion of a monomial under Witt addition is homogeneous with the weight split between the two digit sets. It follows:

(i) translation by any fixed Witt point preserves each weighted upper support space with nonnegative label weights. Its inverse is translation by the negative point; it is an automorphism of the finite unweighted upper space;

(ii) for a Hasse index alpha, D_alpha lowers the unweighted upper bound by wt(alpha). It lowers a lower support bound in any indicator weight T by at most wt_T(alpha), with strict inequalities preserved;

(iii) D_alpha commutes with fixed translation, and the coefficient of x^alpha in tau_z F is ev_z(D_alpha F). These are coefficient identities in the addition law of the actual Witt group (associativity and commutativity).

For a subset T define the ideal J_T(0,b)=P_(1_T,>b). It is an ideal because the selected weights are nonnegative. Translate it to J_T(z,b). This is exactly the M36453 high-vanishing subspace, not a quotient by a chosen number of ghost equations.

### Theorem AP228 (exact finite length model)

Let N>0, epsilon>0. Let V=P_(<N) and q=dim_K P_(<3 epsilon N)>0. Evaluate every formal expression in V by its polynomial atoms and opposite lattice operations as in M35199, and denote the resulting polynomial subspace by W_E. Put A_E=W_E^perp in V^*. Define

    ell(E,F) = (dim A_E - dim(A_E intersect A_F))/q
             = (dim W_F - dim(W_E intersect W_F))/q.

For an atom t(z,T,a), use W_t=V intersect J_T(z,aN). For a degree atom use the strict weighted upper support space at gamma N intersect V, as in the source. Then ell satisfies the nonnegativity, triangle, second-argument meet bound and the upper and lower predicates of M67108:w877795, for these polynomial interpretations and any positive integer k. In the upper predicate the conclusion strengthens to ell=0. No large-p asymptotic or arithmetic-degree assertion is needed for this finite result.

Proof. Nonnegativity and the triangle inequality follow from the dimension formula for directed subspace defect d(A,B)=dim A-dim(A intersect B). For example dim A/(A intersect C) <= dim A/(A intersect B) + dim B/(B intersect C) by the dimension of A intersect B modulo its intersection with C. Similarly d(A,B intersect C)<=d(A,B)+d(A,C). This is the meet in the second argument since the annihilator evaluation uses the genuine lattice operations.

For the upper predicate, take H in W_B=V intersect intersection_i J_T0(w_i,c0 N). If a0<0, the first dual atom is zero and there is nothing to prove. Otherwise consider every alpha with wt_T(alpha)<=a0 N. Then wt_T0(alpha)<=a0 N, and D_alpha H lies in P_(<(1+3epsilon)N) and in J_T0(w_i,(c0-a0-2epsilon)N) for all i, by (ii) and (iii) (indeed the stronger threshold (c0-a0)N works). The upper premise implies ev_z D_alpha H=0. By (iii) all these translated coefficients vanish, so H is in J_T(z,a0 N). Hence W_B subset W_t, equivalently A_t subset A_B, and ell(t,B)=0. This argument accommodates zero weights outside the selected labels: the index set is effectively finite on each polynomial.

For the lower predicate let F have ev_z F !=0, and suppose every FG for G in P_(<3epsilon N) belongs to W_E inside V, exactly the stated multiplied-witness premise. Consider G -> FG modulo J_T(z,a0 N). This linear map is injective: apply tau_z; tau_z F has nonzero constant coefficient, hence nonzero lowest selected-weight part of weight zero (possibly a polynomial in the coordinates outside T). If G!=0, tau_z G has upper T weight <3epsilon N<=a0 N. Its lowest selected-weight part is nonzero and of weight <=a0 N. The lowest part of the product is the product of the two lowest parts, nonzero because the polynomial ring over a field is a domain. Therefore FG does not belong to J_T(z,a0 N). This proves dim W_E/(W_E intersect W_t)>=q, yielding ell(t,E)>=1. The proof does not require the admissibility/size restrictions, although those are needed in the released comparison to control errors. QED.

This is an exact realization of local polynomial upper/lower predicates including joint lattice expressions. It does not give w903476: it remains to show that a **single** comparable native rank realizes the arithmetic degree inequalities and transport at the required costs, or to identify the precise defect in replacing the released transported rank by this one. Nor have we proved that the normalization q here agrees with the released asymptotic normalization. This is the connection to CP097-L's finite rank/defect bridge; the two arguments use finite duals and exact ranks, but the joint arithmetic rule cannot be silently imported.

## AP229. Joint highest-digit interpolation: exact ranks and charged integral realization

For any finite depths, let L=p^(max d_l-1), multiply all unweighted normalized weights by L, and write the resulting positive integer weights w_nu. Take a cutoff P_(<=D/L), equivalently the monomials of integer weight <=D, D a nonnegative integer. This equals a strict-cutoff space of the released kind by choosing a threshold just above D/L. Fix one highest digit Z of one label, weight w=L. Consider points z_i obtained from one fixed Witt point z by shifts t_i in that highest digit; all other Witt coordinates are fixed. These shifts are genuine additions of Witt vectors with only that last digit nonzero in the chosen label. The triangular addition law at the retained depths changes only that digit by addition of t_i; this follows by induction from the ghost equations, since the lower shift digits are zero. No Teichmuller representative or independent arithmetic conjugate is being substituted.

For thresholds T_i/L, define J_i by full-coordinate translated order >T_i/L intersected with our finite cutoff. Let A_i=J_i^perp. If the offsets t_i are distinct in K, the exact formula is

    dim(sum_i A_i) =
      sum_beta min(m_beta+1, sum_i a_i(beta)),
    m_beta=floor((D-wt(beta))/w),
    a_i(beta)=max(0,floor((T_i-wt(beta))/w)+1),

where beta runs through the monomials in all variables except Z of integer weight <=D. Repeated offsets are combined by taking the maximum threshold at that offset.

Proof. Translate the common z to zero (an automorphism of the cutoff by AP228). Then every polynomial decomposes uniquely as sum_beta X^beta f_beta(Z) with deg f_beta<=m_beta. The condition J_i in this block is precisely divisibility by (Z-t_i)^a_i(beta), since coefficient extraction after the shift is the ordinary one-variable Hasse expansion for this final digit. The joint condition is divisibility by the product of the distinct factors, of degree sum_i a_i(beta). Count dimensions and dualize. This proves an exact rank formula for the join of the actual subobjects, not just for marginal ranks. Individual ranks follow by taking one center, and intersection ranks of two annihilators follow by the dimension formula. All translations and restrictions act on the actual finite polynomial ring of the released definitions.

### Integral charge for the actual interpolation blocks

For a fixed choice of integral digit coordinates and offsets t_i in Z, use the monomial coefficient lattice. Common Witt translation is an integral triangular polynomial automorphism; at the weighted cutoff its matrix and inverse are integral and its determinant is one (order monomials by weight and then the triangular coordinate order; translation by a fixed point introduces only lower-weight terms except the unchanged leading monomial). No field lift of the entire abstract system is asserted.

In a block with m=m_beta and a_i=a_i(beta), the actual map to the a_i jets at t_i has entries binom(j,r) t_i^(j-r), j=0,...,m and 0<=r<a_i (zero for r>j). If A=sum a_i <= m+1 and the integer offsets are distinct, the image lattice has exact index

    product_(i<j) |t_j-t_i|^(a_i a_j).

Proof: on the first A columns use the monic degree-ordered Newton basis product_(l<i)(Z-t_l)^a_l (Z-t_i)^r for 0<=r<a_i. The basis change is unimodular; the jet matrix is block triangular with diagonal block entries product_(l<i)(t_i-t_l)^a_l. This gives the determinant. Columns of higher degree reduce integrally modulo the monic product of all powers and hence add no image. Consequently the local finite length at p is sum_(i<j) a_i a_j v_p(t_i-t_j) and the total log index is the logarithm of the displayed product. For distinct residue offsets and A>m+1, the rank formula above shows that the image is p-saturated as well: both the characteristic-zero and mod-p rank equal m+1. No assertion of this exact index formula in the underdetermined collision regime. In the indicated monomial coefficient Euclidean metrics the map has operator norm at most sqrt(A(m+1))(1+max |t_i|)^m (entrywise binomial bound). If a common fixed-point translation is included, charge its actual operator norm separately; it can be bounded by the coefficient l1 norms of its coordinate polynomials to the maximum ordinary monomial degree, times the square root of the matrix size. Determinant one is not an assertion of isometry. This is an elementary, restricted integral/real comparison for interpolation on fixed digit lattices, not the true global released degree or a Hodge metric.

### Concrete source instances and obstructions to discarding higher digits

Use (a,b,c)=(1,8,9), r=3. The actual factorization above gives W_v=1; U_(1,2)=2 and U_(2,1)=3, all other U=1. Specialize those factor variables to their integer Witt constants, leaving X,Y free. This is an actual polynomial specialization of the released three relations, leaving X-1,Y-8,X+Y-9. We make **no** claim that specialization commutes with all sums/intersections in the full unspecialized null recursion.

At p=5 and depth two the integer-cast digits of 1,8,9 are (1,0),(3,3),(4,2). For example the second digit is (z-z_0^5)/5 modulo 5. The relation for c has digits (0,0) at (1,8), but (0,1) at (1,13). These two points have identical residues. This is a source-level relation in genuine W_2 coordinates, not two arbitrary ordinary first jets. In the scaled cutoff D=5 (weights 1,5,1,5), dimension is 23, and the relation subspace R_1 has dimension 8: the first two relations give independent translated universal Witt vectors, the third is their Witt sum, and in centered coordinates the substituted relation space is exactly the homogeneous weight-five space (six bottom monomials and two highest digits). Thus R_1^perp has rank 15 and the second digit of the third relation is an explicit nonzero separating detector at the second point. The polynomial lift of Y(X+Y) evaluates to 2 mod 5 at (1,8), so every positive power of that lifted product is nonzero there, just as in the formal final evaluation. This is not a counterexample to the global vanishing lemma: the chosen small triple does not satisfy the global hypotheses.

The actual highest-digit interpolation theorem gives the following exact joint rank data for offsets 0,1 on Y_1, common center (1,8), and thresholds T_i=4 in integer-scaled weights:

    cutoff D     ambient    each A_i    join    intersection
      5            23          15        16          14
     10           111          15        30           0

Each separate rank is unchanged, while their joint rank changes dramatically. Independent proof: at D=5 the only other monomial block of degree low enough for two independent highest-digit evaluations is beta=0; at D=10 every block of weight <=4 admits both evaluations. The checker verifies the formula by independent modular Gaussian elimination. This is exactly the finite family of translated-order constraints used by the source, without imposing its global prime/scale bounds.

As a second finite calculation on the specialized relation ring, take the generic M56484 recursion with k=3, a single stage and factor U=hat(Y)=Y_0^5, tau=(1/4,1/4), gamma=1/4. Then U-3 belongs to R_3 because it is a centered relation bottom digit to the fifth power. Consequently 1 belongs to K U+R_3, and the first null space is all P_(<=1). It contains 1, with nonzero evaluation. This does not satisfy gamma+1/k <= log(8)/(4 log(9)). It explicitly demonstrates that bounded polynomial membership alone is not the arithmetic vanishing theorem; one must earn the numerical hypotheses and common auxiliary-prime comparison.

For the integral interpolation charge, take offsets 0 and 5, each with multiplicity two, degree cutoff three. The actual confluent evaluation matrix has determinant 5^4=625. At 5 the collision destroys mod-5 independence and the lattice length is four. This is a concrete integral cost invisible to a mere dimension over a splitting field.

For the denominator transport, q=7,p=5,n=2 avoid the original nonzero product bc=72. For the above integer factor values z_l, choose exponents e_l in {0,1,2} and y_l=7^e_l z_l. All representatives z'_l=z_l+25 t_l meet the simultaneous congruences and all three rho_v(z') vanish mod25. This is an exact finite verification of the congruence/denominator part of M56978, not an effective selection of q,p from the global theorem.

### Comparison to earlier supported calculations

The lifted Y_0^5 has zero ordinary first differential over F_5 (all ordinary Hasse orders 1,...,4 vanish), but its evaluation at the integer Witt point Y=8 is 3, and the actual Witt-addition coefficient D_(5 e_(Y,0)) of it is 1. This coefficient has normalized order one. Moreover the preceding pair of identical lower-digit points is separated by the upper relation digit. Thus a comparison retaining only ordinary first differentials/exterior operations, or only lower-digit evaluation, cannot faithfully recover the specified polynomial lift, higher-order coefficient operators and translated-order subobject diagram. AP222's vanishing relative exterior map and AP223's retained form line do not themselves supply this joint jet information. This is a precise failure of the indicated forgetful data, not a no-go for a full supported derived or absolute theory with additional operations. Conversely AP228 and the interpolation result give a finite ordinary sector with actual joint subspace ranks, local integral defects and coefficient-metric costs; they are compatible candidates for the native rank comparison of CP097. An actual identification of the global transported rank/degree and its auxiliary-prime rules is still open. No old elliptic mark is imposed on the released proof.

## Verification and next task

Run node research/additive-period-geometry/check_c51.js from the repository root. The exact check function was executed in the ECMAScript V8 isolate and its source committed for standalone Node replay. It checks W_2(F_p) ring operations using ghost/carry identities, exact rank by elimination, integer Hermite determinants by Bareiss elimination, and the arithmetic exponent and congruence calculations. It does not execute the released Lean code, certify its axioms or compute syntomic spectra. See CP-C51 for exact counts and sample output. The general theorems AP228–229 are proved above, not inferred from the finite checks.

Next: coordinate E on arbitrary Witt translation/digit maps and T/D on the genuine joint rank/defect comparison. Extend the finite length realization to the arithmetic rule w903476 or give an explicit discrepancy requiring the released entropy/degree transport; preserve normalization, joint subobjects and finite-real costs. The most useful outstanding source audit is the passage from M64596's ranked-lattice potential/degree axioms and global construction to the actual arithmetic rule on the same polynomial expression. No claim that our earlier primitive high W forms are necessary. Old high-root and logistic investigations paused under C-051. No qualifying breakthrough notification.
