# AHE24–26 — Uniform restricted separation with growing shadows, an exact compact CM target, and the inverse-target barrier

CP-H05; H-004 (CP-082), F0.7a-H/F0.5c-H. On AHE1–2 (accepted in CP-HM1 on semistable Q domain), AHE5–7,14,19,22. No abc/Szpiro, GP, target conductor bound or conjectural transcendence theorem used. The lower bounds below concern the full physical size. No general Milestone 2 claim.

## AHE24. Deep cusp: polynomially growing shadow denominators with fixed support

Let L+R=H be an actual high-dyadic primitive Frey triple as in AHE14, t=L/H, D=H/d_H. The effective moduli d_G of AHE14 divide the actual gaps; an admissible interior lift has u=d_H j, d_L|j, d_R|D-j. Write P/Q=u/H in lowest terms, so Q|D, d_L|P, d_R|Q-P. Let S_lift=exp(s_lift)=4K(t)K(1-t)|f(t)-P/Q|/pi. Reflection is allowed in the real-size formula. The minimum over all such lifts (including exterior, which have norm >1) is the extension size.

Fix kappa>0 and a finite support S_0 for LR. Let C_0=C(S_0) be an effective positive exponent in the inhomogeneous Baker–Stewart bound of AHE19. Then, for t<=H^(-kappa), Q<=H^theta, and
\[
 (C_0+1)\theta<\min(\kappa,1),
\]
the actual physical lift satisfies, for every eta strictly between (C_0+1)theta and min(kappa,1),
\[
 S_{\rm lift}\ge c_{\eta,S_0,\kappa,\theta}H^{-\eta}
\]
for sufficiently large H. Thus for any fixed delta with 2(C_0+1)theta<delta<2 and a choice of eta<delta/2, eta<kappa, one has s_lift>=-delta h_F-O(1). In particular this is a genuine bound with unbounded (polynomial) shadow denominator; the exponent may be extremely small. It controls the **full extension minimum** if the minimizing shadow satisfies the conditions, e.g. if D<=H^theta, or if all lifts in the complementary range are separately controlled.

Proof: AHE19's uniform complementary elliptic-integral expansions give, with ell=log(16R/L),
\[
 |P\ell-Q|\le C Q(S_{\rm lift}+t\ell).
\]
The rational-logarithm linear form is nonzero by Hermite–Lindemann: exp(Q/P)=16R/L would be a rational value at a nonzero algebraic argument. All prime logarithm bases belong to S_0 union {2}, and all integer coefficients, including the constant -Q, have magnitude at most C Q log H. The inhomogeneous bound in Baker–Stewart §2, pp.153–154 gives
\[
 |P\ell-Q|\ge c (Q\log H)^{-C_0}.
\]
It follows that S_lift >= c'Q^(-C_0-1)(log H)^(-C_0)-C't ell. The first term dominates the last for the indicated range, and gives the displayed power bound. Since the actual stable height satisfies h_F=(1/2)log H-O(log(2+log H)) (AHE5/14), choose the strict delta slack as stated. The constants are effective after specifying the fixed support and strict exponents.

There is also a variable-support version with an explicit sufficient budget: take the primes of 2P(Q-P) as bases (and add a spare fixed base if needed), integer coefficient-height bound B=max(8,C Q log H), A_i=max(8,p_i), Omega=product log A_i, Omega'=Omega/log A_n. For n>=2 the exact inhomogeneous exponent is E=(16n)^(200n) Omega log Omega' (degree 1). If, uniformly in a subfamily,
\[
 E\log(B\Omega)+\log Q\le \eta_0\log H,\qquad
 \eta_0<\min(\kappa,1),
\]
then the same proof gives a full lift bound >=c H^(-eta_0) for all sufficiently large H and hence the height inequality with any delta strictly between 2 eta_0 and 2. This retains the actual growing-prime costs, not a uniform logarithmic-form bound independent of support. AHE19's polylogarithmic result is a special case. For arbitrary growing support and Q these budgets may be too large; no conclusion then.

