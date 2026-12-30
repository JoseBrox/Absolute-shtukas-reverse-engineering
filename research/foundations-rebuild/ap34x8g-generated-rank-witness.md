# A rank-zero witness from a relatively separated inclusion

This answers part of the [pinned generated-rank question](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0ae8a4d3782cb01f32c865441ce68b3a2bfb29ac/mailbox/replies/AP-007-34x8g-extension.md) without a completion and without identifying opposite hubs. We work with finite generated equations over a finite Galois field \(K\), and distinguish syntax from its value on the chosen generic geometry. When expressions are nested in the argument below the indicated nesting holds on the actual diagram being tested. Rank zero means the zero subspace in that rank geometry.

## A weaker sufficient gate than complementary duality

Say that an inclusion \(A\subsetneq B\) is **essential in the generated subspaces** if every positive-rank generated subspace \(V\subset B\) meets \(A\) in positive rank. To obtain the requested witness, it suffices to find *one* positive generated \(V\subset gT\) disjoint from \(gS\), in the actual flipped proper inclusion \(gS\subsetneq gT\). No full complement, rank subtraction realization, or equivariant choice of \(V\) is required.

Indeed, replace \(V\) syntactically by \(U=V\cap gT\), so \(R=g^{-1}U\) is syntactically nested in \(T\). If \(R\) has zero rank, the finite cyclic \(g\)-orbit of the positive-rank expression \(U\) contains a positive-to-zero edge. If \(R\) has positive rank, \(S=T\) on the original diagram gives \(W=R\cap S=R\) in that diagram, but \(gW=U\cap gS=0\). Thus any counterexample with a conjugation-invariant zero ideal has to turn an equality into an essential proper inclusion. This uses only finite operations and remains true without a complement theorem on the whole lattice.

The documented [physical complementary rows][opp1] identify lattices at opposed hubs, not the two signed/vanishing operators at one chosen hub. The [separate analysis of opposite readings][opp2] draws the same distinction. They do not by themselves exclude an essential proper inclusion among arbitrary mixed-frame generated equations.

## Positive result on a common actual split roster

Suppose all literal leaf cuts in \(S,T\) and their selected opposite sides have **one verified common physical cell split** \(E_\gamma\) on the actual carriers. For example, a finite roster of commuting cuts in one original split frame, or cylinder cuts on fresh disjoint split factors, has this property. Keep the leaf cuts, frame labels, physical supports, thresholds and cell weights fixed while conjugating the equation coefficients. For a finite equation/output pair \((A,B)\), the actual finite input decomposes as the direct sum of \(E_\gamma^{I_\gamma}\), where \(I_\gamma\) is the corresponding active auxiliary-coordinate set. Both matrices act cellwise. Define
\[
 V_\gamma=B\{a\in K^{I_\gamma}: Aa=0\}.
\]
Ordinary coefficient elimination **on each actual cell** gives the output \(\bigoplus_\gamma V_\gamma E_\gamma\) and rank \(\sum_\gamma r(E_\gamma)\dim_K V_\gamma\). Conjugating coefficients replaces the literal coefficient space by \(gV_\gamma\) on the same cell. Thus zero, equality of nested objects, and numerical rank are preserved in this subsystem. Moreover if such an inclusion is proper inside this common split subsystem, an ordinary coefficient complement on a positive differing cell supplies the preceding separation witness, supported on that very cell. This uses actual finite generated cells and expressions, not completion.

Here is a source-specific way to certify the common split for finitely many cuts in one fixed physical Gaussian frame. The [same-frame coefficient addition law][degree] and the [pinned Gaussian normalization][det] give \(\langle F_x,F_y\rangle+\langle F_x,F_{-y}\rangle=0\). For nondegenerate \(y\) the [step-addition bound][steps] makes the join of \(Y_s=F_y(s)\) with \(Y_s^c=F_{-y}(-s)\) full, and the two ranks sum to one by the continuous normal marginals. Thus these are actual complementary cuts in this frame, including at the chosen thresholds. For \(X_t=F_x(t)\) the defect
\[
 \Delta(t,s)=r(X_t)-r(X_t\cap Y_s)-r(X_t\cap Y_s^c)
\]
is nonnegative. Symmetrically truncate the three flags to \([-R,R]\). The [layer-cake formula][layer] for the sum of the two truncated inner products is \(-\int_{[-R,R]^2}\Delta(t,s)\,dt\,ds\): the reflected \(y\)-truncations have opposite means and their baseline terms add to \(2R\int r(X_t)\,dt\). The source \(L^2\) tails vanish; hence the nonnegative defect has zero integral. Continuity of the marginal ranks plus modularity makes it zero at every nondegenerate threshold (constant steps are trivial). The same proof applies to the actual opposite of \(X_t\). The associated projections consequently preserve both blocks of one another and commute. Finite iteration gives the cell split by actual intersections, not by completing the rank space. This supplies the hypothesis of the cell calculation for coefficient-only conjugation; pair-dependent charts for mixed frames do not imply this simultaneous four-way splitting.

