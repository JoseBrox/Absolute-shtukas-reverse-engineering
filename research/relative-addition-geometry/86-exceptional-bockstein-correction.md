# RA199 — A trace-specific exceptional Bockstein correction on the actual finite first-bottom sector

**E-037, CP-E27 continuation (AT-18).** Main CP082 a8adec04d058dcc97df31891845b288eeced5bef. Use the actual AP171 coefficient split, AP176 mixed syntomic cup/Bockstein, AP177/AP181 total Cartier support, AKS38–40, C38/AP186–188 at d7b5a1c8e77d223c73793afb0aead2520bb31c1f, and H05/AHE29 at 3185b14c88e6aaf33e7a283df496f46a78d64ef6. This is a **finite corrected homotopy-pullback class on one genuine projected sector**, at enlarged coefficient precision. It neither gives an integral section of the entire residue nor proves excision for the actual higher supported mapping complex. In particular it does not supply the two original marked nullhomotopies.

## 1. The actual component square and exact order of the exceptional unit

Work before adjoining the second root W of the unit 1-Z. On the genuine AP171 five-adic chart, take M=5^n (n=1,2), r^M=5, b=r^v, v=dl>0, the actual half-nome t=5^d u and unit a=eps u^l. Include the same ordinary finite flat coefficient splitting base T_i^M=u_i^2; all these extensions are finite free over the root DVR. We may freeze the relative parameter at the actual marked point for the finite computation. In the actual b-chart of AP177, let R be the p-complete ring B[V^{+/-1}] with 1-bV invertible. Put f=V^M-a and U=1-bV. The ordinary total Cartier, strict and thick exceptional rings are
    T=R/(b^M f), S=R/(f), E=R/(b^M), I=R/(f,b^M).
Since S is free over B, b^M is regular on S, so (f) intersect (b^M)=(b^M f). Thus T=S times_I E, with the full thick exceptional equation and the actual strict Cartier equation. Also the derived intersection S tensor_R^L E is the discrete I, by the two-term resolution and the same regularity. This is the component square on the blowup; it is **not** the ordinary raw-to-ratio derived Amitsur overlap RA187. The latter remains required in comparisons back to the original raw chart.

In E the unit U has a finite p-power multiplicative order. The exact least exponent s with U^(p^s)=1 (for p=5 here, and identically for any odd p in this polynomial chart) is characterized by
    min_(0<=i<=s) { M(s-i)+v p^i } >= Mv.                       (199.1)
Indeed the coefficient of V^j in U^(p^s)-1 has r-order M(s-v_p(j))+vj, by the exact binomial valuation v_p(binomial(p^s,j))=s-v_p(j) for 1<=j<=p^s. At fixed v_p(j)=i this order is least at j=p^i. The distinct V powers do not cancel on this ambient polynomial chart: modulo b^M the coefficient ring is p-torsion and its polynomial power basis is free. The argument still applies after the specified finite flat splitting of the base. Thus the unit U has exact multiplicative order p^s on E. This is **different** from AKS40's exact order M of the Kummer class of U in H^1(mu_M) on the unsplit exceptional chart. The latter is not erased by the finite multiplicative order of U itself.

Let h=max(0,s-n). This is the exact least nonnegative exponent making U^(p^h) an M-torsion section on E by this procedure. In the three actual l=1 rows, ordered root, first Frobenius, second Frobenius, we obtain
    M=5,  v=(1,5,2): s=(1,4,2), h=(0,3,1).
    M=25, v=(1,5,2): s=(2,5,3), h=(0,3,1).
In particular at depth one, U itself is an actual section of mu_M on the full thick exceptional ring, not only on its reduced quotient. There is no contradiction to AKS40: being an M-torsion unit is not the same as being an Mth power of a unit. The order computation uses the unsplit exceptional ring, before the actual W-root trivialization.

## 2. Interchange the actual two Kummer factors, retaining the coefficient-boundary homotopy

Use the actual split fourth symmetric row of AP171 (with final Tate twist). Its first-bottom projection is
    alpha = [A]_M cup K_M(U) in H^1_syn(S,Z/M(2)),
    A=(V^4/T_i^(2l))^(4(2l)^3).
