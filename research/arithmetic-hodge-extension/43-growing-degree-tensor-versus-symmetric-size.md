# AHE60 — Growing-degree suppression versus full-tensor amplification in the true Hodge metric

CP-H14 / H-012 / G-Amp. On the actual semistable Hodge lattices AHE1–2/34–35/38/41–45/48/53–54. CP092-R is a theorem for tensor powers of fixed evaluated diagrams; the growing symmetric degrees below are different objects. No target size inequality, free jump choice or external tensor comparison used.

## 1. Uniform-in-degree triangular estimate on the actual small-size family

Fix one of the ten actual low-dyadic reference fields K, d=[K:Q], and a curve in its class. Let \(R=\operatorname{rad}_{\rm odd}(abc)\), \(\tau=A_{\rm raw}/\pi\), \(b_0=\tau R\), and assume \(b_0\le1/8\). The actual primitive section minimum satisfies \(S\asymp_K b_0>0\) (AHE35). This includes eventually the charge-inclusive small-size families of AHE50. Use any allowed local jumps \(0<\theta_v<1\), possibly varying with the symmetric degree k. Write \(\mathfrak J\) for the actual difference ideal in raw coordinates from AHE34 and \(m_0\) for an actual minimizing raw coefficient. The exact contraction coset distance is
\[
 D_k=\min_{m\in k m_0+\mathfrak J}\|m+k\alpha_{\rm raw}\|_{\rm RMS}.
\]
Thus \(S^{[k]}=\tau D_k/k\) in the notation of AHE48. The first coefficient in every native degree has the same difference lattice; every allowed first coefficient occurs by setting the other relative coefficients to zero. This uses the actual primitive quotient and is not division of the section lattice by k.

AHE53 gives an explicit upper remainder for all k, with its fixed-field factor \(d^2\operatorname{rd}(K)^2/4\), not an implicit constant growing uncontrollably with k. For the actual rational coefficient moduli \(J_i\le R^i\), its summands are bounded by \((4b_0)^{2i}/\binom ki\). For \(0\le A\le1/2\) and k>=2,
\[
 \sum_{i=2}^k {A^{2i}\over\binom ki}\le {8 A^4\over k^2}.
\]
Indeed for \(2\le i\le k-2\) use \(\binom ki\ge k(k-1)/2\) and the geometric series, and separately bound the last two terms by \(A^4/k^2\) each when k>=4. The small degrees two and three satisfy the displayed weaker constant directly. The exact checker verifies the bound at the worst normalized value A=1/2 through k=256. Therefore the actual triangular proof yields the uniform estimate
\[
 \boxed{0\le S_k^2-{\tau^2D_k^2\over k}
       \le {2 d^2\operatorname{rd}(K)^2(4b_0)^4\over k^2}.}
 \tag{60.1}
\]
Here \(S_k\) is the full minimum for the degree-zero actual free image of the native symmetric power with its true quotient metric; the coherent specialization torsion is not being declared a free improvement of its metric. Formula (60.1) works for every degree and allowed jump profile, with all constants displayed. The proof uses the actual ideals containing \(2^{2i}J_iO_K\), including the dyadic scale; it is not a dimension-free assertion about an arbitrary chosen lattice.

Since \(\mathfrak J\) contains \(4R O_K\), the short-house basis rounding of AHE38 gives \(D_k\le 2d\operatorname{rd}(K)R\), for every k. For odd k the actual dyadic primitive trace obstruction of AHE48 excludes rational m from the contraction coset, and its odd-node dispersion gives \(D_k\ge R/(2\operatorname{rd}(K)^2)\). Combining proves
\[
 \boxed{S_k\ll_K S/\sqrt k\quad(k\ge2),\qquad
 S_k\asymp_K S/\sqrt k\quad(k\ {\rm odd}).}
 \tag{60.2}
\]
The constants here are independent of k, the chosen allowed jumps and the curve in the fixed reference class on the stated small-size domain. More precisely in odd degree \(S_k=(\tau D_k/\sqrt k)(1+O_K(b_0^2/k))\). This is a genuine growing-degree suppression theorem for the actual symmetric primitive-section minimum, not a tensor-power amplification theorem. It does not contradict AHE48's square-root amplification on the different relative near-split domain \(2kS\le\lambda\).

For every fixed such curve there are also infinitely many even degrees with faster suppression. Put \(M=2^{\lceil(\kappa+2)/3\rceil}R\) and choose integer r_0 with the odd-node residues and \(2^{\lceil(\kappa+2)/3\rceil}|r_0\). For even k, the actual rational contraction coset contains \(k r_0+M\mathbf Z\): the odd node residues are multiplied by k, and \(v_2(kr)>(\kappa+2)/3\) in the actual dyadic frame, as in AHE53. Dirichlet approximation applied to \(2(\alpha_{\rm raw}+r_0)/M\) supplies infinitely many even k with \(D_k\le2M/k\) (if this real number is rational take multiples of its denominator). This requires no conjectural irrationality of the Hodge slope. Consequently along those degrees
\[
 S_k\ll_K b_0/k^{3/2}+b_0^2/k.                       \tag{60.3}
\]
For a fixed curve, all these minima remain positive by the exact-zero theorem AHE42/47, but they tend to zero. Neither formula gives a small original S by reversing an integral map for free.

## 2. Actual full tensor power retains all primitive contractions

