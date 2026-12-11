# AP161 — The smaller mixed-degree carrying filtration and uniform matching-prime bound

C32 / C-033. Use AP155, AP160, A146 and A219–220, AKS23–30, E22/RA176. This is an improvement of the finite carrying part of the actual joint Tate comparison, not a proof of the required independent real metric or degree.

## 1. Canonical smaller subobjects

Use the original three actual Tate coefficients with their common bottom line \(B=\mathbf Z_\ell(1)\), rank-four joint coefficient \(H\), pure-channel sum \(U\), and \(J=\operatorname{Sym}^k H(1)\) of AP155. For \(2\le t\le k\) define the actual subobject
\[
 J_{\le t}= U+\operatorname{im}\bigl(B^{\otimes(k-t)}
                  \otimes\operatorname{Sym}^t H(1)\longrightarrow J\bigr).
\]
Here the map is ordinary symmetric multiplication, with the twist exactly once. In any basis of the original top lifts and common bottom, this is the submodule of all single-top monomials together with the mixed monomials of total top degree at most \(t\). This description proves primitivity of all inclusions, freeness of \(Q_{\le t}=J_{\le t}/U\), and independence of the top lifts. Galois action scales the bottom and translates top lifts by bottom multiples. The subobjects are stable under this action and under the corresponding relative connection when the bottom and channel maps exist as in AP160. The same definition applies on the integral crystal diagrams with these actual subobjects and maps. No assertion of closure under unrestricted nonlinear cup products or identification with the original supported comparison is made.

The rank is
\[
 1+3k+\sum_{j=2}^{t}\left(\binom{j+2}{2}-3\right).
\]
The mixed quotient has successive graded pieces of multiplicity \(\binom{j+2}{2}-3\) and Tate weight \(k-j+1\), for \(2\le j\le t\). At \(k=4\) the ranks for \(t=2,3,4\) are \(16,23,35\), respectively. The first mixed layer has rank three, not twenty-two.

Integral local duality applied to the primitive exact sequence gives the AP155 identity
\[
 \operatorname{coker}(H^1(J_{\le t}^{D})\to H^1(U^D))^\vee
 =
 H^0((Q_{\le t})_{\rm div})/
 \operatorname{im}H^0((J_{\le t})_{\rm div}).
\]
Rational invariants vanish because every graded Tate weight is strictly positive. In particular the order is \(\ell^{l(U)+l(Q_{\le t})-l(J_{\le t})}\), with \(l(M)\) as in AP155. This formula applies to the actual entire degree-one groups, not only their rational images.

## 2. Exact AT-1 profiles at coefficient prime 2

The script [check_c32_filtered_jet.js](check_c32_filtered_jet.js) uses the AP155 original action, including the nonzero order-two unit phase at 5 and 17, and the dyadic log residues checked by the actual nome calculation in check_c31_full_jet.js. For each of the eighteen place/filtration combinations, stacked generator matrices, exact modular Smith reduction and projection of the invariant group compute the successive power-image lengths of the quotient above. All pivots determining the invariant groups are below the working precision \(2^{14}\). All returned kernel generators are directly substituted. The results were also independently repeated at modulus \(2^{16}\) with the same representative input; the certified result uses \(2^{14}\), since the dyadic log coordinates are known modulo \(2^{14}\).

Exact lengths of the cokernels at places \(2,3,5,7,17,43\):
- \(t=2\): \(0,0,2,0,3,0\); the only nontrivial groups are \(C_2^2\) at 5 and \(C_4\oplus C_2\) at 17.
- \(t=3\): \(5,1,4,1,4,1\); at 2 the group is \(C_4\oplus C_2^3\), at 5 it is \(C_2^4\), at 17 it is \(C_4\oplus C_2^2\), and at the other places it is \(C_2\).
- \(t=4\): \(5,1,5,1,8,1\), reproducing all AP155 full-joint groups.

The same FL19 arithmetic homotopy pullback argument as AP155 bounds the degree-one carrying cokernel by the direct sum of the appropriate local cokernels. In particular for the **first mixed layer** the global annihilator is at most 4 and its local direct-sum length is 5, with only three additional free coefficient directions per place. For the degree-three truncation the annihilator is also at most 4. In contrast the full joint coefficient still has sufficient global annihilator 8. This does not claim that a smaller submodule can replace the full coefficient wherever higher mixed directions are required. The exact sequences for the omitted higher layers and their cohomology and determinant costs must be retained in any comparison with the full object. Nor does an improved sufficient carrying annihilator prove the independent all-place degree.

