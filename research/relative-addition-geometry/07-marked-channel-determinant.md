# RA37–43 — Joint affine channel data, a secondary determinant test, and the completed root bridge

**CP-E06 / E-007.** We retain both the marked arithmetic diagram and its genuine relative monodromy. We do not identify a quotient of spaces of extension classes with a quotient of the underlying pure coefficient representation. The new two-row determinant has independently specified finite and real test metrics; its exact degree exhibits an inverse-cost obstruction. The completed root comparison concerns scalar logarithmic syntomic complexes of the actual proper products with the indicated free chart. It is not a theorem identifying the full higher horizontal original-model filtered coefficient.

Pins: starting main 4c1717e50959b407748b28182290efd0d89e8773 (CP-052); latest main read 4a0bb4e090c934b5c2da6eda57b99d9588e18c4f (CP-053, CB38–41), C14 73d493c2373f7fa2dd0071a0d57e50892237c790, A23 f85629efaeb52112460434d86d3819e891024326, previous E05 cf2cbff6cce898a61f114f335396dd1619bda26a. E-006, E-007 and E-002/RAG-P1 govern this continuation. Main's CB39 even-row calculation and our local calculation overlap, independently developed during the concurrent session; credit CB39 explicitly. The new rank-two real calculation below concerns the difference plane, not a claim to have proved main's stronger full rank-three theorem CB40. C14's AP60 and A23's A122 are the comparison inputs for the completed bridge. No AP47-dependent higher vertical period identity is used.

## RA37. Actual rank-two marked difference plane, with an independent real determinant

Fix a primitive positive triple a+b=c>32 with all three channels active, relabel a<=b, and retain weight four (the following real estimate works for even k>=4). Use the actual AP19 normalized indexed classes g_a,g_b,g_c in U_k. Write eta=g_a+g_b+g_c. Put

    xi_a=g_b-g_c, xi_b=g_c-g_a, xi_c=g_a-g_b,
    D=span_Q(xi_a,xi_b), delta_D=xi_a wedge xi_b.

The three difference vectors sum to zero. The map D -> B=eta wedge U_k is x |-> eta wedge x, a rational isomorphism. It identifies the indexed markings with e_i of CB38. We equip D_R with the actual AP24 polarized real regulator restricted to the difference plane, not with a norm pulled back from a carried CB16 line or from a new finite row. Then

    log ||delta_D||_infty = log(a/c)+O(k log(2+k+Y)),       (37.1)

where Y=K(1-a/c)/K(a/c)>=1. In particular this determinant is nonzero and the norm on the actual difference plane is positive definite.

**Proof.** Use the central and adjacent Hodge coordinates of AP24/CB9, with their known fixed signs, and write r=k/2+1>=3. The raw series have summands

    f=(m²+n²Y²)^(-r),  g=(m²-n²Y²)(m²+n²Y²)^(-r-1),

omitting (0,0). Let v_I,v_M,v_MN be the two-coordinate sums for the three marked half-period characters (-1)^n,(-1)^m,(-1)^(m+n) as in CB36. Use V_0=(s_0,s_0), s_0=2 zeta(2r), and write R_o,R_e for the untwisted row sums over odd n and nonzero even n; H_o,H_e for the same sums with the (-1)^m twist. The actual character identities give

    v_M-v_MN=2H_o,
    U=v_I-(v_M+v_MN)/2=(1+c_r)V_0+R_e-R_o-H_e,
    c_r=1-2^(1-2r).

Up to signs and a fixed nonzero normalization factor, delta_D is the wedge of these two actual difference columns. The AP19 inverse residue matrix acts by a single scalar on differences. All coordinate scales here are the actual AP24 scales, common across the three labels in a fixed weight.

For B=|n|Y>0, the positive Fourier transform of (m²+B²)^(-r) is given by the Gaussian integral I_r(B,nu) of CB36. Integration by parts gives B² I_(r+1)=(r-1/2)I_r+pi²nu² I_(r-1). The adjacent-to-central Fourier-transform ratio of g to f is consequently at most -1+1/r, including nu=0. Thus the adjacent coordinate of each nonzero untwisted row is nonpositive, and for the twisted odd rows H_o the first coordinate is strictly positive and the second nonpositive. This is a transform sign, not a pointwise sign assertion about g.

For completeness the estimates controlling the other column are uniform down to Y=1. The sum over m of (m²+B²)^(-3) is at most B^-6+(3pi/8)B^-5 < B^-6+(6/5)B^-5. For n=+-1 it is also bounded by 1+2/8+2(2^-6+2^-5/5), using the m>=2 integral tail. For the other odd rows bound by all n>=3 and their negatives. This gives
    R_o^1 <= 2[1+2/8+2(2^-6+2^-5/5)]
              +2[3^-6+3^-5/5+(6/5)(3^-5+3^-4/4)] <3.
For the nonzero even rows the integral tail estimate on zeta(6), zeta(5) gives
    R_e^1 <= 2[2^-6(1+1/5)+(6/5)2^-5(1+1/4)] <1/4.
These bounds also hold for r>=3 since Y>=1. By the absolute summand bound, |H_e^j| and |R_e^j| are <=R_e^1 in either coordinate j, and R_e^1-H_e^1>=0. As (1+c_r)s_0>=63/16, the two coordinates of U satisfy U^1>15/16, U^2>55/16. Hence det(H_o,U)>=H_o^1 U^2>0. The central-coordinate lower bound for H_o is exactly the AP24b positive Fourier estimate; after the actual weight normalizations it has logarithm at least -pi Y-O(k log(2+k)). The other column's adjacent coordinate, including its nonzero common Hodge scaling, is bounded below up to the fixed weight factors, since Y>=1. The product upper bound follows from the actual AP24a,b bounds on the two difference norms. Using pi Y=log(c/a)+O(1) proves (37.1). No full rank of all three real classes was presumed. In particular this proof does not address the separate determinant of eta, xi_a, xi_b; CB40 now proves that stronger result at k=4.

