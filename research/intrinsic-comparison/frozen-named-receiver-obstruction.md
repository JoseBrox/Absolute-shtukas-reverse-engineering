# A fixed-endpoint obstruction for the two named paired receivers

**Scope.** Keep the displayed frozen two-helper receiver of [CP-357](overlap-six-section-paired-carry.md) and its [exact row and column data](../../computations/check_overlap_six_section_paired_carry.py). Compare its two crossed **nonnegative** sections \(G_{00}=H\oplus A_0\oplus B_0\) and \(G_{10}=H\oplus A_1\oplus B_0\) on one actual double-middle cell, keeping the same marked \(q_B\) branch and fill. The exact zero helper-only grade is a different section. This is the frozen comparison with the published helper swap and fixed coefficient map, not a demand on all co-transported or recomputed receivers.

## The exact output obstruction

Use \(O=\mathbb Z[\zeta_{30}]=\mathbb Z[\omega]\), \(\omega=\zeta_{15}\). In the named private order \((h_0,h_1,A_i,B_0)\),
\[
 E=\operatorname{diag}(S_2,\omega,1),\quad
 \lambda_i=(1,0,\omega^i,1),\quad
 v_i=(0,1,\omega^i,\mu)^{\mathsf T},\quad
 \mu=-\frac{\omega^2}{1+\omega^2},\qquad i=0,1 ,
\]
where \(S_2\) is the transposition on the two zero-grade helper coordinates. The two ordered evaluation arrows are \(L_i=(\lambda_i;\lambda_i E)\) and \(V_i=(v_i,E^{-1}v_i)\). In particular the second column uses the reciprocal phase, not a Euclidean adjoint. For \(a=\omega^{2i}\), their actual product is
\[
 Q(a)=L_i V_i=S_2+
          a\begin{pmatrix}1&\omega^{-1}\\\omega&1\end{pmatrix}
          +\mu\begin{pmatrix}1&1\\1&1\end{pmatrix}.
\]
Write \(Q_0=Q(1)\), \(Q_1=Q(\omega^2)\), \(\delta=\omega^2-1\), and \(D=2\mu-\omega^{-1}\). The trace and determinant differences are \(2\delta\) and \(D\delta\), respectively. Thus their combination \(\det Q_1-\det Q_0-\mu(\operatorname{tr}Q_1-\operatorname{tr}Q_0)=-\omega^{-1}\delta\) is a unit.

There is a stronger statement than failure of similarity. With \(p_0(X)=\det(XI-Q_0)\), Cayley–Hamilton gives \(p_0(Q_1)=\delta(2Q_1-DI)\). Directly using \(1+\mu=(1+\omega^2)^{-1}\),
\[
 \det(2Q_1-DI)=\omega^{-2}-4(1+\mu)^2
    =\frac{\omega^{-2}\delta^2}{(1+\omega^2)^2},
 \qquad
 \det p_0(Q_1)=\frac{\omega^{-2}\delta^4}{(1+\omega^2)^2}.
\]
This is a unit in \(O\): \(\Phi_{15}(1)=1\) shows that \(\omega^2-1\) is a unit, and \(1+\omega^2\) is a unit since multiplying it by \(1-\omega^2+\omega^4-\omega^6+\omega^8\) gives \(1+\omega^{10}=-\omega^5\). The identity is integral and remains valid after every scalar base change, including nonreduced rings.

Indeed, any simultaneous solution of \(U_{\rm out}L_0=L_1 S\), \(S V_0=V_1 U_{\rm out}\) would satisfy \(U_{\rm out}Q_0=Q_1 U_{\rm out}\). Even allowing an arbitrary (not necessarily invertible) coefficient-linear \(U_{\rm out}\), this implies \(p_0(Q_1)U_{\rm out}=U_{\rm out}p_0(Q_0)=0\), hence \(U_{\rm out}=0\). In particular no relabeling of the two named outputs, and no invertible linear change of their basis, gives the frozen comparison. This says **no nonzero output intertwiner**, not that every source-only \(S\) is zero when \(U_{\rm out}=0\): those \(S\) factor through \(\operatorname{coker}V_0\) into \(\ker L_1\), both split of rank two by the helper pivots.

