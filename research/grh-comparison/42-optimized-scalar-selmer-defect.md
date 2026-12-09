# CP-060 / CB68 — Exact optimized scalar detector lifting defect

**Scope:** D/main, F0.5c. Keep the actual local primal and dual coefficient lattices, the distinguished AP70 marked plane, and the CB63 rational localization obstruction. This refines CB64's full-tuple integral-image lifting defect by imposing the marked plane and optimizing all off-place compensators and the undetected directions of the local marked functional. It neither proves rational transversality nor bounds the resulting actual defect or the independent real metric.

## 1. The actual scalar detector and its rational integral allowance

Fix an active coefficient prime \(\ell\), retained even \(k\ge4\), \(V=\operatorname{Sym}^k H_\ell(1)\), its lattice \(T\), its integral Tate dual \(T^D\), and the finite ramification set of CB63–64. Use the actual rational marked plane \(P_\ell=\operatorname{span}(\eta,H)\) and indexed three-class span \(W_\ell=\operatorname{span}(\eta,H,Z)\), with \(H,Z\) as in AP65/AP69. These have ranks 2,3 on the actual local inputs. We will not replace \(W_\ell\) by an abstract extension with arbitrary marking. To avoid a notational collision write \(\mathscr W=V/T\) for the discrete torsion coefficient.

Let
\[
 G_{\rm loc}=\bigoplus_v H^1(\mathbb Q_v,V),\qquad
 \Lambda_{\rm loc}=\bigoplus_v \operatorname{im}
      (H^1(\mathbb Q_v,T)\to H^1(\mathbb Q_v,V)).
\]
Write \(\Lambda_{\rm loc}^D\) for the corresponding free integral-image dual lattice. Rational and integral local Tate duality identify it with \(\Lambda_{\rm loc}^{\vee}\); this is the pairing at the *same* coefficient prime across the places of the fixed finite ramification set. At real places the rational summand is zero. In the discrete formulation include the modified finite-coefficient groups at infinity as in CB64.

Embed \(P_\ell,W_\ell\) into \(G_{\rm loc}\) at \(\ell\) with all other components zero; write these embedded spaces as \(P,W\). Take any \(z\in W\) with nonzero image in \(W/P\), including a rational representative of the actual reduced indexed generator if desired. Define the functional
\[
 g_z(y)=\langle z,y\rangle,\qquad
 \mathcal A_P=\mathcal A\cap P^\perp,\quad
 \mathcal I_P=\mathcal I\cap P^\perp .
\]
Here \(\mathcal A\subset\Lambda_{\rm loc}^D\) is the integral local-image lattice inside the rational annihilator of the full primal global localization, and \(\mathcal I\) is the actual image of the integral global dual group, exactly CB64. The annihilation constraints are imposed on the specified two-dimensional local plane, not on all global cup products. Consequently \(\mathcal I_P\) is the image of integral global pure dual classes satisfying the local marked rational annihilation, with local torsion representatives allowed to vary. It need not lift globally through AP83's mixed extension (CB51 excludes nonzero detecting pairings from that stronger lift).

Put
\[
 R_P=\operatorname{loc}H^1(G_{\mathbb Q,S},V)+P\subset G_{\rm loc},
 \quad
 C_P=\Lambda_{\rm loc}/(\Lambda_{\rm loc}\cap R_P).
\]
The intersection is saturated, and \(C_P\) is the actual quotient-image lattice in \(G_{\rm loc}/R_P\). Thus \(\mathcal A_P=C_P^\vee\) under rational local Tate duality. In particular
\[
 g_z(\mathcal A_P)=
 \begin{cases}
 0,&z\in R_P,\\
 \ell^{m_z}\mathbb Z_\ell,&z\notin R_P,
 \end{cases}
 \quad
 m_z=\operatorname{ord}_{C_P}(\bar z).                    \tag{68.1}
\]
The order of a rational vector in its full lattice means the largest exponent of \(\ell\) dividing it; it may be negative. The formula follows by extending a primitive lattice vector to a basis. For \(z\) supported at \(\ell\), noncontainment in \(R_P\) is exactly CB52.3/CB63.6, not a condition on only the indexed span. In particular \(\dim C_P\) alone does not determine it. This identifies the *rational-annihilator integral allowance* for the prescribed scalar without yet solving global integral lifting. It does not declare the real norm of \(C_P\) or any Selmer class to be one.

