# G3050: a fixed-stage valued Witt relation map for measured CP397 bands

There is an exact local comparison of **labelled subobjects** on a supplied measured band. It uses the actual chosen source spectrum and its Witt scalar action, not an identification of individual finite native points with positive-mass source vectors. The old scalar row is retained in each labelled cell. The phase labels and measured carrier are extra structure; they are not produced by reducing the old single scalar cap.

## One common source action, measured support, and exact depths

Fix a source prime \(p\) (use \(7\) for the original CP397 example), a single chosen stage of exponent \(H\), and a proper measurable band \(B\) inside its principal period. Let \(\delta(\mu)=\mathfrak h\mu\,1_B(\mu)\), so the source [Witt scalar action](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Orbit/Scalars.lean#L156-L185) applies to the actual supported character module. For a measurable \(C\subseteq B\), let \(Z_d(C)\) be the chosen subobject for the low \(d\) digits of \(\delta\,1_C\), with linear mass per digit
\[
  b_C=\int_C\delta(\mu)\,d\mu/\mu .
\]
These subobjects are taken in the **one common stage and scalar action**. Their stability under that action is the source's [scalar-preservation criterion](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Orbit/Scalars.lean#L194-L217): their families are the indicated vector digit filtrations. In this fixed stage the [actual digit image and kernel laws](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Laws.lean#L93-L140) give
\[
 \ker(p^d\mid Z_H(C))=Z_d(C)=p^{H-d}Z_H(C),\qquad
 \operatorname{val} Z_d(C)=d\,b_C .
\]
The valuation formula uses the vector profile pairing with the constant information family, not the squared profile norm. No independently constructed lower-stage scalar action is identified here.

For disjoint cells the positive steps are supported in disjoint spectral parts: this follows from [canonical indicator parts](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Defs.lean#L193-L218) and the [vector profile rules](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Vector.lean#L50-L85). Their meet is zero. Inclusions and valuation additivity identify the supported object on a finite disjoint union with the direct sum of those supported pieces. This uses the common action on \(B\); it does not require making a new Teichmüller choice in each cell.

## A faithful valued map on the actual native coefficient relations

Fix an embedded finite residue subfield \(\mathbf F_{p^e}\) of the source field, and set \(A_H=W_H(\mathbf F_{p^e})\). For the based CP397 chart at the tested inert odd primes the actual \(e=2\) cap is \(\mathbf Z[i]/p^H\), with \(i\) the named lifted root of \(-1\); the unextended scalar chart is only \(e=1\). This is the [based local extension](cp397-unramified-cap-actors.md), not a new scalar action on the old whole raw metric. The based rows \(R(a,s)=aB_y+((s+7a)/4)B_k\) at \(7\) retain \(\kappa=a,\ d=s,\ \rho=7a,\ T=s+7a\), including the actual multiplied row \(\rho\). Arbitrary \(e\) requires a genuinely tagged coefficient extension rather than two preexisting rational coordinates.

For \(b_C>0\), \(E=Z_H(C)\) is a nonzero **free** \(A_H\)-module, possibly of infinite rank. Lift a basis of \(E/pE\). Iterating subtraction of lifts and multiplication by \(p\) spans in at most \(H\) steps. For an alleged nonzero finite relation, divide its coefficients by their minimum \(p\)-order \(j<H\). The resulting combination is in \(\ker p^j=p^{H-j}E\subseteq pE\) (zero if \(j=0\)), contradicting independence of the lifted basis modulo \(p\). This proves freeness and hence faithful flatness; null-mass \(C\) is the zero object and supplies no faithfulness.

On a cell, let the actual native submodule \(P\subset A_H^r\) be written as its column image \(P=M A_H^k\). Send it to
\[
  \Phi_C(P)=M E^k\subset E^r .
\]
This is independent of the chosen generators. The [actual source Witt scalar graphs](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Orbit/Scalars.lean#L219-L237) and the rational tuple projections make these actual valued subobjects, not formal names on an unrelated abstract module. Faithful flatness gives injectivity and preserves the submodule lattice, matrix images, kernels and graphs. A matrix automorphism preserves valuation: its graph has the same valuation as its source by the first projection, and as its image by the second and rank-nullity. Smith form then gives
\[
  \operatorname{val}\Phi_C(P)=b_C\,\operatorname{length}_{A_H}(P),
\]
since a nonzero elementary image \(p^jE\) has valuation \((H-j)b_C\). The length normalization is essential: over \(W_H(\mathbf F_{p^e})\) it is \(\log_p|P|/e\), not \(\log_p|P|\).

Actual native depth reduction is **image** reduction: \(P\mapsto\overline M A_d^k\), not recomputing a presentation kernel after reduction. The matching character arrow inside the same stage is
\[
 p^{H-d}\Phi_C(P)=\overline M Z_d(C)^k .
\]
The kernel-clamp arrow is different. For a concrete old inert control over \(A_2=\mathbf Z[i]/49\), take \(P=A_2(1,i)+A_2(0,7)\). Its valuation is \(3b_C\); the actual reduced image is the \(i\)-graph with valuation \(b_C\), whereas intersecting the source object with \(Z_1(C)^2\) gives the whole \(Z_1(C)^2\), of valuation \(2b_C\). Thus the two arrows cannot be substituted even on the based graph leg.

## Measured cells and proper-band retiming

A measurable field \(\mu\mapsto P(\mu)\subset A_H^r\) has finitely many possible values, since the finite native module has finitely many submodules. Use its measurable level cells and the direct sum of their \(\Phi_C\). Common refinement does not change the object: the same matrix acts on the direct sum of the supported pieces. The valuation distance is exactly the integral of the cellwise lattice length distance with measure \(\delta(\mu)d\mu/\mu\). This is a relative valued comparison including actual depth arrows, the two ordered graph legs, and the old based rows **cell by cell**. It is not a map embedding a finite native fibre as positive source mass.

There is also a proper-band retiming on these actual relations. Take \(c>0\) with both \(B\) and \(cB\) contained in the interior of the same principal spectral period. [G2980](gaussian-all-depth-digit-spectrum-rigidity.md) identifies the chosen interval pieces under intrinsic dilation. For the Teichmüller action, use the [three-weight HN description](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Orbit/Subspaces.lean#L234-L255) and [its orbit identification](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Orbit/Subspaces.lean#L313-L331). The lower weight \(\varrho-w\delta\) is transported by taking the central complement of its strict upper superlevels (these lie within \(B\)); the middle and upper weights transport directly. The information term becomes \(c\varrho\) times the unit information point. Off the marks, the centered-path HN law carries the resulting fibre; at the torus unit the actual orbit of degree \(p^H w\) is already the identity on both sides. Cancellation of the identical information term gives the same scalar graph on the retimed supports. This argument uses intrinsic dilation, not ordinary scalar homogeneity of HN. All matrices therefore retain their Witt labels under the whole-band action transported from \(B\) to \(cB\), and each value \(b_C\) is multiplied by \(c\).

This is a fixed-stage theorem on a supplied measured coefficient hull. It does not identify independent normalized distributions at different exponents, equate full-period generic retiming with no-wrap fixed-fibre retiming, give the real inherited metric, or transport an actual proof's evaluated signed corner/near-height witness. A nontrivial cut cannot generally descend through the old scalar \(T\)-cap: its induced idempotent on a cyclic finite module would be only zero or identity. More generally, if all complementary cut projectors descend through a single free rank-\(r\) finite cap, there can be at most \(r\) visible nonzero pieces. Their idempotent images are direct summands, and a nonzero idempotent cannot vanish modulo \(p\) (iterate idempotence in the nilpotent ideal); the nonzero complementary images therefore consume independent residue dimensions. Exact phase and coefficients are retained on the enlarged measured relation object, not recovered from that forgotten row. Independent source audits; no new Lean formalization.
