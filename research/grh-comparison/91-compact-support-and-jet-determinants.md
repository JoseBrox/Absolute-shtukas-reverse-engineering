# AKS30 / CB98 — Exact relative jet determinant and compact-support readout lattice

F0.7a / F0.5c-D, CP-076. Base CP-075 fe7edd100086ebc59155a2a1f6a500ad7216df56. Use the actual AP70 two-top extension, CB38–41/49/51/76, AKS24–27 and E21/RA172 at the pinned E21 head 2fd11edf4b9d52b0bc7f818b5b7c72b1e32ed52a. The two results below identify genuine finite correction and compact-support objects. They do not impose an independent degree inequality as an axiom.

## AKS30. Exact signed determinant of the retained-jet comparison

Use AKS25–27 at the fixed coefficient prime \(\ell\), with \(\ell=2\) for AT-1. Let \(i:U\hookrightarrow J\) be the actual local retained-jet inclusion at a finite residue prime \(p\). Use an order-\(L\) jet with \(L\ge1\) at the matching prime and the full-rank first-order isogeny of AKS26 at the odd places of AT-1 with coefficient 2. Over \(R=\mathbf Z_\ell\) write \(U^{\rm sat}=J\cap i(U_{\mathbf Q_\ell})\), \(F=U^{\rm sat}/i(U)\) finite, and \(A=J/U^{\rm sat}\) free. These are the actual coefficient lattices, not optimally metrized replacements.

With Tate dual notation \(D=\operatorname{Hom}_R(-,R(1))\) for free lattices, put \(F^\sharp=\operatorname{Hom}_R(F,\mathbf Q_\ell/\mathbf Z_\ell(1))\). Dualizing the two actual exact sequences gives

$$
0\to A^D\to J^D\to (U^{\rm sat})^D\to0,
\qquad
0\to (U^{\rm sat})^D\to U^D\to F^\sharp\to0 .
$$

The second uses the elementary Ext sequence over the DVR. Applying local cochains and the composition triangle gives, for the actual local comparison cone,

$$
R\Gamma(\mathbf Q_p,A^D)[1]\longrightarrow
\operatorname{cofib}\big(R\Gamma(\mathbf Q_p,J^D)
                       \to R\Gamma(\mathbf Q_p,U^D)\big)
\longrightarrow R\Gamma(\mathbf Q_p,F^\sharp).
$$

The finite term has Euler length zero at \(p\ne\ell\), and \(-\operatorname{length}_R F\) at \(p=\ell\) (over a finite extension of the matching local field multiply by its absolute degree). This is the finite local Euler characteristic, not an assumption of acyclicity of the individual integral groups. With the convention that a generically acyclic complex has arithmetic degree equal to its signed torsion length times \(\log\ell\) in the canonical generic determinant trivialization, the finite factor has lattice \(\ell^{\operatorname{length}F}R\) at the matching prime and the unit determinant lattice off it.

In particular the entire finite factor of the global-relative comparison of AKS27 at coefficient 2 and weight four has **signed** exponent \(-9\) for the first matching-place jet and zero if the full matching-place jet is used. The odd-place index lengths 12 and 34 have zero signed Euler contribution in this particular relative comparison cone, even though their actual coefficient lattices and integral clearing exponents remain different. We have not made their individual positive norm costs zero. No finite correction is added twice. This is a genuine relative determinant of a perfect cone (a finite direct sum of bounded perfect local cochain cones); it does not require the entire modified-real global cochain complex at 2 to be bounded perfect.

There is also an exact description of the free quotient contribution that cannot be omitted from that determinant. At a matching prime use the bottom filtration of the actual symmetric relation jet. Put \(l_j=\min(j,L)\) and

$$
m_j=\sum_{i=0}^{l_j}(j-i+1)-3,\qquad 2\le j\le k .
$$

The quotient \(A_{\mathbf Q_p}\) has graded pieces of multiplicity \(m_j\) and Tate weight \(k-j+1\). Indeed the degree-zero and degree-one top blocks are filled by the original three channels, and in top degree \(j\ge2\) the independent image has rank three by AKS25. Counting the remaining monomials of \(X,Y,Z\) with relation-degree at most \(L\) proves the formula. Choose the canonical saturated intersections of the rational bottom filtration with \(A\); the resulting free graded lattices have scalar Tate action. Thus the determinant of \(R\Gamma(\mathbf Q_p,A^D)[1]\) is the product of the determinants of the **actual** Tate-graded lattice cochains (with weights \(j-k\) and their actual multiplicity lattices), shifted by one. This follows by the determinant functor on each exact triangle and uses no integral splitting of the Galois extension. It is not a reason to identify those multiplicity lattices at all coefficient primes or to erase their real determinant.

