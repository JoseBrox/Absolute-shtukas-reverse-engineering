# AHE6–7 — Exact stable Frey splitting cosets and the Galois-dispersion obstruction

CP-H02, H-001, F0.7a-H/F0.5c-H, Milestone 2 highest. Proved here on AHE1–2 and classical local reduction theory; independent review pending. No lower size/height inequality assumed.

## AHE6. Explicit fixed field and exact lattice, including low dyadic valuation

Let a+b=c be the signed primitive Frey parameters with b even, a,c odd, a=-1 mod 4, k=v_2(b)>=1. Put E:y^2=x(x-a)(x+b), w=dx/(2y), v=xw, b_raw the quotient dual to w. Write A_raw=||w||^2 and alpha_raw the actual Hodge projection of v as in AHE2. These are rational *generic* bases, not asserted to be minimal at 2.

At a local stable minimal equation write x=u^2 X+r, y=u^3 Y+u^2 s X+t. Then w_min=u w, v=u v_min+(r/u)w_min, b_min=u^(-1)b_raw. Thus a generic K-linear splitting with coefficient m, b_raw -> v+m w, is integral on the actual truncated ordinary extension exactly when
\[
 m\in-r+u^2\mathcal O_P\quad\text{(good)},\qquad
 m\in-r-u^2 x_{P,\mathrm{node}}+u^2\mathfrak P\quad\text{(multiplicative)}. \tag{1}
\]
Here x_node denotes any lift of the singular abscissa in the local minimal chart. This follows from AHE1 over the DVR; no global trivialization of the Hodge line needed. The ideal u^2 is independent of minimal-coordinate choices. At odd p the raw model is minimal; hence m in O_P, with m=0 mod P for p|ab and m=-a mod P for p|c. At k>=4, AHE5's explicit Q-minimal model uses u=2,r=0. It is good for k=4; for k>4 its node at 2 is (0,0) on Y^2+XY=X^3+((b-a-1)/4)X^2-abX/16. Thus the dyadic conditions are m in 4O_P for k=4 and m in 4P for k>4.

For k<=3, j has positive dyadic valuation 8-2k, so potential good reduction. In a field containing E[3] the curve has good reduction: finite inertia on T_3 under potential good reduction, and the kernel of reduction GL_2(Z_3)->GL_2(F_3) is torsion-free. This uses the Neron–Ogg–Shafarevich criterion; the 3-adic logarithm proves the torsion-free assertion. Use v_2 normalized by v_2(2)=1, even in extensions. On a good model
\[
 v_2(u)=(4+2k)/12,\quad \lambda:=v_2(u^2)=(k+2)/3.
\]
The four distinct nonzero 3-torsion abscissae are roots of
\[
 P_{a,b}(X)=3X^4+4(b-a)X^3-6abX^2-a^2b^2.
\]
Their Newton polygon is the single segment from (0,2k) to (4,0): the other coefficient valuations k+1,2 are strictly above it. Hence all roots have valuation k/2. On the good model the prime-to-2 torsion reduces injectively; none of these points reduces to O, and their four abscissae remain distinct (two points with a common abscissa differ only by sign, including in char 2). The raw differences of distinct roots therefore have valuation exactly lambda. Likewise, the derivative of the good Weierstrass equation with respect to Y is a unit at every nonzero 3-torsion point: otherwise that point equals its negative on reduction. The transformation identity 2y=u^3(2Y+a'_1 X+a'_3) gives v_2(y)=k/2. In particular P' at any root has valuation 3lambda=k+2. The translation r in (1) is congruent to any raw 3-torsion abscissa modulo u^2O_P, since raw x(P)=u^2 X(P)+r and X(P) is integral. This computes the actual coset without guessing a minimal equation in the wild field.

### An explicit finite auxiliary field

