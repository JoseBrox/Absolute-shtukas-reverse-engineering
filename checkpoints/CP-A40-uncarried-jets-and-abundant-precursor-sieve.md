# CP-A40 — Expanded norm orbit, uncarried relation jets, and abundant-precursor full-contact sieve

A branch; F0.5c-A/F0.7a. Start A39 at 38837cbedbed69f510e20a604a88840901dfed0c. Live main at start CP076 dd50e4b451912048d4f1bec251647048728e47d7 (A-033, scope issue #10 comment 7608194395); at publication CP077 92e672e1e732db10de6f344844d8217245a28688 (A-034, read and acknowledged). C31 ea61d4f0d5cf293e73318995c2cbab332a771931, C32 176c62e491d90cd38d90ac1ae793c7f9be85c188 and E22 5e4669d5b3ba542d68cff4d47dda715f05c57f39 inspected at checkpoint/proof interfaces. In particular credit AP155/RA176 and AKS32 for the full uncarried primitive joint coefficient, AP161 for smaller primitive mixed-degree subobjects, AP160/162 for the actual varying unit deformation and exact formal relation divisibility, AKS31 for the original higher moment derivative, CB100 for the coefficient-defined infinity norm, and AP163/CB101 for the genuine prescribed F6 lift existence. These are pinned inputs, not independent specialist-branch merges. No main edits, no gate promotion.

## A226. Two additional actual norm-unit orbits and a higher necessary-relation obstruction

Keep the actual AT-1 curve E_(96/215), lambda=96/215, mu=1-lambda, S={2,3,5,7,17,43,infty}, L=(Sym^4 T_2 E)^*, T=L^*(1). Write F_n=H^1(G_S,L/2^n). The shifted residual in A218 is e3 chi_mu, with the three required pure projections modulo 8 from A214. We seek this residual, without prescribing the mod16 representative. CB101 now proves abstract existence in F6 for the prescribed mod-four class y_low=e3 kappa_4(mu). It does not construct its values; F7 (equivalently F8) remains equivalent to d even. F9 is equivalent to integral lift of this specific class. The first b bit is zero by AP148/CB97; neither later b bits nor d are determined below.

A218's seven-coordinate overgroup used rational Kummer radicals and the actual conjugate pair 1-r,1+r, r^2=lambda. Enlarge it by two further actual orbit coordinates, not arbitrary independently assigned quadratic characters. In the actual marked E[8] frame of A218 put r=x(2A8), s=x(2B8)-1, so s^2=mu. Use the already fixed quartic root f0(A8) of lambda and f1(B8) of mu, where f0(P)=(x(P)^2-lambda)/(2y(P)) and f1(P)=((x(P)-1)^2-mu)/(2y(P)). The duplication formulas give f0(P)^2=x(2P), f1(P)^2=x(2P)-1. In the A218 normalization lambda^-1 has quartic root f0(A8)^-1.

First take the inverse norm pair (1+s)^-1,(1-s)^-1, product lambda^-1. Its square roots are f0(B8)^-1 and f0(B8+A4)^-1, up to the sign of the latter fixed by their product being the prescribed square root f0(A8)^-2 of lambda^-1. Next put

$$
t=f_0(A_8+B_8)/f_0(A_8),\qquad \zeta=t^2,\qquad v=\zeta^2.
$$

Here A4=2A8. The point 2(A8+B8) is a half of (lambda,0), so its x-coordinate is lambda plus or minus sqrt(lambda(lambda-1)). Consequently zeta=r plus or minus i s and zeta times its conjugate under reversal of the i s sign is one. The unit v lies in the quadratic field Q(sqrt(-lambda mu)), with conjugate v^-1; both v and its inverse are S-units, since r,s,i are integral away from S and r^2+s^2=1. The selected fourth root t belongs to E[8]. All new radicals can therefore be taken unramified outside the original S. The first pair similarly consists of S-units by its S-unit norm.

Use the actual A218 frame at the split good prime 2857, with lambda=625 in the residue field, A8=(231,2726), B8=(262,2508), i=896. The two sign tests f0(A8+B4)/f0(A8)=-i and f1(B8+A4)/f1(B8)=i are replayed. The two new pair roots reduce to 428,883, while t,zeta,v reduce respectively to 1562,2823,1156. These calculations determine the actual root-of-unity phases: the algebraic norm and fourth-power identities above show that the relevant ratios are roots of unity of order dividing four, and reduction is injective on those roots. In particular the calculation is not an assumption that all modular Galois elements act independently on the radicals.

Let M be the auxiliary precision (32,64,128 in the tested cases). For the elliptic image use the CB77 matrices g=(a,b;c,d) with a odd, b,c even, d=1 mod4. Retain the A218 seven coordinates in their original order, and append the inverse-pair coordinate k7 and norm-one coordinate k8 (indices start at 0). All translations belong to Z/M, with steps

    (2,4,4,1,1,1,2,2,4).

The new pair is permuted by b/2 mod2; its second exponent is k1-k7. The norm-one coordinate is reversed by (a-1+c+b)/2 mod2. The action on translations is the corresponding signed permutation followed by multiplication by det(g). As in A218, use target-indexed exponents. The inverse pair has prescribed binary phase found by applying g to the square root indexed by the source of target zero; the norm-one prescribed quartic phase is the i-exponent of g(t^epsilon)/t, where epsilon is 1 or -1 according to whether g(v)=v or v^-1. The original prescribed phases are unchanged. These identities are checked on all 128 elliptic matrices modulo8, including all 16384 ordered pair composition identities. The actual field has a natural map into the resulting nine-coordinate overgroup, by choosing compatible radical roots with the stated norm products; no surjectivity assertion is made.

For coefficient precision m=32 or64, and auxiliary precision M=m or 2m, impose necessary cocycle equations on all 70 generator coordinates: the nine translation generators and the five elliptic-section generators. Enforce their orders, conjugation, the elliptic normal-word relations (lower unipotent, diagonal, upper unipotent), reversed pairs of generator powers, the specified residual, and the three pure mod8 congruences. No mod4 representative is prescribed. The section normal-word relations are legitimate necessary relations in the overgroup, independent of whether they present it completely.

Exact modular elimination gives the following inconsistent systems, all with a final zero row and nonzero right side:

| coefficient m | auxiliary M | equations | zero-row contradiction |
|---:|---:|---:|---:|
|32|32|2044|16 mod32|
|64|64|6882|32 mod64|
|32|64|4814|16 mod32|
|64|128|17480|32 mod64|

Thus even with the two new nonrational unit orbits and the tested larger auxiliary precisions, the cocycle cannot be produced on the entire indicated overgroup. This excludes these four overgroup constructions, **not** cocycles on the actual arithmetic image, larger fields, or unrestricted F6/F7. CB101's genuine F6 existence is fully consistent with this negative result. Do not iterate auxiliary precision alone without adding new information.

Reproduction: computations/CP-A40/check_extra_norm_orbit.py, using NumPy exact small integer arrays and A39's matrix routine. The script calculates all phases and the necessary relations, and reproduces all four contradictions. The actual geometric frame and elliptic image are the pinned A218/CB77 inputs. A general splitting-field computation has not been performed.

### Short corrections do not repair the strict primal obstruction

This is a finite strengthening of the negative A223 calculation, not a new computation of the second parity. Use A183/A185 and CB93. The four order-two elements of the primal fine group are represented by

    w17=m0 chi17, w15=(m2+m4) chi15,
    w714=m2 chi714, w119=m0 chi119.

Each has an unrestricted global lift to T/8. For w714,w119 these are the genuine A185 witnesses up to the integral invariant boundaries (those boundaries themselves lift). For w17 use the cyclotomic extreme monomial modulo8. For w15 use (m2+m4) kappa_4(15) modulo4: the coefficient defect at modulus8 of the even middle monomial, after division by 4 and removal of the cyclotomic twist, is chi_mu(m0+m1)+chi_lambda(m3+m4); both Hilbert symbols (mu,15),(lambda,15) vanish at every original place and away from S. The global degree-two residual localization injection of CB72 proves vanishing of the global obstruction. This uses the genuine coefficient sequence, not an overgroup solution. The new checker verifies all 128 mod8 matrices for the coefficient formula and all 14 local Hilbert symbols.

In S5 the strict order-sixteen generator x of A210 together with the four short classes generates S5=<x>+D[2], where D is the actual finite primal fine group of CB93. The short classes in S5 are precisely the inclusions 16w modulo32 (up to the identified global boundaries); these have unrestricted lifts to T/128 by including their modulo8 lifts with multiplier16. By A223, x has no unrestricted lift to T/128. For any odd a, if a x+s with s in D[2] lifted, subtract a lift of s and multiply by the inverse of a modulo128. This would lift x. Thus **every strict order-sixteen class at modulus32** has the same unrestricted modulus128 obstruction. Changing the short corrections or the odd generator of the strict cyclic quotient cannot solve the A223 boundary pairing by producing the previously obstructed unrestricted primal lift. This does not evaluate that pairing. The actual dual prescribed F7 lifting test remains necessary; no canonical d value or subsequent b digit is asserted.

## A227. Primitive uncarried relation ideals off the coefficient prime

This is complementary to A224, C31/AP155, E22/RA176, AKS32 and C32/AP161. The latter gives a smaller rank16 primitive mixed-degree subobject with sufficient clearing4 on AT-1; do not identify it with a relation-ideal truncation. The result here keeps the actual relation-ideal grading before carrying the old bottom, including the order-two phase. The chosen coefficient prime is ell=2 and residue p is one of 3,5,7,17,43; weight k=4 for the numerical comparisons.

Use A219/220's actual joint H of the three original Tate extensions with common bottom b and tops X_*, X_0, X_1, before the m=2 bottom carry at p=5,17. In the actual chosen coordinates the half-nome valuation shears of tame I are 2,2p,4; F is arithmetic Frobenius with bottom character p and top shears (0,0,(p-1)(m-1)/m), m=2 at 5,17 and 1 elsewhere. This includes the nontrivial order-two phase. Define X=X_* and R0=X_0-pX. For m=1 take B=b, R1=X_1-2X. For m=2 put

$$
B=X_1-2X,\qquad R_1=2B-b.
$$

In both cases R0,R1 are invariant and span a primitive rank-two sublattice **inside H**. For m=2 the top projection of that sublattice is not primitive, as required by A219; no division of the original bottom is used. The four vectors (B,X,R0,R1) are an integral basis: at m=2 the old bottom is 2B-R1 and the old last top is 2X+B, with the middle top pX+R0. The integral basis action is

$$
F(B)=pB-(p-1)R_1/2,\qquad I(X)=X+4B-2R_1
$$

at m=2 (all other basis generators fixed by F,I, with F(X)=X, I(B)=B). At m=1 it is F(B)=pB, I(X)=X+2B and the invariant relations are fixed. These identities are also checked directly against the original phase-sensitive matrices. The quotient by the relation sublattice has the carried bottom in the exceptional case, but H and its relation jets do not enlarge the bottom first.

Let R=(R0,R1) denote the homogeneous relation ideal and set

$$
J_L=(\operatorname{Sym}H/R^{L+1})_4(1),\qquad L=1,2,3,4.
$$

All are actual free equivariant lattices. The ranks are 13,22,30,35 (ordinary degree-four monomial count with relation degree at most L). The original common-bottom U of rank13 maps rationally injectively to every J_L, L>=1. To see injectivity for L=1, over Q2 use the carried bottom and the two invariant top differences: the root channel has no relation direction, and the other two channels have independent linear relation terms, nonzero in each positive top degree by characteristic zero. The same is true for L>=1 by projection onto L=1. At L=4 the map is the original primitive full joint map of AP155/RA176. The other maps need not be primitive.

Exact Smith calculations on these actual maps and on the local two-generator cochain complexes give the following results. Each entry is (coefficient image index length, maximum saturation exponent; nonzero Smith exponents of the cokernel on H^1 dual restriction). All lengths are over Z2.

| p | L=1 | L=2 | L=3 | L=4 |
|---|---|---|---|---|
|3,7,43|(12,5; 1,2,2,5)|(5,3; 1,1,1,3)|(4,3; 1,1,3)|(0,0; 1)|
|5|(30,9; 1,1,1,2,2,2,2,2,5)|(16,7; 1,1,1,1,1,1,2,2,3)|(8,5; 1,1,1,1,2,2)|(0,0; 1,1,1,2)|
|17|(30,9; 1,1,1,2,2,2,2,3,3,5)|(16,7; 1,1,1,1,2,2,3,3)|(8,5; 1,1,1,1,2,3,3)|(0,0; 1,1,1,2,3)|

The first jet at the exceptional places has length30 rather than AKS26's carried length34: in the rational carried coordinates b'=b/2, R1=2Z1, B=b'+Z1, the uncarried first jet maps with index length4 into that carried first jet. The map on each R1-linear monomial has factor2, with four such monomials, and the other basis changes are triangular with unit pivots. The full uncarried map is primitive, so its saturation length is zero, not the A224 carried length22.

For the exact H^1 comparison, dualize the actual twist and inclusion. The tame cochain relation matrix for F,I on the dual is (1-I^p,F-sum_{j=0}^{p-1}I^j). Its full row rank over Q2 follows from the positive Tate weights of the primal coefficient and local Tate duality (H^2 of the rational dual vanishes); the pro-odd inertia contributes no 2-primary cohomology. The saturated free kernel has dimension equal to that row rank. Compute its basis by modular Smith elimination with tracked column changes. At precision 2^N, all full-rank pivots have exponent <=s<N; reducing the free-kernel basis modulo 2^(N-s) gives the actual free kernel at that precision. Indeed one can lift the elementary changes to the DVR, solve the full-rank pivot block over Q2, and correct the zero columns by entries divisible by 2^(N-s); the resulting columns span the integral kernel. Apply the transposed coefficient inclusion to both cochain entries, adjoin the target coboundary columns, and take Smith exponents inside the saturated target kernel (equivalently the nonzero ambient exponents, since the rank is the kernel rank). All inclusions, pivots, and ranks are checked at precisions 24 and30 with identical output.

Consequently the hybrid choice full uncarried joint at 2 and uncarried second-order relation jets at all five odd places has relative degree-one cokernel killed by 8 on the same global-root homotopy pullback as AKS27/32. This uses the same natural local lifting on the two original marked cup evaluations; the original root and global complexes remain identical. Its local free quotient ranks are 22 at 2 and 9 at each odd place instead of 22 everywhere, at the price of larger finite index/cokernel lengths. The sum of the local degree-one obstruction lengths is 50 (5 at 2, 6 at each of 3,7,43, 13 at 5 and 14 at 17). Do not confuse this upper bound with an exact global group. For clearing alone C32/AP161's smaller primitive mixed-degree subobjects may be preferable. A227 is a separate **relation-ideal jet** option, with the old bottom and the actual exceptional phase preserved; it is not an improvement over AP161 on all objectives.

Reproduction: computations/CP-A40/check_uncarried_relation_jets.py, 20 place/order cases at each of two precisions. The proof uses the pinned A219/220 actual tame matrices and A39 matrix/Smith routines. No full higher supported comparison is assumed by these ordinary coefficient calculations.

## A228. Exact finite horizontal threshold and signed off-prime determinant of the hybrid jet

Work first at a matching prime p=ell with the actual varying Kummer de Rham family of AKS28 and AP160, whose connection is

$$
\nabla b=0,\qquad \nabla X_i=-b\,d\log q_i(z).
$$

Keep the actual primitive relation at AT-1 and freeze its original top coefficients r_i and constant bottom adjustment in the chosen de Rham trivialization. Write R=sum r_i X_i + gamma b; the pair b,R is part of an integral basis. Let U_r(z) be the actual relative unit product of the squared periods of AP162. Then

$$
\nabla R=-b\,d\log U_r(z).
$$

By AKS28 its constant derivative has exact p-order t=5 at 2 and t=0 at odd matching primes. More strongly AP162 gives U_r=W^32 with W an integral unit power series and W'(0) a unit at 2, so the coefficient dlog U_r/dz has exact content 2^5 over the **entire formal disk**, not merely after restricting to highly divisible z. At odd matching primes the coefficient is integral with unit constant term. Under z=p^m v, m>=0, the logarithmic derivative with respect to v has exact content p^(m+t), since substitution does not change the constant term except for p^m.

At weight k, for 0<=L<k, the fixed relation-ideal quotient of the actual free Kummer de Rham coefficient modulo R^(L+1) admits the inherited connection modulo p^n on this scaled formal disk if and only if

$$
n\ \le\ m+t+v_p(L+1).
$$

Indeed differentiation of R^(L+1) yields (L+1)R^L nabla R; the displayed inequality is sufficient by the Leibniz rule for every element of the ideal. Necessity follows by applying it to R^(L+1)b^(k-L-1) and taking the primitive monomial R^L b^(k-L) in the truncated quotient. Thus at weight4 over the whole dyadic disk the order-1,2,3 fixed jets admit the inherited connection exactly through precisions n=6,5,7 respectively. On the full jet no such obstruction occurs. At larger precision one must retain the adjacent jet: differentiation lowers relation order at most one, so induces the operation from order L+1 to order L of AKS28. The primitive pure-channel inclusions in the full joint have their original connection and both original maps; on a fixed quotient only at the above finite horizontal threshold (or using the adjacent operation) may one inherit that connection without a new correction. The usual dual connection and cup Leibniz rule apply to these constructed Kummer de Rham coefficient maps. This does not identify the actual higher theta/source ideals or either raw FW–Nygaard endpoint. In particular AKS31's original higher moment derivative and its two-root lifting obstruction must be accounted for separately. The off-prime 2-adic tame jets in A227 are not asserted to be the integral p-adic de Rham lattices for the varying family at odd p. AP160's saturated log-Dieudonne comparison has its stated site and fixed-coefficient scope; it cannot substitute for the missing supported comparison on the literal ramified nerve.

There is also a signed local determinant calculation on A227's **ordinary cochain** comparison. In the rational carried coordinates of that proof, filter the saturated free quotient A=J_L/U^sat by bottom degree. At L=2, k=4 its associated graded primal Tate multiplicities at top degrees 2,3,4 are (3,3,3): for top degree j>=2 there are sum_{a=0}^{min(j,L)}(a+1) monomials in the two relation directions and one remaining top direction, minus the three pure channels. The primal weights are respectively 3,2,1. Thus the Tate dual A^D has weights -2,-1,0 of multiplicity three. The saturation lattice admits the induced filtration by intersections with the rational filtration; the graded lattices are free with scalar Tate action. The identical count for L=4 gives (3,7,12). No rational splitting of the actual integral filtration is used.

For p odd, use the canonical rational cancellation of H^0 and H^1 on the weight-zero graded directions via unramified Frobenius evaluation. This also supplies the rational determinant trivialization on the entire A^D complex: the weight-zero part is an actual trivial submodule of the dual rational quotient, and the negative-weight rational complexes are acyclic at p!=ell. A copy of Z2(-a), a>=1, has H^1 torsion length v2(p^a-1) and H^2 torsion length v2(p^(a+1)-1), by the tame two-generator complex. For a=0, H^0,H^1 are free of rank one with the stated Frobenius evaluation, and H^2 has length v2(p-1). With this rational cancellation, determinant additivity along the filtration makes the signed Euler length of RΓ(Q_p,A^D) for L=2 equal to

$$
3[-v_2(p^2-1)+v_2(p^3-1)-v_2(p-1)+v_2(p^2-1)+v_2(p-1)]
=3v_2(p-1).
$$

For L=4 the same expression with multiplicities (3,7,12) is 12v2(p-1)+4v2(p+1). The shift [1] reverses the sign. By AKS30 the finite saturation-dual correction has zero signed Euler length away from the matching prime, even when its actual saturation length is 16. Thus in AKS30's determinant convention the ordinary cochain comparison cone at the five odd places has total lattice exponent 27 for the hybrid second-order jets, compared to 144 for the full jets (exponents over Z2, and in the indicated rational determinant trivialization). This explicitly retains the free quotient complex rather than just the finite cokernel of H^1. In particular the signed determinant expense and the positive finite index/clearing expense need not improve together. This does not define an independent infinity metric for that cone or for CB98. At 2 retain the full original rank22 free quotient and its nontrivial rational cochain determinant. CB100 now provides the coefficient-defined real Deligne dual norm with its exact comparison to the CB98 line; its same-object independent sublinear degree lower bound remains open. None of the finite determinant improvements here yields such a sign.

## A229. Abundant reduced precursors and an enlarged full-contact cutoff

Strong partial improvement of A225's concentrated prime-tail target on the CB87/92/94/96–A217/A221 calibrated family. This is **a different selection order within the original precursor box**, not the AP129 logistic witness family and not a uniform assertion for every fixed precursor. No conjecture on irregular primes is used. Both of CB82's exact dyadic calibrations survive separately; the original weight sets and their assumed abundance are not thinned by the contact estimate, which is independent of the weight.

Put H large, z=kappa H^(1/5)/(log H)^2, H0=8z^2, rho=log log H, and let r and theta be the number and sum of logarithms of the odd primes <=z. Let M=floor(H0/theta) and N=(M+1)^r. The CB87 smooth box consists of the N distinct odd integers with exponents between 0 and M on these primes, and has height <=H0. Instead of finding a single collision, define

$$
J=r\log(M+1)-r\log 2-3\log H.
$$

Partition the logarithmic heights of the box into intervals of width exp(-J/2), and also by their residue modulo 2^floor(J/(2 log2)). There are at most C(H0+1)e^J cells for an absolute constant C. Cauchy-Schwarz on the cell sizes gives at least (N^2/[C(H0+1)e^J]-N)/2 unordered distinct colliding pairs. A fixed reduced ratio a0/c0<1 of colliding box numbers occurs in at most N pairs (one smaller number for each larger number). Thus the number of **distinct reduced coprime precursor ratios** is at least

$$
\frac12\left(\frac{N}{C(H_0+1)e^J}-1\right)
=\frac12\left(\frac{2^r H^3}{C(H_0+1)}-1\right).
$$

Every reduced pair (a0,c0) is odd, z-smooth and h0=log c0<=H0. The collision properties persist under removing the odd gcd:

$$
0<y=1-a_0/c_0<e^{-J/2},\qquad
v_2(y)\log2\ge J/2-O(1),\qquad h_0\ge J/2 .
$$

The last inequality follows since c0-a0 is a nonzero integer. The CB87 elementary prime-alphabet estimate theta<=2z, theta<=r log z, M+1>=4z gives

$$
J-\theta\ge r\log2-3\log H.
$$

In particular the loss of r log2 in the collision budget leaves a positive surplus of order r, i.e. z/log z, by the prime number theorem. The exact A186/CB82/CB87 discounted radical calculation (including the O(log H) powering loss) therefore still applies: for each precursor selected below, and each eligible exponent u, the quantity h-log rad(abc)-sum_{p>z}(v_p(abc)-1)_+ log p is >=c0 z/log z for a fixed positive c0 and all sufficiently large H. The prescribed valuations and principal-unit calibration of the true dyadic half-nome are unchanged.

**Common exponent for exponentially many precursors.** For a chosen one of the two CB82 calibrations, group the reduced precursors by the prescribed s and the prescribed residue of w modulo q=2^(A+3), with A=floor(log_2(log H/loglog H)). The number of groups is polylogarithmic in H. Further group h0 by intervals ((1-1/(4log H))Hbar,Hbar] covering [log2,H0]; this adds O(log^2 H) groups. In one group there are exp((log2-o(1))r) distinct reduced ratios. Fix this group, its s, residue, and Hbar. Choose the prime w in the common interval

$$
(1-1/(2\log H))X<w\le X,\qquad X=H/(2^s\bar H),
$$

and in the common residue class modulo q. The conditions of CB92–94 remain valid: q is polylogarithmic, 2^s=H^o(1), X>=H^(3/5-o(1)), and log X is comparable to log H. The interval has only changed by a fixed relative constant factor; Siegel-Walfisz and the uniform two-form sieve of CB92 give the same order of candidate count and upper bound, with new absolute constants. Select CB94's excluded multiplier thresholds with sufficiently small constants for this common interval; at least a positive fraction of its prime candidates remains. For every member of the group, u=2^s w, h=u h0 then satisfies (1-1/log H)H<h<=H. Both calibrations are treated by separate groups and prime choices, not simultaneous congruences imposed on one triple.

**Uniform individual prime-contact cap by abundance.** Fix any such w, before selecting a specific precursor from its group. Let

$$
P=\exp((\log2)r/2),\qquad D_p=\lfloor 2H_0/\log p\rfloor+1.
$$

For every odd p with z<p<=P, both endpoints of every precursor are p-units, and their reductions as ratios modulo p^D_p are pairwise distinct. Indeed a coincidence gives a nonzero cross-determinant a0 c0'-a0' c0 of absolute value <e^(2H0), divisible by p^D_p>e^(2H0), which is impossible. A bad ratio for which p^D_p divides c0^u-a0^u must reduce to a root of X^u=1 in (Z/p^D_p)^*. The odd-prime unit group is cyclic, so there are at most u such roots, even if p divides u. Hence at most u ratios are bad for each p. The union of bad ratios over this entire range has size at most uP<=HP/log2, which is negligible compared to exp((log2-o(1))r). There is still an exponentially large set of choices of the reduced precursor for this w, all satisfying simultaneously

$$
\boxed{v_p(c_0^u-a_0^u)\log p\le2H_0\qquad(z<p\le P).}
$$

No independent random model of the contact orders is invoked. This is a new cap up to exp(c z/log z), but is not a full mass bound over that entire range. It also applies when p divides u; the total LTE charge from v_p(u) is already paid.

**New full mass bound.** For a candidate w, the primitive orders containing w are 2^j w. All corresponding primes have form 1+2^j t w. Put J_tail=ceil(log_2 rho) and

$$
Y=H^{6/5}(\log H)^9/\rho^2 .
$$

This is polynomially bounded and <P eventually. On the last J_tail factors the total number of possible multipliers t for p<=Y is O(Y Hbar rho/H), by the same calculation as CB96. Summing CB92's uniform two-form upper bound and using the bounded average of its singular factors gives mean number of possible prime forms O(Y Hbar rho/(H log H)) on the surviving CB94 pool. The error term is absorbed as before because the number of progression positions has polynomial size. This count is independent of which precursor is subsequently selected from the group. Choose w with count at most a fixed multiple of this mean, and then choose a good precursor satisfying the individual cap at all p<=P.

For completeness the A217 anchor and A221 joint scale truncations can be preserved on the **same choice**: run their nonnegative weighted prime-form incidence sums on the common pool with Hbar/2 in place of h0 in the depth numerators (i.e. use floor(H^2/((Hbar/2) Y_nu rho 2^i(i+1)^2(|nu|+1)^2))). These thresholds dominate the original h0-dependent ones on every member of the group. The expected truncated mass is still O(H/rho) by the same convergent allocations. The A217 fixed-anchor bounds are controlled by the original uniform H0 bound. Markov's inequality for the sum of normalized nonnegative quantities retains a positive fraction of the CB94 surviving candidates satisfying the prime-form count and all these original aggregate bounds. This includes the previous CB96 truncations, and does not use a simultaneous prime-pair asymptotic. The prime-contact exclusions may be paid at this stage on forms rather than actual divisors; constants change at most absolutely by using the common interval. The abundance of good precursors is established **for each** such w.

All p>z dividing abc are divisors of b=c0^u-a0^u. For the selected triple the full contact in the last factors up to Y is therefore

$$
\ll 2H_0\,\frac{Y\bar H\rho}{H\log H}
\ll \frac{H_0^2Y\rho}{H\log H}
\ll \frac H\rho ,
$$

since H0=8kappa^2 H^(2/5)/(log H)^4. Earlier dyadic factors have total mass O(H/2^J_tail) by CB90, and the w-free factors have total O(2^s(H0+log2))=H^(2/5+o(1)), with the entire LTE charge <=log u. These estimates include orders with j=0 and the case s<J_tail by taking empty earlier sets. Since h~H and the power-log cutoff is eventually increasing, we have proved on this actual calibrated family

$$
\boxed{\displaystyle
\sum_{z<p\le h^{6/5}(\log h)^9/(\log\log h)^2}
v_p(abc)\log p=O(h/\log\log h).}
$$

As usual the start of the asymptotic range is not claimed effective (the original Siegel-Walfisz input). Every residual min(d'_p,j^0_(p,k)) log p is bounded by the full contact, uniformly in all retained weights. This therefore removes all dense exceptional incidence contributions from this substantially enlarged range without a distribution theorem for cyclotomic orders. The weight abundance condition of A221 is unchanged: wherever the earlier common band has its required size, there is no further weight loss from the new full-contact bound.

The cap for individual primes extends much farther, but the sieve mass proof above is only polynomial range. Beyond the boxed cutoff the unrestricted high-order sum remains open. In particular the remaining dense-prime criterion of A225 is not proved in its entirety, and the fixed-precursor fact that a prime identifies at most one w cannot be carried across **different** selected precursors: our proof uses common prime forms, not such an identification. This is a new existence theorem in the same CB87 calibrated family, with varying precursor after w, retaining abundance and surplus; it does not prove the separate original-logistic AP151/AP157 estimate or any bound uniform in arbitrary triples.

## Verification and next gate

Executed exact Python computations on the new norm orbit and four overgroup systems, the short-class identities, and 20 uncarried odd-place jet cases at each of precisions 24 and30. All three scripts are in computations/CP-A40 and import the pinned CP-A39 routines; the norm orbit checker needs NumPy. Run from repository root with:

    python3 computations/CP-A40/check_extra_norm_orbit.py
    python3 computations/CP-A40/check_short_corrections.py
    python3 computations/CP-A40/check_uncarried_relation_jets.py

The other arguments are proofs on pinned coefficient and sieve inputs, not numerical extrapolations. No independent full splitting-field, raw supported coefficient, infinity degree sign, or Lean verification. A226 uses actual arithmetic inputs but does not compute d. A227-228 are finite ordinary arithmetic/de Rham comparisons, not a full supported comparison. A229 is a same-family sublinear full-contact range and abundant individual cap, not unrestricted scarcity. Main's CB100 is acknowledged for the actual coefficient-defined real norm.

1. Highest A-034: evaluate A223/CB101's prescribed F7 obstruction by genuinely global arithmetic, or construct that lift; obtain F9 stable-basis next b digit as in AP156. Do not retry the obstructed strict representative by adding short classes, and do not infer an actual quotient obstruction from the tested overgroup obstruction.
2. Connect AP160/162 and AKS31 to the actual original supported coefficients, genuine endpoint arrows and both cup homotopies, using retained relation filtration with its exact finite horizontal threshold. Compare the different smaller/full jet choices and pay their actual determinants.
3. Control the concentrated tail beyond A229's enlarged cutoff. Preserve the abundant precursor pool and exact dyadic calibration; coordinate the separate logistic incidence with C.
4. Prove an independent lower bound on CB100/CB98's actual degree, with the genuine compact-support infinity comparison and all conormal/free quotient/finite correction charges. The local signed determinant does not give the required global sign.
5. Preserve AT-0–14 and all AP4, GP, RAG-P1, ULS-P1, F0.8 gates; Carbon inactive. No absolute base identification or central positivity theorem passed.
