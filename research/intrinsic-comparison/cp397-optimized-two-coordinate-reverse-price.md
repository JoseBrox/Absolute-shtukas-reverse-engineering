# CP397: a priced two-axis graph tests reverse descent

This strengthens the [literal-row comparison](cp397-literal-reverse-price-and-short-slope.md) in one precise way. Here the price is the *optimized* zero-radius box degree of a specified two-coordinate subspace, not the price of an elementary row which could be dropped. This is still a typed two-coordinate test, not a result on the source's one-coordinate ordinary height envelope.

## A graph which has to keep its second coordinate

Work in the same fixed source over \(\mathbf Q(i)\). Use a fixed protected odd prime \(p\), \(W=\log p\), a fixed defining subspace \(A\) of the rank-one ambient space \(V\), and \(a=\dim A\) in the source rank. In two actual coordinate slots form
\[
 S_n(A)=\{(x,y):y-p^n x\in A\}=A e_1+\operatorname{Graph}(p^n I_V).
\]
Write \(D=\operatorname{boxDeg}_0\) in the appropriate arity. The source degree is the supremum of the degrees of presentations fitting the box. The optimized comparison satisfies
\[
 D(A)+D(V)-nW(1-a)-(1+a)\log(1+p^{-n})
 \ \le D(S_n(A))\
 \le D(A)+D(V)-nW(1-a).
\]
Here \(D(Ae_1)=D(A)\) by insertion into, and projection out of, the named coordinate, taking an arbitrarily small dummy-axis radius. The error is uniform after retaining the actual degree baseline.

For the upper, use the actual row \(\pi_2\) in the slope inequality. Its generic target is \(V\), its kernel is \(Ae_1\). At each place over \(p\), put \(d=n\operatorname{ord}_{\mathfrak p}(p)\). The target Rees condition is the shift \(d\,1_A-d\) relative to its original target filtration. To verify it, write \(\pi_2=(\pi_2-p^n\pi_1)+p^n\pi_1\). The first summand has generic image \(A\) on the graph; the second has the stated valuation shift. Equivalently pull back by the actual integral inverse shear \((x,y)\mapsto(x,y+p^n x)\) on \(V\oplus A\). At cap stage the first term lies in \(F_b\cap\overline A\) and the other in \(F_{b+d}\), where \(F_b\) denotes the original target step. Their sum lies in step \(b\) of \(F\mathbin{\dot+}(d\,1_{\overline A}-d)\), the two-jump formula. The trace against the top is \(d(a-1)\) since reduction preserves those ranks. Unit radii on the actual source coordinates and an arbitrarily small dummy radius give precisely the zero-radius box estimate on taking its limit. The normalized place weights sum the charges to \(nW(a-1)\). This upper bounds every fitted presentation, not just the one used below.

For the lower use the explicit numerator on \(A\oplus V\)
\[
 \begin{pmatrix}P&1\\0&P\end{pmatrix},\qquad P=p^n,
\]
with denominator \(P+1\). It fits the unit box; it is generically injective and has the prescribed image \(S_n(A)\). The integral target shear and an integral domain shear transform it to \((a_0,w)\mapsto(w,-P^2 a_0)\), with **integral inverses**. At the actual cap \(2n\operatorname{ord}_{\mathfrak p}(p)\) the second block vanishes modulo the cap and its generic image has rank \(a\); the first contributes no index. Thus the relevant degree index is at least \(2nWa\). Other places are nonnegative; no equality of finite-depth indices is assumed. The dimension in the denominator penalty is \(1+a\), so direct substitution gives
\[
 D(S_n(A))\ge \eta(0_2)-\eta(A\oplus V)-nW(1-a)
                         -(1+a)\log(1+p^{-n}).
\]
This implies the stated lower bound and shows the different roles of integrated degree and literal elementary price.

## Why the optimized lower bound retains the input baseline

