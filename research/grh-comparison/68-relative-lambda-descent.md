# Relative Lambda descent: strict obstruction and exact logarithmic jets (FL1–FL2)

Scope: F0.5c-D/F0.7. These are supporting tests for the actual additive-period geometry of C/D, not a proposed definition of absolute shtukas. The standard background is Borger's Lambda geometry and the existing cyclotomic modification model [C1–4](../../manuscript/01-cyclotomic.md). The motivating question is whether descent of the base power maps can coexist with the *marked* additive relation. All proofs below distinguish the base ring, its relation complex and its coefficient objects.

## FL1. Exact strict descent locus

The literal Habiro ring of Z really is a torsion-free Lambda-ring with the substitution operations of C1. Indeed the finite quotients by the monic-up-to-sign products of (1-q^i) are finite free over Z, with surjective transition maps. Taking inverse limits in their multiplication-by-p sequences gives H/pH = lim H_N/pH_N (the left inverse system is Mittag–Leffler). The substitution q -> q^p preserves the defining ideals, commutes with the other prime substitutions, and agrees with p-th power modulo p in these finite quotients. Thus it is a Frobenius lift on H. Use the torsion-free Lambda-ring criterion (Borger, [§2](https://arxiv.org/abs/0906.3146)). This is the literal ring, not an assertion about arbitrary ramified number-field Habiro crystals. The modification factors [n]_q^j of C1 have not disappeared.

Let A=Z_p[X,Y], r=X+Y-1, and phi send X,Y to X^p,Y^p. Write J for the smallest p-saturated phi-stable ideal containing r. Equivalently generate by all phi^j(r), then saturate by p; since the quotient is p-torsion-free this is also delta-stable. Put x=X modulo r, y=1-x and F_n=1-x^n-y^n. Then the exact quotient is
$$
 A/J=\mathbb Z_p[x]/(x(x-1)(x^2-x+1)^e),\qquad
 e=\begin{cases}0&p=2,3\\1&p\equiv5\pmod6\\2&p\equiv1\pmod6.\end{cases}
$$
In particular, on the torus (invert XY), strict p-typical descent is empty at 2 and 3, and finite flat of rank 2 or 4 at the other primes. This is a genuine scheme-theoretic multiplicity, not merely a classification of points.

Proof. Compute the gcd of F_(p^j), j>=1, in Q_p[x]. At a common root the pairs (x^(p^j), y^(p^j)) still satisfy the relation, hence their first coordinates belong to the finite root set of F_p. Both nonzero coordinates are therefore roots of unity. Embedding the resulting number field into C shows that two nonzero roots of unity adding to 1 must be conjugate primitive sixth roots; these work precisely for p>=5. The roots 0 and 1 are simple. For a sixth root, F_n'=n(y^(n-1)-x^(n-1)), so p=5 mod 6 gives simple roots at n=p. If p=1 mod 6, for every n=p^j the first derivative vanishes and the second derivative is -n(n-1)(x^(n-2)+y^(n-2))=-n(n-1), which is nonzero. This gives the gcd and its multiplicities. Contract its principal ideal from Q_p[x] to Z_p[x] using monic division, which is exactly p-saturation. For simultaneous all-prime descent over Z, the relation at p=2 implies 2XY=0, hence XY=0 in a torsion-free quotient. The universal strict quotient is Z[x]/(x(x-1))=Z times Z with idempotent power maps. This excludes every positive rational marked relation from such a strict quotient. It does NOT exclude keeping the relation in a delta-envelope rather than setting it to zero.

For comparison, the divided defect on the ordinary relation is C_p=F_p/p, and on the ambient ring its conormal formula is
$$
 \delta_p(r)=-C_p(X)+\sum_{j=1}^{p-1}\frac{\binom pj}{p}(1-X)^{p-j}r^j.
$$
This follows by binomial expansion, not by a descended action. The Witt carry is -C_p for the first two Teichmuller summands with X+Y=1. The scalar cocycle is a rational coboundary (the coboundary of U^p/p up to sign); one cannot identify it with a nonabelian phase simply from its cocycle identity.

## FL2. A divided logarithmic two-jet with exact contact ideal

On the affine relation set a(x)=x(1-x) and D=a(x) partial_x. For every integer n>=2,
$$
 DF_n/n=a(x)(y^{n-1}-x^{n-1}),\qquad D^2F_n/n=a(x) U_n,
$$
where
$$
 U_n=x^n+y^n-na(x)(x^{n-2}+y^{n-2}).
$$
These are polynomial identities obtained by differentiating once and twice, including n=2. If n=p^r with r>=1, then U_n=1 modulo p **as a polynomial**. It is consequently a unit in the p-completed affine ring, and at every p-integral specialization in a complete extension DVR. Since F_n vanishes at 0 and 1, all three entries of (F_n, DF_n/n, D^2F_n/n) generate precisely (a(x)) over the completed ring. In particular at a small cusp of contact depth d>0 the second divided log derivative has exact order d; at good points it is a unit. This removes every sporadic good-prime zero of the *scalar* finite entropy polynomial, by retaining a second derivative, without an uncharged choice of favorable prime. It does not establish a bound for irregularity of the actual higher cyclotomic bottom.

Here is the integral global version at odd p. For odd n, the homogeneous section Z^n-X^n-(Z-X)^n of O(n) vanishes along the three marked points. Use logarithmic iterated derivative jets up to order 2, with ordinary derivative coordinates (v0,v1,v2). Replace the lattice by v1,v2 divisible by n, and use coordinates (v0,v1/n,v2/n). For a change of line frame f'=g^n f and derivation D'=alpha D, g and alpha units, put c=Dg/g. The change of these new coordinates is
$$
 (w_0,w_1,w_2)=g^n\big(v_0,\alpha(v_1/n+cv_0),
 \alpha^2(v_2/n+2nc\,v_1/n+(nc^2+Dc)v_0)+\alpha D\alpha(v_1/n+cv_0)\big).
$$
It is invertible integrally; the determinant is g^(3n) alpha^3. Here iterated logarithmic derivative jets are meant, not Hasse jets. On each affine chart the defect section belongs to the modified lattice, and at the reciprocal cusp its coefficient is -F_n(t). The preceding computation therefore gives the image ideal of dual evaluation exactly O(-D_cusp). This is a defined lattice modification, with index n^2 relative to the ordinary derivative coordinates. In particular one must retain this factor in a comparison with the latter; it is not a free division in the original coefficient lattice. At 2, the selected small-coordinate affine formula remains exact, including depth one. But for even n the reciprocal homogeneous coefficient is -F_n(t)-2(1-t)^n; it is not the same section at the third cusp. No global section with the odd-prime transition assertion is claimed at 2.

For a primitive positive triple, evaluated in the p-integral small chart if necessary, the resulting ideal has valuation v_p(abc). The product of these local ideals on Z is (abc), not rad(abc), nor the corrected Tate contact at 2. Passing from the ideal to its reduced support is a separate geometric operation. The two-term relation complex on the ordinary chart,
$$
 B\otimes_A^{\mathbf L} A/(\psi_p(r))=[B\xrightarrow{-pC_p}B],
$$
is computed by the one-element Koszul resolution. Its specialization at 0<x<1 is rationally acyclic, and in an integral chart has length 1+v_p(C_p(x)). The divided-jet ideal corrects the spurious support of this scalar test, but its own specialized ideal complex is again rationally acyclic. A nonzero rational global regulator needs another piece of data. At an odd small cusp D^2 C_p and -log(1-x) have the same order and leading unit, by the expansion of the logarithm; the same comparison holds at 2 for depth at least two, not at every depth-one unit.

These results explain where strict Lambda descent fails and provide an exact contact calibration for a relative log/PD construction. They neither identify an absolute cotangent sheaf nor remove the pure Frobenius ideal factor of AP36/A90. The coefficient-bearing comparison must retain both endpoints and the actual source ideal. In particular the target-linear unit-normalized arrow excluded by GT40 is not repaired by FL2.