Define the fixed Galois number field K as the compositum of Q(sqrt(3),sqrt(7)) and the full 3-division fields of the 56 rational curves
\[
 E_{1,l}:y^2=x(x-1)(x+l),\qquad 1\le l<128,\quad 1\le v_2(l)\le3.
\]
There are 32,16,8 values for the three k. This specifies K by finite algebraic generators, not a computed defining polynomial or a minimal possible field. Its degree d divides 4*48^56. For any signed a,b, set l'=b/a in Z_2, choose the unique l in this list congruent to l' mod 128. Since a is 3 or 7 mod 8, sqrt(a) belongs to every dyadic completion of K (a/3 or a/7 is a square in Q_2). The curves E_{a,b} and E_{1,l'} are then isomorphic by x=aX,y=a^(3/2)Y.

To verify the reference field works uniformly, take any root x0 of P_{1,l} in a dyadic completion. For P_{1,l'}, the change in its value at x0 has valuation at least 7+k+1, by the coefficient formula, v_2(x0)=k/2, and v_2(l+l')>=k+1. Its derivative has unchanged valuation k+2 because the derivative change has valuation >=7. Since 7+k+1>2(k+2) for k<=3, the strong Hensel lemma gives a root x' in the same local field with v_2(x'-x0)>=6. These roots are distinct, since 6>lambda. For the corresponding raw y-coordinate y0, the change in x(x-1)(x+l') at x' relative to x0,l is of valuation >=6. The derivative 2y0 has twice its valuation k+2<=5; again strong Hensel gives y' in the same field. Thus all E_{1,l'}[3], and hence E_{a,b}[3], are rational over the dyadic completion of K. This proves semistable reduction at every place for every primitive triple; outside 2 use AHE5.

The field is unramified outside rational primes <=128: reference curves have good reduction outside 2*l*(1+l), and 3-torsion is unramified at good primes not dividing 3; the quadratic fields add only 2,3,7. In particular one may retain the coarse explicit discriminant budget
\[
 \frac{\log|D_K|}{d}\le \sum_{p\le128}\log p+\log d
 \le \sum_{p\le128}\log p+\log4+56\log48.
\]
Indeed the local different exponent for ramification index e is at most e-1+e v_p(e), by the derivative of an Eisenstein polynomial over the maximal unramified subfield (the leading derivative term gives this bound, with other nonzero terms of distinct valuation mod e). Divide by e, and sum over ramified p using e|d. This deliberately does not pretend the huge fixed K is unramified outside 2.

