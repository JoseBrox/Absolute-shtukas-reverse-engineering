# AHE40 — Fixed algebraic shape–lift curves and half-degree contact at algebraic zeros

CP-H08 / H-006. Dependencies: AHE12/14, AHE18/20, AHE37. Uses the actual primitive high-dyadic Frey splitting grid and physical size, not an arbitrary rational approximation to the quasi-period. This strengthens the fixed rational-menu result, without asserting that actual minima lie on a fixed algebraic curve.

## 1. Finiteness for general fixed algebraic curves

Let C be a fixed geometrically integral algebraic curve over Q in the (t,s_0) shape–lift plane, with nonconstant t. On its smooth projective normalization write T,P for the two rational functions. Remove the finitely many singular or indeterminate points of the original affine curve. An actual admissible rational pair (L/H,u/H), 0<L<H, 0<u<H, lifts to a rational parameter point of C. At every odd prime it satisfies the AHE37 residue conditions and integral numerator condition. Define the finite incompatible set B of geometric points exactly as AHE37:
- T=0 with P not zero, or T=1 with P not one (including poles);
- T=infinity with P/T not zero (including poles);
- T finite away from zero and one with P a pole.

The connection forms in the two frames of T^*O(1) are (P-T)dT/[T(T-1)] and (P-1)dT/[T(T-1)]. They are regular at all points outside B, including ramified boundary points by the same local order calculation as AHE37. If B were empty this positive degree line bundle would have a regular connection on a smooth complete characteristic-zero curve, impossible by the residue-degree identity. Thus B is nonempty in every genus. Outside a fixed finite set of primes (after splitting the fixed boundary in a number field for the argument), the morphisms and all the special-value conditions reduce on integral models. If an actual admissible parameter specializes to B, the same four contradictions of AHE37 follow from the three actual reduced node congruences or the condition that u is integral. Hence all the actual pairs are S-integral in C minus B, for one fixed S. The argument is about this auxiliary coordinate field only; it is not a new uncharged field for the Hodge lattice.

By the classical Siegel theorem, if the genus is positive, or if B has at least three geometric points, the set of actual admissible rational pairs is finite. Thus every fixed geometrically integral algebraic curve carrying infinitely many of them has genus zero and one or two incompatible points. Its normalization has a rational point, so is P^1_Q. The constant-T case also contains only finitely many actual interior pairs (there is only one primitive shape triple, with finitely many interior integer u). The same finiteness applies componentwise to fixed proper algebraic subsets, after passing to geometric components; components not defined over Q cannot carry infinitely many rational points unless their distinct conjugates coincide. We do not conclude that the actual near-splitting set is contained in any such fixed subset.

## 2. Transcendence of the slope at every algebraic splitting point

Use AHE14 notation
\[
 f(t)=g(t)+w_0(t),\quad g=1-E(t)/K(t),\quad
 w_0=\pi/(4K(t)K(1-t)).
\]
Suppose t_* is real algebraic in (0,1) and f(t_*) is algebraic. Then
\[
 \boxed{f'(t_*)\notin\overline{\mathbf Q}.} \tag{40.1}
\]
Indeed on the normalized elliptic curve y^2=x(x-1)(x-t_*), with invariant differential dx/(2y), the first real period is omega=2K(t_*). On the lower oval the ratio of the period of x dx/(2y) to omega is g(t_*), by the integral calculation of AHE11/14. Writing x=wp+(1+t_*)/3 in the same period normalization gives
\[
 g(t_*)=(1+t_*)/3-\eta/\omega.
\]
The invariants of the normalized curve are algebraic. Chudnovsky's classical theorem implies transcendence of eta/omega for any nonzero period on such a curve (in fact pi/omega and eta/omega are algebraically independent, Waldschmidt's survey, Corollary 31). If w_0(t_*) were algebraic, g=f-w_0 and then eta/omega would be algebraic, contradiction. Thus w_0 and its square are transcendental. The exact AHE14 differential identity
\[
 f'=\tfrac12+\frac{(f-t)^2+w_0^2}{2t(1-t)}
\]
now proves (40.1). This does not assume CM and does not assert that every algebraic splitting point is CM or that there are no algebraic non-CM splitting points. It is a statement about the slope conditional on the specified algebraic values.

In particular on a rational parametrized family, let z_* be algebraic with T(z_*)=t_* interior and P(z_*)=f(t_*). In a local parameter let e=ord(T-t_*), nu=ord(P-P(z_*)) (nu=infinity if constant), and r=ord(f(T)-P). By (40.1), if the leading orders agree the coefficients cannot cancel: the coefficient of f(T)-f(t_*) is f'(t_*) times a nonzero algebraic number, while P's leading coefficient is algebraic. Thus
\[
 \boxed{r=\min(e,\nu)\le e.}\tag{40.2}
\]
The real function is analytic here, nonidentically zero; (40.2) in particular proves finite order. There is no analogous assertion at an arbitrary transcendental limiting parameter.

## 3. A one-incompatible-point family has at most half-degree contact

Suppose now the normalization is P^1_Q with exactly one incompatible point. That point is rational; make it infinity by a fixed rational projective change. Write T=A/B_0 with coprime rational polynomials A,B_0 and d=max(deg A,deg B_0)>0. Consider an algebraic real zero z_* as in §2. It is not the incompatible point, since both values are finite and T is interior. If there are no infinitely many distinct actual rational parameters approaching z_*, local asymptotic separation is vacuous after restricting the neighborhood. Otherwise take such a sequence, bounded in the chosen affine real chart. By AHE37 they are S-integers in this coordinate. Their denominators are unbounded, so along a subsequence some finite prime has parameter tending to infinity p-adically.

