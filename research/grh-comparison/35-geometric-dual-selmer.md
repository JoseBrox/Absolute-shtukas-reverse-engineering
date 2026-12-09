# CP-058 / CB60 — The geometric dual obstruction and the remaining finite-Selmer image

**Scope:** D/main, F0.5c. Keep the actual coefficients, the AP70 distinguished marked plane, and the CB51–52/CB57 global and local reciprocity tests. This is a rational local duality theorem and a refinement of the precise global relaxed detector criterion. It is not a construction of a global detector, an integral lifting bound, or an independent degree lower bound.

## CB60a. Every ordinary de Rham dual extension fails the marked detecting test

Fix a coefficient prime \(\ell\), even \(k\ge4\), and the actual representation
\[
 V=\operatorname{Sym}^k H_\ell(1),\qquad V^D=V^*(1).
\]
Here \(H_\ell\) is the covariant Tate module. The ordinary de Rham filtration on \(V\) has \(\operatorname{Fil}^0=0\), and that on \(V^D\) has \(\operatorname{Fil}^0=D_{\rm dR}(V^D)\). We use the Bloch–Kato subgroups \(H^1_e,H^1_f,H^1_g\) of actual local rational representation cohomology, with the usual definitions by the fundamental period-ring sequences. In particular \(H^1_g\) classifies extensions which are de Rham. The ordinary Tate-twist convention is the same as AP19 and AP38. Do not confuse these subgroups with the whole integral-image mixed quotient or with an assigned period-coordinate cube.

At an active prime \(\ell\), the actual even symmetric-power representation has the Tate description of GT7; a possible quadratic twist cancels. Its semistable module has Frobenius slopes \(-j-1\), \(0\le j\le k\), so \(D_{\rm cris}(V)^{\varphi=1}=0\). Its invariant dimension is zero, whereas \(V^D\) has the one-dimensional invariant line dual to the top Tate quotient of \(V\). For the latter assertion use the nonzero unipotent shear of the Kummer representation: the coinvariant space of the symmetric power is its top. The shear is nonzero on the cyclotomic kernel since the parameter has positive valuation. Local Tate duality and the Euler characteristic give \(\dim H^1(\mathbb Q_\ell,V)=k+2\).

