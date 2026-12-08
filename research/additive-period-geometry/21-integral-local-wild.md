# AP39–AP40 — Local integral class lattices and the marked wild model

> **CP-C11 structural audit:** AP47 checks the algebra, normalization and Hodge-frame correction but does not independently certify the precise Tsuji/Faltings comparison-ring identification used in AP38's vertical log-PD stalk map. For acceptance purposes the higher actual bad-point filtered formulas (and AP39's application of them) retain that explicit dependency. See [CP-C11](../../checkpoints/F0-5c-C11-higher-boundary-detector.md). The older statements below record the C10 proof argument; this is a source-verification qualification, not a counterexample.

**Scope:** C-003; AP38 closes the rational specialization problem at active Tate primes, with its frame correction. The following strengthens two distinct integral parts. Neither part identifies the full higher Eisenstein extension on the original potentially good dyadic model with the evaluated GT22 lattices.

## AP39. Uniform two-sided comparison at a fixed Tate prime

Fix p and k, and use the actual integral coefficient \(T_\alpha=\operatorname{Sym}^k H_\alpha(1)\), where \(H_\alpha\) is the Kummer extension parametrized by \(\alpha\in\mathbb Z_p^m\) as in AP25c (over \(\mathbb Q_p\)). Put \(\Lambda_\alpha=\operatorname{im}(H^1(\mathbb Q_p,T_\alpha)\to H^1(\mathbb Q_p,T_\alpha[1/p]))\). With the same Frobenius eigenframe, let \(P_\alpha\) be the actual rational parameter map to \(\mathbb Q_p^{k+2}\), whose coordinates are the top monodromy coefficient and the k+1 filtered splitting coordinates. Then there exists an integer \(C(p,k)\ge0\), independent of \(\alpha\), such that
\[
 p^{C(p,k)}\mathbb Z_p^{k+2}\ \subseteq\
 P_\alpha(\Lambda_\alpha)\ \subseteq\
 p^{-C(p,k)}\mathbb Z_p^{k+2}.
\tag{39.1}
\]
This is a non-effective fixed-prime-and-weight constant, not an effective all-prime bound.

**Proof.** AP25c constructs polynomial continuous cocycle lifts of fixed bases of the graded character cohomologies \(H^1(\mathbb Q_p,\mathbb Q_p(j+1))\), \(0\le j\le k\), in the descending Kummer filtration. They form a basis, not just a generating family: the exact sequence at each step is short exact on \(H^1\), since the graded quotient has zero \(H^0\) and all deeper graded pieces have zero \(H^2\) by local Tate duality. There are k+2 vectors (two from j=0, one from every other j). The cochains are uniformly bounded on the compact parameter set times the compact Galois group. Hence a single fixed power \(p^A\) makes every basis cocycle integral simultaneously for all \(\alpha\).

AP25c's interpolation argument shows that the filtered coordinates of these basis cocycles are polynomials in \(\alpha\); the top monodromy coordinate is the projected Kummer valuation and is constant for each lowest-coordinate lift. AP22a's dimension argument applies to every \(\alpha\), including zero (as explained in AP25c): the negative filtration indices and slopes give the parameter isomorphism by semistable extension classification, and local Tate duality and the Euler characteristic identify its dimension with that of all rational extensions. Thus the square parameter matrix \(M(\alpha)\) of the polynomial basis is invertible at every \(\alpha\). Its inverse is continuous on the compact parameter set, so its entries have a uniform lower valuation bound, say \(-B\). For any vector in \(p^{A+B}\mathbb Z_p^{k+2}\), its coefficients in the polynomial basis are in \(p^A\mathbb Z_p\); it therefore comes from an integral cocycle. This proves the first inclusion. AP25c's uniform forward bound and integral Kummer valuation give the second inclusion after enlarging C. No exactness of an integral period functor outside its range is needed. ∎

