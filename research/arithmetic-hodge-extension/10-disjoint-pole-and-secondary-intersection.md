# AHE20 — Disjoint pole sections and a secondary arithmetic intersection obstruction

CP-H04; H-002; F0.7a-H/F0.5c-H. On AHE12–14, high-dyadic Q-Frey family. This computes a genuine secondary intersection on the actual reduced blowup surface, without making the logarithm of the Chern deviation into a semipositive metric.

## 1. Exact geometry of the pole and its strict transform

Let L+R=H be the primitive positive gaps, with even member divisible by 16, and let t=L/H. Use AHE12's arithmetic surface f:X'->X=P^1_Z, the section P_t and its strict transform P'_t. For p dividing a gap G, put n=v_p(G), r=v_p(d_G) (r=1 at odd primes; r=2 or 3 at 2). The blowups follow the section at the relevant cusp through n-r stages; E^*_(p,i) denotes the total pullback of the i-th exceptional divisor to X'. AHE12 identifies the ordinary cotangent at the lifted section, including the dyadic index M=d_L d_R d_H=4N.

For any admissible interior lift u, AHE13 gives the rational pole
\[
\rho=\frac{L(H-u)}{H(L-u)},\quad
A=L(H-u),\ B=-Ru,\ C=H(L-u),\quad A+B=C.
\]
There is no u=L: d_H|u and gcd(L,H)=1, while d_H>1. Here rho lies outside [0,1] and is neither 0,1 nor infinity. Let g=gcd(A,B)>0. Then
\[
g=\gcd(H,u)\gcd(L,u)\gcd(R,H-u),\qquad M\mid g\mid LRH .
\]
This follows prime by prime, since the gaps are pairwise coprime and u obeys the actual progression. Use the primitive homogeneous point [A/g:C/g].

**Disjointness theorem.** The strict transforms P'_t and P'_rho on X' are disjoint, over Z and at the real/complex place as sections. More precisely at p|G the number a of shared blowup centers is
\[
a=n-\min(n,s),\quad
s=\begin{cases}
v_p(u)&G=L,H,\\
v_p(H-u)&G=R.
\end{cases}
\tag{20.1}
\]
Indeed at p|L, the original finite intersection length is n-min(n,s) by the determinant LRH/g (AHE13). If s<n, H and H-u are units and v_p(L-u)=s, giving v_p(rho)=n-s. For p|R use rho-1=Ru/[H(L-u)]; again the contact is n-s if s<n. At p|H use rho^{-1}=H(L-u)/[L(H-u)] and min(n,v_p(H-u))=min(n,v_p(u)). If s>=n the determinant has valuation zero, hence the sections are already disjoint at p. Otherwise the shared blowups are exactly a consecutive cusp blowups, in the coordinates obtained by dividing the original cusp parameter by p^i. The section t still meets the cusp when the pole leaves it, since s>=r>=1. Thus a<=n-r, so all of the intersection is removed by the actual sequence. At primes outside LRH the original determinant is a unit. This proves the theorem, including p=2 with the actual retained depth.