Let \(\mathscr T_k\) be the actual normalized RMS primitive-section minimum for the quotient \(B^k\) of the degree-zero part of the full **native tensor power** \(M^{\otimes k}\) of the actual Hodge coefficient. Its real metric is the actual tensor Hilbert metric. The same following estimate holds for the ordinary evaluated tensor product \(U^{\otimes k}\), if that source is specified instead; no equality of those two finite lattices is asserted. Apply the actual quotient map on all but one factor. For each of the k choices the resulting map has target \(U\otimes B^{k-1}\) and primitive quotient, because the other B factors have grade zero. In orthogonal Hodge units the error components of these k contractions are orthogonal: they are exactly the components with W in one specified factor and the orthogonal quotient lift in all others. Consequently
\[
 \boxed{\sqrt k S\le \mathscr T_k\le
 \sqrt k(1+dS^2)^{(k-1)/2}S .}                         \tag{60.4}
\]
The upper bound is the actual pure tensor of an original minimizing section, with the original metric; its embedding-wise error squared is \((1+|y_\sigma|^2)^k-1\). No factorial denominator appears in the lower bound. Unlike the symmetric contraction D_k, the k separate contractions are each integral primitive sections, not merely their sum with quotient k.

Along the actual fixed-field small-size families of AHE50 take odd k tending to infinity with \(k S^2\to0\) (for instance choose k of order \(n^{r-1}\) in that construction). Then \(\mathscr T_k/(\sqrt k S)\to1\), whereas \(S_k\asymp_K S/\sqrt k\). Their ratio is of order k. Thus symmetrization is a genuine large loss of nondegeneracy on these **actual primitive minima**, although it is a norm-one quotient at infinity. This is not a statement that tensor powers of a fixed primitive tensor section lose their norm; it is a comparison of the two specified actual quotient problems in growing degree. No full higher marked coefficient is identified with either.

Any affine or linear integral return from the symmetric primitive torsor to the full primitive tensor torsor that preserves the actual orthogonal reference has defect Lipschitz norm at least \(\mathscr T_k/S_k\) (apply it to an actual minimizing symmetric section). This gives a growth obstruction to an uncharged, reference-preserving return; if the orthogonal reference is not preserved, its displacement is an additional real error term and this lower bound alone does not apply. This explicitly identifies the missing comparison condition rather than inferring a metric equivalence from norm-one symmetrization.

## 3. Canonicity of universal rational reference-preserving return

There is a stronger rigidity test for actual rational families, independent of the arbitrary root-weight choice. Work in the Legendre family \(y^2=x(x-1)(x-t)\) over the shape line with generic \(w=dx/(2y),v=xw\) and their true real Hodge metric for \(0<t<1\). The orthogonal quotient lift is \(v-f(t)w\) in the AHE14 normalization (roots 0,t,1). The function f is transcendental over \(\mathbf C(t)\): as \(t\to0^+\), \(f(t)\sim1/\log(16/t)\). In any nonzero polynomial relation \(\sum a_{ij}t^i f^j=0\), after clearing denominators choose least i and then least j with nonzero coefficient. Every other monomial divided by that one tends to zero; hence no such relation can hold. A relation on a real interior interval would extend along (0,1) by analyticity. Transcendence also persists over every algebraic function-field extension. This elementary cusp proof is already the analytic input in AHE37; it is not a claim about algebraicity of the value at any isolated non-CM curve.

Let J be a rational family of linear right inverses of actual symmetric multiplication \(V^{\otimes k}\to\operatorname{Sym}^k V\), over the shape function field or a finite algebraic extension (on a compatible analytic branch). If it sends the actual orthogonal primitive symmetric reference to the full orthogonal tensor reference at every point of an open real interval, then J is **exactly the canonical polarization** \(J_{\rm pol}\). Indeed the difference \(J-J_{\rm pol}\) annihilates \((v-f(t)w)^k\); every coordinate is a polynomial in f with algebraic function coefficients, all of which must vanish by transcendence. All binomial coefficients in that expansion are nonzero in characteristic zero. The same argument applies to rational affine maps restricted to the primitive quotient-one affine hyperplane, absorbing the affine constant in its degree-zero monomial. It does not assert uniqueness of a reference-preserving rational map at an isolated curve.

The true Hermitian norm of this forced map is one, by the canonical symmetric Hilbert inclusion. Its full native free-tensor scalar clearing in degree k is exactly \(B_k=\operatorname{lcm}_{0\le i\le k}\binom ki\) on the original-base valuation convention of AHE54; at each local homogeneous monomial it distributes a coefficient among \(\binom ki\) words with equal coefficient \(1/\binom ki\). For the evaluated product \(U^{\otimes k}\) add the exact carries \(i-\lceil i\theta_v\rceil\) in each relevant valuation as in AHE54. In particular the normalized global finite logarithmic cost of the full native free return is at least
\[
 \log B_k\ge k\log2-\log(k+1)
\]
by the sum of the binomial row. This is a genuine obstruction to sublinear scalar clearing for **universal rational reference-preserving returns** in growing degree, with the actual metric and arithmetic quotient retained. It does not assume permutation invariance as an additional hypothesis; reference preservation in a rational family forces the canonical symmetric map. At a fixed isolated curve of algebraic slope this argument does not force uniqueness, and no global canonical fractional jump is chosen by it.

AHE61 computes the additional torsion condition when this canonical comparison must extend through the entire coherent conductor-pair deformation, rather than only its free image. The original higher supported marks and their Frobenius, phase/Ext and W paths are not represented by these pure tensor operations. The independent lower-size estimate for the original S remains open.
