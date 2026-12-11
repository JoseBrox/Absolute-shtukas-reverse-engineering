# CP-A37 — four Frobenius tests, relative shifted channels, and factor-sensitive truncation

**Task and pins.** A-030 (also A-025–029), main CP-073 b57c608305040fe2c1dbb6f6c6b813cad05e537b; start A36 2a815ce5fe19f444e02ca284b6c149ba084ec9bb. Claimed on issue #10 (comment 7605410910). Retain A210–213, main CB93–96, AKS14–17, the actual two Frobenius endpoints, ideal, unit correction, phase and cup constraints. No promotion of AP4, GP, RAG-P1 or ULS-P1. This checkpoint does not construct the missing global F6 cocycle or solve the independent degree inequality.

## A214. Reduce BOTH scalar parities to four explicit good-prime Frobenii

Use the actual E_(96/215), S={2,3,5,7,17,43,infty}, L=(Sym^4 T_2 E)^*, T=L^*(1), F_n=H^1(G_Q,S,L/2^n), K=H^1(G_Q,S,L). Write lambda=96/215, mu=1-lambda=119/215, with squareclasses 1290,25585. Use CB72's fixed marked basis x,y and dual e_j to m_j=x^(4-j)y^j. Galois acts on L by D(g)=Sym^4(g_E^(-1))^t. The mod-four marked elliptic image has first derivative (chi_-1,chi_mu; chi_lambda,0), as in CB72. The local top and bottom at 2 reduce respectively to x,y, with t/2=5 mod 8 (CB76). A210 and A211 give free rank two, residual plane c3=(1,-714), c4=(-510,1) modulo torsion, and the basis y1,y0 with eta(y1)=4, eta(y0)=0. Thus H'(y1)=4a, H'(y0)=8b, Z'(y1)=8c, Z'(y0)=8d, with a odd. The exact two-zero Z-ideal is zero if b != 0, and 16d Z_2 if b=0. Our purpose is the actual b mod 2 and d mod 2, not a rank inference.

### Torsion shift and a legitimate division of the local cocycle

Start with any actual integral cocycle with residual c3, or an F6 representative of c3 for the b test, or F7 for both tests. Add the two *integral torsion cocycles* (D(g)-1)e_3/2 and (D(g)-1)e_4/2. Their residuals are (1,-1) and (1,lambda), respectively. The shifted representative Y has exact residual e_3 chi_mu, because (-714)(-1)1290 and 25585 have the same squareclass. It has not been divided globally. A184's unique mod-eight triple for c3 is (1,1,-714); CB79's torsion character formula gives the shifted pure projections
    <Y,x^4> = 0 mod 8,
    <Y,y^4> = 4 chi_mu mod 8,
    <Y,(x+y)^4> = 0 mod 8.
These are pointwise cochain identities (the three projections are invariant mod eight). Integral torsion has zero pairing with all integral marked primal rows, also on reduction at any finite precision.

At 2, mu is a square: mu=1 mod 32. Hence Y is pointwise even on the actual local group. The divided cochain V=Y|G_2/2 is a genuine local cocycle (mod eight suffices, obtained from Y mod sixteen). This is not a division of a merely rationally saturated class. The three pure evaluations of V are zero mod four, hence its even-index residual coordinates vanish (use the middle coefficient 6 of (x+y)^4). Its odd residual coordinates are quadratic characters. We may therefore apply the *local calculation* in CB76, not the global F4 hypothesis: its displayed formula follows from the actual local marked representatives and requires precisely odd residual and four-divisible pure projections. Mod-eight fourth powers depend only on the mod-two elliptic vector, so the global marked lift and the actual local Tate lift have identical pure projections at this precision. The residual odd coordinates agree as well. The first local Tate frame is used; no unmarked choice of sign of the nome.

Define the four local character bits A,B,C,D by the projections of V divided by four for the three fourth powers (A,B,C), and the residual of its e1 coordinate (D). Then
    eta(Y)/8 = (A,10)_2+(D,10)_2 mod 2,
    H'(Y)/8 = (A,-1)_2+(C,-5)_2 mod 2,
    Z'(Y)/8 = (B,2)_2 mod 2.
