# RA151–152. Residue obstruction and integral nonsplit couplings on the actual synchronized Tate base

F0.5c-E, CP-E18 / E-020. Use RA84's arithmetic series ring
\[
 R=\mathbb Z[u,u^{-1}][[t]][1/t]\otimes\mathbb Q
\]
(or its specified convergent subring), with the actual node curves and their finite theta-moment classes. Use the actual common-bottom Kummer coefficient
\[
 0\longrightarrow A=\mathbb Z_\ell(1)\longrightarrow H
       \longrightarrow B=\mathbb Z_\ell e_0\oplus\mathbb Z_\ell e_r\longrightarrow0
\]
classified by $\kappa(t^2),\kappa(u^2)$. The injections of the six node modules use the top vectors $e_0+me_r$. Put $T=\operatorname{Sym}^k H(1)$, $k=4$ for the project application. These are precisely RA84 and RA70–71's original arithmetic and relative analytic coefficients. Their fixed integral moment normalizations are retained. The analysis below is in actual étale local systems/cochains on this base, not an arithmetic specialization of the full series ring at a rational triple. It does not construct an independent real Hodge metric on that full diagram (RA85–86/GT34 remain binding).

## RA151. Exact first-step cup obstruction and all toric-gradient lifts

Write $F^jT$ for the submodule with at least $j$ bottom factors, using the ordinary symmetric-power convention, including the final twist. The first two grades of the filtration give
\[
 0\longrightarrow \operatorname{Sym}^{k-1}B(2)
   \longrightarrow T/F^2T
   \longrightarrow \operatorname{Sym}^k B(1)\longrightarrow0.
\]
Its extension cocycle on a homogeneous polynomial $P(e_0,e_r)$ is
\[
   \kappa(t^2)\,\partial_0P+\kappa(u^2)\,\partial_rP.
\]
This follows before rationalizing by expanding each monomial under the actual upper-top shear of the Kummer representation and retaining exactly one bottom factor. The coefficient is the ordinary derivative, not a divided-power derivative. The first obstruction for a top cohomology class $z$ to lift into $T$ is therefore the connecting cup with this actual two-grade extension. No choice of split primitive representative can remove this connecting map.

**Classification on the toric and constant subspace.** Work rationally at coefficient prime $\ell$. Consider top classes of the form
\[
 z=\kappa(t^2)P_0+\kappa(u^2)P_r+\sum_q\kappa(q)P_q ,
 \qquad P_i\in\operatorname{Sym}^k B_{\mathbb Q_\ell},
\]
where the $q$ are distinct rational primes in any finite set, possibly including those of RA149. Then $z$ lifts to $H^1(R,T_{\mathbb Q_\ell})$ if and only if
\[
 P_q=0\text{ for every }q,\qquad
          \partial_0 P_r=\partial_r P_0.                 \tag{151.1}
\]
The same result holds on the ordinary algebraic torus with the indicated Kummer coefficient. In particular **no nonzero constant primitive scalar Kummer class can be lifted by putting it in the old top of the actual common-bottom coefficient**. The assertion includes arbitrary finite linear combinations of the two-unit frame. It is not a classification of all analytic top Kummer classes; positive-power Tate products can have additional classes not in this subspace.

