# CP397: the integral common-basis defect needed by a finite-stage exact mark

The [fixed-range source obstruction](cp397-exact-right-fixed-range-obstruction.md) distinguishes exact right marking from an ordinary defining witness. Here is a separate finite-stage test for attempts to realize the source pairing on **one actual DVR lattice**, with a sharp example on the original raw shear plane. It does not identify a finite native realization with the source by agreement of their cap images.

Let \(R\) be a discrete valuation ring, \(L\) its fraction field, \(\Lambda\) a full \(R\)-lattice in a \(d\)-dimensional \(L\)-space. Take two generic flags \(\xi,v\) with real jumps; at the tested right scale \(h>0\), suppose the right jumps of \(hv\) are integral. For an actual left subspace \(S\) of \(\xi\), the native pairing uses the relative length of the intersection of \(S\) with the right moved lattice versus its intersection with \(\Lambda\). This is the [finite DVR lattice pairing](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/Pairing.lean#L7-L14) with the [flag normalization](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Filtration/FiltrationPairing.lean#L123-L137). We divide by the actual rank \(d\) and test the right perturbation at scale \(h\).

Choose any full \(\Gamma\subseteq\Lambda\) admitting one integral basis adapted to both **generic** flags, and set \(D=\operatorname{length}(\Lambda/\Gamma)\). Such a generic common basis always exists for two flags over one field; scaling it into \(\Lambda\) need not give a small \(D\) or preserve any native marks.

## Defect bound, including signed jumps

Write \(E_\Lambda,E_\Gamma\) for the corresponding moved lattices of the right flag at \(hv\). The Rees sum construction gives \(E_\Gamma\subseteq E_\Lambda\), and their relative index is still \(D\). Indeed, for either starting lattice the integral intersections with a single flag are saturated, so one can choose its own integral basis adapted to that flag. Moving by \(hv\) shifts its determinant by the same negative sum of the right jumps, independently of the starting lattice. This argument allows signed integer jumps and does not assume the perturbation contains the unperturbed lattice.

For any left \(S\), each of the two comparison indices
\[
 d_0(S)=\operatorname{length}\big((S\cap\Lambda)/(S\cap\Gamma)\big),
 \qquad
 d_1(S)=\operatorname{length}\big((S\cap E_\Lambda)/(S\cap E_\Gamma)\big)
\]
lies in \([0,D]\) by injection into the corresponding ambient quotient. If \(\chi_\Lambda(S)\) and \(\chi_\Gamma(S)\) are the moved-versus-original relative lengths on \(S\), their difference is \(d_1(S)-d_0(S)\). On the entire space both comparison indices equal \(D\), so the constant baseline term in the left filtration trace cancels exactly, including for negative left jumps. Integrating the resulting error across the actual left jump spread \(R_\xi\) gives
\[
 \left|\,\frac{b_\Lambda(\xi,hv)}{dh}
          -\langle \xi,v\rangle_{\rm generic}\,\right|
           \le \frac{R_\xi D}{dh}.
\]
On \(\Gamma\) the expression is exactly the simultaneous-basis inner product, which is why the estimate uses a common basis, not separate integral bases of the two flags. Nonintegral right jumps would require a separately controlled rounding or a choice of integral stages; the statement here is at integral stages.

The constant is sharp already on the **original** CP397 \(U,V\) plane. At an odd prime where these are primitive coordinates use \(\Lambda=RU+RV\), left line \(S=LU\), right line \(T=L(U+\pi^mV)\), both with jump 1 and zero elsewhere. The largest common split sublattice is \(\Gamma=RU+R(U+\pi^mV)\) of index length \(m\). The moved intersection on \(S\) is \(\pi^{-\min(h,m)}RU\), since killing the \(V\)-component of the moved right vector requires its multiplier to be divisible by \(\pi^{(h-m)_+}\). The split generic pairing is zero. Thus the normalized excess is \(\min(h,m)/(2h)\), equal to \(R_\xi D/(dh)\) when \(h\ge m\).

### The minimum adapted index is a sum of nonprimitive joins

There is also a finite way to compute the smallest possible \(D\). Write the two increasing generic flags as \(L_i,R_j\) and let \(V_{ij}=L_i\cap R_j\), \(\Lambda_{ij}=\Lambda\cap V_{ij}\). For each grid cell put
\[
 S_{ij}=\Lambda\cap(V_{i-1,j}+V_{i,j-1}),\qquad
 \delta_{ij}=\operatorname{length}
       \bigl(S_{ij}/(\Lambda_{i-1,j}+\Lambda_{i,j-1})\bigr).
\]
Choose an integral complement in \(\Lambda_{ij}\) to the saturated sublattice \(S_{ij}\). The generic direct sum of these new cells is adapted to both flags, and their integral sum is a full sublattice \(\Gamma\subseteq\Lambda\). Inside a cell let \(D_{ij}=\operatorname{length}(\Lambda_{ij}/\Gamma_{ij})\), where \(\Gamma_{ij}\) consists of all the new cells northwest of \(i,j\), including that cell. Taking lengths in the two predecessor joins, whose intersection is the preceding diagonal cell, gives
\[
 D_{ij}=\delta_{ij}+D_{i-1,j}+D_{i,j-1}-D_{i-1,j-1}.
\]
Thus the full index is \(\sum_{ij}\delta_{ij}\). For any other simultaneously adapted sublattice the same recurrence has an additional nonnegative index of its new-cell image in \(\Lambda_{ij}/S_{ij}\). Therefore the displayed sum really is the least possible adapted index. This is a raw lattice sum, not an assertion that the chosen \(\Gamma\) keeps the original marks.

## A conditional test on actual factorial source stages

Suppose a proposed marked bridge really identifies the source pairing with a limit of such **common native** stages at \(h_k=k!\), with the actual ranks \(d_k\) used in the normalized traces. This includes identifying the generic inner product and the true moved-index pairing, not merely a marginal cap length. Apply the estimate to each stage with any actual common-adapted integral sublattice \(\Gamma_k\). For the original tail, a source point \(\eta\) in the exact right class has \(\beta_p(\eta,v)=N\), and the [exact-right inner-product bound](cp397-exact-local-right-fibre-fold.md) gives \(\langle\eta,v\rangle\le d(\eta,z)^2/2\). Hence if \(d(\eta,z)=\gamma\sqrt N\), a correctly normalized native realization must satisfy
\[
 \liminf_{\mathcal U}\frac{R_{\xi,k}D_k}{d_k h_k}
       \ \ge\ N\bigl(1-\gamma^2/2\bigr)
\]
whenever the stated stage pairings converge along the source ultrafilter. If \(R_{\xi,k}\le R_*\) uniformly, this gives the corresponding bound \(N(1-\gamma^2/2)/R_*\) on the normalized adapted index. If the spread grows, it is the product shown above that is controlled. A primitive common split or a small normalized index times spread cannot realize this particular marked pairing near the unboxed point. A fixed finite sublattice/index repeated through the factorial scales with bounded spread is a special case that fails.

This is a falsifiable condition on a proposed same-stage raw realization. It does not produce that realization, assume the source rank is fixed, or infer the original named cap or height from a common basis. It remains meaningful for variable-range limit witnesses; it is not an extra assertion of existence of an exact fixed-range one. Independent DVR and original two-line checks; no Lean compilation.
