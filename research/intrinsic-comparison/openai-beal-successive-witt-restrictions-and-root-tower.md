# Successive Beal receiver deletions require a full refined root tower

**Status.** One actual Witt generator gives a finite free protective order for all successive deletions and width reductions of a finite marked receiver list. The same presentation has an exact root-refinement map and a sharp CRT conductor length. If the entire succession includes deleting all lower receivers while preserving the top order-two test, the protective closed algebra must grow to the full degree of the refined root tower. This is a rank obstruction to a uniformly finite arithmetic carrier, not an obstruction to doing the source tests in their actual Witt ring.

**Source and dependencies.** OpenAI, *Beal's conjecture and primes of order three*, pinned d8a83e95f2784780115951f4e26343f0de305676, raw SHA-256 186ac2dc0717c50f642fd5b5fdaaec4adc0c780364b2fba8fad68e2726288c8a: [source order profiles and actual slot list L1154–1217](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1154-L1217), [native brackets and lift parameter L1418–1471](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1418-L1471), [actual restricted readings L1483–1510](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1483-L1510). We use the literal first-coordinate source restriction \(Y_2=0\) at \(w=0\), so the readout is the input \(Y_1\), and all fixed real/projective marks of the [common chart](openai-beal-shared-opposition-chart-and-native-two-jet-boundary.md) can remain unchanged. The previous [protective successor note](openai-beal-protective-linked-orders-and-successor-ports.md) repaired a single \((2,2)\to(1,2)\) deletion with one degree-one port; here we require more than that one successor.

## 1. A common actual order for every marked suffix and width

Fix a prime \(p\) and a top receiver \(h\), with finite widths \(n_j\ge0\) for receivers \(0\le j\le h\), at least one positive. The variables of the paper are
\[
 \theta_j=\theta\varphi^j,\qquad
 \xi_j=p-\langle p^{1/p^j}\rangle,\qquad
 \ker\theta_j=\xi_j A_{\inf}.
\]
For the literal rational source axis let \(e=1\). The following more general notation also covers the pure tame top coefficient case: take \(e\ge1\) prime to \(p\), and choose compatible roots with \(T_h=\langle p^{1/(e p^h)}\rangle\) so that \(T_h^{ep^{h-j}}=p-\xi_j\). Put
\[
 d_j=e p^{h-j},\quad g_j(T)=p-T^{d_j},\quad
 K_j=\mathbb Q_p(\varpi_j),\quad \varpi_j=\theta_j(T_h)=p^{1/d_j}.
\]
We choose the indicated finite algebraic coordinate in each **canonical rational jet** \(K_j[X_j]/X_j^{n_j}\), \(X_j=\xi_j\). Here “integral receiver” means the intersection with the actual \(A_{\inf}\)-image in that canonical jet, not an assumed Cartesian \(\mathcal O_{K_j}[X_j]\). Canonical algebraic lifts at any finite width are the unique lifts of separable roots across nilpotent ideals, with the derivative invertible in the rational jet algebra.

**Exact common order.** The full image of the actual \(A_{\inf}\) in this product of marked canonical jets, restricted to all these coefficient fields, is exactly
\[
 \mathcal P_h(\mathbf n)=
 \mathbb Z_p[T]\Big/\left(\prod_{j=0}^h g_j(T)^{n_j}\right),
\qquad T\longmapsto T_h .
\tag{1}
\]
This is a statement about the simultaneous finite receiver image, not merely an abstract rank. For one receiver it follows by induction on \(n_j\): the value of an actual integral element lies in \(\mathcal O_{K_j}=\mathbb Z_p[\varpi_j]\) (Eisenstein uniformizer). Subtract a polynomial in \(T_h\) giving that value and divide by \(\xi_j\) in the actual kernel. The remaining jet still has the marked canonical coefficients. Iterate with \(g_j(T_h)=\xi_j\). The resulting one-receiver order has basis \(T^a g_j(T)^b,\ a<d_j,\ b<n_j\); independence is detected layer by layer. The expression of the bracket in canonical coordinates is the unique root of \(T_h^{d_j}=p-X_j\) evaluating to \(\varpi_j\), so all such polynomial representatives really do have the declared coefficients.

