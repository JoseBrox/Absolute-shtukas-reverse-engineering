# F0.5c-B7 / S021 — Joint monodromy, multiple logarithms, and a rationally normalized three-way cubic collar

**Track:** F0.5c-B / S021, issue #5, PR #7. Continues [B6](F0-5c-B6-nonlinear-cubic-transport.md), initial base f564a95ad3460328a04bc61ebcbfc3e8f02afc9f. **Status:** joint algebraic independence for arbitrary finite families of distinct prime-to-p monomial pullbacks; all-order obstruction to their nonlinear rational Dwork and mirror combinations; a general multi-logarithm A-analyticity test; actual three-way rationally normalized cubic Frobenius transport on a positive-width common adapted open tube; and an obstruction to every algebraic scalar regularization of those three full matrices. Explicit nonlinear transcendental A-analytic mirror candidates are constructed, but do not inherit that tube. A scalar with the required net adelic gain remains OPEN. This does not prove GP or abc.

The primary new ingredients are a product differential Galois argument (not the extraction of one Riccati solution from a two-factor equation) and an additive Picard–Vessiot argument for the whole field of A-analytic scalar germs. These leave room for genuinely different correspondences and transcendental regularizations, but eliminate several broad classes of previously suggested combinations. We use the normalized Frobenius of B32, including its nonzero residue constant and its precise change-of-lift formula.

## B42. Differential fields at a Gauss point

Fix an odd prime p. Write eta for the unit Gauss point of the z-line. For a finite extension K of Q_p let G_K be the field of meromorphic analytic germs on open neighborhoods of eta on the K-analytic projective line. At a nonclassical point of a smooth analytic curve a nonzero meromorphic germ has nonzero finite norm in the completed residue field; the germ embeds in that field. After shrinking its neighborhood, it and its reciprocal (if nonzero) are analytic. We use the same local setup as B36.

There is also a useful embedding into the bounded Laurent-series field
$$\mathcal E_K=\left\{\sum_{n\in\mathbb Z}a_n z^n:
a_n\in K,\quad\sup_n|a_n|<\infty,\quad |a_n|\longrightarrow0\text{ as }n\longrightarrow-\infty\right\}.$$
This is the usual Amice field, with its Gauss norm; for discretely valued K it is complete and its residue field is k((z)). For completeness, every nonzero series can be scaled to have unit norm; its reduction is a nonzero Laurent series, hence invertible, and lifting the inverse by a geometric series proves the field assertion. Multiplication is defined by the convergent Laurent coefficient sums. Differentiation is termwise, with constants precisely K.

A sufficiently small neighborhood of eta contains a full annulus rho<|z|<1 in the residue direction of zero. Restrict a germ to that annulus and take its Laurent expansion. Boundedness at the outer Gauss point gives bounded coefficients, and convergence on the annulus gives the decay of the negative tail. The resulting map G_K→mathcal E_K is injective by the analytic identity theorem and commutes with differentiation. It is important that a power series converging only on |z|<1 with bounded coefficients is allowed in mathcal E_K; it is NOT automatically an analytic germ at eta.

We may pass to the union over finite coefficient extensions K inside a fixed algebraic closure of Q_p, taking the Gauss point after extension. Write G and mathcal E for the two resulting fields. Both have algebraically closed constant field C=overline{Q}_p (termwise differentiation), and G embeds in mathcal E. Any finite set of analytic germs or equations descends to one finite K. This lets us use ordinary Picard–Vessiot theory over a characteristic-zero differential field with algebraically closed constants. The analytic continuation conclusions are in particular valid over the actual local field Q_p, as required by the rational adelic test.

### A link with the overconvergent category

A finite set of analytic germs at eta can be represented on a common strict neighborhood of the tube of some nonempty smooth affine open of the residue projective line. Indeed, after a finite unramified extension splitting the finitely many omitted residue directions, shrink to a rational annulus neighborhood of the type-II point: exclude only finitely many closed discs of radii less than one, and choose a positive outer collar. Inverting finitely many additional nonzero germs is permitted by further shrinking. This is the standard strict-neighborhood realization of overconvergent functions on a curve.

Consequently any horizontal map, invariant subspace, or tensor subobject of the differential modules under consideration that is defined over G is represented on some such strict neighborhood. For a subspace, choose a matrix basis, invert a nonzero minor, and shrink to make the inclusion a locally split vector-bundle inclusion. Horizontality then restricts the overconvergent connection (its stratification) and gives an overconvergent subobject on that smaller open. This description uses only the finite equations defining the subobject; it does not assert that a convergent ordinary-affinoid section over mathcal E is overconvergent. Crew's paper, §1.1 and §2.1, gives the overconvergent connection and Tannakian conventions and (2.1.10) gives finite coefficient base change.

In particular for a rank-two geometric family whose overconvergent differential Galois group is SL_2 on EVERY nonempty dense open, its Picard–Vessiot group over G is SL_2. One way to see the last step is Chevalley's stabilizer-of-a-line description of a proper algebraic subgroup of SL_2 in an algebraic representation. Such a line would be a submodule in a tensor construction over G, hence on a smaller overconvergent open by the preceding argument, contrary to the stated monodromy group there. The determinant-one connection gives the opposite inclusion. All representations and equations needed to detect a subgroup descend to some finite extension of constants.