The sharper lower uses additivity of the **full** index for \(f:U\to V'\) followed by an integral \(g:V'\to W'\) generically injective on \(V'\). It does not assert finite-depth additivity. At depth \(m\), let \(D_m=\lambda(V',m)\), \(E_m=f\lambda(U,m)+B_m\), \(K_m=D_m\cap g^{-1}B_m\), and write \(i_m\) for the corresponding truncated indices. Modularity gives
\[
 i_m(gf)=i_m(g)+i_m(f)-[\operatorname{val}K_m-\operatorname{val}(K_m\cap E_m)] .
\]
For \(r\le m\), set \(E'_m=D_m\cap(E_m\vee B_r)\). The ray transition and lax action on balls imply \(\operatorname{val}E'_m-\operatorname{val}E_m=i_m(f)-i_r(f)\). The residual \(K_m\) defect after replacing \(E_m\) by \(E'_m\) is at most \(\operatorname{val}(K_m\vee B_r)-\operatorname{val}B_r=i_m(g)-i_{m-r}(g)\), by the truncated-index shift with zero generic kernel. Taking \(m\to\infty\) first, then \(r\to\infty\), makes the combined error zero for the finite full indices. This uses actual balls and their transitions, not an assumed identity of rational multiplication with an abstract shift.

For a fixed defining \(A\), the fitted presentation \((A,p^N I,p^N)\) and full composition give an upper bound \(a\log p\) on the weighted full index of \(pI\) on \(A\): otherwise its fitted degree would grow without bound in \(N\). At each place over \(p\) the actual valuation-sized cap gives the reverse lower \(a\,\operatorname{ord}_{\mathfrak p}(p)\). Their weighted sum is already \(a\log p\); all other places are nonnegative. Thus equality holds over the full place sum, and composition gives the exact index for \(p^n I\). In the block numerator above the integral shears therefore give total full index \(2nWa\).

Choose near-optimal fitted presentations for \(A,V\) and expand them to a common denominator \(q\) using the existing box expansion lemma. Take their direct sum, apply the displayed block numerator, and use denominator \(Pq\). The previous kernel and additive \(\eta\) terms stay the direct sums because the final block is generically injective. The full index increases by \(2nWa\), and the denominator charge increases by \(nW(1+a)\). The output fits the common radius \(1+p^{-n}\); the exact box-radius law costs \((1+a)\log(1+p^{-n})\) when returning to the unit box. Take the suprema. This proves the claimed optimized lower bound with \(D(A)\) retained. That baseline is essential: along moving \(A_k\) it need not be bounded, even though the residual error after subtracting it is uniform.

## A rank drop cannot now be hidden by choosing a new presentation

Let \(\Phi\) be the equal-copy embedding, with two copied branches exchanged by \(\sigma\), and \(r\) a proposed fixed stagewise reverse on the named subspaces. In the [earlier two-row test](cp397-literal-reverse-price-and-short-slope.md), take the branch threshold \(A\) with actual complement \(C\), \(B=\Phi rA\), and \(S=A\vee B\). When the tested complementary meet, join, and left-inverse identity are preserved, one of the **fixed** two named tests \(U=C,S\) must lose rank \(\delta\ge d_{\rm lat}(A,\sigma A)/6>0\). Now demand that the arity-two reverse transport the same graph syntax, \(S_n(U)\mapsto S_n(rU)\), retaining the actual fixed row \(p^n I\). The estimate above forces an increase of the negative optimized box degree of at least
\[
 nW\delta+C_{U,r},
\]
with \(C_{U,r}\) independent of \(n\). Thus changing to a different presentation **of the same returned graph** cannot remove the positive linear price loss. For each fixed reverse and tested step, one may take \(n\) arbitrarily large, independently of any chosen coefficient bound.

Equivalently as a finite-stage stress probe, give the indicator flag of \(S_{n_k}(U)\) one jump of size \(k!\), with \(n_k=\lfloor Jk!\rfloor\) and \(J>0\) fixed. Its normalized arity-two Lovász cost increase tends to \(JW\delta\). This only compares the specified representative sequences. It does not assert ordinary metric convergence to the literal original scalar, and it does not give a new witness or lower bound for the source \(H_\Lambda\). The source \(\operatorname{FiltrationCone}\) and its ordinary witnesses use \(M.\operatorname{Sub}(\mathrm{Unit})\), not these two outer coordinate slots. There is also no uniform claim over arbitrary moving \(A_k,r_k\) from a fixed-\(A\) error constant.

There is a moving-stage version under a **relative** price premise. Define the incremental graph tariff
\[
 \rho_n(A)= D(A)+D(V)-D(S_n(A)).
\]
The sandwich gives \(\rho_n(A)=nW(1-a)+\varepsilon_{A,n}\) with \(0\le\varepsilon_{A,n}\le2\log(1+p^{-n})\), uniformly even for moving \(A\). At each stage the same complementary-meet/join/return argument gives a rank drop on one of \(C,S_n'\), where \(S_n'=A\vee\Phi r_n A\). Requiring this explicit relative tariff nonincrease up to \(o(n)\) on both diagrams is impossible: one inflates by at least \(nW d_{\rm lat}(A,\sigma A)/6-2\log(1+p^{-n})\). This comparison allows the second source step to move, but it does not follow from independent one-sided control of two **raw** height budgets. The actual input baseline has been deliberately subtracted.

This excludes a reverse preserving the specified kernel/join/row/left-inverse diagram together with optimized two-coordinate box prices. It does not exclude a different joint price construction, a one-coordinate witness-specific descent, or equality of the ordinary envelopes outside their known short-slope interval. Two independent mathematical audits; no Lean compilation.

[normalized box radius and slope estimate](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Degree/SlopeInequality.lean#L337-L451); [typed Rees maps](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/Pairing.lean#L167-L255); [actual cap lengths and index](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/IntegralStructure.lean#L48-L84); [place reduction shift](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/Reduction.lean#L111-L138); [source arity-one filtration type](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/RankModule/Filtration.lean#L34-L43); [ordinary cone and representatives](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/Defs.lean#L135-L139).
