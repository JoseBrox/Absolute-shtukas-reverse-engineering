# CP-A36 / A210 — the strict 714 obstruction at modulus 64 and the stable rank

**Status:** proof on the pinned A35/C27/CB77/CB86 finite-group and Tate-coordinate inputs, with an executed exact certificate. Independent specialist review requested, particularly of the local marked-root identification at 5. No general Galois splitting-field computation, Lean certificate or promotion. Base A35 11884bd120b623f57d40cb3122562d42f8492775; A-023 at CP-066 e820404a10d9e1662a34999868559e3fcbc56354; late A-024 at CP-067 82a53498999c366fa3b364e934fa7b5f02cd24bf. C27 d340a8eb83fe68ee64e425bede4d2173e919942d, E18 b48952639ba4f271c86fd97fdeea347f08dc64f2.

## The actual finite and stable residual spaces

Retain the fixed actual weight-four fiber E_(96/215), T=Sym^4 T_2 E(1), L=T^*(1), S={2,3,5,7,17,43,infinity}, F_n=H^1(G_Q,S,L/2^n), I_n=im(F_n->F_1). Let S_n(T) denote the strict primal group and D the discrete primal fine group, as in A173/CB86. All residual coordinates below are modulo the five integral torsion reductions, in the ordered A175 norm basis
\[
 (1,-1190),\quad(-34,1),\quad(1,-714),\quad(-510,1).
\]
Write c_i for the four binary coefficients in this basis, not for individual cohomology classes.

**Theorem A210.**
\[
 I_6=I_7=\{c\in I_5:c_1+c_2=0\},\qquad
 I_n=I_\infty=\{c\in I_5:c_1=c_2=0\}\quad(n\ge8).
\]
Thus the first residual loss is at modulus 64, the second is at 256, and the integral global dual free rank is exactly two. There is no strict order-32 class in S_6(T) and no strict order-64 class in S_7(T). The long fine direction does not continue in the discrete fine group either:
\[
 D\simeq C_{16}\oplus C_8\oplus C_2^2.
\]
The complete residual dimension sequence is 35,15,11,9,9,8,8,7,7,..., indexed by n=1,2,... . In particular, writing B=H^2(G_Q,S,L) and A=B_f=D^\vee, the full finite invariant factors of B are
\[
 B\simeq C_2^{20}\oplus C_4^4\oplus C_8^2\oplus C_{32}\oplus C_{128}.
\]
The group B has order 2^46, A has order 2^9, and the previously computed index |B/A|=2^37 is recovered. This is a fixed-fiber theorem, not a rank assertion on general Legendre fibers.

We prove the new step by computing the character of the integral coefficient boundary delta_2(c) on an actual order-sixteen element of S_5(T). In A197 the global class modulo sixteen was sufficient to construct such an element but not to compute this character. We now construct twelve global cochains at modulus 32, grouped in four triples, using a finite quotient with the necessary quartic Kummer correlations. In each possible actual frame group the first cochain produces an order-sixteen strict element and the other two give global binary reciprocity checks. No global class is constructed from arbitrary independently prescribed local data.

## 1. Quartic Kummer characters in the eight-division field

Write lambda=96/215, mu=1-lambda. Choose a marked elliptic basis A_8,B_8 over the actual eight-division field, doubling to the fourth-division points A_4,B_4 and then the original marked points (0,0),(1,0). Take a compatible system of roots of unity, so the determinant of the elliptic action is the cyclotomic character. The mod-four image is the CB77 image with entries a odd, b,c even, d=1 mod 4, and its full inverse image is the actual mod-32 and mod-64 image.

