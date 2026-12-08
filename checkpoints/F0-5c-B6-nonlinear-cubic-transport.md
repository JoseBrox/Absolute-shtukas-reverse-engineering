# F0.5c-B6 / S021 — Nonlinear Hasse cancellation, the unit-root obstruction, and cubic Frobenius correlation

**Track:** F0.5c-B / S021, issue #5, PR #7. Continues [B5](F0-5c-B5-mirror-normalized-frobenius.md), initial base 3d93f5c28529351e1777bcc432b577bec9058fa0. **Status:** explicit A-analytic nonalgebraic multiple-argument scalars canceling any prescribed finite set of first fractional Hasse residues; a stronger all-order obstruction for this family using the geometric Frobenius and Crew's monodromy theorem; a two-factor nonlinear Dwork product obstruction; a degree-three modular correlation with an explicit positive-width open collar for its full Frobenius matrix. The scalar continuation and sharp net adelic gain are still OPEN. This does not prove GP or abc.

The distinction between (i) rationality of the first residue, (ii) continuation to a closed ordinary affinoid, and (iii) continuation to an adapted OPEN tube is decisive. The constructions here actually achieve (i), and the geometric rank-two comparison achieves (iii) on specified domains. It would be incorrect to infer (iii) for a scalar merely from either of those successes.

## B35. Multiple-argument nonlinear cancellation of the first Hasse residues

Use the Legendre functions of B24/B29,
$$F(s)=\sum_{n\ge0}\binom{2n}{n}^2(s/16)^n,\quad
q(s)=s(1-s),\quad V(s)=q(s)F'(s),$$
$$L'(s)=1/[q(s)F(s)^2],\qquad Q(s)=sJ(s)=\exp L(s),\qquad
J\in\mathbb Z[1/2][[s]],\quad J(0)=1.$$
Here L is the normalized log s plus a power series, and Q has leading coefficient one. We use the actual integrality proof of B24.

For a positive primitive tuple a+b=c>2 retain B29's rational f, put gamma=abc, beta=a²+ab+b² and
$$f(t)=2\gamma t^3/(1-\beta t^2-\gamma t^3),\quad
\delta(t)=-ct,\quad f_i(t)=(1+i\delta(t))f(t).$$
For an integer j≥1 define a common nonlinear finite difference of mirror coordinates
$$\boxed{\mathcal V_j(t)=\prod_{i=0}^j Q(f_i(t))^{n_i},\quad
n_i=(-1)^{j-i}\binom ji.}$$
All the f_i have the same order-three zero and leading coefficient at the mark. Since sum n_i=0, the displayed product is a unit with constant term one, equal to a product of the integral ratios $(1+i\delta)J(f_i)/J(f)$. Hence it belongs to Z[1/2][[t]]. It has positive convergence radius at every prime and infinity, by the analytic formula for Q near the cusp (B29), and is A-analytic by the integral formal graph criterion of Bost–Chambert-Loir.

It is nonalgebraic. Let t_0>0 be the first positive point with f(t_0)=1, as in B18. All f_i with i>0 have real value strictly less than 1 there. Q is holomorphic on the complex slit C minus [1,infinity), with its only zero there at 0: F has positive real part in its integral formula, and the holomorphic integral of L'(s)−1/s on the slit exponentiates to J. Near t_0 every other factor is therefore a nonzero meromorphic function (allowing a zero or pole if f_i(t_0)=0), while Q(f) has a finite nonzero limit with a nonzero reciprocal-logarithmic-size deviation by B29. Since n_0 is nonzero, dividing out the integer order of zero/pole from the other factors leaves that reciprocal-logarithmic variation. It cannot have an algebraic Puiseux expansion. This proves nonalgebraicity even if one of the other arguments vanishes at t_0.

### Higher-order cancellation identity

For |s|_p<1 and a small relative increment D, the product
$$\prod_{i=0}^j \big(Q(s(1+iD))/Q(s)\big)^{n_i}$$
has an integral power series in D at every odd p. Indeed each ratio is $(1+iD)J(s(1+iD))/J(s)$ and its constant D-coefficient is one. On |D|<1 all its coefficients in the s-series are p-integral. The finite-difference identities sum_i n_i i^h=0 for h<j and sum_i n_i i^j=j! give
$$\boxed{\mathcal V_j-1
=\delta^j f^j L^{(j)}(f)+O_p(\delta^{j+1}).}$$
For precision the remainder, after dividing by delta^(j+1), has norm at most one wherever |f|<1 and |delta|<1. The equality of the first j coefficients follows by taking the formal log in the D-variable and Taylor expanding L; the divisibility and remainder bound follow from the integral ratio product, not from incorrectly treating all log coefficients as integral. In particular all lower relative jets have canceled exactly.

