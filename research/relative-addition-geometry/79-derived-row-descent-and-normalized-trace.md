# RA191 — Descendability of the literal derived row, and its normalized-trace obstruction

E-034 / CP-E26. Use RA187 on the actual p=5,k=4 charts of C34/AP171–172 (AT-1, x=215/96), with their unmodified endpoints of half-depths 1,5,2 and actual units. The following ordinary derived-algebra result does not replace the noncompleted supported prismatic coefficient by a coherent module. Credit A232/A236 for the coherent conductor and the compatible source-ideal and semilinear maps, AP164–166 for the normalized ordinary monic trace.

## 1. The entire ordinary derived overlap does give descent, with a nonuniform nilpotence exponent

Use the actual p-flat root atlas B (including its square-zero relative base and the finite syntomic coefficient splitting chart if needed), M=5^n, b=r^(dl) with d the actual endpoint half-depth, l>0 the row index, and a=epsilon u^l. Thus

    C=B[Z]/(Z^M-b^M a), D=B[V]/(V^M-a), Z=bV.

Here b is regular and a is a unit. Put I=fib(C->D) in the derived category of C-modules, and i:I->C. The exact conductor of RA187 is c=b^(M-1); multiplication by c on D gives a C-linear map to C with composite c on C. Thus c i=0, with the homotopy supplied by the defining fiber triangle.

There is a quantitative descendability result:

    M <= exp_D(C) <= M(M-1)+1.                         (191.1)

The exponent means the minimum N for which i^(tensor N):I^(tensor^L N)->C is null; this is the nilpotence exponent of Mathew, Examples of descent up to nilpotence, Definition 2.28 and Proposition 2.32, arXiv:1701.01528, pp.8–9. The lower bound holds on a positive-contact chart where B/b is nonzero.

Proof: b is regular on C and D, because both are B-free. Derived reduction modulo b gives the ordinary rings

    C0=(B/b)[Z]/Z^M, D0=(B/b)[V]/(V^M-a),

and the unit map factors through C0/(Z)=B/b. Its last arrow has the B/b-linear retraction extracting the constant coefficient in the V basis. This is C0-linear via the quotient. Therefore the fiber map after reduction factors through the actual nilpotent ideal (Z) (the fiber of C0->B/b); the additional shifted summand from the split inclusion D0 has zero map to C0. The M-fold tensor of this fiber map is zero: multiplication of M members of (Z) is zero, and the derived multiplication to the discrete target is determined by the ordinary multiplication on H^0 of the connective derived tensor product. For N<M it is not zero, since the summand (Z) in the fiber already has nonzero ordinary N-fold product Z^N. Hence the lower bound in (191.1).

By the target triangle C --b--> C -> C0 and the tensor/base-change adjunction, i^(tensor M) factors in the derived category as b times a map I^(tensor M)->C. Take M-1 copies of this factorization and tensor with one more i. Since b^(M-1)i=0, the resulting tensor power is null, proving the upper bound. This argument produces a bound even when the ordinary derived nerve has infinite nonzero Tor, as in RA187.

By Mathew's Proposition 2.26 and Theorem 2.41 (pp.7,10; actual PDF theorem checked), D is a descendable algebra in Mod(C). The *full derived Amitsur diagram*, with terms D^(tensor_C^L q), recovers Mod(C) as its symmetric monoidal limit, and the augmented cobar complex of any C-module complex is universally quickly convergent to that complex. The conclusion and upper bound survive arbitrary derived base change. In particular with E=C[W]/(W^M-(1-Z)) and F=D[W]/(W^M-(1-bV)), the actual second-root comparison of AP172 is that base change, since E is finite free over C. It holds with the old actual supported ideal complexes, not with their reductions substituted for them. The algebra comparison is canonical for every actual row/base-change diagram; if given coherent morphisms of coefficient complexes and their cup homotopies on that derived Amitsur diagram, descent recovers the corresponding morphisms and homotopies of the descended complexes. At M=5 and 25 the bounds are [5,21] and [25,601]. They are not an assertion that the totalization equals a fixed finite partial totalization, or that its cost has a uniform bound as M grows.

### Exact failure of underived equalizer descent

In contrast the ordinary equalizer of the two maps D -> D tensor_C D is B+bD inside D. Indeed the overlap is D[g]/(g^M-1,b(g-1)), g=V_second/V_first. As D-module it has the constant summand and the augmentation ideal of the group algebra over D/b. The difference for sum v_j V^j is sum_(j>0) v_j V^j(g^j-1). The elements g^j-1, j=1,...,M-1, form a basis for that augmentation ideal; V is a unit. Vanishing is equivalent to v_j in bB (use B-free basis of D). Meanwhile membership in C requires v_j in b^j B. In particular the ordinary equalizer contains b V^2, which for M>2 and b nonunit need not belong to C. Its extra quotient over C has exact B-module factors bB/b^j B, j=2,...,M-1. In normalized uniformizer-r lengths this is dl(M-1)(M-2)/2, before multiplying by any actual finite flat splitting rank. The same calculation for E->F follows by the common W basis or flat base change. This gives another precise reason not to apply ordinary equalizer descent to the weight section or its product.

## 2. Normalized trace at the coherent augmentation forces the conductor