Here and below parentheses are additive Hilbert symbols. The eta term with D is the actual reference cocycle term 4 c_t^2 x^3 y in CB76; it cannot be discarded. These are computations of the marks on Y, since pairing Y is twice pairing V. In particular b mod 2 equals (A,-10)_2+(C,-5)_2+(D,10)_2. A211 makes this difference canonical for any F6 lift of c3. For d mod 2, one may use any F7 lift: A184 gives Z'/4 mod 2 = c1+c2 on I5 modulo torsion, and A210 gives its vanishing on I6. Differences between F7 lifts with the same residual come from coefficient inclusion 2F6, so their Z' differences vanish mod 16. For an integral representative of c3, replacing it by a representative with eta=0 changes it by an even multiple of y1 (and torsion), so Z' mod 16 and H'-eta mod 16 are unchanged. This establishes that the two parities indeed belong to A211's primitive kernel direction.

### Global descent of the divided projections, including the nonabelian sign

For the global Y define binary functions
    a(g)=Y_0(g)/8 mod 2,
    b_*(g)=(Y_4(g)-4 chi_mu(g))/8 mod 2,
    delta(g)=Y_1(g)/2 mod 2,
    r(g)=<Y(g),(x+y)^4>/8 mod 2,
where a binary character subtracted in the numerator is represented by 0 or 1. These functions require only Y mod 16. Their integrality follows from the preceding pure projections and residual.

For every matrix of CB72's mod-four image the changes of x^4,y^4,(x+y)^4 under g or g^(-1), modulo 16, are respectively
    8 chi_lambda(g)(m1+m2),
    8 chi_mu(g)(m2+m3),
    8 chi_{-lambda mu}(g)(m1+m3).
Also the coefficient of m3 in g^(-1)m1 is zero mod four. These are direct binomial identities, checked on all 2,048 allowed mod-sixteen elliptic matrices in the companion computation. Since Y mod two is e3 chi_mu, the cocycle identity shows:
- a and delta are honest additive characters (the corresponding correction terms vanish at the required precision).
- b_* is an honest character: the correction to Y_4(gh) is 8 chi_mu(g)chi_mu(h); the carry when subtracting 4 chi_mu(gh) contributes another 8 chi_mu(g)chi_mu(h), so the two cancel mod sixteen.
- r has precisely the defect r(gh)-r(g)-r(h)=chi_{-lambda mu}(g)chi_mu(h). Dropping this defect would change the marked digit.

There is an actual norm torsor resolving the last defect. Let s^2=mu, alpha=s(1+s), alpha'=(-s)(1-s); alpha alpha'=-lambda mu. Both are S-units over Q(s): outside S the three factors s,1+s,1-s are units, because (1+s)(1-s)=lambda. Choose square roots u of alpha and v of alpha'. Define r0(g) by g(u)=(-1)^r0(g) u_{chi_mu(g)}, where u_0=u and u_1=v. The signs on u and v sum to chi_{-lambda mu}(g), because (uv)^2=-lambda mu. Thus r0 has exactly the defect of r. These root extensions are unramified outside S, so r-r0 is a genuine global quadratic character, not a freely assigned phase.

Let A_*,B_*,D_*,R_* in U=<-1,2,3,5,7,17,43> denote the rational squareclasses of a,b_*,delta,r-r0. On G_2 the original local characters A,B,D are their restrictions, while C is the restriction of R_* times the local alpha squareclass. Choose the root s congruent to 1 mod four at 2. From 215s^2=119 mod 32 one has s=1 mod 16, so alpha/2=1 mod 8. Therefore alpha has local squareclass 2, and (alpha,-5)_2=1. The other root changes alpha by the squareclass -lambda mu, locally -10, whose Hilbert symbol with -5 is zero. Changes of signs of u,v change r0 by at most chi_mu, trivial at 2. Integral global coboundaries also have zero contribution: a changes by a multiple of chi_lambda, delta by a combination of chi_mu,chi_-1,chi_lambda, b_* by a multiple of chi_mu, and r by a multiple of chi_{-lambda mu}. The relevant Hilbert symbols (10,-10),(-1,10),(10,10),(-10,-5) vanish at 2, as does every pairing with the locally trivial mu. Thus the four character tests are independent of these choices.

