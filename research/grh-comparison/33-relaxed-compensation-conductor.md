# CP-057 / CB57 — Exact relaxed reciprocity compensation and its conductor layer

**Scope:** D/main, F0.5c. Keep the actual pure coefficients, actual indexed arithmetic quotient and reduced lattice of AP19–20/CB38–41/CB46, and AP70/AP83 dual extension. This refines CB52's *local tuple* compatibility and gives a stronger necessary integral condition on any global relaxed dual detector. It does not construct the required global relaxed Selmer lift or independent lower bound.

## CB57a. The reduced-dual layer cannot be supplied by integral off-coefficient pairings

Fix a coefficient prime ell. Write V=Sym^k H_ell(1), T its actual integral lattice, V^D=Hom(V,Q_ell(1)), T^D its integral Tate dual. Use the actual indexed classes g_a,g_b,g_c and marked plane P=span(eta,x_K) of CB51. Under the rational identification Q=U/P of AP70, denote the actual unmodified quotient lattice by Q^0_ell and the reduced lattice by M_ell=ell^{delta_ell}Q^0_ell, where delta_ell=1 at active ell and 0 otherwise.

Suppose y is a rational global pure dual class (we do NOT impose global lifting through AP83), whose localization y_ell annihilates the marked plane at ell. Its pairing with the localized indexed classes gives a functional phi_y on Q_ell. At each finite p different from ell let Lambda^D_p denote the actual rational image of integral H^1(Q_p,T^D). For any x in the original indexed lattice Lambda^U_ell, take an integral global representative, as permitted by the definition of that lattice. Every local cup pairing of that representative with an integral member of Lambda^D_p belongs to Z_ell by integral local Tate duality. Reciprocity on rational cohomology, at this same fixed coefficient prime, gives
\[
 \phi_y(\bar x)=-\sum_{p\ne\ell}\langle x_p,y_p\rangle_p.
\]
At potentially good off-ell places both rational spaces are zero (CB51); at infinity rational positive-degree Galois cohomology is zero. Only finitely many local terms occur. Integral torsion ambiguities do not affect these rational pairings.

**Claim.** If y_p is integral in Lambda^D_p at every p different from ell, then phi_y belongs to (Q^0_ell)^vee. In particular at an active coefficient prime this belongs to ell M_ell^vee, a sublattice of index ell in the actual reduced dual.

This follows from the displayed pairing identity for every member of the actual global indexed lattice, not just for D_k multiples of the standard basis. Thus even a global relaxed dual class integral only *away from the coefficient prime* cannot give a primitive functional on the reduced lattice at that prime. This obstruction is different from CB51, which says that an AP83 globally lifted dual gives the zero functional even rationally.

More generally, put e_{p,ell}=max(0,-ord_{Lambda^D_p}(y_p)), with zero assigned at a vanishing localization. The same proof gives phi_y in ell^{-max e_{p,ell}}(Q^0_ell)^vee. To obtain a primitive functional on M_ell at active ell, at least one off-ell localization must have e_{p,ell}>=1. The sum of the separately charged maximal off-place costs over all active coefficient primes is therefore at least log R_*. The analogous inclusion of all integral off-place dual functionals into the *unmodified* dual lattice holds on direct sums of weights, by applying the same argument to each integral indexed vector. It entails the reduced-layer index ell^r on a rank-r sum of complete line duals. This does not require the global functional at ell to be an unmodified integral local dual.

This is a necessary cost for a strategy producing primitive reduced-dual functionals with individually accounted off-coefficient local norms. It is not a lower bound for every comparison, for an arbitrary nonprimitive detector, or an identity of adelic norms across varying coefficient primes. A strategy may enlarge its off-place lattice, but then has to charge that change rather than invoke integrality of the old one.

## CB57b. Exact compensation minimum and logarithmic depth denominator

Retain CB52's notation
\[
 f_i=f(\eta\wedge g_i)=(-a-2b,\ 2a+b,\ b-a)_i/3.
\]
At active p different from ell, CB51 identifies the primal rational local H^1 with the valuation functional v_{p,ell}, and the actual dual with its linear functionals. Let I_{p,ell}=ell^{i_{p,ell}}Z_ell be the unnormalized valuation image of integral local H^1(T). In the actual even-weight Tate lattice on the original base (GT7), I is contained in Z_ell; if instead one works with split restriction and normalized extension valuations, the known splitting factor must be charged. We use the original-base lattice here. In particular the integral dual lattice is exactly I^{-1} in coordinates lambda_p such that its pairing is lambda_p v_{p,ell}. This follows from the perfect pairing of the free integral-image lattices, not from an assigned local norm.