The total-transform formulas are therefore
\[
P'_t=f^*P_t-\sum_p\sum_{i=1}^{n-r}E^*_{p,i},\qquad
P'_\rho=f^*P_\rho-\sum_p\sum_{i=1}^{a}E^*_{p,i}.
\]
In particular the canonical pole section trivializes O(P'_rho)|P'_t integrally; the leftover exceptional tail has weighted length
\[
\sum_p(n-r-a)\log p=\log(g/M).
\tag{20.2}
\]
This is an exact reduced-conductor secondary geometry, not an inequality for the original normal degree.

## 2. A genuine degree-zero secondary class

Use the usual Fubini–Study metric on O(1) over P^1(C). For a primitive homogeneous point [a:c], its defining primitive linear form is cx-ay, with Euclidean coefficient length sqrt(a²+c²). Divide its Fubini–Study norm by this length to give the defining divisor the chordal-distance metric: the norm of the canonical section at another point is their chordal distance in [0,1]. This defines metrics on the divisor line bundles independently of any minimized Hodge splitting metric. The two metrics have identical curvature on the complex fiber. Equip vertical divisors with their canonical norm 1 at infinity. Denote the resulting arithmetic classes by hats.

Then the degree-zero difference has exact self-intersection
\[
(\widehat P'_t-\widehat P'_\rho)^2=-\log(g/M)\le0 .
\tag{20.3}
\]
Proof: both original section line bundles are O(1), so their difference is a metrically constant trivial line. Its arithmetic square is zero and its pairing with every vertical divisor is zero (by the arithmetic intersection formula for a constant metric and by restriction to the empty complex fiber of a vertical divisor). The total transforms of different blowup exceptionals are orthogonal; each has square -log p, since its normal line on the original exceptional P^1_Fp is O(-1). These identities follow recursively by the projection formula and f_*E=0, also for successive centers on earlier exceptionals. By the preceding transform formulas only the exceptional tail in (20.2) survives in the difference. This proves (20.3); in particular its nonpositivity amounts precisely to divisibility of g by M. No independent bound on height or on the Chern gradient follows from it. The calculation uses an actual algebraic divisor and smooth metrics, not the non-psh logarithm excluded in AHE18.

There is also a significant metric trap. Define h_FS(t)=log sqrt(L²+H²), and use the FS tangent metric on the normal of the original section. At a primitive [L:H] the tangent is Hom(O(-1),Q), where Q is the Euclidean quotient of the trivial rank-two lattice. Its arithmetic degree is 2h_FS(t). The blowups subtract exactly log(LRH/M), because each shared section center contributes log p. Consequently
\[
\deg_{\rm FS} N_{P'_t/X'}=2h_{\rm FS}(t)-\log(LRH/M).
\]
For the pole, the analogous degree is 2h_FS(rho)-log(LRH/g). These are genuine normal tangent degrees, not the FS metric on the LOG line B of AHE12. The actual normal metric of AHE12, dual to its evaluated ordinary cotangent with the Hodge/hyperbolic metric, has
\[
\deg_{\rm actual}N_{P'_t/X'}=\log M+\log(A_t/H)-\log\pi,\qquad A_t=4K(t)K(1-t).
\]
The exact difference of tangent degrees is
\[
\deg_{\rm FS}-\deg_{\rm actual}
=\log\frac{\pi(1+t^2)}{t(1-t)A_t}.
\tag{20.4}
\]
Indeed expand the two degrees, noting H²+L²=H²(1+t²), LR=H²t(1-t). The difference is bounded on every compact subinterval of (0,1), but grows like log(1/t)-log log(1/t)+O(1) at the cusp t->0, and likewise at 1. Thus even a new FS tangent estimate would require its metric cost at the actual section; treating it as uniformly negligible is false.

## 3. Consequences and limits

AHE12's actual degree still equals 2h_F-log N+log pi on the cotangent. The disjoint-pole construction provides a canonical finite trivialization of the pole divisor along the section and an exact degree-zero secondary self-intersection. However the secondary sign (20.3) yields only the already-known congruence g>=M; it does not yield the sought independent upper bound for the actual cotangent degree. AHE13's physical size is the norm of the logarithmic derivative of the horizontal section with its actual metric, not its value. Disjointness by itself gives no lower bound for that derivative.

A possible new route would be a relative second-jet/Chern comparison of the horizontal section with its actual derivative, retaining the nontrivial pole denominator and the metric in (20.4). This would require new arithmetic positivity beyond (20.3); no such class is asserted to be positive here. AHE21 supplies explicit counterexamples to a universal height-decreasing or near-split-preserving pole descent. This does not refute Milestone 2 or all uses of secondary arithmetic intersection theory.

Dependencies: AHE12–14 and the elementary blowup projection formula for Cartier divisors. The arithmetic pairing used in (20.3) is the standard Arakelov intersection pairing on the proper regular arithmetic surface with smooth divisor metrics; all exceptional terms and constant-metric terms are calculated above. No arithmetic Bogomolov estimate, abc, Szpiro, or target normal-degree inequality is assumed.
