# AHE3–5 — Independent lower-size tests, obstructions and stable Frey transfer

F0.7a-H / F0.5c-H. CP-H01. No abc/Szpiro/GP or other conjectural comparison used. This is not a proof of the required lower bound.

## AHE3 (proved here): strong actual near-CM obstruction to discarding the conductor lattice

Consider the genuine infinite semistable family
\[
 E_n:y^2+y=x^3-nx,\qquad n\ge1,\quad 3\nmid n.
\]
Here b_2=0,c_4=48n,c_6=-216,Delta=64n^3-27=(4n-3)(16n^2+12n+9). Delta is odd and prime to 3, and gcd(c4,Delta)=1. Thus this displayed model is everywhere minimal and semistable, not just a formal family of Hodge lattices. It includes 37a1. With the actual class v of AHE1, put t=n^(-3/2)/4 and rescale x=n^(1/2)X, y+1/2=n^(3/4)Y. The complex curve becomes Y^2=X^3-X+t. Its Hodge projection alpha_0(t) of X dX/(2Y) onto dX/(2Y) depends real-analytically on t near 0: a smooth proper analytic family has locally constant homology and holomorphic period integrals of these classes, and the Hodge projection is the quotient of their real-analytic period determinant by a nonzero area. At t=0 the automorphism (X,Y)->(-X,iY) acts by i on the holomorphic differential and -i on the second-kind class, so alpha_0(0)=0. Thus alpha_0(t)=O(t) and the area A_0(t) is bounded above and below by positive constants. Scaling gives
\[
 A_n\asymp n^{-1/2},\quad h_F(E_n)=\tfrac14\log n+O(1),\quad
 \alpha_n=n^{1/2}\alpha_0(t)=O(n^{-1}).
\]
For the **actual dualizing** extension L (conductor ignored), take the integral lift v itself:
\[
 e^{s(L)}\le (A_n/\pi)|\alpha_n|=O(n^{-3/2}),\qquad
 s(L)\le -6h_F(E_n)+O(1).
\]
This excludes any uniform lower bound s(L)>=-delta h_F-C for delta<6, even on genuine semistable curves over Q. In particular, proving one for the larger dualizing lattice and transferring merely by polarization or dropping the finite conductor condition cannot establish the target. It also refutes archimedean-only claims controlling the defect of every integral primitive second-kind lift. It is **not** a counterexample to the full U.

Indeed for p|N_n, node equations are 3x_p^2=n, 2y_p=-1, 8x_p^3=1 mod p. Thus an admissible m satisfies
\[
 3m^2\equiv n,\quad 8m^3+1\equiv0\pmod{N_n}.
\]
N_n>1 and m cannot be zero. For large n, |alpha_n|<1/2, so e^{s(U)}>=A_n/(2pi) and exact splitting is excluded on this tail. This lower estimate only reaches delta=2. A stronger actual bound on an explicit infinite subfamily: if p=4n-3 is prime (infinitely many such n, by infinitude of primes 1 mod 4; p!=3 so 3 does not divide n), the unique node at p has x_p=1/2. Then every admissible m has |m|>=(p-1)/2=2n-2, and e^{s(U)} is at least c sqrt(n). The same proof holds when 4n-3 is squarefree; more generally the bound uses rad(4n-3), as all of its prime factors impose the same 2m+1 congruence. This is independent full-size positivity on a thin/explicit favorable family, not a general breakthrough; for such n the conductor is already large. On the full family a lower estimate for least |m| of order n^{epsilon} (epsilon>0) would give some delta<2, and n^{1/2-o(1)} would give the sharp target. The two displayed simultaneous congruences are exact; they do not prove this magnitude. They also show that a large conductor is not interchangeable with an independently lower-bounded real defect.

**CM controls:** for y^2=x^3-x over Q, the same involution shows the rational second-kind class is entirely of type (0,1); the integral dualizing class is primitive by the same zero-section Čech construction (on the admissible minimal model). This is an exact split for L, but the curve has additive reduction at 2 (Delta=64, c4=48), so not an instance of semistable U. In fact, for any local good-reduction generalized minimal equation with j=1728 in residue characteristic 2, one has c6=0, v(c4)=2v(2) from c4^3=1728 Delta, and v(b2)=v(2) from c4=b2^2-24b4. The anti-Hodge lift on a j=1728 curve is (x+b2/12)w, by the automorphism on the short Weierstrass equation. Since v(b2/12)=-v(2)<0, the good-reduction lattice cannot contain that primitive lift. Thus even a rational CM splitting is not automatically an **integral** isometric splitting after stable reduction. This local calculation requires a chosen complex embedding to identify the anti-Hodge line and a local equation over a number field; the rational expression then gives the same line at the finite place. No global splitting assertion for other CM orders. No proof of qualitative nonvanishing for all non-CM curves is claimed: period linear-independence theorems alone do not control the quadratic real quasi-period relation.