For any such prime the actual integral numerator forces
\[
 v_p(P(z))\ge\min(0,v_p(T(z))).
\]
This is the identity v_p(H)=-min(0,v_p(T)) for a reduced rational shape. For fixed rational functions their values along a parameter tending to infinity p-adically have leading-term valuations. Consequently the pole order of P at infinity cannot exceed max(0,pole order of T there). If it did, the denominator exponents at every prime in the finite set would be bounded, impossible for an infinite bounded real sequence. This is an extra arithmetic restriction beyond the fixed-S avoidance statement.

Now the connection above is regular on A^1 and at worst logarithmic at infinity, using that pole-order restriction. In the affine trivialization of T^*O(1)=O(d) in which the homogeneous sections are A,B_0, its form is
\[
 (P-T)\frac{dT}{T(T-1)}-\frac{dB_0}{B_0}.
\]
It is regular on the affine line and at most a simple pole at infinity: the transition of the affine frame to the infinity frame contributes only d times dlog z. A polynomial differential with at most a simple pole at infinity is zero. Thus in fact every such one-point menu that carries this accumulation obeys the exact identity
\[
 \boxed{P=\frac{A(A'-B_0')}{A'B_0-AB_0'},\qquad
          d\log B_0=\frac{P-T}{T(T-1)}\,dT.}\tag{40.3}
\]
It is the genuine regular-connection/degree argument on the parameter line, not a putative connection on Spec Z.

Put b_*=B_0(z_*) nonzero (coprime A,B_0 and finite T), c_*=(P(z_*)-t_*)/[t_*(t_*-1)]. With e,r as in (40.2) and local variable z-z_*, the logarithmic identity in (40.3) integrates locally to
\[
 B_0-b_*-c_*(A-t_*B_0)=O((z-z_*)^{e+r}).
\]
Indeed its logarithmic derivative is (c_*+O((z-z_*)^r))T', hence log(B_0/b_*)=c_*(T-t_*)+O((z-z_*)^{e+r}). Exponentiation introduces error of order at least 2e>=e+r, and multiplication by B_0 instead of b_* introduces error of the same order. The displayed left side is a polynomial of degree at most d. If e+r>d it must be identically zero. This implies a constant linear relation between A,B_0,1. If B_0 is constant, (40.3) forces P=T, never an actual interior lift because d_H divides u but gcd(L,H)=1. If A is constant it forces P=1, also impossible. Otherwise B_0=c A+b for nonzero constants c,b (b=0 would make T constant). Formula (40.3) gives P=(1-c)A/b. If c=1 it is exterior P=0; otherwise P has a pole at infinity whereas T has a finite limit, contradicting the pole-order restriction just proved. Thus
\[
 \boxed{e+r\le d,\qquad 2r\le d.} \tag{40.4}
\]

This improves the unspecified multiplicity estimate in AHE37. Indeed the fixed one-point menu has S-integer parameters. At a fixed algebraic zero, Ridout's p-adic Roth bound on the actual S-integer rational approximants gives |z-z_*| >= c_eta H_z^(-1-eta) for every eta>0 and z unequal to z_*. For a rational zero the elementary denominator estimate suffices with eta=0. As in AHE37, height functoriality gives H comparable to H_z^d. On the compact shape neighborhood the physical multiplier 4KK_c/pi is bounded above and below, so
\[
 \boxed{S_{\rm lift}\gg_\eta H^{-(1+\eta)r/d}
                   \gg_\eta H^{-(1+\eta)/2}.}\tag{40.5}
\]
Equivalently s_lift >= -(1+eta) h_F - O(1) for any eta>0 in this scope (constants depend on the fixed menu, algebraic zero and eta). For two incompatible points the fixed-base logarithmic-form bound in AHE37 is stronger, polylogarithmic in H near an algebraic zero. At an exact rational parameter z_* there is just the one finite-height point, excluded in asymptotic statements. No uniformity over menus or over their limiting zeros is claimed, and a bound for the minimum still requires its minimizing lift to belong to the specified family.

For the independent IR30 cubic family, A=(1+z)^3, B_0=2(1+3z^2), P=(1+z)/2. Direct substitution verifies (40.3); the algebraic zero z_*=0 has e=r=1 and d=3, giving the previous H^-1/3 rate. The composition with z^2 has degree six and orders two, providing a check that ramification is counted, not ignored. The companion checks verify these rational identities; no numerical test of transcendence is claimed.

References: Chudnovsky's classical period/quasi-period theorem in M. Waldschmidt, *Elliptic Functions and Transcendence*, §5.2, Theorem 29 and Corollary 31, printed p.166, https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/SurveyTrdceEllipt2006.pdf (page image inspected). Use only eta/omega transcendence on algebraic invariants, not a conjectural irrationality measure for f. Classical Siegel integral-point theorem for affine curves over S-integer rings, as stated e.g. U. Zannier, *Integral points on curves (f(X)-f(Y))/(X-Y)*, Math. Z. 301 (2022), 3609–3616, §1.2, https://doi.org/10.1007/s00209-022-03030-7 (statement checked); and the Ridout/fixed-base logarithmic bounds already audited in AHE37/19. None of these inputs is a conditional Vojta height inequality.

The fixed-curve obstruction and half-degree contact give a genuine separation on a class of algebraic limiting configurations. They do not prove that minimizing pairs in the critical deficit family belong to a fixed curve, or that all real limit zeros of such a curve are algebraic. No independent normal-degree sign, full joint marked comparison, or map into the actual supported D^2 follows; the curvature and finite/real anomaly tests AHE18/20/28 remain binding.
