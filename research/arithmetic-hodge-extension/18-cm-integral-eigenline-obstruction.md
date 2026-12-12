# AHE32 — Integral CM eigensplittings and the ramified-prime obstruction

CP-H06, H-004. On the good-reduction integral Hodge lattice of AHE1–2 and the DVR argument of AHE30. We distinguish an algebraic Hodge complement from an *integral* primitive splitting. New claims independently review pending.

## 1. The actual CM eigenline and its denominator

Let \(E/K\) be semistable with complex multiplication by the order \(\mathcal O=\mathbf Z+f\mathcal O_F\) of discriminant \(D=f^2D_F\) in an imaginary quadratic field \(F\). A CM \(j\)-invariant is integral, so semistability implies good reduction everywhere (a multiplicative prime has negative \(j\)-valuation). We may first extend to a finite field over which all endomorphisms are defined. Good models and their actual Hodge sequences base change, and the stable height is unchanged. Normalized RMS of a lifted splitting is unchanged, so the minimum cannot increase on extension.

In a local integral de Rham basis \(w,v\), choose \(\theta\) generating \(\mathcal O/\mathbf Z\). Its pullback acts by a matrix
\[
 \begin{pmatrix}a&c\\0&b\end{pmatrix},\qquad c\in O_{K,\mathfrak P},\quad a-b=\pm\sqrt D.
\]
The eigenvalues are conjugate algebraic integers; the two lines are the holomorphic and antiholomorphic Hodge components at every complex embedding. The primitive quotient lift in the latter line is \(v+(c/(b-a))w\). In particular the orthogonal lift is algebraic and its denominator divides \(\sqrt D\) in the precise valuation sense. This does not imply it is integral at the discriminant primes.

**Ramified maximal-prime test.** Suppose a rational prime \(p\) ramifies in \(F\) and \(p\nmid f\). Shift the generator \(\theta\) by an integer so that it belongs to the ramified prime of \(\mathcal O_{F,p}\). Since \(\theta=f\omega-k\) with \(f\) a unit at \(p\), it cannot belong to \(p\mathcal O_{F,p}\). Thus its normalized valuation, and that of its conjugate, is exactly \(1/2\). The corresponding endomorphism has degree \(N_{F/\mathbf Q}(\theta)\) with \(p\)-valuation 1. On a good model it extends and specializes as an isogeny of the same degree. Its derivative vanishes in characteristic \(p\), so the special isogeny has inseparable degree exactly \(p\) and factors as relative Frobenius followed by a separable isogeny of degree prime to \(p\).

Relative Frobenius pullback on \(H^1_{\rm dR}\) has rank exactly one for a smooth elliptic curve in characteristic \(p\): its map of de Rham complexes factors through the structure sheaf of the Frobenius twist in degree zero. The initial quotient on \(H^1\) is the surjective Hodge quotient to \(H^1(\mathcal O)\). The resulting map \(H^1(\mathcal O_{E^{(p)}})\to H^1_{\rm dR}(E)\) is injective by the low-degree conjugate sequence (the degree-zero Cartier isomorphism identifies the kernel of \(d\) with that structure sheaf). The prime-to-\(p\) isogeny gives an isomorphism on de Rham cohomology by the dual isogeny. Hence the specialized endomorphism matrix above has rank one, with both diagonal entries zero. The off-diagonal \(c\) is a unit. The normalized denominator of the orthogonal primitive lift at every place above this \(p\) is therefore **exactly** \(-v_p(D_F)/2\). In particular it cannot be integral, even after further stable base change. This argument covers every CM order having a ramified prime of the CM field outside its conductor \(f\). It uses the actual Frobenius map, not an assertion that both Hodge eigenlines in characteristic zero specialize as distinct lines.

## 2. The two remaining rational CM orders

The 13 rational singular moduli correspond to discriminants
\(-3,-4,-7,-8,-11,-12,-16,-19,-27,-28,-43,-67,-163\)
(see the rational CM list in Bilu–Luca–Pizarro-Madariaga, Table 1). The test above covers all except \(-16,-27\); \(-12,-28\) have a ramified prime 3 or 7 outside conductor 2. We now treat the exceptional two by actual good-model coordinate costs.

For a raw Weierstrass coordinate \(x=u^2X+r_0\) at a good stable model, the raw invariant differential \(w\) satisfies \(w_{\min}=uw\). If the raw orthogonal lift is \(v+m_0 w\), the coefficient of the primitive minimal lift is \((r_0+m_0)/u^2\). At a prime of good stable reduction, the discriminant transformation gives \(v_p(u^2)=v_p(\Delta_{\rm raw})/6\). Any nonzero torsion point of order prime to \(p\) specializes to a point other than the identity (prime-to-\(p\) torsion in a good abelian scheme is finite étale); its minimal abscissa is integral. Thus its raw abscissa differs from \(r_0\) by an element of valuation at least \(v_p(u^2)\). We may make further finite extensions to define all the required points.

