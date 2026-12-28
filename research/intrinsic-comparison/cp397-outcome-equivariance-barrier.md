# CP397: changing finite outcome flags still cannot reproduce both digit periods

There is a finite moving-flag model that matches the real norms, the local graph pairing, the collapse of the separate first reductions, and the survival of both coordinates in the reduced union. Nevertheless it cannot be the source's information construction. The obstruction is not that the flags were fixed: it is their ordinary **outcome-permutation** representation, with a quantitative distance from the required relabelling symmetry.

## Literal held test and required symmetries

Use the [actual both-hold CP397 ray][pencil] \(X=(1,-2+v,4-2v,-8+4v)\) with \(Y=(v,0,0,-7+4v)\), \(\kappa=1,\rho=7\). The raw lift uses the original baseline and a multiple of the same original hold-zero direction. Take its named \(V=Y_{01}=v\) uniform on \(0,\ldots,p^2-1\) at \(p=7\), with independent digits \(U_0,U_1\) and \(V=U_0+pU_1\). This imposes the actual \(A\) and both fifth holds without replacing any raw reads. It cannot at the same time fix the entire original \(V\bmod p^2\) pointwise.

The source's two adjacent digit periods are not the ordinary information points of \(U_0\) and \(U_1\). Applied to this literal uniform input, the [source digit construction][digit] provides the targets: the periods are centered and orthogonal, each has squared norm \(L=\log p\), each fixed-prime reduction is the information point of \(U_0\), and their sum is the information point of \((U_0,U_1)\). The fixed-prime reduction of that sum is the information point of both reduced digits, not twice the first reduced information point. Their squared norms are respectively \(2L\) and \(4L\). This is a specification obtained from the source with the old receiver attached; it is not a derivation of the periods from the native graph.

An essential test uses **output relabellings**, not merely symmetries that fix each scalar value. By [information covariance and dependence on the partition][info], \(I(U_0)\) is invariant under every permutation of the joint outcomes that preserves the row partition up to a row relabelling. Similarly \(I(U_1)\) uses columns, and interchanging the two digits transposes the two points. The joint information \(I(U_0,U_1)=I(V)\) is invariant under every permutation of the \(p^2\) cells, since it is the information of the full partition. The two independent information points are orthogonal with squared norm \(L\) and satisfy
\[
 I(U_0)\mathbin{\dot+}I(U_1)=I(U_0,U_1).
\]
Ordered digits still matter for the other test: swapping them leaves the joint information unchanged but changes both *individual period* reductions to \(I(U_1)\), at squared distance \(2L\) from \(I(U_0)\). It is not enough to retain an unlabeled two-dimensional span. This ordered swap can be tested without touching any old raw dyadic cap: fix one residue modulo \(2^h\) and take \(v\) uniform on the 49 CRT representatives of that residue and the varying residue modulo 49. Swap only the two base-seven digits, leaving the chosen dyadic residue fixed. On this 49-element sample the literal value factors through its own residue modulo 49, which is needed for the real joint-information identity. The same swaps can be run separately in every dyadic fibre, but taking the disjoint union of those samples would not preserve that factorization. The actual raw difference is a multiple of \(2^h\) times the fixed old direction, and \(\kappa,\rho,A\) and both holds remain exact. Fixing both hidden reads modulo 49 instead would immobilize \(v\) at that cap, so it would not be a uniform digit test.

## A uniform obstruction in the ordinary outcome module

Consider the concrete generic representation on \(K^{p^2}\otimes E\), with the ordinary permutation action on the cells and any finite-dimensional multiplicity space \(E\) on which all outcome relabellings act trivially. The characteristic is zero, or greater than \(p^2\); in particular it applies at all sufficiently large generic primes for a fixed \(p\). This is not assumed to be the source's abstract rank module. Write the cell module as the direct sum of constants, row standard \(R\), column standard \(S\), and interactions \(T\), with dimensions \(1,p-1,p-1,(p-1)^2\).

For the row wreath subgroup \((S_p)^p\rtimes S_p\), the within-row standard block \(S\oplus T\) is absolutely irreducible. Over the product of the within-row permutation groups it is the direct sum of the \(p\) distinct row standards, and row permutations act transitively on them. The endomorphisms are scalar on each standard and then the same scalar on each row. The row-constant module consists of the constants and the distinct row standard. By semisimplicity, a flag invariant under the row wreath therefore gives the same multiplicity flag on \(S,T\). Thus the first ordinal information flag has component flags
\[
  (C,A,B,B),\qquad \text{and the second has }(C,B,A,B)
\]
by transpose. These may be arbitrary proper flags on \(E\), not simply two-jump coordinate weights. Cone addition on these direct components is computed in common adapted bases. It gives \(A\mathbin{\dot+}B\) on \(R,S\) and \(2B\) on \(T\). But the full \(S_{p^2}\) action has a single irreducible standard block \(R\oplus S\oplus T\), so any flag invariant under it has one common multiplicity flag on that entire block. Equality of the sum with a full-invariant flag forces \(A\mathbin{\dot+}B=2B\), hence \(A=B\) by the midpoint identity. The two positive-norm orthogonal information points would coincide, impossible.