The exponential exact sequence and the description of \(H^1_f/H^1_e\) now give
\[
 \exp_V:D_{\rm dR}(V)\xrightarrow{\sim}H^1_e(\mathbb Q_\ell,V)
                         =H^1_f(\mathbb Q_\ell,V).
\]
The top Kummer projection to \(\mathbb Q_\ell(1)\) takes this exponential to the ordinary unit exponential (naturality of the exact sequence), hence to zero valuation. The actual unnormalized valuation \(v\) is surjective rationally because \(v(\eta)=d'_\ell\ne0\) by AP19. Comparing dimensions gives the precise identification
\[
 H^1_e(V)=H^1_f(V)=\ker v.                                  \tag{60.1}
\]
Here and below local cohomology without a field subscript is over \(\mathbb Q_\ell\). By Bloch–Kato local duality,
\[
 H^1_g(V^D)=H^1_e(V)^\perp,\qquad
 H^1_e(V^D)=0 .
\]
Thus \(H^1_g(V)=H^1(V)\), while \(H^1_g(V^D)\) is exactly the one-dimensional line of scalar valuation functionals under the perfect local cup pairing. This line is also obtained from the unramified character of the invariant \(\mathbb Q_\ell\) subrepresentation of \(V^D\).

At an inactive, potentially good coefficient prime, pass to a finite good-reduction field. The pure crystalline eigenvalues there have the nonzero Weil weights, so neither \(V\) nor \(V^D\) has invariant vectors, and \(D_{\rm cris}(V)^{\varphi=1}=0\) over the original field as well. This follows by restriction/base change (and the eigenvalue weights after taking the residue-degree power); it does not assert original-base crystallinity. Both \(H^1(V)\) and \(D_{\rm dR}(V)\) have dimension \(k+1\), so \(H^1_e(V)=H^1_f(V)=H^1(V)\). Consequently \(H^1_g(V^D)=0\) there.

**Obstruction.** At every active coefficient prime, a local de Rham class of \(V^D\) annihilating the actual \(\eta\) is zero in rational cohomology. In particular a nonzero relaxed global dual detector in CB52 must have a non-de-Rham localization at its coefficient prime. This holds before imposing global Selmer liftability, integral compensation, or the real norm. Passing to a finite splitting field does not avoid it: being de Rham descends under finite field extensions and the local pairings scale by the extension degree under restriction. Alternatively one can apply (60.1) over that extension, with its normalized valuation, and use rational restriction injectivity. This complements rather than repeats CB51: CB51 excludes even non-de-Rham global lifts through the fully marked AP83 dual, whereas the present test excludes ordinary de Rham dual detectors even if the global marked cup defects are allowed.

There is also a stronger restriction on a top-only construction. A class obtained from \(H^1(\mathbb Q_\ell,\mathbb Q_\ell)\) through the invariant top-dual line pairs only with the actual top Kummer quotient. At an active prime the two classes \(\eta,H\) have independent top Kummer projections: the former has nonzero valuation, the latter zero valuation and nonzero unit logarithm, exactly the \(v_\ell(H_0)=d+v_\ell(u)\) assertion of AP69a for the actual marked zero-valuation relation \(H=X-r_\ell Z\). They span the two-dimensional \(H^1(\mathbb Q_\ell,\mathbb Q_\ell(1))\). Hence such a top-only class annihilating both has zero detecting pairing. The assertion is independent of the normalization of a logarithm character. In fact the map from the top-dual \(H^1\) is injective here: the remaining grades of the dual are strictly negative Tate twists and have no invariants.

At the real place the ordinary real mixed Hodge structure of the primal coefficient is pure of weight \(-k-2\). Its Tate dual is pure of weight \(k>0\). Every extension of the weight-zero trivial Hodge structure by this positive-weight pure object splits: the weight-zero filtration term maps isomorphically to the quotient by strictness and supplies the splitting. Thus an ordinary real dual extension of that type does not itself provide the missing real regulator. This observation is not a claim that the dual Hilbert quotient metric already defined in CB41/AP78 is zero, or that all derived relative realizations are impossible.

## CB60b. The precise surviving non-de-Rham local detector

Assume \(\ell\) active, and use AP65's actual local rank and AP70's distinguished plane \(P_\ell=\operatorname{span}(\eta,H)\) with the actual normalization. The local exponential and the perfect pairing identify
\[
 H^1(V^D)/H^1_g(V^D)\ \simeq\ D_{\rm dR}(V)^*
\]
by pairing with \(\exp_V\). This is a description of the rational functional space (equivalently the dual exponential), not a lattice comparison. In this quotient the image of the marked annihilator is exactly
\[
 \{\,\lambda\in D_{\rm dR}(V)^*:\lambda(\exp_V^{-1}H)=0\,\}. \tag{60.2}
\]
Indeed each such covector has a lift to \(H^1(V^D)\) annihilating \(H\); changing the lift by the valuation functional changes its pairing with \(\eta\) arbitrarily because \(v(\eta)\ne0\), without changing the pairing with \(H\). There is therefore a unique lift annihilating both. Nonzero detecting pairing further requires nonzero evaluation on \(\exp_V^{-1}Z\), where \(Z\) is the actual complementary class of CB39/AP69. The nonbottom and cyclotomic bottom components of that vector are not independent free choices. AP83/CB49 identify the actual integral dual lattice, but (60.2) supplies no assertion that a covector of a prescribed coordinate size belongs to it. CB61 below tests the cost of erasing the bottom in such a functional.

This is an exact missing realization for a dual approach: it must see the non-de-Rham extension defect, with both marked constraints and other-place pairings retained. It is not supplied by an ordinary higher filtered Poincare comparison or by choosing a real metric on that defect.

## CB60c. Reduce the relaxed global Selmer obstruction to the finite Selmer image plus at most one direction

Keep the full primal global group \(G=H^1(G_{\mathbb Q,S},V)\) and \(S_\ell^{\rm rel}=\ker R_{\rm off}\) from CB52, where the finite ramification set \(S\) contains \(\ell\), infinity and all bad primes. At any finite place different from \(\ell\), the ordinary Bloch–Kato finite subgroup is the unramified subgroup. It is zero rationally here: at potentially good places all \(H^1(V)\) vanishes by CB51, and at active Tate places the inertia invariants of \(V\) are the bottom positive Tate twist, with no Frobenius eigenvalue one. Together with (60.1) this proves the following exact description of the *ordinary* finite Selmer group:
\[
 S_f:=H^1_f(\mathbb Q,V)
    =\{x\in S_\ell^{\rm rel}:v(\operatorname{res}_\ell x)=0\}.
\]
The notation uses the usual local finite conditions at every place; all classes in question are unramified outside \(S\). In particular \(\dim(S_\ell^{\rm rel}/S_f)\le1\), irrespective of the size of the full ambient global cohomology.

Write
\[
 \pi_\eta(z)=z-\frac{v(z)}{v(\eta)}\eta
\]
on the local group. This projects along the actual \(\eta\) onto \(H^1_e(V)\). CB52.3 is now equivalent to
\[
 Z\notin \mathbb Q_\ell H+
             \pi_\eta\operatorname{res}_\ell S_\ell^{\rm rel}.       \tag{60.3}
\]
Indeed quotient by \(\eta\), then by the marked zero-valuation line; the localized indexed quotient is generated by the indicated \(Z\) up to a nonzero scalar. The second space on the right is the localized finite Selmer image plus at most one further vector: if the valuation map on \(S_\ell^{\rm rel}\) is nonzero, take any class mapping to a nonzero valuation and subtract a multiple of it from each class to enter \(S_f\). If the map is zero there is no further vector. Formula (60.3), or its image under the inverse exponential, is an exact reduction of the *full* obstruction, not replacement by the three-dimensional indexed subspace. For example even if the ordinary finite Selmer group vanished, the remaining possible valuation-supported direction would still need to be tested. No vanishing theorem for this Selmer group, quantitative localization estimate, or uniform global integral lifting bound is assumed or proved.

C21/AP92 independently strengthens the global relaxed obstruction: for any such nonzero relaxed detector, the two global cup rows on the marked plane are linearly independent. This follows because every channel requires nonzero off-coefficient compensation, and their local obstruction columns are proportional to \((1,m_i)\), with \(m_i=a,b,-c\) distinct. Hence a successful non-de-Rham approach must also retain these two independent cup defects and CB57's reduced-dual conductor costs. These necessary conditions do not themselves give an independent finite-real norm theorem.

## Sources and proof status

Bloch and Kato, *L-functions and Tamagawa numbers of motives*, original text https://virtualmath1.stanford.edu/~conrad/BSDseminar/refs/BKTamagawa.pdf, Proposition 3.8, Corollary 3.8.4 (printed pp.354–355), the examples and global local-condition convention in §3 (including p.359). These passages were inspected from the original page images: the annihilator relations pair \(e\) with \(g\) and \(f\) with \(f\), and the exponential uses the actual fundamental period-ring sequence. The crystalline comparison and Hodge weights of the actual elliptic coefficient, GT7/AP19/AP38, and the Tate/local-global cohomology inputs of CB51–52 are retained. The nonzero top logarithm is AP69a. No use of a conjectural Bloch–Kato Selmer vanishing, an equality of de Rham dual periods with a global real metric, or a full integral supported log trace. The argument is rational local duality and elementary exact sequences, not numerical computation; independent expert and kernel review remain pending. No independent marked lower bound, AP4 or RAG-P1.

## CP-059 correction to the illustrative finite-Selmer hypothetical

[CB63–64](38-selmer-ranks-integral-defect.md) prove, with the actual local groups used here, that the ordinary primal finite Selmer dimension exceeds the dual finite Selmer dimension by k/2+1. Thus the hypothetical vanishing of the ordinary primal finite Selmer group in CB60c is not possible for these retained weights. Its localized image is a different matter. CB60's local dual obstruction, actual relaxed criterion and at-most-one-extra-direction statement are unchanged; CB63.6 gives the exact marked transversality test and CB64.4 the finite integral-image lifting defect. No vanishing of the dual group or actual existence of a relaxed detector is inferred.
