# CP-059 / GT29 — Exact prescribed-logification defect and improved thick-support ambiguity

**Scope:** C/D/A interface, F0.5c. A deduction on the actual original good-field Cartier chart of AP74/AP88, and A29/A149's thin/thick deformation comparison. This distinguishes the choice of cofiber homotopy from the prescribed logarithmic norm on a class already in the ordinary logification image. All formal supported trace/generic compatibility and ordinary composition hypotheses are explicitly retained. No full higher filtered pushforward or pre-good-field comparison is asserted.

## 1. Exact relation between the two ordinary lift ambiguity subgroups

Use the good-field complete DVR B, marked smooth elliptic E, nonzero order-two section P, division level h_lev, M=2^h_lev, and actual product Y_h of AP74/88. The nonunit theta equation is \(\theta_h=U_h z_h^{24}\) with U_h a unit and z_h a regular principal equation. For levels h>=5, AP88 proves that the thick support D_h and thin support T_h on the nonunit component are the corresponding abelian products over
\[
 R_0[Z]/(Z^{24})\quad\text{and}\quad R_0=B/(z_P),
\]
with actual split section \(i_h:T_h\to D_h\) and projection \(r_h:D_h\to T_h\), \(r_h i_h=\mathrm{id}\). Their other components have empty theta support. Retain the actual log charts; the two logifications are not identified with each other.

Write \(C(X,w)\) for formal ordinary p-completed syntomic cochains in the conventions of AP88/A149, and reduce coefficients by the derived tensor with Z/M. At weight w=k+1, the Park Gysin triangles have the ordinary-to-logification maps with sources of the form
\[
 C(D_h,k)[-2]\xrightarrow{g_{\theta,h}} C(Y_h,k+1),
 \qquad
 C(T_h,k)[-2]\xrightarrow{g_{z,h}} C(Y_h,k+1).
\]
Use A149's actual oriented comparison of the forget-support Gysin maps
\[
                 g_{\theta,h}=24\,g_{z,h}i_h^* .              \tag{29.1}
\]
The source interface was checked in Park, *Logarithmic Gysin sequences for regular immersions*, arXiv:2404.04082v2, Definition 1.1 and diagram (1.1) (p.2), Corollary 5.6 (p.15), and Bhatt–Lurie, *Absolute Prismatic Cohomology*, arXiv:2201.06120v1, Lemma 9.4.6 (p.222). The statements and source images support the regular-immersion log Gysin fiber and the filtered regular-blowup comparison at their stated scopes. A149's comparison uses the explicit deformation map \(t=s^{24}, y=U_h x^{24}\) and the projective normal-line degree. It is not a Tor-independent base change of the thick center; the actual adjacent thick support is not finite-perfect (AP88b). Do not use the algebraic syntomic cochain sequence, with its extra generic term, as an unverified equivalence to the formal supported arrow. We use (29.1) on its stated A149 formal input, not a new verification of all oriented homotopy/arrow comparisons or of its complete source chain.

Let \(B_h^w=H^w(C(Y_h,w)/M)\), and let \(K^\theta_h,K^z_h\) be the kernels of logification in this ordinary group for the two charts, respectively. On the unit components both are zero. From the actual triangles,
\[
 K^\theta_h=\operatorname{im}H^{k-1}(g_{\theta,h}/M),\qquad
 K^z_h=\operatorname{im}H^{k-1}(g_{z,h}/M),
\]
where the notation means the induced maps into degree w after the [-2] shift. Since \(i_h^*\) has the actual section \(r_h^*\), it is surjective also on cohomology after any derived coefficient reduction. Equation (29.1) therefore proves the exact subgroup equality
\[
                  \boxed{K^\theta_h=24K^z_h=8K^z_h.}         \tag{29.2}
\]
The last equality uses the invertibility of 3 modulo the dyadic coefficient. This assertion is about images in the *same* ordinary stable-degree group, not a division of a residue by 24 or a claim that the full thick-to-thin complex has cone killed by 8. The comparison of full complexes in A149 has its own additional nilpotent-support term.

