# RA192 — Actual row mixing on the saturated five-adic diagram, and the integral lisse reference

E-034 / CP-E26. Use AP34/42, C33/AP164–170, C34/AP171–172, RA182–183, RA187–188. We prove compatibility of the *whole smoothed theta product*, including its monomial correction, with the original division-row mixing on the verified saturated p=5 charts. The ordinary raw FW–Nygaard identification and original higher marked cup homotopies remain separate. The smoothed theta formula and the [p]-distribution of Kato are classical (Kings, Eisenstein classes, elliptic Soulé elements and the l-adic elliptic polylogarithm, arXiv:1304.7161v2, Theorem 3.3.1, pp.23–24, checked in text and page images). What is added here is the explicit integral row-chart calculation and the reference comparison at the exceptional prime p=k+1=5.

## 1. The actual row mixing maps

Write q=t^2, t=5^d u for each of the three original endpoint parameters separately; on the AP171 deformation chart u is the actual varying unit, and d=1,5,2 respectively. The three nonzero half-periods have signs and row parity as in AP42: write the lower-level root as Z^M=epsilon t^a with 0<=a<2M (odd a for the two moving sections, even a for the isolated section, whose sign is -1). Here M=5^n, and the order-four section weight is the actual [4] torsion vector to its kth ordinary symmetric power (k=4). The pM-level roots lying over Z occur in the p rows with indices a'=a+2Mj, 0<=j<p, and satisfy

    (Z')^p=q^j Z.

This is the original division map modulo the Tate period, not the map that simply holds the row index fixed. Use r=(r')^p, (r')^(pM)=5 on the common refinement. In the actual normalized unit frames

    Z=r^(da)V, Z'=(r')^(da')V',   V=(V')^p u^(-2j).

The exponent identity follows from pa'=pa+2pMj. The resulting map after the common base-root refinement is an ordinary monic unit-root map of degree p, not the nonflat C->D of RA187. The higher weight section reduces to the old one: its top label 2a' reduces to 2a modulo M, and its fourth-power logarithmic coordinate reduces by the original wrap q^(4j). Equivalently on the split chart of AP171 its unit coordinates and the T_i splitting roots have precisely the indicated power transitions, retaining the wrap u^(8j). This is an equality of actual finite group sections and hence of their ordinary vector-bundle gauge maps. All three original periods and the relative variation are retained.

## 2. A complete norm identity retaining the smoothing monomial

Use c=13 at p=5, prime to 6p and to the mark order; the calculation works for any positive c prime to 6p with the same permissible mark reindexing convention. In the convention of Kings 3.3.1 put

    g(q,z)=(1-z) product_(m>=1) (1-q^m z)(1-q^m/z),
    theta_c(q,z)=q^A (-z)^B g(q,z)^(c^2)/g(q,z^c),
    A=(c^2-1)/12, B=(c-c^2)/2.

Both A and B are integers. The norm calculation is made in the logarithmic multiplicative group, not by treating q and the positive-contact z as ordinary units.

For z'^p=q^j z, j=0,...,p-1, the norm over the p roots in a fixed row of each factor in g is obtained by the polynomial identity product_(w^p=v)(1-hw)=1-h^p v (and its unit-inverse version). After taking all j, the exponents pm+j (m>=0) in the first product and pm-j (m>=1) in the second enumerate exactly the two required exponent sets, so the complete product norm of g is g(q,z). The monomial norm of -z' over a fixed row is -q^j z, with its sign; over all rows it is (-z)^p q^(p(p-1)/2).

Now set h_j=floor(cj/p), j'=cj-ph_j, and y=q^(-h_j)(z')^c. The new j' runs through all residues and y^p=q^(j') z^c; raising the unit root to c permutes the p roots since c is prime to p. Direct product reindexing gives

    g(q,q^h y)=(-1)^h q^(-h(h-1)/2) y^(-h) g(q,y).