Fix an odd prime p|c of depth k>0 and consider one of the two inner Gauss boundary points of B31, for example in the coordinate t=−1/a+p^k z. There f has nonconstant fractional linear reduction f_0=C/z and delta has valuation k with unit reduction after division by p^k. On the incoming annulus 1<|z|<p^k, f is small and so are all f_i.

Put m=(p−1)/2 and H_p(s)=sum_{i=0}^m binom(m,i)^2 s^i. The reduction of X=F(s)^(-2) satisfies X^m=H_p(s), by Lucas as in B30; H_p has simple roots and is nonzero at 0,1. In the corresponding residue algebra,
$$s^j L^{(j)}(s)=X R_{j,p}(s),$$
where R_1=1/(1−s) and
$$R_{j+1}=s R_j'+\left(\frac{s H_p'}{m H_p}-j\right)R_j.$$
This follows by differentiating X^m=H_p; all equalities here are in characteristic p with m prime to p. At s=0 one has R_{j,p}(0)=(-1)^{j-1}(j-1)!, nonzero for 1≤j<p. Thus for p≥5 and 1≤j<p the first surviving symbol of the relative quotient $(\mathcal V_j-1)/\delta^j$ is still a nontrivial m-th radical times a nonzero rational function. The finite difference does not itself remove that radical. The argument using simple-root valuations of B30 excludes extension of this unpowered germ across the inner Gauss point: after raising to m the congruence on the incoming annulus persists at the point, and the necessary rational residue has impossible fractional valuation at a simple Hasse root.

**Actual nonlinear residue cancellation.** Let S be any nonempty finite set of primes p≥5 dividing c, and choose j<p for each (j=2 suffices). Put M_S=lcm_{p∈S}((p−1)/2) and consider
$$\boxed{\mathcal Z_{j,S}(t)=(\mathcal V_j(t)-1)^{M_S}.}$$
It is still a nonalgebraic A-analytic formal scalar, with integral coefficients away from 2. At either inner boundary of every selected p, its normalized first surviving residue symbol, after dividing by delta^(j M_S), is the rational function
$$R_{j,p}(f_0)^{M_S}\,H_p(f_0)^{M_S/m}.$$
Equivalently the normalized scalar agrees to error at most |p| on the incoming branch with the corresponding lifted rational function (take integral lifts of R_j,H_p). This follows from the preceding integral Taylor estimate and X^m=H_p mod p. It is a genuine simultaneous cancellation of the fractional first residue at every selected prime in a SINGLE common scalar, not a local choice of unrelated germs. The statement is a congruence on the incoming annulus, not an assertion that the scalar is already defined at the Gauss point.

This passes the earlier first-residue test. Unfortunately there is a stronger obstruction, valid to all orders, from the actual full connection. We prove it next. It is not a consequence of merely iterating the first mod-p congruence.

## B36. The Gauss germ field and the non-overconvergent unit-root direction

Fix an odd prime p. Work first over Q_p (also over any finite unramified extension, with its coefficient Frobenius). Write eta for the unit Gauss point of the s-projective line, K_eta for the field of meromorphic analytic germs on open neighborhoods of eta, and H(eta) for its completed residue field. All asserted continuations in this note are over these local fields, as required for the rational adelic test. At a nonclassical point of a smooth analytic curve the germ evaluation is injective: a nonzero analytic function on a connected curve has its zero/pole divisor at classical closed points. Consequently the stalk here is a field, embedded in H(eta). Rational functions are dense in H(eta). Differentiation extends continuously to H(eta) (at the unit Gauss norm the derivative of a rational function has norm at most the norm of the function, using the quotient rule).

**Analytic Hensel lemma.** K_eta is relatively algebraically closed in H(eta).

**Proof.** Let a in H(eta) be algebraic over K_eta. In characteristic zero take a polynomial relation with nonzero derivative at a. Approximate a arbitrarily closely by a rational function a_0, which is an analytic germ at eta. On a sufficiently small affinoid neighborhood of eta the polynomial coefficients, a_0 and the reciprocal of its derivative value are analytic with uniform bounds. The Newton residual at a_0 can be made arbitrarily small at eta and hence on a smaller such neighborhood. More explicitly expand the polynomial in w=X−a_0, divide by the linear coefficient and choose a small radius rho so that all terms of degree ≥2 give a strict contraction on the Banach ball of radius rho; choose the residual smaller than rho. The finite number of inequalities can all be made strict first at eta and then on a sufficiently small neighborhood. The analytic contraction iteration produces a root germ. Its value at eta equals a by uniqueness of the sufficiently close root in H(eta). This proves the assertion, without assuming that arbitrary convergent functions on a closed affinoid extend to open neighborhoods. ∎

