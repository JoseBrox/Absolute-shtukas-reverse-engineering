# 45 — Divided residues at the outer boundary of mirror stencils

**Status:** the remaining outer boundary obstruction of Chapter 42 is proved for every order $1\le r\le p^2-p$ at a bad prime $p\ge5$ dividing $c$. This includes the first orders divisible by $p$. No claim for larger orders, a positive capacity gain, or GP. Track F0.5c-B. Independent review pending. This uses the Legendre/Hasse and capacity inputs established in the parallel B-series, not a conjectural height inequality.

## OR1. The divided shift operator

Use the notation of MS1 and B31. Fix $p\ge5$ and $p^k\Vert c$. In the outer coordinate $s=2ct$, put
$$
f=\frac{ab\,s^3}{(2c+as)(2c+bs)(1-s/2)},\qquad f_j=f(1-js/2).
$$
The incoming annulus $|p|^k<|s|<1$ has $|f|=|s|$, and $f_j$ is small for every $j\in\mathbb Z_p$. At its outer Gauss point the reductions are the rational maps
$$h_j(s)=\frac{s(1-js/2)}{1-s/2}.$$
In particular $h_1=s$ and $h_0=s/(1-s/2)$.

Let $E$ denote the shift of the label $j$ by one, and $D$ differentiation in that label. Set
$$W(j,s)=s\,\partial_s\log Q(f_j)
=\frac{s f_j'}{f_j(1-f_j)G(f_j)}.$$
This definition uses a logarithmic derivative, not a choice of logarithm. The mirror series $Q$ and $G$ are those of Chapter 42. On the incoming annulus, the Taylor coefficients in $j-a$ at every integral label $a$ are bounded by one: $1-js/2$ and $1-f_j$ are units for $|j-a|\le1$, the normalized period series is integral, and $s f'/f$ is bounded by one by the displayed rational factorization. The same holds for the $s f_j'/f_j$ term. Thus all the indicated expansions, including expansions after any integer shift, lie in the bounded-coefficient Taylor class. In that class $(E^p-1)/p$ is again bounded-coefficient, since Taylor expansion of a step $p$ gives $D+\sum_{\nu\ge2}p^{\nu-1}D^{[\nu]}$. This assertion also holds coefficientwise in the $j$ expansions; binomial coefficients in Hasse derivatives are integral.

For odd $p$ the exact operator identity
$$\frac{(E-1)^p}{p}=\frac{E^p-1}{p}+
\sum_{j=1}^{p-1}\frac{(-1)^{p-j}}p\binom pj E^j$$
therefore preserves bounded Taylor coefficients. Its reduction on their jets is $D+B(E)$, where
$$B(E)=\sum_{j=1}^{p-1}\frac{E^j}{j}\quad\text{over }\mathbb F_p.$$
Here $E^p=1$ on reduced jets evaluated at residue labels, and $D$ commutes with shifts. More precisely these are congruences of bounded functions on the incoming annulus, with the integral power-series reductions expressed through Hasse relations below; they do not assert that the functions have individual Gauss-point continuations.

Write $r=ph+d$, $0\le d<p$. Then
$$p^{-h}s\,U_r'/U_r=p^{-h}(E-1)^rW(0,s)$$
has norm at most one on the incoming annulus, and its residue expression, after using Lucas's congruence, is obtained from
$$(D+B(E))^h(E-1)^d W(0,s).$$
The statement follows by iterating the exact bounded-coefficient operator, since a difference of two integral Taylor classes that is divisible coefficientwise by $p$ remains so after applying it. No formal differentiation in characteristic zero divided by a nonintegral factorial is needed for this operator congruence.

## OR2. Distinct Hasse characters

Work over $K=\overline{\mathbb F}_p(s)$. Put $m=(p-1)/2$ and $H=H_p$ as in B10, and choose roots $X_j$ satisfying $X_j^m=H(h_j(s))$. These lie in a common finite Kummer splitting field over $K$ because $p\nmid m$. Each residue of a derivative of $W$ at label $j$ is a rational multiple of $X_j$. This follows from the Hasse/Lucas relation and differentiation of $X_j^m=H(h_j)$ in the residue function field, where $m$ is invertible. For derivatives in the label, first differentiate the formal expression with respect to the label at a fixed integer; the same algebraic Taylor lifting as in MS3 applies. The normalized rational factors and these derivatives all have bounded coefficient expansions on the incoming annulus.

We need only that the character of $X_1$ is nontrivial and differs from every other $X_j$, for $j=0,2,\ldots,p-1$. Indeed equality of characters would make $X_j/X_1$ rational, so $H(h_j)/H(s)$ would be an $m$-th power in $K$.

For $j=0$, the distinct-zero-set argument of B31 applies. For $p\ge7$, $m\ge3$. When $j\ne0,1$ the degree-two map $h_j$ has simple poles at $2$ and infinity; every preimage of a Hasse root has multiplicity at most two, and the total multiplicity is $2m$. In contrast $H(s)$ has $m$ simple zeros. The poles of the two functions have multiplicities divisible by $m$. If their classes modulo $m$-th powers were equal, their zero divisors would agree because each nonzero multiplicity is strictly less than $m$. This contradicts the differing total multiplicity. For $p=5$ the three degree-two numerators, after multiplication by $(1-s/2)^2$, are, modulo 5,
$$s^4-s^2-2s+1,\quad s^4+2s^2-2s+1,\quad -s^4-2s+1.$$
Each is squarefree (Euclidean algorithm with its derivative) and nonzero at 2; each therefore has four distinct odd-multiplicity zeros, rather than the two of $H(s)$. The same character distinction follows. This proves it at all $p\ge5$.

## OR3. A nonzero divided residue for $r\le p^2-p$

**Theorem.** For $1\le r\le p^2-p$, the residue expression of OR1 has a nonzero component of character $X_1$. In particular no possible choice of branches in its Kummer splitting field makes it rational.

**Proof.** Expand $(D+B(E))^h(E-1)^d$ in powers of $D$. If $d>0$, then $h\le p-2$ and the coefficient of $D^h W(1,s)$ is $(-1)^{d-1}d\ne0$ in the residue field. No other term in the group of label 1 has derivative order $h$. If $d=0$, then $1\le h\le p-1$. The order $h$ term is supported only at label zero, and the coefficient at label 1 in order $h-1$ is $h$ (the coefficient of $E^1$ in $B(E)$ is one). It is nonzero, and all other terms at label 1 have strictly smaller derivative order.

For every $0\le n\le p-2$, the residue of $D^n W(1,s)$ is nonzero and has successively decreasing fractional orders at a fixed Hasse root $\alpha\ne2$. Such a root exists since $m\ge2$ and the roots are simple; none is 0 or 1. For $n=0$, the expression is $X_1/(1-s)$ and has order $1/m$. For $n\ge1$ differentiate $\log Q(f_j)$ first in $j$ and then in $s$, giving the residue formula
$$
D^n W(1,s)=s\,\partial_s\left[(-s h_0(s)/2)^n
\partial_s^{\,n-1}\left(\frac{X_1}{s(1-s)}\right)\right].
$$
The rational factor $-s h_0(s)/2$ is a unit at $\alpha$. Thus the leading exponent is $1/m-n$ and its coefficient is nonzero: $1/m\equiv-2\bmod p$, and the product $(1/m)(1/m-1)\cdots(1/m-(n-1))$ does not vanish for $n\le p-2$. Here the equality is in the residue Kummer field, with a choice of local Puiseux parameter; the integer derivatives are justified by separability. The highest derivative term at label 1 therefore cannot cancel against lower derivative terms there. By OR2 its character is different from the other labels' characters; eigenspaces for the finite Kummer Galois group are linearly independent over $K$. Branch changes only multiply the respective character vectors by roots of unity, so the conclusion holds for all choices. ∎

## OR4. Consequence for actual continuation

If $U_r$ continued meromorphically to the outer Gauss point, so would its logarithmic derivative and hence $p^{-h}sU'_r/U_r$. Form the monic elimination polynomial with roots all the residue expressions of OR1, substituting every combination of roots of $X_j^m=H(h_j)$. Lift its rational coefficients to rational functions integral at the Gauss point by lifting the rational expressions in OR1–OR3; equivalently form the same monic resultant polynomial using integral lifts of the rational multipliers and Hasse polynomials. On the incoming annulus, Lucas's congruence, the divided shift congruence, and the algebraic differentiation identities give a polynomial relation to error at most $|p|$ times a fixed bounded rational denominator. Those denominators can be chosen to have Gauss norm one, since their reductions are nonzero rational functions of $s$; on the arc approaching the Gauss point their norms tend to one. The differentiation of the congruence may be performed in the integral Laurent/Taylor series before substitution; Hasse polynomial relations are differentiated only with the unit $m$ in the denominator. This is the elimination argument of B30, with finitely many labels and derivatives in place of its two arguments.

At the Gauss point, monicity and bounded coefficients force the continued divided derivative to have norm at most one, and reduction gives a root of the reduced elimination polynomial in $\overline{\mathbb F}_p(s)$. OR3 excludes every such root. Thus actual meromorphic continuation across that boundary is impossible. This does not assume continuation of any individual period.

Together with MS4 this proves that for the indicated range of orders every connected adapted domain supporting the germ is contained in the original three-boundary tube of B31, and its capacity is at most $p^{k/3}$ in the $t$ frame. The original tube still supports all the finite products, because $|ct|<1$ there and every argument remains small. The bound is attained by that tube. At orders beyond $p^2-p$, ordinary derivatives may vanish in the residue field or the leading shift operator may be nilpotent, so this proof does not settle them.

The accompanying script checks 8,970 exact divided-shift identities on polynomial test functions for $p=3,5,7,11,13$, including divisible orders, and the proof is independent of those finite tests. This is an obstruction, not a positive capacity estimate or a new proof of abc. The Kummer A6 dense-mixing results remain a separate route; no independent small-norm geometric comparison has yet been obtained.
