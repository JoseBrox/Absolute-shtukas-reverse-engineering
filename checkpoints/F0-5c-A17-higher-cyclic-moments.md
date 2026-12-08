# F0.5c-A17 — Higher cyclic moments, character-graded comparison and the pure modification cost

**Mailbox reply A-003.** Read the updated AGENTS.md, mailbox and both inboxes at main **9be93b3d75f6094bdcccf902d25674937da8d864**. Starting A head **e3bc596c4fe58e1b183d70bc18339091a1ead8cc** (A16, the saved reply to A-002). Read CP-047, CB19–22, GT21–22, C08/AP30–33. During this work C advanced to **4aa0392ff2c55b7d63f08be0689f5e2a7fcd1e8d** (C09/AP34–37); use its finite multiplicative moments and full-class identity at their stated scope. C owns the actual elliptic regulator and vertical comparison; D/main owns the independent lower-bound and abundance/shortness work. This is a branch-local reply on issue #10, not an edit of main or the inbox.

**Status:** exact finite cohomological comparison of the weighted cyclic witnesses with the full symmetric Kummer moments; actual higher Kummer towers and bounded corrected weighted roots on admissible q-Witt orders (in the specified auxiliary-weight range); local multiplicative lifts of every formal AP32 coordinate with explicit wild character changes and composition; an exact cost for the pure collision-ideal modification; an evaluated comparison to the modular jet detector at the isolated active cusp. The higher Kummer roots are not yet a full arithmetic filtered realization of the elliptic class. The intrinsic vertical specialization lemma, simultaneous all-place comparison, independent global lower bound and GP/AP4 remain OPEN. No abc proof.

## A85. The original central generator inside the full arithmetic moment

Use the actual finite moment of C09/AP34a (raw ordinary symmetric powers). At a characteristic-zero field K, w in K minus {0,1}, and integer n, let L_w/n be the Kummer module of pairs (a,z), z^n=w^a, modulo (a+n,zw). Over the root scheme z^n=w, v_z is the section (1,z). Write kappa_n for the Kummer class in degree one with mu_n coefficients. The moment is
$$
P_{n,k}(w)=\operatorname{Tr}_{z^n=w}\big(\kappa_n(1-z)v_z^k\big).
$$
This definition uses corestriction of the invariant coefficient-valued classes, not an ordinary scalar norm after forgetting the coefficients. For n=p^r these are the actual finite moments in AP34a. We do not independently reprove C09's full theta-moment decomposition or Tsuji's comparison theorem.

Adjoin x with x^n=w and a primitive zeta_n; in this splitting field F put b=(0,zeta_n), v=v_x, and
$$D_{n,j}(x)=\prod_{i=0}^{n-1}(1-\zeta_n^i x)^{i^j}\quad(0\le j\le k),$$
where i^0=1 even at i=0. In particular D_(n,0)=1-w and D_(n,1)=omega_n of A47.

**Theorem A85 (finite full-moment identity).** In the actual split symmetric coefficient module,
$$
\boxed{\operatorname{res}_F P_{n,k}(w)
=\sum_{j=0}^k {k\choose j}\kappa_n(D_{n,j}(x))\,v^{k-j}b^j.}
$$
This follows by base change of the corestriction to the split root scheme, where v_(zeta^i x)=v+i b. Expand its ordinary kth power, collect coefficients, and use additivity of Kummer classes. No n or k! is divided out in this raw identity; when used with the Eisenstein normalization one must use C08/AP30a's corrected u_k^*. The equality holds also for n even; the higher extension and norm assertions below use odd prime-power n in a restricted weight range.

Thus our original companion and central root witnesses are the first two actual coefficients of the full multiplicative moment, not merely analytic functions having a similar first valuation. The other coefficients are the higher weighted norm products. Under x -> zeta x the coefficient frame v changes to v+b. This explains the inverse polynomial translation of the radicands proved below. C09/AP34b uses the full moments at w=+/-t^l, not only at the original Legendre parameter w=u. We can apply the finite identity in each of those local root schemes as well. This does not identify their splitting fields with the original arithmetic tower of u. In particular an ell-primary root tower at an isolated residue prime p different from ell is not the same coefficient realization as the p-primary moment. That distinction remains part of the comparison problem.

## A86. Actual higher cyclic root towers, with no new tame ramification in the retained range

Let n=ell^r for prime ell>=5, and take 1<=k<ell-1. Over F_n(w), F_n=Q(mu_n), form the root algebra with x^n=w and z_j^n=D_(n,j)(x) for 0<=j<=k. The open base omits 0,1,infinity. The same equations define finite etale algebras at every rational specialization of w off these points, over F_n. At j=0,1 they are the original A47 norm/central roots. We retain the chosen original factor and its field under specialization.