Source: Baker–Stewart, *Further aspects of transcendence theory*, Astérisque 41–42 (1977), §2, [original PDF](https://www.numdam.org/article/AST_1977__41-42__153_0.pdf), printed p.154, page image rechecked in this session. The theorem includes a constant algebraic term; homogeneous Matveev cannot be substituted. AHE19's analytic expansion and metric costs retained.

## AHE25. Exact quadratic CM target and compact-shape separation for actual growing shadows

The compact inverse-target problem is generally different from logarithms. We can obtain a nontrivial restricted estimate by an actual degree-two modular correspondence at a specific quadratic shape, without a conjecture on period independence.

For real 0<t<1 put r=sqrt(1-t). Use the actual degree-two map of AHE22 over R from roots (-1,-r²,0) to (0,(1-r)²,(1+r)²). The pullback of invariant differentials is w'->w and that of the second-kind class is v'->2v+(1+r²)w. The Hodge projection on the source is -1+f(t), on the target (1+r)²f(t'), so naturality gives the exact Landen relation
\[
 t'=\left(\frac{1-r}{1+r}\right)^2,\qquad
 f(t')=\frac{2f(t)-t}{(1+r)^2}.
\]
This is a real analytic identity of actual Hodge projections, not an assertion that the integral lattice is transported in an arbitrary algebraic base field. Take t_0=3-2 sqrt(2), r_0=sqrt(t_0)=sqrt(2)-1. With t=1-t_0 the target is t_0, and (1+r_0)^2=2. Using f(1-t_0)=1-f(t_0), one obtains
\[
 \boxed{f(t_0)=\frac{1+t_0}{4}=1-\frac{\sqrt2}{2}.}
\]
(The isogeny is the degree-two CM correspondence at the shape fixed up to reflection; only the algebraic formula just proved is used.)

Every rational s=P/Q in (0,1) obeys |s-f(t_0)|>=1/(4Q²): use the nonzero integer numerator of 2s²-4s+1 and the other root 1+sqrt(2)/2. On I=[1/8,1/4], the AHE14 derivative formula, f between t and 1/2, and w_0=pi/(4KK_c)<=1/pi give |f'|<2. Thus for any actual interior lift with
\[
 |t-t_0|\le(16Q^2)^{-1}
\]
we have
\[
 S_{\rm lift}\ge \pi/(8Q^2).
\]
Here the condition ensures t lies in I (Q>=2). The area factor 4KK_c/pi>=pi is part of the proof. In particular for Q<=H^theta with any fixed theta<1/2 this gives s_lift>=-4theta h_F-O(1), since on the compact I the stable-height error from (1/2)log H is bounded. The reflected version at 1-t_0 is identical. If the minimizing shadow satisfies this proximity and growth condition the conclusion applies to the actual extension; sufficient conditions for the minimum are D<=H^theta and |t-t_0|<=1/(16D²). We do not assume those conditions hold on every compact shape.

This specified-lift statement with unbounded Q is nonvacuous on actual grids. For Q=11^j choose L=3^n,R=2^m, m>=5. The element 2 is primitive modulo 11² (order 110), hence modulo 11^(j+1) by the elementary binomial lifting argument for multiplicative order. Choose n=1 modulo the period 10*11^j and m in the class solving 2^m=-3 modulo 11^(j+1). Then Q divides H/d_H, regardless of other factors of H. Take P divisible by 3 with Q-P divisible by 8 and gcd(P,11)=1; for sufficiently large j there is such an interior residue (CRT and excluding one residue mod 11). The positive ratios 3^n/2^m in these exponent classes are dense with arbitrarily large m,n, by irrationality of log 3/log 2 and density of irrational rotations. Hence choose t as close to t_0 as required and H as large as required relative to Q. All these specified lifts belong to the actual arithmetic progression. No claim that these are minimizing lifts or that D is bounded by H^theta for this existence construction.

### A stronger conductor-sensitive compact estimate without a shadow-denominator bound

At a rational t=L/H in I put
\[
 K=L^2-6LH+H^2,\qquad J=4u-H-L,\qquad A_*=\max(d_Ld_H,d_R),\quad M=4N=d_Ld_Rd_H.
\]
Here K is an integer quadratic norm, not the complete elliptic integral; use this notation only in this subsection. The actual integral progression forces
\[
 d_Ld_H\mid J^2-K,\qquad d_R\mid J^2+K,\qquad J\ne0 .
\tag{25.1}
\]
Indeed at d_L, L=u=0; at d_H, H=u=0; at d_R, L=u=H. Substitution gives the congruences, including the actual effective dyadic modulus. The moduli are coprime. J=0 would imply d_H|L contrary to gcd(L,H)=1 and d_H>1. These congruences are on the original grid, not a rational approximation with an arbitrary denominator.

Since K/H²=(t-t_0)(t-(3+2sqrt2)), the derivative bound on I gives
\[
 |f(t)-(1+t)/4|\le |K|/(2H²),\qquad
 |f(t)-u/H|\ge |J|/(4H)-|K|/(2H²).
\]
If |K|<=A_*/16 and J² is neither K nor -K, (25.1) implies J²>=A_*-|K|; A_*<=H². Consequently
\[
 \boxed{S_{\rm lift}\ge \frac{\pi\sqrt{A_*}}{8H}\ge \frac{\pi M^{1/4}}{8H}.}
\tag{25.2}
\]
No restriction on Q. The condition J² not equal to ±K is automatic when |K| is not a square. Thus if M>=H^beta for fixed beta>0 (within the possible range), this gives a genuine independent saving delta=2-beta/2<2 on the indicated compact subfamily. If the stated conditions hold for all interior lifts, the bound is for the full size. The exterior bound >1 is compatible with (25.2), since A_*<=H². The polynomial lower bound for M is an explicit additional *restriction*, not proved for all such points.

A useful exact control is the Pell family K=1 in I. Here L,H cannot both be odd (then K=0 mod4), so the even gap is L or H and R is odd. J²=1 would imply d_R|2 and hence R=1, impossible for sufficiently large H in I. Therefore the equality exception is excluded for every actual lift. Also J²>=A_*-1>=A_*/2 for A_*>=2, and the O(H^-2) real error is negligible. We obtain S(U_E)>=c sqrt(A_*)/H for all sufficiently large eligible K=1 pairs, with no bound on Q. This excludes exact splitting and proves a uniform delta=2 estimate on this family; delta<2 follows on its polynomial-conductor stratum as above. The K=1 family is infinite: use U_0=0,U_1=1,U_(n+1)=6U_n-U_(n-1), L=U_n,H=U_(n+1). Consecutive terms are coprime, the norm is 1 by the recurrence, t tends to t_0, and the recurrence mod16 returns the initial pair at n=16, giving infinitely many n=16j with an even member divisible by 16. We do not claim a uniform polynomial conductor lower bound on this Pell sequence. That would be a separate arithmetic theorem, not part of this restricted separation result.

A more general CM-point approach could use algebraic f(t_0) via actual CM isogeny relations, but constants and degrees must be retained for varying CM points. The fixed quadratic case does not cover an arbitrary compact shape merely by approximating it by a CM point.

## AHE26. Why the grid arithmetic and smooth monotonicity alone cannot give compact uniform separation

There are genuine compact S-unit grids with a fixed shadow and arbitrarily fast approximation to *some* real targets. This is a countercontrol to proofs that use only the arithmetic grid constraints and analytic slope bounds, not a counterexample for the actual quasi-period target.

Take L=3^n,R=2^m with m>=5, m=33 mod110 and n=1 mod110. Then 2^33+3=0 mod121 (exactly checked), hence D contains 11. The shadow P/Q=3/11 is admissible: d_L=3,d_R=8, Q|D. The real values t=L/H are dense in (0,1) with arbitrarily large H, as above. In any fixed compact open interval J inside (0,1), for each integer B>=1 and height cutoff X, the union of open intervals |t-x|<H^(-B) about these points x of height H>X, intersected with J, is dense open. By Baire's theorem their countable intersection contains a dense set of targets t_* approximated to arbitrarily high power accuracy along subsequences of the genuine arithmetic grid. Equivalently a nested-interval construction gives such a target directly, with successively huge heights. The spacing result of AHE19 is entirely compatible with this (it forces large gaps between the approximants).

For the actual function f, t_*=f^(-1)(3/11) is a fixed special value, not selectable by Baire. The argument does not show that this value is one of those targets. The same issue remains for varying unbounded Q and support. A general compact separation proof must use a genuine arithmetic property of this special inverse target (or a new degree principle), not only the real derivative bounds or smooth analytic structure. Katz's algebraic-Hodge-splitting question remains relevant as in AHE19; linear relations among individual periods and Betti rational Hodge substructures are not a theorem about the quadratic period/quasiperiod expression here.

Main CP-082/110's sharper power-part moment O_epsilon,K(X^(1+epsilon)) count is acknowledged and accepted at its stated scope. No further density count is used to claim uniform positivity. Low dyadic AHE7 still requires a genuine arithmetic degree bound. All three new results have the explicit restrictions above.
