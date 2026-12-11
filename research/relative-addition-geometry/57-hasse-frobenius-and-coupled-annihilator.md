# RA162–164 — Hasse annihilator, actual ordinary Frobenius, and coupled-support ideal

**Track:** F0.5c-E, E-022 work begun at main CP-067 82a53498999c366fa3b364e934fa7b5f02cd24bf, E19 fd7d8cefbca7825ceab3e0b80606da910b8ed2ad. This note credits Support's second enriched-F1 follow-up for the explicit SF1–7 log/coherent model, including its nonzero torsor, splitting type, optimal diagonal thickness and positive moment lattice. We independently checked its proofs at their stated scopes and strengthen that model below. No reproduction of the supplied private handoff; the formulas, derivations and scope are recorded here. On resumption at main CP-073, b57c608305040fe2c1dbb6f6c6b813cad05e537b, CP-068/FL15 already independently audits SF1–7 (including the identical extracted-script digest) and proves the proper-coupled-cover obstruction. Credit those overlapping results. The explicit Hasse annihilator, canonical modular section and full bihomogeneous ideal below are the additional results. None of these identifies a coherent class in characteristic p with the original arithmetic elliptic cup class.

## RA162. Audit of SF1–7 and the full annihilator of the logarithmic Frobenius torsor

**Audit.** SF1's primitive Plücker calculation and fixed-mark diagonal test are correct. Its field-like generic realization does not include cusp specializations. SF2's W2 log-lift torsor, its nonzero class, Čech moment formula, Frobenius pullback for q=p^n, and proof of proper-pullback nonvanishing are correct: the local derivations must be divisible by the qth powers of the boundary coordinates, and the proper dominant curve-target proof uses the split unit in f_*O, not trace divided by the degree. SF3's balanced splitting follows from the Cauchy minors, and its cusp-restricted threshold and digit test follow from the residue moment and the beta integral with p-unit denominators. SF4's affine torsor, ample boundary and polynomial filtration follow from the splitting, and its first-order log Cartier homotopy is the actual divided-differential construction modulo p, not an all-level coefficient comparison. SF5's diagonal threshold follows from the two specified even/odd moment witnesses and the Frobenius-digit lifting argument; twisting by a supported divisor in coherent cohomology is NOT Gysin cancellation in étale cohomology. SF6's integral Hilbert inverse and all-sublattice Gram lower bound are correct, with its strict good-prime restriction. SF7's thick/reduced log cotangent calculation has signed correction length e−1 (length H^{-1} minus length H^0 of that cone), including wild contact. It is relative to the trivial base log structure. All seven statements are useful model results; SF2–5 are substantial, SF6 is a useful independent metric test, SF1/7 are useful structural diagnostics. No result meets the higher arithmetic promotion gate.

We reran the exact embedded Python block from the handoff, after inspecting it. All reported counts agree. The hash of the extracted text is a7bf4d29b70451812cef717201058ff5e86d4690cfa9297a96660cdbd348d05e, rather than the handoff's standalone-script hash eb55cc3c84b7c70b52fd4d2aeb1df52d9ce9c2c72a0f95351064bfd1614ad461. Only the embedded script's bytes and execution are independently verified; no inference about the unattached standalone bytes. The new checker is original.

### Full homogeneous ideal and the actual Legendre Hasse divisor

Use SF2's X=P^1 over F_p, D={0,1,∞}, q=p^n, r=p^{n−1}, L_q=O(−q), and obstruction α_q. In affine coordinate x and t=x−1, SF2 computes
\[
 \ell_q(t^i)=\begin{cases}
 (-1)^{(i+1)/r}/((i+1)/r)&r\mid i+1,\\0&\text{otherwise}
 \end{cases}\qquad(0\le i\le q-2).
\]
Here the integers in the denominators are in [1,p−1]. In the x-coordinate the same functional is
\[
 \ell_q(x^i)=\begin{cases}
 -1/((i+1)/r)&r\mid i+1,\\0&\text{otherwise}.
 \end{cases} \tag{162.1}
\]
Indeed expand x^i=(1+t^r)^b(1+t)^s with i=rb+s; the small exponent must be r−1, forcing s=r−1, and the remaining base moment is the integral of a power on [0,1], with the indicated minus sign. At q=p this is precisely minus the rational polynomial integral on degrees ≤p−2, reduced modulo p.

Write S=F_p[X,Y], x=X/Y, and define the homogeneous ideal
\[
 I_q=\{s\in S\text{ homogeneous}:s\alpha_q=0\text{ in }H^1(X,L_q(\deg s))\}
\]
and its sums of homogeneous elements. This is the annihilator of the actual coherent obstruction under multiplication, not a radical ideal imposed on its support.

