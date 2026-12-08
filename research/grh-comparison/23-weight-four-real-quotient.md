# CP-053 / CB40–41 — Weight-four full real rank and an actual indexed global quotient

**Track:** D/main, F0.5c. **Status:** uniform analytic real-rank theorem at fixed weight four, with an exact compact-interval certificate, and a finite/real comparison of actual indexed arithmetic quotient lattices. The common rational quotient has the actual active-place local maps of CB38–39. It is not a constructed quotient of higher filtered coefficient objects or an independently lower-bounded target. No AP47 closure, AP4 or RAG-P1.

## CB40. Full real rank at weight four

Use AP24's actual polarized real regulator on the three normalized higher Eisenstein classes, and the notation of CB38. Relabel the two summands so \(a\le b\). In the rectangular uniformization write \(Y=K(1-a/c)/K(a/c)\ge1\) and \(h_\infty=\log(c/a)\), with \(\pi Y=h_\infty+O(1)\). This result concerns **weight \(k=4\)** throughout. It proves full rank on the three-dimensional class span, not just CB9/CB36's selected planes. In particular it does not extrapolate to weight two, where AP24 proves that full rank is impossible.

**Theorem.** The actual real regulator on \(U_4\) is injective on the real span, and in the indicated basis it has
\[
 \log\|\eta\wedge\xi_a\wedge\xi_b\|_\infty
 =-h_\infty+O(\log(2+h_\infty)),
 \quad \xi_a=g_b-g_c,\quad \xi_b=g_c-g_a .
 \tag{40.1}
\]
The wedge on the left is the wedge of the actual regulator images. The implied constants are fixed-weight constants. This assertion includes the limiting square period lattice \(Y=1\).

### The three actual coordinates and their raw determinant

In the AP24 formula with \(r=k/2+1=3\), use the central, adjacent and outer Hodge coordinates (respectively the monomials with indices \((2,2),(3,1),(4,0)\), suppressing the fixed coordinate signs and taking real series by reflection). For \((m,n)\ne(0,0)\) put
\[
 F_j(m,n;Y)=\frac{(n^2Y^2)^j}{(m^2+n^2Y^2)^{3+j}},\quad j=0,1,2.
\]
At \(j=0\) the numerator is one. The central, adjacent and outer series for any character are respectively the sums of \(F_0,\ F_0-2F_1,\ F_0-8F_1+8F_2\), with that character. These identities are the elementary cosine-of-double/quadruple-angle identities obtained from AP24's denominator \(\bar\gamma^{\,i+1}\gamma^{j+1}\); imaginary parts vanish by reflection. The constant triangular change of these three coordinates is invertible. AP24 gives their nonzero fixed weight scales times \(Y^3\), including the polarized symmetric tensor factors and Tate convention. Thus bounding the raw three-coordinate determinant bounds the true Hodge triple volume, with factor a fixed nonzero constant times \(Y^9\). The normalizations of \(\eta\) and the two differences are nonzero constants at this fixed weight (AP19/AP24/CB9); no desired determinant is used to set a scale.

Let \(s_0=2\zeta(6)\), \(V_0=(s_0,0,0)\). Sum the three-component vector of \(F_j\) over \(n\ne0,m\in\mathbb Z\), writing \(R_o,R_e\) for the untwisted rows with odd/even nonzero \(n\), and \(H_o,H_e\) for their \((-1)^m\)-twists. Set \(R=R_o+R_e,\ V=V_0+R,\ H=H_o\). The characters of the isolated and moving torsion points are \(I=(-1)^n,\ M=(-1)^m,\ MN=(-1)^{m+n}\) in some order of the moving pair. The untwisted column of \(\eta\) is \(V\), up to a nonzero constant. The moving difference is \(2H\), up to sign and normalization. With \(c_0=1-2^{1-6}=31/32\), an alternative difference \(v_I-v_M\) is
\[
 V-2R_o+c_0V_0-H_e-H_o .
\]
If the actual second difference is \(v_I-v_{MN}\) or its negative, replacing it by this one changes the determinant only by sign or by a multiple of \(H\), which has no effect on its absolute value. Thus it suffices to bound the raw determinant
\[
 D(Y)=\det(V,H,c_0 V_0-2R_o-H_e).
 \tag{40.2}
\]
All columns are actual series with absolutely convergent row sums; these are not an auxiliary independently metrized coordinate model.

### Analytic bound for \(Y\ge2\)