At weight four and \(L=1\), \(m_2,m_3,m_4=(2,4,6)\), rank \(A=12\). Since the dual of the top weight-one quotient contributes the six trivial invariants, and every other dual graded piece has negative weight, \(\dim H^0(\mathbf Q_2,A^D_{\mathbf Q_2})=6\). Local duality gives \(H^2=0\) (all primal grades have positive weight), and the local Euler characteristic gives \(\dim H^1=18\). Thus the rational comparison cone has dimensions 6 in degree -1 and 18 in degree 0. For the full matching-place jet the multiplicities are \((3,7,12)\) and the quotient has rank 22; the finite saturation charge is zero but the free quotient is larger. These are actual determinant factors of the retained-jet comparison. They show exactly why the finite signed cancellation does not transfer the independent base determinant of AKS24 to the full original marked coefficient.

## CB98. The compact-support detector as an exact common rational evaluation line

### 1. Integral compact-support duality and the actual mixed quotient

Use the actual AP70 mixed extension \(\mathcal T_\ell\) of the pure coefficient \(T_\ell=\operatorname{Sym}^k T_\ell E(1)\) by the two marked trivial tops, with connecting columns \(D_k\eta,D_kx_K\). Work with the finite ramification set \(S_\ell\) containing the coefficient prime, the actual ramification of these chosen marked classes, and the infinite place. In particular use the original set of RA172 on AT-1 at coefficient 2. Use precisely its indexed integral-image lattice; no global ramification enlargement for an unrelated class is asserted. For general all-place statements use AP70/CB41's actual common indexed lattice inputs with the chosen cleared classes on the corresponding finite ramification sets.

Let \(Q=B/K\) of CB38 denote the rational marked line, with basis \(\bar z\) of \(f\)-coordinate one. Let

$$
G_\ell=H^1(G_{S_\ell},\mathcal T_\ell)/\mathrm{torsion},
\qquad Q_\ell^0=G_\ell\cap Q_{\mathbf Q_\ell}
$$

under the actual rational injection of AP70. AP70.3 identifies this intersection exactly with the CB41 quotient-image lattice. The proof uses the actual coefficient long exact sequence and torsion-freeness of \(H^1\) of the two trivial tops; it works on the chosen finite ramification set with the corresponding indexed lattice. In particular \(Q_\ell^0\) is saturated in \(G_\ell\).

For precision about integral global duality, finite coefficient compact-support duality uses the real modified cochains at 2, as in RA172. See Milne, *Arithmetic Duality Theorems*, II §2, equation (4), and II Corollary 3.3, printed pp.165,176–177 (checked page images). For finite locally constant coefficient on the open of the ring of integers where its order is invertible, the dual coefficient is its Tate dual, and the degree-one ordinary and degree-two compact-support groups have perfect finite pairings. The trace is compatible with local invariants. Passing to the integral lattice gives the exact sequence

$$
0\to \big(H^2(G_{S_\ell},\mathcal T_\ell)_{\rm tors}\big)^\vee
 \to H^2_c(G_{S_\ell},\mathcal T_\ell^D)
 \to \operatorname{Hom}_R(G_\ell,R)\to0 .
$$

Here the first dual is the finite Pontryagin dual, and the last arrow is the actual pairing. To see the sequence, take the coefficient exact sequences
\(0\to H^1(\mathcal T)/\ell^n\to H^1(\mathcal T/\ell^n)\to H^2(\mathcal T)[\ell^n]\to0\)
and use multiplication-by-\(\ell\) inclusion at the finite coefficient level. In the direct limit the left group is \(H^1(\mathcal T)\otimes_R\mathbf Q_\ell/\mathbf Z_\ell\); the right group is the finite torsion of \(H^2\), with the connecting maps compatible with the inclusions. Finite duality and the inverse limit give the displayed sequence. The groups in these degrees are finitely generated for a finite ramification set (as in CB63–64); finite compact-support cohomology has the Mittag-Leffler property in the inverse system, so no additional limit term occurs in degree two. This degree-wise argument does not assert perfection of an arbitrary untruncated real-modified complex. The corresponding local argument gives the surjective local map from integral dual \(H^1\) onto the full lattice dual of the free primal \(H^1\).

