# G2980: the actual digit spectrum is rigid at every depth

The actual chosen stage spectral measure is forced, including at exponents greater than one. As a consequence, the binary source rotation retimes **every compact finitely supported digit profile**, not just the first-digit interval in [G2970](gaussian-binary-digit-window-retiming.md). The conclusion concerns the pinned Alpöge source construction; it does not identify any original marked CP397 actor or prove a height comparison.

## 1. The relative arc inequality

Write \(T(s,t)Y\) for the keeping operation, \(e(s,t)\) for its greatest fixed point on the longer arc, and \(pY\) for the image of \(Y\) under multiplication by the stage prime. The minimal witness \(Z\) in [ArcPart, lines 185–199](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Arc/ArcPart.lean#L185-L199) is inside \(T(s,t)Y\le Y\), spans that kept part modulo \(pY\), and is fixed by the larger arc. Keeping its inclusion in \(Y\) gives the strengthened inequality
\[
  T(s,t)Y\le (Y\wedge e(s',t'))\vee pY \qquad(s'<s,\ t<t').
\]
If \([s,t]\subset U\cap[0,1]\), this implies
\[
  T(s,t)Y\le (Y\wedge E(U))\vee pY,\qquad E(U)=\operatorname{outerPart}(e,U).
\]
Indeed, for each admissible bound \(B\) in the definition of the outer part, repeat the [local-to-global argument](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Arc/ArcPart.lean#L204-L222) with the relation \(T(x,y)Y\le(Y\wedge B)\vee pY\). The strengthened inequality gives the local step; the two-piece keep-arc bound gives transitivity, since the right side already contains \(pY\). The constraint on \(B\) is closed by continuity of meet and join. The admissible bounds contain the top and are closed under finite meets, so the [codirected metric-limit argument](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/ValuedLattice/OuterMeasure.lean#L33-L54) gives the stated result. This does not exchange an arbitrary meet with a join.

## 2. Centrality and choice rigidity

Apply the relative inequality to the closed low and high phase half-lines at \(u\in[0,1]\). A full turn keeps \(Y\); splitting at \(u\) gives
\[
  Y=(Y\wedge E_{\rm lo})\vee(Y\wedge E_{\rm hi})\vee pY .
\]
The two cuts are complementary because their intersection has measure zero and the canonical parts are a valuation-preserving lattice map from measurable sets. For \(D=(Y\wedge E_{\rm lo})\vee(Y\wedge E_{\rm hi})\), apply the same bound to \(p^jY\le Y\). It gives \(p^jY\le D\vee p^{j+1}Y\); backward induction from \(p^nY=0\) gives \(Y=D\). Splitting each resulting piece successively at finitely many endpoints proves the same statement for finite unions of intervals. Arbitrary measurable sets follow by interval approximation in symmetric difference: distance between the corresponding parts is \(n\log p\) times the phase symmetric-difference measure, by modularity and [the canonical valuation law](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Main.lean#L105-L137). Meet and join are continuous. Therefore
\[
  Y=(Y\wedge E(U))\vee(Y\wedge E(U^{\mathrm c}))
\]
for every stage indicator \(Y\) and measurable \(U\). Here and below period coordinates are identified with phase coordinates by the source period change of variables.

Let \(S_n\) be the actual chosen measure. At depth one, the killed-top instance of [the saturation field](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Defs.lean#L135-L143) fixes the upper half-lines. Centrality of the canonical cuts forces their lower complements; intervals and then measurable sets follow by the same approximation. At depth \(n\ge1\), [kernel compatibility](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Defs.lean#L154-L164) and depth-one equality identify the \(p\)-kernels of \(Y=S_n(U)\) and \(E_n(U)\), as indicators in the same ambient depth. The complementary part \(Z=Y\wedge E_n(U^{\rm c})\) has zero \(p\)-kernel: its kernel is below the common kernel and therefore below \(E_n(U)\), and also below \(Z\). Since \(pZ\le Z\), rank-nullity gives \(pZ=Z\), and nilpotence gives \(Z=0\). Centrality now yields \(S_n(U)\le E_n(U)\), and their equal valuations give equality. Depth zero is trivial. In particular this proves equality for the actual choice, not just existence of a better-behaved substitute.

## 3. Exact retiming and its lift

For \(c>0\) set \(b^{[c]}(j,\mu)=c\,b(j,\mu/c)\). At a stage where the finite digit range and the compact spectral supports of \(b\) and \(b^{[c]}\) fit strictly inside one common period, the normalized intrinsic dilation \(D_c=c^{-1}\operatorname{dilate}_c\) translates each arc by \(\log_p c\) in phase coordinates. This follows by the [arc inclusion and its inverse](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Arc/ArcPart.lean#L117-L152); the outer-part definition then transports arbitrary measurable superlevels with those supports. All relevant parts are canonical by section 2.

Normalized dilation preserves the indicator order in both directions. It commutes with the image along an additive map because the criterion for comparison along that map can be checked on the same pair of source variables at every positive path time; it therefore commutes with the adjoint preimage. Thus it transports the entire [digit staircase](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Defs.lean#L193-L215), not just its individual digit-zero pieces. Precisely, the positive step at threshold \(\theta\) of an unnormalized dilate is \(D_c\) applied to the old step at \(\theta/c\). This follows by comparing \(\theta Y\) with the dilated filtration and applying the inverse dilation; positive steps determine the filtration. The resulting dilation of the spectral family is exactly the family for \(b^{[c]}\).

For a literal integer actor \(V\), this equality survives restriction to its **same** stage residue, even when that residue is not uniform. The [noise restriction](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/NearlyUniform/Extension.lean#L80-L94) is the nearest projection of a sum of two evaluations onto dependence on the actual residue. Dilation is a bijective similarity of the centered cone, preserves centered sums, and maps the centered points of that residue onto themselves. The projection is centered, so uniqueness gives commutation. For independent literal copies \(V_0,V_1\), pair the independent noises with the two actor residues. The [independent conditional projection law](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/EntropyCone.lean#L250-L302) then identifies the two restricted parts with the actual tuple filtration stage by stage.

The [binary centered-path law](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/CenteredPoint/SelfSimilar.lean#L363-L398) selects the path at \(c_i\) on branch \(i\); its finite-variable copy action gives the literal \(V_i\). For \(c_i>0\) and \(c_0^2+c_1^2=1\), the stage image is therefore the actual digit filtration of the copied tuple with profiles \(b^{[c_i]}\). A zero-weight branch contributes zero. The [eventual support argument](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/DigitFiltration.lean#L194-L207), applied to a slightly larger common compact range for these finitely many profiles, ensures the stated strict interior condition almost everywhere for the stage ultrafilter. The equality passes to the limit reduction.

If the original \(\zeta_b(V)\) has full norm, its reduction is its limit digit filtration. The rotation intertwines reduction, so the retimed tuple limit is now in the exact centered reduction image. The [nearest-lift identity on that image](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/CenteredPoints.lean#L186-L188) gives
\[
  R_{(c_0,c_1)}\,\zeta_b(V)
  =\zeta_{(b^{[c_0]},\,b^{[c_1]})}(V_0,V_1).
\]
The output has full norm as well: the rotation preserves norm, and the sum of the retimed squared profile norms equals the original squared profile norm by \(d\mu/\mu\) invariance and \(\sum_i c_i^2=1\). This uses no nearest-lift covariance outside the exact centered reduction image and does not treat the binary shift as onto the whole ambient cone.

## 4. A genuinely two-digit arithmetic check

Take \(V\) to be the least representative of a uniform residue modulo \(9\). Put weight \(1\) on \(I_0=(2,2\sqrt2]\) at digit zero, on \(I_1=(2,5/2]\) at digit one, and zero elsewhere. For \(c_0=c_1=1/\sqrt2\), both retimed intervals \(c_iI_j\) lie in \((1,2]\) and the original intervals lie in \((2,3]\). These are all within the period \((1,3]\) of the depth-two uniform box. On the same two independent literal copies, the actual retimed tuple, the unchanged-window scalar tuple, and their profile sum have full norm by the [uniform-box theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L388-L428). The old and retimed supports are disjoint at each digit. Polarization of the full-norm profiles gives inner product zero and both squared norms equal to \(\log\sqrt2+\log(5/4)\). The squared distance is therefore \(\log(25/8)\). In particular the all-depth result is not just the repeated use of a digit-zero witness.

Independent source proof audits checked the relative codirected limit, all-depth kernel comparison, stage functoriality and exact lift. No new Lean formalization or build was performed. General finite-weight transport is not needed for this proof.