For a point Q on y^2=x(x-1)(x-lambda), set
\[
 f_0(Q)=(x(Q)^2-\lambda)/(2y(Q)),\qquad
 f_1(Q)=((x(Q)-1)^2-\mu)/(2y(Q)).
\]
Duplication gives f_0(Q)^2=x(2Q), f_1(Q)^2=x(2Q)-1. These identities follow by translating a root to zero and applying the ordinary doubling formula on y^2=X(X^2+aX+b), where X(2Q)=(X(Q)^2-b)^2/(4y(Q)^2). Thus f_0(A_8)^4=lambda and f_1(B_8)^4=mu.

The rational function f_0 is preserved by translation by A_2 and negated by translation by B_2; negation Q->-Q negates f_0. For the first assertion substitute x->lambda/x, y->-lambda y/x^2; for the second substitute x->(x-lambda)/(x-1), y->-mu y/(x-1)^2. The corresponding statements for f_1 interchange A_2,B_2. Since x(A_4+B_2)=-x(A_4), the ratio f_0(A_8+B_4)/f_0(A_8) is either i or -i. Also f_0(A_8-B_4)=-f_0(A_8+B_4); the translation A_2 and negation identities therefore handle all odd multiples of A_8. Choose a sign s_lambda in {+1,-1} so f_0(A_8)^{s_lambda} has the ratio i under addition of B_4 to its argument. Choose s_mu in the same way using f_1(B_8). In these signed radical parameters the following mod-four Kummer coordinates hold for the actual matrix g=(a,b;c,d):
\[
 e_\lambda(g)=c/2+2((a-1)/2)(1-(c/2\bmod2))\pmod4,
\quad
 e_\mu(g)=b/2+2((d-1)/2)(1-(b/2\bmod2))\pmod4.
\]
Indeed when c/2 is odd the value is i^(c/2), independent of a; when c/2 is even the additional sign is (-1)^((a-1)/2). The proof for the other column is identical. Inverting the chosen radical parameter does not change its quadratic character. No explicit equation for the complete division field is needed.

## 2. A finite quotient sufficient for global constructions

Let G_e be the actual mod-32 elliptic image. Use six order-32 Kummer coordinates for the S-units 2,lambda^{s_lambda},mu^{s_mu},3,5,7, choosing the indicated quartic roots for the second and third coordinates. The first coordinate modulo two is (det(g)^2-1)/8 mod 2 by sqrt(2)=zeta_8+zeta_8^{-1}. The third section d is already 1 mod4. Set e(g) equal to the six-vector of least residues of these three characters, followed by three zeros, and s=(2,4,4,1,1,1).

The following group is sufficient:
\[
 {\cal G}=\{(g,k):g\in G_e,\ k\in(\mathbf Z/32)^6,\ k\equiv e(g)\pmod s\},
\qquad
 (g,k)(h,l)=(gh,k+\det(g)l).
\]
The congruences are coordinatewise. We only require a map of the actual arithmetic Galois group into this group; we do **not** assert surjectivity of that map. It exists by the just-established quartic identities and the ordinary Kummer cocycle law. All parameters are S-units and the elliptic curve has good reduction away from S, so the map is unramified outside S. The consistency of e as a residue cocycle is also independently checked on the entire mod-eight image.

Let rho(g)=det(g)Sym^4(g) on the ordinary five monomials in T/32. The translations by s_j in coordinate j and the five section generators
\[
 h_i=\operatorname{diag}(-1,1),\ \operatorname{diag}(5,1),\
 \operatorname{diag}(1,5),\ \begin{pmatrix}1&2\\0&1\end{pmatrix},\
 \begin{pmatrix}1&0\\2&1\end{pmatrix}
\]
suffice. Denote the six translation values of a proposed cocycle by v_j and the five values on (h_i,e(h_i)) by w_i. The literal twelve witness arrays in the companion checker specify exactly these 55 coordinates for each cocycle. The verifier checks (32/s_j)v_j=0 and Sym^4(h_i)v_j=v_j. These are precisely the exponent and conjugation relations on the translation subgroup, which acts trivially on the coefficient. Start b(1)=0 and propagate on G_e using
\[
 b(gh_i)=b(g)+\rho(g)w_i-\sum_j
 \frac{e_j(g)+\det(g)e_j(h_i)-e_j(gh_i)}{s_j}v_j .
\]
The divisions here are exact in the indicated cyclic translation coordinates; changing a representative by 32 has zero effect. The program checks all directed edges, including every non-tree edge. It constructs
\[
 \beta(g,k)=b(g)+\sum_j (k_j-e_j(g))v_j/s_j .
\]
The checked relation gives the cocycle identity under right multiplication by each of the five section generators. The translation relations give it under right multiplication by all translations. These generate the group, so the identity holds for all products. This proves that each of the twelve arrays gives a genuine global arithmetic cohomology class via pullback to G_Q,S. It does not use a presentation of a hypothetical full Kummer extension.

