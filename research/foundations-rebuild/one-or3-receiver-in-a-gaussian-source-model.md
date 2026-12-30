# One marked OR3 receiver in a single Gaussian source model

This comparison is on one original receiver, not the entire sixteen-letter foundation. It uses a **supplied** Gaussian word profile in a fixed source model and then reads its real pairing from the cut-by-cut excess of the same original raw equations. It does not derive that word profile from the unlabeled equations or identify the whole source cap with a finite group.

## The exact source charts at two

Use the pinned GL(n) source over \(\mathbf Q\), a local degree family as in its hypotheses, and the actual chosen step lattices in its realization. Work at \(2\). Write \(B_n\) for the actual scalar ball at integral depth \(n\), and \(\lambda(U,n)\) for the lattice of the chosen generic scalar subspace \(U\); \(B_n\subseteq\lambda(U,n)\subseteq B_0\). Put \(C_n=B_0/B_n\) and \(U_n=\lambda(U,n)/B_n\), using the quotient of actual point groups. The source valuation at \(B_n\) is \(-n\). Its exact rank formulas need not agree with the cardinalities of literal finite subgroups of those point groups.

The scalar pivot is exact:
\[
 2^rB_0+B_n=B_r\qquad(0\le r\le n).
\]
Here is the calibration (using the [actual ball and twist rules](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Foundations/Place/Basic.lean#L23-L53)). The source order lower bound gives containment in \(B_r\). If its valuation were \(-r-\epsilon\) with \(\epsilon>0\), use \(2^{m-r}B_0\subseteq B_{m-r}\) and twist by \(m-r\) to obtain the same extra deficit in \(2^mB_0+B_{n+m-r}\). The actual local bordered row test \([2^m,1]\), with depth scores \(0,-(n+m-r)\) and zero Gaussian profiles, reads that value. The row is primitive since its second entry is one. Its global neutral test has value zero because the global zero box is a rational submodule and the smaller box lies inside it; the singleton product-formula inequality would require \((m+\epsilon)\log 2\le\log(2^m+1)\) for all integers \(m\ge r\), which is impossible. Strict valuation and containment give equality. This argument uses the order lower bound and the product formula, not a tacit equality of scalar multiplication and abstract twisting.

The valuation of the inverse image of \(B_n\) under \(2^r\) on \(B_0\) is then the valuation of \(B_{n-r}\) by modularity; the order lower bound gives containment of \(B_{n-r}\), and strict valuation gives equality. Thus \(C_n[2^r]=B_{n-r}/B_n\). For all \(U\), the actual ray transition and modularity give valuations
\[
  U_n[2^r]=(\lambda(U,n)\cap B_{n-r})/B_n,\qquad
 2^r U_n=(\lambda(U,n)\cap B_r)/B_n .
\]
For the second identity containment follows from lattice action by the scalar, and both sides have length \((n-r)\dim U\); for the first identity just intersect with the actual calibrated kernel. In particular the unnormalized length of \(U_n[2]\) is \(\dim U\). With the normalized source cap valuation one must multiply the length by \(n\).

## The same raw maps on each chosen cut

Use the literal AP-007.12b equations \(L:\mathbf Z^{64}\to\mathbf Z^{113}\), observation \(P:\mathbf Z^{64}\to\mathbf Z^2\), stable columns \(D=D_1^\mathsf T\), the old \(Z^\mathsf T\) tester columns, and the original return map \(R\). All matrices act entrywise on the same \(U_n\). Integer equations in the original Smith calculation give, for every coefficient module \(T\),
\[
 \ker_T L=D T^{16}\ \oplus\ Z^\mathsf T T[2]^2,\qquad
 PD=0,\quad PZ^\mathsf T=-I_2,\quad RZ^\mathsf T=0 .
\]
The two direct summands are literal: leave \(x\) on the common input, extract its torsion by \(-Px\), subtract that \(Z^\mathsf T\)-part, then invert the integral split map \(D\) on its image. This is not a decomposition into independently chosen output witnesses.

The generic kernel on \(U^{64}\) is \(DU^{16}\). Its actual cap is \(DU_n^{16}\): \(D\) extends to an integral unimodular basis, so both forward and inverse maps are lattice-compatible, along with product and bottom. This is an exact split computation, not a general rule commuting kernel and reduction. The finite cap kernel therefore has excess
\[
 E_n(U)=\operatorname{length}\bigl(\ker_{U_n}L/DU_n^{16}\bigr)
             =2\dim U .
\]
This is the actual truncated index of the same \(L\) on the chosen \(U^{64}\), equivalent to the cap-kernel distance with the source normalization.

Every strict depth projection \(U_h\to U_k\) is onto and sends the raw kernel only to its stable summand: it kills the \(P\)-visible two top bits. If instead one pulls back the hidden equations at depth \(k\) inside \(U_h\), then the possible \(P\) observations are \((2^{k-1}U_h)^2\); asking the hidden equations at full depth and relaxing only \(P\) gives \((2^kU_h)^2\). Indeed \(2P\) is in the integer row span of \(L\), the \(Z^\mathsf T\) columns attain the upper allowance, and the strict depth projection has kernel \(2^k U_h\). The length of the extra observation layer is again \(2\dim U\). The original return still kills those torsion columns. This distinguishes the native fresh-equation tests from stable lifting.

At \(U=\top\), choose one actual \(b\in B_0\setminus B_1\) and keep it for all \(n\). The point \(b\bmod B_n\) has exact order \(2^n\) by the scalar calibration. Multiples of \(b\) therefore faithfully embed the literal native point tower \(\mathbf Z/2^n\) in the source tower and commute with **all** the displayed integer operations and strict depth transitions. This is a distinguished point subgroup at the top cut, not one fixed point common to all moving cuts, and not the whole source object; the source has balls of strictly different valuation at every real intermediate depth.

## Real pairing read from the same raw excess function

Choose 64 distinct independent binary sites in one Gaussian chart, indexed by the original 64 raw word axes. This does not claim that 64 independent binary observations live on the original 64-element word alphabet. Each independent centered Gaussian has variance \(\log 2\). For a real stable coefficient vector \(a\in\mathbf R^{16}\), take the profile with coefficients \(D_1^\mathsf T a/\sqrt{\log 2}\) in these same named axes. Let \(F_a(t)\) be its upper step at \(t\), and use it as \(U\) in the preceding construction. The source chart gives \(\dim F_a(t)\) as the upper-tail probability of the corresponding Gaussian. Its variance is \(a^\mathsf T D_1D_1^\mathsf T a\). For the actual raw equations on these actual source cuts put \(E_n(a,t)=E_n(F_a(t))\). For each \(n\ge1\),
\[
 a^\mathsf T D_1D_1^\mathsf T a
    =\int_0^\infty t\,\big[E_n(a,t)+2-E_n(a,-t)\big]\,dt .
\]
This is the squared-norm layer cake with \(E_n=2\dim F_a(t)\). Atom endpoints do not change the integral. Polarizing the three curves for \(a,a',a+a'\) in the same fixed frame recovers the original real pairing; there is no separate fit of the norm from endpoint Smith data. This does not require the step-lattice rule to preserve arbitrary mixed intersections of unrelated cuts. In this fixed normalized word frame the Gram determinant is \(136080\).

The jointly read data are the **whole chosen cut family**, not the constant top-only excess 2. And the original word metric is a real input: it is not forced by even all coordinate subvolumes and finite maps. For example raw columns 42 and 46 of \(D_1\) (zero-based) agree and are nonzero. Ambient word metrics \(I\pm(E_{42,46}+E_{46,42})/2\) are both positive and have identical principal coordinate minors, but the restricted stable determinants are \(177660\) and \(94500\), respectively. They do not purport to preserve the original word equality normalization. This separates the actual bridge from inferring a metric by discarding the supplied frame.

The result gives an exact, marked cap/real test together on a single typed source model. It does not supply the global comparison for arbitrary marked families, identify the Gaussian model with the native space, or prove an effective global height inequality. Independent source and native-matrix audits; no Lean compilation.

[square and bordered realization](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Model/Gaussian/Degree/Realization.lean#L55-L85); [source product formula](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Model/Gaussian/ProductFormula/Defs.lean#L45-L56); [cap kernel versus reduction of generic kernel](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Model/Adelic/Lattices/StepLattice.lean#L51-L85); [source single-site binary variance](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Model/Adelic/Main.lean#L12-L26). The native pins are [AP-007.12b, actual raw receiver and Gram](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e1a0f5fa254a98a44a190d407d84498fa3b29cba/research/foundations-rebuild/the-integral-pencil-of-the-181-readers.md#L108-L139) and [the exact matrices and depth replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0f393b98f966e9a48aa042d21852684ad008264/research/intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.js#L490-L542).
