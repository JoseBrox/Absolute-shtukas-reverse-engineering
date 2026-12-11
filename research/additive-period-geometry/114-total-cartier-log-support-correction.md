# AP181 — The actual total-Cartier support correction on the ambient blowup

C36 / C-037 (Main CP080 adb70887a6a3c0533b3d169d1b91439bb3ed592a). Pins C35 85d873ac6e1dc6349d60b63c11519a6575ab4694, E26 7e6ff83ca03c718f100e364259b7736fd7bf13e4, A42 adc4c6d2b8c97064f58e08ff07bff316e123d017. Use the actual AP177 blowup, AP125's oriented scalar residue, AP171–172, RA187/191 and AKS36. This is the underlying row comparison on one genuine chart; it does not assert an excision theorem for the higher gauge. E26's entire saturated row mixing (RA192) is retained. The new result locates a precise obstruction to replacing the pullback of the original single Cartier logification by the strict-transform logification, and to an ordinary linear lift of its normalized residue. It is separate from AP176's nonzero mixed weighted cup.

## 1. The actual two equations, including the second unit root

Let B be the actual p-flat AP171 root atlas, with log chart r, r^M=p, M=p^n, b=r^v, v=dl>0, a=eps u^l a unit. The same calculation works after a flat test base change. On the first ambient blowup chart of AP177 the literal old coordinate is Z=bV. Work near the strict transform where V and 1-bV are units. Retain the actual second unit root by using the ambient ring

    A=B[V,V^(-1),W,W^(-1)]/(W^M-(1-bV)),

completed p-adically. The second equation is the actual one; no replacement of its unit by a free parameter is made. The regular strict-transform equation is f=V^M-a and the pullback of the original raw Cartier equation is F=b^M f. The rings A/(f) and A/(F) represent the actual strict and total supports on this chart. The element b is regular on A, and also on A/(f), since near the row these are finite-free monic constructions over the appropriate p-flat base. More explicitly one may start with the monic free W-algebra over B[V,V^-1,(1-bV)^-1]; W is then a unit. Modulo f the same description is finite free over B[V]/(f), since V is a unit and 1-bV has inverse from the convergent geometric series after p-completion. The element f is regular even after reducing the base modulo p^N, by monicity and flatness of the second root algebra (localization and completion on the actual finite p-power tests preserve this statement).

Use the actual base log chart r on B and relative log cotangents over this logged base. In particular b is already a base element, so dlog b vanishes relatively. Give A in turn the single additional log generator F, and the single additional log generator f. Denote the two logifications by A_tot and A_str. There is an actual map from the first chart to the second in the prelog ring direction, sending the additional monoid generator to the sum of the strict generator and Mv times the base generator r. Both charts have free fine saturated monoids; equality of their groupifications in this relative coordinate does not imply equality of the monoids on the locus b=f=0. This is the issue with treating the total Cartier divisor D+M E as the strict divisor D. We take exactly the full pullback F, not a reduced exceptional equation.

## 2. Exact log-cotangent correction

The following computation is in the derived category of A-modules. Write e_t for the relation generator of the additional Cartier equation with its logged coordinate and e_w for the relation W^M-(1-bV). The log cotangent on either chart is represented in degrees -1,0 by free modules of ranks 2,3:

    K_g = [ A e_t + A e_w -> A dV + A dW + A dlog t ],
    e_t -> g'(V) dV - g dlog t,
    e_w -> b dV + M W^(M-1) dW,

where g=F or f, respectively. Proof: adjoin an ordinary variable t with its free log generator to the smooth Laurent-coordinate polynomial presentation over B, then impose t-g and the second-root equation. These equations are a regular sequence (the latter monic before localization, the former linear in t), so the presentation of the log cotangent is the regular-relation complex; the smooth log ambient has precisely the displayed basis. Equivalently use the homotopy pushout from the free log polynomial and the log transitivity formula as in RA187. The calculation does not take derivatives of b or a as variables over B; their genuine absolute/base derivatives belong to the separate base cotangent triangle. The arrow between the two relative complexes is

    degree -1: diag(b^M,1),     degree 0: identity,