## AHE4 (proved obstruction in specified class): Atiyah, curvature, isogenies and congruences

1. On Spec Z the sheaf Omega^1_{Z/Z} is zero. Consequently the ordinary relative arithmetic Atiyah class of any vector bundle on that base (BK II) is zero, irrespective of the Hodge splitting parameter. Over Spec O_K the ordinary relative cotangent is torsion with zero complex fiber, so this same base Atiyah class cannot carry the missing real splitting discrepancy. A different arithmetic base or a moduli Atiyah class is necessary; BK II Thm 3.2.5 concerns line bundles with algebraic unitary connections on a proper smooth variety over a number field, not algebraicity or magnitude of a complementary Hodge subspace. Its function-field argument in §4 is not a number-field inequality. A typed comparison to AKS28/31 is open. The actual local node evaluation is on xw modulo ordinary cotangent, not an arithmetic derivation on the base.
2. Bott–Chern energy of an ordinary real splitting of an exact Hermitian sequence on an arithmetic point cannot recover a singular logarithmic lower bound by continuity alone. In coordinates take subline generator length u, quotient generator length pi/u, orthogonal lift, and lattice lift tilted by a real defect d. The determinant is constant (pi times any conductor factor), the norm ratio of the tilted splitting versus the orthogonal one is sqrt(1+d^2), and its log is (1/2)log(1+d^2), tending to zero as d->0. In contrast log |d| tends to minus infinity. A uniform determinant estimate or a bounded smooth anomaly on these sequences cannot exclude near-splitting. AHE3 supplies actual Hodge geometry in which this degeneration occurs for L; U's congruence must enter any argument for U. Arithmetic Bogomolov–Gieseker would require an actual generically semistable bundle on an arithmetic surface with independently controlled intersection and anomaly, not a Hermitian extension on Spec Z or a pulled-back bundle whose generic degree is zero. No such construction proved.
3. Isogenies: Hodge projection is functorial over C, but an integral splitting of U need not be preserved by a quasi-inverse at primes dividing the degree. On a rational isogeny phi, phi^*w'=a w (a rational), and on the primitive quotients it acts by d/a, where d=deg phi, by cup functoriality. Thus a normalized real splitting defect transports by a^2/d as a scalar before metric conversion; with areas A'=a^2 A/d (pullback integration) the full physical norms match for *transported rational splittings*. Integral splitting requires checking the actual image lattice and primitive quotient, not rounding the rational lift. This gives no new lower bound without integrality and congruence estimates. Do not equate p-adic Tate/unit-root complements with the complex Hodge complement.
4. For p not dividing 6, the integer T=12m-b2 satisfies T^2=c4 and T^3=c6 modulo N away from 2,3. Write N'=N/gcd(N,6). If an actual near split occurs, T is close to the scaled E2* of AHE2. A necessary exact arithmetic condition is N' divides gcd(c4-T^2,c6-T^3); in particular if |T|<=C sqrt(|c4|) then either c4=T^2 or N'<= (1+C^2)|c4|. This is an upper bound on the possible modulus, not the desired lower bound on conductor. Eliminating T without the size of its residue is not positivity. On a fixed complex compact shape, uniform analytic curvature likewise allows approximations to CM; a genuine restriction on the coupled modulus and modular quasi-period is needed.

## AHE5 (conditional application; independent transfer proved): fixed-field Frey bridge with dyadic and discriminant costs

Let positive primitive A+B=C with H=C. Permute the signed relation into a+b=c with b even, a,c odd (signs allowed), max(|a|,|b|,|c|)=H, k=v2(b)>=1. Sign can be chosen so a=-1 mod 4. Take
\[
 E:y^2=x(x-a)(x+b).
\]
Raw discriminant 16(abc)^2 and c4=16(a^2+ab+b^2). At every odd prime the raw equation is minimal, good off abc and multiplicative at primes dividing abc, because c4 is a unit at each such prime. These statements persist over every extension. For k>=4 the integral change x=4X,y=8Y+4X gives
\[
 Y^2+XY=X^3+\frac{b-a-1}{4}X^2-\frac{ab}{16}X,
 \quad \Delta_{\min}=(abc)^2/2^8,\quad c_{4,\min}=a^2+ab+b^2.
\]
Both coefficients are integral and c4 is odd, so good at 2 for k=4 and multiplicative for k>4. The exact rational conductor is rad(abc)/2 for k=4 and rad(abc) for k>4. No need to assume a general Legendre curve is semistable over Q.

