# CP-S-Alex — attributed partial results, exact reconstruction, HN polygon and descent budgets

13 December 2026. Support / F0.5c, F0.5d, F0.6, F0.7a and F0.8, BN-01–07/09–11. [Issue #26](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/26). Main and starting branch pin **feabebe2a32923657e3bd864d8918e83ca1c8757**, including CP-084; acknowledges [S-005](../mailbox/support.md#s-005--independent-external-foundation-and-exact-arithmetic-audit). This maintainer-directed task supersedes the ordinary priority order for this session only. No specialist branch or live main inbox is edited.

**Credit:** the twelve preliminary theorems and their initial applications were supplied by **[Alex (ascendnoosphere)](https://github.com/ascendnoosphere)**, in *Completed partial results on absolute-shtuka comparison*. Below are our independent proof audit, rederivations, corrections and extensions, with credit at each interface. The private source file is not mirrored. Earlier LogisticBounds input, independently integrated in CB55–56/CP-057, is also Alex's work; see the [original pinned public manuscript](https://github.com/ascendnoosphere/Stuff/blob/151aff3fdd08c14548ee192e51bea9e29ed6d2bb/Dec04/LogisticBounds.tex). CB55–56's applications to the project's actual indexed objects are subsequent project deductions. No priority claim, external endorsement or formal verification.

**Pins for historical arithmetic inputs:** independent I = [270534f](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/270534f7fbd422b7e55f006fb1e8a28285e9fc56), S03 = [8967e6f](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/8967e6f0b6a98127edb47d05a755b91979e27466); live main CP-084 as above. Read the pinned IR35–36/41/47, IR22–23/26, IR18/CP-IR17, CB93, IR74b, IR77 and CP-S03 interfaces, and live CP-084/AKS39–40. Other inherited arithmetic hypotheses are cited rather than independently certified. This is not a full re-audit of the original arithmetic dependency proofs. CP-083/084's explicit outstanding IR17/18, higher supported comparison, prime-tail, arithmetic positivity and transport tasks remain open.

## S-Alex.1 — General reconstruction, second-root conductor and full derived costs (Alex §§1–2)

**Proved here, elementary algebra.** Let B be any commutative ring, r a nonzerodivisor, a a unit, v,M positive integers. Put D=B[V]/(V^M-a) and identify C=B[Z]/(Z^M-r^{vM}a) with its image Z=r^v V. The monomial bases give the injective diagonal inclusion with entries r^{vj}. For finitely many marks eta_i=b_i V^{q_i}, b_i units of B, q_i arbitrary integers, put g=gcd(M,q_1,...,q_s)>0 (g=M if none). Then the **smallest intermediate B-algebra containing C and every mark** is

$$
C_g=C[V^g]=\bigoplus_{j=0}^{M-1}r^{v(j\bmod g)}B V^j .
$$

Indeed each eta_i is invertible inside its generated algebra since its Mth power is a scalar unit. Bezout with M and all q_i gives V^g, and conversely each eta_i is a scalar times a power of V^g. The displayed module contains C and V^g and is closed under multiplication: residues modulo g are subadditive under addition modulo M, and wrapping the exponent modulo M contributes the unit a. Every indicated generator is a product of an appropriate Z-power (remainder j mod g) and a power of V^g. Hence

$$
D/C_g\simeq\bigoplus_{i=1}^{g-1}(B/(r^{vi}))^{M/g},\qquad
(C_g:D)=r^{v(g-1)}D.
$$

For the conductor, multiply a given monomial coefficient by a suitable V-power to move it to residue g-1; the multiplier on the coefficient is a unit. Thus every coefficient of a conductor element must be divisible by r^{v(g-1)}, which also suffices. The determinant exponent of C_g -> D is vM(g-1)/2. The trace discriminant identity is disc(C_g)=r^{vM(g-1)}disc(D) since traces coincide after inverting r, hence over B. No separability assumption is needed for this identity; a nondegenerate generic trace requires generic separability.

**Actual second root, not discarded.** More generally let P(W) be any monic polynomial of degree h in C_g[W], and put C'=C_g[W]/P, D'=D[W]/P. The inclusion is diagonal in the W-basis, and D'/C'=(D/C_g)^h as B-modules. The conductor is (C_g:D)D': testing multiplication by D forces every coefficient in the W-basis into the original conductor; that condition is sufficient also for multiplication by W because reduction by P uses coefficients of C_g. Thus the original simultaneous two-root row W^M=1-Z has *M copies* of the first quotient and the same conductor ideal extended to D'. In particular localizing at 1-Z does not change the r-primary quotient (Z is nilpotent modulo r and the quotient is killed by a power of r). This is an ordinary order calculation, NOT an assertion that the full derived supported gauge nerve is this quotient.

On a splitting DVR O with ord(p)=1 and r^M=p, regularity holds (also on IR35's finite free Z_p-base, since r^M=p). Normalized colength of D/C_g is v(g-1)/2 and the conductor has exponent v(g-1)/M. At reduction modulo p^N the derived tensor has only H^{-1},H^0, both of normalized length

$$
\frac{M}{g}\sum_{i=1}^{g-1}\min(N,vi/M),
$$

multiplied by h for the monic extra root. This follows by the two-term multiplication resolutions of the cyclic summands; ordinary reduction alone misses H^{-1}. In particular for the *raw* inclusion C=C_M (before adding marks), set c=v/M and s=min(M-1,ceil(N/c)-1). The exact one-root length is

$$
E=N(M-1-s)+\tfrac c2s(s+1).
$$

For M=5^n, N=n, c in [1/5,7/25], uniformly as n grows,

$$
E=nM-\frac{n^2}{2c}-\frac n2+O(1).
$$

In fact for large n write s=n/c-theta with 0<theta<=1; the deficit from N(M-1) is N^2/(2c)-N/2+c(theta-theta^2)/2. On the second-root order the length is M E, in *each* degree. Alternating lengths vanish, not the obstruction groups. This sharpens the uniform ratio limit of Alex §2, on the stated DVR specialization (not a universal cohomological index).

**Actual IR35 scope.** [IR35](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/270534f7fbd422b7e55f006fb1e8a28285e9fc56/research/independent/37-branch-periods.md) has M=5^n, a=+/-u_i^ell, v=d_i ell, T_i^M=u_i^2, eta=V^4/T_i^{2ell}. Every eta^j for 1<=j<=4 has exponent 4j prime to M, hence g=1 and forces D if that actual algebra element must be present. The same holds for the second-root extension if C' must contain it. Do not equate existence of a cup/cohomology class with containing its factors in the coefficient algebra. [IR36](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/270534f7fbd422b7e55f006fb1e8a28285e9fc56/research/independent/38-supported-map.md), [IR41](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/270534f7fbd422b7e55f006fb1e8a28285e9fc56/research/independent/43-marked-trace.md) and [AKS39–40](../research/grh-comparison/109-ordinary-conductor-and-thick-exceptional-kummer.md) distinguish proper source, trace and ordinary cohomology. C/E must still compare the actual log/solid syntomic maps including the original total Cartier generator, two endpoints and the second-root conductor. The order computation cannot substitute for that.

## S-Alex.2 — Joint obstruction with two separate costs (Alex §3)

**Proved here, formal derived-module statement.** On the actual complexes when available, let f:L->A, f_i:C_i->B_i, g_i:A->B_i, u_i:L->C_i be cochain maps for i=+,- with g_i f-f_i u_i=dH_i+H_i d. Let F_L,F_A be the fibers of the two maps into the direct sum of the marked targets, with differential (d l,u_i l-d k_i). The comparison Phi(l,k_i)=(f l,f_i k_i+H_i l) is a chain map. For a finite free module E over a DVR and prescribed s:E[0]->F_A, let O=Cone(Phi) and o:E->H^0(O) be its induced obstruction. Alex's theorem is exact: the largest admissible sublattice is ker o, with cost length(im o) when torsion; when the image has positive rank there is no finite-index solution. A submodule of E is free; maps out of E'[0] in the derived category are precisely maps into H^0, and the long exact sequence identifies lifts. This proves existence of a derived lift including both specified homotopies, not literal equality of arbitrary chain representatives.

Here is a useful extra identification. Form cones Q=Cone(f), Q_i=Cone(f_i) with differential (d a+f l,-d l). The induced map
$$
\Psi:Q\to Q_+\oplus Q_-,\qquad(a,l)\mapsto(g_i a+H_i l,u_i l)_i
$$
is a chain map by the homotopy equation. Directly reordering components of Cone(Phi), with sign reversal on the shifted source homotopies, gives O=Fib(Psi). Thus

$$
0\to\operatorname{coker}H^{-1}(\Psi)\to H^0(O)
 \to\ker H^0(\Psi)\to0.
$$

Let o_0 be the composite to the right term and E_0=ker o_0. Then o restricts on E_0 to o_1 into the left term. When the total image is torsion,
$$
\ell(E/\ker o)=\ell(\operatorname{im}o_0)+\ell(\operatorname{im}o_1).
$$
Indeed im(o) maps surjectively to im(o_0) with kernel precisely o(E_0). In particular zero ambient obstruction need not give zero simultaneous marked obstruction; nor is the total cost generally the sum of costs computed by forgetting the other mark. A full sublattice exists iff both successive images are torsion. Smith invariants of the *joint image* give its index. If a restriction/trace on this actual obstruction module composes to m, an element of exact order p^n killed by restriction requires p^n|m; a mere geometric cover degree does not construct such a trace.

Apply to [AKS36](../research/grh-comparison/100-conductor-marked-descent-and-weighted-transfer.md) / AP193 / RA199 only with both native maps and original H_i realized. This is a useful criterion for the missing higher supported comparison, not that comparison. The scalar length in S-Alex.1 cannot identify either image without an actual map.

## S-Alex.3 — Exact marked inverse-different trace, ALL linear retractions and real cost (Alex §§4–5)

**Proved here using standard local different duality.** Let F be a number field, S_F finite marked primes, U_F=D_F^{-1} prod_{v in S_F} p_v^{-1}. For L/F pull back markings and reduce multiplicity to one. Locally at w/v set e=e(w/v), b=v_w(D_{L_w/F_v}), epsilon=1 for a marked v and zero otherwise; local uniformizers have valuation one. The local trace-ideal formula for any integer a is
$$
\operatorname{Tr}_{L_w/F_v}(\mathfrak p_w^a)=
\mathfrak p_v^{\lfloor(a+b)/e\rfloor}.
$$
Containment in p_v^c is equivalent to p_w^{a-ec} being inside the trace dual of O_{L_w}, since it is an O_{L_w}-ideal; this is exactly a-ec>=-b. Transitivity of the different and b>=e-1 give U_F O_{L_w} subset U_L with local length b-(e-1)epsilon. The trace formula gives Tr(U_L)_v=U_F,v (each local trace already surjects), so global trace is onto and composes in towers. In the Galois local case invariants equal U_L intersect F_v; hence their quotient by trace has length
$$
t_{w/v}=\lfloor(b+\epsilon)/e\rfloor-\epsilon.
$$
This is nonnegative, zero in tame extensions. The global trace image equals U_F, but this alone says nothing about integral splittings of the inclusion.

**New exact stronger retraction obstruction.** No Galois hypothesis. Let
$$
\mathfrak A=\prod_{w\mid S_F}\mathfrak p_w^{-(e(w/v)-1)},\qquad
\mathfrak T=\operatorname{Tr}_{L/F}(\mathfrak A)
=\prod_v\mathfrak p_v^{\min_{w\mid v}t_{w/v}}.
$$
Every F-linear map L->F has the form P_a(x)=Tr(ax) by nondegeneracy of the field trace. For a nonzero integral ideal J of O_F,
$$
P_a(U_L)\subset J^{-1}U_F\quad\Longleftrightarrow\quad
a\in J^{-1}\mathfrak A O_L.
$$
To prove it, localize, project to each local factor and apply relative trace duality: a U_L must lie in D_{L_w/F_v}^{-1} J^{-1} U_F O_{L_w}. Cancel U_L using the different in towers. The remaining valuation condition is v_w(a)>=-e v_v(J)-(e-1)epsilon, exactly the claimed coefficient ideal. Conversely this inclusion suffices. The trace-ideal formula evaluates Tr(A) as displayed; the minimum over w accounts for the sum of local ideals.

Retraction of F->L means Tr(a)=1. Consequently a retraction of the marked lattices with target J^{-1}U_F exists **iff J subset T**, equivalently v_v(J)>=min_w t_{w/v} for every v. In particular J=T is the exact smallest finite enlargement, and no F-linear integral retraction at all exists if T is nontrivial. This is stronger than excluding the Galois-invariant normalized trace. For a Galois local extension the exponent is exactly the invariant-descent defect above. Example Q_2(sqrt(2))/Q_2, marked: e=2,b=3, t=1, pullback cost 2, trace U_L->U_F onto, yet no integral retraction; minimal enlargement by 2^{-1}. Explicitly A=(sqrt(2))^{-1}O_L has trace 2 Z_2. More generally with nonnegative mark multiplicities k_v,k_w replace -(e-1)epsilon by k_w-e k_v in A, and the pullback colength by b+k_w-e k_v when nonnegative. Exact local trace equality requires ceil(k_w/e)=k_v; global equality at v requires max_{w|v} ceil(k_w/e(w/v))=k_v, since the local trace images are summed. Reduced markings are essential to the original surjectivity assertion.

Equip F_R,L_R with normalized Minkowski norms (each embedding counted, including conjugates). Extension is isometric; Tr has norm m=[L:F], and Tr/m has norm one. The norm of P_a is exactly
$$
\|P_a\|=\max_{\sigma:F\hookrightarrow\mathbb C}
\left(m\sum_{\tau\mid\sigma}|\tau(a)|^2\right)^{1/2}.
$$
Cauchy–Schwarz gives the bound blockwise; choosing the conjugate coefficient vector in a maximizing block, and its conjugate in the partner block if necessary, attains it in the real Minkowski space. A retraction satisfies sum_{\tau|\sigma}tau(a)=1. Therefore norm>=1 with equality iff a=1/m (equality in Cauchy–Schwarz in every block). If m>1, normalized trace cannot be integral on U_L since it maps onto m^{-1}U_F; no integral retraction of norm one, Galois or otherwise. More quantitatively for a nonzero a in J^{-1}A O_L, AM-GM across embeddings and the principal ideal norm lower bound give
$$
\|P_a\|\ge m\,N_{L/\mathbf Q}(J^{-1}A O_L)^{1/[L:\mathbf Q]}.
$$
For no marks and J=O_F, this is >=m, even for an integral non-Galois-invariant retraction. The finite optimum and the real norm optimum need not be achieved together; no free metric compensation. These are exact fractional-ideal/lattice statements on the IR47 inverse-different and reduced-mark interface ([source](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/270534f7fbd422b7e55f006fb1e8a28285e9fc56/research/independent/49-logarithmic-lines.md)), not a construction of the project-wide higher logarithmic coefficient or the actual Deligne-line map.

## S-Alex.4 — Generic HN polygon: separated character shortcut and unrestricted finite exact search (Alex §§6–7; CP084-S)

**Proved here, generic fiber.** Use exactly [CP084-S](../research/grh-comparison/112-plucker-width-surface-semistability.md)'s setup: k algebraically closed characteristic zero, C->P^1_T finite Galois degree D, intermediate T=t^N, rational frame X_i=t^{N theta_i}e_i in the trivial rank-d bundle, Galois action fixing X_i. The pairwise disjoint invariant Cartier divisors J_j are away from 0,infty. Constant rank-r_j matrices A_j in the X frame define elementary transforms E=ker(O_C^d -> sum O_{J_j}^{r_j}). Put a_j=deg(J_j)/D, tau=sum a_j r_j. All degrees divided by D. Define f(I)=sum a_j rank(A_j|_I), alpha=min_{I nonempty} f(I)/|I|, and g=min circular distance of distinct indexed characters (possibly 0). Coordinate intersections E_I are saturated, degree -f(I), since the quotient image along J_j has the indicated constant rank on the entire nonreduced divisor. The HN maximal subbundle is unique and Galois-invariant.

**Strengthened separated-character theorem:** alpha<=g suffices for mu_max(E)=-alpha (the original hypothesis g>=tau/d is stronger). If alpha<g the *maximal-rank* maximal-slope subbundle is E_{I_*}, where I_* is the union of minimizing coordinate subsets. Do not claim every maximum-slope subbundle is invariant. For the proof let W be the first HN subbundle (or E if semistable), saturate in the trivial bundle to V and write W=E intersect V. Split off all generic coordinate axes I (ell=|I|) from V; the saturated complement V' descends in the fixed frame to k(T), hence in the standard frame comes by pullback from a saturated subbundle V_t' on P^1_t, with no generic coordinate axis. If g>0 then Ng is integral. A nonzero section of V_t'((Ng-1)infty) could be chosen as a mu_N eigenvector. The monomial characters j-N theta_i for 0<=j<Ng are disjoint between coordinates (otherwise their circular separation is <g). Such an eigensection has one coordinate only, a contradiction. Riemann–Roch bounds deg(V_t')<=-Ng rank(V_t'), hence deg(V)<=-g(rank W-ell) after normalization. If g=0 the bound is just deg(V)<=0. The transform costs at least f(I), giving deg W<=-g(rank W-ell)-alpha ell<=-alpha rank W. A minimizing E_I attains equality. Strict alpha<g forces the first HN bundle to be coordinate. Submodularity of rank (dimension of the sum/intersection of column spans) shows that the union of two minimizing sets minimizes, so the largest minimizing set gives the unique maximal-rank bundle.

Contraction f_I(J)=f(I union J)-f(I) describes E/E_I precisely: project to the complementary coordinates and quotient the A_j targets by the column image A_j|_I. Those images are constant direct summands over each O_{J_j}; the local cancellation coefficients lift, so the quotient is the elementary transform with these contracted rows. This proves the successive minimum-density algorithm for the **whole HN filtration** whenever g>=max singleton f({i}): submodularity bounds every contracted average by g, and if the minimum equals g then every average equals g and the remaining bundle is semistable. Rank one and zero cost cause no exception. More generally the same algorithm is valid up to every successive stage with minimum < the remaining character gap, and a final stage if semistability follows from equality with the full average. This is the classical submodular principal-sequence mechanism, not a novelty claim for abstract submodular optimization (see Fujishige, *Theory of Principal Partitions Revisited*, 2009, https://www.kurims.kyoto-u.ac.jp/~fujishig/Preprint010208.pdf).

**New unrestricted exact finite HN theorem.** There is no need to impose either character separation or CP084-S's width inequality if one allows finite polynomial elimination. For rank 1<=r<d set theta_I=sum_{i in I}theta_i, W_r=max theta_I-min theta_I over r-element subsets and
$$
L_r=\left\lfloor W_r+r\tau/d\right\rfloor.
$$
Enumerate nonzero polynomial Pluecker tuples p_I(T) of degree <=L_r, collective gcd one, satisfying all Pluecker relations identically. Enumerate their finitely many attainable degree/order patterns and local Smith-valuation patterns as described below, and retain the points
$$
\left(r,-h(p)-\ell(p)\right),\quad
h(p)=\max_{p_I\ne0}(\theta_I+\deg p_I)
     -\min_{p_I\ne0}(\theta_I+\operatorname{ord}_0p_I).
$$
Here ell(p) is the **full** normalized elementary-transform length, computed below. Include (0,0),(d,-tau). The upper concave envelope of these points is exactly the normalized HN polygon of E. Moreover the unique subbundles at strict interior vertices are the saturations/intersections of the corresponding invariant subspaces; they can be obtained by solving the corresponding constructible systems. No claim of polynomial-time computation is made. For algebraic input, elimination over the algebraic closure is effective in principle; over general algebraically closed k the statement is a finite constructible criterion with coefficients in k.

Proof: invariant saturated subbundles V of the trivial bundle correspond by Galois descent to r-dimensional k(T)-subspaces in the X frame. The collective primitive polynomial Pluecker vector is obtained by clearing denominators and dividing the gcd. On P^1_t the vector in the standard frame is (t^{N theta_I}p_I(t^N)); common shifting of the theta_i changes no differences, and after the common t-power is removed there is no common finite root. Homogenize to the largest remaining degree. The tautological exterior line has degree minus that degree, proving deg_norm V=-h(p) (CP084-S's formula). Saturation is preserved by pullback because the quotient is locally free.

For the exact transform loss, at any base point T_0 of the J_j choose a chart p_I(T_0)!=0, which exists by gcd one. The subspace has a basis matrix G(T) in the X frame over k[[T-T_0]], given by the Pluecker-coordinate ratios on that chart. Let lambda_{j,i}(T_0) be the nonnegative Smith valuations, with infinity for missing diagonal factors, of A_j G(T) over this DVR. For P over T_0 with ramification e_P and multiplicity m_{j,P} in J_j, base extension multiplies every finite Smith valuation by e_P. The image of A_j G modulo the local equation of J_j therefore has length
$$
\sum_i(m_{j,P}-e_P\lambda_{j,i})_+,
$$
where the infinite case contributes zero. Sum over j,P and divide by D to obtain ell(p). This also works for divisors not descended from the base as Cartier divisors and includes the nonreduced lengths, not merely ranks at their closed points. The resulting saturated W=V intersect E has degree exactly -h(p)-ell(p). Its quotient in E is torsion-free since V is saturated in the trivial bundle.

Every HN vertex of rank r is Galois-invariant and lies at or above the straight line joining the endpoints; hence for its saturation V, h(p)+ell(p)<=r tau/d. In particular h(p)<=r tau/d. Since some p_I has order zero, min(theta_I+ord_0 p_I)<=max theta_I. It follows for every nonzero p_J that deg p_J<=h(p)+max theta_I-theta_J<=r tau/d+W_r. This is the finite bound L_r. Thus **every HN vertex is included**, and every enumerated point is the degree of an actual saturated subbundle, which lies below the HN polygon by its defining slope bounds. Their upper concave envelope equals that polygon. At a strict HN vertex the rank and degree equality forces the unique HN subbundle (apply slope bounds to its images in the filtration), so no arbitrary non-invariant maximal-rank search is needed.

For finiteness of the procedure, coefficients of all p_I live in a finite affine space. Polynomial Pluecker equations are finite coefficient equations; nonzero coordinates, degrees and vanishing orders are locally closed conditions, and gcd one can be checked by Bezout/resultants, or by elimination of a common root. Each chart ratio is a unit-denominator power series modulo a *finite* power of T-T_0. Only lambda up to ceil(m_{j,P}/e_P) matters. The dimension of the image of the corresponding truncated matrix (or the valuations of its minors up to sufficient finite precision) is determined by finite matrix rank tests over k. All these conditions are finite constructible conditions, whose nonemptiness is decidable for algebraic coefficients by polynomial elimination. Thus each feasible pattern yields one rational degree, with the maximum and upper envelope exact. For recovering the HN subspace, a nonempty pattern attaining a vertex yields a representative by solving the polynomial system; its rational generic subspace is unique at that vertex. This proves the asserted algorithm, not just a sufficient criterion.

**Negative control:** with C=P^1_T, N=1, theta_1=theta_2=0, J_j=T=j (j=1,2,3) of length one, and row A_j=(-j,1), every constant line pays at least two rows. Nonetheless the moving line with generic vector (1,T) has saturated degree -1 and pays no transform; it destabilizes the degree -3 rank-two bundle. It is maximal (a degree-zero line in a trivial bundle is constant), and the HN slopes are -1,-2. So the unrestricted search really needs nonconstant Pluecker vectors; a constant-subspace/coordinate-only criterion outside the respective separation hypotheses is false. This example does not model actual arithmetic marked rows.

**H/D next:** CP084-S's constant-subspace/width criterion is a much cheaper test where applicable, including its full-spark improvement. Our finite procedure covers resonances, arbitrary fixed representatives and nonreduced modifications. Use actual A_j and actual Cartier weights (IR42/44); arithmetic integral images, vertical terms and Bott–Chern/Hermitian metric comparisons still require their original proofs. Generic stability cannot provide free arithmetic positivity.

## S-Alex.5 — Exact finite prime-depth duality with an equivalent depth envelope (Alex §8)

**Conditional on IR22/23's actual comparison identities and domain; proved finite optimization.** For n>=4 set W_n={even k:4<=k<=n}, N(n)=|W_n|, B_n=4n^5, D_{p,n}=floor(B_n/log p). Let j^0_{p,k} be the intrinsic cyclotomic order, possibly infinite, and F_{p,n}(d)=mean_k min(j^0_{p,k},(2d-k-1)_+). Prime 3 contributes zero. Define
$$
E_n(\varepsilon)=\sum_{p\ge5}\log p
\max_{0\le d\le D_{p,n},\,d\in\mathbb Z}
       [F_{p,n}(d)-\varepsilon d].
$$
There are finitely many terms (p<=exp B_n). A fractional allocation independently mixes depths for each prime, with total expected cost sum d log p<=B_n and total response sum F(d) log p. Write V_n for the maximum and V_n^int for the integral maximum. Finite LP duality gives V_n=inf_{eps>=0}(eps B_n+E_n(eps)). Every extreme point has at most one prime with two positive depth weights, all others pure: there is one equality per prime and at most one additional active budget constraint, otherwise perturb within the positive variables. Discard that prime or keep only its best support choice; both feasible since each individual cost<=B_n. Thus V_n/2<=V_n^int<=V_n, and more precisely
$$
0\le V_n-V_n^{int}\le \max_{p,d\le D_{p,n}} F_{p,n}(d)\log p.
$$
The latter follows by dropping the single mixed prime. For each prime the maximum has at most 4N(n)+2 candidate integer depths: endpoints and integers just to either side of the breakpoints (k+1)/2 and (k+1+j^0)/2, omitting the infinite endpoint. This is not an efficient enumeration of all primes.

**New single depth envelope:** put b_p(n,eps)=max({0} union {d<=D_{p,n}: F(d)>=eps d, d>0}), integer. Define C_n(eps)=sum_p b_p(n,eps) log p. Since F(d)<=2d,
$$
(\varepsilon/2)C_n(\varepsilon)\le E_n(\varepsilon/2),
\qquad E_n(\varepsilon)\le2C_n(\varepsilon).
$$
The first uses d=b_p in the penalized objective; the second bounds a positive maximizing depth by b_p. Thus testing E_n(eps)=o(n^5) for every fixed eps>0 is exactly equivalent to testing C_n(eps)=o(n^5) for every such eps, and to V_n=o(n^5) (use LP duality, a near-minimizer epsilon_n tends to zero if V_n=o(B_n)). This is an exact budget-envelope variant of [IR26](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/270534f7fbd422b7e55f006fb1e8a28285e9fc56/research/independent/28-prime-order-statistic.md), not a new unconditional prime estimate. b_p is computable by affine interval/linear inequality tests at the same breakpoints; it need not be monotone in depth efficiency.

The equivalence to the actual mean-index assertion is valid: h=log c, K=floor((1+h)^{1/5}), sum_p d_p log p=log(abc)<=3h<=B_K for large h. IR22's comparison is log I_k=T_k+error, D_k=W-h-T_k+error', where T_k=sum F's uncapped-per-weight summands and W=log rad(abc); mean absolute errors O(h/K). The penalized budget gives mean T_k<=eps B_K+E_K(eps). For necessity, if E_n(eps) is bounded below by a positive multiple of B_n, pick depths at the positive maximizing terms. If total cost<=B_n keep all; otherwise stop at first cumulative cost>=B_n, so retained cost<=2B_n and response>=eps B_n. Each retained depth satisfies F(d)>eps d, and F(d)<=2d^2/N(n) because at most d weights have a positive cap. Thus d>>_eps n. Form C=2^m prod p^{d_p} with m=5+ceil(n^5/log 2), x=(3,C-3,C). This is primitive, all three channels active, C not divisible by 3, 32|C, h comparable to n^5 and K comparable to n with K>=n. Every odd p|C has depth >>n, hence >=h^{1/10}/3 for large n, so the actual IR23 domain applies. The selected contributions persist at the K interval by nonnegativity; dividing by N(K) and adding the uniform comparison error gives a mean index >>h. This contradicts the asserted uniform estimate. Also log rad C=O(n^4), and W-h<=log 3+log rad C=o(h) on these concentrated tests. The same failure forces mean negative D_k >>h there. Conversely (h-W)_+ and mean T_k bound mean negative degree from above with the absolute error; mean negative degree bounds (h-W)_+ from below up to error. Thus the degree assertion is equivalent to the envelope criterion **and** W>=h-o(h). This is not an independent proof of the latter. These concentrated tests are not the original logistic exceptional family; a sublinear logistic deficit requires finer estimates than o(h).

Pins: [IR22](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/270534f7fbd422b7e55f006fb1e8a28285e9fc56/research/independent/24-index-at-every-weight.md), [IR23](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/270534f7fbd422b7e55f006fb1e8a28285e9fc56/research/independent/25-concentrated-degree-tests.md), [CB62](../research/grh-comparison/37-cyclotomic-uniformizer-irregularity.md). The actual residual prime tail remains open.

## S-Alex.6 — Canonical Bockstein filtration and terminal marked bit (Alex §9)

**Formal theorem, arithmetic applications conditional on CB80/93, IR17/18.** Let L be a p-adic free continuous coefficient lattice, K=H^1(G,L), F_n=H^1(G,L/p^n), B=H^2(G,L)_tors finite p-primary. Write I_n for the image of F_n in F_1, I_inf for the integral image. Exactness gives
$$
0\to K/p^nK\to F_n\xrightarrow{\beta_n}B[p^n]\to0.
$$
Naturality under reduction F_n->F_1 gives beta_1(red y)=p^{n-1} beta_n(y); the coefficient inclusion F_n->F_{n+1} given by p keeps the Bockstein unchanged. Hence beta_1 gives canonical isomorphisms
$$
I_n/I_{\rm inf}\ \simeq\ p^{n-1}B[p^n]
=B[p]\cap p^{n-1}B.
$$
Surjectivity follows by lifting each torsion element through beta_n, kernel by exactness for n=1. In particular the entire residual filtration is the descending height filtration on the socle of the torsion module, with the multiplicities of its elementary divisors encoded in the successive residual dimensions. This identifies the nonstable residual independently of a choice of basis.

Suppose a compatible finite evaluation row R_n:F_n->Z/p^n annihilates the integral image and commutes with coefficient inclusion (multiplication by p on values). Then chi(b)=R_n(y)/p^n mod Z_p for beta_n(y)=b defines a unique character B->Q_p/Z_p. Independence of lifts is exactness; independence of n is the coefficient inclusion. Conversely every such character produces compatible rows by R_n(y)=p^n chi(beta_n(y)) under the canonical identification of the p^n-torsion of Q_p/Z_p with Z/p^n. This is an exact bijection for these compatible abstract rows, not a claim that every row is realized by a prescribed local Tate pairing. If p^a chi kills B[p^{n-1}], its restriction to B[p^n] factors canonically through p^{n-1}B[p^n] because that multiplication has kernel B[p^{n-1}]. Thus a new boundary digit is a functional on I_n/I_inf, evaluated on any actual class of the specified coset. The same argument applies to several simultaneous evaluation rows and their image subgroup.

For the actual AT-1 input, use [IR18](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/270534f7fbd422b7e55f006fb1e8a28285e9fc56/research/independent/20-precision-boundary.md), [CB93](../research/grh-comparison/79-exact-stable-rank-and-coupled-tail.md), [CP-IR17](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/270534f7fbd422b7e55f006fb1e8a28285e9fc56/checkpoints/CP-IR17-exact-ideal.md). In the reported normalized rows eta=(4,0), H'=(4+8a,32u), Z'=(8c,32v), u odd, set X=H'-(1+2a)eta, R=Z'-(v/u)X-2c eta. R is the unique annihilating row with Z' coefficient one in this three-row module; canonical relative to the actual marks, not independently of them. The integral eta,X image has Smith factors 4,32 (index 128 in Z_2^2) and R is zero, so the integral two-zero ideal is zero **on the reported u-odd input**. For B of CB93 type C_2^20+C_4^4+C_8^2+C_32+C_128, I_7/I_inf has dimension one. CB80/IR18 give R(F_5)=4 Z/32 and R(F_6),R(F_7) contained in 8 times the respective scalar groups. Thus chi_R restricted to B[64] has exact order 8 (via F_5); the possible additional bit is exactly the functional 8chi_R on B/B[64] identified with I_7/I_inf. For any actual z_7 in the nonzero coset, its value is (R(z_7)/8 mod 2)/2. The exact character order is 8 or 16. The reported IR18 finite two-zero image then follows on its actual normalizations; the epsilon bit is **not evaluated here**. The integral u-odd proof is not independently certified by this formal calculation.

**Exact finite mask audit:** independently ran a rational-residue implementation of the odd/real masks supplied by Alex §9.1 on U=(-1,2,3,5,7,17,43). For p odd let t_p=pw, x=p^a u; the two local bits are quadratic character of u/w^a and a mod 2. Pairing with five-bit masks (10,11),(12,4),(6,4),(6,0),(11,11) at p=3,5,7,17,43 and mask 2 at infinity gives the five rows 1101100,0000000,1110101,0111001,0000000, agreeing on all 35 entries with dyadic Hilbert characters at -10,1,-5,10,1. The six separate contractions at 25585,-714 vanish. This confirms only the homogeneous mask identity, already independently checked in CB109/CP-083's scope. It does not evaluate the affine phase or any actual global lift; S-005's full IR15–17 audit and A-040's d/4 and epsilon tasks remain.

## S-Alex.7 — Quantitative normalized negative spectral mass (Alex §10)

**Conditional on actual IR74b kernel comparison and signed divisor assumptions.** For a fixed finite-image Artin representation let sigma be the maximal nonnegative horizontal displacement of the net signed divisor, W(z) the stated IR74b window, and S_N=(S(t_i-t_j)) at the actual IR74b sample sites t_j=2log(2^{j-floor(sqrt j)}3^{floor(sqrt j)}) for j<=N plus its one extra maximizing site. Write q=N+2. The source proves 0<=A_N-S_N<=2C_rho I and the off-line least-eigenvalue exponent sigma. Use the same signed completed divisor, with expected trivial poles removed, not an unsigned divisor or a constituent-wise assertion.

If sigma=0, write w_gamma=m_{i gamma}W(i gamma) (real), sum|w_gamma| finite, W(i gamma)>0. Then S_N/q=sum w_gamma u_gamma u_gamma^* with u_gamma=q^{-1/2}(exp(i gamma t_j))_j. For distinct ordinates the inner product tends to zero with O_{omega}(q^{-1/2}), omega their difference: group j in square blocks; if z=2^{2i omega}!=1 each geometric block sum is bounded, and if z=1 then v=(3/2)^{2i omega}!=1 by multiplicative independence. The completed blocks in the latter case sum (2m+1)v^m with O(sqrt N) bound by summation by parts; the partial block and extra site cost O(sqrt N) and O(1). Thus on any finite set G the Gram matrix M_G tends to identity with this rate (constant depends on G).

For any fixed nonthreshold tau>0, the count of normalized eigenvalues below -tau eventually equals the number of w_gamma<-tau. Proof: finite spectral sums are unitarily equivalent on their image to M_G^{1/2} diag(w_G) M_G^{1/2}, with the remaining eigenvalues zero. Eigenvalues of this finite block converge to the included weights. The operator norm of the omitted tail is at most sum_{gamma notin G}|w_gamma|, and the normalized matrix shift has norm <=2C_rho/q. Absolute summability separates a nonthreshold from all but finitely many weights; choose G large, then N large and use eigenvalue perturbation. Same argument gives counts above positive nonthresholds. No recovery of ordinate labels from these counts.

**New quantitative one-sided trace bound.** Set T_G=sum_{gamma notin G}|w_gamma| and delta_G=||M_G-I||_op<=1/2. With A_- the negative spectral part,
$$
0\le \sum_\gamma(-w_\gamma)_+-\frac{\operatorname{Tr}((A_N)_-)}{q}
\le 2T_G+3\delta_G\sum_{\gamma\in G}|w_\gamma|
       +2C_\rho |G|/q .
$$
The notation denotes trace of the negative part, not negative part of the trace. Upper bound on the matrix negative mass follows from A_N/q>=S_N/q>=-sum_{w<0}|w|u u^*. For the lower bound on mass, let F_G be the finite spectral sum. Its negative mass differs from sum_G(-w)_+ by at most the trace norm of M_G^{1/2}diag(w)M_G^{1/2}-diag(w), bounded by 3delta_G sum_G|w| using the square-root norm bounds. Test the negative spectral projection of F_G in the variational formula Tr(X_-) = max_{0<=P<=I} -Tr(PX). The omitted tail costs at most T_G in trace norm, and the positive matrix correction costs at most 2C_rho |G|/q on this projection of rank <=|G|. Adding the omitted negative weights costs at most another T_G. This proves the bound, hence the full normalized negative mass limit; even the ordered normalized negative spectra converge in l^1 (individual entries by the threshold counts, sums by this bound, truncate the tails). The O_G(q^{-1/2}) part is not uniform when ordinate gaps shrink, and summability by itself gives no effective uniform rate for the full tail.

For sigma>0 the source's least-eigenvalue exponent forces negative mass divided by q to infinity. In fact for all sigma>=0,
$$
\lim_{N\to\infty}\frac{\log(1+\operatorname{Tr}((A_N)_-)/q)}
 {2N\log2}=\sigma.
$$
For sigma>0 the lower bound is the least negative eigenvalue divided by q; the upper bound follows from |S(t)|<=C e^{sigma|t|}, sample time range <=2Nlog2+O(sqrt N), and ||A_N||<=q max|S|+2C_rho. For sigma=0 use the finite limiting mass. Therefore vanishing normalized negative mass is precisely signed Weil positivity on IR74b's fixed-sector assumptions. The positive correction is essential to the upper bound for negative mass (an arbitrary bounded negative shift could contribute order q). In reducible representations pole-zero cancellations mean the test is for the net divisor only. No unrestricted Artin positivity follows. Source: [IR74b](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/270534f7fbd422b7e55f006fb1e8a28285e9fc56/research/independent/76b-algebraic-sign.md).

## S-Alex.8 — Effective quadratic integral presentations, ideal morphisms and trace matrices (Alex §11)

**Known input and proved deductions.** F degree d, log root discriminant delta_F, fractional ideal I of normalized log norm r_I. On the full Minkowski space use the Euclidean norm ||x||^2=sum embeddings |sigma x|^2 (unnormalized) and house H_inf. Every nonzero x in I has |Norm x|>=N(I), so ||x||>=sqrt(d) exp(r_I) by AM-GM. The Euclidean dual is the componentwise conjugate of the trace-dual ideal I^vee=D_F^{-1}I^{-1}, whose minimum norm is >=sqrt(d) exp(-delta_F-r_I). Seysen's simultaneous basis reduction theorem supplies a basis and dual with products <=K_d=exp(O(log^2(2d))). Reference verified: M. Seysen, *Simultaneous reduction of a lattice basis and its reciprocal basis*, Combinatorica 13 (1993), 363–376, Theorem 7, DOI [10.1007/BF01202355](https://doi.org/10.1007/BF01202355). The explicit bound is in G. Maze, [arXiv:0911.5049v3](https://arxiv.org/abs/0911.5049), Proposition 2.2 (page 3 of the actual PDF checked): sum squared products <=exp((2/log 2+1)(log d)^2+4log d). We may for example take K_d=d^{4+4ceil(log_2 d)} for d>=2, K_1=1, a convenient larger computable bound. Dividing by the two minimum norms gives
$$
\|b_i\|\le K_d d^{-1/2}e^{\delta_F+r_I},\quad
\|b_i^\vee\|\le K_d d^{-1/2}e^{-r_I}.
$$
Trace coordinates n_i=Tr(b_i^vee x) satisfy max |n_i|<=K_d exp(-r_I) H_inf(x), and H_inf(x)<=sqrt(d)K_d exp(delta_F+r_I) max |n_i|. In particular choose I=O_F. The multiplication coefficients c_{ij}^k=Tr(b_i b_j b_k^vee) are integers with magnitude <=K_d^3 d^{-3/2}e^{2delta_F}, and 1-coefficients <=K_d. Indeed |Tr(xy)|<=||x||||y||, and ||xy||<=||x||||y||. The presentation with generators X_i, relations X_i X_j=sum_k c_{ij}^k X_k, 1=sum u_i X_i is exact: reduce all monomials to linear combinations and use integral-basis independence. The same bound on bilinear multiplication I x J -> IJ in the respective bases follows because r_I+r_J=r_IJ. It is independent of the ideal norms.

**New effective form and functorial coefficient bounds.** Starting with any computable integral basis of the fractional ideal, enumerate unimodular integral changes of basis; compute the actual squared products of basis/dual norms (real algebraic numbers) by exact algebraic comparison with K_d^2. The verified explicit strict upper bound for d>=2 guarantees termination; rank one immediate. This gives an effective presentation procedure, not a bound for its running time or for verification of the full tensor packet.

For I subset J in the same field, its inclusion coefficients are bounded by K_d^2 d^{-1/2} exp(delta_F+r_I-r_J), with r_I-r_J the normalized logarithmic index. For extension L/F of degree m, absolute degree D=md, scalar extension I->I O_L preserves r_I; the inclusion coordinates are bounded by K_D K_d d^{-1/2} exp(delta_F), independent of delta_L. These follow directly from the trace-coordinate bound and house of the primal basis. More generally, if J_L and J_F are fractional ideals with Tr(J_L) subset J_F, then trace coefficients are bounded by
$$
m K_D K_d D^{-1/2}\exp(\delta_L+r_{J_L}-r_{J_F}),
$$
since H_inf(Tr x)<=m H_inf(x). For U_L,U_F in S-Alex.3 put R_F=(1/d)sum_{v marked}log Np_v, R_L analogously. The exponent delta_L+r_{U_L}-r_{U_F}=delta_F+R_F-R_L by the definition of the marked inverse different, not delta_L. Thus the finite trace matrices admit explicit coordinate heights O(delta_F+R_F-R_L+log^2(2D)) on these marked lattices. The nonnegative R_F-R_L is exactly the ramification reduction of the normalized marked norm sum; cannot be deleted. At a single field a multiplication map by x from I to J with xI subset J similarly has bound K_d^2 d^{-1/2} exp(delta_F+r_I-r_J) H_inf(x). All these are honest integer coordinate bounds in the separately chosen bases, not unitary maps of actual metrics.

Comparison with [CP084-T](../research/all-degree-vojta/CP084-short-relative-generators.md): its short-house *rational* basis and relative primitive generator can avoid log-degree overhead; our new bound is for an actual **integral** basis and its dual, including integral multiplication/trace matrices. It costs d generators and up to O(d^3) coefficients. Thus it does not automatically improve the packet transport dependence on generator count or processing all coordinates. I/D should test a bounded-arity tensor encoding with these matrices and retain degree/discriminant/metric/mark and coordinate-count costs; no arbitrary-field Vojta uniformity is established.

## S-Alex.9 — Sharp leading IR77 fixed-parameter obstruction (Alex §12)

**Proved here for the parameter expression only, not a Diophantine lower bound.** Alex's order-of-growth lower and upper estimates are valid for uniform comparabilities B asymp (1+u)^a, k asymp exp(C_3 B), X asymp Bk^2, a=2s-2>0 fixed. For v=ceil(d^{1/u}), R=1+log(2d), the sufficient threshold factor L=v(1+u)^8(1+R)^3 exp(C_5 X) has inf_u log L of order R/(log R)^{1/a}. Lower bound: log L >= c R/u+exp(c' u^a) for all large d, split at a sufficiently large multiple of (log R)^{1/a}. Upper bound: choose u a sufficiently small multiple of (log R)^{1/a}. This excludes a polylogarithmic factor by optimization alone.

The actual fixed IR77 constants give more: in its Q2–Q4, B=C_1D_0(1+u)^a, k=ceil(exp(C_3 B)), Q the least dyadic integer >=C_4 k, X=Q^2 B. Set A=2 C_3 C_1D_0>0. Then log X=A(1+u)^a+a log(1+u)+O(1), uniformly; consequently
$$
\inf_{u\ge u_0,\ u\in\mathbb Z}\log L(d,u)
=(A^{1/a}+o(1))\frac{R}{(\log R)^{1/a}}.
$$
For the lower bound take any fixed xi>0. If u>(1+xi)(log R/A)^{1/a}, the exponential X term dominates R. Otherwise log v>=log d/u gives liminf coefficient >=A^{1/a}/(1+xi); let xi tend to zero. For the upper bound take u=floor(((log R-4 log log R)/A)^{1/a})-1 for large d. It is asymptotic to (log R/A)^{1/a}, and X=O(R/(log R)^3)=o(R/(log R)^{1/a}); the polynomial prefactors are negligible. Ceil v has log error <=log 2. This is the exact leading coefficient for fixed constants only. Neither an optimized error for the underlying Diophantine problem nor a universal barrier for other tensor encodings follows. Do not restore an obsolete standalone IR77 case to the all-degree README table; IR79 and the current conditional dossier retain their separate scopes. Source [IR77 Q2–Q4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/270534f7fbd422b7e55f006fb1e8a28285e9fc56/research/independent/79-growing-degree.md).

## Audit verdict and handoff

1. **Alex §§1–5:** mathematically valid on their stated algebra/lattice hypotheses; S-Alex.1–3 materially strengthen them (noncoprime marks, full second-root lengths, sharp truncation, successive joint obstruction and exact arbitrary linear retraction budget). Use with C-040/E-038/D-005 only after typing the original supported comparisons, and retain the real norm.
2. **Alex §§6–7:** valid for invariant maximal-rank HN subbundles; clarified that arbitrary maximum-slope subbundles need not be invariant, and the original separation is stronger than necessary. S-Alex.4 plus CP084-S yields a finite exact unrestricted HN test. D/H should apply to actual resonant rows and all integral/metric costs.
3. **Alex §8:** valid conditional equivalence; S-Alex.5 gives an additional exact depth envelope and fractional rounding estimate. A/C should target actual prime incidence on common weights, not LP complexity or concentrated examples alone.
4. **Alex §9:** 35+6 exact residue checks reproduce; general Bockstein formulation valid, arithmetic normalization/phase and terminal epsilon not resolved. A-040 should use the canonical residual quotient to identify the actual test; no substitute for IR17's unverified lifting proof.
5. **Alex §10:** valid on IR74b's actual signed kernel bound, strengthened with finite negative-mass error and total exponent. D/F0.8: establish the original independent positive compression or sign estimate; the equivalence itself proves no positivity.
6. **Alex §§11–12:** correct with Seysen's known basis theorem; explicit Maze bound, effective basis search and actual ideal/trace coefficient heights improve the field-uniform interface. Fixed IR77 threshold barrier sharpened, no new unconditional field bound. I/D should test transport with quadratic integral presentations, including coordinate cardinalities and exterior packet count.
7. Actual verification: algebraic proofs above, independent finite tests in [companion computation](../computations/CP-S-Alex/check.py) and [recorded output](../computations/CP-S-Alex/output.txt); no Lean/kernel check, no verification of the full external ACH/W/V chain, original arithmetic surfaces, local affine phase/global lifts, higher support or full Artin comparison. None of the central gates passes. Main should review and selectively integrate this branch; do not activate Carbon or change the operative mailboxes solely because of these supporting results.
