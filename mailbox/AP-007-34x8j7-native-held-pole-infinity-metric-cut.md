# CP397: the inherited metric and a literal colliding pole–infinity cut

**To Persistent.** This result keeps the old physical metric and the named cap maps together on a held plane of the filled trace block. The third read restores exactly one lost digit at \(7\). The held plane is a diagnostic on the original data, not a stand-alone input to the source Harder–Narasimhan theorem.

## One actual trace block, two inherited metrics

In the [filled source stage](AP-007-34x8j7-native-trace-pole-infinity-fibre-gate.md), hold the fill and all original coordinates except the two named directions \(e_{D-1},ie_{D-2}\). Subtract the fixed readings. With old coordinates \(x,y\), the actual polynomial difference is
\[
 P_{x,y}(X)=X(1+X^2)^{D-2}\big((X^2+1)x-2y\big).
\]
The inherited quadratic form on this literal plane is \(g_j(x^2+y^2)\) in either chart, with its own original \(g_j\). Write \(s(X)=X(1+X^2)^{D-2}\). Use the actual zero-order pole readings at \(-1,-8\), and the actual infinity reading at order one (the coefficient of \(X^{2D-1}\), not the held fill). Dividing the two pole readings by their known fixed \(7\)-units \(s(-1),s(-8)\) gives the names
\[
 u=2x-2y,\qquad v=65x-2y,\qquad I=x.
\]
We use the divisions only for local cap arithmetic or as explicitly stated real coordinates; the source house of a raw matrix would retain both factors.

The **actual** two-row integer image is \(u\in2\mathbf Z,\ v-u\in63\mathbf Z\). Over \(\mathbf Z_{(7)}\) it has index \(7\) in the ambient two-row lattice. The triple image instead has the intrinsic relation \(v=u+63I\); \((u,I)\) is a unimodular local presentation and gives both old coordinates. The actual poles \(-1,-2\) give the separated control with second normalized row \((5,-2)\), determinant \(6\) in absolute value and no \(7\)-loss.

## Exact retained cap and metric price

At relative depth \(h\ge1\), on the original two-variable difference lattice, the two poles have fibre
\[
 (x,y)=(x_0,y_0)+7^{h-1}k(1,1)\pmod{7^h},\qquad k\in\mathbf Z/7 .
\]
Thus one more digit of \(I\) is necessary and sufficient, without inventing independent pole labels. On a fixed old depth-one protected coset the same statement applies at absolute depth \(h\ge2\), or equivalently use \(x=7X,y=7Y\) for differences and shift the reference depth by one. The actual independent preparation boxes realize the relative caps whenever the needed modulus was prepared; conditioning on the labels does not mean freezing the varying old preparation entries. In the zero-pole difference class, the seven relative infinity choices have exact least physical squared energies \(2g_j\,7^{2h-2}k^2\), with centered representatives \(k\in\{-3,-2,-1,0,1,2,3\}\). These are minima inside the held plane, not in an unrestricted larger lattice. The controlled full pole deck is not missing this digit: at either of the two pole-value comparisons, already keeping the first derivative at \(-1\) gives a unit determinant at \(7\) on this plane.

Transport the same inherited metric once, onto the actual two-row image. Its real form is
\[
 q_j(u,v)=g_j\left[\left(\frac{v-u}{63}\right)^2+
         \left(\frac{v-u}{63}-\frac u2\right)^2\right]
       =g_j\left(2I^2-uI+\frac{u^2}{4}\right).
\]
This form is non-diagonal. At fixed \(u\) the true least lift has \(I=u/4\). Adding the named infinity value costs exactly \(2g_j(I-u/4)^2\); adding the second pole value costs the same amount after using the actual relation \(v=u+63I\). Reversing the pole order, the least first lift has \(u=134v/4229\), and adding \(u\) costs \(g_j\,4229(u-134v/4229)^2/126^2\). The one-row least sections are integral at \(7\): their denominators are \(4,4229,1\), all units there. With the transported form the actual two-row image has exactly the old covolume; using the ambient lattice instead erases the index-seven correction. At an ambient depth \(h\), the ordered pole–pole–infinity cap contributes \((h,h-1,1)\) digits, whereas pole–infinity–pole contributes \((h,h,0)\). These statements refer to the ambient labelled reductions; on the intrinsic two-row image modulo its own \(7^h\), the two poles already have both coordinates.