Let s be a scalar in B. Suppose a C-linear map sigma:D->C is required to satisfy

    Tr_C/B sigma = s Tr_D/B.                           (191.2)

Then it exists if and only if s in b^(M-1)B, and must be multiplication by s inside the common localization. In fact C[1/b]=D[1/b], so a C-linear map becomes multiplication by an element of this algebra. After also inverting 5, its trace pairing is perfect, since the monic unit-root polynomial is finite etale in that localization. Equation (191.2) forces the element to be s. The p-flatness and b-regularity hypotheses imply that this equality holds on the original map. The conductor computation then gives the assertion. Conversely multiplication by s has the required trace. This works unchanged on the two-root comparison E->F: after localization the second root is a unit and is finite etale after p inversion, and F has the same exact conductor b^(M-1)F in E (AP172). For the actual Cartier ideal fC and its full pullback fD one may divide the two ideal modules by the regular element f, not divide the support ring by f as a unit. The same necessary factor applies to a normalized reverse on those ideal modules with condition (191.2) in their trivializations.

On the base root atlas, the least power 5^e that can satisfy (191.2) is

    e=ceil(dl(M-1)/M).

Thus for l=1 the three actual endpoint exponents are (1,4,2) at M=5 and (1,5,2) at M=25. This is not a degree-one Galois carrying bound; it is an exact bound on this trace-compatible coherent augmentation. The formula includes the differing endpoint contact orders.

The ordinary scalar monic trace of AP164–165, on the verified flat relative-prism tests where its scalar raw evaluation exists, has the algebra trace as its coherent degree-zero augmentation. To see the normalization, work on the universal monic power chart first. Unit-coordinate invariance includes multiplication by roots of unity after a flat cyclotomic base extension. In characteristic zero this kills the positive power-basis coordinates of a trace functional invariant under that action, and its value on 1 is M by the normalized degree. On the p-flat universal coherent modules the result then holds integrally; the actual flat test pullbacks preserve the scalar trace. This is also the elementary monic formula Tr=M times the constant power-basis coefficient. Thus a proposed higher projection-formula comparison that at this augmentation supplies the C-linear reverse and preserves the scalar trace *unscaled* is impossible. The same test applies with a genuinely nonzero scalar s; it is stronger than simply asking for an inverse to the inclusion. It does not exclude other weighted cohomological comparisons that have no such coherent reverse, use a different coefficient or factor through a genuinely supported derived mapping spectrum.

## 3. Precisely what is still required on the original supported coefficient

The descendability theorem applies to ordinary C-linear complexes and all of their derived base changes. It does not identify the original raw noncompleted FW–Nygaard mapping complexes with such complexes on this derived nerve. In particular the absolute prismatic coefficient has a prism base, a Frobenius twist, filtration, source ideal and compatible two endpoint maps. One must construct the actual base-change comparison for its mapping complexes on D^(tensor_C^L q), and coherent restrictions of the two given marked cup homotopies on that whole diagram. Neither the saturated log coefficient nor the coherent augmentation determines these data. RA187's infinite Tor and AP172's relative exterior terms remain genuine. AP170's raw Kummer class can be nontrivial even when the saturated tail is null. Descendability is not a proof of equality of those classes.

We rechecked Kipp, A six-functor formalism for syntomic cohomology, arXiv:2608.15744v1 HTML, Definition 1.1.6(f) and Theorem 4.1.3(C), against the earlier dissertation input. The weak properness/prim base-change statements support the specified proper scalar trace constructions and their pullbacks; they do not give unconditional purity orientations after arbitrary nonflat base change. In using E24/RA183 one must retain the AP164–165 stated scalar evaluation and proper projection formula hypotheses; no new nonflat exceptional-pullback orientation is inferred. This scope clarification is not an invalidation of the established strict scalar trace or of the derived ordinary descent theorem. The actual original supported weighted-product comparison on the literal nerve, both native Frobenius maps and the two integral marked cups remain open.

Sources checked: Mathew, arXiv:1701.01528, Proposition 2.26, Definition 2.28, Proposition 2.32 and Theorem 2.41 (text and pp.8–9 page images); Kipp, arXiv:2608.15744v1, HTML §§1.1,4.1 and the pinned AP164/165 scalar comparison. The exact argument above is independent of general finite-surjective descendability bounds. No raw prismatic stack computation or independent review is claimed.

## Publication refresh: CP080 and C35

Main CP080 adb70887a6a3c0533b3d169d1b91439bb3ed592a, AKS36 and E-035, and C35 85d873ac6e1dc6349d60b63c11519a6575ab4694 have now been read at the checkpoint interfaces. AKS36 gives the coherent conductor-square pullback and the simultaneous two-cup residue criterion, conditional on actual derived base change of the mapping complexes. The Amitsur nilpotence bound (191.1) is a complementary ordinary module statement, not an unconditional excision theorem for those mapping complexes. C35/AP176 proves an actual nonzero ordinary weighted-cup overlap obstruction at M=5,25 via the mixed Bockstein; we credit this stronger negative result, rather than suggesting the saturated weight product already has the required coherent descent data. AP177's ambient ordinary supported blowup transfer is the constructive alternative. The remaining lift is from that supported map to the actual total Cartier/log theta support, in the single simultaneous marked homotopy fiber with the two original endpoint arrows, actual conductor factors and original cup homotopies. No such lift is asserted here.