## RA38. Two genuine finite directions and a secondary two-row determinant

At an active Tate completion p let t²=q be the actual parameter and d=v_p(t) the corrected Tate contact depth. Use the actual AP19/AP35 normalized residue rho_p with rho_p(eta)=1, and W_p(x)=res_p(x-rho_p(x)eta) for x in D. This is the restriction to D of CB38's contraction on B via the indicated isomorphism. It takes values in the actual rational zero-projected-valuation cohomology H_p with integral-image lattice L_p=Lambda_(q,0). At nonsplit Tate primes use the actual even-weight identification of AP19/GT7, not a new scalar regulator. Write i for the isolated local channel, and orient the signed basis of D so that X=W_p(x_i) is the selected moving difference, Y_1=W_p(x_j) the difference isolated-minus-moving plus the residue-zero correction. Here x_i,x_j are signed xi_i,xi_j; the signs of f in CB38 must be changed correspondingly. We use this orientation in local calculations only.

Let U_p be the actual unit line in H^1(Q_p,Q_p(1)), with integral image from Z_p(1) restricted to zero valuation. Its logarithm lattice is p Z_p for odd p and 4 Z_2 at 2; torsion is discarded in the rational image. Let B_p=H^1(Q_p,Q_p(5)) with its own integral-image lattice. In these two actual cohomological lines define the rows on D

    ell_p(x)=pi_top W_p(x) in U_p,
    beta_p(x)=psi_0 C_(p,4) rho_p(x) in B_p.

The second row is the actual marked cyclotomic cusp-specialization class (AP42a, AP46, AP48), with the original rational normalization, not an asserted projection to the bottom of an arbitrary evaluated higher extension class. Keep the whole W_p diagram alongside these two rows, in particular both nonselected boundary rows. In the signed local basis rho_p(x_i)=0 and rho_p(x_j)=1. With the AP19 conventions

    alpha=[b_4(1-r_4)]^-1=-24, beta=[b_4(1+2r_4)]^-1=252/5,
    psi_0=alpha-beta=-372/5, u_4=16 alpha/4!=-16,
    C_(p,4)=-(1/6) s_(5,p).

Here beta is a scalar, not the row beta_p. The last identity uses AP48's actual unmodified compatible cyclotomic moment. Let j_p be the order of s_(5,p) in the rational integral-image bottom lattice; it is a nonnegative integer if nonzero and infinity if zero. AP48 gives j_2=0, and a sufficient mod-p test at odd good-normalization primes, not all-prime nonvanishing. Define the secondary row map

    R_p=(ell_p,beta_p): D_Qp -> U_p direct_sum B_p.             (38.1)

It has rank two exactly when C_(p,4) is nonzero, because the first logarithm of X has valuation d+v_p(u_4) by AP35, and the second row has the displayed nonzero value on x_j. In the independently specified determinant lattice of U_p direct_sum B_p the exact order of det R_p(delta_D) is

    mu_p=d-a_p+v_p(u_4)+v_p(psi_0)-v_p(6)+j_p,
    a_p=1 (odd p), 2 (p=2).                                  (38.2)

This statement is about the two actual rows. It is not a claim that the full local W_p is equivalent to them, or that R_p is a common filtered functor over all primes.

**Joint actual finite test (overlap with CB39).** At good-normalization odd primes p>6 (all rational factors in the following formulas units as needed) set Z=Y_1+X/2. Then Z=psi_0 E_0-(alpha/2+beta)(E_++E_-) in the actual AP42a moment expression. Its positive-order part consists of even-index traces; the bottom term is psi_0 C_(p,4). Indeed at each finite coefficient level M=p^N the identification of the root schemes by z |-> -z preserves the torsion coefficient [4]z, and the product (1-z)(1+z)=1-z². The map z |-> z² is an isomorphism onto the roots of t^(2ell) since M is odd, and doubles the torsion coefficient. Thus the exact cohomological identity Q_ell^+ + Q_ell^-=2^-4 Q_(2ell)^+ holds, where Q are the actual AP34/AP42 moments. This independently reproduces the relevant specialization of C14/AP58's absolute distribution and main CB39's identity. In the combined even-index-two row the signed coefficient is psi_0+2^-4(alpha/2+beta)=3alpha, a unit at good normalization. No cancellation removes the first even row. In particular by AP35,

    v_p(log ell_p(x_i))=d,
    v_p(log pi_top Z)=2d                                    (38.3)

in this good-prime normalization. More explicitly the second series is (u_4/2)(-3*2^4 H_0(t²)+3*2^3 H_0(t^4)); the first is u_4 F_0(t). The nonzero leading term in the second series is 384 t².

The actual first nonzero mod-p truncated grade of the positive even part of Z is 2d-1 if 2d<=5. For d=1,2 its first grade is thus 1 or 3. Use CB27's exact normalized Kummer unit leading valuation with index ell=2, namely (in uniformizer units) p(p-1-j)+2d(p-1) at grade j. The signed coefficient above is a unit. The terms of index >=4 are pth powers at grade 2d-1. The lower truncations vanish by the same restriction-kernel lemma as CB28, including the unit top row. When 2d>=6 all positive even grades vanish modulo p by CB27–29. This gives the CB39 joint result: X has first surviving grade d-1 for d<=5; hence X,Z are independent modulo p for d=1,2 irrespective of the bottom order, and for d=3,4 if the bottom is primitive. At critical depth five their mod-p directions can coincide; do not conclude saturated joint rank there. The exact even test uses finite root traces, not AP38. Our independent finite checks below overlap the proof now on main.