because the logified Cartier equation pulls back to b^M(t_str-f), and because dlog t_tot=dlog t_str+Mv dlog r has the same relative form. The other relation and both ordinary variables are unchanged. Thus the comparison is injective term by term and its exact cone is

    cofib(K_F -> K_f) = (A/b^M)[1].

In particular it is nonzero at every positive contact. This is an actual relative log-cotangent correction **after the ambient blowup**, not the earlier ordinary two-root defect of AP172 for C->D, and not RA187's zero relative log cotangent for saturation of the positive root row itself. The chart map here changes the single total Cartier logification.

The corresponding first scalar support residue is equally explicit. The ordinary-to-log cotangent map for a regular equation g has cofiber A/(g) in degree zero: its relative presentation comes from adjoining the logged variable and imposing t-g, after cancellation of the common ordinary cotangent. The natural comparison of these cofibers is reduction A/(F)->A/(f), with the relative dlog frame unchanged. Therefore there is an exact sequence

    0 -> A/(b^M) --times f--> A/(b^M f) -> A/(f) -> 0.

The first term is the full thick exceptional residue on this chart. It is not A/(b). For the AP125 first Hodge–Tate/conjugate residue grade (or its finite Nygaard graded zero after the orientation shift), this is exactly the relative scalar correction, up to the prescribed shift and base twist. This use is restricted to the fixed-perfectoid/flat-chart comparison hypotheses already stated in AP125/RA187; no equivalence of arbitrary raw prismatic gauges with ordinary modules is assumed. The calculation of K itself is unconditional. The base transitivity triangle does not turn a nonzero relative comparison into an isomorphism of absolute comparisons over the same base: its base terms are identical for the two charts.

## 3. Sharp failure of the normalized ordinary residue lift at the required precision

Let A_N=A/p^N, n is the original row precision exponent (we will take N=n), and use the exact finite monic chart, not only its reduced special fiber. Because f is a nonzerodivisor on A_N, every A_N-linear map

    A_N/(f) -> A_N/(b^M f)

is determined by its value at 1, which must belong to

    Ann(f) = b^M A_N/(b^M f).

Indeed f y is in (b^M f) if and only if y is in (b^M), by cancellation of the regular f before passing to the quotient. Restrict its image to A_N/(f): the possible values are exactly b^M A_N/(f). All values in this ideal occur by multiplication by b^M times a chosen lift. Thus a normalized comparison on the **ordinary first residue module**, with composite restriction equal to a specified scalar s times the identity, is possible precisely when the class of s lies in this ideal. In the actual row b^M=p^v, and A/(f) is faithfully flat over the base before reduction (on the nonempty root chart). For s a scalar power p^j, the exact condition at finite precision is j>=min(v,N), with j>=N denoting zero. For an integral A-linear comparison the corresponding condition is j>=v. In particular:
- at M=5 (N=1), for all three endpoint half-depths 1,5,2 and l=1, every such finite residue map is zero;
- at M=25 (N=2), for depth one the possible restrictions are exactly 5 A_2/(f), and for depths 5,2 the maps are zero.

These assertions concern the underived degree-zero cohomology of the actual first residue after computing the regular-chart comparison and then deriving the p^N reduction. The regularity of f and of b on the characteristic-zero charts, and monicity of f modulo p^N, justify the scalar module computation; no regularity of the thick total divisor modulo p is assumed. In particular when b^M=0 mod p^N the derived reduction of the total boundary may have additional cohomology. The above statement applies to its H^0 and is a necessary test for a comparison whose first residue H^0 is linear and has the stipulated composite. It is not an assertion that all maps of the full derived reduced diagram are zero.