For necessity evaluate on the genuine field map
\[
 R\longrightarrow F=\mathbb Q((u))((t)).
\]
Coefficientwise expansion in $t$, with Laurent polynomials in $u$ evaluated in $\mathbb Q((u))$, defines this map without any convergence assumption in a number field. Use the usual tame residue for a Laurent series field of characteristic-zero residue characteristic, with $\ell$ invertible in that residue field. For finite $\ell^n$ coefficients the residue of $\kappa(t)\cup\kappa(b)$ for constant $b$ is $\kappa(b)$ (up to a fixed sign), and the cup of two constants has zero residue; these formulas follow from the split valuation sequence and the Hochschild--Serre sequence of the tame inertia group. They persist after inverse limit and rationalization. Rational Kummer classes $\kappa(q)$ on $\mathbb Q$ are independent by their prime valuations, and restriction to $\mathbb Q((u))$ preserves them (the constant summand splits). The class $\kappa(u)$ is independent from that summand by its $u$-valuation. The cup obstruction projected to the $t$-residue is therefore
\[
 2\bigl(\kappa(u^2)(\partial_0 P_r-\partial_r P_0)
                 +\sum_q\kappa(q)\partial_0 P_q\bigr)
\]
up to sign. It forces the curl equality and $\partial_0P_q=0$ for every $q$. With these equalities the only remaining obstruction in the displayed top subspace is the constant-in-$t$ class $\sum_q\kappa(u^2)\cup\kappa(q)\partial_rP_q$. Its $u$-residue, after restriction to the constant field in the split residue sequence, gives $\partial_rP_q=0$ for every $q$. Here self-cups of rational degree-one classes vanish by graded commutativity. Since $k>0$ and the coefficient field has characteristic zero, the two zero derivatives imply $P_q=0$. This proof takes place on a restriction of the actual cochain diagram: any lift on $R$ would lift there. It remains a rational obstruction after finite étale cover by transfer.

There is a canonical sufficient construction. Use the saturated multiplication inclusion of the common bottom:
\[
 0\longrightarrow T\xrightarrow{\cdot A}\operatorname{Sym}^{k+1}H
     \longrightarrow\operatorname{Sym}^{k+1}B\longrightarrow0.       \tag{151.2}
\]
It is exact integrally, as one sees in a basis of a split underlying free module (not an equivariant splitting). For any polynomial $Q$ of degree $k+1$ on $B$, the actual connecting class $\delta(Q)$ projects to
\[
   \kappa(t^2)\partial_0 Q+\kappa(u^2)\partial_r Q.
\]
If (151.1) holds, take $Q=(e_0P_0+e_rP_r)/(k+1)$; differentiation using Euler's identity gives $\partial_i Q=P_i$. This proves sufficiency without making an arbitrary correction of the higher Kummer cochains. It works for any number of independent geometric toric periods using successive Laurent-series residues, replacing curl by all pairwise mixed partial equalities. These are genuinely lifted classes, but they are the connecting polynomial classes of the 1-motive, not an identification with the new theta/Eisenstein moments.

### Exact integral gradient cost

On a free lattice of $s$ top directions, the gradient map on ordinary symmetric powers
\[
 \operatorname{Sym}^{k+1}\mathbb Z^s\longrightarrow
        (\operatorname{Sym}^k\mathbb Z^s)^s
\]
has a simple exact saturation. For every multiindex $\nu=(\nu_1,\ldots,\nu_s)$ of sum $k+1$, its monomial column is supported on the coordinates $(i,\nu-e_i)$ with $\nu_i>0$, with entries $\nu_i$. These supports are disjoint between monomials. Each column has content $\gcd_i\nu_i$, and its rational line is exactly the corresponding curl-free block. The torsion elementary factors in the saturation quotient are therefore the cyclic factors $\mathbb Z/\gcd_i\nu_i$ (omit trivial factors; this is a direct cyclic decomposition, not a sorted invariant-factor convention). Every factor divides $k+1$. At $k=4$ only the $s$ pure fifth powers have content 5; every mixed fifth-degree monomial is primitive. This is exact at all primes for the polynomial lattice, not a claim about full cohomological saturation of these classes. It makes explicit the finite cost of the integrability lift, independent of all Tate contact depths.

## RA152. Two nonsplit couplings retaining the actual coefficient and its cup defects

### Enlarged common-bottom coefficient