We also record rational rank for all d at these good primes with primitive bottom. Z is primitive in L_p for d=1,2 by the even-grade calculation and for d>=3 by the bottom primitivity. X is integral. If Z were proportional to X then (38.3) would force scalar valuation d>0, contradicting primitivity. Thus the actual marked rank-two diagram W_p is faithful in this scope. For deeper and exceptional cases without this hypothesis, faithfulness or a unit inverse does not follow. This is consistent with CB39's more general sufficient bound z<d+s.

The diagram comes from the actual two independent extension directions on a labelled Tate chart: take the sum of the two actual extension classes, as an extension with a two-dimensional marked trivial top and the original pure coefficient. This is the same operation as taking both class cocycles, not replacing their local systems by the two rows. On a vertical Tate annulus one may use C13/AP53's modern associated analytic log-prismatic realization under its verified hypotheses. All local calculations above use only the actual finite moments, cusp class, and projected Kummer logarithms. We have no identification of the two-row operation in a genuine global category over all finite places and infinity.

## RA39. A marked two-row saturation retains the primitive grade at only the cyclic cost

Here assume an odd good-normalization active prime p>6 and primitive bottom. Take the graph of the full map with the marked second row,

    G_p = { (W_p(x),beta_p(x)) : x in D_Qp }.

It is a rank-two space in the direct sum of actual cohomology spaces. The graph's integral lattice is the intersection with L_p direct_sum Lambda_(B_p). The two-row projection to U_p direct_sum B_p is an isomorphism rationally by (38.2). Define its two pullback lattices on D_Qp, not on J:

    M_p^graph = { x : W_p(x) in L_p, beta_p(x) in Lambda_(B_p) },
    N_p^rows  = { x : ell_p(x) in Lambda_(U_p), beta_p(x) in Lambda_(B_p) }.

This notation distinguishes the graph from main's global quotient M of CB41. These are intrinsic preimages of independently specified integral images. Let m=d-1 and s=ord_(L_p)X, 0<=s<=m. In the signed basis x_i,x_j, beta_p forces the second coordinate to be integral. Both full classes are integral; the actual top logarithms of X and Y_1 have the same order m in their unit lattice. It follows directly, by subtracting the integral second contribution, that

    M_p^graph = p^-s Z_p x_i direct_sum Z_p x_j,
    N_p^rows  = p^-m Z_p x_i direct_sum Z_p x_j,
    length(N_p^rows / M_p^graph)=m-s.                         (39.1)

The last finite quotient maps injectively to H_p/L_p by W_p: the kernel of this map on N_p^rows is exactly M_p^graph since the beta condition is already satisfied. Its cyclic marked residue is represented by p^-m X, with exact order p^(m-s). If m>s, multiply by p^m and reduce into L_p/pL_p; representatives differing by M_p^graph give the same result since p^m W_p(M_p^graph) is contained in pL_p. On the balanced depth-two family at good primes, m=1 and s=0. The image of the specified generator is the original primitive grade-one residual of CB28, CB32 and CB39. The graph construction retains this residue and the entire rank-two rational diagram rather than silently making the original class integral or making its finite defect disappear.

Thus this secondary operation, which lives at class-space level, has exactly one power of p in its finite relative index at depth two, not the four powers required for the least ordinary stable pure-lattice modification of Sym^4 H_q(1). It does not purport to give an integral morphism extracting p^-m X in the unmodified ordinary lattice. The marked order and cyclic cost agree with A117/AP61's class-dependent calculation on the selected line; our additional structure is the simultaneous independent boundary row and full two-direction graph. The exact index (39.1) must still be charged. If instead the bottom order j_p is positive and the two full classes are primitive independent modulo p (as at d=1,2 at good primes), the graph pullback is the ordinary label lattice, while the two-row pullback has elementary index factors p^m,p^j_p: subtract a unit multiple of x_i from x_j to diagonalize its top row, which has the same order m on both columns. This is an extra, not a cancellation, of the actual bottom order.

CB38–39 use a different and more effective rational quotient K=ker f of B, with f(e_a)=a,f(e_b)=b,f(e_c)=-c. Its primitive marked kernel at a selected odd cusp is H=X-u Z with v_p(u)=d, so its order is exactly s. At depth two the marked kernel retains the grade-one residual while the quotient retains the independent grade-three direction. Our graph keeps the same original full class vectors, and hence allows this marked kernel as well; (39.1) is not a replacement for the good local unit comparison of CB39's different quotient. No assertion of uniform inverse for the deeper CB39 quotient is made. Its exact unresolved wedge order is (39.6) of main. The determinant test below shows why using just the two rows at every prime does not resolve that problem.

## RA40. Exact degree obstruction for the secondary unit-log/bottom determinant

Use the independently specified actual real determinant of D in RA37. For this test only, assume every active C_(p,4) is nonzero; if one vanishes the two-row detector already loses rank at that place. On the indexed rational line Delta_D=det_Q D take the finite unit ball at an active Tate prime to be the preimage by det R_p of the determinant of the actual two row lattices. It is p^-mu_p Z_p delta_D. At inactive primes use the standard indexed determinant lattice Z_p delta_D. The latter is a deliberate test convention, not a new cohomological realization at inactive primes. Give infinity the actual real wedge norm of RA37, which is not imported from the carried CB16 lines. Denote this metrized rational test line by M_rows.

Summing (38.2) yields exactly the following leading degree, with bounded fixed-weight normalization error:

    sum_(active p) mu_p log p
       = log(abc)-log R_* + sum_(active p) j_p log p + O_4(1). (40.1)

