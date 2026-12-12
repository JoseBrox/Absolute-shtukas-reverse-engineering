# AHE33 — Compact CM targets, a full-conductor detector and an equality-branch exclusion

CP-H06, H-004. Uses the actual high-dyadic Frey grid and size formula of AHE14, AHE19, AHE22, AHE25 and AHE27. No new transcendence statement is assumed. The strongest bounds here concern the specified compact neighborhood, not an arbitrary compact shape.

Let \(L+R=H\) be the positive primitive gaps, \(t=L/H\), and \(d_L,d_R,d_H\) the effective prime factors of AHE14 (odd radical, with the exact high-dyadic adjustment on the even gap). Write
\[
 M=d_Ld_Rd_H=4N,\qquad d_Ld_H\mid u,\quad d_Rd_H\mid H-u.
\]
Every such \(u\in\mathbf Z\) is a lift, and its physical norm is
\[
 S_{\rm lift}={4K(t)K(1-t)\over\pi}|f(t)-u/H|.
\]
The complete elliptic integral \(K(t)\) here uses the squared-modulus parameter. Below the integer forms are denoted \(K_i\) to avoid confusing them with that integral. The minimizing size is \(S=\min S_{\rm lift}\); exterior lifts \(u\le0\) or \(u\ge H\) have size greater than 1. On a fixed compact shape interval \(h_F=\frac12\log H+O(1)\). AHE14 gives
\[
 f(1-t)=1-f(t),\quad t<f(t)<1/2\ (t<1/2),\quad
 f'=\tfrac12+\frac{(f-t)^2+w_0^2}{2t(1-t)},\quad
 w_0=\frac{\pi}{4K(t)K(1-t)}\le1/\pi.
\]

## 1. Three further exact affine CM targets

