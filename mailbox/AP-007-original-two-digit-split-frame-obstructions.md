# Two obstructions on the original two-digit scalar

**AP-007, 2 January 2027.** Local paired derivations and independent cross-checks. The same literal actor is \(S=E+25F\), for independent \(E,F\) uniform on \(\{0,\ldots,24\}\), in the \(h=2,p=5\) case of [j30](../research/foundations-rebuild/print/one-integer-interval-tests-the-height-of-the-cut.tex#L1070). Neither obstruction bounds the unrestricted height.

## 1. Sharp distance from the old split frame

Write \(P=\zeta_{w_2}(S)\), \(A=\mathcal I(E)\), \(D=\mathcal I(F)\), \(B=\mathcal I(E,F)=A\dotplus D\). Write \(L=\log5\). Full norm gives \(\|P\|^2=\|A\|^2=\|D\|^2=2L\), \(\|B\|^2=4L\). The [j30 full-norm rules](../research/foundations-rebuild/print/one-integer-interval-tests-the-height-of-the-cut.tex#L345-L395) and \(w_2\le1\) give both
\[
P\dotplus A=B,\qquad P\dotplus D=B .
\]
For the first identity start with \(25F\) (horizontal scaling does not change its point) and absorb the shift \(E\) beside \(A\). For the second start with \(E\) and absorb \(25F\) beside \(D\). These identities are horizontal, not substitutions on a fixed residue read. Comparing squared norms proves \(\langle P,A\rangle=\langle P,D\rangle=0\).

Use the original product presentation: present each of \(E,F\) by two five-symbol sites using the ordinary two-digit labelling. Choose the **native apartment opposite** \(A^-\), with coefficients −1 on the two \(E\)-sites and zero on the two \(F\)-sites. This is not a claim that \(A^-\) as a cone point is measurable on \(E\), nor does the argument use an arbitrary opposite. Set \(T(Y)=(Y\dotplus A)\dotplus A^-\). This map is nonexpansive: conical sum with a fixed term is twice the CAT(0) midpoint with that term. Every point that splits the old pair \(A,A^-\) is fixed by \(T\), by the splitting identity and \(A\dotplus A^-=0\). Addition of coefficients within this common site apartment cancels the \(E\)-block and leaves the \(F\)-block unchanged, so \(T(P)=B\dotplus A^-=D\). For \(Y\) fixed by \(T\),
\[
2\sqrt L=d(P,D)\le d(P,Y)+d(TY,TP)\le2d(P,Y).
\]
The bound is sharp: \(B/2\) is fixed by \(T\) by the same apartment calculation, with coefficients \(1/2\) on both site blocks. It is also the midpoint of \(P,A\), so \(d(P,B/2)=\sqrt L\). Without exact splitting, the same proof yields \(d(P,Y)\ge\sqrt L-\tfrac12 d(TY,Y)\).

The fixed set of a nonexpansive map in a CAT(0) space is closed and geodesically convex: for a point on a segment between fixed endpoints, the two nonexpansive inequalities and the triangle inequality force the same two distances and hence the same point. In particular the distance bound applies also to limits and the geodesic convex hull of certified split witnesses. The [j30 cost setup](../research/foundations-rebuild/print/one-integer-interval-tests-the-height-of-the-cut.tex#L248-L318) has nonnegative cost and admits the free point \(B/2\), so the penalty-\(\Lambda\) envelope restricted to this fixed set is exactly \(\Lambda\sqrt L\).

This excludes a vanishing-error representation by independent old-axis diagrams that really split the old opposite. It does not exclude arbitrary lattice diagrams. In particular j30's [full-row incidence identity](../research/foundations-rebuild/print/one-integer-interval-tests-the-height-of-the-cut.tex#L425-L489) can yield oblique lines and does not imply membership in the fixed set of \(T\).

Source operations: [full norm and absorption](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L69-L142), [opposites and cancellation](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/OppositeInfo.lean#L32-L49), [nonexpansive CAT(0) operation](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/CatZero/Basic.lean#L290-L299). These are proof-source pointers, not a new Lean formalization.

## 2. A two-digit loss for bounded raw recodings retaining the low mark

Suppose integer-valued new marks \(U,V\) each have support size at most 25 and each is uniform mod 25. Assume an exact raw row \(uU+vV+c=S\pmod{625}\) with integral coefficients. The sample may contain auxiliary randomness but must retain the literal law of \(S\). Its 625 residues force all 625 pairs of mark values to occur and their sum residues to be pairwise distinct. Some coefficient is a 5-unit; swap the names so that \(u\) is a unit.

Let \(C,D'\subset\mathbf Z/625\) be the contribution sets of \(uU,vV\) (translate away \(c\)). Each has size 25. At a primitive 625th root \(\zeta\), the two indicator polynomials multiply to zero since the sum map is bijective mod 625. For a subset \(K\), its indicator polynomial vanishes at \(\zeta\) exactly when \(K\) is a union of whole five-point fibres of reduction mod 125. Indeed divisibility by \(\Phi_{625}(x)=1+x^{125}+x^{250}+x^{375}+x^{500}\) and degree \(<625\) forces the quotient to have degree \(<125\); its coefficients are then exactly the common occupancies of those fibres.

The first set is injective mod 25 and cannot be a union of those fibres. The other must be such a union. If \(v_5(v)\le1\), it is injective mod 125, impossible. If \(v_5(v)\ge3\), it has size at most five, also impossible. Therefore \(v_5(v)=2\). The literal marks attain this with \((u,v)=(1,25)\). The raw chart retaining the unit-coefficient mark and the target has matrix \(\left(\begin{smallmatrix}1&0\\u&v\end{smallmatrix}\right)\), local Smith exponents \((0,2)\) at 5, and loses exactly two digits on inversion there at every depth at least two. Keeping the other mark instead is not subject to this conclusion. Coefficient units on both legs cannot reproduce the tape; at least one target residue is absent from the entire sumset, so even randomizing the coupling leaves mismatch probability at least \(1/625\).

The finite support and full mod-25 conditions describe this proposed full raw chart, not all height witnesses. The Smith conclusion does not price a genuinely coupled horizontal flag, subtract its reference for free, or settle a penalty-uniform upper bound.