There is also a smaller explicit annihilator than AP88's thick nilpotence bound. Put \(e_P=v_\pi(z_P)\), with \(v_\pi(\pi)=1\) on B. The ring R_0 has characteristic two and nilradical killed by its e_P-th power; the same nilpotence bound applies to the smooth abelian product T_h. Its reduced scheme is smooth over the perfect residue field. Write \(r_T=\lceil\log_2 e_P\rceil\), zero if e_P=1. The r_T-fold Frobenius of T_h factors through that reduced scheme. Use AP88d's characteristic-two scalar Frobenius on ordinary weight k syntomic cohomology (multiplication by \(2^k\)), with its stated source and derived-coefficient hypotheses. The reduced scheme's degree k-1 weight-k syntomic group vanishes by the actual logarithmic de Rham–Witt stable-degree identification in AP88. Hence
\[
 2^{k r_T} K^z_h=0,\qquad
 2^{\max(0,k r_T-3)}K^\theta_h=0.                            \tag{29.3}
\]
For e_P=1, both subgroups are actually zero. For h<=4 the coefficient exponent gives the trivial uniform bound as in AP88. Thus the original thick ordinary-lift ambiguity on all levels is killed by \(2^{\max(4,k r_T-3)}\) on these inputs (replace e_P by the available good-field ramification bound if desired). This is sharper than estimating the nilpotent variable of degree 24 on the whole thick-support cohomology. It does not imply ordinary generic restriction is injective on the nonnormal scheme. The full augmentation-one class still need not belong to the ordinary logification image.

## 2. A homotopy-independent obstruction on prescribed projected classes

Restrict to the retained k>=4. By AP74 the actual projected theta class \(\gamma_h\) belongs to the image of the ordinary scalar logification on the theta chart. This uses precisely the coefficient [4]Q and its integral rigidification, not the full (1,Q) coefficient. Denote the actual generic-zero ordinary subgroup by
\[
 G_h=\ker(B_h^w\longrightarrow H^w(Y_{h,\eta},\mathbb Z/M(w))).
\]
Keep the actual supported generic comparison of AP75; since the two divisors are vertical, the Gysin ambiguity subgroups \(K^\theta_h,K^z_h\) lie in G_h. The generic restriction of logification is the given generic map on this ordinary image. These are subgroup statements, not an identification with the whole generic-zero homotopy fiber.

For h>=5 use A149's ordinary trace and its commuting endpoint square with the support cochain map \(r_h^* i_{h+1}^*\), after the actual coefficient reduction from level h+1 to level h. This square uses the stated formal ordinary composition identity of AP89, and (29.1). On thin supports the map is the identity. It implies that the ordinary trace sends the ambiguity subgroup into the target ambiguity subgroup. Consequently its induced map on the ordinary logification **image** is uniquely specified by
\[
             \lambda_{\theta,h+1}(b)
                    \longmapsto\lambda_{\theta,h}(\operatorname{tr} b).
                                                               \tag{29.4}
\]
Here lambda is the ordinary logification map and tr includes coefficient reduction. This assertion does not depend on choosing a particular homotopy filling the support square. Indeed any map of cofibers with the stated ordinary endpoint map acts in exactly this way on elements already in the ordinary image. The same holds on the thin chart. Thus even though A149's full cofiber map is not canonical, varying the cofiber homotopy cannot correct a wrong value on the prescribed projected theta class.