For a fixed rational tag $U$ of RA149 (or any positive rational unit with primitive prime content), add a genuine Kummer top $e_U$ with period $U$ to the same common bottom. Thus $H'$ is the Tate realization of the actual rank-one-torus 1-motive with top $\mathbb Z^3$ and periods $(t^2,u^2,U)$. All old node injections factor through $H\subset H'$; the old node-relation kernel is unchanged there. Keep the submodule $T_{\le1}'$ of $\operatorname{Sym}^k H'(1)$ of polynomials with at most one $e_U$. It is intrinsically the first step of the symmetric-power filtration for $H\subset H'$ and fits in
\[
 0\longrightarrow T\longrightarrow T_{\le1}'\longrightarrow
                 \operatorname{Sym}^{k-1}H(1)\longrightarrow0.
\]
It has no rational equivariant splitting on the series base. To see this, restrict to $F$ as in RA151. The three Kummer classes $t^2,u^2,U$ are independent by successive residues and a prime valuation of $U$. Their restrictions to the kernel of the cyclotomic character remain independent: inflation--restriction has kernel $H^1(\chi(G_F),\mathbb Q_\ell(1))=0$, by the central nonidentity scalar cocycle identity on the abelian cyclotomic image. The combined additive Kummer image on that kernel has full rational span; its compact closed integral image is a full lattice. Therefore there exists an element on which both old periods and the cyclotomic character have trivial action, but $U$ has nonzero Kummer shear. It fixes both displayed end modules and acts nontrivially on the middle: the difference on $e_U F$ is a nonzero multiple of the bottom times $F$. This precludes even a rational equivariant splitting. The same restriction argument works after finite-index cover.

For any integral homogeneous polynomial $P(e_0,e_r)$ of degree $k$, the connecting class of $e_U P$ in (151.2) for $H'$ belongs to $H^1(T_{\le1}')$. Its actual top is
\[
   \kappa(U)P+
   e_U\bigl(\kappa(t^2)\partial_0P+\kappa(u^2)\partial_rP\bigr).
\]
Thus the primitive scalar now occurs in a coupled coefficient with the compulsory derivative directions, rather than a separate scalar coordinate. All terms arise by the genuine division-scheme Kummer extension; this is an integral construction at every finite level. There is no gradient denominator for these columns since their exponent of $e_U$ is one (RA151). On the original relative kernel $N_0$ of RA29, the extra constant period is fixed because it comes from the first-leg base. The old actual translation cochains and their full nonzero image embed unchanged in $T_{\le1}'$ there, including the corresponding three-leg kernel calculation of RA71. The new polynomial connecting class itself has zero restriction to this pure kernel; it does not produce a new detecting functional on the old rank-30 translation lattice. No projection from this enlarged nonsplit coefficient to the old one is assumed.

### Actual marked cups prohibit a one-path coupling

On the root Tate node of RA84, take the actual indexed Eisenstein labels of AP19 with fixed common integral clearing. At the selected formal cusp the normalized top Kummer valuation of $\eta=\sum_i g_i$ is one in $t$-units, before the clearing: $q=t^2$ and $d'=v_t(q)/2=1$. The formal identity is the very Bernoulli-residue and finite moment valuation calculation of AP19b (Kings's Corollary 5.2.3); it applies over the characteristic-zero Laurent-series field without the arithmetic zero-exponent caveat. The other mark has residue the corresponding signed coordinate $v_i$ of $(a,b,-c)$, in the indexed label convention, again with its actual fixed clearing. Keep these full marked classes, not just their top valuations.

For a constant primitive rational tag $U$ from RA149, the actual cup of $\kappa(U)$ with the cleared $\eta$ in $H^2(F,V(1))$ is nonzero: project $V=\operatorname{Sym}^k H_{t^2}(1)$ to its top Tate line and take the $t$-residue. The image is $\pm D_\eta\kappa(U)$, where $D_\eta$ is the nonzero cleared formal residue. It is nonzero by the exponent-one prime of $U$. Similarly the second marked cup has residue $\pm D_K v_i\kappa(U)$ in the corresponding cusp chart. Across the three relabelled cusp charts these two rows detect any nonzero rational combination of the two marks, since the $v_i$ are not all equal. This is a new obstruction using the actual primary coefficients, rather than the abstract scalar gradient alone. At finite modulus $\ell^n$ the first residue class has exact order $\ell^{(n-v_\ell(D_\eta))_+}$: the Kummer class of $U$ is primitive by its prime valuation, and the moment clearing is integral. Hence no fixed nonzero integral multiplier can annul this cup at all precisions. This is an obstruction on the series-family cusp, not a nonvanishing assertion for $H^2$ of the specialized $p$-adic local field or for the t-adic residue of the actual positive-power secondary tails.