Choose any one global reference root x0 of P_{1,l} in K. At every dyadic place the congruence in (1) now has the explicit form
\[
 m\equiv -a x_0\pmod{\mathfrak P^{e_P\lambda}},\qquad k\le3,\tag{2}
\]
where e_P=v_P(2). This uses v_2(x'-x0)>=6>lambda; any reference root gives the same coset, even across Galois conjugates. Although x0 may have an odd denominator, it is dyadically integral. The exponent e_P lambda is an integer because a good local minimal model exists in K_P. In particular m is integral everywhere. The global splitting coefficients are a nonempty affine coset m0+J in O_K, determined by (2), the k>=4 conditions above, and all odd node congruences. Existence follows either from these CRT conditions or projectivity of the quotient Hodge line. Its difference ideal is
\[
 J=J_2\prod_{\substack{\mathfrak P\mid p,\ p\ \mathrm{odd}\\p\mid abc}}\mathfrak P,\quad
 J_2=\begin{cases}
 \prod_{\mathfrak P\mid2}\mathfrak P^{e_P(k+2)/3}&k\le3,\\
 4\mathcal O_K&k=4,\\
 4\prod_{\mathfrak P\mid2}\mathfrak P&k>4.
 \end{cases}
\]
All real metrics on the rational generic Hodge space are identical at all embeddings, so the exact BK size is
\[
 e^{s(U_{E/K})}=\frac{A_{\rm raw}}{\pi}
 \min_{m\in m_0+J}\left(d^{-1}\sum_{\sigma:K\to\mathbf C}
 |\alpha_{\rm raw}+\sigma(m)|^2\right)^{1/2}. \tag{3}
\]
The norm of the raw Hom generator is A_raw/pi; the local scaling used in (1) affects the lattice, not this physical norm. In particular no hidden archimedean dyadic factor.

### No rational coefficient at low k (exact obstruction)

For k=1 or 3, a root of P has half-integer valuation k/2<lambda; no element of Q_2 can cancel that leading term to valuation lambda. For k=2, any rational local m with v_2(x0+m)>=4/3 would have m=2z, z an odd 2-adic unit (use an actual root of P_{a,b} here). Write b=4B with B odd. Then
\[
 P_{a,b}(-2z)=16(3z^4-2(b-a)z^3-6aBz^2-a^2B^2).
\]
The parenthesis is 2 mod 4 for all odd a,B,z. Thus v_2(P(-m))=5, but all four root differences are of valuation lambda=4/3, so if one root is within that distance all are, forcing valuation >=16/3, contradiction. Consequently for all k<=3 the actual stable integral splitting torsor contains **no rational coefficient** (indeed no Q_2 coefficient at any dyadic place), regardless of the choice of sufficiently large stable field. This is stronger than nontriviality of a real extension. The proof does not apply when k>=4.

## AHE7. Galois dispersion and the exact reduction of the low-dyadic size problem

Let K/Q be the above fixed Galois field, or any fixed Galois field over which the stated rational curve is stable with the given splitting coset. The coset and its difference ideal J are Galois-invariant since the extension is canonical and w,v defined over Q. For any nonrational m in the coset take gamma with m-gamma m nonzero. Its difference lies in J; hence the absolute norm of the difference is at least N(J). For any real scalar alpha, the RMS embedding norm of m+alpha is at least half the RMS norm of m-gamma m by the triangle inequality and permutation of embeddings. AM–GM gives the exact lower bound
\[
 \left(d^{-1}\sum_\sigma|m^\sigma+\alpha|^2\right)^{1/2}
 \ge \tfrac12 N(J)^{1/d}. \tag{4}
\]
Put R_odd=rad_odd(abc). Since K is fixed,
\[
 N(J)^{1/d}\asymp_K R_{\rm odd}.
\]
Indeed the normalized contribution at a bad odd p is p^(1/e_p) in the Galois field, hence between p/C_K and p in the product, with C_K=product over odd ramified p of p^(1-1/e_p); the dyadic factors in J are explicitly bounded. The coset contains a translate of 8 R_odd O_K, and reducing in a fixed integral basis's fundamental parallelotope yields an upper RMS bound C'_K R_odd for every alpha. This retains all embedding/different costs and does not assume a conductor-height estimate.

By AHE6, every admissible m for k<=3 is nonrational. Hence (3) and (4) yield, on **all** primitive triples in these three dyadic cases,
\[
 s(U_{E/K})=\log A_{\rm raw}+\log R_{\rm odd}+O_K(1)
 =-2 h_F(E)+\log R_{\rm odd}+O_K(1). \tag{5}
\]
The exact stable metric correction is h_F=-1/2 log A_raw - v_2(u) log 2, with v_2(u)=(4+2k)/12; all other places are minimal. Formula (5) controls the full size on this subfamily, but is not the independent positive estimate sought. By AHE5, h_F=1/2 log H+O(log(2+log H)) (upper bound follows also from the real-root period area >=constant/H). Thus existence of a uniform bound s>=-delta h_F-C with fixed delta<2 on this low-k subfamily is **equivalent** to a weak-abc-type polynomial bound H<=C' R_odd^B on that same subfamily. In one direction use (5); in the other use the upper bound on h_F. No claim of equivalence to all of abc by changing k. The full size estimate on low k cannot come solely from a better normalized-distance estimate: that distance is already of order one. No independent bound of the required height strength established.

For k>=4, rational m in the coset are exactly the Q-minimal integral splittings (m divisible by 4, or by 8 when k>4, and the odd node residues). Their minimum gives e^s(U_Q). Every nonrational m has full norm at least c_K A_raw R_odd by (4), whereas the Q progression has a candidate with norm <=C A_raw R_odd. Therefore
\[
 c'_K e^{s(U_{E/\mathbf Q})}\le e^{s(U_{E/K})}\le e^{s(U_{E/\mathbf Q})}.
\]
This includes exact zero. The same proof, using the radical ideal J over the bad p rather than N O_K, works for *any* semistable rational E/Q under fixed Galois base change. Hence no fixed-field base change can remove the rational near-splitting problem by changing its real norm. For k>=4 a genuinely new quantitative estimate on the actual rational progression is still necessary; for k<=3 a genuinely new arithmetic degree estimate is necessary. Neither obstruction refutes the desired general estimate.

References: AHE1–2 and AHE5; Silverman, Arithmetic of Elliptic Curves, III (change of coordinates and division polynomials) and VII (good/potential good reduction, prime-to-p torsion injection, Neron–Ogg–Shafarevich). The exact local arithmetic and the uniform reference-field/Hensel argument are supplied above. For background on the unresolved conductor-height scale, see H. Pasten, [Improved bounds for Szpiro's conjecture](https://arxiv.org/abs/2609.17390), abstract (linear-conductor rather than logarithmic-conductor bounds). It is not an input. Computation: see CP-H02/check_dyadic_and_connection.py for exact residue and symbolic checks; no explicit giant global field was constructed or a minimal field degree computed.