This discrepancy is quantitative. Use the usual normalized rank metric, and set
\[
 m=\frac{2(p-1)}{p^2},\qquad n=\frac{(p-1)^2}{p^2}.
\]
For any proposed full-invariant flag, with common standard-block component \(D\), the squared discrepancy is at least
\[
 m\,d(A\mathbin{\dot+}B,D)^2+n\,d(2B,D)^2
 \ \ge\ \frac{mn}{m+n}\,d(A\mathbin{\dot+}B,2B)^2.
\]
The lower bound follows from the triangle inequality and minimization of two weighted squared distances. Equality holds for the nearest full-invariant flag in this finite model, by choosing the weighted geodesic point on the standard component and matching the constant component. The cone's midpoint identity gives \(d(A\mathbin{\dot+}B,2B)=d(A,B)\); the squared distance between the two separate information candidates is \(m\,d(A,B)^2\). Consequently the required joint information is at squared distance at least
\[
 \frac{p-1}{p+1}\,d(I(U_0),I(U_1))^2
       =\frac{p-1}{p+1}\,2\log p
\]
from the ordinary outcome-module sum, if their intended separate norms and orthogonality are retained. The bound is uniform over the allowed moving multiplicity flags. A sequence of such flags cannot repair the defect by passage to the generic limit. Even covariance errors tending to zero can be removed at this level by the finite-group CAT(0) barycenters, with the errors in the midpoint then tending to zero; the uniform positive gap remains. This last assertion concerns flags whose distance from being fixed by every element of the indicated finite group tends to zero, not arbitrary approximate role changes.

## What a real-looking moving toy can and cannot show

One can pass the numeric part of the test if one discards the omitted symmetries. On the literal labelled cells \((i,j)\) choose distinct real weights \(a_i\) of mean zero and variance \(\log p\). For each unordered pair with \(a_i>a_j\), use the plane with basis \(e_{ij},e_{ji}\). Put the first high line on \(e_{ij}\), and the second on \(e_{ij}+7^{m_k}e_{ji}\), both with high/low weights \(a_i,a_j\). The diagonal cells use their common weight. In the generic adapted basis the paired weights run over all ordered pairs \((a_i,a_j)\), giving mean zero, orthogonality, and squared norms \(\log p\). The two reduced flags at 7 both read the first coordinate weight. The union has weight \(a_i+a_j\) on the literal paired cells, so it retains the two coordinates on reduction. At scale \(h_k\) the exact [two-line calculation][pencil] gives contribution
\[
 \frac1{p^2}\sum_{a_i>a_j}(a_i-a_j)\min(a_i-a_j,m_k/h_k),
\]
saturating at \(\log p\) when the depth rate exceeds every gap. This is a genuinely jointly moving finite model, unlike a static first-digit-only witness. For a finite held-out control at \(p=7\), take unscaled \(a_i=i-3\) and for the pair \(i<j\) use the actual native slope change \((j-i)\cdot196\). It preserves the literal original caps modulo \(4,49\), but the native counterterm read \(Y_{01}\) is nonzero modulo \(343\) in each of the 21 off-diagonal cases. The [replay][checker] obtains the triangular union histogram \(1,2,\ldots,7,\ldots,2,1\), variance \(4\), and the saturated gain \(4\) before scaling by \(\sqrt{\log 7}/2\). But the choice of ordered distinct coordinate weights breaks invariance under relabelling the \(p\) output values. Mean zero here is not the source's centered-info specification, and the representation obstruction shows that no replacement by ordinary multiplicity flags can restore all the required symmetries.

## A separate metric obstruction to using independent pieces

Fix one actual [opposite][opp] \(I_0^-\) to \(I_0=I(U_0)\), and let \(J_0=\overline{I_0}\). For a real point \(x\) put \(D_0(x)=-\langle x,I_0\rangle-\langle x,I_0^-\rangle\), which is nonnegative. The source [reduction rules][red] preserve that pair's opposition, preserve norms, and increase individual inner products. It follows that
\[
 0\le \Delta_0(x)=\langle\bar x,J_0\rangle-\langle x,I_0\rangle\le D_0(x).
\]
In particular a point splitting that opposite pair has exactly preserved distance to \(I_0\). This already forbids using two such split points reducing to \(J_0\): each would have to be \(I_0\).