For \(y^2=x^3+a_2x^2+a_4x+a_6\), a root \(r\), and \(A_c=3r+a_2,\ B=F'(r)\), use AHE27's actual degree-two isogeny:
\[
 X=(x-r)+A_c+B/(x-r),\qquad
 Y^2=X(X^2-2A_cX+A_c^2-4B).
\]
Its pullback of invariant differential is \(w\), and \(Xw'\) pulls back to \(2v+(A_c-2r)w\). Thus \(\alpha'=2\alpha+A_c-2r\). For three real roots \(e_3<e_2<e_1\) on the target, \(\alpha'=e_3+(e_1-e_3)f((e_2-e_3)/(e_1-e_3))\). These identities use the actual quasi-period and metric normalization, not merely a chosen modular function.

* For \(j=54000\) (order discriminant \(-12\)), start at \(y^2=x^3+1\), \(\alpha=0\) by the order-three automorphism. Take \(r=-1,A_c=-3,B=3\). The roots on the target are \(0,-3\pm2\sqrt3\), and \(\alpha'=-1\). Their ordered gaps give \(t=1-t_3\) and, by reflection,
\[
 t_3=(2-\sqrt3)/4,\qquad f(t_3)=1/2-\sqrt3/6=(1+4t_3)/6 .
\]
* For \(j=287496\) (discriminant \(-16\)), apply AHE25's Landen correspondence \(t'=[(1-\sqrt{1-t})/(1+\sqrt{1-t})]^2\) at \(t=1/2\) with \(f(1/2)=1/2\). It gives
\[
 t_4=17-12\sqrt2,\qquad f(t_4)=3-2\sqrt2=(1+t_4)/6 .
\]
* For \(j=16581375\) (discriminant \(-28\)), start at \(y^2=x^3-35x-98\) with \(j=-3375\). For the nonreal root \(r=(-7+\sqrt{-7})/2\), the 2-isogeny target translated by \(X'=X-2r\) has short equation with coefficients \(-35u_0^4,-98u_0^6\), where \(u_0^2=(-3+\sqrt{-7})/2\). The polynomial identity is verified exactly in the companion computation. It is isomorphic to the source by scaling \(X'=u_0^2 x,Y'=u_0^3 y\). Its translated Hodge coefficient is both \(2\alpha-r\) and \(u_0^2\alpha\), giving \(\alpha=-1\). Now use the real kernel root 7: \(A_c=21,B=112\), target roots \(0,21\pm8\sqrt7\), \(\alpha'=5\). Consequently
\[
 t_7=1/2-3\sqrt7/16,\qquad
 f(t_7)=1/2-\sqrt7/7=(5+32t_7)/42 .
\]
The subscripts are identifiers, not modular weights. All three are fixed real algebraic shapes in the open interval; their exact affine values are obtained from actual isogenies. The first is particularly advantageous for the full three-gap congruence.

## 2. A new full-conductor polynomial detector at \(j=54000\)

Set
\[
 K_3=16L^2-16LH+H^2,\qquad J_3=6u-4L-H .
\]
For every interior admissible lift,
\[
 M\mid J_3^2-K_3.
\]
Indeed at the three moduli \(d_L,d_R,d_H\), respectively substitute \(L=u=0,\ L=H=u,\ H=u=0\). The stronger identity is
\[
 \boxed{J_3^2-K_3=12(3u^2-4Lu-Hu+2LH)\in12g\mathbf Z,\quad
 g=\gcd(L,u)\gcd(R,H-u)\gcd(H,u).} \tag{33.1}
\]
To see it, set \(X=L-u,Y=H-u,Z=u\). The primitive triple of these integers has pairwise gcds \(\gcd(X,Z)=\gcd(L,u),\gcd(X,Y)=\gcd(R,H-u),\gcd(Y,Z)=\gcd(H,u)\). Their product equals \(\gcd(XY,XZ,YZ)\): prime by prime, at least one of \(X,Y,Z\) is a unit. The quadratic inside (33.1) is \(2XY-2XZ+YZ\). In particular \(M\mid g\); and with reduced shadow \(u/H=P/Q\), \(g\ge H/Q\). The first and third pairwise gcds in \(g\) are relatively prime and divide \(u\); the second divides \(H-u\). Hence \(g\le u(H-u)\le H^2/4\). These are actual finite charges, including the dyadic conditions; none requires a bound on \(Q\).

**Equality is excluded on the relevant branch.** Assume an admissible interior lift \(u>2L>0\) and \(J_3^2=K_3\). The equality means \(H(u-2L)=u(3u-4L)\). Write \(u=g_0a,L=g_0b\) for coprime positive \(a,b\), \(a>2b\). Put \(d_0=\gcd(a-2b,a(3a-4b))\mid4\). Integrality of \(H\) forces \((a-2b)/d_0\mid g_0\); primitivity \(\gcd(L,H)=1\) forces the resulting multiplier to be 1. Therefore
\[
 L=\frac{b(a-2b)}{d_0},\quad H=\frac{a(3a-4b)}{d_0},\quad
 u=\frac{a(a-2b)}{d_0},\quad
 R=\frac{(a-b)(3a-2b)}{d_0},\quad H-u=\frac{2a(a-b)}{d_0}.
\]
An odd prime dividing \(b\) divides \(L\) but not \(u\), impossible. An odd prime dividing \(3a-4b\) divides \(H\) but not \(u\): it cannot divide \(a\) or \(a-2b\) by coprimality. Similarly an odd prime dividing \(3a-2b\) divides \(R\) but not \(H-u\). Thus \(b,3a-4b,3a-2b\) are powers of 2. The last two differ by \(2b\), also a power of 2. Two distinct powers of 2 with difference a power of 2 must be consecutive powers, with the smaller equal to the difference. This gives \(3a-4b=2b\), contrary to \(a>2b\). The exclusion uses only the mandatory odd reduced-support conditions. No special assumption about the even gap is needed for this part.

## 3. Quantitative compact lower size, with a genuinely growing shadow range

Let \(I=[1/16,3/40]\). On \(I\) the displayed derivative formula implies \(f'\le4\), using \(t\ge1/16,\ t<f<1/2,\ w_0\le1/\pi\). Since \(t_3\in(1/15,7/100)\), its distance from any point of \(I\) is at most \(1/120\). The exact value of \(f(t_3)>21/100\) then gives \(f(t)-2t\ge1/40\). Also
\[
 |f(t)-(1+4t)/6|\le |K_3|/(2H^2).
\]
In fact the derivative of the left-hand function before absolute values is bounded by 5 and \(K_3/H^2=16(t-t_3)(t-(2+\sqrt3)/4)\), whose second factor has absolute value greater than \(4/5\) on \(I\).

Suppose \(t\in I\) and the interior lift satisfies \(|K_3|\le g\). If \(u\le2L\), the normalized difference is at least \(1/40\). Otherwise the equality exclusion and (33.1) give \(J_3^2\ge12g-|K_3|\ge11g\). It follows that
\[
 |f(t)-u/H|
 \ge\frac{|J_3|}{6H}-\frac{|K_3|}{2H^2}
 \ge(\sqrt{11}/6-1/4)\frac{\sqrt g}{H}
 \ge \frac{\sqrt g}{4H}.
\]
Combining both cases, using \(4K(t)K(1-t)/\pi\ge\pi\) and \(\sqrt g/H\le1/2\), proves the actual physical estimate
\[
 \boxed{\quad S_{\rm lift}\ \ge {\pi\over40}\frac{\sqrt g}{H}
 \ \ge {\pi\over40\sqrt{H Q}}\quad} \tag{33.2}
\]
and in particular \(S_{\rm lift}\ge c\sqrt M/H\). If \(|K_3|\le M\), (33.2) applies to *all* interior lifts, and the exterior bound yields
\[
 S\ge c\min(1,\sqrt M/H).
\]
On the explicit polynomial-conductor stratum \(M\ge H^\beta,\ 0<\beta<2\), this gives the uniform exponent \(\delta=2-\beta<2\) for \(s\ge-\delta h_F-O(1)\). No such polynomial conductor estimate is assumed on the entire critical family. More significantly, if an actual minimizing interior lift has \(Q\le H^{1-\varepsilon}\) and \(|K_3|\le g\), (33.2) gives \(\delta=2-\varepsilon\) **without a separate conductor-growth assumption**, and allows unbounded polynomial shadows. Exterior minimizing lifts are already larger than 1. These are sufficient conditions on the actual minimizer, not conclusions about its denominator for every point.

A genuinely infinite near-shape family is obtained from
\[
 X+Y\sqrt3=(2+\sqrt3)^n,\qquad L=Y/4,\quad H=X+2Y.
\]
The order of \(2+\sqrt3\) modulo 64 is 32 (exact two-coordinate computation). For positive multiples of 32, \(16\mid L\), \(H\) is odd, \(\gcd(L,H)=1\), and \(K_3=X^2-3Y^2=1\). The shape tends to \(t_3\), so the full minimum satisfies the bound with \(\sqrt M/H\) for all sufficiently large members. The growing-shadow criterion holds on this family whenever the minimizing shadow meets its stated inequality. Neither a polynomial conductor lower bound on the entire Pell sequence nor an unconditional restriction \(Q\le H^{1-\varepsilon}\) on its minimizers has been proved. A power-small interior lift \(S_{\rm lift}\le H^{-1+\eta}\) under the detector hypothesis forces \(g\ll H^{2\eta}\) and \(Q\gg H^{1-2\eta}\); this narrows the still-critical range without settling it. This is stronger than AHE25's two-modulus near-shape detector and uses the full actual gcd instead of only its reduced product.

## 4. Other exact two-modulus tests and geometric scope

The other affine targets give exact integer pairs
\[
 \begin{aligned}
 K_4&=L^2-34LH+H^2,& J_4&=6u-L-H,\\
 K_7&=256L^2-256LH+H^2,& J_7&=42u-32L-5H .
 \end{aligned}
\]
At the three effective moduli, direct substitution gives
\(d_Ld_H\mid J_4^2-K_4,\ d_R\mid2J_4^2+K_4\), and
\(d_Ld_R\mid J_7^2-25K_7,\ d_H\mid J_7^2-4K_7\).
No general equality-branch exclusion or improved full-gcd lower bound for these two shapes is asserted.

The homogeneous quadratic \(3u^2-4Lu-Hu+2LH\) in (33.1) is a genuine relative polynomial detector using both the arithmetic section and its lift, with all three local factors and their gcd multiplicities accounted for. It does not merely repeat the AHE20 pole divisor self-intersection. It supplies a possible comparison input for E/D's secondary degree problem, but we have not identified a typed map into the actual supported marked \(D^2\), nor obtained a globally affordable norm for such a map. No new higher supported cup homotopies or general compact inverse-target arithmetic are supplied by this calculation. AHE7's low-dyadic fixed-field barrier is unaffected.

The finite checks use the actual AHE14 progression, exact isogeny polynomials, gcd identities, equality parametrizations, and the Pell unit congruence. The proof of (33.2) and the equality exclusion above is independent of the finite checks.