Consequently the norm of the denominator g(q,(z')^c) is g(q,z^c) multiplied by

    (-1)^H q^(-L) z^(-cH),
    H=sum_j h_j, L=sum_j (p h_j(h_j-1)/2+j' h_j).

This expression includes the sign from the product of the p roots of y. Since the j' are a permutation of the j,

    H=(c-1)(p-1)/2,
    L=(c^2-1)(p-1)(2p-1)/12-p(c-1)(p-1)/4.

The remaining q, z and sign exponents in the theta norm divided by theta are exactly

    (p^2-1)A+B p(p-1)/2+L = 0,
    (p-1)B+cH = 0,
    (p-1)B+H = -(p-1)(c-1)^2/2 (even).

Thus every monomial factor and sign cancels, including the smoothing reindexing factors. This proves the full norm identity on the explicit row groupification, not a cancellation after discarding all monomials from an adjusted scalar logarithm. The use of c=13,p=5 is literal on AT-1.

### Integral use and coherent scope

At p=5, on each normalized row in the fundamental interval all nonmonomial factors used in this calculation are ordinary units, including the zero-order isolated row: its root reduces to -1, and 1-Z to 2. For z^c outside the interval first use the displayed q-shift identity. On the finite saturated diagram the unit-coordinate changes in the division and smoothing reindexing are the actual unit isomorphisms and monic power-row maps. The scalar Kummer norm comparison of AP165 (proved on its normal universal base and then transported) applies to the actual ordinary factors, with its specified norm homotopies; the projection formula uses the actual reduced weight section proved in §1. For the monomials in q and z use their log roots on the additional base root atlas of RA188: each is a power of the displayed base root times an ordinary unit. The norm of the first factor is its pth power by the pulled-back coefficient projection formula; the unit-root coordinate has the ordinary determinant norm, including the sign. Thus the product identities lift to the finite log Kummer maps on the saturated root-action diagram with their actual vertical phases. Multiplicativity of Kummer is the tensor identification of these root torsors; unit-root norms are the universal normalized monic norm maps used in AP164–166. Changes of frame preserve the equations, hence these comparisons pull back on the common saturated tests. We use exactly these supplied ordinary finite gauge and trace constructions, not a new scalar norm on an arbitrary singular support. This gives a compatible full smoothed finite weighted row **class** on that diagram, retaining both the reference/monomial component and the isolated cyclotomic one. On verified strict support pullbacks it uses the actual ideals and the given scalar endpoint/projection-formula comparison of AP165/RA183.

The infinite unit products can be used at finite precision: AP170/RA188's actual saturated unit-root tail estimate makes all sufficiently high positive terms null with their indicated canonical roots. The products and norm reindexings are p-adically convergent on the displayed saturated rings, and their tails trivial modulo the fixed Kummer precision. The weight section is pulled back on each honest monic transition. Consequently the equality of the full theta classes is compatible across precision; the sequential inverse limit of their mapping spectra has a lift of the compatible classes (without a uniqueness claim modulo lim^1). In particular subtracting the compatible positive and isolated cyclotomic systems of RA188 produces a compatible *integral monomial class* on this constructed saturated diagram, rather than only a collection of generic row restrictions. The full integral equality with the original normalized reference morphism of the **independently given raw supported gauge** is not implied. We do not claim a new identification of all original higher cup nullhomotopies with the constructed Kummer comparisons.

At two the arithmetic product exponent identities remain true, and RA188 supplies the actual quadratic transition for the zero row on its extra log chart; here we do not assert that every additional dyadic log chart and the original smoothed denominator support have been matched integrally. The following reference theorem is at p=5 only.

## 3. Integral reference on the actual characteristic-zero lisse boundary at p=5, k=4

Let K=Q_5 and use the algebraic parameter torus of AP42 with Tate parameter q=T^2. The fundamental group is the semidirect product of the geometric procyclic group with G_K, split at T=1. In the Kummer module H take bottom B, top X, with geometric shift X->X+2sB for s in Z_5, and arithmetic action X->X, B->chi B on the split section. Put V=Sym^4 H(1), identified with the bottom ideal of Sym^5 H by ordinary multiplication by B. The rational AP42 reference R is the connecting cocycle of X^5 divided by 2*5 in this identification. Its geometric values are

    R(s)=sum_(j=1)^5 binom(5,j) (2s)^j X^(5-j) B^(j-1)/10,

where the final twist is implicit. Arithmetic section values vanish. Terms j=1,...,4 are integral; the last coefficient is 16s^5/5. Subtract the rational coboundary of

    v=(8/5) B^3 X  (with the final Tate twist).

Its geometric coboundary is 16s B^4/5. The remaining last coefficient 16(s^5-s)/5 is integral for s in Z_5. The arithmetic coboundary of v is (8/5)(chi^4-1) B^3 X, also integral. Because the group is generated by geometric and split arithmetic factors, the corrected actual cocycle is integral on the whole group. Its rational class is unchanged and its top geometric residue remains one. This calculation, which corrects the cochain rather than dividing a finite symmetric-power morphism by 5, is needed at this weight. In general the section at T=1 of the integral lift can have torsion; it must not be required to vanish there integrally just because its rational restriction vanishes.

Moreover H^0(G_m,V/5)=0. Geometric shift by 2 has invariants exactly the bottom in degree four modulo 5: in the difference of a polynomial of highest X-degree j=1,...,4 its highest remaining term has coefficient 2j, which is nonzero modulo 5. The bottom has arithmetic weight 5 (including the twist), with nontrivial cyclotomic action modulo 5. The coefficient exact sequence for multiplication by 5 therefore makes H^1(G_m,V) torsion-free. Here cochains with Z_5 coefficients are the continuous inverse limit of finite locally constant cochains; their degree-zero invariant systems cause no extra issue (finite invariants are Mittag–Leffler). The same statement and the actual reference transfer hold on the formal lisse tube by RA179 and on its three marked pullbacks wherever those generic coefficient maps are defined.

AP42a identifies the rational normalized monomial sum of the actual theta class with b_4 r_i R, keeping the separate cyclotomic constant. The fixed smoothing factor and factorial in AP34/42 are 5-units for c=13,k=4; the named b_4 r_i coefficients are 5-integral (in the AP19 conventions). The integral compatible lisse monomial sum therefore agrees with b_4 r_i times the integral reference class just constructed, since their rational classes agree and the integral H^1 is torsion-free. Alternatively one can clear all the fixed rational coefficients first; the same torsion-free argument gives that cleared equality without requiring any new normalization. Thus the reference comparison is integral on the characteristic-zero lisse coefficient diagram even at p=k+1, beyond the good p>k+2 criterion used in RA175. Its finite reductions and the cocycle for the reference are actual integral classes, not an equality of independently selected scalar residues. This result pertains to the algebraic parameter torus; an arbitrary *specialized local* H^1 can have torsion and is not declared torsion-free by this argument. RA179 factors the lisse diagram, including its already specified coherences, but does not lift this equality or the compatible row sums to the unknown original raw mixed-characteristic integral support. The missing integral mapping-complex comparison of RA191 remains necessary.

## Publication refresh

CP080/AKS36 and C35/AP176–177 show that the full compatible saturated moment constructed here still faces the actual mixed weighted-cup descent obstruction and the total Cartier support lift. The ambient supported bypass of AP177 should be tested with the exact row-mixing and reference formulas above, but is not automatically a comparison of the two original integral marked cup homotopies. Credit C35 at 85d873ac6e1dc6349d60b63c11519a6575ab4694.