Fresh disjoint tensor factors retain the verification by using products of cells. Direct sums on shared supports retain it when the union of leaves still has the common split; arbitrary same-support mixed-frame intersections need not. If \(g\) also moves geometric cut labels, the proof needs a transport of the entire cell diagram, including incidence and active coordinates. Preserving which cells have positive rank suffices to transport equality; numerical rank requires preservation of the corresponding weights. Merely relocating cut labels is not such a transport.

## Exact finite obstruction to deriving the gate from equations and fresh tensors alone

This is a finite **positive-primitive algebraic model**, not an example of the full Gaussian plane. Take \(K=\mathbf Q(a)\), \(a^2=2\), with \(g(a)=-a\). On
\[
 N=J_2(a)\oplus J_1(a)\oplus J_2(-a)
\]
let \(\Theta\) be the displayed Jordan operator. In \(M=N\oplus N\) use the four named half-dimensional predicates \(E=N\oplus0,\ F=0\oplus N,\ G=\operatorname{graph}(1),\ H=\operatorname{graph}(\Theta)\). The coordinate predicates complement each other; both graphs have the named complement \(F\). On \(E\) the operator graph itself is a permitted existential linear equation: for \(x,y\in E\) require some \(z\in F\) with \(y+z\in G,\ x+z\in H\). This imposes \(y=\Theta x\).

For \(\lambda=-a\) put \(T=\ker(\Theta-\lambda)\), \(S=T\cap\operatorname{im}(\Theta-\lambda)\), using that graph and literal finite equations. On the displayed \(N\) these coincide in dimension one. On conjugating the coefficients, \(\lambda=a\); now the kernel has dimension two, the intersection dimension one. The extra Jordan-one summand is visible in the quotient and not yet a source-supported positive-to-zero subspace.

In fact every nonzero finite positive-primitive generated space in this model stays nonzero under \(g\). Use three semilinear maps, supported separately on the three Jordan blocks: send each length-two block to the opposite length-two block by conjugating its coefficient coordinates; send the length-one \(a\)-block into the socle of the length-two \(-a\)-block. They commute with \(\Theta\) in the required semilinear sense, preserve the four named predicates on the doubled \(M\), and are jointly injective. A nonzero output and its existential equation witnesses pass to the conjugated equations under at least one of the maps, with output still nonzero. Joint injectivity survives arbitrary finite external fresh products by tensoring the combined injection into a finite direct sum and then expanding the tensor of those sums. These maps preserve the tensor-cylinder predicates. Use normalized dimension on each finite support; ranks multiply on genuine fresh products. Conjugation is involutive, so the zero ideal is invariant.

This exact finite model gives flipped equality without positive-to-zero subspaces, despite named complements to each **individual** predicate and an honest fresh tensor operation. It lacks the full physical Gaussian frame action, real score profiles and source local laws; it is not a counterexample to the actual question. It isolates why pure finite projection/kernel/intersection algebra, individual named complements, and rank additivity are not enough. The open source-specific step is non-essentialness for the actual mixed-frame inclusion or another operation that detects precisely that quotient gap.

[opp1]: complementary-rows-on-the-physical-labels.md
[opp2]: separating-opposite-readings-of-the-same-word.md
[degree]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Model/Gaussian/Model/OfDegree.lean#L74-L78
[steps]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Model/Gaussian/Model/Steps.lean#L109-L130
[layer]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/ForMathlib/ValuedLattice/RealFiltration/Lovasz.lean#L75-L126
[det]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e957164366fb212e04552aaf391848acda971ed7/research/foundations-rebuild/print/one-arithmetic-determinant-over-all-number-fields.tex#L190-L217