### Discriminant -16, at 2

Start from \(y^2=x^3-x\), with zero Hodge coefficient of \(xw\) by the order-four automorphism. The 2-isogeny with kernel \(x=1\) has
\[
 X=(x-1)+3+2/(x-1),\quad Y=y(1-2/(x-1)^2),
 \qquad Y^2=X^3-6X^2+X .
\]
The differential pulls back to \(w\), and the second-kind class to \(2v+w\), as in AHE27. Thus the raw orthogonal coefficient is \(m_0=-1\). The target has \(j=287496\), \(\Delta=512\), so \(v_2(u^2)=3/2\). The shifted abscissae \(z=X_3-1\) of the nonzero 3-torsion are roots of
\[
 3z^4-12z^3-48z^2-48z-16.
\]
Its Newton polygon is a single segment of slope \(-1\), from \((0,4)\) to \((4,0)\), so \(v_2(X_3-1)=1\). Hence \(v_2(r_0-1)=1\), and the primitive good-model coefficient has normalized valuation \(-1/2\). It is not integral.

### Discriminant -27, at 3

Start from \(y^2=x^3-2\), with zero Hodge coefficient by its order-three automorphism. The nonzero 3-torsion subgroup with abscissa \(2\) gives the isogeny
\[
 X=x+24/(x-2)+24/(x-2)^2,\quad Y=y\,dX/dx,\qquad
 Y^2=X^3-120X-506 .
\]
The exact polynomial identity is checked in the companion computation. By the chord law, \(X=x+\sum_{T=\pm T_0} (x(P+T)-2)\), where \(x(T_0)=2\). The differential pulls back to \(w\). Translations act as identity in de Rham cohomology, so \(Xw\) pulls back to \(3v-4w\); the raw orthogonal coefficient is \(m_0=4\). The target has \(j=-12288000\) and \(\Delta=-15552=-2^6 3^5\), so \(v_3(u^2)=5/6\). The shifted nonzero 2-torsion abscissae \(z=X_2+4\) satisfy
\[
 z^3-12z^2-72z-90=0 .
\]
The Newton polygon has the single slope \(-2/3\), hence \(v_3(r_0+4)=2/3\). The primitive good-model coefficient has valuation \(-1/6\), and again cannot be integral. These valuations remain the same normalized values under any further extension.

Every curve with the same \(j\)-invariant becomes isomorphic over a finite extension; the isomorphism of good models preserves the integral Hodge lattice and its metric. Thus the two calculations exclude exact integral splitting for these CM isomorphism classes over any stable field.

## 3. Full-size consequence and exact scope

Whenever the ramified-prime test (or either exceptional computation) applies, the difference of an integral primitive lift and the actual CM eigenlift is a nonzero section of \(\operatorname{Hom}(B,W)\), with \(B\) the Hodge quotient. Its local valuations are at least \(-v_{\mathfrak P}(\sqrt D)\), in integral frames, by the eigenline calculation. In the AHE2 normalization the degree of \(\operatorname{Hom}(B,W)\) is \(2h_F+\log\pi\), since \(B\) is dual to the Hodge line with quotient norm scaled by \(\pi\). The product formula and the bound on the denominator give an average archimedean log norm at least
\[
 -2h_F-\log\pi-\tfrac12\log |D|.
\]
RMS dominates the geometric mean. Taking the actual minimum yields
\[
 \boxed{\ s(U_E)\ \ge -2h_F(E)-\log\pi-\tfrac12\log|D|\ } \tag{32.1}
\]
in this scope. The estimate persists over an original smaller stable field, since extension cannot increase the minimum. The factor involving \(D\) is an order-discriminant cost, not a base-field discriminant. For rational \(j\) in the above finite list the stable height depends only on the isomorphism class over \(\overline{\mathbf Q}\), so there is a uniform positive lower bound for the full multiplicative size on all 13 rational-\(j\) classes and all stable fields. No constant is numerically optimized here.

This rules out exact integral orthogonal splitting for all rational singular moduli, and more generally for the ramified-prime scope above. It is not a uniform saving with growing CM discriminant, nor a proof for nonmaximal orders whose conductor is divisible by every ramified prime of the field (apart from the two explicit cases). No non-CM algebraicity or irrationality theorem for the splitting coefficient is inferred. In particular the compact Frey Milestone 2 problem remains open.

**Dependencies.** Standard good-model extension of endomorphisms and preservation of isogeny degree; prime-to-characteristic torsion finite étale; degree-zero Cartier and the low-degree conjugate sequence for smooth proper curves. These are used only in good reduction, as specified above. The two isogeny equations, Newton polygons and their actual minimal-coordinate costs are given explicitly; no unverified assertion about the specialization of a CM endomorphism on an arbitrary singular model is needed. See route references and the exact companion checks.