For any successful pair \(x,y\) with the actual period norms and reductions, the inner-product inequality for cone addition and the reduction of the union give
\[
 \langle x,I_0\rangle+\langle y,I_0\rangle
 \ \le\ \langle x\mathbin{\dot+}y,I_0\rangle
 \ \le\ \langle I(\bar U_0,\bar U_1),J_0\rangle=L .
\]
Thus \(\Delta_0(x)+\Delta_0(y)\ge L\), and their opposite defects add to at least \(L\). At least one period, say \(x\), has distance at least \(\sqrt L\) from \(I_0\). For any candidate \(f\) splitting the chosen opposite, \(d(f,I_0)=d(\bar f,J_0)\le d(f,x)\); the triangle inequality gives \(d(x,f)\ge\sqrt L/2\). The same distance conclusion applies to any choice of opposite for \(I_0\) that the candidate splits, because the reduction of that pair is opposite as well. This is a fixed positive obstruction, not just an exact-equality failure.

Honest separated constructions lie in this split locus. In one fixed simultaneous uniform coordinate chart, take a centered first piece on the actual first-digit site, and other centered pieces on disjoint sites of that same chart. Use the actual negative block opposite in that chart. The aligned piece splits it by the source's opposite-information theorem. The disjoint piece pairs to zero with \(I_0\) by independence and nonnegatively with its chosen negative block by the disjoint-block rule; opposition forces the other inner product also to be zero. Their sum has the first inner product by exact additivity along the independent pieces, and at least the sum of the opposite inner products by superadditivity. The opposite inequality then gives exact splitting for the sum. The source's [separated HN rule][separated] gives the same restriction for off-mark HN of weights on one common aligned separation. Applying one relabelling that fixes \(I_0\) and moving the chosen opposite together preserves this reasoning, as do metric limits for the distance equality.

It would be wrong to replace that simultaneous chart condition by mere independence of each variable from \(U_0\). For independent uniform \(A,B\), take \(C=A+B\). The two information points \(I(B),I(C)\) are distinct, yet \(I(A)\mathbin{\dot+}I(B)=I(A)\mathbin{\dot+}I(C)\). If the same opposite of \(I(A)\) split both, adding it would cancel and make the two equal. The source's chosen opposite depends on more than the partition of \(A\). Thus the quantitative split-locus bound is valid, but an all-affine-chart no-go does not follow from independence.

The fixed native sample therefore gives a real test, and the toy identifies which numerical requirements can be met together. The missing step is a different equivariant carrier or a genuinely nonseparable operation in the actual rank module. Neither a source digit theorem nor a global no-go is claimed.

## Ordered projective digits force branching, not just ordinary moving planes

The same fixed dyadic fibre gives a stronger test against **any Hilbert-flat** calibration, not just the ordinary outcome module. For each of the \(N=p+1\) projective first directions \(L\) of \((U_0,U_1)\), choose a nonzero linear form in that direction and an independent companion \(M\). Recode the 49-element native sample using the first digit \(L(U_0,U_1)\) and second digit \(M(U_0,U_1)\); the actual receiver is reparametrized through the same CRT section. The old dyadic cap and all cited holds are fixed. Every recoding is bijective on the same \(p^2\) outcomes and factors through its own residue. Its two adjacent source periods therefore have sum the **same** \(I(U_0,U_1)\), by the [exact full-period identity][union], and its separate fixed-prime reductions equal the information point of its own first form.

Distinct projective first forms are independent. Hence a period from one pair and a period from a different pair have fixed-prime reduced inner product zero. The [source acuteness theorem][acute] makes their real inner product nonnegative, because the digit point has full norm and the other point is centered and finitely supported on the original sample. Contraction of reduction gives the reverse inequality. The cross inner products are all exactly zero; so are their local pairings by the same lower/upper squeeze. Within each pair orthogonality also holds by full norm. Thus this is a family of \(2N\) pairwise orthogonal positive-norm real points whose \(N\) specified two-point cone sums coincide. The source's operation is not thereby inconsistent: in a branched CAT(0) cone there may be several opposite continuations through the same midpoint.

In a Hilbert space preserving that Gram, the \(N\) ordinary pair sums are mutually orthogonal of squared norm \(2L\). The best common point is their barycenter, and the sum of the \(N\) squared errors is at least \(2L(N-1)\); even the maximum error is at least \(\sqrt{2L(1-1/N)}\). If the common point must also have the actual union norm \(\sqrt{2L}\), the sharp sum of squared errors is the larger \(4L(N-\sqrt N)\), by projecting the nonzero barycenter radially onto that sphere. At \(p=7\) this gives sixteen actual period points in eight such pairs. Any proposed flat real coordinate map that also claims to preserve the joint sum therefore fails by a positive amount, independently of how coordinates or flags move. The construction of these hostile target points uses the source digit theorem on the native sample, not a reconstruction of that theorem.


[pencil]: cp397-growing-graph-pairing.md
[digit]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L364-L475
[info]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/Info.lean#L75-L121
[opp]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/OppositeInfo.lean#L89-L171
[red]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L116-L169
[separated]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/CenteredPoints.lean#L130-L164
[checker]: ../../computations/support/cp397-outcome-equivariance-barrier.js
[union]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L93-L103
[acute]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L247-L253
