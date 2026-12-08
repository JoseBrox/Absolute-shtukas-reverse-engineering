# AP65–66 — Actual rank of the common marked quotient at every active Tate prime

**C-009 / CP-C15.** This uses AP63's new rational specialization proof (with its explicit Guo–Yang/Liu–Zhu theorem inputs), AP42a's actual moment decomposition and the common indexed marked quotient CB38–41 of CP-053. It does not depend on the missing historical ring identification of AP47. It proves actual local nonvanishing even at exceptional primes, gives depth-uniform inverse bounds with a stated cyclotomic dependence in the good-normalization range, and computes exact inverse orders in the known anisotropic diagonal lattice. No all-place sublinear inverse estimate or independent lower degree is asserted.

## AP65a. The two actual vectors and cancellation at 2

Fix even \(k\ge4\) and an active Tate completion with \(q=t^2,\ d=v_p(t)>0\) in the conventions of AP19/AP42/CB39 (at 2 use the corrected active Tate depth). Work with the actual zero-projected-valuation cohomology space \(H_p\) and integral-image lattice \(L_p\) of CB38. With the local labels \(0,+,-\), put
\[
 X=\alpha(E_+-E_-),\quad
 Y_1=\alpha(E_0-E_+)-\beta(E_0+E_++E_-),\quad Z=Y_1+X/2
\]
using \(\alpha=[b_k(1-r_k)]^{-1},\ \beta=[b_k(1+2r_k)]^{-1}\). These are actual classes. As in CB39 the orientations of the indexed exterior basis and the homogeneous values of \(f\) are changed together. In particular \(Z\) includes the genuine cyclotomic bottom \(C_0=\psi_0 C_{p,k}\), \(\psi_0=\alpha-\beta\), and all even-order positive moments. At 2 we use the rational class identity (42.1–2), not the odd-prime finite-root isomorphism (39.2).

Put \(u=2^k\alpha/k!\), \(\Gamma_j=(-2)^j(k)_j\), and use \(F_j,H_j\) of AP42b. AP63 evaluates the actual positive-order terms in the Hodge-adapted basis, and the bottom class contributes only at index \(k\). The formulas (42.3) become
\[
 X_j=u\Gamma_j F_j(t),\qquad
 Z_j=-3u\Gamma_j\,2^{k-j-1}G_j(t^2)
                      +\mathbf 1_{j=k}C_0^{\rm par},
 \quad G_j(T)=H_j(T)-2^{-j-1}H_j(T^2),                         \tag{65.1}
\]
where \(C_0^{\rm par}\) is the intrinsic filtered parameter of the actual bottom class. This does not assign that parameter at 2 from an ordinary point formula. In particular the following proof uses only indices \(j<k\). In the eigenframe the same vectors have AP38's binomial shear; we use the Hodge frame throughout.

The combined series has a useful exact dyadic integrality:
\[
 [T^{2^a m}]G_j(T)=
       2^{a(k-j)}\,\frac{\sigma_{k+1}(m)}{m^{j+1}}
       \quad(m\text{ odd},\ a\ge0).                            \tag{65.2}
\]
For \(a\ge1\) this follows by subtracting \(\sigma_{k+1}(2^{a-1}m)\) from \(\sigma_{k+1}(2^a m)\) in the common denominator. For \(a=0\) it is the original odd coefficient. Hence all \(G_j\) for \(0\le j\le k\) have integral 2-adic coefficients and leading term \(T\). The potentially troublesome denominators of the two separate even series have canceled.

## AP65b. All-active-prime rational rank two

For nonbottom indices define \(\ell_j=Z_j/X_j\) whenever the denominator is nonzero. We exhibit two indices where the denominator is nonzero and these ratios are different, with exact minor valuations in the stated parameter basis.