## 2. A smaller actual finite defect after scalar optimization

Use CB64's discrete groups
\[
 C=H^1(G_{\mathbb Q,S},\mathscr W),\quad
 C_{\rm loc}=\bigoplus_v H^1(\mathbb Q_v,\mathscr W),\quad
 \rho:C\to C_{\rm loc}.
\]
Let \(D\) and \(D_{\rm loc}\) be the respective rational-coefficient images; write \(A_0=\rho D\), \(A_1=\rho C\), and put \(A_1^0=A_1\cap D_{\rm loc}\). The quotient \(C/D\) is actual global \(H^2(G_{\mathbb Q,S},T)_{\rm tors}\) under the coefficient boundary \(\partial\). Keep the locally trivial torsion subgroup \(K_2\) of CB64, and the fine discrete kernel \(K_1=\ker\rho\).

For a rational subspace \(U\) of the embedded \(G_{\rm loc}\), write \(D_U\subset D_{\rm loc}\) for its image under the rational-coefficient-to-discrete map. It is the image of \(U\) modulo the *actual* local primal lattice. In particular \(D_P\subset D_W\), and \(D_W=D_P+D_{\mathbb Q_\ell z}\). Define the two relaxed discrete kernels
\[
 K_U^{\rm loc}=\rho^{-1}(D_U)\subset C,\qquad U=P,W.        \tag{68.2}
\]
These are defined in the actual discrete coefficient group, not just in the residual representation. Their localizations off \(\ell\) are zero in the full discrete groups, and the coefficient-prime localization lies in the prescribed divisible local image. Thus \(\partial K_U^{\rm loc}\subset K_2\) by the coefficient exact sequences. The inclusions
\[
 K_1\subset K_P^{\rm loc}\subset K_W^{\rm loc},\qquad
 \partial K_1\subset\partial K_P^{\rm loc}\subset
 \partial K_W^{\rm loc}\subset K_2
\]
show that the following is a finite subquotient of CB64.4.

**Theorem.** After optimizing the off-prime compensators and all local dual directions with the two marked constraints, the exact extra scalar lifting defect is
\[
 \boxed{\quad
       (g_z(\mathcal A_P)/g_z(\mathcal I_P))^\vee
            \ \simeq\
           \partial K_W^{\rm loc}/\partial K_P^{\rm loc}.
        \quad}                                               \tag{68.3}
\]
Pontryagin duals here use the discrete \(\mathbb Q_\ell/\mathbb Z_\ell\) pairing. In particular the group on the right is cyclic (possibly zero). It is independent of the choice of nonzero generator of the rational quotient \(W/P\).

**Proof.** In the perfect pairing of the free local dual lattice with \(D_{\rm loc}\), CB64.2–3 say \(\mathcal A=\operatorname{Ann}(A_0)\), \(\mathcal I=\operatorname{Ann}(A_1^0)\). For the second equality, take the restriction of \(\operatorname{Ann}(A_1)\) from the full compact dual of \(C_{\rm loc}\); the annihilator of its image in the dual of \(D_{\rm loc}\) is \(A_1\cap D_{\rm loc}\), by the double-annihilator identity. This is precisely where allowance for the local torsion representatives in CB64 is used. Pairing with all rational multiples of \(P\) modulo the integral lattice is equivalent to rational annihilation of \(P\), so
\[
 \mathcal A_P=\operatorname{Ann}(S_P),\quad
 \mathcal I_P=\operatorname{Ann}(T_P),\quad
 S_P=A_0+D_P,\quad T_P=A_1^0+D_P .
\]
The kernel of \(g_z\) on the compact local dual is \(\operatorname{Ann}(D_{\mathbb Q_\ell z})\). Therefore the annihilator of its intersection with \(\mathcal A_P\) is \(S_P+D_{\mathbb Q_\ell z}=A_0+D_W\). Applying duality to
\(\mathcal A_P/(\mathcal I_P+(\ker g_z\cap\mathcal A_P))\)
identifies its dual with
\[
                 \frac{(A_1^0+D_P)\cap(A_0+D_W)}{A_0+D_P}.
                                                               \tag{68.4}
\]
All sums of compact annihilators on the compact side are closed.