In each triple the first beta reduces to m_0 chi_mu + m_4 chi_lambda in T/2. This equals the nonzero 714 residual in D[2], by the AP124 invariant boundary and A185. The other two betas are multiples of 16 as cocycles and divided by 16 give honest global binary cochains. (The coefficient action is trivial modulo two.) They will be used solely to impose the ordinary global reciprocity conditions.

## 3. Cover the actual local frames, including the marked sign at 5

The Tate conventions are those of A197/CB77. Use the toric-first local basis and the five odd cusps t of valuation one, with leading t=x_cusp/16; the exact ratio is a principal unit. The marked-to-Tate basis changes modulo two are respectively the swap at 2,3, the matrix (0,1;1,-1) at 5,43, and the identity at 7,17. At the real place use the marked real eigensplit frame with conjugation diag(-1,1). These are the previously identified actual toric lines. Any finer change of basis lifting this mod-two matrix is of the form B_0 D h modulo 64, where D is either I or diag(1,3) and h belongs to the actual elliptic image (CB77). Indeed the image is of index two in the kernel of mod-two reduction. Conjugate the local Galois embedding by a global lift of h and use B_0 D. Such a conjugation changes local restrictions of a global cocycle only by the coefficient transport and a coboundary; the compact-support pairing is unchanged. The residual module action is trivial. Thus both representatives suffice; no assertion that arbitrary frames give identical higher cochains is required.

At odd p take F=diag(p,1), tau=(1,2;0,1) in this Tate basis, with the Tate twist det, and Kummer coordinates of a rational parameter x given by the discrete logarithm of the residue of x/t^v and the valuation v=v_p(x). The sign of t is fixed by the marked cusp expansion used in A197. At two the actual t=1002 mod 1024, log_5(t/2)=85 mod128 (A205); the checker independently verifies the theta congruence. Use the four actual A146 radical generators (chi,c2,c5)=(-1,0,0),(5,1,0),(1,2,0),(1,0,1), and the matrix (chi,2(c2+21c5);0,1) at precision 64. Rational Kummer values come from x=(-1)^s 2^v 5^j, i.e. s(chi-1)/2+v c2+j c5 modulo32. At infinity use the single involution. This describes the action and all the indicated Kummer classes on generators of the relevant local quotient. The quadratic splitting sign on the elliptic matrix is normalized by d=1 mod4 in the global frame, and disappears in the ordinary fourth symmetric power.

The relative orientation of the local primitive 32nd root of unity and the global one is an odd multiplier r mod32; different Kummer root choices contribute (chi-1)o_j. We allow all such multipliers and all offsets satisfying the residue constraints e(g), with the two global signs s_lambda,s_mu. Offsets can be reduced modulo s_j: modifying by a multiple of s_j is conjugation by a translation of the finite model group, hence changes a pulled-back beta by a coboundary (the translation has trivial coefficient action). This also changes the local primitive of its doubled cochain by the corresponding lifted vector. Thus it does not change the compact-support pairing. The same offset is used on all generators at a given place. At different places the program overapproximates independent frame choices rather than assuming an independently prescribed set comes from one global embedding.