Now initialize at the first retained receiver. Subtract its entire literal polynomial lift and divide by \(\xi_j^{n_j}\) in \(A_{\inf}\) by iterating the kernel property. At a later receiver \(i>j\) this divisor has nonzero scalar \(p-p^{p^{i-j}}\) and is invertible in the rational jet; hence the remaining integral element lies in the prescribed later canonical coefficient jets. Iterate on the later receivers. Reversing the subtractions constructs one polynomial in \(T_h\) for the original linked tuple. The kernel on \(\mathbb Z_p[T]\) is the product in (1): the individual kernels are the powers of the Eisenstein polynomials just proved, which are distinct irreducibles over \(\mathbb Q_p\); monic division returns the product divisibility integrally. This also works with skipped receivers.

The polynomial model makes every width reduction and deletion a surjective quotient by the corresponding subproduct. All chains of literal deletions commute. It retains the real/projective input marks by tensoring the finite free marked geometric chart with the finite free polynomial basis; this does not identify the complex positivity labels with residue-field operations. On the original rational first-coordinate restriction, then intersecting each retained image with its originally declared canonical coefficients gives its exact native rational image. Surjectivity is in the protective order with the stated coefficient extension, not a claim that the smaller rational order had already been surjective.

More explicitly, for retained widths \(\mathbf m\le\mathbf n\) the deletion kernel is \((G_{\mathbf m})/(G_{\mathbf n})\), where \(G_{\mathbf v}=\prod_j g_j^{v_j}\). Multiplication by the monic-up-to-sign \(G_{\mathbf m}\) identifies it with the free polynomial quotient by \(G_{\mathbf n}/G_{\mathbf m}\). Its rank is exactly \(\sum_j d_j(n_j-m_j)\); for multiple successive deletions these lost ranks add with the inherited markings. There is no extra nilpotent kernel produced by changing deletion order.

## 2. Exact comparison length and root refinement

Write \(g_j=p-T^{d_j}\). In the independent product of the one-receiver orders \(\mathbb Z_p[T]/g_j^{n_j}\), the common order (1) has exact quotient length
\[
 \boxed{\displaystyle \operatorname{len}_{\mathbb Z_p}(\text{product}/\mathcal P_h(\mathbf n))
       =\sum_{i<j} n_i n_j\, e p^{h-j}.}
\tag{2}
\]
If \(i<j\), evaluate \(g_j\) at any root of \(g_i\): its two terms have valuations \(1\) and \(p^{i-j}\), so their difference has valuation exactly \(p^{i-j}\). Multiplying over \(d_i=e p^{h-i}\) roots gives \(v_p\operatorname{Res}(g_i,g_j)=e p^{h-j}\). For powers use resultant multiplicativity. The two-factor remainder exact sequence has cokernel \(\mathbb Z_p[T]/(f,g)\), with length the determinant valuation of multiplication by \(g\) on the finite free quotient by \(f\). Iterating adds these pairwise resultants, proving (2). The conductor in the product is exactly the componentwise ideal generated in component \(j\) by \(\prod_{i\ne j}g_i^{n_i}\): this is precisely the image of a polynomial vanishing at all the other receivers. No low-order approximation to the bracket was used.

For **root refinement with the same receiver list**, replace \(T_h\) by \(T_{h+1}\) with \(T_h=T_{h+1}^p\). The refined order is obtained from the old one by adjoining one monic root \(W^p=T_h\). It is free of relative rank \(p\); this follows also from substituting \(T=W^p\) in every defining factor. Receiver deletions and width changes commute with this finite free extension. The CRT length multiplies by \(p\), directly from (2). Adding the *new* receiver \(h+1\), of width \(n_{h+1}>0\), then adds precisely \(e n_{h+1}\sum_{j\le h}n_j\) to the length. The operation with the new receiver is a quotient **back** to the refined old list when it is deleted, not a map from the old truncated ring preserving the literal root in the new receiver: the old modulus at the new scalar value is
\[
 \prod_{j\le h} (p-p^{p^{h+1-j}})^{n_j}\ne0,
\]
of valuation \(\sum_{j\le h}n_j\). So it cannot vanish at that receiver under any lift of the *old truncated* polynomial presentation fixing the literal \(T_h\). The untruncated polynomial rings do form the direct root tower; this distinction is between refinement and adding a genuine new read, not a failure of the exact deletion quotient.