Every class in (68.4) has a representative in \(A_1^0\cap D_W\): if \(x=a+d_P=a_0+d_W\), then \(a-a_0=d_W-d_P\in A_1^0\cap D_W\) and represents the same class. Such a representative lifts to an element of \(K_W^{\rm loc}\). The kernel of this lift map onto (68.4) is exactly \((D\cap K_W^{\rm loc})+K_P^{\rm loc}\): if \(\rho(c)\in A_0+D_P\), subtract a member of \(D\) localizing to its \(A_0\) part; the difference is in \(K_P^{\rm loc}\), hence the member of \(D\) was in \(K_W^{\rm loc}\). The converse inclusion is immediate. Taking the coefficient boundary now gives (68.3) by \(\ker\partial=D\). Since the scalar image of the compact lattice is either zero or a fractional principal \(\mathbb Z_\ell\)-ideal, its finite quotient is cyclic; the transversality-failure case has zero defect as well. Finiteness also follows from the actual \(K_2\) inclusion. This proof optimizes the scalar, not the whole localized tuple.

### Exact scalar order and necessary costs

If rational detection holds, put
\[
 t_z=\operatorname{length}_{\mathbb Z_\ell}
       (\partial K_W^{\rm loc}/\partial K_P^{\rm loc})\ge0.
\]
Then the actual global integral detecting values are exactly
\[
                  g_z(\mathcal I_P)=\ell^{m_z+t_z}\mathbb Z_\ell.
                                                               \tag{68.5}
\]
The symbol \(t_z\) depends on the rational marked plane and three-class span rather than the scaling of \(z\). If the two boundaries in (68.3) agree, there is no *additional* integral-global scalar loss beyond (68.1). If they differ, the exact extra exponent is the length of their cyclic quotient. This can be much smaller than the full-tuple defect in CB64.4; no uniform estimate is asserted.

For example, normalizing a rational global detector to value \(1\) on \(z\) requires denominator exponent at least \(\max(0,m_z+t_z)\) when its denominator is measured in the actual global integral dual image lattice, and that exponent is attainable **in that denominator convention** whenever the rational transversality holds: take an integral class with evaluation generating (68.5) and divide by the necessary scalar (or multiply integrally when the generator has negative valuation). This does not optimize the separate local off-place norms, and not every rational class with integral localizations has an integral global representative. The local conductor test CB57 for reduced dual normalization, the two nonzero independent global cup defects AP92/AP97, and the non-de-Rham nature of the detector in CB60 still apply. In particular no equality of these costs with an independently defined real comparison is inferred.

Equations (68.1) and (68.3) give a more precise investigation target than bounding the whole global H^2 torsion: compute the saturated rational localization row on the actual indexed generator, then the two discrete boundary images under the relaxed local constraints (68.2). Every element contributing to the latter has finite order in the discrete cohomology and hence comes from some finite coefficient precision by the coefficient sequence. An actual finite-level algorithm must still supply the global cocycles, the images in the discrete local groups (not merely raw finite representatives), and a certification that the relevant boundary images have been exhausted. We have not executed such a global calculation for any Legendre fiber and do not assume eventual stabilization at a known uniform precision. Merely adding auxiliary good places or imposing the indexed three compensation equations is not a proof of (68.1)'s noncontainment.

## Verification and limits

check_class_anchor_selmer.js checks the finite analog of (68.4) by direct enumeration of annihilators and scalar images in the finite character group (Z/p^2)^2, p=2,3,5, with the specified cyclic generating vectors and nested groups. It does not compute actual global \(\mathscr W\)-cohomology, rational finite Selmer images or their boundary maps. The theorem is a Pontryagin-duality and exact-sequence deduction on CB64's actual local/global duality inputs (Milne, *Arithmetic Duality Theorems*, 2nd ed., I.2, I.4; source interfaces checked in CP-056/059). No independent lower bound on the actual marked quotient, no uniform bound on (68.5), no AP4 or RAG-P1.