Choose any ordinary lift \(b_h\) of each prescribed \(\gamma_h\). Their generic restrictions are the prescribed generic moments by AP74/75. Using the genuine generic norm compatibility of A116/AP75, the difference \(\operatorname{tr}(b_{h+1})-b_h\) belongs to G_h. The exact obstruction to the prescribed logarithmic norm on the image (29.4) is the class
\[
 \Delta_h^\theta=[\operatorname{tr}(b_{h+1})-b_h]
                         \in G_h/K^\theta_h .                \tag{29.5}
\]
This is independent of every choice of ordinary lift, by the just proved descent of the ambiguity subgroups. It is independent of all choices of cofiber homotopy extending the same ordinary endpoint trace. Its vanishing is equivalent to the prescribed logification identity on this projected class. Changing the ordinary trace itself may change the obstruction; equality of generic ordinary traces alone does not force its vanishing.

The corresponding thin obstruction \(\Delta_h^z\) is the image in \(G_h/K^z_h\), since the comparison of the charts is the identity on the ordinary endpoint and the ordinary trace is the same. Equation (29.2) gives the exact sequence
\[
 0\longrightarrow K^z_h/8K^z_h
    \longrightarrow G_h/K^\theta_h
    \longrightarrow G_h/K^z_h\longrightarrow0.               \tag{29.6}
\]
In particular a proof of the prescribed norm on the actual thin **ordinary logification image** implies
\[
                   8\Delta_h^\theta=0.                      \tag{29.7}
\]
The constant is 8, not exponential in k or division level. This does not claim that the thin norm has been proved; it specifies a sufficient missing theorem of substantially smaller scope than full thick cochain compatibility. If K^z_h=0 (for example e_P=1 on the inputs of (29.3)), the two obstructions in (29.6) are identical, and the same thin norm theorem would give the unscaled thick identity. No vanishing of the generic-zero group G_h is inferred.

## 3. Compatible lifts after one bounded multiplier, conditional on the thin norm

Assume the thin prescribed norm identity just described for every adjacent level h>=5. Use AP84's actual finiteness of the ordinary proper stages on its named comparison hypotheses. The sets of ordinary lifts of \(8\gamma_h\) on the theta chart are finite and nonempty. By (29.4)–(29.7) their actual ordinary trace transitions (with coefficient reductions) map those sets into each other. Indeed every such lift differs from \(8b_h\) by an ambiguity class; the trace sends that subgroup into the target one. The finite-set compactness argument of AP84 now gives an inverse-limit system of ordinary lifts of \(8\gamma_h\) on the **cofinal levels h>=5**. No surjectivity of individual trace transitions is needed. The single multiplier 8 is not repeated at each division level; if K^z_h vanishes throughout the cofinal tower it can be omitted. This is a conditional existence of compatible classes, not a canonical lift or a higher coherent cochain trace. It does not assert compatibility with the prescribed logarithmic class at the omitted low stages without a separate check, nor with the full augmentation-one coefficient.

The exact next constructive problem is therefore to prove the thin norm on the prescribed projected class in \(G_h/K^z_h\) and, for the unscaled thick theorem, to compute its remaining bounded obstruction in (29.6). Merely choosing a different homotopy in A149 will not solve (29.5). The ordinary–extraordinary orientation/counit and generic-supported-arrow comparison must still be normalized, as in A144/A149, and the geometric filtered middle pushforward must be compared to A150's specified multiplication-torsor transgression on both unshifted and Frobenius-pullback realizations. Keep AP85's actual isogeny multipliers, the marked support/augmentation and pure Frobenius ideal. No full trace or independent lower bound follows from this exact image calculation.

## Verification and limitations

The exact finite arithmetic companion checks (29.2)/(29.6) in cyclic-group models. It is not a numerical syntomic computation. The new results are elementary subgroup and exact-sequence deductions on AP74, AP75, AP84, AP88, AP89 and A149's stated actual chart and oriented comparison inputs. The Park and Bhatt–Lurie source statements noted above were checked from their page images, but no full independent verification of A149's formal supported composition/arrow comparison or actual norm is claimed. The result is deliberately on the ordinary logification image of the projected class. The pre-good-field filtered comparison, full augmentation, independent lower bound, AP4 and RAG-P1 remain open.