For the literal signed private cycle \(A_0\mapsto +A_1\) and identity on the common helper and \(B_0\), the coordinate matrix between these private bases is the identity. The helper block of each \(L_i\) is \(I_2\); that of each \(V_i\) is \(S_2\). Thus **each equation individually** forces \(U_{\rm out}=I_2\) on the helper. With target minus source convention, the \(A\)-column difference of \(L\) is \((\omega-1)(1,\omega)^{\mathsf T}\), and the \(A\)-row difference of \(V\) is \((\omega-1)(1,\omega^{-1})\). Their first entries are units. This separate check does not need the pair of equations or the similarity argument. On the helper-only grade \(H\), by contrast, the two endpoints have identical restricted reads \(I_2,S_2\). Changing the target ray's orientation and transporting its row and column consistently cannot change \(Q_1\).

## The actual physical branch stays typed

The physical signed cycle and the private ray cycle act in different factors. To record the actual possible physical transport separately, on the [CP-292 selected branch](folded-triangular-detector-and-composite-price.md) \(T=O[U_7]/(U_7^7-6)\), use the original repaired weight \(K=4\), the physical \(A\)-axis pair \(e_0,e_1\), and the unchanged \(B\)-ray \(q_B\). Use the [CP-297 port labels as recorded in the two-q-port construction](two-q-ports-native-ray-router.md): \(P_0\) is along \(b_1\), projects with the \(b_0\) coefficient, and gives \(L_0^{\rm phys}=U_7^5Te_0\oplus U_7^4Te_1\); \(P_1\) is along \(b_0\) and gives \(L_1^{\rm phys}=U_7^4Te_0\oplus U_7^5Te_1\). These labels are not \(L_0,L_1\) of the private read. The true restricted section is \(J=U_7^5T(1,-1)+U_7^7T^2\).

The actual selected physical cycle \(C_A=\left(\begin{smallmatrix}0&-1\\1&-1\end{smallmatrix}\right)\), the product of the [two signed anchor matrices](signed-gauged-typed-external-reads.md) on the middle, sends
\[
 \begin{split}
 J&\longmapsto U_7^5T(1,2)+U_7^7T^2,\\
 L_0^{\rm phys}&\longmapsto U_7^4T(e_0+e_1)+U_7^5Te_1,\qquad
 L_1^{\rm phys}\longmapsto L_0^{\rm phys}.
 \end{split}
\]
The first projected transport is not either old named projection at the two bad primes; it must not be silently identified with a recomputed coordinate ideal. The normalized reciprocal dual of the true section is \(U_7^7J^\sharp=T(1,1)+U_7^2T^2\); \(C_A^{-\mathsf T}\) sends its leading vector to \((-2,1)\). Exact stationarity of the true section and its reciprocal equivalent both reduce on this branch to \(3\in U_7^2T\), which holds triadically and fails dyadically. At the projected ports, \(U_7^5(L_0^{\rm phys})^\sharp=T e_0^\vee\oplus U_7T e_1^\vee\). Its transported normalized dual is \(T(-1,1)+U_7T^2\), again unnamed at 2 and 3. The old \(P_1\) dual transports to the old \(P_0\) dual. No claim follows for transporting on the unrepaired Cartesian source prior to branch selection.

This physical calculation is separate from \(p_0(Q_1)\). The latter remains a unit obstruction on the full named private output independently of which actual physical \(S\) is tested and of all base primes and depths on the fixed branch. It does not assert such an obstruction after deleting output channels, replacing measured rows, moving the scalar coefficient embedding, or transporting the old receiver along with the chart.

**Independent check.** The [standard-library checker](../../computations/check_frozen_cycle.py) computes the literal cyclotomic matrices independently of the companion CP-357 code, verifies an explicit inverse of \(p_0(Q_1)\), checks the individual helper-forced failures and the source-only caveat, and tests the actual prescribed physical and reciprocal generators at depths 1 through 4 at 2, 3, 5 and 7. The unit identity and generator formulas prove the stated all-ring conclusions; the finite tests are controls.