## B43. A joint differential Galois theorem for arbitrary finite numbers of monomial pullbacks

Use the determinant-one Legendre connection of B22,
$$q(s)=s(1-s),\qquad A(s)=\begin{pmatrix}0&1/q(s)\\1/4&0\end{pmatrix},$$
whose regular first-column solution is
$$\binom{F(s)}{V(s)},\qquad
F(s)=\sum_{n\ge0}\binom{2n}{n}^2(s/16)^n,\quad V(s)=q(s)F'(s).$$
For distinct positive integers d_1,...,d_m prime to p, and a fixed rational p-adic unit a_0, put s_i=a_0 z^{d_i}. We use a_0=1,16 or -1. The pulled-back rank-two equation on the z-line is Y'=s_i' A(s_i)Y.

**Theorem B43.** Over G the differential Galois group of the direct sum of these m equations is the full product SL_2^m. In particular
$$\boxed{F(s_1),V(s_1),\ldots,F(s_m),V(s_m)
\text{ are algebraically independent over G in }\mathcal E.}$$

**Proof of the group statement.** For each factor its determinant is one. The connection is the split Legendre realization (or its dual/Tate twist in the solution convention, which has the same underlying differential group) of B32. Its geometric Frobenius and overconvergence are known from Asakura–Hagihara, as specialized there. Pullback by the monomial of degree prime to p is a lift of the corresponding finite separable map on the smooth base, and gives the geometric family over the common good open in the residue z-line. The reduced j-invariant is nonconstant at every odd p (it has a pole at zero). Crew, *F-isocrystals and their monodromy groups*, Proposition 4.11, applies on every smaller smooth nonempty open over the finite residue field. It gives individual differential group SL_2, including on an ordinary open. By B42, the individual group over G is SL_2.

To exclude diagonal identifications of two factors, consider their adjoint modules End^0. For d_i≠d_j, the sets of nonzero residue points
$$\bar a_0\bar z^{d_i}=1,\qquad \bar a_0\bar z^{d_j}=1$$
have different cardinalities d_i,d_j (the roots are simple because p does not divide the degrees). Choose a point in one set but not the other, pass to a finite unramified extension to split it, and lift it to a root alpha of the corresponding equation s_i=1 by Hensel. At that residue point the other family is smooth, since its parameter is neither 0,1 nor infinity.

For the bad factor the local Legendre connection on the residue disk about alpha is explicitly a nontrivial logarithmic unipotent connection. In the coordinate w=1-s_i it is the connection at the Legendre cusp, by the symmetry s↔1-s of the second-order equation. The regular solution F(w) is an analytic unit for |w|<1; the normalized regular part lambda(w) of the logarithmic companion in B24 is analytic there, since integration denominators have subexponential growth. The determinant-one frame B_0(w)U(lambda(w)) is analytic and invertible on that disk; removing it gives the constant nilpotent connection N dw/w with N=E_12. Since w is a local coordinate with unit derivative at alpha (and the quotient w/(z-alpha) is a unit with constant reduction on that disk), its log differential differs from d(z-alpha)/(z-alpha) by an analytic exact differential, so the resulting logarithmic module is the same in that coordinate. Restriction to an annulus approaching the boundary of the disk gives the nontrivial unipotent Robba module. This module is nontrivial even after extending constants: a derivative of a convergent Laurent series has residue zero, so log(z-alpha) is not in the Robba ring.

The adjoint logarithmic module is nontrivial as well. In the nilpotent frame a horizontal traceless matrix S=[[a,b],[c,-a]] obeys S'=[N,S]/w. Thus c'=0, a'=c/w, b'=-2a/w. Laurent residues force c=0 and then a=0, so its horizontal solution space in the Robba ring has dimension one, not three. For the other, smooth factor, the connection is convergent on the full residue disk (Taylor stratification of the geometric convergent isocrystal). Taylor expansion at alpha gives an analytic horizontal frame there, so its adjoint is trivial on the Robba annulus. This uses precisely smooth good reduction at that residue point, not ordinary reduction. The two adjoint modules cannot be isomorphic over G: a hypothetical invertible horizontal gauge at eta restricts, after shrinking its common neighborhood, to an invertible analytic gauge on an annulus approaching the boundary of that residue disk. The dimensions just calculated contradict that isomorphism.

Finally let H be the differential Galois group of the sum, a subdirect algebraic subgroup of SL_2^m. Its identity component projects onto each factor since the factors are connected simple groups. The subdirect-product lemma for the simple Lie algebra sl_2 says that a proper such Lie subalgebra identifies some two factors diagonally through an automorphism. For clarity, this follows by induction from the two-factor Goursat lemma: the kernels of the projections are ideals in the simple factors; for a product of simple ideals the only simple quotient factors through one ideal. A diagonal identification would give a graph of an automorphism in the two corresponding adjoint PSL_2 factors on the identity component. Its normalizer in PSL_2×PSL_2 is itself (the centralizers of PSL_2 in itself are trivial), so the identification also holds on H. Since automorphisms of sl_2 are inner over the algebraically closed constant field, their adjoint representations would be isomorphic. By the Picard–Vessiot tensor correspondence this gives the excluded horizontal isomorphism of End^0 modules over G. Therefore H=SL_2^m.