Here A is an ordinary unit on R, but an M-torsion unit only where the actual root equation forces it; in particular A^M=1 on S and I. The bracket is the actual degree-zero finite Tate-line map, not ordinary ring multiplication. This is the *given* projected weighted cup; it is not an unrelated scalar substitute for the full symmetric-four row.

For a ring Q in this diagram let K_j(Q)=R Gamma_syn(Q,Z_p(j)) be the ordinary syntomic complex and K_{j,M}(Q) its derived reduction. Use AP176's precise ordinary weight-one Kummer comparison and the multiplicative coefficient product. If A is M-torsion, the integral Bockstein of [A]_M is K(A), with the common sign convention fixed once. Write beta_bar for the induced mod-M Bockstein; it is the boundary in the actual coefficient sequence. More explicitly the exact triangle is
    K_{j,M} --j_M--> K_{j,M²} --red--> K_{j,M} --beta_bar--> K_{j,M}[1],
where j_M is coefficient inclusion by multiplication M. All classes and cups below are on these actual ordinary syntomic complexes.

By (199.1) the exceptional factor U_h=U^(p^h) is an actual M-torsion unit on E. Define the actual companion
    alpha_E = - K_M(A) cup [U_h]_M in H^1_syn(E,Z/M(2)).
This expression uses the unit A on E, not an asserted M-torsion section A on that ring. Its construction keeps the other Kummer factor in degree zero on the exceptional component. On I both A and U_h are M-torsion, and the coefficient Bockstein Leibniz rule gives the exact equality of classes
    p^h alpha|_I - alpha_E|_I
         = beta_bar( [A]_M cup [U_h]_M ) in H^1_syn(I,Z/M(2)).        (199.2)
The signs follow from the degree-zero Leibniz rule and K_M(U_h)=p^h K_M(U). The product here is the weight-two finite coefficient product; no identification of that higher weight with a finite flat group scheme is used.

There is an actual specified matching path after coefficient inclusion:
    j_M(p^h alpha)|_I ~ j_M(alpha_E)|_I.                            (199.3)
Indeed apply the canonical nullhomotopy of the composite j_M[1] beta_bar in the coefficient triangle to the actual product in (199.2), using the multiplicative Bockstein homotopy. In a flat integral cochain presentation, if degree-zero lifts a_0,u_0 have differentials M a_1,M u_1, the product has differential M(a_1 u_0+a_0 u_1). The matching path at modulus M² is represented by that product lift modulo M², with the Kummer product identifications retained. This is a realization of (199.3), not a new unproved higher multiplicative injectivity statement. Equivalently use the product/connecting maps of the actual coefficient triangles, avoiding a choice of strictly commutative integral cochain presentation. With the convention (199.2), the ordering of alpha_E avoids needing to discard a commutativity homotopy.

Consequently this pair and its specified matching path form an actual class of the homotopy pullback
    P = K_{2,M²}(S) times^h_{K_{2,M²}(I)} K_{2,M²}(E)                 (199.4)
in degree one. This is a genuine finite correction of the first-bottom row on the exact component diagram, not a proof of excision for K_{2,M²}(T). In particular we do NOT replace the degree-zero term of the correction by a freely selected scalar or delete the matching path. The correction transports by actual pullback to the second-root diagrams: adjoining W supplies the actual trivialization of the Kummer factor; its products and coefficient-boundary homotopy are transported together by functoriality. We do not infer faithful descent of the higher gauge from that trivialization.

The two components in (199.4) have a common integral Bockstein on I: by AP176 and graded commutativity of the degree-one Kummer classes,
    beta_M(p^h alpha)|_I = K(A) cup K(U_h)
                       = beta_M(alpha_E)|_I.
Thus the mixed Bockstein test can be matched on the thick component, rather than required to vanish there. The additional mod-M difference is precisely the secondary coefficient-boundary term of (199.2). Separate vanishing on reduced branches would lose this term. The ordinary first-grade conductor defect AP186–188 and the distinct square-zero product and derivative defects AKS38/AHE29 are not annulled by this identity.

## 3. Nonzero tests and exact scope

On the unsplit strict row before adjoining W the first-bottom Bockstein has the relative Hodge projection of RA197:
    -128 v r^(v-1)/(1-bV) dV wedge dr
