# AP105–106 — Aggregate class-number bound and sharper summed/weighted root removal; actual marked lifting defect

C-015 at CP-059, late C-016 at CP-060. The class-number idea and finite tests below were developed before reading CP-060. CB67 independently obtains the same anchor and aggregate degree bound, and the nearly-linear cutoff. Credit CB67 explicitly. The root-removal summed estimate below improves the log-factor and cutoff bookkeeping; the larger-prime residual remains open. CB68 independently sharpens the projected integral lifting criterion.

## AP105. The class-number anchor and depth-weighted root removal

### AP105a. Intrinsic function and its common-parameter anchors

Use CB53's natural cyclotomic action, inverse-character specialization, and integral Coleman isomorphism on the even part of norm-coherent units. Use CB62's z=(1-zeta_(p^m))_m in the full norm-coherent Kummer module and its intrinsic specialization j^0_(p,k). For even b modulo p-1, b nonzero, the b-branch means tame eigenspace omega^{-b}, where the unit module agrees with the full module. Let nu_b be the actual integral Coleman measure of the projection of z to that eigenspace. Define on s in Z_p (x=omega(x)<x>)
    G_b(s) = integral omega(x)^(-b) <x>^(-s) d nu_b(x).
At positive even k in this branch, CB53 and CB62 give **exactly** j^0_(p,k)=v_p(G_b(k)), with infinity at zero. This is the integral-image local rank-one order, not a scalar after changing the local lattice. On the trivial branch use CB62's j^0=0, not a meromorphic normalization.

Let mu(a+p^N Z_p)=(-1)^a/2 with 0<=a<p^N, and F_b(s)=integral omega(x)^(-b-1)<x>^(-s-1) d mu(x) over units, as in CB53/54. Norm-coherent u=(1+zeta_(p^m))=(sigma_2-1)z in multiplicative/additive notation, and the Coleman measure of u is -x^{-1}mu in CB53's convention. Thus on the entire branch
    (omega(2)^(-b)<2>^(-s)-1) G_b(s) = -F_b(s).
This follows from the actual measure identity (not from division by a possible zero at a positive integer).

Put chi_b=omega^{-b-1}, an odd character of conductor p. Evaluate at p-adic parameter s=-1 keeping the even tame branch b fixed. Then
    F_b(-1)= (1/2) sum_(a=1)^(p-1) (-1)^a chi_b(a)
            = sum_(a even) chi_b(a)
            = (1-2 chi_b(2)) B_(1,chi_b),
    B_(1,chi) = (1/p) sum_(a=1)^(p-1) a chi(a).
For the last identity put A_chi=sum a chi(a) and permute a by 2a mod p: A_chi=2 chi(2) A_chi + p chi(2) sum_(1<=a<=half) chi(a), using oddness. The even-residue sum is the last chi(2) times the half sum. The smoothing factor evaluated at -1 is 2chi_b(2)-1, which cannot vanish in characteristic zero (chi_b(2) is a root of unity). Consequently
    G_b(-1)=B_(1,chi_b).                                    (105.1)
If using the inverse global sign for Coleman, the sign changes, not its valuation. This anchor uses no interpolated cohomology specialization at a negative integer. Unlike choosing a primitive-root unit smoothing, it takes the unsmoothed measure itself on its nontrivial unit branch and divides the actual identity for smoothing 2 only at the specified nonzero anchor. This independently agrees with CB67's primitive-root smoothing proof.

### AP105b. Aggregate Weierstrass degree bound

For b nonzero even put a_b=v_p(B_(1,chi_b)). This is a finite nonnegative integer: modulo p the numerator pB_(1,chi_b) is sum a^{-b}=0. For the missing b=0 exceptional odd character omega^{-1}, that numerator is -1 mod p, giving valuation -1. The classical relative class-number formula at prime conductor is
    h^-(Q(zeta_p)) = 2p product_(chi odd) (-B_(1,chi)/2).
The odd characters are exactly the chi_b, including b=0. Thus
    sum_(b even, b != 0) a_b = v_p(h^-(Q(zeta_p))) =: a(p).   (105.2)
