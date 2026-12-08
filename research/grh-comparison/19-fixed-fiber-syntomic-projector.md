# CP-051 / GT26–27 — Fixed-fiber higher coefficient syntomic lattice via an integral projector

**Track:** D/main, F0.5c. **Status:** bounded comparison for arbitrary integral higher coefficient classes on a fixed good elliptic model over a bounded local field; this is a scalar logarithmic syntomic construction with an actual degree-one tensor projector. It neither supplies the full horizontal polylogarithm coefficient sheaf on the original bad model nor identifies the historical vertical comparison of AP47. No AP4 or independent global determinant bound.

**Late interface.** A22/A115–116 proves a stronger exact integral ordinary-syntomic lift and coherent trace for the *particular complete theta moments* using residue cancellation on normalized division factors. The argument below was developed as an independent bounded-lift route, and is retained for its application to arbitrary integral fixed-fiber coefficient classes and its direct projector using only pullbacks. These are different integral syntomic models; no identification of their lattices without the comparison loss is made. A22's nonnormal original-model and higher relative filtered comparison gaps remain.

## GT26. Uniform-in-level scalar logarithmic syntomic comparison

Fix a finite extension \(K/\mathbb Q_p\) with integer ring \(B\), a smooth proper elliptic scheme \(\mathcal E/B\), and \(k\ge1\). Take the actual product \(Y=(\mathcal E^\vee)^k\) with vertical log structure from the closed point and \(r=k+1\). Put \(Y_K=Y\times_B K\). It is proper smooth over \(B\), in particular semistable log-smooth, and the generic log structure is trivial. Use the logarithmic Fontaine–Messing complexes \(\mathcal S_n(r)\) on the special fiber and their continuous cohomology in Colmez–Nizioł, *Syntomic complexes and p-adic nearby cycles*, 29 May 2016 manuscript, §§5.1.1–5.1.3, Theorems 1.1(ii) and 5.4(ii) (source: https://webusers.imj-prg.fr/~pierre.colmez/logvanishing3.pdf). The source's nearby-cycle target uses \(\mathbb Z_p(r)'=p^{-a(r)}\mathbb Z_p(r)\), \(0\le a(r)\le\lfloor r/(p-1)\rfloor\) in its indicated divided-Tate convention. We normalize its map to the unprimed target by multiplication by \(p^{a(r)}\), using the isomorphism of these two indicated integral lattices, not identifying their generators rationally. The rational scale relative to the original period map is therefore kept explicit.

The theorem bounds the kernel and cokernel of each period-map cohomology sheaf through degree \(r\) by \(p^N\), with \(N\) independent of \(n\) and of the semistable model. It suffices to take the conservative dependence \(N=N(K,p,r,k)\); in particular a bound can be fixed for fixed \(K,k\). We checked the sheaf truncation and the divided-Tate normalization in the source. Here is an explicit passage from that statement to the needed **global arithmetic** cohomology map, without assuming that a finite-level lift can be chosen compatibly.

Truncate both complexes at degree \(r\). The cohomology sheaves of the cone are in degrees \([-1,r]\), and each is annihilated by \(p^{2N}\), by the exact cone sequence. Hypercohomology in any degree is then annihilated by \(p^{2N(r+2)}\), using the finite filtration from the cohomology-sheaf spectral sequence. Proper base change for the structural map of \(Y\) to the henselian trait, followed by arithmetic descent from its geometric closed point, identifies the global nearby-cycle complex \(R\Gamma(Y_0,i^*Rj_*\mathbb Z/p^n(r)')\) with \(R\Gamma(Y_K,\mathbb Z/p^n(r)')\). In fact after the proper pushforward this is the corresponding assertion for a henselian trait, computed on the strict henselization and then by its residue-field Galois cohomology. Truncation does not change the required cohomology through degree \(r\), since global sections are left t-exact.

Pass to the countable derived inverse limit of the actual compatible coefficient complexes. The Milnor exact sequence (limit and first derived limit) applied to their cones gives the conservative bound
\[
 C=4N(r+2)
\]
for the exponent annihilating the kernels and cokernels of the completed global maps through degree \(r\). Indeed the groups of the finite-level cones are uniformly killed by \(p^{2N(r+2)}\); the same is true of their limits and first derived limits, and an extension of these groups is killed by the square of that power. This argument does not require the Mittag–Leffler condition for the integral syntomic groups. Comparison of the full and truncated complexes after the inverse limit still gives the same cohomology through degree \(r\), by the Milnor sequence in degrees \(i\) and \(i-1\). In particular the normalized actual period map
\[
 \beta:H^r_{\rm logsyn}(Y,\mathbb Z_p(r))
 \longrightarrow H^r_{\acute et}(Y_K,\mathbb Z_p(r))
 \tag{GT26.1}
\]
is an isomorphism after inverting \(p\), and its integral image contains \(p^C\) times the target. Here the source notation denotes exactly the above Fontaine–Messing completed scalar log-syntomic cohomology; it is not an assertion that this is the ordinary syntomic lattice of Bhatt–Mathew.

## GT27. Integral multiple of an actual tensor-degree-one symmetric projector

Write \(H=H^1_{\acute et}(\mathcal E^\vee_{\overline K},\mathbb Z_p)(1)=T_p(\mathcal E_K)\), via the Picard identification for the dual elliptic curve. First work on the generic etale complexes. For one elliptic factor, the constant inclusion and restriction to the origin give a splitting of degree zero; the origin Gysin and proper trace give a splitting of degree two. The cross terms vanish: in one direction by the negative-degree trace of constants, in the other by the self-intersection formula and the triviality of the normal line over the field \(K\). The complementary derived summand is concentrated in degree one, hence is the degree-one Galois module shifted by one. These are integral maps of the derived Galois complexes. By Künneth, the degree-one summand in every factor of \(Y_K\) gives the actual direct summand
\[
 H^1(K,H^{\otimes k}(1))\subset H^{k+1}_{\acute et}(Y_K,\mathbb Z_p(k+1)).
 \tag{GT27.1}
\]
The same argument works at finite coefficient levels. In particular no splitting of a Hochschild–Serre spectral sequence by assertion is needed.

There is also a simple rational projector built from *pullbacks*, suitable for the integral scalar log-syntomic complexes. For the \(i\)-th factor, let \(f_i\) act by multiplication by \(2\) there. On the above etale derived splitting the action is by \(1,2,4\): the origin and trace splittings commute with pullback, using the degree of the isogeny for the trace, and the divisor \([2]^*(O)\) is linearly equivalent to \(4(O)\), since the sum of all two-torsion points is zero. On the degree-one complementary summand the action is multiplication by \(2\). Consequently
\[
 P_1^{(i)}=\frac{(f_i^*-1)(f_i^*-4)}{-2}
\]
is the degree-one projector. The sign-corrected symmetric projector after taking degree one in every factor is \(P_{\rm sym}=(1/k!)\sum_{\sigma\in S_k}{\rm sgn}(\sigma)\sigma^*\); the sign corrects the permutation sign for odd cohomological degrees. Set
\[
 P=P_{\rm sym}\prod_i P_1^{(i)},\qquad M_k=2^k k!.
\]
The comparison (GT26.1) is functorial for these maps on the actual smooth product. It follows that \(P\) is a rational projector on the stable-degree scalar log-syntomic cohomology, and \(M_kP\) is induced by an actual integral operator on the completed integral cohomology and at each finite coefficient level. In particular we need neither an asserted integral log-syntomic Gysin for the division scheme nor an independently chosen higher filtered projector on that scheme.

Define \(\Sigma_{K,k}\) to be the intersection of the rational \(P\)-image with the rational image of the completed integral scalar log-syntomic cohomology. The normalized rational period map followed by (GT27.1)'s integral tensor projection and the ordinary symmetric-power quotient gives a rational isomorphism
\[
 \beta_P:\Sigma_{K,k}[1/p]\ \simeq\ H^1(K,\operatorname{Sym}^k H(1))[1/p].
\]
In this expression the right side is the rational coefficient cohomology; rational comparison shows that the symmetric projector is the usual symmetric tensor summand, on which the quotient is an isomorphism. Let \(\Lambda_{K,k}\) be the actual rational image of integral Galois \(H^1(K,\operatorname{Sym}^k H(1))\). Then
\[
 p^{C+v_p(2^k(k!)^2)}\Lambda_{K,k}
 \ \subseteq\ \beta_P(\Sigma_{K,k})
 \ \subseteq\ \Lambda_{K,k}.
 \tag{GT27.2}
\]
For the upper bound use the actual integral generic period map and integral projection and quotient on the etale side. For the lower bound take any integral coefficient class \(c\); apply the integral sum symmetrization \(\operatorname{Sym}^k H\to H^{\otimes k}\) (composition with the quotient is multiplication by \(k!\)), then (GT27.1), obtaining an integral class \(I(c)\). Lift \(p^C I(c)\) by (GT26.1) and apply \(M_kP\). The result is a genuine integral scalar log-syntomic class in the rational projected summand, and its coefficient image is \(M_k p^C k!c\). This proves the claimed lattice sandwich, and also the finiteness of the rational-image lattice \(\Sigma_{K,k}\). The argument lifts a completed class, so all of its finite coefficient reductions are compatible. It does not assert a canonical choice of the integral preimage or an exact integral symmetric invariants/coinvariants identification at \(p=2\).

In particular a fixed multiple of the **complete** higher actual theta-moment class over the fixed good field is in this projected scalar log-syntomic lattice, not just its unit summand. It is not necessary to bound the discriminants or take divided traces of growing division fields for this fixed-fiber bounded-lift statement. A22/A115–116's exact coherent ordinary-syntomic transfer on normalized factors, with its own integral stable-degree projector, is stronger for those particular moments; (GT27.2) applies to arbitrary integral coefficient classes. No claim is made that the ordinary and logarithmic integral models coincide without loss. Our rational coefficient projection is not a full higher relative geometric filtration.

### Bounded original-base invariant comparison at potentially good \(2\)

For \(L=\mathbb Q_2(E[3])\) in the potentially good case, the bounded good-field construction of AP51c/GT25 gives \([L:\mathbb Q_2]\mid48\), with ramification index dividing \(24\). The good elliptic model and the above multiplication/permutation operations carry the natural semilinear action of \(G=\operatorname{Gal}(L/\mathbb Q_2)\); the normalized comparison is functorial. Choose a uniform \(C(k)\) in GT26 for these bounded-degree local fields (there are finitely many local field types of each bounded degree, or use the ramification-index form of Theorem 1.1(ii)). Taking invariants and using restriction-corestriction on actual integral coefficient classes gives the following specified original-base invariant lattice comparison:
\[
 2^{C(k)+k+2v_2(k!)}\operatorname{res}\Lambda_{\mathbb Q_2,k}
 \subseteq \beta_P(\Sigma_{L,k}^{G})
 \subseteq 2^{-4}\operatorname{res}\Lambda_{\mathbb Q_2,k}.
\]
Indeed rational restriction identifies the original-base group with the invariant group by inflation-restriction/averaging; an integral class over \(L\) whose rational image is invariant becomes a restricted original integral class after multiplication by \([L:\mathbb Q_2]\). Invariants of the rational-image lattice need not be represented by invariant integral cochains; if an invariant integral cohomology representative is required, sum over \(G\) and pay at most an additional factor \(2^4\). This is an invariant construction using the actual good-field product, not an ordinary crystalline or full log-prismatic descent statement on the original bad scheme.

**Bounds and unresolved comparison.** The constants from the general comparison theorem are not evaluated here and are only asserted uniform for fixed weight over bounded fields. No bound at the existing growing cutoff is inferred. The \(\mathbb Z_p(r)'\) normalization of the period map retains the indicated extra rational scale relative to an unnormalized realization. The method establishes a higher scalar-syntomic lattice of actual fixed-fiber classes and a bounded coefficient extraction. It does not compute the explicit horizontal realization, its original-model integral filtered coefficient lattice, or its real norm. In particular an integral lift into any target admitting a bounded extraction to the original unscaled integral full class still meets CB30's obstruction at the square-numerator selected cusp; changing the cohomology theory alone cannot remove that carrying cost.

## Source and A22 audit interface

The comparison source for GT26–27 is the specified Colmez–Nizioł manuscript, Theorems 1.1(ii), 5.4(ii), §§5.1.1–5.1.3, checked against the printed pages and figures of the PDF. In A22/A115–116, the decisive alternative exact theta lift uses Sato, *p-adic étale Tate twists and arithmetic duality*, Ann. Sci. ENS 40 (2007), 519–588, arXiv:math/0610426, Lemma 1.3.1, triangle (1.3.3), Definition 4.2.4, Theorem 3.4.2, Theorem 1.1.2(T7) and Theorem 7.1.1; Bhatt–Mathew, *Syntomic complexes and p-adic étale Tate twists*, Forum Math. Pi 11 (2023), e1, Theorem 5.8. The relevant comparison and residue/trace hypotheses have been checked. In total degree equal to twist the residue triangle gives an injection and the residue-kernel criterion. The normalized division factors are smooth over their own DVRs, with the Sato trace hypotheses over the common base (not smoothness over that common base). The Poincaré trivialization at the specialized origin is the substantive class-specific input that removes the nonunit residue, not an assertion that the scalar theta factor is a unit. Uniqueness by generic restriction then accounts for trace/coefficient compatibility on the actual cohomology groups. This checks the key source interface, not a complete independent review of A22.

Neither the bounded lift here, A22's coherent normalized-good-field transfer, nor E04/RA26–27's retained-parameter nonnormal log construction alone identifies the original higher relative coefficient sheaf and filtered comparison. AP47 remains open. See C13/AP53 for actual vertical annular crystals and AP57 for the independent raw degree-one trace. The tensor/projector arithmetic checks in check_pure_profile_projectors.js do not verify syntomic or Galois comparison theorems.