For \(B=|n|Y\) the Fourier transform with kernel \(e^{-2\pi i\nu x}\) of \(B^{2j}(x^2+B^2)^{-3-j}\) is
\[
 \frac{\pi e^{-z}}{2^{2+j}(2+j)!\,B^5}P_{2+j}(z),
 \quad z=2\pi B|\nu|,
\]
where
\[
 P_2=z^2+3z+3,\quad
 P_3=z^3+6z^2+15z+15,\quad
 P_4=z^4+10z^3+45z^2+105z+105 .
\]
This follows from the elementary transform \(\pi e^{-2\pi B|\nu|}/B\) for \(1/(x^2+B^2)\), successively applying \(-\partial_B/(2sB)\) to pass from exponent \(s\) to \(s+1\). The polynomial recurrence is \(P_s=(z+2s-1)P_{s-1}-zP_{s-1}'\). Thus the transforms are nonnegative, and Poisson summation on the integer and half-integer frequencies is absolutely convergent. For \(z\ge6\), \(P_3\ge6P_2\) and \(P_4\ge10P_3\): the differences are \(z^3-3z-3\) and \(z^4-15z^2-45z-45\), positive there. For each half-integer frequency at \(Y\ge2\), \(z\ge2\pi>6\). Hence for the components numbered \(0,1,2\),
\[
 H_2\ge\tfrac54 H_1,\quad H_1\ge H_0>0.
 \tag{40.3}
\]
Here \(H_2\) means component 2 of \(H=H_o\), not the even row. Also \(0\le H_{e,j}\le R_{e,j}\) by the positive Fourier sums and the absolute-value bound on the direct series. In the untwisted rows each component \(0,1,2\) is nonnegative, and the components decrease in that order pointwise.

For clarity, the following elementary estimates suffice without an asymptotic error constant left unspecified:
\[
 R_0\le 4Y^{-5},\quad R_{e,0}\le\tfrac1{10}Y^{-5},
 \quad R_{o,1}\ge\tfrac{5\pi}{8}Y^{-5}>\tfrac{15}{8}Y^{-5}.
 \tag{40.4}
\]
Indeed the \(j=0\) sum over \(m\) is bounded by \(B^{-6}+3\pi/(8B^5)\), comparing the decreasing positive summands with their integral. Sum over \(n\ne0\) or even \(n\ne0\), use \(\zeta(5),\zeta(6)<11/10\) (by the elementary integral tail bound), \(\pi<22/7\) and \(Y\ge2\). The \(R_{o,1}\) lower bound is the zero Fourier frequency in the rows \(n=\pm1\), by the displayed transform with \(j=1\).

Expand (40.2):
\[
 D=\det(V_0,H,-2R_o-H_e)
    +c_0\det(R,H,V_0)
    -\det(R,H,2R_o+H_e).
\]
The first term is at least
\[
 s_0\{2(H_2 R_{o,1}-H_1 R_{o,2})-H_1H_{e,2}\}
 \ \ge\ \tfrac{13}{20}s_0 H_2Y^{-5},
\]
using \(H_1\le(4/5)H_2\), (40.4), and \(R_{o,2}\le R_{o,1}\). The second term is nonnegative by (40.3) and \(R_2\le R_1\). In the third term the contribution with \(R_o\) in both the first and third slots is zero, so
\[
 |\det(R,H,2R_o+H_e)|
 \le 6 H_2(2R_{e,0}R_{o,0}+R_0 R_{e,0})
 \le\tfrac{36}{5}H_2Y^{-10}.
\]
Since \(s_0\ge2\) and \(Y^5\ge32\), these inequalities give \(D(Y)\ge H_2Y^{-5}>0\). Retaining \(n=1,\nu=1/2\) in the positive Fourier sum for \(H_2\) gives \(H_2\gg Y^{-5}e^{-\pi Y}\) by the explicit \(P_4\) transform. Thus the raw determinant satisfies \(D(Y)\gg Y^{-10}e^{-\pi Y}\) in this range.

### Certified bound for every \(1\le Y\le2\)

We used a deterministic exact interval certificate, not sampling at rational points. The executed script [check_real_quotient.py](check_real_quotient.py) covers the *entire* compact interval by finitely many certified dyadic subintervals, enclosing the determinant (40.2) with outward integer rounding.

The proof of its enclosure is as follows. On an interval \([A/B,C/B]\) with positive integers \(A,C,B\), each quadrant term of \(F_j\) has lower bound
\[
 B^6(n^2 A^2)^j/(m^2B^2+n^2C^2)^{3+j}
\]
and upper bound obtained by exchanging \(A,C\); multiplication by the symmetry multiplicity \(2\) or \(4\) accounts for \(n\ne0,m\ge0\). Sign changes in the \(H\)-rows exchange the bounds. All arithmetic is in units of \(2^{-64}\), with lower floors and upper ceilings after each product. Truncate the \(m,n\) square at \(L=40\). For all \(Y\ge1\), each \(F_j\) is bounded by \((m^2+n^2)^{-3}\). There are \(8h\) points of square radius \(h=\max(|m|,|n|)\); thus the absolute omitted tail for each nonzero-\(n\) component is at most \(8\int_L^\infty u^{-5}\,du=2L^{-4}\), also for its parity and sign subseries. The \(s_0\) row has its separate upper tail \(2/(5L^5)\). These exact bounds give enclosures for all three determinant columns, then the six-product determinant expansion gives an enclosure for \(D\). Bisect any interval whose resulting lower bound is not strictly positive, with an asserted depth limit 16; the actual certificate terminated at depth 10. Thus verification involves finite exact integer inequalities plus the given analytic tail bound, not an appeal to floating-point arithmetic.

Executed output:
\[
 \begin{array}{c|c}
 \text{intervals evaluated}&417\\
 \text{certified covering intervals}&209\\
 \text{certified counts at depths }7,8,9,10&93,\ 39,\ 47,\ 30
 \end{array}
\]
The minimum certified lower bound over the 209 covering intervals was exactly \(12890024199453980/18446744073709551616>0\). The published code is the executed Python file, Git blob \(5980729f70ef99f7c5ee49ecc32f86077faa8c3b\), SHA-256 \(a1fb2a62122761a4db50c8003d7a0325defa910cb416850cccabc7a5991808f2\). This certificate is for weight four only, with the three stated real coordinates; it is not a computation of any p-adic cohomology. Independent review can check the enclosure and rerun the script using standard Python.

Combining the two ranges and multiplying by the actual Hodge scales, the triple volume is at least a constant times \(Y^{-1}e^{-\pi Y}\) for \(Y\ge2\) and uniformly positive for \(1\le Y\le2\). The upper bound follows from the product of the three actual class norms, using AP24/CB9/CB36 with the moving-pair shortness of \(\xi_a\). Substituting \(\pi Y=h_\infty+O(1)\) proves (40.1). This closes the real-rank warning at **weight four**, not at the growing set of weights.

## CB41. Actual global indexed quotient, matched real metric and its local Tate maps

Use \(B,K,Q=B/K,f\) of CB38 for the given triple. First define the rational quotient independently of any metric on the carried CB16 line. At each coefficient prime \(\ell\) take the **actual quotient image** of the original indexed integral cohomology lattice
\[
 Q_\ell^0=\operatorname{im}\big(\eta\wedge\Lambda_\ell^U\longrightarrow Q_{\mathbb Q_\ell}\big).
\]
Here \(U\) and its integral-image lattice are AP19/AP20/CB2's actual indexed class span, not a local field where one has declared different classes equal. The quotient is identified, in each global coefficient realization, with the quotient of that actual indexed span by \(\eta\) and \(b\xi_a-a\xi_b\). It is a quotient of *spaces of extension classes*, not a claim that the extensions themselves admit a common quotient in a motivic or filtered coefficient category. Its definition is the same rational one at every coefficient prime. Endow \(Q\) with finite lattices \(M_\ell=\ell^{\mathbf1_{\ell\ \mathrm{active}}}Q_\ell^0\). This is the one-layer reduced-radical modification of the actual quotient image lattice; it does not insert a collision-depth divisor. The lattices glue by rational intersection (the bounds below give finite support). Write \(M\) for this arithmetic line.

At weight four give \(B\) the exterior metric induced by \(\eta\wedge\mathcal R_4(U)\), using the actual regulator and the actual exterior norm. Give \(Q_{\mathbb R}\) the **quotient metric** by the real line \(K_{\mathbb R}\). It is positive definite by CB40. This is a new specified real metric defined from all three genuine class realizations; it is neither the metric on the geometric tensor line nor a norm prescribed from the desired covolume. We now compare \(M\) with the original CB16 and the two alternative actual exterior lines.

### All-place rational comparison at weight four

Let \(\bar z\) be the rational basis of \(Q\) with \(f(\bar z)=1\) (write \(f\) also for the induced isomorphism \(Q\to\mathbb Q\)). Then \(\bar e_i=f(e_i)\bar z\). On the standard class basis,
\[
 f(\eta\wedge g_a)=-(a+2b)/3,\quad
 f(\eta\wedge g_b)=(2a+b)/3,\quad
 f(\eta\wedge g_c)=(b-a)/3.
\]
Their differences include \(a,b\), and the gcd of their numerators divides \(3\) since the triple is primitive. Thus the standard image lattice is \(u_0^{-1}\mathbb Z\bar z\), with \(u_0=1\) or \(3\). The actual CB2 inclusions give
\[
 D_k u_0^{-1}\mathbb Z_\ell\bar z
       \subset Q_\ell^0\subset G_*^{-1}u_0^{-1}\mathbb Z_\ell\bar z .
 \tag{41.1}
\]
These finite statements hold for every retained weight, even where we have not proved full real rank. Let \(J_{k,i}\) be the actual CB37 exterior carrying line. The rational map \(F_i:J_{k,i}[1/\mathbb Z]\to Q,\ e_i\mapsto\bar e_i\) is an isomorphism of rational lines (the notation just indicates rationalization). With the specified finite lattices its two-sided summed positive log norm cost is at most
\[
 2\log D_k+2\log G_*+\log6 .
 \tag{41.2}
\]
Indeed in the \(e_i\)-basis the source exponent differs from \(\mathbf1_{\ell\ \mathrm{active}}-m_{\ell,i}\) by a number in \([-2v_\ell(G_*),2v_\ell(D_k)]\) by CB37. In the \(\bar z\)-basis the target exponent differs from \(\mathbf1_{\ell\ \mathrm{active}}-v_\ell(u_0)\) by a number in \([-v_\ell(G_*),v_\ell(D_k)]\). The map multiplies by \(\pm n_i\). Since \(A_i/n_i\in\{1,2\}\), the sum of absolute differences is bounded by the stated expression. This charges all finite places, not just the active ones.

For the real comparison at \(k=4\), let \(v_B=\|e_a\wedge e_b\|_{\wedge^2 B,\infty}\) be the Gram volume of the two indicated actual exterior vectors, and \(\kappa=b e_a-a e_b\). The Euclidean wedge identity
\[
 v_B=\|\eta\|\|\eta\wedge\xi_a\wedge\xi_b\|
\]
follows by decomposing \(\xi_a,\xi_b\) orthogonally to \(\eta\). By CB40 and CB9,
\(\log v_B=-h_\infty+O(\log(2+h_\infty))\). Also
\(\|\kappa\|\le b\|e_a\|+a\|e_b\|\le a\exp(O(\log(2+h_\infty)))\)
by CB9 and CB36. The elementary quotient norm formula in a Euclidean plane gives
\[
 \|\bar e_a\|=\frac{a v_B}{\|\kappa\|}\le \|e_a\|.
\]
The upper bound on \(\|\kappa\|\), the lower volume estimate and this formula give the matching lower bound for \(\|\bar e_a\|\), and also the matching lower bound for \(\|\kappa\|\) itself. By \(\bar e_i=(f(e_i)/a)\bar e_a\), it follows that
\[
 \log\|\kappa\|=\log a+O(\log(2+h_\infty)),\qquad
 \log\|\bar e_i\|=\log(n_i/c)+O(\log(2+h_\infty)).
 \tag{41.3}
\]
Using CB36/CB9 to compare \(\|e_i\|\), the real comparison cost in both directions is \(O(\log(2+h_\infty))\). In particular (41.2) and (41.3) give a **single nonzero rational quotient comparison at weight four, with two-sided all-place norm error \(O(\log(2+h))\)** for each of the three actual exterior lines. The three maps strictly implement the geometric switches of CB37 on this *quotient*. This does not identify their original full class vectors or all the arithmetic extension objects.

### Actual active-place realization and the marked kernel

For every active Tate prime, the quotient \(M_p\) maps by the same normalized contraction of CB38 to \(pL_p^{\rm quot}\). The map commutes with the maps \(F_i\). Indeed \(W_p\) vanishes on the original class \(\eta\) before passage to \(B\), and kills the prescribed \(K\)-image after taking the local quotient. The local normalized residue coefficients of a standard indexed basis vector are integers; hence \(D_k W_p(\eta\wedge g_i)\in L_p\) for every \(i\). From CB2 it follows that
\[
 D_k G_*\,\bar W_p(M_p)\subset pL_p^{\rm quot}.
\]
The total positive forward error of this map over active places is at most \(\log D_k+\log G_*\). More sharply the direct comparison from the original \(J_{k,i}\) has (38.3). At good normalization odd primes not dividing \(3D_kG_*\), the CB39 joint primitive ranges give a nonzero unit local comparison on the image line, with no inverse loss. At other primes retain CB39's exact kernel and wedge-order formula; there is no assertion of local injectivity or bounded inverse everywhere. At inactive or good places the target is the quotient of the actual global indexed coefficient realization; no additional local Tate comparison is claimed there.

Keep the rational kernel \(K\), its actual finite intersection lattices, and its real metric as part of this diagram. For the unmodified \(B_\ell=\eta\wedge\Lambda_\ell^U\) there is the saturated exact lattice sequence
\[
 0\longrightarrow B_\ell\cap K\longrightarrow B_\ell
           \longrightarrow Q_\ell^0\longrightarrow0 .
\]
At infinity the corresponding exact sequence is metrized by subspace and quotient norms. The determinant/covolume relation is therefore the exact Euclidean/lattice identity, with the explicit extra factor \(R_*\) only when passing from \(Q^0\) to \(M\). The rational generator \(\kappa\) is primitive in the standard span of \(e_a,e_b\), which has index \(3\) in \(\eta\wedge\mathbb Z^3\). (The index follows from the above three coordinates or the relation \(\eta\wedge g_a+\eta\wedge g_b+\eta\wedge g_c=0\).) Thus the kernel lattice has only the CB2 denominator and factor-three errors relative to \(\mathbb Z\kappa\). Its log covolume is \(\log a+O(\log(2+h))\) at weight four, by (41.3). This kernel is *not* an uncharged enlargement or a vanishing determinant. At the local square-contact test its actual image is the primitive residual direction of CB39, and at deeper good-normalization odd primes its saturation order is exactly \(s\) of that theorem. The rank-one quotient alone forgets this direction; the marked diagram does not. No bounded extraction back to the full unscaled ordinary selected class is asserted.

### What the comparison does not prove

The global quotient target has, by its actual real norm \(\|\bar z\|=\|\bar e_a\|/a\) and (41.1),
\[
 \log\operatorname{covol}(M)=\log R_*-h+O(\log(2+h)).
 \tag{41.4}
\]
This is a genuine common arithmetic **indexed quotient** with an actual positive real metric and independently specified original cohomology-image lattices, but it reproduces the same height deficit. Its lower-bound problem is therefore not solved by this comparison or by computing its determinant a second time. In particular it would be circular to assert its quotient positivity from the desired inequality. No independently established nonnegative lower degree is obtained. Nor is the quotient a constructed higher filtered arithmetic target with all its local Tate maps faithful and uniformly invertible. The remaining arithmetic tests include (39.6) at deeper odd contacts and the exact exceptional-prime joint quotient, and the genuine higher filtered original-model comparison and pure Frobenius costs remain open. RAG-P1 requires a new comparison arising essentially from the relative geometry, with an independent lower-bound problem and the actual compatibility and norm hypotheses; the present arithmetic class quotient is not a claim to have passed that criterion. AP4's growing-rank requirement is also not met by this fixed-weight result.

The new positive comparison eliminates the repeated-depth *forward* obstruction by one common marked quotient, rather than by choosing unrelated channel maps at different places. It provides a concrete simultaneous finite-real diagram to test any future independent lower-bound theorem (or genuine RAG descent), including in the large-deficit regime. Further work must obtain a lower bound not read off from (41.4), or another independently controlled target, while retaining the actual marked kernel and the nonselected boundary rows. No final inequality has been attempted.

## Verification scope

Dependencies: AP19/AP20/CB2, AP24/CB9's actual real Hodge formula and fixed nonzero normalizations, CB36–37's three actual exterior lines, CB38–39. The full real-rank proof combines an explicit analytic bound for all \(Y\ge2\) with a reproducible exact certificate on the entire remaining compact interval. It does not evaluate higher p-adic periods or compare original-model log-prismatic coefficient extensions. Independent expert review and kernel verification remain pending.