**Proof of the independence statement.** Each F(s_i) and V(s_i) belongs to mathcal E, by their bounded integral power series at zero (p is odd and a_0 is a unit). The differential field they generate over G has no new constants, because mathcal E has constants C. Over that field adjoin primitives h_i of s_i'/[q(s_i)F(s_i)^2] by an ordinary Picard–Vessiot extension with no new constants (adjoin the fundamental solution of a unipotent block system). Then
$$Y_i=\begin{pmatrix}
F(s_i)&F(s_i)h_i\\
V(s_i)&V(s_i)h_i+1/F(s_i)
\end{pmatrix}$$
is a fundamental determinant-one matrix of the i-th equation, by direct differentiation. The field generated by these matrices over G is the extension just described; it is a Picard–Vessiot field for the sum by the fundamental-matrix definition and unchanged constants. Its group is the proved full product. If a polynomial relation in the first columns held, every independent SL_2 action on the right of these matrices would preserve the relation. The product of orbits of the first column is Zariski dense in the product of two-dimensional vector spaces (an invertible matrix maps the nonzero-vector orbit of the standard first vector onto that orbit). Over an extension field the constant C-points are still Zariski dense. A nonzero polynomial relation is therefore impossible. ∎

This proves more than transcendence of the individual Riccati coordinates r_i=V(s_i)/F(s_i): the pairs (F(s_i),r_i) themselves are algebraically independent. It does not assert independence for arbitrary rational arguments having indistinguishable reduced singularities or related by isogenies.

## B44. Every finite nonlinear rational Dwork/mirror combination in this family encounters a joint obstruction

We first treat the rationally scaled cusp s_i=16 z^{d_i}. Use the lift tau(s)=16^{1-p}s^p, so tau(s_i)=16 z^{pd_i}. In the normalized solution comparison of B32 the residue constant b_p=-(p-1)log_p16 cancels log(16^{1-p}) at the cusp. Hence the actual full Frobenius at this lift has the log-free-in-z formal expression
$$C_i=B_0(s_i)\begin{pmatrix}1&H_i\\0&p\end{pmatrix}B_0(\tau(s_i))^{-1},$$
$$B_0(s)=\begin{pmatrix}F(s)&0\\V(s)&F(s)^{-1}\end{pmatrix},\qquad
H_i=\log\left(J(s_i)^p/J(\tau(s_i))\right),\quad Q(s)=sJ(s).$$
All formal Taylor coefficients of C_i are rational; H_i has constant term zero. The matrices are actual overconvergent connection comparisons at p, not just the formally horizontal unnormalized b=0 matrix: the change of lift in B32 is essential. Their entries are in G, since one can pull back the overconvergent comparison of Asakura–Hagihara to the common smooth residue open and hence to a neighborhood of its Gauss point. No effective width for these particular monomial matrices is claimed.

Let
$$U_i=F(s_i)/F(\tau(s_i)),\qquad
W_i=\exp H_i=J(s_i)^p/J(\tau(s_i)).$$
Both are units in mathcal E from the integral cusp series. Let b_i,d_i^* denote the upper-right and lower-right entries of C_i (the star distinguishes a matrix entry from the exponent d_i). The full first-column identity and det C_i=p give
$$U_i=\frac p{d_i^*-b_i r_i}.$$
The germ b_i is nonzero: its cusp series is F(s_i)F(tau(s_i))H_i, whose first nonconstant term comes from p lambda(s_i) and is p·8 z^{d_i}, since lambda'(0)=1/2. An analytic identity near eta would also hold on the incoming cusp annulus; the nonzero series excludes that. Thus U_i is a nonconstant fractional linear function of r_i over G.

By B43 the r_i are algebraically independent over G. It follows at once that every finite tuple of these Dwork quotients is algebraically independent over G. Every nonconstant rational expression in them with coefficients in G is transcendental over G and cannot extend to an analytic germ there. This includes arbitrary nontrivial products of any number of distinct monomial factors in B11, using the unscaled a_0=1 and lift s^p as well: in that case b_i has the nonzero cusp constant b_p instead of the just computed first coefficient. In particular the former two-factor restriction in B38 is not needed for this specific monomial family.

