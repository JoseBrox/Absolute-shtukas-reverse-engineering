# One split-place launch retaining the original CP397 tape

This verifies the **finite launch and absorption step**, using one enlarged instance of the old separately held CP397 chart, not a lift of the vanishing held coordinate on the literal chart intersection. The two ordered old \(7^4\) limbs survive unchanged through one integer-linear read of the new Gaussian actor. Neither the global rough-prime gain nor the large-characteristic Witt chain is established here.

## The exact launch fixture

Use the two [old independent held records](native-or3-fixed-seven-joint-control.md#one-actual-scalar-actor) \(k_0,k_1\) and their least-representative tape \(A=k_0+7^4 k_1\) uniform modulo \(R=7^8=5{,}764{,}801\). Enlarge the finite source pattern by independent finite records, *without replacing* the given \(k_0,k_1\) functions. The old fixture is its original factor of the enlarged pattern. We keep the original scalar cut at \(7\), not a newly selected scalar representing either limb.

Take \(K=\mathbf Q(i)\) with integral basis \((1,i)\) indexed by the two Galois elements, and a [split launch point](https://github.com/constantterm/gln/blob/2e2c0bfd/ForMathlib/NumberField/Prime/PadicPoint.lean#L48-L80) \(\ell=5\) given by the Hensel root with \(i\equiv 7\bmod25\). Write
\[
  Q=5{,}764{,}817,\qquad w=23,\qquad r=4608,\qquad B=2^r,\qquad q=Q^r .
\]
Here \(q\) is the **integer translation modulus**, not the split place. Choose one coordinate (\(\gamma\) a singleton) and the two-step ladder of ratio \(\ell=5\), with step \(\log 10\), scales \(1,10\), sheets identity and conjugation respectively, and \(n_0=n_1=2\). These satisfy the stated [ladder constraints](https://github.com/constantterm/gln/blob/2e2c0bfd/GaussianModel/AbcAndZeta/Zeta/ExplicitFormula/Defs.lean): each occupied sheet has total window count two, so \(e_+=e_-=2\) and the source \(N=(n_0+n_1)/[K:\mathbf Q]=2\). We have \(R\le B\), \(B^2\le q\), \(Q\le 2^w\), \(2\ell\cdot10\le 2^w\), and \(r=2(2+2)(w+1)^2\).

The elementary cutoff requirements in the source [IsLargePrime structure](https://github.com/constantterm/gln/blob/2e2c0bfd/GaussianModel/AbcAndZeta/Zeta/HeightLowerBound/Main.lean#L167-L189) hold: \(Q\) is prime, \(|\mathrm{disc}\,K|=4\), \(2\ell<Q\), and the basis-house threshold is \(25\). In this Gaussian frame the remaining residue-frame condition follows at every odd prime with the specified \(\mathrm{ActsAsPow}\): for a requested component put \(i\) in its geometric slot and zero in the other slots. Its values \(i,-i\) separate the two sheets modulo an odd prime, and the zero entries separate the other slots. The power identity on a sheet is precisely the identity \(\mathrm{ActsAsPow}\) on that sheet's input coefficient. See the [actual two conditions on the frame](https://github.com/constantterm/gln/blob/2e2c0bfd/GaussianModel/AbcAndZeta/Lift/DigitPoint/LocalFrame.lean#L14-L30) and their [sheetwise use](https://github.com/constantterm/gln/blob/2e2c0bfd/GaussianModel/AbcAndZeta/Lift/DigitPoint/LocalFrame.lean#L114-L130). This verifies a source-frame condition, not the upper height hypotheses of the prime-sum theorem.

## One product law and one actor

Let \(\mathcal S=\{q\}\cup\{1,\ldots,B\}\). Use the exact finite-box recipe of the [source construction](https://github.com/constantterm/gln/blob/2e2c0bfd/GaussianModel/AbcAndZeta/Zeta/HeightLowerBound/RandomVector.lean#L15-L49): an integral Gaussian coefficient box at each modulus \(m\in\mathcal S\). Adjoin independently both coordinates at \(m\ne R\), the imaginary coordinate at \(R\), and \(E=(e_+,e_-)\) in \((\mathbf Z/25)^2\). Set the one remaining Gaussian coordinate to
\[
  C_R=\left[A-\Re\sum_{m\ne R}U_m\right]_R ,
\]
where the bracket gives the least representative and \(U_m\) are the usual least-coordinate Gaussian lifts. Put \(U_R=C_R+i\,\Im U_R\), where the imaginary representative on the right is the independently drawn one. Let \(Z=(U_m)_{m\in\mathcal S}\) be the complete box record, \(U=\sum_m U_m\). Conditioned on all the fresh coordinates, \(C_R\) is a translate of the unchanged uniform \(A\). Thus the completed boxes have their **joint product law**, and \(E\) is independent of \(Z\). This only uses the two given tape limbs' uniformity and their independence from the fresh variables; it does not assert that \(A\) is uniform conditional on an arbitrary old sign or phase. All variables are actual functions on the old finite pattern enlarged using the same independent finite pattern rule as in the source.

For \(E\) choose integer \(a,c\) in \([-12,12]\) with \(a\pm7c\equiv e_\pm\bmod25\), and set \(W(E)=R(a+ic)\). This solves the required split residues of \(W\) itself, since \(R\equiv1\bmod25\) and \(14\) is a unit. Define the **same one actor**
\[
                       V=U+qW(E).
\]
At each individual source modulus \(m\), conditioning on its complementary boxes and on \(E\) leaves the usual uniform translation bijection in **both** Gaussian coordinates. This is the exact source UniformMod, not mutual independence of all the noncoprime reductions of \(V\). The functions \(V\bmod q\) and \(\Re V\bmod R=A\) both factor through \(Z\). Given \(Z\), the actual two split residues of \(V\) are the residues of \(U\) plus \(qE\); since \(q\) is invertible modulo \(25\), they remain jointly uniform. The original \(E\) in the absorption formula is the prescribed split table of \(W\), not a separately chosen table for a second actor.

The least-coordinate representatives give
\(\mathrm{house}(U)\le2\sum_{m\in\mathcal S}m\le4q\). The two Gaussian archimedean absolute values of \(W\) agree, and \(|W|\le12\sqrt2\,R<17R\). Hence for every sample
\[
  \mathrm{house}(V)\le q(4+17R)<25Qq
           =\exp((r+1)\log Q+2\log5).
\]
The usual separate intermediate bound on the source's standard small lift \(W\) is not asserted for this lift; the required **final bound on \(V\)** is proved directly. An exact elementary check divided \(Q\) by every integer \(2\) through \(2401\), checked all 625 pairs \(E\) and the inverse constants \(13=2^{-1}\bmod25\), \(9=14^{-1}\bmod25\), found maximum \(a^2+c^2=288\), and checked the affine transport covers all 625 output pairs (with \(q\equiv16\bmod25\)). These checks are finite; the full-box assertion follows from the translation argument and is not an enumeration of \(B\) boxes.

## Exact absorption and the original read

Let \(\zeta\) be the actual split-sheet digit point for the combined ladder profiles. Each sheet has two full intervals of ratio \(5\) on its stated scale, with no change of the old tape. The independent residue table of \(W\) supplies the [full-norm criterion](https://github.com/constantterm/gln/blob/2e2c0bfd/GaussianModel/AbcAndZeta/Lift/FullNorm/Criterion.lean#L52-L83); the indicator profile mass and entropy of \(E\) are both \(4\log5\). Thus the source [entropy and absorption argument](https://github.com/constantterm/gln/blob/2e2c0bfd/GaussianModel/AbcAndZeta/Zeta/HeightLowerBound/RandomVector.lean#L83-L107), with these actual local functions, gives
\[
              \zeta(V)\mathbin{\dot+}\operatorname{Info}(Z)
                = \operatorname{Info}(E,Z)
\]
in the same cone, and gives full norm for \(V\). This is an equality on the joint source launch, not one obtained from a comparison of separately supplied marginals.

In each of the [original separately held CP397 charts](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/aff8dfd7fd920155d39599ccd98f015ed6e04f30/research/intrinsic-comparison/cp397-shared-frame-and-held-reader-defect.md#L7-L35), use its actual unit tag: \(3012\) on one and its physical reflection \(2013\) on the other. The tag and tie maps base-extend with coefficient one; on either tag \(J=Y_{01}=0\) and the same literal \(Y_{23}\) reads \(V\) on the chosen coefficient line. More explicitly, on the old cyclic cut take the same top-depth point \(x_8\) of additive order \(7^8\), and its reductions \(x_h\). The calibrated ball multiplication at \(7\) makes the order of \(x_h\) exactly \(7^h\): otherwise multiplying the failed lower-depth order relation by \(7^{8-h}\) would kill \(7^7 x_8\). Since \(7\) is inert, the marked cyclic Gaussian line generated by \(x_h\) is isomorphic to \(\mathbf Z[i]/(7^h)\); any putative annihilator of smaller 7-adic order has a local unit factor and would lower the additive order. In these **actual marked cyclic lines**, the integer-linear read \((u+iv)x_h\mapsto ux_h\) commutes with every cap reduction and with the integral tag and reader matrices. Thus the old physical read is exactly \(A\bmod7^h\) through every \(h\le8\). At depth eight its least representative retains both limbs in order. This does not define a real-part functional on arbitrary carriers.

The two physical tags retain their original Gram \(3I_2\). The new separate source digit rays have squared norms \(2\log5\) and mutual pairing zero by full norm on disjoint sheets. A single scale \(\sqrt{3/(2\log5)}\) therefore matches the **two-ray** Gram. The scale is not inserted into the unscaled launch absorption identity. Neither the samplewise raw Gram of the Gaussian coefficients nor equality with the old anchored \(F_w\) positions is inferred.

In particular the real extraction is **not** a ring homomorphism, and does not intertwine the cube on the whole uniform Gaussian class. For example \(\Re((1+i)^3)=-2\), different from \(1^3\bmod49\). The old scalar Witt identity still runs on the unchanged *extracted* tape. The common raw intersection of the old two charts still kills \(Y_{23}\); none of these claims grows it a nonzero held image.

## Boundary of the result

This closes the finite split-launch actor, preservation of the specified old ordered cap records, and exact entropy absorption on one fixture. In particular it goes beyond supplying independent residues at a new place. It does **not** produce the charged near-height bounds of the rough global prime-sum theorem, the identification with an anchored old filtration point, an unramified launch at \(7\), or a vanishing chain. At the explicit \(n_i=2\) here the [ladder upper-package premise](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Zeta/CastelnuovoSeveri.lean#L35-L46) \(\exp(z/n_i)\le n_i\) fails. The actual old Witt congruence and the accepted fixed-seven charge remain separate controls. No Lean compilation is claimed.