For actual \(X\) at either \(2\) or \(3\), widths \((2,2)\) have \(e=1,h=1\): rank \(2p+2\) and conductor length \(4\). For actual \(D\) at \(2\), on its three-slot band \(1\le u<5/4\) the widths \((2,1,1)\) give rank \(11\) and length \(7\) **if one refines to \(\xi_2\)**. This full-depth order is valid but not minimal, as §4 shows. Deleting the lowest slot keeps the expanded coefficient markings at the other slots; deleting all the way to the last removes the conductor. These examples have the original source slot indices rather than extrapolated higher test frequencies.

## 3. Why complete successive protection forces this rank

Here is a lower bound independent of the presentation (1). Consider any finite integral **closed algebra** of actual Witt receiver tuples in the indicated canonical jet-product, containing the old literal \(\mathbb Z_p[\xi_0]\). Require it to preserve the exact recomputed top receiver after all lower receivers are deleted. For the rational case \(e=1\) assume the top width \(n_h\ge2\) and require only that its pure unit conormal, with zeroth value zero, can be lifted. This is exactly a retained native test of \(Y_1\) in the actual \(X\) order-two top slot.

Take an actual lift \(F\in A_{\inf}\) of this top conormal. Then \(F=\xi_h G\), and \(\theta_h(G)\) is a unit. If \(\theta_h(G)\) is a unit, all \(\theta_j(G)\) are units: write \(G=[g_0]+pG_1\); mod the maximal ideal of \(\mathcal O_{\mathbb C_p}\) only the first Witt digit remains, and its Frobenius powers remain units. It follows that
\[
 \mathrm v\bigl(\theta_j(F)\bigr)=p^{-(h-j)}\quad(j<h).
\]
Hence in any lower retained receiver the residue coefficient field generated by the protective algebra has degree at least \(p^{h-j}\) over \(\mathbb Q_p\), because that denominator must divide its ramification index. Inside the chosen \(K_j\) it must be the whole \(K_j\). This lower bound did not assume that the lift was the particular root \(\xi_h\).

For the pure tame top with \(e>1\), assume preservation of its native primitive root *value* \(p^{1/e}\) (an actual bracket value, not necessarily a canonical zero-conormal scalar lift). Then \(\mathrm v(\theta_h(F))=1/e<1\). In the Witt expansion \(F=[g_0]+pG_1\), the first digit dominates at that receiver. At every earlier receiver its valuation is therefore exactly \(1/(e p^{h-j})\); it remains less than one so it still dominates. Thus the same lower bound gives the full \(K_j\) in the tame case too.

Finally the old \(\xi_0\) already produces distinct rational scalars \(p-p^{p^j}\) at the receivers, with nonzero derivative in each \(\xi_j\). Rational polynomial interpolation with multiplicities therefore supplies the separate receiver idempotents and the full \(\mathbb Q_p[X_j]/X_j^{n_j}\) inside the old rationalized algebra. In a retained factor of the protective algebra, lift a \(\mathbb Q_p\)-basis of its forced residue field \(K_j\) and multiply it by \(1,X_j,\ldots,X_j^{n_j-1}\). The resulting tuples are independent by looking at the first nonzero jet coefficient. Thus any such algebra has rank at least
\[
 \sum_j e p^{h-j} n_j ,
\]
the rank attained in (1). No presentation preserving these genuine tests by closed multiplication can use fewer directions; a merely additive set of selected test columns is not subject to this rank lower bound.

In particular a single rank-five extension of the rational \((2,2)\) link can repair the first lower-width deletion, as before, but cannot protect the complete succession through discarding the lower receiver. The full two-width rank is \(6\) at \(2\) and \(8\) at \(3\), instead of rational rank \(4\). One can add \(\xi_1\) as a single new *algebra generator* rather than separately naming all its powers, but closed multiplication then forces precisely these larger ranks. For unbounded successive compatible root refinement at a retained lower receiver there is no fixed finite rank: the valuation denominators are unbounded. This does not preclude the genuine directed polynomial tower before truncations (whose literal maps are \(T_h=T_{h+1}^p\)).

## 4. The sharper rational boundary when the last slot is only a value