Consequently restriction of **all** compact-support degree-two classes to the actual global marked line has image exactly

$$
D_\ell^{\rm full}
=\operatorname{im}\big(H^2_c(G_{S_\ell},\mathcal T_\ell^D)
                        \to Q_{\mathbf Q_\ell}^\vee\big)
=(Q_\ell^0)^\vee .
$$

Indeed every integral functional of the saturated line extends to the free global lattice. This statement concerns the actual restriction of the pairing, not a replacement of the compact-support representation by a free rank-one coefficient. The finite torsion and all cohomological connecting maps remain present.

### 2. Exact boundary-supported readout, including the original dyadic normalization

Let \(L_v=H^1(\mathbf Q_v,\mathcal T_\ell)/\mathrm{torsion}\) be the local primal free lattice. The boundary map from local dual tuples into compact-support degree two is, on their free evaluations, precisely the transpose of localization \(G_\ell\to\bigoplus_v L_v\). This follows from the compact-support triangle and the compatibility of the trace with local invariants. Thus its restriction to \(Q_{\mathbf Q_\ell}\) is computable without a global degree-one dual lifting problem.

At an active matching coefficient prime on the actual Tate domains of AP65, let

$$
t_\ell=\operatorname{ord}_{L_\ell}
                    \big(\operatorname{loc}_\ell(\bar z)\big).
$$

This order is finite on those nonvanishing domains, possibly negative for a rational \(\bar z\). The local dual functional lattice gives *exactly* the ideal \(\ell^{t_\ell}R\) of evaluations on \(\bar z\). Indeed divide the actual local vector by its exact power to make it primitive and extend that vector to a basis. Local integral duality realizes the corresponding coordinate functional by an actual integral dual cohomology class. Its pure restriction annihilates both original connecting marks by the local mixed extension exact sequence. Conversely every integral local dual has evaluation in the asserted ideal. The compact-support boundary class therefore attains that order on the original global marked line, preserving the two local marked zeros. No artificial evaluation row is adjoined.

At nonmatching active residue places the local rational pure \(H^1\) is spanned by the nonzero class of \(\eta\) by CB51. Its image in the actual mixed coefficient is zero. At potentially good residue places off the coefficient prime the pure local \(H^1\) is zero by that same argument. The real local cohomology contributes only torsion here. Thus on the global indexed marked line every off-coefficient local primal free image is zero, and allowing arbitrary integral boundary tuples does not improve the above ideal. This does not say that the entire mixed local \(H^1\) at those places is zero. This argument assumes the actual rational local coefficient of CB51 on the places considered; no extra auxiliary ramification assumption or nonzero inactive-place localization is inferred.