A strict three-step extension coupling the old marked extension and the scalar via just one adjacent path would require that Yoneda product to vanish. It cannot be used with the stated marked data. Finite étale covers of the family do not resolve the rational obstruction. A legitimate construction must retain another path or a supported boundary term rather than declare the cup zero.

### Actual tensor coupling with both paths and their explicit homotopy

There is such a two-path **arithmetic** construction, although it does not yet yield the required detector. Let $M$ be any of the original actual finite free marked mixed extension representations, with constant top $L$ and pure coefficient $V$ (including the synchronized $T$, equal-trace and tagged node diagrams of RA84). Write its actual extension cocycle as $\gamma(g):L\to V$. Let $K(U)$ be the nonsplit integral scalar Kummer extension of $\mathbb Z_\ell$ by $\mathbb Z_\ell(1)$ with cocycle $b(g)=\kappa_\ell(U)(g)$. Take the actual tensor $M\otimes K(U)$. Its three-step filtration has bottom $V(1)$, middle graded pieces $V\oplus L(1)$ and top $L$. Both paths from $L$ to $V(1)$ are present. Their adjacent extension cocycles are respectively $\gamma,b$ and $b,\gamma(1)$. In underlying free bases the central mixed cochain is exactly $c(g)=\gamma(g)b(g)$. Direct multiplication, with $\rho$ the action on $V$ and $\chi$ the cyclotomic action, gives
\[
  c(gh)-c(g)-\rho(g)\chi(g)c(h)
   =\gamma(g)\chi(g)b(h)+b(g)\rho(g)\gamma(h).
\]
Thus the two nonzero Yoneda terms are canceled by an explicit integral cochain in the sum of the two paths, not by vanishing of either one. This identity retains each individual cup and its sign; it is valid before rationalizing and at all coefficient levels. In particular it respects the actual nonzero cusp-residue obstruction just proved. This is the ordinary tensor coupling of two genuine extensions; its application to these actual cochains and its limitations are the point here, not a claim of novelty for the tensor operation.

Apply the same tensor with the base pullback of $K(U)$ to the entire original diagram. Exactness for free local systems preserves the original node-relation and equal-trace kernels, tensoring them by $K(U)$; finite étale direct images and trace commute with this tensor by the projection formula. The projection $K(U)\to\mathbb Z_\ell$ recovers the original entire diagram, its marked relation, both original cup rows by naturality, and the genuine nonzero three-leg curvature. On the relative pure kernel $N_0$ the scalar system is constant, so the original nonzero translations are not killed. The construction also works for the actual root extensions over a number field; it is not a rational specialization of the full series-ring diagram, which RA85/GT34 exclude.

The added primitive scalar tag is consequently coupled at the nonsplit cochain level. **But it is not yet a detector on the old elliptic residual.** The extra central/graded coefficient is essential, and none of the projections from it produces a nonzero original relaxed elliptic dual. The weight-four original pure coefficient has no nonzero ordinary global map to a Tate scalar line (compare GT34, or the distinct good-place Frobenius weights). The primitive scalar evaluation on the root graph of RA149–150 still has its separate residue and comparison costs. No arithmetic determinant metric on the tensor's full relative kernel is constructed here, and a tensor product or derived cup identity does not give a new same-object lower bound. This provides a concrete enriched arithmetic diagram retaining the actual defects; the missing step is a supported relative readout of its original elliptic primitive grade with independently bounded all-place norms.