**Theorem.** For odd p, put A_0=(p−1)/2, B_0=A_0+1, and
\[
 H(x)=\sum_{j=0}^{A_0}\binom{A_0}{j}^{2}x^j,\qquad
 G(x)=x(1-x)H'(x).
\]
Let H and G also denote their homogenizations to degrees A_0 and B_0. Then
\[
                     I_q=(H^r,G^r).                 \tag{162.2}
\]
For p=2, I_q=(X^r,Y^r). In the odd case the unique minimum-degree pole divisor of SF3 is **exactly r times the supersingular Legendre divisor**, and the corresponding minimal meromorphic torsor section is unique. Both generators, and not only their degrees, are explicit.

Proof. The shifted Legendre polynomial L_A(u) of SF6 gives the polynomial P(x)=L_A(1−x) at A=A_0. Its coefficient of x^j is (−1)^j binom(A,j)binom(A+j,j). Since 2A=p−1, the coefficient reduces to binom(A,j)^2. Thus H is its mod-p reduction. Orthogonality to every polynomial of degree ≤A−1, established by the Rodrigues formula and integration by parts over Q, proves H∈I_p via (162.1). All tested moment denominators are p-units because their degrees are ≤p−2. For G, integration by parts against a polynomial Q of degree ≤A−2 gives
\[
 \int_0^1 x(1-x)P'(x)Q(x)\,dx
   =-\int_0^1 P(x)(x(1-x)Q(x))'\,dx=0.
\]
Again the moment degree is ≤p−2. This gives G∈I_p; for A=1 the test is empty and H¹(O(−p+B_0))=0.

H is the Hasse polynomial of the actual Legendre elliptic family up to the conventional sign. Indeed the coefficient of z^{p−1} in [z(z−1)(z−x)]^{(p−1)/2} is (−1)^{A_0}H(x), by expanding the two binomials. The Cartier test on dz/y gives precisely the vanishing criterion for supersingularity. Indeed write dz/y as y^{-p}[z(z−1)(z−x)]^{(p−1)/2}dz and apply the Cartier operator on the smooth curve in the separating coordinate z. The polynomial has degree 3(p−1)/2<2p−1, so only its z^{p−1} term contributes; this is the usual Cartier/Hasse criterion on the one-dimensional space of regular differentials. Here simplicity also follows directly: H satisfies the Picard–Fuchs equation
\[
 x(1-x)H''+(1-2x)H'-\tfrac14 H=0
\]
over F_p (use the consecutive binomial coefficient recurrence). If a root away from 0,1 had multiplicity j≥2, the leading term of H'' would contradict the equation since j≤A_0<p. There are no roots at the cusps: H(0)=1, H(1)=binom(2A_0,A_0)=(−1)^{A_0} mod p, and the leading coefficient is 1. Consequently H,G have no common homogeneous zero, including ∞. Frobenius pullback supplies H^r,G^r∈I_q, using SF2.

The complete intersection ideal of these two coprime forms has degree-m dimension
\[
 (m-rA_0+1)_+ +(m-rB_0+1)_+-(m-q+1)_+.
\]
This follows from the elementary syzygy generated by (G^r,−H^r). For m≤q−2 the dimension agrees exactly with the kernel of the twisted connecting map in SF3, whose split middle bundle has degrees −rA_0,−rB_0. For m≥q−1 the complete intersection quotient is zero, as is the target H¹. This proves equality in all degrees. At two the same dimension argument applies to X^r,Y^r by SF2's Frobenius pullback of the degree-one generators. QED.

The minimum odd pole degree rA_0 is therefore attained by only one effective divisor (since the homogeneous part of that degree is the line of H^r). The section above its prescribed canonical equation is unique since H^0(L_q(rA_0))=0. The whole torsor is equivariant under the anharmonic automorphisms preserving the three marked sections. The minimal divisor is invariant, either by its geometric Hasse description or by uniqueness, and its unique section is equivariant **even at p=3**, without dividing by six. This strengthens SF3's symmetric cusp-supported correction. Unlike that correction the Hasse divisor misses all three cusps. The open sets H≠0 and G≠0 cover the odd-prime base and trivialize the respective pushed-out torsors; their overlap homotopy must still be kept. These statements concern the ordinary W2 logarithmic model, not an extension of a strict Lambda action over every p-adic level.

## RA163. The minimal pole section is the actual ordinary elliptic Frobenius modulo p²