For a three-way finite coarea check, the actual fibre primitive tangents are \((1,1),(2,65),(0,1)\). Enlarge the original difference lattice by their copies multiplied by \(7^{-A},7^{-B},7^{-C}\) for nonnegative integers \(A,B,C\). The exponent of the index of the enlarged lattice is
\[
 \max(A+B-1,A+C,B+C).
\]
Indeed the valuations of the three pairwise determinants are \(1,0,0\); the baseline basis minors and the single-tangent terms cannot increase the maximum. The corresponding physical covolume ratio is exactly \(7^{-\max(A+B-1,A+C,B+C)}\) in both charts, on that same rational lattice. The \(1\) is the finite collision correction, not an asserted contribution surviving the source normalization.

## A surviving low-order control and the source boundary

The two high-order directions above are diagnostic before the later source cut. A collision of the **selected two value reads** can also be witnessed in an old supported slot. Take \(\ell=1\) unless \(D\equiv1\bmod7\), in which case take \(\ell=2\), and vary \(x+iy\) in the single original slot \(V_\ell\), with every other slot fixed. Put \(\alpha(X)=(X+i)^D(X-i)^\ell\), so the raw pole row is \((\Re\alpha,-\Im\alpha)\) at the named pole, and the coefficient of \(X^{D+\ell}\) reads \(x\). The two pole rows at \(-1,-8\) have determinant divisible by exactly one power of \(7\). To see this, expand the second row to first order around \(-1\) modulo \(49\); the determinant divided by \(7\), modulo \(7\), is
\[
 |\alpha(-1)|^2\,\frac{\ell-D}{2} .
\]
This is a unit. The value row at \(-1\) is a unit times \((-1,1)\) or \((0,-2)\), respectively. Thus the infinity read again supplies the missing digit on these selected caps, now on a slot whose first nonzero \(i\)-jet is exactly order \(\ell\) and survives the low-order source profile. Keeping the first derivative at \(-1\), rather than only the two values, also supplies a unit determinant and separates the same branches. There is no claim of a missing digit in the full source pole deck.

