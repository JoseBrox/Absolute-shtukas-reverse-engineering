# CP397: the unboxed source point is not natural under literal block projections

This is a fixed-actor interface test for the new [common raw graph](cp397-literal-shear-place-boundary.md) and the [original moving cap](cp397-moving-cap-exact-source-pairing.md). It takes the very same old integer streams, without changing the sample or dropping the old tags. It concerns a source map that respects specified conditional projections or finite read dependence. It is not a no-go for an arbitrary map equipped with the joint unboxed record.

Let \(p\) be one of the tested odd primes, \(H\ge1\), \(m\ge0\), \(Q=p^H\), \(d=p^m\) and \(N=H\log p\). Write the original balanced and ordinary streams in the two original \(H\)-digit blocks,
\[
 X=X_0+QX_1,\qquad K=K_0+QK_1,\qquad Y_m=X+dK.
\]
The four blocks are independent, each uniform modulo \(Q\); the \(X_i\) are the balanced representatives. The physical output is \(KU+Y_mV\) on the literal old plane. The centered raw random vector on the original sample, with the original inherited physical Gram, is
\[
 F_m=(K-\mathbf E K)(U+dV)+XV .
\]
On the source side use the actual unboxed \(y_m=\zeta_b(Y_m)\) with the original \(H\)-digit full-period profile \(b\). Its squared generic norm is \(N\). No equality of these two notions of norm is assumed.

## All four blocks matter to the source projection

