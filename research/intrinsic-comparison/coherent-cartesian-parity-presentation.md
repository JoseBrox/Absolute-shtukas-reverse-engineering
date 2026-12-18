# A coherent finite presentation computes parity moments, but does not make the mark perfect

On the whole Cartesian directed-prime tower the actual \(p\)-saturated weight-one parity mark is nonperfect. It nevertheless has a small **literal inherited presentation** that computes true primitive images and kernel-output moments. This distinguishes finite computation of a marked object from replacing it by a bounded perfect object with the same derived content.

## 1. The actual inherited presentation

Fix a prime \(p\) and the Cartesian coefficient
\[
 S_n=A[x,y]/(x^{pN_0}-p,\ y^n-x^p),\quad n=pq+1,\quad
 x=w^n,\ y=w^p,\quad A=\mathbf Z_p .
\]
Use the mixed parity word fiber of the Cartesian directed escape: its two word residues are \(n-1,n\); in homogeneous frames \(\eta=e_s+w e_t\) is the generic line generator. The named invariant word vector is \(h=y^q\eta\). Its actual saturated mark is \(H_n=(y^q,x^{p-1})\eta\). Put \(\kappa=x^{p-1}/y^q\). A genuine graded free presentation of \(H_n\), using the fixed generic invariant coordinate \(h\), is
\[
     S_n^2\xrightarrow{M_n}S_n^2
        \xrightarrow{(1,\kappa)\,h}H_n\longrightarrow0,\qquad
     M_n=\begin{pmatrix}x^{p-1}&y^{n-q}\\-y^q&-x\end{pmatrix}.         \tag{1}
\]
The two output free generators have degrees \(0,n(p-2)+1\) in the actual grading mod \(pnN_0\); the two relation generators have degrees \(n(p-1),n(p-1)+1\). These are literal homogeneous degrees. To verify exactness, multiply a relation by \(y^q\), expand in the free \(D_n=A[y]\)-basis \(1,x,\ldots,x^{p-1}\), and use \(x^p=y^n\). For \(F y^q+Gx^{p-1}=0\), its coefficients satisfy \(F_i=-y^{n-q}G_{i+1}\) for \(i<p-1\) and \(G_0=-y^q F_{p-1}\), giving exactly the two columns of (1).