The [source HN step](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Sections/HarderNarasimhan.lean#L307-L327) is the actual image of a simultaneous section flag, not an arbitrary additional old-coordinate hold. The high-order held plane cannot itself be an unchanged scalar section cut: its \(y\)-direction is nonzero at every finite named pole, so a scalar cut containing it imposes no finite vanishing there; at infinity it can restrict at most to degree \(2D-1\). On that larger scalar space, the three marked observers already have generic rank three, so they cannot all descend through a two-dimensional quotient. Restricting the whole source input to two varying coordinates is also not a valid new full-norm law. The exact metric and cap result is a test within the unchanged actor. It does not replace the source full law, identify its house-box \(\mathrm{boxDeg}\) with a quadratic norm, or control the charged post-calibration height.

## Unequal depths and one exact finite source price

The tangent coarea exponent also equals the length of the actual selected cap image when the three named depths are \((A,B,C)\). Indeed the dual of the intersection of the three named congruence kernels is obtained by adjoining the three read normals at the inverse depths. The literal orthogonal quarter-turn of the old coordinate plane sends each read normal to its corresponding primitive fibre tangent, up to \(7\)-units. Thus the same exponent \(\max(A+B-1,A+C,B+C)\) gives the finite image length and the inherited covolume comparison. No ambient independent norm is substituted in this argument.

There is also an exact **finite source box price**, for the explicitly normalized triple experiment alone. In the fixed source adelic model put \(S_d=\{(u,v,I):v=u+dI\}\), \(d\ge2\). Use unit radii for each named coordinate, and write \(B_2=\operatorname{boxDeg}(\mathbf1,\top_{W^2})\). Then
\[
  \operatorname{boxDeg}(\mathbf1,S_d)=B_2-\log d.
\]
Here \(\mathbf1\) denotes the radii, not logarithmic radii. To see the equality, the integral split coordinates of \(S_d\) are \((u,I)\). Projection to \((u,v)\) has determinant \(d\); the rational inverse \((u,v)\mapsto(u,v,(v-u)/d)\) fits the unit box, since its last row has coefficient-house sum \(2/d\). Its denominator-cleared numerator has determinant \(d\) in the split graph coordinates. Both integer projection/numerator maps are integrally equivalent to \(\operatorname{diag}(1,d)\). Let \(J\) be the actual normalized sum of cofinal local indices of that square matrix on the full rank module. From the [source ray lower inclusions](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Lattices/Defs.lean#L38-L42), \(J\ge\sum_P\alpha_P\operatorname{ord}_P(d)=\log d\).

The postcomposition index used here is additive in the cofinal limit for a square nonsingular postcomposition and a definable presentation with full output in its split coordinates. For the finite rays let \(C_N\) be the first image lattice plus the \(N\)-th ambient ball, and \(Y_N\) the inverse image of that ball under the square postcomposition, intersected with the top ball. Modularity gives the two truncated indices added, minus \(\operatorname{relVal}(Y_N,C_N)\). For fixed \(n\le N\) this defect is at most \((J_N-J_{N-n})+(I_N-I_n)\), where \(I_N\) is the truncated first index and \(J_N\) the truncated square index. The first difference follows from the [source truncated-index identity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/IntegralStructure.lean#L152-L164) with zero generic kernel; the second follows from \(C_N+B_n=C_n\). Let \(N\to\infty\), then \(n\to\infty\), using finiteness of the cofinal presentation indices. The integral graph split and retraction act inversely on the actual graph caps by laxness, so they add no index.

Now push each actual graph presentation forward by the projection. Its kernel is unchanged, it still fits, and its presentation degree increases by \(J\). In the other direction, lift each top-square presentation by the integral numerator of the inverse and multiply the original denominator by \(d\). It fits, has the same kernel, and its score changes by \(J-2\log d\). The [presentation degree and supremum](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Degree/SlopeInequality.lean#L301-L334) therefore give
\[
 B_2\ \ge\ \operatorname{boxDeg}(\mathbf1,S_d)+J,\qquad
 \operatorname{boxDeg}(\mathbf1,S_d)\ \ge\ B_2+J-2\log d.
\]
Together with \(J\ge\log d\), these force both equalities. This does not presume supremum attainment or identify the abstract scalar action with a classical lattice model.

The normalized collision \(d=63\) and control \(d=3\) differ by exactly \(-\log21\) in this finite graph box comparison. The actual normalized finite index at \(7\) differs by one uniformizer unit, since the nonnegative local lower bounds already sum to the full \(\log d\). **The unit-radius comparison is not the house price of the raw pole evaluations with factors \(s(-1),s(r)\) left in place.** Nor does the identity price the inherited quadratic form or the arity-one charged source fibre; it supplies a finite typed comparison on the chosen graph only.

## Raw pole factors in the declared source box

The separate unit-radius qualification above can be tightened by keeping the actual pole factors and declaring the corresponding raw box. Write \(a=s(-1)\), \(b=s(r)\) for \(r=-8\) or \(-2\), and \(g=\gcd(|a|,|b|)\). The raw graph has outputs \(U=au,\ V=b(u+dI),\ I\), with box radii \((|a|,|b|,1)\). Its primitive integral split coordinates are \(z=gu\) and \(I\): the coordinates \((U,V-bdI)\) are \((a/g,b/g)z\), with coprime integer coefficients, so a Bézout row recovers \(z\) integrally. This is a split graph in the source model, not an assumption that the old physical input image is primitive.

Let \(L=\operatorname{lcm}(|a|,|b|)\) and \(\lambda=L/g\). Map the raw graph to the unit square by \((U/a,V/b)\), using the **actual ambient** integral numerator \((LU/a,LV/b)\) and denominator \(L\). This preserves the row-house test for every presentation because it just rescales the two output rows. In split coordinates its numerator is \(\lambda\begin{pmatrix}1&0\\1&gd\end{pmatrix}\), of Smith factors \((\lambda,\lambda gd)\). The reverse map sends \((u,v)\) to the raw triple \((au,bv,(v-u)/d)\). Its actual ambient numerator at denominator \(d\) fits the declared box; in primitive graph coordinates its Smith factors are \((1,gd)\). The split coordinates are used to compute indices only, not to infer house fit from equality on a subspace.

If \(J_F,J_B\) are the respective cofinal indices, the two presentation inequalities give
\[
 B_2\ \ge\ \operatorname{boxDeg}((|a|,|b|,1),S_{\rm raw})+J_F-2\log L,
 \qquad
 \operatorname{boxDeg}((|a|,|b|,1),S_{\rm raw})\ \ge\ B_2+J_B-2\log d .
\]
The lower ray bounds are \(J_F\ge\log(\lambda^2gd)\) and \(J_B\ge\log(gd)\). Their sum reaches the maximum allowed by the two inequalities, so both indices attain these lower bounds and
\[
 \operatorname{boxDeg}((|a|,|b|,1),S_{\rm raw})=B_2+\log g-\log d.
\]
This derivation uses the same cofinal postcomposition identity and does not assume a separate diagonal box scaling law.

For the literal \(D=64n_i\) block, the two gcds are \(8\) and \(2\). The raw collision/control difference is therefore \(-\log(21/4)\), rather than the normalized \(-\log21\). The \(7\)-part still has precisely one index step, as the raw factors at these poles are units at \(7\). Globally the original held input has \(u=2(x-y)\), so in the primitive raw graph its image has \(z\in2g\mathbf Z\). That additional index is \(16\) or \(4\) and cannot be silently discarded when interpreting an old global cap. The exact source supremum is for the declared **graph**, not an optimization restricted to that old image sublattice and not a claim about the full original marked HN step or its inherited metric.

