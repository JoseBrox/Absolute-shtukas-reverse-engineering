# AP192 — Sharp exceptional Kummer order and tail cutoff at all odd matching precisions

C39 / C-039. Extend AKS40's six unsplit thick exceptional tests on AP177/181/190, not the already split odd-Tor coefficient quotient of A245. This is an exact local unit result on the actual unsplit ambient exceptional algebra for every odd p, M=p^n and positive integer v. It does not evaluate the higher marked weighted pushforward.

Let B=Z_p[r]/(r^M-p) (the actual root DVR with r^M=p). The relative unit deformation is first specialized at its given marked value as in AKS40; the positive row contact is v=dl. Use the actual V-invertible exceptional chart before adjoining the second-root cover, whose equation is r^(Mv)=0. Its unit is U=1-r^v V. Precisely, work on
    T=(B[V,V^(-1)])^wedge_p / r^(Mv).
U is invertible there, and on the corresponding p-completed unsplit ambient algebra. On this chart the class kappa_M(U) in ordinary H^1_fppf(mu_M) has **exact order p^e**, where
    e=n-j_max,
    j_max=max({0} union {j: 1<=j<=n and v>M(j+1/(p-1))}).
For odd p, since p-1 does not divide M, equality at the boundary cannot occur for integer v. Equivalently
    e=max(0,n-max(0,floor(v/M-1/(p-1)))).
The six earlier AKS40 cases are e=n at v=1,5,2 for n=1,2, p=5. For larger v the result gives the exact decrease, eventually zero; this is not a uniform assertion of full order independent of contact.

## Lower bound on the actual unsplit chart

Restrict to the quotient of the DVR B[V,V^(-1)]_(r) by r^(Mv); this is also a localization of the finite thick exceptional chart before completion, since c is a power of p and completion does not change the ring modulo c. Its residue field is the imperfect F_p(V), and its uniformizer is r. The local Artin ring has trivial Picard group. If U^(p^t), 0<=t<n, is an Mth power of a unit on the original chart, it is so on this quotient. Lift its proposed root h to the DVR. Reduction gives hbar^M=1, hence hbar=1. Write h=1+r^s w, s>=1, w a unit, unless h=1 (which cannot be a root of the nontrivial unit below).

For any nontrivial principal unit of r-adic depth s, the pth power has depth
    F(s)=min(p s,M+s).
This follows directly by binomial expansion: all intermediate coefficients are divisible by p and the first and last terms have strictly smaller valuation than any intermediate term that could compete. The two displayed depths are unequal for odd p because (p-1)s=M is impossible. The leading residue of the pth-power difference is respectively wbar^p or wbar, since p=r^M. Thus on iterating, the depth is F^j(s), and the leading coefficient is wbar^(p^q), where q counts exactly the small-depth steps (p-1)s_i<M. Once a step is in the larger-depth range, all subsequent ones are too. The function F is strictly increasing on positive integers. Equivalently the j-fold depth is min_{0<=i<=j}(p^i s+(j-i)M), with unique minimizing i.

The target U^(p^t) has depth F^t(v)<=p^t v<Mv, so it is nontrivial in the quotient and its leading residue is (-V)^(p^q_t). Equality of h^M with it modulo r^(Mv) forces equality of these exact depths:
    F^n(s)=F^t(v).
By injectivity of F^t this implies F^(n-t)(s)=v. Let q0 be the number of small-depth steps in these first n-t iterations starting at s. The last t steps starting at v are exactly those for the target; hence equality of leading coefficients would require
    wbar^(p^(q0+q_t))=(-V)^(p^q_t)
in F_p(V). Taking the V-adic valuation of these rational functions shows q0=0: a higher p-power cannot have the prescribed valuation p^q_t. This is precisely where the *unsplit* imperfect residue field is used; specializing V to a finite constant or imposing V^M=a beforehand would invalidate this argument.

All first n-t steps must therefore be in the larger-depth range. Then v=s+(n-t)M and s>M/(p-1), proving
    v>M(n-t+1/(p-1)).
This is necessary for every t<n, not only t=n-1. No possible cancellation at the transition was omitted; the odd-prime hypothesis excludes equality in the two competing valuations.

## Upper bound with the actual principal-unit trivialization

If the displayed strict inequality holds, put j=n-t. The canonical convergent series on the actual unsplit p-completed ambient Laurent algebra
    R_j=exp(p^(-j) log(1-r^v V))
is integral: in normalized p-depth the divided logarithm has depth v/M-j>1/(p-1), and the exponential converges there. Its p^j-th power equals U. The same identities follow in the p-torsionfree completed ring by convergence of the power series, and reduce to the thick quotient. Thus R_j^M=U^(p^t). This proves sufficiency without choosing unrelated residue roots; the trivialization is the actual principal-unit one. The Kummer exact sequence injects the quotient of units by Mth powers into H^1(mu_M) even if an ambient Picard group is present. For t=n the class is of course killed by M. This proves the exact order formula on the stated chart.

The construction is natural in p-complete flat tests preserving r,b,V and the actual unit expression. In particular for v> M(n+1/(p-1)) it gives a genuine Mth root of U before passing to the exceptional quotient, and its Kummer nullhomotopy on the entire modified unsplit exceptional component (pull back this root from its ambient V chart). This is the sharp scalar cutoff on these charts for the ambient principal-unit argument, improving the sufficient v>=M(n+1) of AP170 at odd p. It does not prove that the *original raw* row class 1-Z becomes null: AP170's literal raw counterexample remains at arbitrary depth. It also does not identify the chosen root trivialization with either independently given higher marked homotopy or prove an actual supported infinite-tail transfer. At smaller contact this exact order is a distinct compensation requirement, not an assertion about the order of every weighted class after Gysin. The top augmentation of the actual weight-four section is a unit for l=1,p=5, but that does not make the higher raw support map or its secondary operation equal to this scalar test. At p=2 the depth equality can cause cancellation; no dyadic extension of the formula is claimed.

## Exact independent valuation checks

Run node check_c39_exceptional_order.js. It independently computes the valuations of every binomial coefficient of (1+r^s w)^(p^j)-1 for p=3,5,7 and n=1,2,3, j=0..n, depths s<=M(n+2), with BigInt exact integers. It checks the unique minimal term, its residue coefficient, and the iterated F/leading exponent. It then tests all v in the same interval and t=0..n-1 by looking for the unique possible depth s of an Mth root and checking the necessary V-adic exponent divisibility; this agrees with the exact strict inequality. The search bound suffices because s<=F^(n-t)(s)=v. All 10986 leading-term checks and 8134 inverse-depth tests passed, including the six actual p=5 exponents. The proof above establishes the actual unit roots and obstruction; the checks test its binomial/depth algebra, not a numerical higher syntomic or prismatic realization. No independent degree, next marked digit or asymptotic prime scarcity follows.