Under actual Cartesian refinement \(n'=mn\), \(m\equiv1\bmod p\), let \(Y\) denote the new vertical root, \(j=(m-1)/p\). Then \(y=Y^m\) and \(q'=m q+j\). In each of the two free objects of (1), the second fine generator is the only one with degree \(1\bmod m\), so its inherited basis is obtained by multiplying it by \(Y^j\) (\(p j=m-1\)); the first generator is unchanged. In the **actual inherited bases** the diagram is literally the old one:
\[
 \operatorname{diag}(1,Y^j)^{-1}M_{n'}\operatorname{diag}(1,Y^j)=M_n,
 \qquad
 (1,x^{p-1}/Y^{q'})\operatorname{diag}(1,Y^j)=(1,\kappa).
\]
Inverse powers in this verification are just expressions for using the inherited frame; the resulting coefficients are exactly \(x^{p-1}, y^q, y^{n-q},x\), not arbitrary new identifications. Thus both the presentation and its relation image restrict exactly and compose, and its two-generator image is the actual parity lattice of earlier work, not a cheaper choice of line.

## 2. What a finite presentation really preserves

Let \(D\) be any finite sum of the displayed primitive marks and other presented sources, and \(\pi:F\twoheadrightarrow D\) this direct sum of finite free-generator presentations, compatible with actual inherited grades. For declared actual maps \(A_0:D\to V\), \(P_0:D\to W\), use \(A_0\pi,\ P_0\pi\) on \(F\). Then
\[
                   P_0\pi(\ker(A_0\pi))=P_0(\ker A_0).
\]
This follows by lifting a genuine point of the constraint kernel, because \(\pi\) is onto. The bordered image and its saturation/relative projection are also identical, since they are images in the same fixed marked target lattices. This computes any such fixed primitive Smith profile at every prime, **with the original target ambient normalization**, not the rank of the auxiliary free source. It is exact over the actual Cartier root chart, and reduction at \(p^h\) **after** taking those primitive lattices preserves the exact equality. More fully, all the periodic syzygies below are \(A\)-torsion-free, hence \(A\)-flat, so a finite periodic truncation computes the corresponding low homological terms even after any base \(A/p^h\) reduction. None of these facts says that taking a true primitive kernel commutes with taking the naïve kernel in a residue module.

Discarding the second generator is not harmless. The resulting ordinary free line \(S_n h\) has precisely the quotient
\[
                       H_n/(S_n h)\ \simeq\ S_n/(x,y^q)
                              \ \simeq\ \mathbf F_p[y]/y^q.
\]
Indeed the annihilator of the second generator modulo the first is the ideal of the second coordinates of the two syzygy columns of (1). This is \(q\) first-layer factors, with the indicated homogeneous generator degree; it is not zero even if the unshifted real or generic comparison is identical. For \(q=0\) (the initial prime chart) this quotient is zero. The formula explains exactly what a one-generator/Picard-style simplification would fail to retain.

## 3. No perfect equivalence, even with coherent derived truncations or twists

Once \(n>1\), \(M_n\) is the explicit minimal matrix factorization of \(y^n-x^p\) over the DVR polynomial ring \(D_n[x]\). Its adjugate alternates with it, producing the exact two-periodic free resolution augmented to \(H_n\). Exactness follows by lifting a kernel equation from the hypersurface and cancelling its nonzerodivisor after applying the adjugate. Graded degrees recur with the shift \(pn\). This shift at a fine stage is a multiple of \(m\); both alternating pairs of inherited bases therefore undergo the same diagonal change above. So the **entire** actual periodic ladder is coherent, and every fixed finite truncation can be made coherent as well.

But after tensoring with the true residue field \(k=S_n/(x,y)\), every positive-resolution differential is zero, yielding \(\operatorname{Tor}^{S_n}_i(H_n,k)=k^2\) in every degree with the actual corresponding shifts. No bounded perfect complex can reproduce that derived residue object or be quasi-isomorphic to \(H_n\) in degree zero. In particular there is no finite replacement that both asserts this derived equivalence, or all of its residue-degree moments, and remains a perfect object. A Picard twist is locally free rank one and can only regrade these nonzero Tor modules. A finite truncation of (1) is useful as a **presentation** or for a stipulated finite low-degree range, but as a derived object it retains a nonperfect terminal syzygy and cannot be identified with the original mark by forgetting it. The exact \(A\)-linear arithmetic moments above and the obstruction for the full \(S_n\)-derived mark are compatible, and neither erases the directed prime escape.

## 4. Tensoring the actual mark has an exact additional charge

This obstruction is visible internally, not only after tensoring with the residue field. Let \(J=(a,b)\) with \(a=y^q,b=x^{p-1}\), and \(B_0=S_n/J\simeq k[x,y]/(x^{p-1},y^q)\). Modulo \(J\), the matrix (1) has only its bottom-right entry \(-x\), while its adjugate has only its top-left entry \(-x\); \(y^{n-q}\in J\). Work before the harmless rank-one grading twist from \(J\) to \(H_n\).

The ordinary multiplication \(J\otimes_{S_n}J\to J^2\) is surjective and has kernel
\[
              \big(S_n/(J+(x))\big)\oplus\big((J:x)/J\big)
                     \simeq k[y]/y^q\ \oplus\ k[y]/y^q .                 \tag{2}
\]
Indeed the tensor is \(J^{\oplus2}/M_n J^{\oplus2}\); the product kernel is \((\operatorname{im}M_n\cap J^{\oplus2})/M_n J^{\oplus2}\). The preimage under \(M_n\) has second coordinate in \((J:x)\) and unrestricted first coordinate. Modulo \(J^{\oplus2}\) the kernel of \(M_n\), the adjugate image, removes just \(x B_0\) in the first coordinate. This gives (2), since \(\operatorname{Ann}_{B_0}(x)=x^{p-2}k[y]/y^q\). The same computation with adjugate and matrix interchanged gives \(\operatorname{Tor}_i^{S_n}(J,J)\) isomorphic, as an ungraded module, to these two \(k[y]/y^q\) summands for **every \(i\ge1\)**. The extra charges are exactly \(2q\) first-layer base \(p\) factors at every homological degree. They are genuine torsion because the generic multiplication of the rank-one ideals is an isomorphism.

For the marked \(H_n\) instead of its integral ideal frame, put \(\alpha=n-1\), \(\beta=n(p-1)\) and \(\lambda=\beta-\alpha\). The two ordinary product-kernel generators have native degrees \(\lambda,2\lambda\), and the next Tor generators have degrees \(2\beta-\alpha,\ \beta+pn-2\alpha\); subsequent pairs repeat after shift \(pn\). Each carries \(y^0,\dots,y^{q-1}\) of degree increments \(p\). For \(p\ge3\) their degrees modulo \(p\) are \(-1,-2\) in some order. None lies in degree zero or in the subgroup of degrees divisible by \(p\). Thus invisible invariant tensor data do not certify the absence of this actual derived cost. The whole two-factor complexes can themselves be inherited in the Cartesian tower: the free homogeneous offsets on each periodic term are \(0\) and \(j=(m-1)/p\); for two factors their sums are \(<m\), so their natural restriction multiplication has no carry. This is compatible with all the nonzero Tor groups; it does not make a finite perfect truncation correct in all derived degrees.

**Checks.** Companion `coherent_cartesian_parity_presentation.py` verifies the monomial graded transition of both matrices, computes the exact one-generator loss over the integral basis, and independently checks the matrix factorization after the transition.

[Exact checker](../../computations/coherent_cartesian_parity_presentation.py).
