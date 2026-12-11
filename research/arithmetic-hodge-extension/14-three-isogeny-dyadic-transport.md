# AHE27 — Exact three-isogeny transport, including the dyadic parity obstruction

CP-H05; H-004. On the high-dyadic Q-Frey family, AHE1–2 (accepted on main), AHE5–6,14,22; the relative exact degree-two formula of AHE22 is extended here to **all three rational kernels**, even when their quotients do not have full rational two-torsion. Proved on the stated domain; independent review pending. This is a genuine comparison of actual minima, not only transport of a rational de Rham line.

## 1. All three quotient curves and actual minimal models

Use the signed primitive Frey parameters a+b=c, b even with k=v2(b)>=4, a=-1 mod4. Raw equation F(x)=x(x-a)(x+b), invariant w=dx/(2y), v=xw. The three kernels have abscissae r=0,-b,a. Set
\[
 A=3r+b-a,\quad B=F'(r)=3r^2+2(b-a)r-ab.
\]
Writing z=x-r gives the source y²=z(z²+Az+B). The explicit quotient is
\[
 X=z+A+B/z,\quad Y=y(1-B/z²),\qquad
 Y²=X(X²-2AX+A²-4B).
\]
The polynomial identity, degree two, and extension to the smooth projective curves with origin mapped to origin show this is the actual isogeny. It pulls raw w' back to w. Since d(y/z)=(z-B/z)w, in de Rham cohomology it pulls v' back to 2v+(A-2r)w. Thus Hodge naturality and degree give
\[
 \alpha'=2\alpha+A-2r,\quad A'_{\rm area}=A_{\rm area}/2,
 \quad m'=2m-A+2r.
\tag{27.1}
\]
The last formula is transport of a rational primitive lift, before checking its integrality; its physical norm is unchanged. Here alpha and the areas are in the raw frames, not the normalized minimal differentials.

For r=0,-b (the colliding dyadic roots), A=1 mod4 and 16|B. The target change
\[
 X=4X_m+A,\quad Y=8Y_m+4X_m
\]
gives the integral minimal coefficients
\[
[1,(A-1)/4,0,-B/4,-AB/16].
\]
The target raw discriminant is 256 B(A²-4B)² and c4 is 16(A²+12B). The minimal c4 is odd; v2 of its discriminant is k-4. Thus it is good at 2 for k=4 and multiplicative otherwise; in the latter case its node in this minimal model is (0,0).

For r=a (the noncolliding root), A=2a+b, B=a(a+b), A²-4B=b². Use
\[
 X=16X_m,\quad Y=64Y_m+32X_m.
\]
The integral minimal coefficients are [1,(-2A-4)/16,0,b²/256,0]. Its c4 is odd since A²+12B=16a²+16ab+b² has exact dyadic valuation four; v2 of the minimal discriminant is 4k-16. Again good at k=4 and multiplicative otherwise, with node (0,0) in the latter case. This gives the two different exact invariant-differential scales (2 and 4) at the target, while the source scale is 2. The formulas include the actual translation of the raw second-kind class.

At every odd bad prime, in the z chart either B vanishes and the double root is z=0, or A²-4B vanishes and the double root is z=-A/2. These alternatives are disjoint because the original curve is semistable, including at 3. In the first case the target double root is X=A; in the second it is X=0. The target c4 is a unit at either bad prime, so the displayed model is minimal also there. Good primes remain good by the discriminant formula. Therefore the target conductor is exactly the same N as that of the source. This proves semistability and minimality by actual arithmetic, not merely by isogeny invariance.

## 2. Exact transport of the splitting cosets and their physical minima

The source raw progression has step M=4N. Its dyadic condition is m=0 mod4 (k=4) or mod8 (k>4). The target in raw coordinates has step u_t²N, where u_t is its scale 2 or 4. For both odd-prime cases above the source node condition implies the target one under (27.1):
- when B=0 mod p, m+r=0 mod p, hence m'+A=2(m+r)=0;
- when A²-4B=0 mod p, m+r=A/2 mod p, hence m'=0.
The odd-prime conditions are equivalent under transport since 2 is a unit. At 2 for r=0,-b, m'+A=2(m+r) is divisible by 4 or 8, since r is divisible by 16. Thus all source lifts map to actual target lifts, and the image is an index-two subprogression of the full target coset (source step M, transported step 2M, target step M).

Let m be a minimizing raw lift for the source, d=|alpha+m|<=M/2, and use A_area=||w||². For either colliding kernel the exact target minimum is
\[
 S_{\rm coll}=\frac{A_{\rm area}}{2\pi}\min(2d,M-2d).
\tag{27.2}
\]
The two target sizes are always equal, although their curves and local models can differ. Equality with the source S=A_area*d/pi holds for d<=M/4. Otherwise S_coll+S=A_area*M/(2pi). At the boundary the formula allows ties.

For r=a, (27.1) gives m'=2m-b. The target dyadic condition is m'=0 mod16 (k=4) or mod32 (k>4). Thus it is satisfied precisely when the source lift m is 0 mod8 or mod16 respectively. This selects exactly one of the two parity classes of the actual source progression, whose step has the appropriate exact dyadic valuation. That selected source subprogression has step 2M, maps to step 4M, and is mapped bijectively to the target raw progression. In particular
\[
 S_{\rm noncoll}=
 \begin{cases}
 S & m=0\bmod(8\ {\rm or}\ 16)\ \text{as above},\\
 (A_{\rm area}/\pi)(M-d)&\text{otherwise}.
 \end{cases}
\tag{27.3}
\]
If there are two nearest source coefficients, the two expressions agree since d=M/2. This retains the exact primitive quotient and actual integral condition; it does not pretend the isogeny transports all integral splittings. Equations (27.2–3) are independent of any Diophantine conjecture.

## 3. Certified actual near-split tests and their limitation

The deterministic CP-H05 checker, using all 267 subunit minima of CP-H04's exact scan, constructs all 801 target minimal equations, verifies their discriminants and node conditions at each actual bad prime, forms their target raw CRT progressions, and certifies the unique nearest target lift with interval arithmetic. This independently checks (27.2–3) on these inputs. Results:
- 486 of the 534 colliding maps preserve the minimizing size; the other 48 switch to the complementary coset.
- 107 of the 267 noncolliding maps preserve the minimizing size; 160 have the exact dyadic parity jump, 154 of those to a size strictly >1.
- The previous record (80000,453871,533871) has source size [0.000697068634,0.000697068635]; both colliding targets have that size and the noncolliding target has size [4.956355635254,4.956355635255]. The latter minimal equation is [1,-123468,0,25000000,0]. See exact output for additional examples.

This gives arithmetic rigidity **beyond** a preserved scalar norm: the noncolliding target is a different parity coset, and its actual size can be of conductor scale even at a genuine near-split. It excludes using an unscaled primitive integral transport across all three isogenies, or proving a contradiction just by claiming small size propagates to all targets. It is not a bound for the source's minimum. No sufficiently long globally integral isogeny chain with an independent lower bound at its endpoint, no cheap simultaneous algebraic correspondences forcing a contradiction, and no asymptotic counterexample is established. Variable-field isogenies would also require their actual finite/different and real comparison costs. Do not equate any of these elliptic isogenies with the original second Frobenius endpoint 1-(1-x)^p.

Sources: classical degree-two quotient formulas are derived above from the rational function and the exact differential; AHE1–2 supplies the actual integral semistable Hodge lattice of all quotient curves. AHE22, AKS37 are the preceding actual isogeny inputs. Exact tests in computations/CP-H05, no reliance on a database of approximate period values.
