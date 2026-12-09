# A211 — all finite dual groups, the exact remaining scalar test, and fixed-support obstruction

Use A210 on the same E_(96/215), weight four and coefficient prime two. Denote the global integral group by K=H^1(G_Q,S,L), B=H^2(G_Q,S,L), with all previous markings unchanged.

## 1. Complete finite lifting filtration

The coefficient sequence gives
\[
 0\longrightarrow K/2^nK\longrightarrow F_n
   \longrightarrow B[2^n]\longrightarrow0.
\]
It splits as an abstract sequence of finite abelian groups: lift each generator of an order-2^s cyclic summand of B[2^n] at coefficient precision s and include into F_n by multiplication by 2^(n-s), as in CB73. A210 and the five integral torsion reductions of CB72 therefore give, for every n>=1,
\[
 F_n\simeq C_{2^n}^2\oplus C_2^5
   \oplus C_{2^{\min(n,1)}}^{20}
   \oplus C_{2^{\min(n,2)}}^4
   \oplus C_{2^{\min(n,3)}}^2
   \oplus C_{2^{\min(n,5)}}\oplus C_{2^{\min(n,7)}}.
\]
For n>=7 its order is 2^(2n+51). In particular the previously undetermined orders at modulus 64 and 128 are 2^62 and 2^65, respectively.

More importantly, for every n>=m>=1 there is an exact image identity
\[
 \operatorname{im}(F_n\to F_m)/(K/2^mK)
       \simeq 2^{n-m} B[2^n]\subset B[2^m].
\]
This follows by naturality of the integral coefficient boundary, with surjectivity on B[2^n], and the fact that integral global classes already reduce from every n. Consequently
\[
 \boxed{\operatorname{im}(F_{m+7}\to F_m)
       =\operatorname{im}(K\to F_m)}
\]
at **every** precision m. This lag seven is minimal: for n=m+6 the order-128 summand gives a nonzero element of 2^6 B[2^n]. This is an exact finite stopping level for constructing the integral reduction at any specified precision, not a stopping level for certifying the equality of an unspecified 2-adic number to zero.

## 2. The remaining exact marked scalar is a rank-one test

Use the actual integral normalized marks eta,H',Z' from CB76/A180, and the canonical digits of A184. A210 says that the stable residuals modulo integral torsion are the plane c_1=c_2=0 spanned by the third and fourth norm residuals. Thus on K the mod-eight values are
\[
 (\eta,H',Z')=4(c_4,c_4,0)\pmod8
\]
where the notation denotes local cup evaluations at two. In particular the first two evaluation ideals are both exactly 4 Z_2, while the third is contained in 8 Z_2. This strengthens the earlier unconditional existence of at least one nonzero normalized marked evaluation.

Pass to the free rank-two quotient of K; torsion has zero integral cup values. Choose an integral basis y_1,y_0 with eta(y_1)=4 and eta(y_0)=0. Its existence follows from the surjection eta/4 to Z_2. The residual of y_0 is the third norm direction modulo torsion, and that of y_1 can be taken to be the fourth by adding y_0 if necessary. Write
\[
 (H'(y_1),H'(y_0),Z'(y_1),Z'(y_0))=(4a,8b,8c,8d),
 \qquad a\in\mathbf Z_2^\times,\ b,c,d\in\mathbf Z_2.
\]
The exact attainable ideal for the original Z subject to both original zero constraints is therefore
\[
 \boxed{
 Z(\{y\in K:\eta(y)=H(y)=0\})=
 \begin{cases}
 0,&b\ne0,\\
 16d\,\mathbf Z_2,&b=0.
 \end{cases}}
\]
The factor 16 includes the v_2(Q_4)=1 normalization of A180; an odd unit does not alter the ideal. This description also covers d=0. In particular the value on the unique possible kernel direction is not determined by the rank calculation. It is incorrect to infer the exact two-zero statement from nonvanishing of eta and H' individually.

There is a useful shorter sufficient test for the zero ideal. For any c in I6 the digit
\[
 \theta(c)=(H'-\eta)(y)/8\bmod2,\qquad
             y\in F_6,\quad y\bmod2=c
\]
is well-defined. Indeed A184 proves H'-eta=0 mod8 for every element of F5. Two F6 lifts of the same residual differ by an included element of F5 (coefficient exactness), whose image is multiplied by two. Thus their difference in this pairing is zero modulo16. Evaluation uses the actual local primal classes, not an arbitrary assignment of scalar residues. On the stable third residual theta(c_3)=b mod2. A nonzero value on that residual alone would prove the exact two-zero ideal is zero. Its value has not been computed here. If it vanishes, the all-level image formula above gives exact higher finite tests; there is no assertion of a bounded stopping precision for the exact zero case. This replaces the previous rank-three conditional scalar formula of CB88 by the actual rank-two alternative, on the pinned A210 proof.

## 3. No new integral dual free direction from any finite auxiliary good support

Let P be any finite set of good reduction primes outside S. For v in P, L[1/2] is unramified, with arithmetic Frobenius eigenvalues of complex absolute value p^(-2), by the elliptic Weil polynomial. Hence the rational unramified coinvariants vanish; so does the possible rational tame-inertia term, since its Frobenius invariants would require an eigenvalue p. Wild inertia has no rational contribution at p!=2. Equivalently local inflation-restriction for tame inertia and the residue Galois group gives
\[
 H^1(\mathbf Q_p,L[1/2])=0.
\]
Every integral global cocycle on G_Q,S+P restricts at a prime in P to a rational coboundary. Inertia acts trivially on L, so the coboundary is zero there. The integral cocycle is zero on inertia as well because L is torsion-free. It thus vanishes on the closed normal subgroup generated by these inertia groups (by the cocycle identity and trivial action there), and descends uniquely to G_Q,S. Inflation is injective on cohomology. Consequently
\[
 H^1(G_{\mathbf Q,S},L)\xrightarrow{\sim}
 H^1(G_{\mathbf Q,S\cup P},L)
\]
**integrally**, not just rationally. The same proof applies to T, whose good-prime eigenvalues have complex absolute value p^3 and again none is 1 or p.

In particular every full three-mark determinant formed from any number of genuine integral global dual classes is identically zero at this fiber, even after arbitrary finite good auxiliary support is allowed. The old 2^11 divisibility bound is not sharp for a global integral rank-three determinant; rank three cannot occur. This does not exclude a nonzero optimized scalar on the two-zero direction if b=0 and d!=0. A new genuinely relative or shifted coefficient with different rational cohomology would be necessary for a rank-three global-dual comparison.

This also gives an integral formulation of A208/CB89: finite precision compensation of a nonzero integral marked value necessarily uses changing support, and no fixed finite good-prime enlargement makes the corresponding new integral class available. Any integral pair at a good prime has zero local Tate value by the rational vanishing. We retain CB89's sharper lower conductor bound (n-m_0-7)log(2)/6, which is not an independent arithmetic degree lower bound. No uniform assertion for other fibers follows.

All statements here are algebraic consequences of A210 and the cited local/coefficient identities. No new higher global cocycle or theta evaluation is claimed.
