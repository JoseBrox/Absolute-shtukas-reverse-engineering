# The first nonsplit signed width cut: exact descent and the missing trace directions

On the first nonsplit foreign orbit of the actual \(\mathbb F_4\) example, the signed depth-three width-cut charge descends integrally. Over the original coefficients it is not three separately writable marked outputs. Moreover, tracing the two sign values to the old residue field is strictly weaker than testing their true linked common residue: trace forgets exactly two coefficient directions on this cubic orbit. The prescribed scalar Adams map also exchanges the two cubic orbits if the geometric root of unity is held fixed. This is a relative, marked comparison, not a Frobenius lift on the source geometry.

## 1. The actual cubic local chart

Use the [CP-361 marked orbit theorem](mixed-marked-orbit-carry-rank.md#the-first-nonsplit-step-on-the-actual-principal-branch) on the [CP-351 signed projective and real fibre](mixed-native-carry-separated-marks-and-walsh-restrictions.md#1-sharp-rank-for-jointly-separated-local-marks), the [CP-355 foreign receiver](double-tagged-hecke-carry-and-foreign-frobenius.md#3-sharp-frobenius-price-on-the-full-linked-foreign-two-jet-chart), and the [principal-orbit charged cut of CP-362](actual-sign-width-depth-image.md). Keep the original mod-4 signs \(J_s=(4,W_2,R-sq)\) on the genuine refined dyadic receiver, with \(s=\pm\) and \(q=\beta\chi\) a unit. Let \(B\) be that integral native dyadic/geometry carrier before the sign read; put \(S_s=B/J_s\) and \(S_0=B/(J_++J_-)=B/(2,W_2,R-q)\). The geometric coefficient order contains a specified primitive order-three root \(\zeta\); put \(O_0=\mathbb Z_2[\zeta]\). The actual closed coefficient field here is \(\mathbb F_4\): the metric radicals lie in \(\mathbb Q_2(i)\), and \(\zeta\) supplies the unramified quadratic part. \(B\) is flat over \(O_0\) by the same finite-flat monic projective and native presentations as on the principal branch. Both actual sign quotients are nonzero and \(S_0\) is their full common mod-2 algebra, not merely its residue field.

Use the old principal foreign residue at height \(b=1\) and its second refinement, \(T_{3,\mathrm{old}}=U^9\). The first nonsplit old orbits are \(j=1,2\), with residual polynomials \(h_j(U)=U^3-\bar\zeta^j\): neither cubic has a root in \(\mathbb F_4\). The actual paired polynomials are \(F=U^{27}-3,\ G=U^9-3\), and the horizontal cut is \(F^2G^2\to F^2G\). For \(j=1,2\) put
\[
  D_j=O_0[\xi_j]/(\xi_j^3-\zeta^j),\qquad
  a=a_3,\quad b'=a_2=a_3^3,\quad \delta=b'-a,
\]
where \(a_s^{3^s}=3,\ a_s\equiv1\bmod2\). Thus \(\xi_j^9=1\), \(D_j/O_0\) is unramified cubic with \(\tau_j(\xi_j)=\xi_j^4\), and \(v_2(\delta)=3\). Use \(v=2\) for the original width and \(v=1\) for the cut.

The local \(h_j\)-summand \(E_{v,j}\) of the actual linked order \(O_0[U]/(F^2G^v)\) is
\[
 E_{v,j}
    \ \xrightarrow{\sim}\ D_j[X]/\bigl(X^2(X-\delta)^v\bigr),
 \qquad U\longmapsto \xi_j(a+X).                                      \tag{1}
\]
The substitution kills the required product, since \(F\) vanishes along \(X=0\) and \(G\) along \(X=\delta\); all other residue factors are units in this target. To check the integral isomorphism, both sides are \(O_0\)-free of rank \(3(2+v)\) by the monic presentations and the Hensel decomposition of the source. Modulo 2, the source is \(k_0[U]/h_j^{2+v}\), \(k_0=\mathbb F_4\), and the target is \(k_j[X]/X^{2+v}\), \(k_j=\mathbb F_{64}\). The residue map sends
\[
 h_j(U)\ \longmapsto\ \bar\zeta^j X(1+X+X^2),
\]
a parameter times a unit. Any polynomial not divisible by \(h_j\) has unit image. Consequently the residue map is injective, hence an isomorphism by dimension, and the original map is an isomorphism by its unit determinant. The same substitutions give both separated pure factors and commute with the stated width cut. They preserve the actual foreign root marking; in particular this normalization is not a relabeling of a sign.

## 2. Additive marked descent, including the depth-three cut

In (1) the two normalized centers and first jets are those of the CP-361 relative repair: on the separated pair write \(C=(0,\delta),\ N=(\varepsilon,\eta),\ D=CN\), with \(\eta=0\) at the lowered width. Over \(D_j\), and then over \(B_j=B\otimes_{O_0}D_j\), use the same normalized abstract charge coordinates \(c,x\), where \(c\) comes from center separation and \(x\) from the conormal killed by lowering \(G\):
\[
 H_{22}^{B_j}=\langle c,x:8c+2x=0,\ 8x=0\rangle_{B_j}
       \longrightarrow H_{21}^{B_j}=(B_j/8B_j)c,\qquad x\mapsto0 .
\]
This follows from (1) on the linked and separated pairs and from the integral repair bases. At the chosen signs, tensor the inherited abstract charges with \(S_{s,j}=S_s\otimes_{O_0}D_j\), or form the embedded images separately. The sign ideals are still exactly \((4,W_2,R-sq)\). Since \(D_j\) is finite free over \(O_0\), this base change preserves the integral annihilator, the image of the cut, the common residue sequence, and their displayed quotients. In particular at depth three the annihilator-first sign image after lowering is \(0\), whereas the sign-first abstract image after lowering is \(S_{s,j}c\). On the embedded sign order there is no charge: \(C,D\) vanish and the images both use \(U/\xi_j-a=N\). These are the CP-362 distinctions on the actual cubic orbit, not scalar congruences read off from a rank formula.

To see precisely what splitting means, extend coefficients of the orbit from \(O_0\) to \(D_j\). The three roots are \(\xi_j,\xi_j^4,\xi_j^7\). The standard étale splitting is
\[
 D_j\otimes_{O_0} D_j\ \xrightarrow{\sim}\ D_j^3,\qquad
 z\otimes y\longmapsto \bigl(\tau_j^i(z)y\bigr)_{i=0}^2 .
\]
The three factors use their own actual root in (1). Normalized bases \(C,N,D\), hence \(c,x\), are transported to the identically named bases at their conjugate roots; there is no multiplier on the center class in these bases. The descent action on a coefficient triple is \((z_i)_i\mapsto(\tau_j(z_{i-1}))_i\), with indices modulo 3 and identity on the marked geometry. Thus the descended tuples at every relevant precision are exactly
\[
                           (z,\tau_j z,\tau_j^2 z).
\]
The statement applies to the actual charge presentations, their kernels and their images, including the mod-4 signs and the integral \(H[8]\) comparison. It follows directly from the displayed splitting, and the invariant description does not require the torsion modules to be free. It is not a stronger divisibility than flat descent, but it does prohibit a split tuple supported on just one descendant with a nonzero center value. Taking three unrelated values after splitting changes the marked closed-orbit problem. For example \((1,0,0)c\) is a valid split sign-first center tuple but is not a descended tuple. No extra sign choices arise from merely splitting the coefficient field.

## 3. Exact common-residue condition, and what trace forgets

For the two signs from one linked source, the sign-first abstract cut center values form
\[
     (S_{+,j}\times_{S_{0,j}} S_{-,j})c,\qquad
        S_{0,j}=S_0\otimes_{O_0}D_j .
\]
This is the literal remainder sequence for the two sign ideals, transported by the same finite free scalar extension. Independent sign-assigned carriers instead give the whole \(S_{+,j}c\times S_{-,j}c\). The difference from the linked image is the \(S_{0,j}c\) direction measured by subtracting the two common residues. Its restriction to the scalar orbit has three \(S_0\)-directions in the basis \(1,\bar\xi_j,\bar\xi_j^2\), even though center values after descent are not arbitrary split triples.

The trace of a residue coefficient is
\[
 \operatorname{Tr}_{D_j/O_0}(u+v\xi_j+w\xi_j^2)=3u
\]
before reduction, and the same formula holds after any of these coefficient changes. This follows by adding the three conjugates, since \(1+\zeta^j+\zeta^{2j}=0\). The factor 3 is a unit. Therefore testing equality only of the traces of the two common residues forgets **exactly**
\[
                       S_0\bar\xi_j\oplus S_0\bar\xi_j^2 .
\]
The map from the independent sign product to \(S_{0,j}\) is onto, so both omitted directions are genuine quotient errors of the trace-only test, not artifacts of using a basis. For a concrete descended counterexample, take the positive sign coefficient \(\xi_j c\) and the negative sign coefficient \(0\) on their independent carriers. Its common residue difference is the nonzero unit \(\bar\xi_j\) in \(S_{0,j}\). The traces agree, but a single linked source cannot write this pair. This example already satisfies the Galois descent condition of §2 on each sign; impermissible forgetting of the residue, not lack of descent, causes the error.

## 4. The relative operation is typed across the two cubic orbits

The prescribed scalar map on each separated pure branch is \(U\mapsto a_s^{-1}U^2\), with the original geometry held fixed and the genuine \(A_2\) on the separate [Chapter 65 Witt factor](../../manuscript/65-witt-frobenius.md). On the cubic residue equation this sends a root of \(U^3=\bar\zeta^j\) to a root with cubic value \(\bar\zeta^{2j}\). Thus the relative comparison **exchanges the two nonprincipal cubic orbits**, and cannot be an endomorphism of just one of these actual marked factors. Indeed the residue equation on a proposed same-factor read would evaluate to \(\bar\zeta^{2j}-\bar\zeta^j\), a unit. This obstruction also survives the actual mod-4 sign reads, which retain \(\zeta\). Applying coefficient Frobenius to the marked geometric \(\zeta\) would change the requirement and is not an allowed repair of that failure.

In the algebra direction the typed maps on scalars are \(D_j\to D_{2j}\) with \(\xi_j\mapsto\xi_{2j}^2\), where indices are modulo 3 in \(\{1,2\}\). Under (1), the corresponding separated maps fix the normalized centers and double both first jets; they preserve the lower-jet deletion. They define the paired relative map on the two repaired orders, not an operator on the integral repair quotient by an unstable linked order. Composing twice gives \(\tau_j\) on the scalar factor of each single cubic orbit and multiplies both first jets by 4. This is the least positive iterate that stays in one orbit with geometry fixed. The same minimal relative repair is needed there: the second iterate sends \(U_{\rm norm}=C+N\) to \(C+4N\), so stability adjoins \(3N\), hence \(N\), since 3 is a unit. Conversely the repaired basis is stable. This statement concerns the named iterate, not an arbitrary Frobenius lift on a chosen extension of the geometric coefficient field. This gives the least orbit set closed under one step for either named cubic: both cubics, with the same retained sign labels if those labels are required to transport unchanged. It does not claim optimal rank for a new carrier problem imposing operator equivariance, nor does it alter the original CP-361 rank theorem.

**Reproduction.** Run [the exact checker](../../computations/check_actual_cubic_orbit_sign_width_descent.py) with Python 3. It tests the two actual cubics, the full finite residue change of basis at both widths, the typed root substitutions and their failure on a single orbit, the conjugate trace and split-residue constraints, and the integral-to-mod-4 charge maps. It makes no claim about the full linked chart after forgetting orbit or sign labels, or about the source's measured slopes.