The formula gives nonvanishing of every anchor. The elementary complex bound |B_(1,chi)| <= (p-1)/2 in each embedding gives h^- <= 2p ((p-1)/4)^((p-1)/2), hence a(p)<=p for all odd primes. This is not a class-number conjecture about the p-part.

The bounded integral measure nu_b gives a restricted power series in s. Its coefficient of s^n has valuation at least n-v_p(n!), by the exponential of -s log<x>; for p odd this is >=n/2. Write
    G_b(s)=p^(mu_b) U_b(s) P_b(s)
with U_b a unit on the closed unit disc, P_b monic integral distinguished in the restricted-series sense, D_b=deg P_b the largest index achieving the minimum valuation mu_b. Equation (105.1) implies mu_b<=a_b; coefficient growth implies D_b<=2mu_b. Consequently
    sum_b mu_b <= a(p),      sum_b D_b <= 2 a(p) <= 2p.       (105.3)
All sums exclude the trivial branch (intrinsic order identically zero). These are restricted-series degrees in the Z_p weight parameter; no bound on arbitrary Iwasawa lambda invariants is asserted. This is the needed improvement from O(p^2) to O(p) for the sum of branch degrees, independently also CB67.

### AP105c. Sharper root-removal mean and simultaneous summed budget

Use the single CB45/CB58 even band W=[L,2L] intersect 2Z, n=|W| comparable to L. Keep actual corrected active depths d'_p, with sum d'_p log p <=3h. On each nontrivial branch b the n_b members form a consecutive progression with unit p-adic step p-1; n_b<=L/(p-1)+1. Remove one closest weight for each root of P_b, with any tie breaking, and take their union. At most min(n_b,D_b) weights are removed on that branch. For every root alpha, the remaining weights with v_p(k-alpha)>=s, integer s>=1, number at most floor((n_b-1)/p^s). The ball is one congruence class of progression indices, and its closest index has already been removed if nonempty. Summing over s and adding at most one for the fractional valuation per point gives sum of remaining valuations <= n_b p/(p-1). This works over ramified extensions and for a root equal to a weight (the infinite order is then among the removed points).