We obtain the exact finite reductions
    b mod 2 = 1+(A_*,-10)_2+(R_*,-5)_2+(D_*,10)_2,
    d mod 2 = (B_*,2)_2.
The first requires an F6 lift, the second is canonical already on F7. This bypasses CB95's affine-mod16 obstruction for the marked moment: we use its actual lower-precision formula after a justified division of the *dual* cocycle. It does NOT bypass the need for a genuine global lift. No primitive class through the excluded rational-radical quotient is asserted.

### Four explicit good Frobenii

On the seven generators of U in the listed order the four Hilbert functionals for -10,-5,10,2 have binary rows
    1101100, 1110101, 0111001, 0011001.
Their Legendre-symbol rows are realized by the good primes 1667,1171,1997,137, respectively. All four primes split mu. At 1171 the two roots s mod p are 402 and 769; alpha residues 408 and 775 are both squares. Thus r0(Frob_1171)=0 for either place over p. In particular the following formula does not require constructing the norm torsor numerically in a larger field:
    b mod 2 = 1 + Y_0(Frob_1667)/8
                + <Y(Frob_1171),(x+y)^4>/8
                + Y_1(Frob_1997)/2 mod 2;
    d mod 2 = Y_4(Frob_137)/8 mod 2.
Frobenius is arithmetic; inverse conventions give the same binary character values at these primes. These are values of the adjusted actual global cocycle, in the fixed marked basis. Each divided projection appearing is independent of the conjugate Frobenius choice by the character and norm-torsor argument. The constant 1 in the first equation is essential. The four tests are an alternative to the primal Frobenius at 3 of CB95; the two b tests must agree by duality. There is no computed value of either displayed sum. If b mod 2=1 the exact ideal is zero. If b mod 2=0 and d mod 2=1 one still needs the exact vanishing of b to conclude ideal 16 Z_2; finite parity does not establish exact zero. Use A211's minimal lag seven for higher digits.

The checker verifies the matrix derivatives and torsion shifts, dyadic root and Hilbert calculations, exact prime signatures and the norm-torsor Frobenius at 1171. It does not construct Y or infer its values from abstract group dimensions.

## A215. Nonzero relative shifted coupling spaces for the actual lifted coefficients

This is a new rational channel beyond A212's ordinary linear no-go, with a sharp warning about local content. It is not the pre-dlog marked theta-support comparison requested by A-030.