## 3. Uniform in depth and weight at matching Tate primes

Let now \(\ell=p\) on a split Tate local field \(\mathbf Q_p\), with the actual periods of all three channels. At 2 take squared half-nomes as in AP155, so the sign torsion disappears. At odd \(p\), write each period in the pro-\(p\) Kummer module using the two generators \(p,1+p\); prime-to-\(p\) torsion contributes no class. Over the cyclotomic extension the joint Kummer image for these two generators contains the full translation lattice \(\mathbf Z_p^2\). Indeed, modulo \(p\) any nonzero character annihilating the translation image would give a nonzero combination of the two independent classes in \(\mathbf Q_p^\times/\mathbf Q_p^{\times p}\) vanishing by restriction. The inflation-restriction kernel is contained in \(H^1(\mathbf Z_p^\times,\mathbf F_p(1))=0\): a central element whose cyclotomic character is nontrivial modulo \(p\) kills this group by the standard central-element argument. Independence follows from the valuation and the principal-unit decomposition. The closed translation subgroup is therefore surjective modulo \(p\) and equals \(\mathbf Z_p^2\) by Nakayama. Consequently one can choose an element of the affine Kummer image with cyclotomic coordinate a primitive generator \(g\) modulo \(p^2\) and both translations zero, by composing a lift with a translation. This is an actual pure diagonal element in the joint action and works for all three period coordinates simultaneously. At 2, the A146 actual image contains \((-1,0,0)\), and \((25,0,0)\): square \((5,1,0)\) and remove its even translation using \(2\mathbf Z_2\times\mathbf Z_2\). These identities are on the original squared-period coefficient, not on a modified endpoint.

The resulting diagonal action on \(Q_{\le t}\) is by the indicated Tate weights. If the divisible invariant quotient of the preceding duality formula is killed by \(p^{a_p}\), the same is true of the degree-one carrying cokernel. In fact it suffices to take the maximum valuation of the differences of these diagonal eigenvalues from 1. By lifting the exponent,
\[
 a_p(k,t)=
 \max_{k-t+1\le w\le k-1}
 \begin{cases}
 0,&p>2,\ (p-1)\nmid w,\\
 1+v_p(w),&p>2,\ (p-1)\mid w,\\
 1,&p=2,\ w\text{ odd},\\
 3+v_2(w),&p=2,\ w\text{ even}.
 \end{cases}
\]
For \(p=2\) the odd-weight bound uses the additional diagonal element \(-1\); the even-weight bound uses \(25\). All bounds are depth-free and require neither a unit relative valuation relation nor discarding the two original endpoint phases. For the full joint object take \(t=k\). For all odd matching primes \(p>k\) the carrying map is therefore surjective integrally on the entire degree-one group. For \(p\le k\), \(a_p(k,k)\log p\le\log p+\log k\); the contribution at 2 is \(O(\log k)\). Summing over **all** matching primes gives
\[
 \sum_p a_p(k,k)\log p = O(k)
\]
by the elementary Chebyshev bounds. This bounds a product of the sufficient scalar clearings, not the determinant of the large extra cochain complex. Summing this scalar logarithmic cost over weights \(k\le K=O(h^{1/5})\) gives \(O(K^2)=o(\sqrt h)\) on the original weight range. No independence of real metrics follows from this estimate.

These statements are only matching-prime Tate comparisons. At nonmatching coefficient primes the valuation of Frobenius eigenvalues minus 1 and the unit phases differ; the above diagonal argument over the matching cyclotomic tower is not a bound for those factors. Potentially good wild 2 still requires AP158–159. The new estimates leave the original supported gauge, its exact cup homotopies, and the independent all-place degree open.

Verification: exact BigInt script above executed in the connector isolate, using the proved pinned AP155/A146/A219–220 action matrices. No new higher global cocycle or field solver. The uniform matching-prime bounds are by the explicit diagonal action and local duality, not an extrapolation from AT-1.