For a prescribed local detecting functional phi with coordinate lambda on Q (f supplies the rational coordinate), compensation at the off-ell places must satisfy
\[
 \sum_{p\in S_i\setminus\{\ell\}}d'_p\lambda_p=-\lambda f_i .
\]
All three f_i are nonzero for the primitive triples in question. If one set is empty and lambda!=0, there is no solution. Otherwise put
\[
 m_{i,\ell}=\min_{p\in S_i\setminus\{\ell\}}
            (v_\ell(d'_p)-i_{p,\ell}),\qquad
 w_i=v_\ell(\lambda f_i).
\]
The following is an exact minimum over *tuples of local dual classes satisfying the indexed equations*, not over classes lifting globally:
\[
 \boxed{\quad
 \min\sum_{p\ne\ell}\log^+\|y_p\|_{\Lambda^D_p}
       =\log\ell\,\sum_{i=a,b,c}\max(0,m_{i,\ell}-w_i).
 \quad}                                                     \tag{57.1}
\]
Indeed a compensator of denominator exponent e_p has contribution of valuation at least v_\ell(d'_p)-i_{p,\ell}-e_p. If w_i<m_i, some contribution must have order <=w_i, forcing e_p>=m_i-w_i. The lower bound adds over the three disjoint sets. It is attained by placing the entire channel's scalar in one coordinate attaining the minimum m_i and all its other coordinates zero. The same proof gives the minimum of the *maximum* denominator exponent as max_i(m_i-w_i)^+. Negative orders of the normalized scalars are fully allowed.

Suppose now that each channel contains at least two active primes, so all off-ell sets are nonempty at every coefficient prime. Define
\[
 g_{i,\ell}^{\rm off}=\gcd\{d'_p:p\in S_i,\ p\ne\ell\},
 \qquad G_{\rm off}=\prod_\ell\ell^{\max_i v_\ell(g_{i,\ell}^{\rm off})}.
\]
For each channel fix any two distinct active primes p_i,q_i. If ell differs from p_i, the valuation of g_off is at most v_ell(d'_(p_i)); if ell=p_i use q_i instead. Consequently
\[
 G_{\rm off}\mid\prod_i d'_{p_i}d'_{q_i},\qquad
 \log G_{\rm off}=O(\log(2+h)).
                                                               \tag{57.2}
\]
This replaces CB52's global depth-lcm allowance log M' for the *local compensation compatibility* by a logarithmic one. It says nothing about the additional global Selmer lifting cost.

For an unmodified integral functional phi in (Q^0_ell)^vee, we have D_k lambda f_i in Z_ell because D_k g_i is integral globally. Also m_i<=v_ell(g_off) since I is integral. Thus multiplying phi by D_k G_off clears all local tuple equations simultaneously over the coefficient primes. If the functional is instead primitive in M_ell^vee, its extra reduced-layer denominator ell^{-delta_ell} must also be allowed. With off-place lattices enlarged by exactly ell^{-delta_ell}, the same small scalar D_k G_off suffices for indexed tuple compatibility. The original CB52 global localization criterion on the *full* primal cohomology is unchanged; solving these three indexed equations does not suffice.

### Three-channel conductor cost for primitive reduced functionals

At every active coefficient prime ell>=5, all f_i are ell-units: reduce the numerators when one of a,b,c is divisible by ell and use pairwise coprimality. Outside the support of 6D_kG_*G_off, the actual CB41 finite quotient lattice has f(Q^0_ell)=Z_ell, hence a primitive reduced dual has v_ell(lambda)=-1. Further m_i>=0 since D_k d'_p in I and D_k is a unit; m_i<=v_ell(g_off)=0. Thus the exact minimum in (57.1) is **3 log ell**, one off-place denominator layer in every channel. This holds for active ell outside that support even when there are exactly two active primes in a channel.

For every coefficient prime, the upper sandwich on the exponent of f(Q^0_ell) from (41.1) implies v_ell(lambda)>=-delta_ell-v_ell(D_k)+v_ell(u_0) for a primitive reduced functional. Since v_ell(f_i)>=-v_ell(3), formula (57.1) then gives the upper bound 3(delta_ell+v_ell(D_k G_off 3)) log ell on the *minimum*. Therefore, summing the independently minimized off-place norm budgets over the coefficient primes for such primitive functionals gives
\[
 \sum_\ell \mathrm{minimum}_\ell
   =3\log R_*+O(\log D_k+\log G_*+\log(2+h)).
                                                               \tag{57.3}
\]
This statement assumes at least two active primes in each channel. If one channel has a single active place, CB52 already excludes a nonzero relaxed global detector at that coefficient prime. The coefficient primes in (57.3) are independent tests; their sum is a diagnostic cost of this specific normalization and accounting strategy, not a constructed global dual family. Actual global lifts, when they exist, must cost at least these minima; their costs may be larger or there may be no lift at all. The formula does not forbid a different normalization, a bounded comparison that only detects a nonprimitive line, or a new arithmetic mechanism that accounts for the radical factor. It shows why integral compensation cannot simply be declared free.

## CB57c. Exact finite matrix for the off-coefficient valuation ideal

One can compute the ideals I_{p,ell} above directly in the actual tame Kummer coefficient; this supplies a useful local input to the relaxed criterion without an integral comparison theorem at the coefficient prime.

Let p!=ell be active, n=v_p(q)=2d'_p, and use the even-weight Tate identification of GT7 (or a split Tate curve). Choose a compatible tame pro-ell inertia generator tau, normalized so that the valuation-one Kummer cocycle has value one, and an arithmetic Frobenius lift F. In the Kummer basis of H_q, tau is the unipotent shear e_0 -> e_0+n e_1, e_1 -> e_1; F sends e_0 to e_0+u e_1 and e_1 to p e_1 for the actual integral cocycle u=c_q(F). On T=Sym^k H_q(1) include the additional Tate scalar p for F; write U and A for these actual actions. Other prime-to-ell inertia acts trivially on this even-weight coefficient, and wild inertia at p!=ell does not contribute to its ell-adic cohomology. Tame inertia H^1 identifies with T/(U-1)T by the value of the cocycle on tau. Its Frobenius action is p^{-1}A, since F tau F^{-1}=tau^p. Inflation-restriction onto the invariant coinvariants is surjective: the procyclic unramified Galois group has ell-cohomological dimension one on finite torsion modules, and passage to the integral statement follows by the finite-level exact sequences and inverse limits (the finite cohomology groups satisfy Mittag-Leffler). Equivalently use the usual two-generator tame cohomology complex. The top coordinate in these coinvariants is the actual unnormalized Kummer valuation.

The following integral falling-factorial basis is useful:
\[
 P_m=e_1^{k-m}\prod_{i=0}^{m-1}(e_0-i n e_1)
                \otimes(\text{final Tate frame}),\quad 0\le m\le k .
\]
It is triangular unimodular over Z_ell. Translation gives exactly
\[
 (U-1)P_m=mn P_{m-1}\quad(m\ge1).
\]
Consequently the inertia coinvariant module has free generator P_k and cyclic factors Z_ell/(n(m+1)) on P_m for 0<=m<k. Write the actual matrix of p^{-1}A-1 in this basis. Then I_{p,ell} is **exactly** the projection to the P_k coefficient of the kernel of this matrix on the coinvariant module: find the top scalars for which the k torsion-coordinate congruences are solvable. The free top equation is zero. These finite linear congruences over a DVR determine a rank-one ideal; they may be computed by valuation pivots or Smith normal form. All the torsion factors have finite exponent dividing n lcm(1,...,k), so
\[
 n\,\operatorname{lcm}(1,\ldots,k)\mathbb Z_\ell
           \ \subseteq I_{p,\ell}\subseteq \mathbb Z_\ell.
\]
If ell>k and ell does not divide n, I is the unit ideal. Another exact case: ell>k, a=v_ell(n)>0 and p=1 mod ell^a. Then modulo ell^a the normalized Frobenius is simply translation by u on the degree-k homogeneous polynomials; the inertia image is n times the positive-bottom module. The first adjacent coefficient forces k u times the top scalar to vanish mod ell^a. This is sufficient by taking just the corresponding multiple of e_0^k, because every further translation coefficient has an extra power of u. Hence
\[
 I_{p,\ell}=\ell^{\max(0,a-v_\ell(u))}\mathbb Z_\ell
\]
in this case. No assumption on the actual unit part of q is made outside the stated congruence hypotheses. In general u must be supplied by the actual local coefficient; the formula with the actual matrix is the finite test, not a universal depth-only formula.

**Verification and limits.** check_logistic_compensation.js verifies falling-factorial translation identities, the special invariant-top congruences by finite enumeration, the marked row unit test and the valuation minimum/gcd identities. These are exact finite algebraic models, not computed global Selmer groups or general local Galois cohomology. The cohomological identification uses the actual GT7/AP19 Kummer representation, standard continuous tame inertia cohomology, and local/global Tate duality as in CB51–52 (Milne, Arithmetic Duality Theorems, 2nd ed., I.2 and I.4). The remaining global lifting obstruction (52.2–3), integral lift costs from global H^2 torsion, and independent real norm are open. CB57 is a restriction on a specific relaxed-dual strategy, not a new degree lower bound or an AP4 attempt.