For each of the twelve actual FL13 lifts E' in A212 take V=Sym^4 V_2(E)(1), W=Sym^4 V_2(E')(1), and M=Hom_Q2(V,W), with the true arithmetic actions. Let S' contain 2,infty and the bad primes of E and E', with no unnecessary odd good-good places. Both curves are rational Legendre models up to the stated cusp permutation and possible quadratic twist; the even symmetric power kills the latter. At an odd prime these models either have good reduction (lambda and 1-lambda units) or potentially multiplicative reduction (one of the three cusps). A212 gives a new bad prime for W outside S at which V is good. Its proof gives H^0(G_Q,S',M)=0.

The standard global rational Euler-Poincare identity over Q with 2 and infinity included, in the conventions of CB63, is h^0-h^1+h^2=-dim M^-. Complex conjugation has eigenspace dimensions 2 and 3 on each weight-four twisted elliptic symmetric power; hence dim M^-=2*3+3*2=12. Consequently
    dim H^1(G_Q,S',M) = 12 + dim H^2(G_Q,S',M) >= 12.
This is Ext^1(V,W), i.e. genuinely nonzero global shifted maps V -> W[1] on the actual representations, even though no nonzero degree-zero map exists. All dimensions here are rational.

At every odd mixed good/potentially multiplicative place local H^1(Q_p,M)=0. To prove this when V is good and W multiplicative, let alpha_j (j=0,...,4) be the Frobenius eigenvalues of V, complex absolute value p^3. The inertia invariant line of W has arithmetic Frobenius p^5, its inertia coinvariant line p. These statements follow from the actual Tate shear N and the graded powers of Q_2(1); after Sym^4 the quadratic splitting twist disappears. Then M^I has eigenvalues p^5/alpha_j, none equal to 1. On the rational tame H^1(I,M)=M_I(-1), Frobenius has eigenvalues 1/alpha_j, again none equal to 1. Inflation-restriction (and the residue procyclic group) proves rational acyclicity. In the reverse mixed case the corresponding eigenvalues are alpha_j/p and alpha_j/p^6, also different from 1. This reasoning requires only the actual good and Tate coefficients, not a common formal parameter.

At each shared odd multiplicative prime the two rational Tate representations are isomorphic after removing quadratic signs in Sym^4: their Kummer extensions have nonzero valuations, and H^1(Q_p,Q_2(1))=Q_2 by valuation for p!=2. Such an isomorphism need not preserve marks. In a chosen isomorphism M identifies with End(V); the inertia invariants are the polynomials in the single regular nilpotent N of degree <=4. Frobenius conjugates N by p, so on this space eigenvalues are 1,p,...,p^4. Thus H^0 has dimension one, H^2=0 by local duality since the invariants in End(V)(1) would require an eigenvalue p^(-1), and local Euler-Poincare gives H^1 dimension one. In fact its entire rational H^1 is the unramified scalar extension line (the unramified coinvariants already have dimension one). At infinity rational H^1 vanishes.

There are only five original odd bad primes (3,5,7,17,43). All newly bad primes of E' are mixed, and every other odd place in S' contributes dimension at most one. Hence the actual relative space
    ker[ H^1(G_Q,S',Hom(V,W)) -> direct_sum_{p in S', p odd} H^1(Q_p,Hom(V,W)) ]
has dimension at least 7 for EACH actual lift. Equivalently, the image of H^1 of the homotopy fiber of these local restriction maps contains a >=7-dimensional space of genuinely nontrivial global extensions with local nullhomotopies at every odd ramified place. This constructs an ordinary Galois-derived *relative* channel, not a rational formal identification of V and W. The relative triangle is canonical; a particular nonzero extension or nullhomotopy has not been computed. The same argument applies with V,W reversed. The bound is per-lift with its minimal S'; it is not asserted for a larger arbitrary shared set of good-good places.

The limitation is useful: these plain shifted maps have **zero** rational odd mixed local content and at most an unramified scalar at shared odd Tate cusps. They cannot by their mere existence supply the full marked boundary operation, two cups, or primitive elliptic detector. In particular the rational acyclicity at new bad primes does not pay integral support, and the relative shifted Hom construction does not identify either original thick ideal or the FL12 good-field horizontal gauge. A-030's actual pre-dlog marked relative deformation diagram is still needed. This result offers a nonzero ambient derived group in which an enriched construction might live, with explicit restrictions on its possible local trace.

## A216. Relative determinant calibrations without assuming the desired independent inequality

### (a) Exact two-row saturation and remaining quotient line on the original object

On the free integral K the three normalized rows in the A211 basis have evaluation matrix
    [4,0; 4a,8b; 8c,8d],  a odd.
When (b,d) is not (0,0), put m=min(v_2(b),v_2(d)), with v_2(0)=infinity. Its first Smith factor is 4; the three two-minors are 32b,32d,32(ad-2bc). Thus the rank-two image has exact saturation index 2^(5+m), and the torsion of its cokernel is C4 plus C_(2^(3+m)). The quotient by the saturated image is a rank-one free line, with primitive annihilator normal
    2^(-m) (ad-2bc,-d,b).
This is an actual two-mark-rank relative determinant description with the third row retained in its quotient, not a fictitious rank-three determinant. At the original H,Z scales (v_2=3,1) the two-minors have valuations 8+v_2(b),6+v_2(d),9+v_2(ad-2bc). The original index exponent is exactly min(8+v_2(b),6+v_2(d)), since the last cannot decrease that minimum. First Smith factor remains 4. Unit scale factors have no effect on these ideals. If b=d=0 the image has rank one and these two-minor statements are instead vanishing, not finite indices. A214's two parities give an immediate saturation decision m=0 whenever either parity is nonzero. The formulas use only actual original rows and cannot themselves serve as an independent arithmetic metric. In particular no positive global degree is inferred from this local Smith index.

### (b) Local relative cross-Hom Euler determinant at the new bad primes

Use the A215 relative coefficient M and its actual integral Hom lattice M_Z2 from V,W. At a new bad odd p with V good, W potentially multiplicative, its local integral cohomology is finite in degrees one and two, zero in degree zero. Retain the full torsion in inertia coinvariants. The Hochschild-Serre sequences give
    0 -> coker(F-1 | M_Z2^I) -> H^1(Q_p,M_Z2)
      -> ker(F-1 | H^1(I,M_Z2)) -> 0,
    H^2(Q_p,M_Z2)=coker(F-1 | H^1(I,M_Z2)).
Here the pro-two tame generator computes inertia H^1 as coinvariants with the Frobenius factor p^(-1); wild and prime-to-two inertia contribute no higher two-adic cohomology. On the free quotient of inertia H^1, F-1 is rationally invertible by A215. On its finite torsion subgroup, the kernel and cokernel of F-1 have equal cardinalities. Thus those torsion terms cancel in the **signed Euler length**, without asserting they vanish or cancelling an absolute carrying cost. It follows exactly that
    length H^1 - length H^2 = v_2(R_p),
    R_p = det(1-F | M^I)/det(1-F | H^1(I,M))
        = product_j (alpha_j-p^5)/(alpha_j-1).
Here M in the determinants is rational. The ratio is a nonzero rational number determined by the characteristic polynomial of actual good Frobenius of E, independently of any marking choices or Tate contact depth. The last equality uses A215's two eigenvalue lists. It is a genuine local rational determinant of the cross-Hom relative channel. At the real absolute value the Weil bounds give the independent elementary estimate
    |R_p| >= ((p^5-p^3)/(p^3+1))^5
            = p^10 ((1-p^(-2))/(1+p^(-3)))^5.
The reverse cross-Hom direction similarly has ratio product_j (1-alpha_j/p)/(1-alpha_j/p^6). These statements are local Euler-determinant comparisons on the same integral cross-Hom complex and its rationalization, not on the sought logarithmic cotangent line. The real size of a rational ratio is not an independently defined archimedean norm on the coupled geometric determinant; product-formula terms and the A212 support costs remain mandatory. No deduction of the independent global same-object lower bound follows. The useful new calibration is the signed integral local determinant, independent of the detailed integral splitting at the forced new bad primes.

## A217. Factor-sensitive truncated contact estimates on the actual calibrated family

Use CB92/94/96 at main CP-070, with the original precursor h0<=8 z^2, z=kappa H^(1/5)/(log H)^2, and both prescribed calibrations separately. Write rho=log log H, J=ceil(log_2 rho); as in CB96 choose from the surviving calibrated odd prime exponents w after CB94's exclusions. Their number remains >=c N/log H, where N is the number of positions in the prescribed progression and log N comparable to log H. Set u=2^s w, h=u h0~H. We keep the original positive discounted surplus, not an arbitrary uncalibrated family.

Fix a cutoff Y(H)=H^gamma (log H)^a0, with fixed 3/5<=gamma<=8/5, and a0 fixed; at gamma=8/5 take a0<=3. Index the last factors by i=s-j, 0<=i<min(J,s+1), with primitive odd order 2^j w. For possible primes p<=Y in factor j the multiplier t in p=1+2^j t w ranges over
    t <= O(Y h0 2^i/H).
Let
    D_i(H)=floor(H^(8/5-gamma)(log H)^(4-a0) /
                         (rho 2^i(i+1)^2)),
    D_unif(H)=floor(H^(8/5-gamma)(log H)^(4-a0) / rho^2),
    C_i(H)=max(D_i(H),D_unif(H)).
The assertion is that one can select the SAME surviving exponent w such that the sum of contact truncated at C_i in the last factors up to Y, plus the full mass of the earlier factors and w-free orders, is O(h/loglog h) (for p>z). In particular all CB94 full-contact exclusions and the CB96 uniform truncation at this cutoff are retained. For a fixed final index i, D_i gains a factor of order rho/[2^i(i+1)^2] over the uniform truncation. No assertion for infinitely many cutoff choices with one single exponent is needed; gamma,a0 are fixed before selection.

Proof: sum the uniform CB92 two-form upper-bound sieve over the possible multipliers for each factor. Its singular-factor mean is bounded and insensitive to the power of two, so total prime incidences over candidates are <= const T_i (N/(log N)^2 + N^(4/5)), with T_i<= const Y h0 2^i/H; if the cutoff for t is below one there is no contribution. Restricting to survivors and dividing by their lower-bound count gives mean <= const T_i/log H (the uniform error is absorbed as N tends to infinity). Weight these incidences by C_i log Y. The sum of their means is bounded by
    const (Y h0/H) (log Y/log H) sum_i 2^i C_i
    <= const (Y h0/H) H^(8/5-gamma)(log H)^(4-a0)/rho
    <= const H/rho,
because sum (i+1)^(-2) converges and 2^J=O(rho), and h0<=8 kappa^2 H^(2/5)/(log H)^4. Nonnegative averaging selects one w with this bound. Actual contacts truncated at C_i are bounded by these weighted incidences; we have not counted a prime form as an actual divisor. CB90's earlier-factor full mass is O(H/2^J), A209's w-free orders are negligible at the H/rho scale, and LTE adds at most log u. For p>z the endpoints are smooth and d'_p equals the actual v_p(abc). The cutoff and depths are eventually increasing for each i in the stated parameter range, so replacing H by actual h<=H and J by J(h) preserves the bound (any extra early factor is covered by CB90). All constants may depend on fixed parameters and calibration. This uses exactly CB92's uniform bound, not a prime-pair asymptotic or effective universal onset.

For example with gamma=8/5, a0=3 this reaches Y=h^(8/5)(log h)^3 through uniform depth floor(log h/(loglog h)^2), and final factor depth floor(log h/loglog h). At gamma=1 the final factor has threshold floor(h^(3/5)(log h)^4/loglog h), while retaining the previous uniform threshold. Below each cutoff the uncontrolled term is confined to simultaneous depth and order above the corresponding C_i, as in CB96. This is a new factor-dependent exclusion/mean estimate and extends the endpoint; it does NOT bound the exceptionally high-order/high-depth residue beyond these truncations, nor imply the unrestricted mean or the sum over growing rank. Above Y use the existing concentrated-factor bound. Preserve the master-plan abundance and independent lower-bound gates.

## Verification and next route

Run node computations/A37/check_four_frobenius_and_relative_minors.js from the branch root. Executed exact finite checks: 2048 matrices, the four Hilbert and prime signatures, norm torsor root/sign at 1171, and 32768 minor cases. The matrix arithmetic uses small exactly represented integers. The analytic tail and cohomological rank/determinant statements are proved in this checkpoint on pinned inputs, not verified by that finite script. No numerical Galois splitting field or marked global F6/F7 representative has been computed. A214 is a finite reduction, A215 a rational shifted relative space, A216 a determinant calibration, A217 a restricted sieve bound.

1. Highest: produce a true F6/F7 cocycle or CB95 primal globalization, evaluate the four good Frobenii (cross-check b with CB95 at 3). If the first bit vanishes, use A211's lag seven and separate exact vanishing from finite divisibility.
2. On the actual A-030 pre-dlog base, construct an enriched relative coupling carrying both cups, phase, moving label and original thick ideal at both genuine endpoints. The A215 space is a possible ambient shifted target, but its odd rational local restriction cannot replace the marked supported operation. Coordinate C-030 and D.
3. Control the simultaneous exceptional depth/order contribution beyond A217 and larger concentrated factors on the very same calibrated family.
4. Construct an independent metric/degree lower bound for the actual coupled object. Retain A216's signed local cross-Hom factors and actual rank-two marking quotient only at their stated scopes; pay A212 support/saturation costs and all finite-real compensation. No independent degree result or gate promotion.