There is a stronger result for the multiplicative mirror defects. Put L=G(F(s_i),r_i:1<=i<=m). Direct differentiation gives
$$\frac{W_i'}{W_i}=F(s_i)^{-2}R_i(z,r_i),\quad
R_i(z,T)=\frac{p s_i'}{q(s_i)}
-\frac{p^2 (\tau(s_i))'}{q(\tau(s_i))(d_i^*-b_i T)^2}.$$
Here R_i is nonzero over G because its limit at the indeterminate T=infinity is p s_i'/q(s_i), nonzero. The derivative formulas follow from B24's L'(s) and the displayed identity for U_i; the constant normalization of W_i does not affect its log derivative.

**Theorem B44.** The m elements W_i are algebraically independent over L. In particular no nonconstant rational combination over G of the U_i and W_i can be meromorphically continued from zero through the unit Gauss point (provided the combination is genuinely nonconstant in these independent variables). This holds for arbitrary finite m.

**Proof.** By B43, L is a rational function field in the independent coordinates F(s_i),r_i over G, with derivation
$$F(s_i)'=F(s_i)s_i' r_i/q(s_i),\qquad
r_i'=s_i'(1/4-r_i^2/q(s_i)).$$
For any nonzero rational element f of L, its logarithmic derivative f'/f has nonnegative order in the variable F(s_j) at F(s_j)=0 for each j. Indeed the derivation preserves the coefficient field of the other variables and sends F(s_j) to a multiple of itself by an element of that coefficient field. Factor f=F(s_j)^n a/b with a,b polynomials with nonzero constant terms. Then nF(s_j)'/F(s_j), a'/a and b'/b all have no pole at F(s_j)=0.

If a nonzero integer tuple (n_i) gave a product prod W_i^{n_i} in L, its log derivative would be sum n_i F(s_i)^(-2)R_i. At any j with n_j nonzero this has a pole of order two at F(s_j)=0, impossible by the preceding observation. (Even an algebraic element over L with this log derivative is excluded by taking its field norm, whose log derivative is the extension degree times the same expression.) The differential field L(W_1,...,W_m) is a Picard–Vessiot extension for the direct sum of m scalar first-order equations, with no new constants because all these formal units are in mathcal E. Its group is a closed subgroup of the diagonal torus G_m^m. A proper closed subgroup of a torus is annihilated by a nonzero integral character, which by the PV fixed-field theorem would give exactly an excluded product in L. Thus the group is the full torus and the W_i are algebraically independent over L (equivalently the transcendence degree equals m). This proves the theorem, using also the invertible fractional linear coordinate change from r_i to U_i. ∎

For example take m=3, d_i=1,2,4, p=3 and the single nonlinear common scalar
$$(W_1-1)(W_2-1)+(W_3-1)^2.$$
It has dyadic integral coefficients (B24), converges near the mark at every place, and is A-analytic. It is nonalgebraic by the just proved independence, since Q(z) is contained in G. The construction is an actual multiple-argument nonlinear interaction rather than extraction of a single unit-root direction. Nevertheless the theorem prevents any continuation of this scalar to an open neighborhood of eta from its cusp disk. The obstruction is joint, not a conjectured ability to isolate one factor from a derivative equation.

## B45. A multi-logarithm A-analyticity theorem

We now address scalar regularizations of full connection matrices, including operations algebraic rather than just rational in their entries.

For a number field K, use Laurent series over K which are meromorphic near zero at every place. Say such a series is in the A-analytic scalar field if, after removal of its finite pole at zero by a power of t, its graph is A-analytic in the sense of Bost–Chambert-Loir. This definition concerns germs and not their maximal continuation domains. The following elementary observation makes the definition stable under ordinary field operations.

**Lemma B45a.** These Laurent germs form a differential field. Taking the union over finite number fields inside overline{Q} gives a differential field mathcal A with constants overline{Q}.

**Proof.** For a power series f=sum a_n t^n, outside finitely many primes its constant and linear coefficients are integral. Subtract the constant and make the linear coefficient a unit by an integral affine shear. Bost–Chambert-Loir Proposition 3.5(2) and the invariance under the shear give the local size condition in terms of
$$\epsilon_v(f)=\sup_{n\ge1}\frac{\log^+|a_n|_v}{n}.$$
More precisely away from those finitely many places, the negative log size lies between epsilon_v and 2 epsilon_v: the denominator in the actual size formula is n-1 for n>=2, and the linear coefficient contributes zero. Thus A-analyticity is equivalent to summability of these epsilon_v together with actual local analyticity everywhere. For a Laurent series shift by its finite pole order; shifting either direction only changes the epsilon_v estimates by a fixed multiplicative constant after excluding finitely many coefficient denominators. Inversion of a nonzero power series can similarly be reduced to inversion of a unit with integral unit constant term outside finitely many primes.

If |a_n|_v<=exp(n epsilon), then by the nonarchimedean triangle inequality the same bound holds for products and sums with a common epsilon and integral constants. For inverse units it follows recursively from the coefficient equation f f^{-1}=1. For differentiation, the nth new coefficient has norm at most exp((n+1)epsilon), hence at most exp(2n epsilon) for n>=1; its constant term causes at most finitely many exceptions. These estimates prove summability under all the field and differential operations. At every place actual meromorphicity near zero is preserved by these operations. Extension of number fields preserves A-analyticity by Bost–Chambert-Loir Proposition 3.4 and the remark following Corollary 3.9 (or the weighted local-size sum). Thus the union is well defined, and termwise differentiation gives exactly the stated constants. ∎

Let U_1,...,U_m be any formal units of constant term 1 in Z[1/M][[t]] for some fixed M, actually analytic at every place near zero. Let H_i=log U_i be the zero-constant logarithmic germs. Assume first that the H_i are linearly independent over Q, which is equivalent to no nontrivial multiplicative integer relation among the U_i. These logarithmic germs are meromorphic near zero everywhere; we are not assuming A-analyticity.

**Theorem B45b (joint logarithm obstruction).** The H_i are algebraically independent over mathcal A. In particular if a meromorphic germ with number-field coefficients is A-analytic and algebraic over a field K_0(H_1,...,H_m) with K_0 subset mathcal A, it is already algebraic over K_0. Any A-analytic rational function over K_0 of the H_i is independent of them. If the H_i have rational linear relations, first replace them by a Q-basis of their span.

**Proof.** The H_i' = U_i'/U_i belong to mathcal A by Lemma B45a. For every p outside the fixed denominator set, writing H_i=sum h_{i,n}t^n, one has
$$pH_i(t)-H_i(t^p)=\log(U_i(t)^p/U_i(t^p))\in p\mathbb Z_p[[t]].$$
Indeed the integral unit quotient belongs to 1+p Z_p[[t]] by the coefficientwise Frobenius identity; the ordinary log expansion has all coefficients in p Z_p. In particular p h_{i,pj}≡h_{i,j} mod p for every fixed positive j and sufficiently large p.

Consider any nonzero vector of algebraic constants gamma_i. Independence over Q of rational series implies independence over overline{Q}: finitely many coefficient rows have full rational rank. Hence some fixed coefficient j>=1 of sum gamma_i H_i is nonzero. At every sufficiently large unramified prime of a number field containing the gamma_i, this coefficient is a unit and all gamma_i are integral. The displayed congruence shows that the coefficient of degree pj of sum gamma_i H_i has valuation exactly -1 in the p-adic convention. Its size loss is at least log(p)/(pj) by B45a. The sum diverges over the rational primes, so this nonzero linear combination is not in mathcal A. This is independent of the order of its first nonzero coefficient.

The extension mathcal A(H_1,...,H_m) is a Picard–Vessiot field for the unipotent system with fundamental matrix I+sum H_i E_{i,m+1}, since all the derivatives H_i' are in the base and the constant field remains overline{Q}. Its group is a closed subgroup of the additive vector group G_a^m, acting by translations of the H_i. Every proper algebraic subgroup of this group in characteristic zero is a proper linear subspace, so is killed by a nonzero linear functional over the constant field. By the PV fixed-field theorem this would put an excluded nonzero constant linear combination of H_i in mathcal A. The group is therefore full, and the H_i are algebraically independent over mathcal A. For the asserted algebraic implication, clear denominators in a polynomial relation over K_0(H_i) with the A-analytic germ as root. Expand in the independent H_i; each coefficient polynomial over K_0 must vanish at the germ, and at least one such polynomial is nonzero. This gives algebraicity over K_0. For rational expressions the same independence gives the stronger membership in K_0 (compare coefficients of numerator and denominator). ∎

This extends B25's single-log obstruction to arbitrary finite collections, including arbitrary linear relations arising from exact multiplicative correlations, without a repeated first-jet test for every rational extraction. It explicitly does not exclude nonlinear transcendental operations such as exponentiation; those were the subject of B44.

## B46. Rational normalization of three correlated cubic connections on one explicit collar

Now use the genuine cubic correspondence of B39,
$$f(z)=\frac{z(z+2)^3}{(1+2z)^3},\qquad
g(z)=\frac{z^3(z+2)}{1+2z},\qquad Q(f)^3=256Q(g).$$
The normalized geometric Frobenius at p=3 has residue b_3=−2 log_3 16=log_3(1/256), in the B32 solution convention. Take its rationally modified lift
$$\tau(s)=s^3/256.$$
Since 1/256 belongs to 1+3Z_3, this is a Frobenius lift allowed in B32. The cubic correlation of B39 commutes with the geometric normalization, hence
$$\boxed{\mathcal P(z)=Y(g(z))Y(f(z)^3/256)^{-1}
=H_3(z)^{-1} C_{3,\tau}(f(z)).}$$
The H_3 here is the rational gauge of B39, not a logarithm. The relation follows by multiplying the two constant matrices K_L^(3) and K_3; their product is the identity in this normalization. This is an actual correlated full Frobenius comparison, with the change of lift included. It is log-free in the local parameter: the two arguments g and f³/256 both have leading term 2z³. Thus its formal Taylor series has rational coefficients (no p-adic logarithmic constant), and
$$\mathcal P=B_0(g)U(\log W)B_0(f^3/256)^{-1},\qquad
W(z)=Q(g)/Q(f^3/256).$$

### Quantitative common open domains

Let epsilon=1/32, and on the 3-adic line retain the actual tube of B40,
$$\Omega=\{|z|_3<3^\epsilon,\quad |z-1|_3>3^{-\epsilon},\quad |z+1|_3>3^{-\epsilon}\}.$$
The rationally normalized comparison P still extends analytically there. Here is the check of the change, not an assumption that all lifts have the same quantitative width. Write R=(1+2z)/(z+2), s=f³/256=z³/(256 R^9), delta=g/s−1=256 R^8−1. On Omega the B40 estimates give |R|=1 and |R+1|<3^(-1+2epsilon). Since |256−1|_3=1/3 and |256|_3=1,
$$|\delta|<3^{-1+2\epsilon},\qquad |s+z^3|<3^{-1+5\epsilon}.$$
The second follows as in B40, with the new factor 1/256 adding error at most 3^(-1+3epsilon), strictly smaller than the stated bound. Also |1+z³|=|1+z|³>3^(-3epsilon), by strict dominance in (1+z)^3−3z(1+z). Hence |1−s|>3^(-3epsilon) and |s|<3^(3epsilon). The actual relative Taylor theorem B22 applies since
$$|\delta|\max(1,|s/(1-s)|)<3^{-1+8\epsilon}<3^{-1/2}.$$
At zero the relative log has constant zero and the gauge is regular, so its analytic Taylor matrix is precisely the displayed P; agreement on the cusp disk and the analytic identity theorem give the extension. This also establishes the normalization directly from the relative analytic matrix.

For three orders d=1,2,4, put P_d(z)=P(z^d). All three actual comparisons extend on the common open tube
$$\Omega_{\rm joint}=\bigcap_{d=1,2,4}(z\mapsto z^d)^{-1}\Omega
=\{|z|_3<3^{\epsilon/4},\quad |z-\alpha|_3>3^{-\epsilon}\ (\alpha^8=1)\}.$$
Indeed the roots of z^(2d)-1 have distinct residues at p=3, and their union is the eighth roots of unity. The inner constraints on the unit circle are exactly these root distances; outside it the corresponding polynomial factors are all units or have outer size as expected. The tube is Galois invariant. Its complement consists of the eight inner closed disks and one outer closed disk, hence is a nonempty affinoid. Its exact capacitary radius at zero is
$$\boxed{\rho_3^{\rm joint}=3^{1/384}>1.}$$
For example apply Bost–Chambert-Loir Example 5.12 to the rational function 3^(-1)(z^8-1)^32/z^384: it has sole pole at zero of order 384, its polar leading coefficient has norm 3, and its strict superlevel set of norm >1 is exactly the joint tube. On the outer direction the exponent difference is 128 (outer radius 3^(1/128)); on a unit root direction the one small factor has exponent 32. This supplies a proved simultaneous open collar for three full normalized comparisons, including a nontrivial capacity gain for their matrix coordinates as local analytic functions. No scalar graph satisfying the adelic condition is inferred from this matrix gain.

### Actual nonlinear mirror regularizations and their failure to inherit the collar

Define W_d(z)=W(z^d), for the same three d. The leading quotient g/(f³/256)=256[(1+2z)/(z+2)]^8 has constant term one and first nonconstant coefficient 12z. Both J factors of the mirror quotient are dyadic integral formal units, so W_d is also dyadic integral. It is analytic near zero everywhere, by B29's convergence proof, and its graph is A-analytic. Its logarithm has leading term 12z^d (the J factors differ only in degrees at least three before pullback). In particular the three logs are linearly independent over Q.

These scalars are algebraically independent over G at p=3, by the same joint argument as B43–44. We detail the applicability rather than replace the cubic arguments by independent variables without proof. The actual starting arguments f(z^d) reduce to -z^d at the Gauss point after cancellation of the common residue factors of f. They are p-adically close to those monomial arguments in the full relative sense: the ratio f(z^d)/(-z^d) has Gauss norm one and differs from 1 by an element of norm at most 1/3, and |(-z^d)/(1+z^d)|=1 there. B22 supplies an invertible analytic relative Taylor matrix on a neighborhood of eta taking the regular first columns at -z^d to those at f(z^d). Agreement follows already by Taylor expansion of the regular solution on the incoming |z|<1 disk; no logarithm normalization is needed for this first-column identity. Thus the pairs (F(f(z^d)),V(f(z^d))) are algebraically independent over G by B43 with a_0=-1. Their ordinary derivative obeys the pulled-back rational Legendre system. The normalized Frobenius C_{3,tau}(f(z^d)) is analytic near eta (also by the explicit relative collar and the rational H_3 gauge). Its upper entry is nonzero by the cusp calculation in B44, with lift tau= s³/256. Finally Q(f)^3=256Q(g) gives
$$W_d=\frac{Q(f(z^d))^3}{256Q(\tau(f(z^d)))}.$$
Its log derivative is exactly the expression of B44 with s_i=f(z^d), and the corresponding R_i has a nonzero constant limit in the variable T at infinity. The valuation proof and multiplicative PV argument of B44 apply unchanged, using the just proved first-column independence. They give algebraic independence of the W_d over G and the column field. All these regular first-column and mirror cusp series have bounded coefficients at p=3 and lie in mathcal E.

In particular the explicit common nonlinear scalar
$$(W_1-1)(W_2-1)+(W_4-1)^2$$
is nonalgebraic (already by this local independence) and A-analytic, but no nonconstant rational expression over Q(z) of the three mirror units can continue through eta. They do not inherit Omega_joint despite the genuine correlation and improved matrix radius. This is a more specific obstruction than treating arbitrary frames as independent: the isogeny relation and the Frobenius transport have both been used in computing the actual log derivative, while the independent reduced monomial families force the joint period obstruction.

## B47. No algebraic scalar regularization of these three full matrices is both A-analytic and nonalgebraic

We prove a further restriction on the requested regularization, allowing arbitrary algebraic functions of all the full matrix entries (not merely rational extraction).

Let the six rational arguments be
$$g(z^d),\qquad f(z^d)^3/256,\quad d=1,2,4.$$
Over the complex numbers their pulled-back determinant-one Legendre connections have full product monodromy SL_2^6. Here is a verification. The local projective monodromy of the original connection is nontrivial unipotent at all three points 0,1,infinity, and trivial elsewhere. At 0 and 1 this is the regular/logarithmic companion construction of B24 and its symmetry. At infinity substitute s=1/w in the second-order equation and multiply the two cusp solutions by w^(1/2); this yields the repeated-exponent-1/2 local system, with the same nontrivial logarithmic companion up to an overall sign of monodromy. Every nonconstant ramified pullback over characteristic zero keeps the projective unipotent monodromy nontrivial (a positive power of a nontrivial unipotent is nontrivial). Each individual complex group is SL_2 by the finite-covering argument of B26, starting from the two distinct unipotent fixed lines of the original equation.

The six singular supports have pairwise distinct cardinalities. Indeed g^{-1}({0,1,infinity}) consists of 0,infinity,-2,-1/2,1,-1. For f the same set occurs, with different ramification multiplicities, and f has no critical values outside 0,1,infinity (directly factor its derivative, or count the three ramification indices three). For f³/256 the zero/pole set is 0,infinity,-2,-1/2, and the preimages of 1 are the twelve distinct roots of f³=256, none of these four points or ±1. After z↦z^d, the nonzero finite points have d preimages and 0,infinity each have one. Thus the six support sizes are 4d+2 and 14d+2 for d=1,2,4, namely 6,10,18 and 16,30,58. Any pair has a point where one projective local monodromy is nontrivial and the other trivial; their adjoint representations cannot be identified. The same subdirect-product argument as B43 gives full product monodromy. Consequently the six regular first columns are algebraically independent over C(z), by the analytic continuation orbit argument of B26 (evaluate a proposed polynomial relation at a nonsingular point and continue all six columns). In particular the twelve first-column coordinates are algebraically independent over overline{Q}(z).

Set k=overline{Q}(z). For d=1,2,4 write A_d=B_0(g(z^d)), B_d=B_0(f(z^d)^3/256), h_d=log W_d. The letters A_d,B_d here denote lower triangular matrices of determinant one, not connection matrices. Their entries belong to mathcal A since they are analytic dyadic-integral period series and inverses at the mark. Let K_B be the field generated over k by their twelve independent first-column coordinates. Let E be the field over k generated by the entries of the three full matrices
$$P_d=A_d U(h_d)B_d^{-1}.$$
The three h_d are logarithms of integral units, linearly independent by their distinct leading orders. B45 gives algebraic independence of the h_d over mathcal A.

**Theorem B47.** If a scalar formal germ S with coefficients in a number field, regular or meromorphic at zero, is algebraic over E and A-analytic, then S is algebraic over overline{Q}(z). Thus no algebraic scalar operation on these particular three full comparison matrices supplies a nonalgebraic A-analytic graph, even before requiring its continuation on the collar. The result includes rational operations and algebraic branches (where they define number-field formal germs).

**Proof.** First S is algebraic over K_B: clear denominators of a nonzero polynomial relation over E, substitute the displayed matrices, and view the result as a polynomial in the three h_d with coefficients in K_B[S]. Independence over mathcal A implies each coefficient vanishes at S, and at least one coefficient polynomial is nonzero. This proves the assertion (the original relation over E was nonzero, so substitution into K_B(h_d) has a nonzero coefficient polynomial in the unknown S).

The field K_B(h_d) is purely transcendental over k of degree 15. It equals the field E together with the six independent right-frame variables (F and V in each B_d). Indeed from P_d B_d=A_d U(h_d) recover the first column of A_d and h_d from the first and upper-second entries; the first upper entry is nonzero generically. Conversely the P_d are determined by those variables. Each P_d has determinant one, so E has transcendence degree at most nine. The equality of fields forces degree exactly nine and the six right-frame variables algebraically independent over E, and hence over its algebraic extension E(S). The nine coordinates can be taken to be the three usual affine coordinates on each determinant-one matrix (four entries with one determinant relation).

Now differentiate with respect to a formal variable h_d, keeping all K_B fixed. This is a relative derivation of the rational function field, not differentiation in z. It extends uniquely through the algebraic element S, and kills S since S is algebraic over K_B. On the d-th matrix its action is
$$\partial_{h_d}P_d=P_d B_d N B_d^{-1},\quad N=E_{12},$$
and it is zero on the other matrices. If the independent first-column coordinates of B_d are x,y, then
$$B_d N B_d^{-1}=\begin{pmatrix}-xy&x^2\\-y^2&xy\end{pmatrix}.$$
Let D_+,D_-,D_0 denote the right-invariant derivations of the d-th SL_2 factor corresponding to E_12,E_21,diag(1,-1); they are derivations of E over k, uniquely extended to E(S). The preceding equality, also on the algebraic extension by uniqueness, gives
$$0=\partial_{h_d}S=x^2 D_+ S-y^2 D_- S-xy D_0 S.$$
The right-frame variables x,y are algebraically independent over E(S), so all three coefficients must vanish. Repeat for each d. These nine right-invariant derivations span all relative tangent derivations over k on the product of the three SL_2's, and hence on the algebraic extension E(S) by separability. Thus every relative derivation of E(S) over k kills S. In characteristic zero this implies S is algebraic over k: otherwise a transcendence basis containing S and the corresponding coordinate derivation would contradict the assertion. This proves the theorem. ∎

This is a restriction on the stated algebraic regularization class. It does not assert that every conceivable analytic or transcendental functional of full period transport is algebraic; exponentiation in B46 is an example of a nonalgebraic regularization, for which continuation instead fails. Nor does it exclude different modular pullbacks whose six singular supports and actual logarithmic relations differ from those tested here.

## B48. Remaining independent S021 task

1. Preserve the explicit joint collar and its rational geometric normalization. It is a real improvement for three full connection matrices, but not an adelic capacity gain for an admissible nonalgebraic scalar.
2. The joint theorem B43–44 excludes arbitrary finite nonlinear rational mixing of distinct prime-to-p monomial Dwork/mirror defects, including the correlated cubic three-way trial. Seek more genuinely related residue families than these pairwise distinct bad loci, or operations outside rational functions of the individual first-column/mirror coordinates.
3. B45–47 exclude every algebraic scalar regularization of these three full matrices that would be both A-analytic and nonalgebraic. New candidates must use genuinely different period data, exact relations reducing the joint monodromy without making the scalar algebraic, or a transcendental regularization other than the tested mirror products. For such a construction prove the graph-size summability and actual continuation together; the matrix collar alone is not enough.
4. The independent lower bound (1−epsilon)h−r−O_epsilon(1) for the capacitary tangent degree, GP and abc remain unproved. No universal impossibility claim is made for S021.

## Verification and essential references

The script [check_joint_connections.py](../computations/check_joint_connections.py) was actually executed in the research container with Python and SymPy: 1,920 exact multi-log Frobenius coefficient checks on integral units, 88 squarefree reduced monomial bad-set checks, exact rational cubic identities, singular-support cardinalities and rational collar exponent checks, and the conjugate-nilpotent spanning identity. All passed. These finite checks complement the written proofs; they do not prove the joint differential Galois theorem or certify analytic domains by sampling.

External inputs checked in the original PDFs in this investigation:
- R. Crew, *F-isocrystals and their monodromy groups*, Ann. Sci. ENS 25 (1992), 429–464, [DOI/PDF](https://numdam.org/item/10.24033/asens.1655.pdf), §1.1 (p.431), §2.1 including (2.1.10) (p.440), Proposition 4.11 (pp.457–459). Used for the individual overconvergent SL_2 differential groups on each smaller smooth open, not for any asserted joint independence theorem. The latter is proved using local adjoint Robba modules and the subdirect-product argument.
- M. Asakura and K. Hagihara, *Frobenius structure on hypergeometric equations, p-adic polygamma values and p-adic L-values*, [arXiv:2307.08940](https://arxiv.org/pdf/2307.08940), Theorems 4.9, 4.15, 5.4 and the explicit hypergeometric-scheme example (pp.21,25,32,34). We use the split normalization and basis conversion in B32, now with the lift factor cancelling the cusp residue. The collar estimate is proved directly, not inferred quantitatively from their overconvergence theorem.
- J.-B. Bost and A. Chambert-Loir, [arXiv:math/0702593v3](https://arxiv.org/pdf/math/0702593), Proposition 3.5 (pp.11–12), finite-extension invariance (p.14), the A-analyticity definition and the capacity conventions/Example 5.12 already used in B1–B6. 
- Ordinary characteristic-zero Picard–Vessiot existence, fixed-field and tensor correspondences with algebraically closed constants (e.g. M. van der Put and M. Singer, *Galois Theory of Linear Differential Equations*, Springer, 2003, Ch.1). We give explicitly the unipotent and torus applications, and ensure the actual constant fields before applying these results.

No independent review or Lean verification. All group, scalar and continuation statements are restricted to the specified families and local fields. No announced height inequality is used in their proofs.