**The decisive additional local identity at 5.** The above congruences already exclude equal global signs at 5. They do not alone suffice for the final nonzero pairing: one must retain the actual lambda square-root mark. In the chosen representatives B_0 D the first marked fourth-division point is the Tate point t^(1/2), since the first column of B_0 D is the local top. In the cusp x'=x/lambda the normalized Tate x-coordinate is
\[
 X(w)=\frac{x_T(w)-x_T(t)}{x_T(-1)-x_T(t)}.
\]
Here X(t^(1/2)) has leading term -4 t^(1/2): the numerator has leading t^(1/2), while the denominator has leading -1/4. This follows directly from the Tate Laurent series; all other terms have strictly higher valuation at the indicated place. Also X(-t) has leading 16t=1/lambda up to a principal unit, the same normalization as in A197. Consequently
\[
 x(A_4)=\lambda X(t^{1/2})
       =-\tfrac14\,t^{-1/2}(1+\text{positive valuation}).
\]
At p=5 the leading unit -1/4 is +1 in the residue field. The normalized root of lambda using the residue logarithm above also has square-root leading coefficient +1 relative to t^(-1/2), because lambda t has residue 1/16=1. The square-root identity f_0(A_8)^2=x(A_4) therefore chooses the **positive** residue sign of that square root. Inverting lambda for s_lambda=-1 preserves this sign. In Kummer coordinates this says o_lambda is even; multiplication of the root by a primitive 32nd root to an odd exponent would reverse the square root. This statement is independent of the odd orientation multiplier and of the reduced offset modulo four. Negating the elliptic lift does not change its x-coordinate. This is an actual marked-root constraint, not a root choice selected to obtain a nonzero result. The parity of o_mu remains free in the calculation. Thus there are four case groups (two opposite choices of global signs, each with two possible mu offset parities at 5).

## 4. Compute the connecting character with local primitives

For each case use the corresponding triple of global cocycles. For every allowed local variant the checker solves
\[
 (\rho(g)-1)x_v=2\beta(g)\pmod {32}
\]
on the indicated generators and substitutes the obtained vector in every equation. Therefore z=2 beta mod32 is a strict class, where beta is the first of the three. It has order sixteen, since its image in D has eightfold multiple the nonzero 714 residual. The strict inclusion and this order argument are those of A197/AP133. There is an **actual globally defined lift** of z as a cocycle modulo 64, namely the coefficient inclusion 2 beta mod64. The global lift exists even though we shall prove no strict lift can have the required order.

The local binary difference columns are
\[
 q_v=(2\beta-(\rho-1)\widetilde x_v)/32\bmod2
\]
using the same global lift and any lift of x_v. These are local cocycles in T/2, by the coefficient sequence and the local coboundary equation. The compact-support connecting pairing with delta_2(c), for c in I5, is exactly the sum of the local binary cup invariants of c_v with q_v, by the finite Poitou--Tate adjointness used in A205 (or AP131/AP137). Changing a primitive adds a local connecting class; it pairs to zero with c because c is separately integrally liftable by CB86, so this is a well-defined functional. Signs are immaterial in order two. In particular no guessed local binary column is substituted for a global lift. For the two auxiliary cocycles (multiples of 16), x_v=0 and the binary columns are reductions of the global cochains divided by 16; the sum of their cup invariants is zero on every global residual by reciprocity.

The program computes the local binary pairings against the four norm basis rows and the five integral torsion reductions. In the normalized odd coordinates the Hilbert form is F(a)I(b)+I(a)F(b)+((p-1)/2)I(a)I(b) modulo two. At two use the Hilbert symbols for -1,2,5 and the first, second, fourth generators (the third binary value is verified zero); at infinity use the signs. The pairing with the five actual integral torsion reductions must vanish because delta_2 is zero there. These necessary reciprocity identities are imposed simultaneously for all three cochains. All allowed configurations, including ones not realizable by a common global frame, are combined by XOR of their local bit masks. This deliberate overapproximation avoids a field-splitting or local-to-global frame-independence assumption.

