# CP397: the chosen residue action lifts to actual Witt scalars on the same caps

The [native anchored line][anchor] cannot carry the source's full Witt action unchanged. It can be enlarged **inside the same place module**, using the residue-field action already chosen by the source. At every finite depth this gives a genuine acting copy of the unramified Witt scalars and an exact old integer intersection. The price is extra coefficient directions, not a decree that the original line alone is a module over the larger ring.

## Lift the actual scalar action

Fix a place \(\mathfrak p\) of a number field over \(p\), one actual source place module, and its base-ball tower \(B_j=\pi^j o\). Write \(e=\operatorname{ord}_{\mathfrak p}p\); over \(\mathbf Q\), \(e=1\). For \(h\ge1\) use the rational-depth cap \(M_h=B_0/B_{eh}\). Let \(O'\) be the algebraic-integer action ring and let
\[
 I(j)=\operatorname{Ann}_{O'}(B_0/B_j),\qquad A_h=O'/I(eh),\qquad A_{\rm res}=O'/I(1).
\]
The [source ball interval][interval] and its [annihilator construction][ann] give these quotients of the ring that already acts, not coefficient rings adjoined externally. If \(a\in I(1)\), multiplication by \(a\) takes \(B_j\) into \(B_{j+1}\), by the source's equivariance under twisting the ball. Thus \(I(1)^{eh}\subseteq I(eh)\subseteq I(1)\). The kernel \(A_h\to A_{\rm res}\) is nilpotent. Rational scalar calibration gives \(\operatorname{char} A_h=p^h\): multiplication by \(p^h\) kills the cap, and \(p^{h-1}\) cannot kill all of it because its exact scalar preimage for \(B_{eh}\) is \(B_e\ne B_0\). This only invokes the proven rational-integer calibration, not an equality for arbitrary algebraic-integer homotheties.

The source has already selected a [residue-field action][residue], a unital map \(\ell:\overline{\mathbf F}_p\to A_{\rm res}\) compatible with the original residue map of \(O_K\). For each finite subfield \(\mathbf F_{p^d}\), \(W_h(\mathbf F_{p^d})\) is finite étale over \(\mathbf Z/p^h\). Apply formal étaleness to the nilpotent extension \(A_h\to A_{\rm res}\): the indicated restriction of \(\ell\) lifts uniquely to a ring map
\[
  W_h(\mathbf F_{p^d})\longrightarrow A_h .
\]
Equivalently an unramified primitive residue generator satisfies a polynomial with invertible derivative; its prescribed root in \(A_{\rm res}\) has a unique root upstairs over the nilpotent kernel. This argument does not require \(A_{\rm res}\) to be reduced. Uniqueness gives compatibility both in finite residue extensions and under reduction from \(h+1\) to \(h\). Passing to the union at finite depth and then the inverse limit gives an actual action of \(W_h(\overline{\mathbf F}_p)\) on \(M_h\), and of \(W(\overline{\mathbf F}_p)\) on \(\varprojlim_h M_h\). No point-level completeness of the source carrier is asserted. At a ramified place the first rational cap is \(B_0/B_e\), while \(\ell\) is specified on \(B_0/B_1\); the lift uses precisely that distinction.

## Old images on the enlarged scalar line

Keep the same anchor \(w\in(\bigcap_i C_i)\setminus B_1\) and the same clipped labelled generator lattices \(C_i\) as in the anchored construction. The new scalar line at depth \(h\) is \(D_h=W_h(\overline{\mathbf F}_p)w_h\), with \(w_h\) the image of \(w\). The scalar map is injective: a nonzero scalar is \(p^j u\), \(0\le j<h\), where \(u\) is a unit. The unit acts invertibly on \(M_h\), and \(p^j w_h\ne0\) by the exact rational preimage rule and \(w\notin B_1\). Compatibility with the smaller caps gives, for \(j\le h\), an exact divisibility test:
\[
 a w_h=0\text{ at rational depth }j
 \quad\Longleftrightarrow\quad p^j\mid a
 \quad \text{in } W_h(\overline{\mathbf F}_p).
\]
The old cyclic line is the image of \(\mathbf Z/p^h\) in this enlarged line, acting on the very same \(w_h\).

Every new scalar at depth \(h\) acts by a representative from \(O'\), so multiplying the anchor by it stays within every old clipped coefficient lattice before passing to the cap. Consequently for any actual integer receiver matrix \(L\) on the independent native coefficients, the pullback of its clipped output to \(D_h\) in each output coordinate is exactly
\[
 L\,W_h(\overline{\mathbf F}_p)^N .
\]
For the forward inclusion use the acting scalar representatives on \(w\), not formal coefficients on outside data. For the reverse inclusion enlarge the clips to \(B_0\) only for the test. Integer unimodular Smith operations reduce membership to \(s_iB_0\) in the corresponding output coordinate; its necessary depth, capped at \(eh\), is \(e v_p(s_i)\), and a zero row forces zero. The divisibility test on \(D_h\) gives precisely the same Smith conditions as over \(W_h(\overline{\mathbf F}_p)\), then undo the Smith operations to return to the original names. The intersection with the old integer scalar line in all output coordinates is the original \(L(\mathbf Z/p^h)^N\): the same Smith conditions restrict to it because \(p^jW_h(\overline{\mathbf F}_p)\cap(\mathbf Z/p^h)=p^j(\mathbf Z/p^h)\). This holds for the full receiver and for the fixed short/hold fibres by adjoining those original rows and restricting their values; an integral represented fixed fibre can also be reduced via its ordinary localized right inverse at the protected primes.

In particular the enlarged CP397 diagram retains the same literal relation \(\rho=7\kappa\), not an equal-depth division of the old \(\rho\) row. No individual row is renamed or dropped. Over the old integer line the anchored real frame and its original coefficient normalization are unchanged. The new Witt coefficients are local actors; this proof does not give a new real Frobenius metric for arbitrary Witt scalars.

## The held-out extension digit really occurs

At \(p=7\) use the original zero-hold CP397 hidden-direction vectors with \(\kappa=1,\rho=7\) and literal old outputs respectively \((0,0,0,-7)\) and \((0,0,7,0)\). Choose \(t^2=-1\) in \(\mathbf F_{49}\). In the actual lifted action at depth two, \([t]\) acts as the unique root of \(T^2+1\) above the chosen \(t\), and acts simultaneously on every coordinate of either original raw vector times \(w\). The short readings and all holds remain zero. The named \(\rho\) becomes \(7[t]w\), with first Witt coordinate zero and second \(t^7=-t\notin\mathbf F_7\). The named hidden output has the original minus or plus sign accordingly. This version transports both \(\kappa\) and \(\rho\), as the literal relation requires. The new point genuinely lies outside the old integer line at the second cap; it is not obtained by changing the old decoder or by merely choosing a different integer anchor. The enlarged acting line contains it while retaining exactly the original integer fibres by intersection.

One can also keep **exactly the old** \((\kappa,\rho)=(w,7w)\). Use the two actual [common-hold raw vectors][pencil] \(U,V\) with \(Y(U)=(0,0,0,-7)\), \(Y(V)=(1,0,0,4)\), and \(\kappa(V)=\rho(V)=0\). At depth two put \(\delta=7([t]+1)/4\) and choose an actual integral scalar representative of that class. Apply it to the \(V\) part of \(U+\delta V\) on the anchored point. The raw short and hold equations and the exact fixed \(\kappa,\rho\) are unchanged; the named \(Y_{30}\) is \(7[t]w\) modulo the second cap. This exhibits an extension digit in the original fixed-short fibre, rather than only multiplying the entire receiver. At 7, with \(\kappa\) retained, the full hidden relations are \(4Y_{01}-Y_{30}=7\kappa\) in the \(A\)-kernel and \(Y_{23}-2Y_{12}=7\kappa\) in the \(C\)-kernel. Dropping \(\kappa\) gives the two old congruences, now over the larger scalar ring. Over \(W_h(\mathbf F_{7^d})\) each hidden image has \(7^{d(2h-1)}\) elements, with full marginals. At 2 the projected images are full because the original factor seven is a unit.

An actual carry uses the same actors. In \(\mathbf F_{49}\) now choose \(\theta^2=3\) and \(T=[\theta]\), so \(T^2=[3]=31\pmod{49}\). The [exact replay][checker] gives \([1+\theta]=(1+T)^{49}=29+43T\) at depth two. Therefore \((1+T)-[1+\theta]=21+7T=7[3+\theta]\). Applied to the same anchor, its second Witt coordinate is \(3-\theta\), after the common first digit \(1+\theta\); it is not an ordinary independent scalar from the old rational seven-layer. It also occurs inside the same held fibre. For a scalar \(s\) at depth two write \(R(s)=(U+((s+7)/4)V)w\), using any actual actor representatives for the coefficient. Its displayed \(Y_{30}\) is \(s w\), and its short reads, holds, \(\kappa\) and \(\rho\) are the same fixed values for every \(s\). The affine combination \(R([\theta])+R(1)-R([1+\theta])\) therefore keeps those exact values and returns this carry on the same named \(Y_{30}\).

This constructs the previously missing local scalar action on a **specified based extension**. It does not identify this module with the source's spectral-measure character slope module, derive the source's supported digit filtrations or jet annihilation, produce the prime-sum period collapse, or choose compatible log-volume families across number fields. Coefficient Frobenius and additive Verschiebung can be transported on this one based line through \(a\mapsto aw\). The integer receiver matrices commute with those based operations, since Frobenius fixes the rational scalars and Verschiebung is additive. This is not a Frobenius or Verschiebung on all ambient points. The chosen residue action \(\ell\) and the anchor are still part of the data.

[anchor]: cp397-anchored-gaussian-calibration.md
[residue]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Reduction.lean#L35-L66
[interval]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/Reduction.lean#L35-L68
[ann]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/RankModule/Subquotient.lean#L56-L62
[pencil]: cp397-growing-graph-pairing.md
[checker]: ../../computations/support/cp397-unramified-cap-actors.js