Use the Dwork quotient U_p(s)=F(s)/F(s^p) on the ordinary affinoid (B11/B13). Its log derivative yields
$$r(s)=V(s)/F(s)=q(s)F'(s)/F(s)$$
as an analytic function on that closed affinoid, in particular as an element of H(eta). For clarity the contraction equation for F'/F is
$$F'/F=U_p'/U_p+p s^{p-1}(F'/F)(s^p);$$
iteration converges in the p-adic completed ordinary localization of B13. The cusp power series is its unique solution there. This is not a claimed overconvergent continuation of r.

**Theorem B36.** The element r(s) of H(eta) is transcendental over K_eta.

**Proof.** By the analytic Hensel lemma, algebraicity would imply an actual analytic germ at eta. We use the known monodromy theorem of Crew, *F-isocrystals and their monodromy groups*, Ann. Sci. ENS 25 (1992), Proposition 4.11 (printed pp.457–459). For a nonisotrivial elliptic family over a smooth geometrically connected curve over a finite field, whose relative rigid cohomology is overconvergent, its overconvergent differential Galois group is SL_2, even after restricting to an ordinary open. In particular its rank-two overconvergent object admits no rank-one sub-isocrystal on any such nonempty open. Crew's discussion on p.430 contrasts this with the convergent unit-root subobject, which is not overconvergent. We checked the original proposition, not just this informal remark.

In our case the split Legendre twist of B32 is nonisotrivial over every odd residue characteristic (its j-invariant has a pole at 0), and its full rank-two connection with geometric Frobenius is overconvergent, by B32's specialization of the Asakura–Hagihara theorem. The solution convention C_p=p P_p^(-t) is the dual with Tate twist of the geometric cohomology, so has the same irreducibility; a constant quadratic twist does not affect it either. On the ordinary affinoid the column (1,r) spans the unit-root direction. In fact its horizontality follows from the Riccati equation
$$r'=1/4-r^2/q(s),$$
and Frobenius preservation follows directly from B32:
$$C_p(s)\binom{F(s^p)}{V(s^p)}=\binom{F(s)}{V(s)},\qquad
C_p(s)\binom{1}{r(s^p)}=U_p(s)\binom{1}{r(s)}.$$
The second identity holds in the ordinary function ring by analytic continuation of the cusp identity; U_p is a unit there.

If r had an analytic germ at eta, these horizontal and Frobenius-line identities would be identities of germs: they hold after evaluating in H(eta), and evaluation is injective. For the Frobenius identity one uses the actual Frobenius lift, which takes eta to eta; substitution acts continuously on H(eta). One can restrict to a strict neighborhood of the tube of a nonempty smooth ordinary affine open of the residue line contained in the germ domain: remove the finitely many missing residue directions, the cusps and the supersingular points, enlarging the excluded finite set to be Frobenius invariant. A neighborhood of the Gauss point contains such a strict neighborhood, by the rational-annulus description of neighborhoods of a type-II point on the analytic projective line. Shrink further so the nonzero Frobenius scalar is invertible. The analytic column (1,r) then defines a horizontal rank-one submodule with Frobenius on the dagger neighborhood; the induced overconvergent connection is the restriction of the full connection (equivalently its overconvergent stratification restricts to the horizontal submodule). This is a rank-one overconvergent sub-isocrystal on that ordinary open. All hypotheses of Crew's Proposition 4.11 still hold on this open. The contradiction proves the theorem. ∎

The argument is stronger than the mod-p Hasse radical test and applies at p=3 as well. It is an application of an established geometric non-overconvergence theorem, not a new proof of Crew's theorem.

Two useful pullback versions are the following.

- If a rational coordinate f at a Gauss point of a local coordinate z has fractional linear nonconstant reduction, then r(f(z)) is likewise transcendental over the analytic germ field there. Indeed the residue fractional linear map has a simple rational inverse at the generic point. Lift that inverse rationally and solve f(z)=s by the same analytic Hensel argument (the derivative is a residue unit); the resulting inverse germ identifies the two Gauss germ fields and their residue embeddings. A polynomial relation for r(f(z)) would give one for r(s).
- For f(z)=z^d with d≥1 prime to p, r(z^d) is transcendental over the Gauss germ field in z. Otherwise the analytic Hensel lemma makes it an analytic germ there. After a finite unramified extension containing mu_d, the finite morphism z↦z^d has the unit Gauss point as the sole point over the unit Gauss point (the residue map sends closed residue points to closed points). By properness of this finite morphism shrink a base neighborhood so its entire inverse image lies in the extension domain. Average over the deck group, or use the finite analytic algebra trace divided by d, to descend the germ. At the base Gauss point its value is r(s); this is an analytic germ at the base, contradicting B36. The trace of an analytic function under a finite morphism is analytic, as follows on affinoids from the finite module trace. No assertion is needed for arbitrary maps with several nontrivial analytic branches above the Gauss point.

## B37. An all-order obstruction to the nonlinear finite-difference scalars

**Theorem B37.** Let p be odd with p|c, and 1≤j<p. At either inner boundary point of B31, no nonconstant rational transform R(t,V_j(t)) (R in Q(t)(X), nonconstant in X) can continue meromorphically to an open neighborhood from the original germ. This includes the residue-canceling scalar Z_{j,S} of B35 at each selected prime.

**Proof.** Work in the z-coordinate of B35 at the chosen inner Gauss point. There |delta|=p^-k, and |f|=|1−f|=1 at the Gauss point, with fractional linear reduction f_0. For every i≥1 up to j the full relative period matrix
$$P_i=Y(f_i)Y(f)^{-1}$$
has an actual analytic germ at that point, by the relative Taylor construction B22: |i delta|max(1,|f/(1−f)|) is strictly less than p^(-1/(p−1)), and the theta-frame rational gauge is a unit near this Gauss point. This does not assume that Y(f) individually extends. On the incoming branch it maps the actual first column of Y(f) to that of Y(f_i). Write its upper row (a_i,b_i). For i≥1, b_i is nonzero as a germ: in the determinant-one frame its first relative Taylor term is i delta/(1−f), of norm |delta| at the Gauss point since i<p, while every higher term has strictly smaller norm by the factorial bound in B22. For i=0 the identity matrix gives a_0=1,b_0=0.

Let r=r(f(z)) and X=F(f)^(-2) on the incoming branch. With z-derivatives define the nonzero logarithmic derivative D=V_j'/V_j. By the formula for L' and the first-column identities,
$$D=X\,\mathcal R(z,r),\qquad
\mathcal R(z,T)=\sum_{i=0}^j \frac{n_i f_i'}{q(f_i)(a_i+b_i T)^2}.$$
The coefficients of this rational function in T belong to the analytic germ field at the inner Gauss point. The r-equation and the derivative of X are
$$r'=f'(1/4-r^2/q(f)),\qquad X'/X=-2f'r/q(f).$$
Therefore
$$\frac{D'}D=-\frac{2f'r}{q(f)}+
\frac{\partial_z\mathcal R+\partial_T\mathcal R\, f'(1/4-r^2/q(f))}{\mathcal R}\bigg|_{T=r}.$$
As a rational function of the indeterminate T, the right side is nonconstant: at T=infinity all i≥1 terms of R are O(T^-2), whereas the i=0 term is the nonzero constant n_0 f'/q(f). Thus the displayed expression is −2 f' T/q(f)+O(1), with a nonzero linear term. These assertions are algebraic in the coefficient field, not p-adic asymptotics in the actual value r.

If R(t,V_j) extended, then V_j would be algebraic over the analytic germ field when restricted to the incoming annulus: it satisfies the nonzero polynomial obtained from numerator−value times denominator of R. Work in the differential field of meromorphic functions on smaller incoming annuli (germs approaching this Gauss point along the arc). Characteristic zero algebraicity is preserved by differentiation. Since V_j is nonconstant, D is nonzero and D'/D would be algebraic over the germ field. The nonconstant rational equation just proved would force r(f(z)) to be algebraic over it as well. The latter is already an element of H(eta_z), from the ordinary analytic r evaluated on the pullback ordinary affinoid. Any polynomial identity for it on the incoming annulus persists at the Gauss point by continuity of its coefficients and r; nonzero germ coefficients remain nonzero there. This contradicts B36's fractional linear pullback version. The Berkovich tree and the identity theorem ensure that a connected continuation from the mark crossing this boundary agrees on that incoming arc. ∎

Thus even deliberately passing the first fractional residue test does not suffice in this family. The obstruction uses the *full* geometric connection through its non-overconvergent unit-root direction, not just failure of one scalar coefficient to be integral.

There is also a quantitative cap on the possible gain. For p|c, all the f_i are small on the original B31 common tube (because |ct|<1 there), so the V_j and polynomial Z candidates have radius at least p^(k/3) from actual domains. Theorem B37 forbids both inner boundary disks, whether or not a candidate could cross the outer direction. Hence every connected continuation domain is contained in the complement of the two closed disks |t+1/a|≤p^-k and |t+1/b|≤p^-k. This larger adapted tube has exact capacity radius p^(k/2), by Bost–Chambert-Loir Example 5.12 applied to the rational function
$$p^{-k}(t+1/a)(t+1/b)/t^2$$
with its unique pole of order two at zero. Thus even allowing arbitrary outer continuation, the radius is at most p^(k/2), still far short of the dual-cotangent reduced cost after the c² rescaling of B18. We do not claim attainment of this upper bound or exclude an intermediate outer gain.

## B38. A two-factor all-order obstruction for the common Dwork products

This is a further nonlinear test, now for B11's prime-specific multiplicative Frobenius quotients, whose first residues were already rational.

Write the actual geometric normalized comparison of B32 as
$$C_p(s)=\begin{pmatrix}a(s)&b(s)\\c(s)&d(s)\end{pmatrix},\qquad
\det C_p=p,\quad \tau(s)=s^p.$$
The letters here are matrix entries, unrelated to the abc triple. Its cusp upper entry b(0)=b_p=−(p−1)log_p16 is nonzero for every odd p: a rational unit 16 is not a p-adic root of unity, and the Iwasawa log vanishes on such units only on the roots of unity. Thus b is a nonzero analytic germ at the Gauss point. From B36's first-column identity,
$$W(s):=d(s)-b(s)r(s)=p/U_p(s)$$
in the ordinary function ring. In particular W is a nonzero element of H(eta), transcendental over K_eta by B36. It obeys a useful Riccati equation:
$$W'=\alpha W^2+\beta W+\gamma,\quad
\alpha=\frac1{b q},\quad
\beta=-\frac d{b q}-\frac{a\tau'}{b q(\tau)},\quad
\gamma=\frac{p\tau'}{b q(\tau)}.$$
To verify it, the full horizontality equation gives b'=d/q−a tau'/q(tau), d'=b/4−c tau'/q(tau). Differentiate W using r'=1/4−r²/q and substitute r=(d−W)/b and ad−bc=p. All coefficients are meromorphic analytic germs and alpha,gamma are nonzero.

**Theorem B38.** For positive distinct integers d_1,d_2 prime to p and nonzero integers n_1,n_2, the germ
$$U_p(z^{d_1})^{n_1}U_p(z^{d_2})^{n_2}$$
does not extend meromorphically to an open neighborhood of the unit Gauss point from zero.

**Proof.** Pull back W and its Riccati equation by s=z^{d_i}. The resulting W_i are transcendental over the Gauss germ field by the monomial pullback version of B36. Their Riccati coefficients alpha_i,beta_i,gamma_i are the pulled-back coefficients multiplied by the derivative of the argument. They have alpha_i,gamma_i nonzero. If the asserted product extended, its inverse times a scalar would give W_1^{n_1}W_2^{n_2}=P in the analytic germ field. This identity holds also in H(eta), since W_i are actual ordinary-affinoid functions there. Differentiating gives
$$P'/P=\sum_{i=1}^2 n_i(\alpha_i W_i+\beta_i+\gamma_i/W_i).$$
If |n_1| differs from |n_2|, put g=gcd(|n_1|,|n_2|). Over an algebraic extension of the coefficient field, the monomial relation permits the parametrization W_1=A Z^(n_2/g), W_2=B Z^(-n_1/g), with A,B nonzero algebraic constants over that field. Indeed extract roots of P, adjust any root-of-unity factor, and use Bezout for the two relatively prime reduced exponents. The derivative equation is then a nonconstant Laurent polynomial equation in Z: the four nonzero signed exponents are distinct and the alpha,gamma coefficients are nonzero. It forces Z and hence W_i algebraic, a contradiction.

If |n_1|=|n_2|, the relation instead gives W_1=lambda W_2 or W_1=lambda/W_2 with lambda algebraic and nonzero. For W_2 not to be algebraic, both coefficients of W_2 and 1/W_2 in the derivative equation must vanish. In either sign case this implies alpha_1 gamma_1=alpha_2 gamma_2 by multiplication of the two coefficient equalities. But near the cusp,
$$\alpha_i\gamma_i=\frac{p^2 d_i^2}{b_p^2 z^2}+O(z^{-1}).$$
This follows from q(s)~s, tau'/q(tau)~p/s and b(0)=b_p. The leading coefficients are different because d_1,d_2 are distinct positive integers in characteristic zero. Equality of the analytic germs would give equality of their Laurent expansions at the cusp, by the identity theorem on the connected pullback ordinary affinoid and the actual cusp continuation of C_p. This contradiction proves the remaining case. ∎

In particular for B11's common Möbius product with exactly two selected primes p and l, at the selected prime p the exact description is U_p(z)^2/U_p(z^l)^2. Theorem B38 excludes crossing the unit Gauss point, so its optimal local open-tube radius there is one, despite its proved closed ordinary affinoid continuation and rational residue. The same conclusion for one selected prime follows immediately from W's transcendence. This statement does not cover three or more independent monomial factors or B14's tuple-dependent arguments with constant reductions. No independent joint transcendence assertion for arbitrarily many Riccati solutions is being made.

## B39. Cubic modular correspondence and the geometric normalization

We now go beyond the single degree-two Landen chain. Put
$$f_3(z)=\frac{z(z+2)^3}{(1+2z)^3},\qquad
g_3(z)=\frac{z^3(z+2)}{1+2z},\qquad m(z)=1+2z.$$
These are the classical degree-three elliptic modular parameters. We give a self-contained verification of their actual period identities, so no uncertain choice of modular branch is needed.

For the Legendre differential equation y''+P(s)y'+Q_0(s)y=0, where P=(1−2s)/q(s) and Q_0=−1/(4q(s)), the pullback by a rational r has coefficients
$$P_r=P(r)r'-r''/r',\qquad Q_r=Q_0(r)(r')^2.$$
Direct rational simplification gives
$$P_{f_3}=P_{g_3}-2m'/m,\quad
Q_{f_3}=Q_{g_3}-P_{g_3}m'/m+2(m'/m)^2-m''/m.$$
Both sides are the pulled-back equation for the gauge m times a solution on the right. At z=0 the common equation has repeated indicial exponent zero, with a unique analytic normalized solution of value one (coefficient recursion has n² leading factors). Thus
$$\boxed{F(f_3(z))=(1+2z)F(g_3(z)).}$$
Let B_r=q(r)/r'. In this case
$$B_{f_3}=-\frac{z(z-1)(z+1)(z+2)}{2(1+2z)^2},\qquad
B_{g_3}=-\frac{z(z-1)(z+1)(z+2)}6.$$
The logarithmic derivative formula for L and B_g/(B_f m²)=1/3 show that L(f_3)−L(g_3)/3 is constant. The cusp leading terms 8z and 2z³ fix the constant log(256)/3. Consequently the exact multiplicative and frame identities are
$$\boxed{Q(f_3)^3=256 Q(g_3),}$$
$$Y(f_3(z))=H_3(z)Y(g_3(z))K_L^{(3)},$$
$$H_3(z)=
\begin{pmatrix}
1+2z&0\\
-z(z-1)(z+1)(z+2)/(1+2z)^2&3/(1+2z)
\end{pmatrix},\qquad
K_L^{(3)}=\begin{pmatrix}1&\log_p(256)/3\\0&1/3\end{pmatrix}.$$
In the p-adic formula the logarithm is Iwasawa's, and the exact rational factor 256 is retained in the multiplicative identity. The frame formula follows by differentiating both solutions using B_r; det H_3=3 and det K_L^(3)=1/3. In the shifted cusp frame of B33 (replace L by L−log_p16) the constant matrix is diag(1,1/3), and the normalized geometric Frobenius K_p is diag(1,p). Alternatively direct commutation of K_L^(3) with the upper-triangular K_p selects b_p=−(p−1)log_p16 again. This is an independent cubic check on B32's geometric normalization.

The degree-two and degree-three identities give mixed correspondences as well: on a common algebraic cover adjoin square roots r= sqrt(f_3(z)), s= sqrt(g_3(z)) and apply Landen to obtain f'=4r/(1+r)^2 and g'=4s/(1+s)^2. In normalized nome Q/16, the two squared nome identities and the cubic identity imply (Q(g')/16)^2=(Q(f')/16)^6, with the positive cusp branch fixing the sign. Thus the mixed 2–3 paths have exact correlated nome weights and frame gauges, not independent pairings. But their zero-weight monomials are constant, just as for one Landen chain. A new scalar must use more than the exact multiplicative isogeny relation itself.

## B40. A concrete cubic Frobenius defect and an explicit full-connection collar

A nonconstant correlated scalar does exist: compare the cubic isogeny with the ordinary rational cube map rather than with itself. For any odd p put
$$\mathcal W_p(s)=\frac{Q(s)^p}{Q(s^p)}
=\frac{J(s)^p}{J(s^p)}.$$
This is a unit in Z[1/2][[s]], hence A-analytic (positive local convergence follows as in B29). It is nonalgebraic: at real s increasing to one, let E(s)=L(1)-L(s), of size 1/log(1/(1-s)). Integration of L' over the interval from s^p to s shows E(s^p)-E(s)=O(1/log(1/(1-s))²), for fixed p. Thus p L(s)−L(s^p) deviates from its finite limit by a nonzero term of size (p−1)E(s), and the exponential again has a reciprocal-logarithmic, non-Puiseux variation.

For p=3 the cubic correlation gives the actual common scalar
$$\boxed{\mathcal W_3(f_3(z))=256 Q(g_3(z))/Q(f_3(z)^3).}$$
It is dyadic integral, nonalgebraic (nonconstant rational pullback preserves transcendence), and A-analytic. The two arguments g_3 and f_3³ agree modulo 3 away from the reduced pole, but they are not equal as rational functions. In the shifted cusp frame the cubic weight diag(1,1/3) cancels the geometric Frobenius diag(1,3), giving the exact geometric full transport identity
$$\boxed{Y(g_3(z))Y(f_3(z)^3)^{-1}=H_3(z)^{-1}C_3(f_3(z)).}$$
The constant shift cancels from the left-hand relative product. This is a genuine correlated use of full rank-two Frobenius, not the uncorrected b=0 matrix or a pairing of independent frames. Its cusp log difference is log_3(1/256), exactly the upper off-diagonal constant selected by B32 after removing H_3.

### Explicit open width for that full transport

Let epsilon=1/32 and use the adapted open domain on the 3-adic z-line
$$\boxed{\Omega=\{|z|_3<3^\epsilon,\ |z-1|_3>3^{-\epsilon},\ |z+1|_3>3^{-\epsilon}\}.}$$
It contains zero, the Gauss point, and strict collars in the two finite removed directions and the outer direction. The full relative comparison on the left of the preceding identity is analytic on Omega.

**Proof.** Put R=(1+2z)/(z+2), s=f_3(z)^3=z³/R^9, and delta=g_3/s−1=R^8−1 (regular at zero). On Omega, |z+2|=|1+2z|=|z−1|, because the differences from z−1 or 2(z−1) are 3 and epsilon<1. Thus |R|=1 and
$$|R+1|=\left|\frac{3(1+z)}{z+2}\right|<3^{-1+2\epsilon},\qquad
|\delta|\le |R+1|.$$
Also |s+z³|<3^{-1+5epsilon} and |1+z³|=|1+z|³>3^(-3epsilon), by the identity (1+z)^3−3z(1+z)=1+z³ and strict dominance. As epsilon<1/8 the error in s is smaller, so |1−s|>3^(-3epsilon), |s|<3^(3epsilon). Hence
$$|\delta|\max(1,|s/(1-s)|)<3^{-1+8\epsilon}<3^{-1/2}.$$
The actual relative Taylor estimate B22 at p=3 applies, including at z=0 via the relative rational formulas. The determinant-one gauge change is regular there. On a small cusp disk the same Taylor comparison equals Y(g_3)Y(s)^(-1) with the chosen Iwasawa logarithm: the relative logarithm is the convergent log(g_3/s), since g_3/s∈1+3O_3 on that disk. At the mark it is log_3(1/256), so this is precisely the normalized geometric comparison in the preceding identity. Analytic uniqueness then identifies the two comparisons on their common domain. ∎

The exact capacitary radius at zero of Omega is 3^(epsilon/3)=3^(1/96), by Bost–Chambert-Loir Example 5.12 applied to
$$3^{-1}(z^2-1)^{32}/z^{96}.$$
Its strict superlevel set |.|>1 is exactly Omega and its unique pole at zero has order 96 with polar leading coefficient of norm 3. Thus there is a concrete quantitative OPEN continuation gain for the **full rank-two comparison** beyond the old scalar small-argument disk. It is not yet a gain for the A-analytic mirror scalar.

### Why the correlated mirror scalar cannot inherit the collar (all odd p)

**Theorem B40.** The scalar W_mir(s)=Q(s)^p/Q(s^p), for every odd p, cannot be meromorphically continued from zero through the unit Gauss point. The same is true of any nonconstant rational transform of that scalar over Q(s). In particular the cubic correlated scalar above does not inherit Omega.

**Proof.** Use the actual full C_p with notation of B38. On the incoming cusp disk, the nonzero logarithmic derivative D of W_mir satisfies
$$D=F(s)^{-2} R(s,r),\qquad
R(s,T)=\frac{p}{q(s)}-\frac{p^2\tau'}{q(\tau)(d-bT)^2}.$$
Indeed dlog W_mir=p L'(s)−tau' L'(tau); F(tau)^(-2)=U_p(s)^2 F(s)^(-2) and U_p=p/(d−b r). The expression R has nonzero constant limit p/q as the indeterminate T tends to infinity (b is a nonzero germ). Therefore
$$\frac{D'}D=-2r/q+
\frac{\partial_s R+\partial_T R(1/4-r^2/q)}{R}\bigg|_{T=r}$$
is a nonconstant rational function of r over the analytic germ field, with simple linear term −2T/q at infinity. Exactly as in B37, meromorphic continuation of a nonconstant rational transform would make W_mir, D'/D and then r algebraic over that field on the incoming branch. Evaluation of the resulting polynomial relation for r at eta is legitimate from its ordinary-affinoid continuation. This contradicts B36. At p=3, f_3 has fractional linear reduction −z at the unit Gauss point: its rational parameter reduces after cancellation of the common factors z−1. It therefore has an analytic inverse germ there as in B36. Continuation of W_mir(f_3(z)) through that point would give continuation of W_mir(s) through its Gauss point. ∎

This resolves the concrete cubic trial: genuine modular correlation and positive-width continuation of the full normalized matrix are achieved, but the scalar still encounters the infinite unit-root obstruction. In particular the disappearance of a fractional Hasse residue at p=3 (where m=1) is not sufficient.

## B41. Remaining independent S021 task

1. Preserve the multiple-argument residue-canceling scalar Z_{j,S} and the all-order obstruction B37, rather than keep increasing powers in that same family. The two inner boundary directions alone now have a proved unit-root obstruction even for nonlinear rational transforms, despite cancellation of the first Hasse symbol. Outer continuation of the powered family is not settled, but the exact p^(k/2) upper bound remains.
2. Seek genuinely different multiargument operations involving more than one independent connection direction, so a scalar does not reveal the single non-overconvergent unit-root line by the logarithmic derivative/Riccati tests above. B38 excludes two distinct monomial Dwork factors, not arbitrary products of three or more independent factors or general arithmetic-dependent arguments. A joint differential-algebraic cancellation theorem or explicit construction is needed.
3. Use the actual cubic and mixed degree-two/three correlations and the quantitative collar B40 as a benchmark. Exact isogeny weight cancellation alone gives constants; the cubic mirror Frobenius defect is nonalgebraic and A-analytic but cannot inherit its full matrix collar. Investigate different regularized scalars of correlated full connections that avoid the unit-root extraction and the good-prime logarithm obstruction of B25.
4. Any new scalar must be proved nonalgebraic, A-analytic at all good primes, and meromorphically continuable on actual adapted OPEN domains. Quantify a net height-minus-conductor lower bound for their capacitary degree. No such sharp bound, GP proof or abc proof has been found.

## Verification and references

The script [check_nonlinear_cubic.py](../computations/check_nonlinear_cubic.py) was actually executed in Python 3.13.5 with SymPy 1.14.0. Output: 240 exact bivariate finite-difference series coefficient checks, 146 nonzero Hasse derivative symbol checks, exact rational cubic ODE/gauge/normalization identities and 44 period/mirror coefficients, the exact Riccati identity and 360 distinct-power checks, and four strict rational collar exponent inequalities. All passed. These checks complement the written proofs; they do not prove an analytic monodromy theorem or global capacity gain.

Essential external input: R. Crew, *F-isocrystals and their monodromy groups*, Ann. Sci. ENS 25 (1992), 429–464, [DOI and PDF](https://www.numdam.org/item/10.24033/asens.1655.pdf), p.430 and Proposition 4.11 (printed pp.457–459), checked directly including page images; it supplies the SL_2 overconvergent monodromy theorem used in B36. The full normalized geometric Frobenius and its cusp realization are exactly B32, using Asakura–Hagihara (arXiv:2307.08940, the checked specialization there), and the ordinary Dwork logarithmic derivative is B11/B13. Bost–Chambert-Loir Example 5.12 supplies the explicit radii; Definition 3.7, Proposition 3.8 and Theorem 7.9 supply the graph and adapted-tube criteria as in B1. The cubic identities are verified here by the rational ODE and cusp calculation; no novelty claim for classical modular transformations. The analytic Hensel and Riccati arguments are given above. No independent review or Lean verification.