* For \(p\ge5\), or \(p=3,d\ge2\), use \(j=0,1\). The odd series \(F_j(t)\) has leading valuation \(d\) and \(G_j(t^2)\) has leading valuation \(2d\), by the termwise bound from the denominator \(n^{j+1}\). More precisely their ratios to the leading monomials are \(1\) modulo \(p\). Consequently \(\ell_j=(-3\cdot2^{k-j-1})t\) times a unit congruent to 1 modulo \(p\). The two rational leading coefficients differ by the \(p\)-unit factor \(2^{k-2}\) after removing \(-3\). Thus
\[
 v_p(X_0Z_1-X_1Z_0)=
 2v_p(u)+v_p(\Gamma_1)+3d+v_p(3).                            \tag{65.3}
\]
* For \(p=2\), again use \(j=0,1\). Every odd-series coefficient is integral, with leading term \(t\); (65.2) gives the leading term \(t^2\) in the combined even series. Therefore \(v_2(\ell_0)=d+k-1\) and \(v_2(\ell_1)=d+k-2\). Their valuations differ, so
\[
 v_2(X_0Z_1-X_1Z_0)=
 2v_2(u)+v_2(\Gamma_1)+3d+k-2.                               \tag{65.4}
\]
* For \(p=3,d=1\), use \(j=0,2\), both nonbottom since \(k\ge4\). The unique minimal term of \(F_2(t)\) has index 3: its valuation is \(3-3v_3(3)=0\), since \(\sigma_{k+1}(3)=1+3^{k+1}\) is a unit. Every other odd-index term has positive valuation. The leading term of \(G_2(t^2)\) still has valuation 2, since \(2(n-1)>3v_3(n)\) for \(n>1\). Thus \(v_3(\ell_0)=2\) and \(v_3(\ell_2)=3\), giving
\[
 v_3(X_0Z_2-X_2Z_0)=
 2v_3(u)+v_3(\Gamma_2)+3.                                    \tag{65.5}
\]

All strict leading-term assertions above use convergence and the elementary inequality on \(v_p(n)\); no cancellation by the unknown cyclotomic constant can affect these nonbottom minors. This proves \(X\wedge Z\ne0\) at **every active Tate prime**, for every \(k\ge4\), including at 2 and regardless of odd-prime fixed-weight cyclotomic nonvanishing. The parameter map is the intrinsic semistable comparison (AP22a and AP63), so this is a rank statement in actual local cohomology.

Consequently CB38's original rank-two map \(W_p:B_{\mathbb Q_p}\to H_p\) is injective at every active place. The marked kernel \(W_p(K)\) is a genuine line and the induced map from the fixed rational quotient \(Q=B/K\) is everywhere nonzero there. This is stronger than the shallow saturated tests of CB39, without asserting saturation in every depth. It retains the full diagram and both other cusp residues, rather than identifying scalar multiples of raw classes. Together with CB41's actual indexed metric at weight four this supplies faithfulness of the specified active-place diagrams. It is not a proof of a common higher filtered arithmetic coefficient quotient, all-place sublinear inverse budget, independent real lower degree, or promotion criterion.

## AP66a. Good-normalization inverse bounds

Use \(p>k+2\), excluding the fixed rational weight factors as in CB39; in particular \(u,\alpha,\beta,\psi_0\) are units. For the precise comparison with the global source also exclude \(p\mid D_kG_*\). Put \(s=\operatorname{ord}_{L_p}X\), \(b=b_p^{\rm quot}\) as in CB39. We now know \(b<\infty\). Let \(C^-=2k+1\), the absolute cube lifting allowance GT24 in this range. All the coordinates \(X_j\) have valuation \(d\), and all the analytic coordinates of \(Z-C_0\) have valuation \(2d\): here \(p-1>k+1\), so the first term strictly dominates in all the indicated series. The absolute cube inclusion gives
\[
 s\ge\max(0,d-C^-),\qquad
 Z-C_0\in p^{\,2d-C^-}L_p.                                  \tag{66.1}
\]
These are now applications to actual period coordinates, by AP63, not a premise concerning the disputed relative stalk.

A simple upper bound not requiring bottom nonvanishing follows from the actual contraction to the first two grades. At a good prime the normalized contraction to \(\operatorname{Sym}^1 H_q(1)\) maps the integral coefficients integrally (top factor 1, grade-one factor \(1/k\)) and gives the saturated two-grade quotient. The determinant of its actual integral-image zero-valuation lattice is \(p^3\) in the two Hodge parameters, by CB25/A97 (the successive top unit Kummer and bottom Tate lattices have factors \(p,p^2\)); the determinant scaling \(1/k\) is a unit. The image of \(\wedge^2 L_p\) is therefore contained in that determinant lattice. Equation (65.3) gives its actual minor order \(3d\). Using CB39's exact marked-kernel identity (39.6) yields
\[
                      0\le b\le 3d-3-s .                    \tag{66.2}
\]
No equality of the full lattice with a coordinate cube is used.

If the cyclotomic bottom has finite order \(\nu=\operatorname{ord}_{L_p}C_0\), we have the following depth-independent bound:
\[
 b\le\max\left(\nu+C^- -1,\ \left\lfloor
                  3(C^-+\nu)/2\right\rfloor-3\right).        \tag{66.3}
\]
Indeed when \(2d>C^-+\nu\), (66.1) shows \(\operatorname{ord}_{L_p}Z=\nu\) and \(\nu<d+s\). Hence CB39.7 gives \(\nu\le b\le\nu+d-s-1\le\nu+C^- -1\). In the other range use \(d\le(C^-+\nu)/2\) and (66.2). This is an effective \(O(k+\nu)\) bound at every depth for each prime with nonzero bottom; \(\nu\) remains the genuine order, not a selected unit. If \(\nu=\infty\), use (66.2) and the all-active rank proof, not (66.3). CB39's sharper primitive shallow ranges remain in force. Summing \(O(k+\nu)\log p\) at arbitrary active primes need not be sublinear in \(h\).