Let \(e=1\) and let the final retained receiver \(s\) have width one. If there is any other retained receiver, write \(m<s\) for the penultimate index. Refine only to \(\xi_m\), not \(\xi_s\). At each \(j\le m\), the previous construction uses the coefficient degree \(p^{m-j}\). At the last slot \(\xi_m\) is the literal scalar \(a_s=p-p^{p^{s-m}}\). With \(Z=\xi_m\) and \(f_r(Z)=p-(p-Z)^{p^r}\) for \(r\ge0\) (so \(f_0(Z)=Z\)), the exact protective order is
\[
 \mathbb Z_p[Z]\Big/\left((Z-a_s)\prod_{j\le m} f_{m-j}(Z)^{n_j}\right).
\tag{3}
\]
To verify the full native image, perform the same successive subtractions at \(j\le m\), whose kernel parameters are polynomials in \(Z\). At the last scalar slot, after dividing by the preceding parameters, simply subtract the remaining rational integral constant. No division by or adjoining of \(\xi_s\) is needed at this last width. Thus widths and all receiver deletions again act by deleting the same polynomial factors. Formula (2) applies to the earlier pairings with depth \(m\), and each earlier factor contributes \(n_j\) to the last-factor conductor, since \(f_{m-j}(a_s)=p-p^{p^{s-j}}\) has valuation one.

The rank \(1+\sum_{j\le m}p^{m-j}n_j\) is minimal for a closed protective presentation of all the deletions here. Retain just the last two scalar readings of the original source, by truncating the penultimate receiver to its value. The actual \(\xi_m\) has their values \((0,a_s)\), which each exact protective extension must lift. Such a lift is \(\xi_m G\) with \(\theta_s(G)=1\), since \(a_s\ne0\); thus every earlier value has valuation \(p^{-(m-j)}\) exactly as in §3, forcing the ranks stated. For the actual \(D\) profile \((2,1,1)\) at \(2\), (3) is \(f_p(Z)^2 Z(Z-E)\) with generator \(\xi_1\), rank \(2p+2=6\) and conductor length \(5\). For the actual \(D\) profile \((2,1)\) at \(3\), \(m=0\), giving rank three and length two as in the native two-center order. The one-slot scalar case is just its ordinary rank-one order.

In particular one scalar protective chart can cover **both actual \(X,D\) profiles** at a prime before making their individual receiver cuts. At \(2\) take widths \((2,2,1)\) and generator \(\xi_1\), with polynomial \(f_p(Z)^2 Z^2(Z-E)\). Its rank is \(2p+3=7\) and the conductor length is \(8\); retaining the respective source bands is just taking the corresponding subproduct. The top pair alone forces the same lower field in any closed protective extension, so this joint rank is sharp for simultaneous inherited widths and exact recomputed upper pair. At \(3\) the widths \((2,2)\) already contain both profiles, with rank eight and conductor length four. This is a scalar linked chart over the common marked geometry; it does not say that the \(D\) and \(X\) slope rows are the same.

There is an exact separate check of the genuine dyadic \(D\) defect in the old *fully rational* carrier. Write \(E_1=p-p^p,\ E_2=p-p^{p^2}\). After dropping the lowest slot, every old integral input with rational lower jet \(a+b\xi_0\) is \(a+b\xi_0+\xi_0^2G\). The residual rational upper values of \(G\) at slots 1 and 2 range over all pairs \((c,c+E_1d)\) with \(c,d\in\mathbb Z_p\) (subtract the slot-1 constant and use \(\xi_1\)). Thus the projected old lattice is generated by
\[
 (1,1),\quad (E_1,E_2),\quad (E_1^2,E_2^2),\quad (0,E_1E_2^2).
\]
In the recomputed upper basis \((1,1),(0,E_1)\), the second-coordinate image has valuation \(\min(p-1,2)\), as \(v_p(E_2-E_1)=p\) and \(v_p(E_2+E_1)\ge1\). For the actual three-slot \(D\) band \(p=2\), the defect is precisely \(\mathbb Z_2/2\). The one missing additive upper value is supplied by \(\xi_1\); closing the rank-four rational presentation under multiplication with that port forces rank six, not rank five. This is an ordinary-value obstruction, distinct from the actual paired \(X\) conormal obstruction.

If one later discards some slots and wants to **recompute the minimal coefficient field** rather than keep the existing protective ambient, that field can become smaller. It is then recovered by intersecting with the smaller marked canonical coefficients, not by a ring retraction that fixes the old root. Indeed after rationalizing, such a retraction on a retained factor would give a field map from a strictly larger pure radical field into the smaller one over the inherited field, which is impossible. This is a second distinction between a literal deletion in one protected order and a newly minimal presentation of the retained data.

Run **python3 check-openai-beal-successive-witt-restrictions-and-root-tower.py** for exact CRT determinants, component conductors, prime-root refinement and marked source profile controls. The proof of minimal rank uses the actual first Witt digit and does not numerically simulate it.