This is a sharper obstruction on this blowup chart than the reduced-support vanishing test of AP177: an unscaled, same-oriented A-linear lift of the strict residue into the total residue, with its restriction giving the identity, cannot exist even at these finite precisions. It also distinguishes the normalized ambient Gysin of AP177 from the nonexistent naive log-lift. The statement does not prohibit a pushforward which changes the support map/base, uses non-linear or filtered correction terms, or only matches the original prescribed weighted class after the full trace. In particular we do not infer nonvanishing of the weighted trace from this scalar residue test. The original task is to lift that actual ambient supported map, not to assert the linear inverse just excluded.

## 4. All relative exterior comparison terms and their first surviving test

The finite derived exterior powers of K_g are computed in the ordinary divided-power relation and exterior-form bases. In degree -q+h of wedge^q K, 0<=h<=min(3,q), a basis element has the form

    gamma_j(e_t) gamma_(q-h-j)(e_w) wedge (h distinct ordinary/log forms),

0<=j<=q-h. The map wedge^q K_F -> wedge^q K_f is diagonal with entry b^(Mj) on this basis. This follows by the functorial divided-power formula, without division by q!. Therefore its cone is represented by the degreewise quotient complex: the j=0 terms cancel, and each j>0 term contributes A/(b^(Mj)). The differential is the actual one of K_f induced on the quotient, including the second-root cross term b dV. It is well-defined because the displayed map is a chain map. This exact complex, rather than a signed length of its terms, is the relative correction. It has a term with exponent Mq in the b-uniformizer in degree -q. No assertion about a sharp cohomology annihilator follows from term lengths alone.

There is a decisive closed-point test that also keeps all derived degrees. At p=5, l=1, the three actual endpoint units reduce to 3; take the actual point r=0, V=3, W=1 (or the analogous residue for the negative sign). On the relative complexes at this point the two differentials are zero: M and b vanish, f vanishes, and f'=M V^(M-1) vanishes. The maps of derived exterior powers kill exactly the terms j>0 and are identities on j=0. Hence at each degree -q+h the kernel and cokernel dimensions of the term map are both

    (q-h) binom(3,h)

for 0<=h<=min(3,q), with zero at q=h. Since the complexes have zero differential on this **derived base change of the free complexes**, the comparison cone has these cokernels in that degree and the kernels shifted by one. For example q=1 has a one-dimensional defect in each degree -2,-1; q=2 has dimensions 2,5,3 in degrees -3,-2,-1. This test makes no inference by exchanging reduction with the entire infinite Nygaard completion. It proves that even the finite relative exterior comparison cannot be an equivalence on the original total logification and the strict-transform one. These are additional explicit constraints on a proposed raw supported mapping-complex comparison. The actual mixed Bockstein of AP176 and persistent ordinary Tor of RA187/191 remain, as do the original theta/source ideals and the two independently given marked cup homotopies.

## 5. Scope and next lemma

AP181 isolates a necessary correction of the **original single total logification after AP177's ambient modification**. It is compatible with AKS36's exact ordinary conductor-square criterion: that criterion assumes the genuine mapping complexes have the stated derived base changes, whereas the two different logification diagrams here are not interchangeable. In particular one cannot use RA191's derived descendability of the ordinary row to identify these two scalar log complexes or to transport the strict marked residue with no thick exceptional correction. Keep the actual original log chart in any ambient support lift, or exhibit a map whose connecting morphism accounts for the explicit thick term, the mixed AP176 class, and both original Frobenius/cup homotopies. This note does not construct that lift. RA192's entire saturated row sum is an available input; there is no need to redo it.

The free-log regular-relation and base-change formulas are the same ones of Koshikawa–Yao, *Logarithmic prismatic cohomology II*, Theorem 2.11, Proposition 4.5, used and checked in RA187/AP125; the direct PDF retrieval failed in this session, so no new assertion about a broader site is based on an uninspected theorem. The calculations of the relative complexes, residue homomorphisms and exterior quotient above are direct. AP125's stated fixed-base comparison is an input for the interpretation as a relative prismatic graded test. No numerical prismatic-stack computation, full raw mapping-complex excision or gate promotion.