The exact output at each of the four cases is
~~~
global vertices, generator edges, checked non-tree edges, witnesses: 32768 163840 131073 12
local counts: [128,128,128,128,128,128,8]
local outcome sizes: [8,8,1,8,1,8,4]
allowed residual mask: {3}
~~~
There is exactly one surviving mask after imposing the necessary zero bits from integral torsion and the two auxiliary cochains. The little-endian first four bits of 3 give the functional c_1+c_2. Since the actual local configuration is included and satisfies reciprocity, the pairing for the actual arithmetic class is precisely this functional. In particular it is nonzero. The initially attempted model using only quadratic constraints did not provide the required lift, and is not used as a negative Galois assertion. The additional actual marked square-root parity, rather than a favorable unproved choice of offset, is necessary for the final singleton test.

## 5. Exhaust the short-factor ambiguity and determine the stable groups

Let delta_2(c) in B[2] be the integral boundary of the residual c. AP137/A195 give delta_2(I5)=4 A[8]. By A197/CB86 the strict group S5(T) is C16 plus three C2 factors. The functional just computed on an element z of order sixteen gives its entire obstruction: delta_2(c) is killed by 2 and is divisible by 4 inside A, hence annihilates all order-two elements of D and every double of an element of D. Thus it annihilates the other short factors of S5(T), and all choices of an odd generator of the long factor have the same test. This is the requisite test of **all** corrections, not merely failure of a fixed explicit norm lift.

Finite Poitou--Tate, coefficient exactness and separate local liftability give c in I6 iff delta_2(c) annihilates S5(T) (AP137, CB86). Equivalently its reduction in H^2(G,L/32) vanishes, i.e. delta_2(c) belongs to 32 B. We obtain the hyperplane in the theorem. Since dim I7>=8 by CB86 and I7 is contained in I6, equality follows. At n=8 the A205/CB88 additional 119 obstruction gives c2=0. Thus I8 lies in c1=c2=0, a seven-dimensional subspace including integral torsion. By CB63/CB86 the rank is at least two; the five integral torsion reductions and the free residual inject into every I_n. This proves equality and stabilization, and rank two. The coefficient exact sequence (finitely generated compact H^2) identifies the stable residual with actual integral classes; alternatively take the inverse limit of finite compatible lifts. There is no assumption of the desired rank in the calculation.

From the CB86 recurrence, S6(T) has shape C2^2+C4+C16, S7(T) has shape C2^2+C8+C16, and the orders are constant thereafter. Strict groups inject into D under coefficient inclusion and exhaust D. Hence D is exactly the indicated finite group, not just its truncation. The rank formula for B in AP124/CB63 gives zero free rank. The invariant-factor multiplicities of its finite part are the successive drops of dim I_n (coefficient boundary identity); this gives the displayed structure and index. In particular the 714 direction is not indefinitely divisible and its maximal strict order is sixteen.

## Reproducibility

From branch root run:

    python computations/A36/check_strict_714_64.py

Exact integer and modular arithmetic; Python 3 and NumPy only. Verified 16,384 mod-eight pairs for the quartic congruences, all translation exponent/conjugation conditions, 163,840 directed section edges (131,073 non-tree), twelve witness cochains, and 3,104 local triples of frame tests with direct substitution of each modular solution. The proof of the actual field identifications and local root constraint is above; this computation does not construct an elliptic splitting field or independently certify those comparison inputs. The executed file's git blob is 5eeb4cf2fbf1d5df14a3062d5e1418d7ecc4a533; committed at 906331ca26d82af8b9fbe50fc319b41d61c9adcc. Independent review particularly requested of the quartic-character and p=5 frame arguments and compact-support boundary convention, before integration.