The order \(t_\ell\) is precisely the order in the actual **mixed** image lattice of AP70.4–5/CB49, not the pure zero-valuation quotient order. For example, using the signed \(X,Y_1,Z\) and \(u\) of CB39 with a nonselected \(n_j\) unit at the active prime, the image of the \(f\)-coordinate-one vector is \((1-u/2)Z/n_j\) up to the prescribed signs. CB49.3 therefore gives the exact exterior-order test for \(t_\ell\) when the multiplier is a unit. At good-normalization odd primes of weight four and depth 1 or 2 outside the stated fixed denominator exceptions, CB39 gives a primitive quotient, and AP70.5 has no additional index since \(D_4d'\) is a unit. Thus \(t_\ell=0\) there.

On the fixed AT-1 dyadic fiber, CB76 gives the actual primitive local triple \(\eta,H',Z'\), with \(\eta\) of valuation-coordinate one and \(Z=Q_4 Z'\), \(v_2(Q_4)=1\). The actual mixed quotient by the rational marked plane has primitive \(Z'\) as image (by the primitive triple and AP70's integral exact sequence). The multiplier \((1-u/2)/n_j\) is a 2-adic unit since \(v_2(u)=5\). Hence the exact compact-support boundary evaluation ideal on the **unscaled rational** \(f=1\) basis is

$$
\boxed{D_{2}^{\rm bdy}(\bar z)=2\mathbf Z_2.}
$$

In particular for the integral class \(D_4\xi_j\) the exact ideal is \(D_4\cdot 2\mathbf Z_2\), agreeing with RA172's value, and for its further reduced-prime multiple the order rises by one. The use of rational \(\bar z\) does not assert it is an integral global class. No global dual of degree one with the two exact zeros is constructed, and no unknown \(b,d\) digit is inferred from this evaluation. This removes any ambiguity about the actual local normalization of the new degree-two detector.

### 3. Exact finite-real line comparison and its limitation

Write \(Q_\ell^0=\ell^{a_\ell}R\bar z\). On the stated common all-place indexed inputs of CB41 the finite lattice discrepancy has finite support. At each active matching prime where the above actual boundary class is nonzero, use the evaluation lattice \(D_\ell^{\rm bdy}=\ell^{t_\ell}R\bar z^\vee\). Its inclusion into \(D_\ell^{\rm full}\) has exact index exponent \(a_\ell+t_\ell\ge0\), by the integral localization pairing. At other coefficient primes use the full compact-support evaluation lattice, not an assumed nonzero boundary localization. In the reduced modified line \(M\) of CB41, \(M_\ell=\ell Q_\ell^0\) at active primes, and \(M_\ell=Q_\ell^0\) otherwise. Thus the rationally scaled boundary-readout lattices

$$
D_\ell=
\begin{cases}
\ell^{-1}D_\ell^{\rm bdy},&\ell\text{ active},\\
D_\ell^{\rm full},&\text{otherwise}
\end{cases}
\quad\subset M_\ell^\vee
$$

glue by rational intersection to one actual rational **evaluation line** in \(Q^\vee\), with total exact index

$$
I=\prod_{\ell\ {\rm active}}\ell^{a_\ell+t_\ell}.
$$

The division by \(\ell\) is the prescribed one-layer conductor scaling of the dual of \(M\); it is not an integral compact-support class for free. Each local boundary representative is an actual class as above, and all classes are evaluated through the same rational \(Q\); we have not identified the full compact-support groups at different coefficient primes with one rational motive.

There is a fully specified real benchmark for this comparison. Use the actual polarized real regulator space of the three original indexed classes (CB40/46), and the annihilator of their actual marked plane \(P\) in its Euclidean dual. The restriction to \(U/P\) with the minimal-norm functional gives its dual quotient metric. The CB41 metric is the one on \(\eta\wedge U\) quotiented by the relation, so it is exactly \(\|\eta\|\) times the ordinary regulator quotient norm on \(U/P\). Consequently dividing the just-described real functional norm by \(\|\eta\|\) gives the exact dual metric to CB41's \(M\) on \(Q^\vee\). This is an actual real linear algebra calculation with the original regulator and marked plane; it is **not** a constructed independent Archimedean realization of \(H_c^2\). It provides a benchmark that any claimed independently metrized compact-support realization must compare to.

With this benchmark metric the finite lattice identity is exact:

$$
\log\operatorname{covol}(D)
   =-\log\operatorname{covol}(M)+\log I,\qquad
\widehat{\deg}D=\log\operatorname{covol}(M)-\log I .
$$

In particular a genuinely independent lower bound \(\widehat{\deg}D\ge-\epsilon h-C_\epsilon\), in this metric or an affordably compared independent one, would imply the desired lower bound for \(\log\operatorname{covol}(M)\). A bounded index is not necessary in this direction, but every comparison that replaces or scales these lattices still has its actual cost. On the other hand substituting CB41's degree identity gives \(\widehat{\deg}D=\log R_*-h-\log I+O(\log(2+h))\). Merely applying global compact-support duality or giving this line the quotient dual metric does not independently prove its desired lower bound. On CB50's fixed ambient extension with variable primitive relation the same calculation still retains the changing relation norm. Thus this is a precise same-object compact-support degree-transfer criterion, with a nonzero actual readout and exact finite lattice, but not a proof of the required independent positivity.

The remaining theorem is a genuine supported comparison carrying the actual two-top marks, unit phases and higher relation data into an independently bounded finite-real realization of this compact-support detector or a different nonzero target. AKS28's nonzero relative Kummer differential, AKS29's finite algebraic boundary correction and AKS30's exact relative determinant are relevant inputs, not an identification of this readout with the generically acyclic canonical determinant of AKS24. The exact original degree-one scalar problem is separate. No central proof gate has passed.