Here R_* is the active radical. At odd active primes the corrected d is the contact v_p(n_i); the dyadic correction and inactive dyadic contact are bounded as in AP19/CB37. The change from a_p to 1 is supported at 2. All rational normalization factors in (38.2) are fixed weight factors. These account for the entire bounded error in (40.1). The finite sum is over active primes of the given input, not a uniform assertion about nonvanishing of every local cyclotomic class.

Let h=log c, and relabel a<=b. The real norm is exp(log(a/c)+O(log(2+h))) by RA37. Since the finite lattice factor is the negative of (40.1), the resulting covolume is

    log covol(M_rows)
       = log R_* - log b - 2h - sum_(active p) j_p log p
           + O_4(log(2+h)).                                 (40.2)

In contrast each CB37 selected source J_(4,i), including the original CB16 source, has log covol =log R_*-h+O_4(log(2+h)). For any nonzero rational map phi from that source into M_rows, the signed all-place norm sum is the target log covolume minus the source log covolume, by the product formula. Therefore

    sum_v log^+ ||phi_v^(-1)||
       >= h+log b+sum_(active p) j_p log p-O_4(log(2+h))
       >= 2h-O_4(log(2+h)).                                 (40.3)

This is a linear inverse-cost obstruction **for every rational scalar identification with this specified determinant**, not merely an unfavourable choice of normalization. It is not an obstruction to arbitrary independent relative targets or the one-sided alternative with all independent degree costs in RAG-P1.

For clarity there even exist exact switch-compatible indexed rational maps with small positive forward error in these test metrics. Use signed n_i=f(e_i) in CB38, and set e_i |-> n_i/(abc) delta_D. The three maps strictly implement the CB37 switch on their sources because the coefficient ratios agree with the signed geometric tensors. At an active prime, the carrying lattice in e_i has exponent 1-m_(p,i) plus an error bounded between -2v_p(G_*) and 2v_p(D_k), in the notation of CB37. The map coefficient has valuation m_(p,i)-v_p(abc). The resulting exponent is 1-v_p(abc) plus the same error. Relative to the target exponent -mu_p, the additional bottom order is nonnegative and all other scalar/dyadic differences have total bounded cost. At inactive places the standard target lattice gives only the original bounded-normalization errors and possible bounded dyadic contact. At infinity the ratio of target to source norms of the indicated generators has logarithm -h-log b+O_4(log(2+h)), by (37.1) and CB36–37's real estimate for e_i. Thus the positive forward sum is O_4(log(2+h)) for these indexed test maps. This does not resolve the problem: (40.3) still holds, the target degree has the extra negative linear term, and no global realization functor for (38.1), inactive arithmetic rows, or complete marked Frobenius cost has been established. A bare one-sided norm estimate into this test line with its much lower degree is not an independent lower-bound theorem.

This test differs from the much better common arithmetic class quotient now on main: CB38 and CB41 retain a prescribed kernel K and the *actual* finite-real indexed quotient (with original global cohomology lattices), not the determinant of the two local rows with the present independent row lattices. CB41 attains the logarithmic two-sided source comparison at weight four and retains the original deficit; (40.3) does not contradict it. Rather it rules out replacing that target by this simpler boundary determinant and treating the lost arithmetic data as harmless. No target norm was transported from CB16 in (40.2).

## RA41. Joint rank-30 affine descent of the actual odd/even secondary moments

We now relate the new CB39 rank-two channel diagram to E05's finite affine descent rather than merely compare its indexed real metrics.

Use RA29's actual annular family B_D x U_A at a good-normalization odd prime p>=7 (D in the subscript now denotes the annular depth parameter, not the rational difference plane). Let X(t),Z(t) be the actual channel combinations above on the chosen oriented chart. They are defined from the full AP42a finite traces, including the common cyclotomic term. Use precisely RA16/22's fifth-difference construction on each, with nodes m=-2,...,3 and coefficients c_m=(-1)^(3-m) binom(5,m+2), parameters t_m=t u^m, and the same common-bottom Kummer coefficient T=Sym^4 H(1), rank 15. Denote the two actual secondary classes S_X,S_Z, with their actual maps from the endpoint coefficients. Their restriction to the diagonal u=1 is zero as an integral class by the same polynomial-degree argument as RA29; the common bottom term cancels, and remains in the retained endpoint marking. Normalize their cocycles s_X,s_Z to vanish on the section as in RA29. Both factor through the simultaneous affine map on the relative fundamental group

    N -> Z_p semidirect (T direct_sum T),
    n |-> (c(n),s_X(n),s_Z(n)).

The pure c and action U(c) are those of RA29. The product law is (c,v)(c',v')=(c+c',v+U(c)v'), with the same pure action on both translations. It is the actual cocycle product, not an additive identification of scalar geometric switches. Hence reduction modulo p^r yields a compatible arithmetic group quotient over the first-leg base with order at most p^(31r). One can append all the original marked endpoints, both nonselected boundary rows and the labelled triple-curvature diagram of RA31; we do not identify them merely by this bound.

**Joint translation theorem.** On the same N_0=ker(c|N), the closed image I_(X,Z) of the pair of translations in T direct_sum T has full rational rank 30. It satisfies

    v_p[T direct_sum T : I_(X,Z)] <= 45D+110A-70.              (41.1)

In particular this simultaneous diagram is not two copies of a single secondary class linked by a fixed scalar.