**Application to the actual collision classes.** Let \(\xi\) be the moving-pair difference with AP29 normalization at an active Tate completion, \(d'=v_p(t)>0\), \(q=t^2\). Its monodromy parameter is zero. By AP38, all its filtered eigenframe coordinates belong to
\[
 p^{d'+v_p(u_k)-B_{p,k}}\mathbb Z_p .
\]
Thus, in rational cohomology,
\[
 \boxed{\xi\in p^{d'+v_p(u_k)-B_{p,k}-C(p,k)}\Lambda_q.}
\tag{39.2}
\]
Negative exponents mean fractional lattices. This upgrades AP34b's logarithmic-in-depth actual integral divisibility to linear-in-depth at fixed p,k, with a bounded loss. It holds at active 2, using the even-weight identification of GT7. There is also a necessary correction in the other direction. If \(\xi\in p^r\Lambda_q\), its projected Kummer class has valuation zero and logarithm in \(p^r\log_p(\mathbb Z_p^\times)\). Since the latter unit logarithm lattice is \(p\mathbb Z_p\) for odd p and \(4\mathbb Z_2\) for p=2, AP29 gives
\[
 r\le d'+v_p(u_k)-a_p,\qquad
 a_p=1\ (p\ne2),\quad a_2=2.
\tag{39.3}
\]
In particular at primes where \(u_k\) is a unit the literal division by the whole collision parameter is not integral, even in this local cohomology quotient. A reduced-support correction is necessary. For each fixed finite set of primes, the costs C can be absorbed at a sufficiently slow increasing weight cutoff, as in AP25d. This does not prove a uniform estimate for the sum of C over all active primes, or identify integral geometric logarithmic/prismatic lattices.

## AP40. Marked wild geometry and the actual degree-one logarithmic comparison

Main advanced to CP-048/GT23 during this calculation. Its bound on actual marked pluriform lattices is used at the stated scope; the total-contact refinement below improves that bound, and the degree-one argument concerns hypercohomology, not just Hodge forms.

Suppose reduction at 2 is potentially good. Use the actual good-reduction field \(L=\mathbb Q_2(E[3])\) of GT22, with ring B, ramification e dividing 24, Galois group G of order dividing 48. Let \(\mathcal E/B\) be the smooth proper elliptic scheme and mark the four sections \(O,T_1,T_2,T_3\) of full rational 2-torsion. AP37 constructed a G-equivariant sequence of smooth-special-fiber-center blowups separating these sections into the smooth locus of a reduced nodal model \(\mathcal X\).

There is a sharper bound on its complexity. In the formal group at O, the series [2](z) modulo the residue field has leading order \(2^{h_F}\), where the height \(h_F\) is one or two for good ordinary or supersingular elliptic reduction. Weierstrass preparation over the complete DVR expresses [2](z) as a distinguished polynomial times a unit. Its roots are exactly the formal 2-torsion points, all in L and simple on the generic fiber. The root at zero has derivative coefficient 2 in [2](z); consequently the sum of integer valuations of the other formal roots is e. Nonformal 2-torsion has zero contact with O. Translation gives the same contact for each difference, and each nonzero difference occurs exactly twice among unordered pairs of the four sections. The total pairwise contact is therefore exactly \(2e\). Each blowup at a common smooth point decreases this nonnegative integer by at least one, and AP37's local coordinates show that it leaves the marked sections transverse to the reduced fiber in its smooth locus. Thus at most \(2e\le48\) centers suffice, equivariantly. This argument uses no choice of Weierstrass coordinates on the original bad model.

**Sharpening GT23.** For its raw and separated m-pluriform lattices, the preceding contact identity gives
\[
 2^m L_m^{\rm raw}\subseteq L_m^{\rm sep}\subseteq L_m^{\rm raw}.
\tag{40.0}
\]
Indeed the correction coefficient on an exceptional component, in the relative log dualizing blowup formula of GT23, is \(t-1\) if t sections pass through the center, plus the correction coefficient on its unique parent vertical component. Every center is smooth on the reduced vertical fiber, so there is exactly one such component. Choose a marked section through that center. It passed through all ancestor centers on this path, and each summand \(t-1\) counts one unit of contact with each other section still meeting it. The sum of that section's three original contact depths is e, by the formal-group product calculation above. The cumulative correction on any exceptional component is thus at most e (and for m-pluriforms at most me). Multiplication by \(2^m\) makes the raw pullback regular along every component. The reverse inclusion is GT23's extension across the codimension-two blowup centers. The bounds descend to G-invariants as in GT23. This improves the loss \(3m\log2\) there to \(m\log2\); it still concerns the specified pluriform lattices, not the full higher extension.

Here is an actual logarithmic cohomology lattice on this marked geometry. Write D for the four disjoint horizontal markings and use the vertical divisorial log structures on \(\mathcal X\) and Spec B. Its relative log differential with only the vertical boundary is the relative dualizing line \(\omega_{\mathcal X/B}\) (at a node with equation xy=uniformizer, generated by dlog x=-dlog y). Including D gives \(\omega_{\mathcal X/B}(D)\). Let
\[
 F=H^1_{\rm dR}(\mathcal E/B),\qquad
 H=\mathbb H^1(\mathcal X,[\mathcal O\longrightarrow\omega_{\mathcal X/B}(D)]).
\]
We have an equivariant integral exact sequence
\[
 0\longrightarrow F\longrightarrow H
 \xrightarrow{\operatorname{res}} B^3\longrightarrow0.
\tag{40.1}
\]
Indeed the pure log de Rham complex is unchanged in derived global sections by each blowup: \(Rf_*\mathcal O=\mathcal O\) and \(Rf_*\omega'=\omega\), using \(\omega'=f^*\omega(E_{\rm exc})\) and the restriction \(\mathcal O(E_{\rm exc})|_{E_{\rm exc}}=\mathcal O_{\mathbb P^1}(-1)\). The pullback map is the canonical one, as seen generically and by torsion-freeness. The smooth proper elliptic complex has free H^1 and H^2, the latter rank one by the trace. The residue sequence of complexes has quotient the direct sum of the four section rings B placed in degree one. Its connecting map to pure H^2 is summation, by the characteristic-zero residue theorem and equality of the integral maps into a free lattice. Its kernel is freely generated by the three differences of Ti and O, giving (40.1).

**Explicit splitting and bounded comparison.** Let \(f_i=x_E-x_E(T_i)\), using the original rational Legendre Weierstrass x-coordinate on the elliptic fiber (not the base parameter). Its divisor on the generic elliptic curve is \(2(T_i-O)\). On the regular model \(\mathcal X\) its divisor is supported on the horizontal and vertical normal-crossing boundary. At every point it is a unit times powers of the local boundary equations (regular local rings are factorial); hence \(d\log f_i\) is an integral relative log form. Its residues are exactly twice the ith difference. The rational section \(s:B^3\otimes L\to H\otimes L\) given by \(\frac12[d\log f_i]\) is G-equivariant and respects the Hodge filtration on the residue summands. In this fixed rational splitting put \(H_0=F\oplus s(B^3)\). Then
\[
 2H_0\subseteq H\subseteq\tfrac12 H_0 .
\tag{40.2}
\]
The lower inclusion follows from the actual forms. For the upper inclusion subtract \(2s(\operatorname{res}h)\) from \(2h\), leaving an element of F. The comparison costs at most log 2 in each direction in normalized valuations. These inclusions restrict to saturated filtration pieces, and give the same bounds on the corresponding quotient lattices.

There is the parallel actual geometric étale sequence for the punctured generic curve, after twisting by (1), with residue quotient \(\mathbb Z_2^3\) and pure lattice \(H^1_{\acute et}(E_{\bar L},\mathbb Z_2(1))\). The classes \(\kappa(f_i)\) give twice the primitive residues by the Kummer residue sequence; the same proof sandwiches this étale lattice between 2 and 1/2 times its rationally split pure-plus-residue lattice. The rational comparison on the split residue summand is the usual Kummer dlog map. Thus the two geometric marked degree-one lattices have independently bounded corrections relative to their respective actual pure realizations and split Tate summands. We do not assert an integral comparison between arbitrary unshifted and Frobenius-pullback period lattices of the pure part.

Taking G-invariants in (40.2) yields exactly the same two-sided factor 2 between the specified invariant geometric lattice and \(F^G\oplus s(\mathbb Z_2^3)\). The GT21–22 different/trace bounds apply to these actual free equivariant modules and their saturated filtrations. One can also view the construction as relative log geometry on the quotient stack of the marked model over the quotient of Spec B by G; the derived invariant log complex has rational H^1 equal to the invariant H^1, and its integral H^1 image has cokernel killed by \(|G|\) by the low-degree group-cohomology spectral sequence. This supplies bounded equivariant descent at degree one without asserting ordinary crystalline descent on the original bad scheme.

**Limit.** These are the marked degree-one lattices and their explicit Kummer splittings. They are not the full higher elliptic Eisenstein extension on the original model. The relative logarithm-sheaf torsor, higher extension operations and their geometric integral comparison must still be constructed and identified with the GT22 higher invariant lattices. In particular symmetric powers of (40.1) alone do not accomplish that identification. Neither (39.1) nor (40.2) removes AP36's ideal Frobenius modification or proves the desired all-place arithmetic comparison.

**Dependencies:** AP22a, AP25c, AP29, AP37, AP38, GT21–22; local Tate duality, formal group height and Weierstrass preparation for elliptic curves with good reduction, the ordinary residue sequences for marked curves. The new arguments are the compactness inverse bound, the exact total contact calculation, and the explicit rational splittings of the actual marked integral lattices. No new period comparison theorem for the higher wild model is invoked. Independent review pending.