For 1<=k<=3, the raw v2(j)=8-2k>0 gives potential good reduction at 2 (standard local elliptic reduction theorem). A single fixed number field K suffices for all these curves and all k: over Q_2 the full 3-torsion field has degree <=|GL_2(F_3)|=48; inertia on T_3 is finite under potential good reduction (Néron–Ogg–Shafarevich). After adjoining E[3] it lies in 1+3M_2(Z_3), which is torsion-free (3-adic logarithm or successive binomial valuations). Hence inertia is trivial and good reduction follows. Finitely many local extensions of Q_2 of degree <=48 occur up to isomorphism (standard local-field finiteness via Krasner); in a fixed algebraic closure their finite compositum L is finite. Choose a number field with a completion containing L by approximating a primitive-element polynomial and Krasner's lemma, then take its Galois closure K; every dyadic completion contains a copy of L. This is a fixed field independent of a,b,c; its absolute discriminant D_K, degree and all its ramified primes are fixed. No claim that bounded degree alone bounds global discriminant, or that K is unramified away from 2. At odd primes and at dyadic k>=4 semistability persists, and for k<=3 there is now good reduction at 2. Minimal regular models over O_K and Cais local theorem thus apply everywhere.

Let d=[K:Q], Faltings height h_F be the normalized degree of W with the norm in AHE2. Over K the actual U has exact Hodge subline I W where I is the product of multiplicative prime ideals, quotient B=W^vee with metric factor pi. This follows by the same local Čech proof or Cais 6.7 at each prime, with local minimal equations (global freeness not required). Hence normalized degrees are
\[
 \widehat\deg(IW)=h_F-\frac{\log N_{K/Q}I}{d},\quad
 \widehat\deg B=-h_F-\log\pi.
\]
The normalized BK log-size uses the RMS over all embeddings, not an unnormalized sum. Theorem 3.7.3 gives
\[
 2h_F+s(U)\le \frac{\log N I}{d}+\frac{\log|D_K|}{d}-\log(2\pi).
\]
For every rational p, sum_{P|p} f_P<=d (even at ramified primes). Therefore log NI/d<=log rad(abc), with no penalty from the fixed field's extra primes of ramification since good reduction remains good. All field/different cost is retained explicitly in the displayed bound.

The needed height bound is sharper than just using Delta. Let w_raw be the rational differential of the raw equation. At odd places it generates the stable Hodge line. At dyadic places its scaling to a local minimal differential has valuation (v_P Delta_raw-v_P Delta_min)/12: for k>=4 this is e(P/2), and for k<=3 it is e(P/2)(4+2k)/12, bounded by e(P/2). Translation does not alter this differential scaling. Thus the normalized finite correction between the degree of W and -log||w_raw|| is at most log 2 in absolute value (in the standard scaling convention minimal w=u*w_raw, the correction is negative). Here all complex embeddings are of the same original Q curve. Since Delta_raw>0, j>=1728 and one can choose a fundamental rectangular tau=iy, y>=1 (rotation of the period basis if needed). From c4_raw=(2pi/Omega_1)^4 E4, E4 bounded above on the standard fundamental domain, and y<=C(1+log max(1,j)) by the cusp q-expansion j=q^-1+744+O(q), one obtains
\[
 h_F\ge \tfrac14\log c4_{\rm raw}-\tfrac12\log y-O(1)
      \ge \tfrac12\log H-O(\log(2+\log H)).
\]
Indeed a^2+ab+b^2 is comparable to H^2, and j=c4_raw^3/Delta_raw<=O(H^6). These statements are elementary uniform real estimates, no target conductor-height inequality.

**Conditional consequence.** If the independent size estimate s(U)>=-delta h_F-C holds on this fixed-K stable Frey family with fixed delta<2, then (1-delta/2)log H <=log rad(ABC)+O(log(2+log H)); if it holds for every delta>0 then sharp abc follows by absorbing the loglog and choosing delta smaller than the desired exponent loss. For delta=0 the same leading coefficient follows. This proves the needed family, finite conductor, dyadic and height bridge, not the premise. A bound only on semistable E/Q does not by itself cover k<=3. Actual field K can be constructed effectively by enumerating the finite local torsion fields, but its explicit defining polynomial and numerical discriminant are not computed here; the proof only needs fixed existence and a finite constant.

References for AHE3–5: Cais and BK as audited in AHE1–2; Silverman, Arithmetic of Elliptic Curves, Ch. VII (minimal models, good reduction and potential good reduction, §7 Néron–Ogg–Shafarevich and Cor 7.3), Ch. III (Weierstrass transformations); Serre, Local Fields, Krasner/local finite-extension theorem (finite extensions of bounded degree of a p-adic local field). The actual local torsion-field degree and the globalization argument are supplied above. These classical inputs give semistability and an upper size bound, not lower size. No reliance on other project routes.

## Next independent tests
1. For the actual U seek quantitative separation of the simultaneous T congruences from E2*, especially near CM and cusps; identify either a counterexample or a noncircular full-size estimate on stable Frey models, including k<=3.
2. Investigate arithmetic deformation with the true moduli Hodge/Atiyah extension and conductor ideal, modular congruence and monodromy (including the costs from isogeny denominators and degree); do not replace the real class with a unit-root complement.
3. Compute fixed-K stable local bases and RMS lifting across ramification, then compare actual marked deformation to C/E/D only with original endpoints and costs retained.