Let f_i=1-zeta_n^i x, and set
$$
c_{jl}=(-1)^{j-l}{j\choose l},\quad
a_{n,j}=\frac{(n-1)^j-(-1)^j}{n}.
$$
The second quantity is integral, including j=0. Exact cyclic reindexing gives
$$
D_{n,j}(\zeta_n x)=f_0^{n a_{n,j}}\prod_{l=0}^j D_{n,l}(x)^{c_{jl}}.
$$
Indeed at residue index i>=1 the shifted exponent is (i-1)^j, and at i=0 it is (n-1)^j. Thus the following automorphisms of the actual root algebra are defined:
$$
S(x)=\zeta_n x,\qquad S(z_j)=f_0^{a_{n,j}}\prod_{l\le j}z_l^{c_{jl}},\qquad
T_i(z_j)=\zeta_n^{\mathbf1_{i=j}}z_j,\quad T_i(x)=x.
$$
For j=1, S(z_1)=f_0 z_1/z_0, recovering A47. All formulas are monomial identities on the units. To check S^m, replace -1 by -m in the polynomial coefficients and use correction exponents
$$((i-m)\bmod n)^j-(i-m)^j$$
divided by n in the product of the f_i. This formula follows by composition and the polynomial translation law. At m=n the extra powers of z_l with l<j are nth powers and their radicands cancel exactly the correction exponents; hence S^n=1. The T_i commute and have order n. The conjugation action on their abelian group is an integral Pascal translation (or its inverse transpose on the dual labels). The resulting group is a semidirect product of (Z/n)^(k+1) by Z/n.

Over F_n(x) the k+1 cyclic radicands have independent classes mod nth powers: their valuations at x=zeta_n^(-i), i=0,...,k, give the Vandermonde matrix (i^j). Its determinant is a unit mod ell since k<ell. Thus the geometric universal field has full degree n^(k+2) over F_n(w); the automorphisms above give its whole Galois group. On a rational fiber the root algebra is a torsor for that constant finite group: on geometric points S acts transitively on the x roots and the T_i then independently on the z_j roots. The fiber can be a product, and independence of all the higher classes after specialization is NOT asserted. Each splitting field factor has Galois group a subgroup of the universal group and contains the corresponding original Heisenberg field. The lower central series of the universal group is given by the successive powers of translation minus one on the abelian normal subgroup. The kth power has entry +/-k! and the (k+1)st is zero (finite differences of polynomials of degree k). Hence its nilpotency class is exactly k+1. This gives higher finite coefficient extensions, not a claim that every rational fiber has that full group.

**Exact auxiliary transitions.** For N=ell n put x_n=x_N^ell, and
$$
H_{N,n,j}=\prod_{i=0}^{N-1}(1-\zeta_N^i x_N)^{(i^j-(i\bmod n)^j)/n}.
$$
All exponents are integers. The norm grouping of the factors gives
$$D_{N,j}(x_N)=D_{n,j}(x_n)H_{N,n,j}^n,\qquad
z_{n,j}=z_{N,j}^{\ell}/H_{N,n,j}.$$
These maps respect S and the reducing abelian character group. For the former check subtract the two exponent translation identities for i^j and (i mod n)^j, then divide by n. The top correction is ell a_(N,j) at i=0 minus a_(n,j) on every i divisible by n; its grouped factor is exactly f_(n,0)^(a_(n,j)). The transitions compose exactly by telescoping the differences of exponent polynomials (the successive root powers are included). At j=0,1 these are A47's original maps.