## AP66b. Exact inverse order in the high-power anisotropic lattice

Under the same good-normalization assumptions suppose the actual lattice is the diagonal one of CB25/A114 (e.g. \(q=q_0^{p^M}\) with \(M\ge k+1\)). In the Hodge basis this is \(\bigoplus_{j=0}^k p^{j+1}\mathbb Z_p B_j\). Write \(x_j=X_j/p^{j+1}\), \(z_j^{\rm an}=(Z_j-\mathbf1_{j=k}C_0^{\rm par})/p^{j+1}\). Set
\[
                 s=d-k-1,\qquad v_{\rm an}=2d-k-1=s+d .
\]
In this range \(d\) is large and \(s\ge0\). The actual order of \(X\) is \(s\). The valuations are \(v_p(x_{k-l})=s+l\), \(v_p(z_{k-l}^{\rm an})=v_{\rm an}+l\). Put \(\nu=v_p(C_0^{\rm par}/p^{k+1})\), the actual integral bottom order (infinity allowed). We have the exact formula
\[
 \boxed{
 \begin{array}{ll}
 b=\nu+1, &\nu<v_{\rm an},\\
 b=v_{\rm an}+1, &\nu>v_{\rm an},\\
 b\in\{v_{\rm an}+1,v_{\rm an}+2\},&\nu=v_{\rm an}.
 \end{array}}                                                \tag{66.4}
\]
In the equality case the larger value occurs exactly when the adjacent bottom minor has its first coefficient canceled modulo \(p\).

To prove it, divide coordinate-wise to get \(Z_j/X_j\) (unchanged by the diagonal scaling). The analytic part has valuation \(d\) with leading coefficient \(-3\cdot2^{k-j-1}t\). Adjacent analytic ratios have difference of valuation \(d\). Only the bottom ratio includes a further term of valuation \(\nu-s\). If \(\nu\ne v_{\rm an}\), the minor with indices \(k-1,k\) has valuation \(s+\min(\nu,v_{\rm an})+1\); every other minor has at least that valuation by the displayed coordinate orders. When equality holds, if that adjacent minor cancels, the ratio at \(k\) agrees at its leading order with the one at \(k-1\); the ratio at \(k-2\) differs from the latter by valuation \(d\) (their leading factors are \(-6\) and \(-3\)). The \(k-2,k\) minor then has exact valuation \(s+v_{\rm an}+2\), and all other minors have at least that valuation, including the canceled adjacent one. Subtract \(s\) by CB39.6. This proves (66.4) using the actual lattice equality, not just its covolume.

In particular for a primitive bottom (\(\nu=0\)) and such high-power parameters the exact inverse order is **one**, rather than a loss growing with \(d\). On the good source and with the reduced target layer of CB38 this is inverse cost \(\log p\). It is a useful check on any conjectured all-depth unit norm. On the subset of active odd primes where \(q=q_0^{p^M},\ M\ge k+1\), and the bottom is primitive, \(d\ge p^{k+1}\) since \(p\) is odd. Using \(\sum d\log p\le3h\), a cutoff \(P\ge2\) bounds the sum of these inverse costs by \(O(P)+3h/P^{k+1}\) (Chebyshev bound below \(P\)). For fixed \(k\ge4\) this is \(O(h^{1/(k+2)})\), and uniformly over the existing growing weight cutoff the coarser choice \(P=(1+h)^{1/6}\) gives \(O(K_* (1+h)^{1/6})=o(h)\) on that specified subset. This estimate does not cover the other active primes or arbitrary nonprimitive bottoms; no all-prime cyclotomic nonvanishing assumption is made.

**Dependencies and limitations.** AP63's proof of rational specialization, AP42's actual class decomposition, AP48–49's cyclotomic lattice, GT24/CB25/A114, CB38–39's actual marked quotient and CB41's indexed global lattice. The finite computations in check_c15.js test the indicated analytic leading valuations and diagonal-lattice minor identities, not actual period rings or general cohomology lattices. The common indexed diagram is now faithful at every active Tate place by AP65, but its higher geometric/original-model realization, inactive places, full inverse budget and independent lower bound remain open. The nonselected boundaries, marked kernel, and AP36/A90 source ideal are not discarded. No AP4, RAG-P1, or merge.