Proof: use the actual elements n(t,u)n(t',u)^(-1) in N_0 of RA30, obtained from a common arithmetic g in ker chi evaluating primitive unit Kummer classes by log/log(1+p). The same elements can be used for both cocycles. Their top translation in coordinate e_0^(4-j)e_r^j, 0<=j<=4, is the difference of the two actual top moment log expressions divided by log(1+p); the arithmetic base-section subtraction gives no other top term, by the normalized cocycle construction. This is independent of choices of geometric paths for those top evaluations as in RA30.

Let t'=p^(D+1), and take t_1=p^D,t_2=2p^D at the same first-leg annulus. Take u=1+p^A v, v=1,...,5. Write w_X(t),w_Z(t) for their projected Kummer logarithms. By the actual formulas in RA38/CB39 their first terms are lambda_1 t, lambda_2 t² respectively, with lambda_1,lambda_2 p-units; later terms of w_X have index at least 3 and later terms of w_Z index at least 4. In either case all coefficients after multiplying the coefficient of index n by n are integral at good primes. Put

    P_j(z)=binom(4,j)(z partial_z)^j[z^-2 (z-1)^5],
    b_j=binom(4,j)*5!/(5-j)! .

Then P_j(z) has order 5-j at 1 and leading coefficient b_j, a unit for p>=7. For every n>=1, the normalized term P_j(u^n)/n has order >=(5-j)A+(4-j)v_p(n) by the odd-prime lifting-the-exponent lemma. Thus all higher series terms are strictly deeper than the indicated first term in the differences at t_l and t'. After dividing by log(1+p), scale row (n,j), n=1,2, by p^[-nD-A(5-j)+1]. For the ten actual top translation vectors (t_l,v), the resulting reduction has entries

    lambda_n b_j n^(5-j) l^n v^(5-j),    l=1,2, v=1,...,5.

Here lambda_n denotes the leading coefficient of t^n, so no additional factor 1/n occurs in this expression. Up to nonzero row scalars this is the tensor product of [[1,2],[1,4]] with the five-by-five Vandermonde-with-column-factor matrix (v^(5-j)). Both determinants are units. Consequently the projection of the closed joint translation module to the two top spaces contains the direct sum of the specified scaled lattices: the matrix after row scaling is integral with unit determinant, so its actual ten columns span them over Z_p.

The joint module is Gamma-stable, because the translations on N_0 conjugate by the pure action as in RA29. Apply the integral cyclotomic grade-zero projector of RA30 simultaneously, then the actual relative shear with c(n) of valuation A-1, and the grade-l projector. For n=1,2 and every pair l,j with l+j<=4, we obtain the lattice generator of the corresponding pure monomial a^l e_0^(4-j-l)e_r^j, in its own copy, at exponent

    nD+A(5-j)-1-l.

Indeed apply the shear to the top monomial of exponent j+l and select degree l; the binomial coefficient is a unit and adds l(A-1) to the top exponent. All displayed exponents are nonnegative. They give 30 independent generators in the joint lattice; their exponent sum is [15(D-1)+55A-20]+[15(2D-1)+55A-20], proving (41.1). No higher filtered comparison, actual computation of pi_1, or equality of the upper index bound is asserted.

**Limitations for CB38.** First, a fixed nonzero rational linear combination of the two secondary cocycles (for instance the combination corresponding to the marked relation H=X-uZ for a frozen rational triple, with coefficients held constant over this annulus) has full rank-15 translation image after rationalization: apply the corresponding projection to the rank-30 image. Thus a linear quotient of the common coefficient applied in both copies cannot kill the entire relation cocycle on this annular family without killing all translations, including the wanted direction. This is a family-level statement for constant combinations, not a statement that the image at a single arithmetic point has rank 15. Over a varying family the coefficients of CB38's f depend on the varying homogeneous coordinates, so its kernel is not a horizontal constant line in the trivially marked channel local system on the whole connected annulus. A genuinely nonconstant arithmetic correspondence could behave differently.

There is also a pure coefficient obstruction to interpreting the rank-two class quotient as a small linear quotient of T itself retaining the shared bottom. On the section, the first Kummer representation supplies a nonzero shear in the e_0 direction on the cyclotomic kernel: its nonzero valuation Kummer class restricts nontrivially there after rationalization, by inflation-restriction and the central-element argument of RA30. The relative pure image supplies the independent e_r shear. Invariance under the shear subgroups implies invariance under the nilpotent derivations a partial_(e_0), a partial_(e_r) (finite polynomial interpolation on powers of a nonzero shear over Q_p). A cyclotomic element gives projectors onto the distinct bottom-degree eigenspaces, after a rational change of top lifts as in RA30. Any nonzero invariant subspace of T_Qp therefore contains the one-dimensional last bottom line: take a nonzero homogeneous component, then apply the appropriate mixed derivative of total degree equal to its remaining top degree, selecting a nonzero coefficient. Consequently any equivariant quotient of T retaining that bottom injectively must have zero kernel. In particular no rank-one or rank-two coefficient quotient can implement CB38 while preserving this bottom. This does not obstruct the actual CB38 quotient of spaces of extension classes, nor a genuinely derived operation, but explains why the full joint affine data and curvature cannot be declared to descend linearly to it. A construction must keep the marked kernel in a larger diagram or use a new nonlinear/derived comparison. The radius-dependent integral cost of RA30 and the joint index bound (41.1) also cannot be suppressed by choosing a new formal norm.

## RA42. Quotient-level actual powering transport and its nonzero marked defect

Consider (38.1) at a good-normalization odd prime with nonzero bottom. The actual pure Kummer powering map from H_(q^p) to H_q has top p and bottom identity; hence on Sym^4 its top multiplier is p^4 and its bottom multiplier is 1 (RA33). The marked cusp boundary row is unchanged. The two-row maps therefore determine the following canonical label-space transport between the two chart values:

    F_t=R_t^-1 diag(p^4,1) R_(t^p).                          (42.1)

Here the same row targets are used at t and t^p, and the second row uses the actual same normalized cyclotomic class. This is an actual arithmetic quotient-level intertwiner, with strict composition for repeated powers. In the independent two-row pullback lattices N^rows it is the displayed diagonal, integral with inverse cost 4 log p and determinant valuation 4. In the rational label determinant basis its determinant has valuation

    4+(p-1)d,

since the selected log depth is d and that at t^p is pd. Thus the source-coordinate pure transport factor is present and must be charged; it is not the complete horizontal Frobenius of AP36/A90. There is no uniform sublinear all-place bound from the fixed factor p^4 alone.

**Full-class defect.** At d=1,2 use the signed local basis x_i,x_j of RA38 with Y_1 isolated-minus-moving plus. Formula (42.1) gives

    F_t(x_i)=A x_i,  F_t(x_j)=x_j+b x_i,
    b=(p^4 ell_(t^p)(x_j)-ell_t(x_j))/ell_t(x_i)

where the quotient in the last expression is computed via the actual log identification of the unit line. Since the actual odd/even first logarithms have orders d and 2d, b is integral and b=1/2 mod p. If the opposite moving label is used the sign changes accordingly. Under the actual unmodified pure powering map P_* on integral cohomology the mod-p image of W_(t^p)(x_j) is the bottom constant C_0: at source depth pd>=7 the full positive-order part vanishes modulo p by CB28, and the bottom map is identity. Meanwhile W_t(F_t x_j)=Y_1+bX reduces to Z. Their difference has zero projected top by construction and zero marked cusp row. But its reduction is minus the positive even part of Z, whose first nonzero truncated grade is exactly 2d-1 (1 or 3), by RA38/CB39. In particular the quotient transport (42.1) does not intertwine the full marked arithmetic graph, even in this shallow saturated range. This is a new powering defect; C14/AP62 gives the complementary primitive defect for a CB37 geometric channel switch at the same curve. Both are constraints on a genuine higher relative operation. CB32/CB35/RA32–33's actual pure-lattice carrying and Frobenius determinants remain separate costs. No full horizontal Frobenius intertwiner is obtained.

## RA43. From the finite root bridge to the completed proper logarithmic complex

This comparison is independent of the two-row determinant obstruction. Use the actual A104/A115 model in residue characteristic 2. Let B=O_L, where L is the finite good field; let A_n be its finite flat division algebra, with actual theta value theta=theta_n, and Y the proper smooth elliptic product (E^vee)^4 over B. At division and coefficient level n, put M=2^n. We also allow an independently fixed coefficient level 2^r in the continuity argument. Use the free chart N -> A_n sending 1 to theta. The chart is saturated in the sense required for the free-chart saturated descent theorem; the monoid is free and the affine p-complete algebras are p-quasisyntomic (finite flat lci for the actual division algebra, then smooth base change). Do not assume the division algebra is normal or regular. Use the actual original model, not only its normalized factors.

In cosimplicial degree j let the finite saturated root action-groupoid algebra be

    R_(ell,j)=A_n[X,epsilon_1,...,epsilon_j]/
       (X^(2^ell)-theta,epsilon_1^(2^ell)-1,...,epsilon_j^(2^ell)-1).

The cofaces use the actual ratios of roots, as in RA34/AP60. Outside the theta-unit locus this is a saturated log root nerve, not an ordinary etale Cech cover. Each term is finite free over B; the transition maps from ell to ell+1 send each root/ratio to its square. Write R_(infty,j)=colim_ell R_(ell,j). These terms are 2-torsion-free. Their derived 2-adic completions coincide with ordinary 2-adic completion and have the same reductions modulo 2^r. The completed cosimplicial algebra is precisely the saturated perfected free-chart root algebra, whose monoid in degree j is N[1/2] direct_sum (Z[1/2]/Z)^j. In particular the ratio coordinates are actual units in the nerve, with no division by a nonunit X in an ordinary ring.

**Completed comparison theorem (proper product and this free chart).** Write S_r(X)=R Gamma_syn(X,Z/2^r(5)) for the ordinary algebraic syntomic complex of a scheme, and write Lhat_(n,r) for R Gamma_logsyn of the formal completion of Y_(A_n) with the indicated free chart and coefficients Z/2^r(5), in the log-syntomic convention of RA26. There is a natural equivalence of complexes

    Lhat_(n,r) ~= colim_ell Tot_j S_r(Y_(R_(ell,j))).          (43.1)

Proof, including the limit and properness conditions:

1. By Park–Østvær's free saturated chart descent (arXiv:2512.02886v1, Prop. 3.5, definition preceding Prop. 3.6, Prop. 3.6), the Nygaard-filtered completed prismatic object is the totalization on the completed saturated root terms. The syntomic Frobenius fiber is compatible with this limit, and reduction modulo 2^r commutes with the limit (the coefficient reduction is a finite dualizable complex over Z_2). Use the ordinary formal syntomic convention on each root term. The theorem applies on p-complete affine opens; Zariski descent on Y gives the asserted totalization of global formal complexes. The affine hypotheses hold for the original lci ring and smooth opens as stated above. No general proper log-étale transfer is used.

2. Ordinary finite coefficient syntomic cohomology on affines is continuous in filtered colimits of rings (Bhatt–Lurie Cor. 8.4.11, as stated explicitly by Bhatt–Mathew, published article footnote 1). The product Y is quasi-compact and separated over B. A finite affine cover with affine finite intersections computes its Zariski descent diagram; by the same continuity, or by finite Mayer–Vietoris, S_r(Y_(R_(infty,j))) is the filtered colimit of the finite-stage algebraic complexes. For this step it is enough to use Zariski descent of ordinary algebraic syntomic complexes, not fpqc descent of the completed root nerve.

3. The pair (R_(ell,j),2R_(ell,j)) is henselian, since the finite algebra is 2-adically complete. The filtered-colimit pair is henselian (Stacks, Lemma 15.11.13, tag 0FWT). For any proper morphism to the spectrum of such a henselian pair, global sections of a bounded-below complex with torsion étale cohomology sheaves are unchanged by restriction to the closed subscheme of the pair: apply proper base change to the higher direct-image sheaves (Stacks, Theorem 59.91.11, tag 095T) and Gabber's theorem for henselian pairs (Theorem 59.82.7, tag 09Z8), then the bounded-below truncation argument. Apply this to the proper product over R_(infty,j) and its ordinary algebraic syntomic sheaf. By Bhatt–Mathew, Example 1.4, its pullback to the closed fibre is precisely the formal syntomic sheaf on the completion, whose étale site is that of the special fibre. Thus the term at the completed root ring is identified with the algebraic complex at the uncompleted filtered colimit. This step uses properness of this actual elliptic product. It is not a statement that formal completion is an equivalence on arbitrary nonproper algebraic schemes.

4. Bhatt–Mathew state the sheaf amplitude [0,i] of the finite coefficient ordinary syntomic sheaf for weight i>=0 (immediately preceding Thm. 1.8). Hence each global finite-stage cosimplicial term is cohomologically >=0, uniformly in the stages. For such a diagram, in each fixed degree the partial-totalization tower stabilizes on cohomology, since the successive normalized degree-j fibers have cohomological lower bound j. This allows filtered colimits to commute with the totalization: use a finite partial totalization sufficiently far out for each degree, commute the filtered colimit with its finite limits, and pass degree by degree. Combining the preceding equivalences proves (43.1), naturally in the specified chart and coefficient reductions.

In the generic fibre each finite root nerve is the genuine finite etale Cech nerve of the root cover, because theta is invertible there and the characteristic is zero. Ordinary syntomic restriction equals the usual etale twist by Bhatt–Mathew Example 1.2. Descent thus gives at every finite stage the same canonical generic target

    G_(n,r)=R Gamma_et(Y_(A_n[1/2]),mu_(2^r)^otimes 5).

The maps to it are compatible with the stage transition. By (43.1) we obtain a **canonical generic restriction from the entire completed logarithmic complex** Lhat_(n,r) to G_(n,r). RA34 constructed a marked comparison through individual finite-root-stage representatives; this removes the need to choose such a representative to define the generic map. It does not assert that restriction is injective on the original nonnormal log complex.

**Normalized companion and exact admissible transfer.** Put C_(n,r)=prod_i S_r(Y_i) for the actual normalized factors B_i and their proper products Y_i of A115. The ordinary map C_(n,r)->G_(n,r) induces an isomorphism in cohomology degrees <5 and an injection in degree 5 by the stable-degree sheaf comparison (Bhatt–Mathew Thm. 1.8), since each Y_i is regular, flat over Z and p-torsion-free. The cofiber in sheaves is cohomologically >=5, and global sections preserve this lower bound. On the particular full weighted theta class the ordinary companion exists by A115's residue argument. Define

    P_(n,r) = fib(Lhat_(n,r) direct_sum C_(n,r) -> G_(n,r)),

with the difference of the two actual generic maps. By surjectivity of H^4(C_(n,r)) onto H^4(G_(n,r)) and injectivity in degree five, H^5(P_(n,r)) identifies canonically with the subgroup of H^5(Lhat_(n,r)) whose generic image belongs to im H^5(C_(n,r)). It supplies a unique normalized ordinary companion for every such admissible class. The criterion on the generic image is the stable-degree normalized residue-zero condition of A115. In particular it applies to the actual weighted class of RA26, formed from the root-ratio Kummer cocycle and the genuine four Poincare coefficient classes. Under (43.1) that class has its original finite-stage representatives; no change of generic class is made. Applying the normalized trace of A116 to the companion gives an actual transfer for the entire indicated admissible subgroup of the completed complex. This extends the specified-input comparison of RA34/A122; classes in the generic kernel map to zero. It is not an unqualified nonnormal log-prismatic pushforward.

**Comparison with AP60 and compatibility.** C14/AP60 proves equality of the weighted input and normalized ordinary lift on the actual normalized finite root nerves in stable degree. There is now a canonical map from Lhat_(n,r), via (43.1), to the filtered colimit of the normalized finite-root totalizations. By AP60 the generic map of this latter object is injective on H^5 (termwise cofiber bounds, totalization, then filtered colimits); the equality for the marked class persists there. If expressed using the completed normalized term algebras, the same continuity/proper-henselian argument applies: the normalized finite terms are finite products of complete DVRs, their colimit pair is henselian, and properness and the uniform syntomic lower bound are unchanged. This supplies a comparison to that **refinement**, not a claim that the normalized nerves compute the original nonnormal log-syntomic complex. Equality in the original group, or faithfulness for its higher filtered sheaf, is not inferred.

The transferred marked classes are the same complete moments as A115–116/A122; reduction and norm-compatible division transitions follow by the actual generic norm identity and uniqueness of the normalized lifts and trace. In particular this includes the nonunit contribution without a division-level denominator. Division transitions are norm identities of the marked classes, not necessarily pullback maps of arbitrary varying theta charts, so no additional cochain-level tower trace is claimed. On the fixed proper good-field product Y_B, the ordinary groups H^4_syn(Y_B,Z/2^n(5)) identify with H^4_et(Y_L,mu_(2^n)^otimes5) by the degree range of Thm. 1.8. The latter groups are finite, by finiteness of geometric proper smooth finite-coefficient cohomology and local-field finite-module Galois cohomology. Thus the inverse system is Mittag–Leffler and its first derived limit vanishes. The Milnor sequence gives a **unique continuous degree-five class** on the fixed target lifting the actual coherent transferred finite-level sequence. The same applies to the integral tensor-degree-one group projector of A116 with compatible reductions. This removes a possible lim^1 ambiguity on this specified fixed target. A120–121 supply the actual first elliptic logarithm coefficient over the good field and the actual rational fixed-fibre higher filtered comparison of the normalized transferred class, with their stated source hypotheses. We have not proved the full horizontal integral filtered comparison on the original nonnormal model, nor its AP47-dependent vertical formulas.

**Uniform support test and remaining gap.** RA35 gives the exact B-length 24 ord_B(z_P)<=24e of A_n/(theta) on the nonunit origin component and annihilation by 2^24, independent of division level. At root stage degree zero the closed root-zero ring is R_(ell,0)/(X)=A_n/(theta). In nerve degree j the corresponding ring is obtained by adjoining the j ratio-group coordinates; it is annihilated by 2^24, though its module rank can grow as (2^ell)^j. The theta-unit components have ordinary torsor descent. Thus the actual nonunit log support is uniformly bounded in this precise coefficient sense; the original division ring has the separate normalization-conductor estimate of RA35, which can grow with n. Neither the support-length bound nor the annihilation on each such ring is a proof of a uniform cohomological bound for the full generic kernel (root inertia and normalization can introduce additional effects), or of equality of filtered coefficient crystals. We do not use it as one. The new result is the canonical completed generic map, exact stable-degree comparison through the normalized admissible domain, and unique coherent transferred class. The higher integral horizontal realization and original-model Frobenius-pullback compatibility remain open.

### Sources and verification scope

Source conditions checked for the new continuity argument: Park–Østvær, arXiv:2512.02886v1, section 3, Propositions 3.5–3.6 (free saturated chart, log quasi-syntomic and Nygaard-filtered saturated descent); Bhatt–Mathew, *Syntomic complexes and p-adic étale Tate twists*, DOI 10.1017/fmp.2022.21, published article Examples 1.2, 1.4, 1.5, statement preceding Thm.1.8 and footnote 1 on affine filtered-colimit continuity (Bhatt–Lurie Cor. 8.4.11), Thm.1.8 on regular flat schemes. Stacks Project tags 0FWT (henselian pairs under filtered colimits), 095T (proper base change), 09Z8 (Gabber, Theorem 59.82.7). These source statements were checked in the published HTML. All weight normalizations of the actual elliptic moment, A115–116's normalized trace, A120–121's rational fixed-fibre comparison, C13/AP53 and C14/AP60 remain pinned inputs, not blanket independently reviewed certifications.

The exact BigInt ECMAScript checker was run in the tool environment, not claimed executed in local Node. [check_e06.js](check_e06.js), blob 069928f1d93e7a32c9b9eaf7287b6489fb2d3c05, contains the executed tests: parity/distribution coefficient checks 1900, even weighted unit tests 64 (actual truncated cyclotomic algebra model, using the packed polynomial algorithm adapted from main's CB27 checker), certified real interval inequalities at specified rational Y values 18, real two-coordinate determinant checks at 12 such values, marked index/order checks 273, top-series/powering coefficient checks 60, root-chart elementary arithmetic checks 124, plus joint monomial leading congruences 1000, joint modular rank checks 20, joint index checks 100. Total 3571 counted assertions. The real analytic proof is uniform, and these interval tests are spot checks of it; main CB40 separately supplies an exhaustive interval certificate for the stronger rank-three theorem. The script has not computed actual Galois groups, prismatic/syntomic cohomology, or proved a comparison functor. No Lean check. Mathematical arguments above establish the stated scope; independent review pending.

## RAG-P1 assessment

**NOT SATISFIED.** There is genuine further relative monodromy and completed transfer progress. The two-row finite test and actual independent real difference determinant give a marked secondary operation with exactly controlled cyclic residual at shallow good primes, but its degree obstruction is linear in the wrong direction for a uniform two-sided comparison. Main CB38–41 now provide the better indexed class quotient and two-sided source comparison. Our joint rank-30 affine calculation explains why simply imposing its marked relation on the pure coefficient translations will not implement that quotient; a genuine relative or derived arithmetic operation remains necessary. The quotient-level powering map has a nonzero primitive full-class defect. Neither the bounded forward indexed comparison nor the completed stable-degree transfer supplies the missing common higher filtered arithmetic target with independent lower-bound content, the actual all-place cost including Frobenius and wild integral comparisons, or AP47 closure. D retains the independent lower-bound task. AP4 was not attempted.

### Concurrent A24 interface (read before publication)

A advanced to 0165a111eb497fc58d74cbfd8ce71a058500d21f (CP-A24) during preparation of this checkpoint. A125 constructs the genuine smooth theta-unit family transfer with its semiabelian logarithm coefficient, and distinguishes that open from the nonunit boundary; RA43's proper-product completion argument must not be extrapolated to that nonproper family. A126 proves the modern de Rham connection and differential identity on small closed disks, and A127 reduces AP47 to a single-circle rigid interpolation problem via distribution. They do not prove that interpolation. A128–129 implement higher prime-power tests with a finite joint-order criterion for CB39 at their stated inputs; they do not prove a uniform joint inverse bound. These concurrent results sharpen the next C/A/E interface and do not alter the determinant obstruction or the affine theorem. No AP47 closure is inferred.