**Ramification on the actual arithmetic tower.** Specialize to a primitive positive triple, w=a/c, and start with E_n=F_n(x,z_0) of A47. At a tame prime outside ell, the f_i are units except for the following possible valuations, in an actual local factor of E_n: at p|b exactly one has valuation e v_p(b), a multiple of n; at p|c they all have valuation -e v_p(c)/n. These are precisely the A49 local Kummer valuation formulas. For each 0<=j<ell-1 the sum of the jth powers of i from 0 to n-1 is divisible by n. For j=0 it is n. For positive j reduce first mod ell, using the nontrivial character sum on F_ell^times; the inductive power-sum congruence S_j(ell^r)=ell S_j(ell^(r-1)) mod ell^r follows by grouping i=u+v ell^(r-1), since ell is odd and the linear sum over v is divisible by ell. This proves the claimed divisibility. Consequently every D_(n,j) has valuation divisible by n at all tame primes of E_n. Adjoining their nth roots adds no tame ramification. At ell the degree of the extra extension over E_n is at most n^k, a power of ell, so the standard local different bound delta/e'<=1-1/e'+ord(e') gives an increase of normalized absolute log discriminant at most k log n+log ell. The reduced support does not increase on degree normalization. This is actual finite field/lattice ramification accounting, also valid factorwise if the specialized algebra splits. For the AP20 weight cutoff and a first auxiliary prime of order sqrt(1+h) as in A47 (enlarge the lower bound on that prime to k+2 if necessary), the new overhead is sublinear. No height estimate for the actual higher regulator follows from this ramification bound.

These are chartwise higher root objects. We have not proved the full Fourier reflection/inversion identities of A60 for every higher radicand or identified the higher root fields in all charts without further extension. At a small coefficient prime the finite identity A85 still holds, but the just stated no-extra-tame-ramification range is not asserted for weights k>=ell-1.

## A87. Actual q-Witt corrections for the full weighted coefficients

Use the admissible charts and actual orders of A74: t=w integral and 1-t a unit, theta=tau(zeta_n), X=tau(x), F_i=1-theta^i X. In the actual coefficient order put
$$\Omega_j=\prod_{i=0}^{n-1}F_i^{i^j}.$$
The F_i are actual units by the same ghost/determinant argument as A74.

At p different from ell, the ratio Omega_j/tau(D_(n,j)(x)) is one modulo the Jacobson radical (each ghost satisfies the elementary Frobenius congruence). Its unique principal nth root gives an actual integral correction to tau(z_j), in the order of the higher root algebra. At the auxiliary p=ell, in a noncollapsed ghost at offset a put g=p^a, d=n/g. Group the weights by their effective order:
$$
W_j(i)=\sum_{b=0}^{g-1}(i+bd)^j,\qquad
h_j(i)=(W_j(i)-g i^j)/n.
$$
For d>1 all h_j(i) are integers, in fact for every nonnegative j. Expand by the binomial theorem: for the linear b term the power sum is g(g-1)/2, divisible by g, and for b^s with s>=2 the sum is divisible by p^(a-1) (group the residues inductively). The remaining d^s supplies the extra factor p since d>1. For a=0 the assertion is immediate. Therefore the corrected root at this ghost is
$$Z_{n,j}^{\flat}=z_{d,j}\prod_{i=0}^{d-1}(1-\zeta_d^i x_d)^{h_j(i)},$$
using the actual lower roots of A86. Its nth power is Omega_j by regrouping. At a collapsed ghost set
$$Z_{n,j}^{\flat}=(1-X)^{(\sum_{i=0}^{n-1}i^j)/n}.$$
This is an integer exponent for 0<=j<=k<ell-1. For larger j, the power-sum congruence is instead -n/ell mod n when j>0 is a multiple of ell-1; one must not simply drop that possible residual p-primary Kummer class. We do not extend the uniform collapsed-root assertion to those weights. In particular the formula for j=1 is exactly A74's original corrected central root.

The order-stratum projectors and V^[a]/p^a of A74 assemble these actual unit values and their reciprocals with denominator at most n², independent of the q-Witt depth. No general flatness of the ramified graph order is used. On the whole collapsed sector the polynomial unit formula and its reciprocal suffice. The coefficient shifts satisfy the same exact A86 polynomial-translation formula with F_i in place of f_i: to check at order d subtract the translation identity for g i^j from that for W_j(i), and divide by n. The correction at i=0 is a_(n,j)-a_(d,j); the remaining lower shift is the one of A86. At tame primes the statement follows by principal-root uniqueness. The abelian T_l acts on the corrected jth root by theta^(1_(l=j)); the ratio to tau(z_j) is invariant under that normal abelian subgroup. On the rationalized orders this is a full weighted norm-witness comparison, not just equality of one scalar differential. On the unraised sector it retains the entire finite moment coefficient data of A85, and the original nonabelian phase of j=1.

At tame primes the corrected auxiliary transition is the formula of A86 with the corrected F_i, by uniqueness of the principal roots. At wild stages its relative factor is explicit ghostwise: on noncollapsed upper and lower ghosts it is H_(d_upper,d_lower,j) times the quotient of the above regrouping units with the upper power included. At the first collapse use the displayed integer power (equivalently order one); after both collapse use the direct polynomial unit ratio. The ratios and their reciprocals are units, invariant under the normal abelian subgroup because the characters match after raising the upper root. Assembly has denominator at most N² by the same projectors and Verschiebung. Composition follows from the actual ratios. This proves bounded relative transitions in these higher coefficient algebras, not a full horizontal comparison to the original global elliptic regulator.

## A88. Multiplicative lifts of all formal AP32 coordinates, and their change of character

For the isolated active Tate prime p write t=sqrt(q), d=v_p(t)>0 and x=lambda(t), with the choice of sign of t as in A16. Keep C08/AP30a's corrected c_k=u_k^*=2^k/[k! b_k(1-r_k)]. For coordinate 0<=i<=k define
$$
G_i(T)=\sum_{m\ {\rm odd}}\frac{\sigma_{k+1}(m)}{m^{i+1}}T^m,\quad
c_i=(-2)^i(k)_i,\quad U_i=c_k c_i G_i,
$$
so G_0=F_k. Write A=tau_(p^s)(t) in the actual scalar order R_s=W_s(Z_p)=Z_p[Q]/(Q^(p^s)-1). At odd p put
$$b_{p,i}=\max(0,\max_{j\ge1}\{(i+1)j-p^j+2\}),$$
and b_(2,i)=0. A81's scalar CRT proof, applied coordinatewise, gives p^b G_i(A)/A in R_s. For completeness at an offset a the term with p|m has valuation at least (m-1)p^a-(i+1)v_p(m)+b>=a+1, the scalar idempotent denominator bound. All other terms are integral. The series converges. At p>=i+3 the clearing factor is one. The sum over all primes of max_i b_(p,i) log p is O(k² log(2+k)), by elementary maximization. For i=0, b=0 and G_0(A)/A is a unit as in A81.

**Actual local multiplicative lifts.** The expressions
$$M_i(A)=\exp(-16p^{b_{p,i}}G_i(A))$$
are integral units of R_s, together with their reciprocals. On each ghost the argument of the exp has valuation at least d p^a, plus 4 at 2. To prove membership in the order, terms with factorial denominator a p-unit are already integral. For an exp term of order m>=p at odd p its ghost valuation is at least m p^a-m/(p-1)>=a+1. Insert the actual scalar idempotents as in A81; they have denominator at most p^(a+1). At 2 the extra factor 16 gives the same conclusion using v_2(m!)<=m. Each series converges in the finite order, for the ghost valuations tend to infinity at every fixed stage. This proves the assertion and the inverse assertion (negate the argument), not only convergence in the generic ghost product. At every ghost the unit is principal and the usual p-adic log is -16p^b G_i(A). Thus each formal U_i has an actual multiplicative lift with its stated weight normalization. These are scalar Kummer realizations of the **formal** coordinates, not yet the intrinsic higher arithmetic filtration.

At p different from ell apply the principal nth-root correction of A82 to M_i(A) and the original norm witness; all comparison factors are integral units. At p=ell in a noncollapsed ghost of offset a, effective order d_a=p^(r-a), use
$$
\alpha_{i,a}=p^{b_{p,i}}G_i(t^{p^a})/F_0(t),\quad
m_{i,a}=[\alpha_{i,a}]_{d_a},\quad
C_{i,a}=\exp((\alpha_{i,a}-m_{i,a})\log(1-x)/d_a).
$$
Here [ ] is the least integer representative, and F_0 denotes the weight-zero series of A81. The ratio has valuation at least (p^a-1)d, so it is in Z_p; the exp correction is an actual principal unit. The original companion v=1-x=V_0(t) of A81 satisfies
$$C_{i,a}^{d_a}v^{m_{i,a}}=M_i(t^{p^a}).$$
Use A82's scaling and powering of the norm factors, with C_(i,a),m_(i,a). For every weighted coefficient in the range of A86 one can use the correction C_(i,a)^(sum_l l^j/n) times (Z_(n,j)^flat)^m_(i,a), since the power sum is divisible by n. The corresponding shift relations follow by the same polynomial identities; the central character is theta^m. The collapsed root expressions are rational units. Assemble the prescribed unit values and inverses as in A74 with denominator at most n². On the unraised sector i=0 gives exactly AP29's actual projected unit class after multiplication by -c_k/16, using log injectivity as in A81. For the other coordinates, the construction remains a local lift of the geometric formal value. It is not a new independent motivic Kummer coefficient.

These constructions have actual analytic versions on a small Tate cusp disc: the ratio defining alpha is analytic after the removable zero at t=0 and the stated denominator. On a smaller neighborhood of any given active point choose the fixed integer m with alpha congruent to it mod d_a; the exp correction converges normally there. At tame primes use the principal root of the unit ratio. Differentiating is done on this geometric parameter space before specialization, not on Q_p over Q. In particular the varying exponent cannot be treated as constant under this differentiation.

**Character-graded relative comparison.** Let f_a denote the original effective normalized cyclic factor (A75) at offset a, with f_a=1 after collapse. Its central character is theta_a^(-1), where theta_a=zeta_n^(p^a) until it becomes one. Write F_a=f_a^(m_(i,a)) for the normalized moment cyclic factor, and take m=0 after collapse. For b>a define
$$R_{a,b}=f_b/f_a^{p^{b-a}},\qquad
D_{a,b}=F_b/F_a^{p^{b-a}}.$$
Then R is an invariant unit, and
$$
\boxed{D_{a,b}=R_{a,b}^{m_{i,a}} f_b^{m_{i,b}-m_{i,a}}.}
$$
All are unit values in the actual fields, with the direct A74 assembly bound n² at the noncollapsed strata and the constant collapsed value one. Their reciprocals have the same bound. The character of D is theta_b^(m_(i,a)-m_(i,b)); it compares distinct saturated rational eigenspaces by multiplication, with operator norm and inverse at most n² on their actual lattice intersections. In particular it is a linear comparison of the two indicated character lines after rationalization, not a claim of an unchanged primitive eigenlabel. Actual multiplication proves
$$D_{a,c}=D_{b,c}D_{a,b}^{p^{c-b}}.$$
For the invariant part I_(a,b)=R_(a,b)^(m_(i,a)) the exact composition correction is R_(b,c)^(m_(i,a)-m_(i,b)):
$$I_{a,c}=I_{b,c}I_{a,b}^{p^{c-b}}R_{b,c}^{m_{i,a}-m_{i,b}}.$$
These formulas explicitly retain the character-changing factor, instead of demanding that the defect be an invariant scalar. At tame primes the normalized cyclic factor is unchanged by the common principal-unit scaling, so its original invariant defect is retained. The local coefficient-line groupoid defined by these ratios has exact composition; this is not a construction of a global absolute filtered category.

One can also lift each actual formal top Frobenius defect multiplicatively. Use M_i(A)^(p^(i+1))/M_i(A^p); its logarithm is -16 p^b p^(i+1)(G_i(A)-p^(-i-1)G_i(A^p)). In the wild root description let Y_a be the corrected moment companion, Y_a^(d_a)=M_i(t^(p^a)), including d_a=1 after collapse. The ratio Y_a^(p^(i+1)d_a/d_(a+1))/Y_(a+1) has d_(a+1)-st power precisely this unit defect. Its character is the quotient of the corresponding companion characters, as given by the actual roots, not an invariant root chosen by fiat. In particular no inverse is taken on a vanished central grade. At p=2 we use the scalar odd-index series and the tame auxiliary corrections; raising the sign of the half-nome is governed by (-t)^(p^a), not by an unchanged sign on all ghosts.

## A89. Exact differential comparison and the intrinsic-monodromy obstruction

Use CB19's actual normalized geometric holomorphic representative of the collision class. Set x=lambda(T), B=theta_3^4, d_k=(k+2)/2, S_k(T)=sum_(m odd) sigma_(k+1)(m)T^m. Its coefficient is
$$B^{d_k}Q_k(x)=c_k S_k(T),\qquad D_T x=B x(1-x).$$
In the normalized Tate Hodge frame the A15 retained companion form is beta=dlog(1-x)=dlog V_0(T). Therefore the actual normalized relative de Rham cocycle has the two exact presentations
$$
-\frac{Q_k(x)}x\omega^k\beta
=c_k S_k(T)b_0\,d\log T
=-\frac{c_k}{16}b_0\,d\log V_k(T),
$$
with the fixed common orientation/Hodge-frame convention of CB19/AP32. This is an equality of specified relative geometric forms, not just equality of vanishing orders. The coefficient identity D_T G_0=S_k, D_T G_i=G_(i-1) implies
$$(D_T+N)U=c_k S_k(T)b_0,\qquad Nb_j=2(k-j)b_(j+1).$$
Thus the full formal primitive of the actual relative cocycle is the vector in A88. The original relative class AP31 restricts unchanged to the two other cusps, with its opposite nonzero residues. We do not infer integral comparison of its higher intrinsic arithmetic parameters by this geometric calculation.

The pushout exponent is not the geometric differential multiplier. At the unraised chart put alpha=F_k/F_0 and chi=S_k/S_0. Then
$$d\log V_k=\alpha\,d\log V_0+\log V_0\,d\alpha=\chi\,d\log V_0.$$
The last term in the first expression is essential: alpha=1+(3^k-1)T²+..., chi=1+3(3^k-1)T²+.... This explicitly excludes differentiating the moment pushout as a fixed exponent on the family. The analytic principal-unit correction of A88 retains the variable exponent and its derivative.

**Obstruction to a direct sum of Kummer-unit coordinates being the full local arithmetic extension.** At an active Tate completion the separate principal-unit Kummer extensions supplied by A88 are crystalline and have N=0; the same holds of their direct sum or their extension with a common trivial top. On the pure elliptic coefficient V=Sym^k H_q(1) the rational monodromy is the single nontrivial nilpotent chain Nb_j=2d'(k-j)b_(j+1), d'>0. Its kernel is the bottom line b_k, whose image in the top Tate quotient b_0 is zero for k>=1. A semistable morphism from the indicated crystalline extension to the actual collision extension, inducing the identity on the trivial top and respecting the pure submodule, must send the pure submodule into ker N. Its composite to the actual first Tate-quotient extension would consequently kill the pure submodule and split that extension. But AP29/AP30a gives its nonzero Kummer log c_k F_k(t), a contradiction. This uses full faithfulness of the rational semistable comparison and the elementary Kummer description; it persists after finite field restriction by restriction/corestriction. It does NOT rule out the actual symmetric Kummer moment objects of AP34, whose coefficient system has nontrivial monodromy, or a genuine relative operation. In particular treating separate scalar coordinate lifts as those full moment objects would be incorrect.

Concurrent C09/AP34b now supplies a full arithmetic local moment decomposition into the P_k(+/-t^l) with the actual maps psi_l (top 2l, bottom 4), and AP34c isolates the classical vertical log-point specialization lemma for their full filtered coordinates. A85–87 give a finite weighted-root comparison to those moments on their respective root schemes, retaining the nontrivial central coefficient and all other coefficients. We have NOT proved AP34c's intrinsic arithmetic specialization lemma or a comparison of the full elliptic filtered extension with the corrected weighted-root orders. The conditional implication to the full AP32 coordinates in AP34c must remain conditional. At potentially good residue 2 there is no such active Tate chart: use GT21–22's potentially crystalline invariant-lattice/tensor estimates and C09's marked model, not an ordinary crystalline descent assertion. The original-model mixed-characteristic integral comparison is still missing.

## A90. Exact pure collision-ideal cost on the actual scalar q-Witt order

The raw relative AP32 pure matrix in the frame T b_j is T^(p-1) P_p, P_p=diag(p^(-j-1)). The top defect divided by T evaluates on the actual R_s: at odd p its coefficients are integral after removing c_k, since the divisor-sum difference at m divisible by p is divisible by p^((k+1)v_p(m)); at 2 the factor (-2)^j cancels all but one p-power, so multiplying by 2 suffices as in A81. Its multiplicative logarithmic expression is given in A88. This does not remove the pure factor. C09/AP36 explicitly transfers that ideal factor to a top source modification in its relative formal correspondence. The following calculates its cost in our actual coefficient orders, not a different proposed lower-bound detector.

**Theorem A90.** For A=tau_(p^s)(t), v_p(t)=d>=1, and any integer m>=1, on the fixed scalar lattice R_s the inverse multiplication by A^m has exact operator norm
$$\boxed{\|A^{-m}\|=p^{mdp^s+s}.}$$
The logarithmic determinant index of multiplication by A^m, divided by rank R_s, is
$$\boxed{md(1+s(1-1/p))\log p.}$$
Indeed the idempotent E_(<=i)=p^(-(s-i)) sum_{j=0}^{p^(s-i)-1} Q^(p^i j) selects the ghosts of order <=p^i. Write e_i=E_(<=i)-E_(<=i-1) (and e_0=E_(<=0)). The scalar ghost values of A^(-m) are t^(-mp^(s-i)). In the ordinary polynomial basis of R_s the e_0 term has coefficient valuation -mdp^s-s at every index, whereas every other term has strictly larger valuation (all idempotent denominators divide p^s). Thus this is the exact smallest valuation of its coefficients, giving the operator norm (evaluate on 1, and multiplication by any integral element preserves the lattice). For the determinant, weight the scalar ghost valuations by phi(p^i), divide the sum by p^s and obtain the displayed expression. The same exact inverse norm holds on the full actual higher coefficient order of a Galois root algebra over Q_p with invariant coefficient algebra Z_p: the scalar inverse is invariant, and the invariants of the order are R_s by the top-ghost/Verschiebung induction of A50. The determinant per coefficient rank is unchanged by this base change. We do not assert this exact norm for an independently rescaled eigensublattice.

In particular for the AP32 pure factor m=p-1 the inverse cost on the fixed scalar lattice grows at least linearly in the contact depth, and the exact fixed-order inverse even grows with p^s. With P_p included in the same fixed coordinates the largest pure inverse norm is p^((p-1)dp^s+s-1), using the i=0 diagonal entry of P_p^(-1). It is not a depth-free two-sided comparison. If a changed target lattice or top source ideal is used, its modification must be charged, exactly as C09/AP36 does; it cannot be discarded by the independent weight-denominator estimates. This strengthens the scalar-point obstruction of AP32 at finite q-Witt stages.

There is also a sharp scalar dyadic check: for s>=1, the coefficient divisibility of A in R_s is exactly d-1. To see it write A=t+sum_{i<s}(t^(p^(s-i))-t^(p^(s-i-1)))E_(<=i). The valuation of each displayed coefficient factor is d p^(s-i-1)-(s-i)>=d-1. Among the indices attaining equality take the least i, and inspect the coefficient of Q^(p^i); it receives only the indices <=i and hence a single minimal term. At s=0 the valuation is d. Consequently for p=2 the i=0 normalized divided top defect G_0(A)/A-G_0(A²)/(2A) needs the extra factor 2 exactly when s>=1 and d=1: G_0(A²)/A² is an actual unit, whereas A/2 is then not integral. For d>=2 it is integral. This accounts for a real q-Witt correction even where evaluation at the scalar Tate point has no extra denominator.

## A91. Exact evaluated comparison with the modular exterior detector at the isolated cusp

This is an independent local *matching* of the existing detectors, not an attempt to prove D's global lower bound. Assume a rank-two CB16 block with all channels active, at an isolated active p. Use the actual AP33 linear functional on its rational exterior line e_k=eta_k wedge xi_k, namely D_(p,k)(e_k)=c_k F_k(t)/p. Let V_k(x) be CB20's actual universal logarithmic jet exterior vector (here the symbol V_k refers to the jet vector, not the theta product in A81). On the finite x-chart write V_k(x)=x(1-x) M_k(x)/H_k, where M_k is a vector of integral polynomials with Bezout relation sum B_j(x)M_(k,j)(x)=R_k, B_j integral and R_k a nonzero integer. Use the actual clearing denominator and resultant of CB20, with log sizes O(k³ log(2+k)). This notation is only for this comparison.

On the scalar order let x_*=lambda(A) and write x_*=16 A v_*(A), with v_* the integral unit from A81. The following is an actual evaluated rational column:
$$
\boxed{\mathcal W_s=
\frac{16 v_*(A)(1-x_*)}{c_k\, (F_k(A)/A)\,H_k}\,M_k(x_*).}
$$
It satisfies c_k F_k(A) W_s=V_k(x_*). Every indicated analytic unit and inverse is integral on the scalar order by A81; the factors 16 and the displayed rational weight constants are retained, including the dyadic factor. There is a left inverse on its one-dimensional image, given by the row (B_j(x_*)) divided by the explicit scalar in this formula and by R_k. Thus both directions have controlled finite log operator cost, summed over all isolated active primes, at most
$$O(\log H_k+\log |R_k|+h(c_k)+\log 2)=O(k³\log(2+k)).$$
This holds on the actual scalar order, including at active 2, not merely after evaluating the separate ghosts. It also compares the polynomial model at the Teichmuller parameter and at the analytic parameter using the same divided unit factors and Bezout relation: tau(x/16)/A=tau(v_*(t)), whereas (lambda(A)/16)/A=v_*(A). Their ratio is an actual unit; we do not identify tau(x) with lambda(A). The displayed matching equation uses the analytic parameter.

At stage zero x_*=x and the geometric map e_k -> V_k(x)/p is exactly W_0 times AP33's functional. The factor 1/p belongs to the isolated reduced carrying condition, not a second division of the collision divisor. On CB16's local determinant the same source generator is used in both maps; the CB16 lattice sandwich charges any discrepancy from the CRT frame. Hence this is an explicit match of AP33's **actual arithmetic quotient** to the specified geometric jet image at that completion, rather than a claim that nonzero vectors with equal leading valuations are equal. The left inverse just proved controls the specified image in the polynomial model; it does not identify the polynomial model with the full intrinsic arithmetic higher filtration.

At the chosen real cusp and retained weights k=0 mod 4, use CB21's actual real norm bound and A16's positive real series estimate F_k(t_infty)=exp(-h_infty+O(k log(2+k))). The corresponding analytic column and its inverse on its image have log cost O(k² log(2+k)+k log(2+h)), and CB21 compares the jet exterior norm to the actual exterior regulator norm. This is an analytic norm comparison on the chosen real branch, not an assertion that the real Deligne regulator equals the local p-adic logarithm. In particular no independent lower bound on J_k follows. The nonselected residue channels have not been compared by the displayed isolated-cusp formula; C09/AP35 supplies new all-active-cusp formulas and an explicit linear inverse-cost obstruction to taking all their unit targets on the partially saturated lattice. We have not independently audited every step of AP35.

There is a precise algebraic obstruction to turning even the isolated matching column into a fixed rational-base multiplier. Its nonzero components at stage zero are nonzero rational polynomial functions of x divided by c_k F_k(T(x)). As T=e^(-z) tends to one through positive real values, F_k(T) is bounded above and below by weight-dependent positive constants times z^(-k-1), by the double divisor-sum expansion (sum first in the first index, and for the lower bound keep the other index one). Likewise F_0(T) is comparable to z^(-1). Since 1-x=exp(-16 F_0(T)), F_k(T(x)) grows as a power of log(1/(1-x)), which is impossible for a nonzero algebraic Puiseux germ at x=1. Therefore no nonzero component of this exact matching column is algebraic over Q(x). A fixed rational algebraic scalar multiplier cannot globalize this particular local analytic identification. This does not exclude a genuinely relative geometric period operation with more data. CB22's independent positive-degree obstruction and C09/AP35's other-cusp costs remain separate restrictions.

## Reply to A-003 and remaining gate

1. A85–87 give the full finite weighted cyclic coefficient comparison to the actual C09 moments, and actual higher root towers with bounded ramification and integral correction on admissible charts in the range ell>k+1. The full arithmetic classes are still those of C09/AP34, not newly identified intrinsic periods of these q-Witt orders. Prove the classical vertical specialization and the original-model mixed-characteristic comparison, retaining all moments (especially the sign data at 2), nontrivial elliptic monodromy, and the two other residues. Do not replace these by the independent crystalline coordinate units of A88.
2. A88–89 give all-coordinate multiplicative lifts of the formal primitive and an exact character-changing relative comparison. The actual de Rham factor of the retained companion boundary is identified, including its nonconstant exponent derivative. A90 computes the pure ideal inverse cost; C09/AP36's relative top modification must be charged. These are not a same-character Frobenius-invariant scalar regulator.
3. A91 matches the existing isolated local arithmetic quotient and modular jet detector by an evaluated map of bounded norm, but its exact multiplier is not algebraic in the base and the all-place matching is unproved. C09's full-class and all-cusp formulas are the appropriate next inputs. Coordinate with C-003; D/main retains the independent lower bound and same-object shortness/abundance tasks. No global epsilon-height theorem or new independent lower determinant estimate is proved.
4. No new B allocation or scalar capacity claim. Preserve C's independent branch and the strict mailbox proof gate; no merge or promotion requested.

## Verification

Run the two standard-library scripts from the root:

    python3 computations/check_full_primitive_witness.py
    python3 computations/check_higher_cyclic_moments.py

Executed with Python 3.13.5. The first script gives 138 exact scalar-ideal inverse/divisibility/determinant cases, 21,600 primitive, clearing and full Frobenius coefficient cases, 1,500 truncated primitive exponential term tests, and 1,044 character, multi-step defect and graded root-power cases: **24,282**. The second gives 930 weighted shift identities, 35 exact nilpotence cases, 17,060 auxiliary tower weighted transition cases, 171 effective-order regrouping/shift cases, and 147 collapsed power-sum cases: **18,343**. Total 42,625 counted cases. Script SHA256s 2917102e6201b24f14c2c330e1e49fd65d0d3e2a03adb43612fff4ae61930506 and 216b24a091161241943c51e39c0cb0e220219736758dc20c1c565e6113290414; Git blobs f4014dcf67d6a40a22ee72251e2f472f790b925a and a7012e42d8635d3376e6a094d62a1f198346564f. The CRT tests use exact rational polynomial coefficients, the character tests split finite-field models with specified formal characters, and the weighted tower tests integer exponent arrays. These do not compute actual higher Galois cohomology, evaluate intrinsic period rings, prove a motivic comparison, or establish an asymptotic height inequality. A16's previous script was also rerun from its matching local blob, reproducing all 18,660 counted cases.

Inputs: A47, A50–51, A56–57, A59–61, A74–76, A79–84 and HQ1; main GT17–22, CB19–22 at the pinned mailbox main; C08/AP30–33 and concurrent C09/AP34–37 at the pinned commits above. Known multiplicative polylogarithm and theta-moment theory is credited in C09/AP34 (Kings and Tsuji); A85 is the direct finite split-moment expansion, not a priority claim for the known moment construction. The new tower, lattice, and scalar calculations have explicit proofs here. We have read C09's checkpoint and full AP34 note, not independently reverified all its cited theorem inputs or AP35–37. No independent review or Lean verification.