Charge each removed weight its full depth; all others by n_b(mu_b+D_b p/(p-1)) on its branch. Using (105.3), the following bounds hold at **each** odd prime for actual intrinsic truncated orders, even if some classes vanish:
    number of exceptional weights <= min(n,2a(p)),
    sum_(k in W) min(j^0_(p,k),d'_p)
       <= (L/(p-1)+1) (1+2p/(p-1)) a(p)
          + min(n,2a(p)) d'_p.                              (105.4)
For p=2 raw order is zero. Add separated elementary term e=v_p(2^k-1) at odd p; its total over all primes per weight is <=k log2, by CB62. Do not separately add CB53's trivial-branch correction, already incorporated by CB62. For active odd primes <=B the unnormalized sum of truncated raw orders times log p is thus bounded by
    O(L^2 + L B + B^2) + sum_(p<=B) min(n,2a(p)) d'_p log p. (105.5)
Use a(p)<=p and Chebyshev sum_(p<=B) log p=O(B), sum p log p=O(B^2) for the first term. This is summed, not just per-weight. The mean is
    O(L+B+B^2/L) + O(h min(1,B/L)).                          (105.6)
No prime choices are made separately for the final family: each prime's auxiliary removal only estimates its contribution, after which we average over the SAME W.

Take B=floor(L/log^2(2+L)). Mean O(L+h/log^2(2+L)). By Markov, outside a proportion O(1/log(2+L)) of W the actual truncated mass from p<=B is O(L+h/log(2+L)). Indeed apply Markov beyond the uniformly bounded elementary factor: since L<=K_*=O((1+h)^(1/5)), L log L=o(h), the threshold h/log(2+L) gives the same deletion fraction. This gives CB67's nearly linear weighted cutoff, with a different and sharper average of nonexceptional values. More generally **any** B=o(L) gives density-one deletion with o(h) per-weight error, for instance take B=floor(L/log log(3+L)) and threshold of order h/sqrt(log log(3+L)); or take B=c_epsilon L for a fixed sufficiently small positive tolerance-dependent constant and use the corresponding Markov threshold. The selection preserves fixed-tolerance positive-fraction abundance of CB58 relative to the original cutoff by intersecting the same band's selections. The result controls the whole active-prime mass in this range, not only the subset selected by CB47.3.

For the stronger **summed** budget remove the union of per-prime root-removal sets (not whole bad branches). By (105.3) their total cardinality is O(sum_(p<=B) p)=O(B^2/log(2+B)), using the elementary Chebyshev prime-count bound. For remaining common weights the intrinsic summed mass is O(L B+B^2), smoothing summed mass O(L^2). Thus for any B with B^2/log(2+B)=o(L) we obtain negligible common deletion and O(L^2)=o(h) total at the AP20 cutoff. In particular B=floor(sqrt(L)*(log(2+L))^(1/4)) gives a larger simultaneous cutoff than CB67's sqrt L and an O(L^2) summed budget without its extra log L. This is NOT a uniform individual nonexceptional bound O(L), since the individual orders have been summed. The removed sets are effective by deleting on each branch the min(n_b,2a_b) largest *truncated* intrinsic values; (105.4) still holds since this minimizes the remaining truncated sum among sets of that size. The orders at depth precision are effectively finite via CB53/62. The anchor valuations can be computed by finite Teichmuller congruences with increasing precision; nonvanishing guarantees termination (also (105.2) with the explicit bound supplies a stopping precision).

### AP105d. Larger primes still open

Keep CB66 shallow-exception allowance and AP101's exact higher-layer deep residual. The unrestricted p>B tail is not bounded by (105.6). Formula (105.4) gives an actual all-prime data-dependent upper estimate using a(p) rather than p; for any additional finite set of active odd primes use its right side weighted by log p, or compute exact high-order layer counts as in AP101. It is not uniform for p arbitrarily larger than L. In particular the class-number bound O(p) does not imply a(p)=o(L) there, nor control where irregular branches intersect the occupied near-p interval. No Iwasawa mu- or lambda-conjecture, heuristic distribution or extrapolation of finite irregularity tables is needed in the controlled range. CB66+A158 still require a uniform estimate of the large-prime/deep/high-order mean; B can now be taken substantially larger. All marked/pure arithmetic costs remain.

### AP105e. Independent exact finite check of the anchor normalization

Reproduce: node research/additive-period-geometry/check_c24.js (standard BigInt). Executed the same run function in the ECMAScript tool isolate. For all 54 odd primes through 257, use Teichmuller lifts a^(p^4) mod p^5. Check finite residue permutation identity p sum_even chi(a)=(1-2chi(2))sum a chi(a), integrality/nonintegrality at exceptional character, and the mod-p Kummer congruence for nontrivial branch B_(1,omega^{-b-1})=B_(p-1-b)/(p-1-b) mod p. All nontrivial anchors had exact detected valuations at this precision. For 24 primes through 97 compute the generalized-Bernoulli product via an exact integer determinant: choose primitive root g, m=(p-1)/2, P(x)=sum_(j=0)^(p-2) (g^j mod p)x^j. Product over odd characters is det(mult_P on Z[x]/(x^m+1))/p^m; evaluate by fraction-free Bareiss and multiply by the relative class-number factor 2p(-1/2)^m. The integer product is positive and its p-valuation equals sum of anchor valuations. Counts: 3141 permutation checks, 3141 integrality checks, 3087 Bernoulli congruences, 24 exact class-number product checks (all passed). Examples h^-_37=37, h^-_59=41241, h^-_67=853513; at p=157 branches m=110,62 have valuation 1 each. These are exact finite algebraic checks, independent of CB67's tests; not computation of all local specialization orders or proof of the bound by enumeration.

Sources: CB53 Coleman measure computation and CB62 actual integral unsmoothing. Classical prime-conductor relative class-number formula; explicit formula cross-checked in R. Thangadurai, Adams theorem on Bernoulli numbers revisited, J. Number Theory 106 (2004), §4 eq.(3), DOI 10.1016/j.jnt.2003.12.006 (indexed full text checked, direct page-image retrieval failed). CB67's independent citation of Fukuda DOI 10.5802/jtnb.1195, p.136, retained. The proof uses the product and elementary complex absolute-value bound only.

## AP106. Marked projected lifting defect with specified denominator budgets

The new AP102 local non-de-Rham lattice and AP97 two-row relative triangle do not settle rational transversality CB63.6. Independently of the late CB68 result, the following projection argument separates exact integral scalar costs; CB68 now gives a sharper explicit discrete-boundary description of the same unexpanded defect.

At fixed coefficient ell use CB64's actual free local tuple lattice, rational annihilator Acal and image Ical of integral global dual. Both use integral-image lattices, allowing local torsion representatives to vary. Put
    A_m = Acal intersect {tuple y: y_ell annihilates P_ell},
    I_m = Ical intersect A_m.
Thus A_m includes FULL rational reciprocity constraints, not just the three indexed equations; its mark restriction retains both rows. I_m consists precisely of integral global image tuples satisfying these marks, because the condition is on actual localization. Let F be evaluation of ell-component on actual quotient indexed line Q_ell, equivalently projection to its functional. On these integral tuples CB57 gives F(A_m) subset of (Q^0_ell)^vee subset of M_ell^vee, including reduced-layer ell^delta_ell. Define A_m and I_m before taking F, not by freely choosing arbitrary local dual covectors. Since Ical is full in Acal, I_m is full in A_m.

If rational detection is impossible then F(A_m)=0 by CB63; no nonzero functional from this construction at any finite denominator. Otherwise F(A_m), F(I_m) are actual rank-one lattices. Write
    F(A_m)=ell^alpha M_ell^vee,
    F(I_m)=ell^(alpha+beta) M_ell^vee.
Then alpha>=delta_ell on this integral off-place budget. The exact additional exponent beta, beyond the rational-annihilator integral tuple image, is the length of the finite cyclic quotient
    F(A_m)/F(I_m) = A_m/(I_m + ker(F|A_m)).                 (106.1)
A_m/I_m injects into Acal/Ical, whose Pontryagin dual is K2/partial K1 by CB64. The dual of (106.1) is an explicit subquotient: restrict characters of Acal/Ical to A_m/I_m, then take those annihilating the image of ker F. In particular beta <= the ell-exponent of K2/partial K1 since (106.1) is cyclic. Relative to a primitive generator of F(A_m), the least scalar for integral-image lift is exactly ell^beta, not the exponent of all H^2 torsion. Relative to primitive reduced functional it is ell^(alpha+beta) in this normalization. Late CB68 computes alpha by the saturated primal quotient and the dual of (106.1) as partial K_W^loc/partial K_P^loc on the unexpanded budget; retain that stronger actual discrete description, not just our abstract subquotient. No independence of coefficient primes asserted.

The projection argument also accommodates individually specified denominator budgets without deleting the cost. If B_e is the enlarged local tuple lattice allowing ell^(-e_p) times actual integral dual lattice at each p (nonnegative integers e_p), let E=max e_p. Scale tuples by ell^E and replace A_m by its intersection with ell^E B_e; replace I_m by the intersection of this new submodule with Ical. Use the functional ell^(-E)F on the scaled tuples. Then (106.1) computes the exact projected defect when global classes are allowed a denominator ell^E, still with the individually imposed local budgets. Scaling is a bijection of these allowed tuples with the indicated submodule before projection. If F(B_e) is larger than M_ell^vee, image exponents relative to M_ell^vee may be negative; the least extra nonnegative scalar clearing a prescribed primitive reduced generator is then max(0,alpha+beta) in that fixed budget. These are exact lattice normalizations, not uniform bounds on sum of placewise norm costs. CB57's minimum indexed compensation remains necessary; AP92's independent global cup defects remain.

This separates AP102's local marked congruence, rational-annihilator lattice image (which may be zero), and projected global integral lifting defect. It does not show actual rational transversality, bound alpha/beta on all fibers, or give an independent real metric on the non-de-Rham quotient. CB60/61 and CB57 cannot be avoided by naming (106.1) an independent metric. D/main retains actual independent lower bound. No global detector or AP4.