This is a new link from the coherent model to the original elliptic family; it does not yet identify its higher arithmetic moment classes. Use p≥5, for which the cited modular polynomial theorem has this scope. Let F_p(X,Y) be the Legendre p-isogeny polynomial with ordered level-two torsion. By Betina–Lecouturier, *Congruence formulae for Legendre modular polynomials*, [arXiv:1704.06941v1](https://arxiv.org/abs/1704.06941v1), introduction, Theorem 1.1 and Corollary 1.2 (printed pp.1,4–5, checked), it is integral, with
\[
 F_p(X,Y)\equiv(X^p-Y)(X-Y^p)\pmod p.
\]
Their Corollary 1.2 also gives nonzero R at every supersingular λ, with R(X)=F_p(X,X^p)/p, and zero at nonsupersingular points of F_{p²}.

On the ordinary formal level-two modular chart the actual quotient by the canonical connected p-subgroup gives a Frobenius lift ψ, including the inherited ordered torsion. This is the ordinary modular Frobenius construction of Borger–Gurney, [*Canonical lifts of families of elliptic curves*, §5.1–2, printed p.7](https://arxiv.org/abs/1608.05912v1). One can use an auxiliary fine prime-to-p level and descend the λ-coordinate by its invariance under level changes. This is a lift of the ordinary modular map on the base, not an isomorphism of its two elliptic fibers. Write ψ(x)=x^p+p d(x) mod p². Substitution in the modular polynomial on the generic part of the special fiber gives
\[
 d(x)=\frac{\overline{R}(x)}{x-x^{p^2}}\quad\text{in }\mathbb F_p(x).        \tag{163.1}
\]
The sign here uses the factor X^p−Y first; expanding it gives −p d(X−X^{p²})+pR. The denominator is separable. The poles in the interior are at most simple and, by regularity on the ordinary locus (or the cited Corollary), can occur only at supersingular points.

At cusp 0 the actual canonical quotient has half-nome t→t^p, since the isogeny is multiplicative p-power and maps the marked ±t to ±t^p. The Legendre inverse t-series is x(t)=16t times an integral unit (RA11, FL4). Thus ψ(x)/x^p is an integral unit reducing to 1 in the formal cusp chart: compare leading factors and use the Frobenius congruence of the integral series. The same holds at the other cusps by the actual permutation of two-torsion labels; the canonical subgroup is independent of those labels. Hence ψ is a section of the log-lift torsor after allowing at most a simple pole at each Hasse zero, and no cusp poles. By RA162 uniqueness it is **the** minimum-pole section. This identifies the coherent construction with a genuine marked elliptic isogeny operation at this precision. In particular all the supersingular poles are necessary (also directly seen from (163.1)).

There is an entirely explicit minimum-pole formula without the large modular polynomial. Use t_1=x−1 (not the half-nome) and let
\[
 N_p(t_1)=\bigl[H(1+t_1)C_p(t_1)\bigr]\bmod t_1^p
\]
in the polynomial ring F_p[t_1], taking the remainder of degree <p. By the annihilator property the coefficients of degrees A_0+1,...,p−1 vanish, so deg N_p≤A_0. The unique section on the complement of the Hasse divisor is
\[
 \psi(x)=x^p+p\,\frac{x^p N_p(x-1)}{H(x)}\pmod{p^2}.       \tag{163.2}
\]
Indeed at zero and infinity this correction satisfies the required log condition relative to x^p. At 1, use x^p≡1 mod (x−1)^p over F_p and the definition of C_p to see that ψ(x)−1=(x−1)^p times a unit reducing to 1. It is regular on the indicated open, with coefficients lifted arbitrarily in the p-term. This proves the claimed torsor section by the unique minimum. Formula (163.2) defines the same model section at p=3; the source-backed canonical-isogeny identification here is only for p≥5. The checker separately compares it with the actual half-nome expansion λ(t^p) mod p² for odd primes through 47, including 3.

For q=p^n, the iterate of the ordinary modular lift modulo p² is x^q+p d(x)^r. This follows by composing x^p+p d(x): all cross terms in the pth power of a p-correction vanish mod p², and evaluation in the last p-term is modulo p. This agrees with SF2's Frobenius pullback and the unique minimum pole section with divisor r times the Hasse divisor. It is not a higher-precision formula. 

**Arithmetic interpretation and limit.** On an actual active odd prime (use the correct integral cusp coordinate and a primitive homogeneous point), H is a unit modulo p, at each of the three cusps. The minimum section consequently needs *no pole evaluation at any active odd prime* at this precision. At a good prime the Hasse chart is valid precisely on the ordinary locus; the second generator of (162.2) supplies a different coherent correction chart at a supersingular point. For actual smooth good-prime coefficient crystals, the FL3/FL9 crystalline Taylor comparison can now use the canonical modular Frobenius as an intermediate lift: the two lifts are congruent modulo p, and their difference in the log tangent coefficient supplies the first-order connection comparison. In a flat W2 smooth chart at odd p its PD Taylor terms of order ≥2 vanish modulo p², by v_p(p^j/j!)≥2 for j≥2. This is an unfiltered crystal comparison, with the transported Frobenius-divisibility stages as in FL9, not equality of the ordinary Hodge steps. Main FL16 further gives the actual global Hodge-step obstruction on its double log chart; do not infer Hodge preservation from the Taylor comparison. The actual canonical isogeny has its own nonunit Tate/degree factors; the two coordinate-power lifts of FL4 are not identified as algebraic elliptic fibers. No log crystalline assertion on the singular vertical theta center, no all-precision comparison, and no global comparison of the nonabelian extensions follow from (163.2).

## RA164. All coupled divisor annihilators; no proper cover shortcut

Let S_x,S_y be the two copies of the homogeneous ring and γ_q=α_q⊗α_q under coherent Künneth. For any bidegree (d,e), multiplication by a section s of O(d,e) kills γ_q if and only if
\[
 s\in (I_q)_d\otimes(S_y)_e + (S_x)_d\otimes(I_q)_e.       \tag{164.1}
\]
This is simply the kernel of the tensor product of the two linear multiplication maps s_i↦s_iα_q, since over a field the tensor product of their injections from the quotients is injective. Thus the **entire bihomogeneous annihilator ideal** is generated by H(X)^r,G(X)^r,H(Y)^r,G(Y)^r (use the two coordinate powers at p=2). The explicit diagonal threshold of SF5 is the specialization to the powers of the diagonal equation. This is stronger than testing a particular divisor: if both bidegrees are less than r floor(p/2) no nonzero divisor equation can kill the cup. In odd characteristic, if one bidegree is less than that threshold and the other equals it, all annihilating sections have a fixed Hasse-factor on the other factor, so no irreducible coupled curve of those degrees can do the job. At the two minimal bidegrees the annihilator is exactly the sum of the two Hasse-factor spaces. These are coherent twisted-section obstructions, not classifications of Hecke correspondences.

A useful arithmetic pole test is to use the graph of the order-three anharmonic transformation g(x)=1/(1-x) in SF5 instead of the literal diagonal. The three cusps are cyclically permuted by g. Thus on two actual Frobenius endpoints reducing to the same cusp, the primitive homogeneous equation of this graph is a unit, including at two; raising it to the sharp thickness of SF5 still gives valuation zero. This supplies a coupled coherent correction avoiding contact poles at *all* active places at once. Inactive good places can collide with its graph (the fixed-point equation is x²−x+1=0); it would be incorrect to infer a global arithmetic norm from this test. No common characteristic-zero arithmetic correction is proved. In particular RA155 rules out replacing this coherent pole construction by the ordinary étale Gysin class of that graph to cancel an Eisenstein residue.

There is also a stronger cover obstruction than SF5's product-cover one, independently established in Main FL15b during the interruption; the following is an alternate direct application of the same derived-splinter theorem. The projective toric surface X×X is a splinter, and hence a derived splinter in characteristic p, by Bhatt, [*Derived splinters in positive characteristic*, Theorem 1.4 and Example 2.10](https://compositio.nl/Content/prize2016_bhatt.pdf), printed pp.1758,1762 (checked page images). For **any** proper surjective finite-type morphism f:Y→X×X, the unit O→Rf_*O_Y splits in the derived category. Tensor with the indicated invertible sheaf and use the projection formula; the original coherent H² injects into H²(Y,f^*O(−q,−q)). In particular γ_q stays nonzero even on a proper pair-coupled cover, wild or not. The same argument applies to the single torsor base. This uses the cited derived-splinter theorem at its actual projective toric scope; it is not an assertion that the moduli space of elliptic curves or its higher local coefficients are derived splinters. There is no contradiction with the twist by a divisor: the coefficient has changed by an effective divisor, rather than merely been pulled back. A proper alteration by itself therefore cannot replace the genuine support modification in this model.

Finally a thickening of a fixed interior divisor has the same ordinary étale complement and étale site as its reduction (topological invariance under nilpotent thickening). For lisse ordinary characteristic-zero coefficients, the localization fiber of restriction to that complement is independent of the multiplicity. Thus the growing thickness r(p−2) of SF5 cannot be imported as a new ordinary interior Gysin correction of RA155: the model's growing thickness is *coherent multiplication*, not ordinary étale support. A log/PD or genuinely derived integral structure seeing the nilpotent equation is essential. This distinction leaves open the actual boundary-relative comparison.

**Checks.** The new checker tests the ideal in all degrees m<q for the chosen q≤64, the Legendre recurrence and minimal numerator, actual finite λ half-nome digits at odd primes through 47, and the derangement graph unit at all three cusps. The proofs above are independent of extrapolation from those tests.