for k=4,l=1, up to convention sign. The same formula holds on I after reducing mod M; the extra relation r^(Mv)=0 has derivative zero at that precision. The ordinary relative two-form module is free on dV wedge dr at these reductions relative to the coefficient splitting base (all M-power relations have derivative zero). For the included corrected class the integral Bockstein at M² is the original integral Bockstein multiplied by p^h: this follows from the actual morphism of coefficient triangles for j_M. In its projection modulo M on I, the leading r-exponent is Mh+v-1. Thus it is nonzero when v is a 5-unit and Mh+v-1<M min(n,v), as follows from the free power basis over the actual splitting base. In particular at the root v=1 the corrected class is nonzero on I at both M=5 and25. At the second Frobenius endpoint v=2 it remains nonzero at M=25 after the one extra scalar layer h=1. These are nonvanishing tests of the included projected class, not claims about its oriented ambient pushforward or the full original marked class.

For v=2 at M=5 and for v=5 at both precisions the displayed h is at least n; this particular corrected pair then carries the zero multiple of the original mod-M class. Hence it does not give a faithful comparison on all three endpoints. Even at depth one, j_M reduces to zero modulo M, so the enlarged-precision class does not supply an unscaled lift at the required original precision. Its class in (199.4) is not asserted to lie in the image of K_{2,M²}(T). Ordinary finite-flat excision AKS39 does not apply to a weight-two tensor coefficient merely because each factor has that ordinary comparison. The actual component pullback and the actual raw conductor/derived Amitsur comparisons are different squares.

For the remaining original E-037 problem one needs:
- the actual higher mapping-spectrum comparison from the original total log support to these finite ordinary/relative tests, retaining AP187's animated conductor reduction and AP188's negative comparison group;
- a correction at the **original** precision of the secondary class in (199.2), together with the other four symmetric-weight sectors, both original endpoint/source-ideal maps and the two genuine marked cup homotopies;
- compatibility with RA192's entire row mixing and fixed monomial/reference/cyclotomic normalization, and actual inverse precision transfers. The inclusions j_M at changing M² do not by themselves define the original unlagged compatible system.

The exact finite corrected class above gives a possible trace-specific intermediate construction without a whole-residue section; its remaining obstruction/precision loss is explicit. It does not construct an unscaled lift of AP177, prove a simultaneous two-mark class in the original homotopy fiber, or imply any independent degree lower bound. On this chart it uses the actual Kummer section/unit pair and a forced coefficient-boundary operation, not an added arbitrary cup.

Verification: node research/relative-addition-geometry/check_e27_exceptional_unit_order.js. Exact executed BigInt arithmetic checked 4911 binomial valuations at the six actual inputs and their preceding exponents, the exact minima, 3339 general scalar-clearing comparisons for p=3,5,7,11, n=1..4 and v=1..20, and 4802 elementary product-boundary identities. The actual syntomic cohomology operation is justified by the coefficient triangle and AP176's verified weight-one/multiplicative inputs; the numerical identities are not a raw prismatic stack calculation. No independent review or kernel certificate.


## E28 correction of the original-precision reduction

RA202 and C40/AP194 independently compute the reduction of the entire specified RA199 class in the ordinary closed-component homotopy pullback. Both coefficient-included component classes reduce to zero, but the specified matching path reduces to the degree-zero product of the two actual torsion sections. Its Mayer–Vietoris boundary has a nonzero mixed-conormal image at all six calibrated inputs. In particular the specified RA199 path is not realized by a class on the ordinary full total Cartier quotient at precision M^2, by the relative Hodge comparison over the actual ambient ring. RA205 further excludes all changes of the matching path that keep both component cohomology classes fixed in three of those inputs. See [CP-E28](../../checkpoints/CP-E28-original-precision-mixed-conormal-and-trace-obstructions.md) and [RA201–202](88-original-precision-mixed-conormal-obstruction.md), [RA205](91-altered-path-precision-obstruction.md). This does not evaluate the different AP193 first scalar ambient graph obstruction or identify the original higher two-mark mapping spectra. The earlier finite companion remains an actual class of the component homotopy pullback, not a lift to the full supported object.