Omit any one block and let \(R\) contain the other three. In \(Y_m\) the omitted block has a nonzero integer coefficient and is independent of \(R\). It has full norm at \(b\) by [the period-sum uniform rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L388-L418). Multiplying it by its nonzero coefficient does not change this generic point or its full norm, by [the actual digit scaling rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L143-L148). The remaining part of \(Y_m\) factors through \(R\). The [independent-shift theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L144-L160) therefore gives
\[
 \langle y_m,\xi\rangle\le0
 \quad\text{for every source point }\xi\text{ depending on }R .
\]
For centered points this is equality by [full-norm acuteness](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L247-L253); dependence on \(R\) here is finite, by the original finite sample. In particular the actual [conditional source projection](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/ConditionalProjection.lean#L139-L159) of \(y_m\) onto \(R\) is zero, even without imposing centering on its competitors: \(d(y_m,\xi)^2\ge N+\|\xi\|^2\). The same holds for any smaller named subset of the four blocks. In particular the actual least-box point \(v_m=\mathcal I(Y_m\bmod p^H)\) depends on \(R=(K,X_0)\), and is fixed by that projection, even though its right class equals that of \(y_m\). The conditional projection statement concerns the generic metric, not their common right pairing.

The centered raw \(F_m\), in contrast, is exactly the sum of its four independent one-block components. For the actual observer \(R=(K,X_0)\), its ordinary conditional projection \(P_R F_m\) retains the full \(K\) term and \(X_0 V\), and discards exactly \(QX_1 V\). The original raw values are \(u=\|U\|^2=19898\), \(j=\langle U,V\rangle=-960\), \(v=\|V\|^2=5123047750\). Since the variance of a complete uniformly packed \(k\)-digit integer is \((p^{2k}-1)/12\),
\[
 \epsilon=\frac{\|F_m-P_R F_m\|^2}{\|F_m\|^2}
   =\frac{Q^2 v}{(1+Q^2)(u+2dj+(d^2+1)v)}.
\]
In particular \(0<\epsilon<1\) and \(\epsilon=O(p^{-2m})\) uniformly in \(H,p\) in the stated format. The same raw Gram is inherited on the literal \(U,V\) plane of the common graph.

## Consequences for a source map on these named reads

Normalize the raw domain by one scalar so that \(\|F_m\|^2=N\). A map on these two raw test points \(F_m,P_R F_m\) that sends \(F_m\) to \(y_m\) and sends the second point to an \(R\)-dependent source point has Lipschitz constant at least \(\epsilon^{-1/2}\). Indeed its image distance is at least \(\sqrt N\), while their raw distance is exactly \(\sqrt{\epsilon N}\). If in addition the image of the second point has its original normalized raw norm, the lower bound is \(\sqrt{(2-\epsilon)/\epsilon}\). Thus no uniformly Lipschitz dependence-preserving transport can send the original actor to this unboxed \(y_m\) at the cutover \(m=H\) or beyond. This does not assume the map is linear. Without exact read dependence, the image of \(P_R F_m\) still has distance at least \(\sqrt N-L\sqrt{\epsilon N}\) from the \(R\)-dependent cone for an \(L\)-Lipschitz map taking \(F_m\) to \(y_m\). Rescaling the two raw test points by different scalars or changing the declared source profile would be a different test.

Likewise an assembly into the independent product of the four single-block source cones alone cannot yield this \(y_m\): the product projections retrieve its four components, whereas here all four are zero and \(y_m\ne0\). The missing part cannot be supplied by taking the sum of four separately returned block points. This is a joint-dependence statement; we do not define or assume a linear orthogonal-interaction decomposition of the whole filtration cone.

## A necessary depth bound for the full literal cap

The absolute native \(p^h\)-cap of the **whole** raw \(U,V\) column, with \(m\) specified, carries exactly the data \(R_h=(X\bmod p^h,K\bmod p^h)\). Its named reads recover \(K\) and \(Y_m\) (use \(\kappa\) and \(T=4Y_m\), with 4 a unit at the tested primes), and the shear reverses modulo \(p^h\). Conversely those same two residues determine every physical coordinate of \(KU+Y_mV\bmod p^h\) and its named readings. This assertion is about the declared column and its actual cap, not the ordered factors as additional separately readable source data.

Put \(n=(2H-h)_+\). For \(h<2H\), the actual higher balanced and ordinary blocks \(X_u,K_u\) are independent of \(R_h\), each uniform modulo \(p^n\). The omitted contribution to \(Y_m\) is \(p^h(X_u+p^mK_u)\). If \(m\le n\), split \(X_u\) at \(m\) in its balanced digits. Its low block is independent of the remaining sum, which is uniform modulo \(p^n\) after adding \(K_u\). Thus the omitted parenthesis is uniform modulo \(p^{n+m}\); for \(m>n\) we use its uniformity modulo \(p^n\). Let \(s=\min(H,n+m)\) in the former case and \(s=\min(H,n)\) in the latter (take \(s=0\) if \(h\ge2H\)). For the actual first \(s\) digits \(y_s\) of the source profile, this is independent full-norm noise after scalar invariance. Consequently \(\langle y_s,\xi\rangle\le0\) for every \(R_h\)-dependent source point. The same-actor full-norm profile identity gives \(d(y_m,y_s)=\sqrt{(H-s)\log p}\). In the CAT(0) cone the four-point Cauchy–Schwarz inequality gives \(\langle y_m,\xi\rangle-\langle y_s,\xi\rangle\le d(y_m,y_s)\|\xi\|\). Substitution into the squared-distance formula yields
\[
 d(y_m,\xi)^2\ \ge\ s\log p+
 \bigl(\|\xi\|-\sqrt{(H-s)\log p}\bigr)^2 .
\]
Whenever \(s=H\) this gives the exact nearest distance \(\sqrt N\), attained by zero. This includes \(h\le H\), but also some deeper cap regimes: at \(m=n\) with \(H/2\le n<H\), for example, the whole projection is still zero at \(h=2H-n>H\). Relative radius \(o(\sqrt{H\log p})\) on the same actor using only such a cap requires \(h\ge 2H-o(H)\). At \(h=2H\) the complete finite integer tape itself is available, so this is not a failure of the full joint record. No assertion about equality at an intermediate depth, a source-height-zero minimizer, or an exchange of limits is implied.

### The asymptotic whole-cap depth is sufficient as well

For \(H\le h\le2H\), let \(X_\ell,K_\ell\) be the actual low \(h\) balanced and ordinary digits read by this **whole** cap, and set \(\widetilde y=\zeta_b(X_\ell+p^mK_\ell)\) on the same original sample and with the same profile. The difference of the two integers is \(p^h(X_u+p^mK_u)\). For \(n=2H-h\) its entropy is at most \(2n\log p\), because the omitted pair of blocks has just \(p^{2n}\) values. In fact its support has cardinality \(A+(A-1)\min(p^m,A)\) for \(A=p^n\), by the union of \(A\) intervals of length \(A\) starting \(p^m\) apart. The [source error-entropy bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L150-L161) therefore gives
\[
 d(y_m,\widetilde y)\le 2\sqrt{2n\log p}.
\]
The two integers have the same uniform \(Y_m\bmod p^H\), so the original right-period theorem gives exactly the same right class and moving local contact. This is a finite actual competitor, not a rescaled native metric or a rounded independent sample.

Combining the lower bound above (which has \(s\ge n\)) and this competitor, the infimal relative generic error using that whole cap lies between \(\sqrt{n/H}\) and \(\min(1,2\sqrt{2n/H})\). Thus \(h\ge2H-o(H)\) is both necessary and sufficient for vanishing relative generic error, uniformly in \(m\). The extra generic approximation costs neither an auxiliary prefix nor a change of the originally compared right class. It does not assert an exact intermediate distance, a scalar-only cap, a cofinal point, or a zero-height witness preserving the same right class.

This rules out a natural class of read-dependent, stable source maps even on the now compatible native graph, and distinguishes what a genuinely joint source construction must retain. It does not exclude comparisons that explicitly keep more data and do not intertwine these conditional projections. Exact finite variances and primary source hypotheses reviewed independently; no new Lean compilation.

The companion [augmented prefix comparison](cp397-augmented-source-height.md) constructs a useful joint witness after an explicit extra prefix is kept. The generic projection obstruction is for the unaugmented point discussed here.

Replay the finite variance, omitted-residue and wrap arithmetic with `node computations/support/cp397-native-source-interface.js`.
