# CP397: a same-packet source assembly and its gluing limits

The [dyadic clock][clock] gives correctly priced conditional comparisons. There is now a **single actual two-digit source pairing on that same finite packet**, without fresh independent full copies: swap the inactive digit blocks, use the lower joint residue depth for simultaneous low-window comparison, and anchor the generic Gram at a different prime. It agrees with the original packet pointwise on each **active** input. It is not a label-dependent digit point on the fixed original \(V\) in both slots. Full raw metric gluing still requires between-fibre means, full independent depth-four copies still need new randomness, and literal cone mixtures on one fixed \(V\) still fail the all-probe test.

## 1. Two correlated source variables from one actual specimen

Keep the original \(\Omega\), with its sign-invariant bit \(E\) and its uniform CRT packet \(V=\kappa+ic\bmod p^4\) for \(p=7,11,19,23\). Define two literal specimen permutations \(\tau_j\). On fibre \(E=j\), \(\tau_j\) is the identity. On the other fibre exchange the two depth-two digit blocks in each old residue modulo \(p^4\) at all four odd primes. Use ordinary base-\(p\) digits for \(\kappa\) and balanced digits for \(c\), so exchange commutes with \(c\mapsto-c\). Keep both dyadic residues modulo 4. Use the actual CRT representative for \(\kappa\in[0,M)\); for \(c\) retain the original sign, choosing the unique representative of that sign in the old range. Negation interchanges the two signed representatives and commutes with the odd block operations. These are involutions of \(\Omega\), preserve the actual bit, commute with the physical sign, and leave **all original raw records** unchanged on the active fibre. Off-active the records are reindexed, not identified pointwise with the old ones.

Let \(W_j=V\circ\tau_j\) as actual Gaussian-integer variables. For every indicated odd prime, each \(W_j\) is uniform modulo \(p^4\), even conditional on the old bit; the pair \((W_0,W_1)\) is jointly uniform modulo \(p^2\), conditional or unconditional, because their low depth-two blocks are the two disjoint old blocks. The pair is not jointly uniform modulo \(p^4\). On fibre \(E=j\), \(W_j=V\) as a literal active record. No fresh randomness or extra raw specimen is used.

For each declared cell take its fixed profiles \(a_j\) on \(A_j\subset (20/7,3]\), \(b_j\) on \(B_j=7A_j\subset(20,21]\), as in [the clock test][clock]. Form actual source sums \(A=\zeta(a_0,W_0)\mathbin{\dot+}\zeta(a_1,W_1)\), \(B=\zeta(b_0,W_0)\mathbin{\dot+}\zeta(b_1,W_1)\) via [product splitting homomorphisms][sheets], with the stated sheets on each side.

**Generic reference at 11.** Both the old high and low bands and their held comparison profiles lie in the same \((2,22]\) one-period two-digit window at 11. The product variable is uniform modulo \(11^2\), so the [full norm and product formulas][norm] give the full generic profile Gram of the assembled low/high probes on this union, not only the two diagonal norms. In particular every cross between distinct product slots is zero, including high–low crosses.

**Right transport at 7.** Each \(W_j\) alone is uniform modulo \(7^4\), so [MoveDigits][move] moves its second profile, with the supplied shift and sign, into the low window without changing its right pairing. The high and moved point have equal generic norms, by the reference at 11 and invariance of \(d\mu/\mu\) under the move. Right equivalence plus equal norms gives equal reductions: apply the same pairing to the original point as first argument; reduction preserves norms, so the local sandwich and reduced Cauchy–Schwarz force equality at distance zero. Now apply the [box-representative theorem][box] only to the **landed** profile in the common low window. This step only needs uniformity modulo \(7^2\) and the bounded two-digit stairs. The landed point and its box point have equal norms by the full norm formulas and hence equal reductions by the same argument. The two box points are on the joint-uniform depth-two product, within one low window; the symmetric reduced-inner central decomposition gives zero cross between their disjoint product slots. Thus every relevant high-or-landed off-slot cross is zero after reduction. Together with the exact generic reference at 11 this gives exact off-slot local cross zero, in both orders where needed. The [common-addition theorem][add] now permits the two right moves inside the real source sum, so the original right sum is right-equivalent to the moved right sum for **all** first arguments in that source model.

On the landed side the designated first and second summed points use one common two-digit window at 7 and joint uniformity modulo \(7^2\). The symmetric reduced-inner central peeling calculation in the product carrier gives exactly the sum of the two indicated profile products. Thus the one assembled source pairing reads \(29\ell/32\) or \(27\ell/32\) on the held swap, with zero wrong-sheet test, where \(\ell=\log(21/20)\). This is an ordinary source point and reproduces the designated conditional comparisons. It does not assert an all-probe fibrewise decomposition of arbitrary first inputs.

The actual old clock first probe \(\mathcal I(E)\) has zero generic cross with \(A,B\): both are in the common 11-window, the product residue is uniform given \(E\), the conditional-pairing rule gives local value zero there, and the generic product is nonnegative by the supported-period norm rule. At 7 the same conditional rule on the landed product gives zero against \(A,B^\downarrow\); right equivalence gives zero against \(B\). Thus this specific assembly also checks the clock probe. Conditional data do not force that clock behavior in all possible assemblies, as §2 shows.

A separate overlapping-profile check shows why keeping the product slot matters. Put the **same** unit lower profile \(r\) on both slots and its matched high right profile \(s\) on both slots, with single-slot norm mass \(N\). The branch-indexed first/right \(7\)-adic pairing table is exactly \(\operatorname{diag}(N,N)\) by the same right transport and the off-slot split, and the two generic lower profiles are orthogonal by the 11 reference. If both slots had used the untouched same \(V\), the respective points would coincide and all four local entries would instead be \(N\). Thus the result is not just a rewriting of two disjoint-band integrals.

**Held-out at 23.** The **untransported** narrow low and high bands both lie in the same common \((1,23]\) window on the same pair \(W_0,W_1\) at 23. The two-digit product test at joint \(23^2\) gives the generic profile cross, hence zero for the disjoint low/high bands, for both wrong and correct sheets. This is a separate check, not an extra normalization used to force the 7 result.

There is a concrete distinction from a cross-copy **physical** Gram claim. In the chosen sign-of-\(c\) preserving CRT representatives, \(c_0,c_1\) always have the same actual sign and each has the old signed marginal. Rearrangement gives \(\mathbb E[c_0c_1]=\mathbb E[|c_0||c_1|]\ge (M+1)(M+2)/6\), so their correlation exceeds \(1/2\). The source profile Gram is not the Gram of these unmasked linear physical fields. This estimate is for the chosen representatives, not every possible sign-equivariant reindexing.

The construction therefore escapes the full-independent-copy obstruction below: it uses the full depth only one variable at a time, joint depth two for the product, and another prime for the common generic geometry. It does **not** make a label-dependent profile a permissible argument of the fixed-\(V\) digit-point map, or identify the fresh independent witness of §4 with this correlated same-specimen point.

## 2. The raw metric, the exact pullback and the missing means

Let \(R\) be the semilocal coefficient ring. Split the old finite specimen \(\Omega\) into \(q\) equal fibres \(\Omega_i\) of size \(m\), with the original joint measure. Write \(L=R^\Omega/R\mathbf1\) and \(L_i=R^{\Omega_i}/R\mathbf1\). On linear raw vector fields tensor these coefficients with the **original** physical receiver, using the original inherited quadratic form. Restriction gives the integral exact sequence
\[
 0\longrightarrow R^q/R\mathbf1\longrightarrow L
 \longrightarrow\bigoplus_i L_i\longrightarrow0.
\]
It splits as a module by fixing actual fibre basepoints. This is not an orthogonal integral splitting.

For \(u_i\in L_i\) let \(s_i(u_i)\) be the sum of any integral representative modulo \(mR\). Keep \(\Delta_i=\mathbb E(f\mid i)-\mathbb E(f\mid q)\), \(\Delta_q=0\). The exact lattice of gluing data is the pullback
\[
 \left\{(u,\Delta):\ u_i\in L_i,\quad
      \Delta_i\in m^{-1}R,\quad
      m\Delta_i\equiv s_i(u_i)-s_q(u_q)\pmod{mR}\right\}.
\]
Indeed arbitrary representatives give preliminary mean differences, and the congruence says precisely that integral constants on the individual fibres can adjust them to the desired values. The result is unique up to a single common constant. Thus the original cap maps are recovered by reducing this **coupled lattice**, not by separately reducing fractional means.

The full inherited covariance is the conditional covariance average plus the between-fibre covariance:
\[
 \operatorname{Cov}(f,g)=
 \frac1q\sum_i\operatorname{Cov}_i(u_i,v_i)
 +\frac1q\sum_i\Delta_i(f)\Delta_i(g)
 -\left(\frac1q\sum_i\Delta_i(f)\right)
  \left(\frac1q\sum_i\Delta_i(g)\right).
\]
For raw vector fields use the inherited inner product in the last two terms. In particular restriction with only the conditional covariances is a real metric quotient; the unique isometric right inverse for this quotient sets all the means equal. It is integral exactly when \(s_i\equiv s_q\) for all fibres. The quotient defect is \((R/mR)^{q-1}\), since independent point indicators can realize arbitrary fibre sums. This explains why the fixed linear signed fields with identical conditional means in [the clock proof][clock] pass, without implying a metric lift of the whole module.

For the literal old two-label case let \(e=\mathbf1_{\Lambda=0}\) and \(f=e\,\mathbf1_{(\kappa,c)\equiv(0,0)\bmod7^4}\), sign-stable probes of the old caps. Conditional CRT uniformity gives
\[
 \Delta(f)=7^{-8},\qquad \operatorname{Cov}(f,e)=1/(4\cdot7^8),\qquad
 \operatorname{Var}(\mathbb E[f\mid\Lambda])=1/(4\cdot7^{16}).
\]
Every within-fibre cross with \(e\) is zero. Multiplying both fields by an actual original raw vector multiplies the covariance by its inherited squared norm, giving a concrete physical marked test. Here \(v_7(m)=8\); the pole on the orthogonal integral lift is the exact one measured by the congruence, not an artifact of a choice of basepoint.

There is a separate **source** probe of the same kind. Let \(D=V\bmod7\) and \(E=\Lambda\). They are jointly uniform on this specimen. \(X=\mathcal I(D)\) and \(Y=\mathcal I((E,D))\) have the same fibrewise information data from \(D\) because \(E\) is constant on each fibre. Globally, the [information law][info] gives \(Y=X\mathbin{\dot+}\mathcal I(E)\), with a squared norm gain of \(\log2\). The actual first probe \(\mathcal I(E)\) has generic cross 0 with \(X\) and \(\log2\) with \(Y\), and the [uniform information reduction law][red] and local sandwich give the same local tests in the pinned source model. Thus identical conditional data do not determine an operand for all between-label first probes even in the source language. The covariance formula above is not a classification of the source cone.

## 3. A sharp independent-copy resource bound on the same packet

In the actual packet each fibre has \(m=M^2\) points, \(v_7(m)=8\). A full jointly uniform vector of auxiliary Gaussian residues modulo \(7^{h_j}\) in each label requires \(7^{2\sum_j h_j}\mid m\). Hence \(\sum_j h_j\le4\) for such independent packets on the same raw fibre. Two depth-four copies would require \(7^{16}\mid m\); they cannot come from deterministic changes of the original specimen. The same restriction holds at each of its selected odd primes separately.

The bound is attained as a finite literal residue construction. On a given label place the active copy on the lowest \(h_j\) digits of the original \(\kappa,c\), and distribute the remaining requested blocks disjointly in the higher digits. The active old low cap is retained, and conditional joint uniformity follows from uniformity of the original residue. Use ordinary digits for \(\kappa\), balanced digits \(-3,\ldots,3\) for \(c\); negation acts digitwise on the latter modulo \(7^4\), so the construction commutes with the actual sign. For two labels depth two per copy is possible and sharp, enough for the **one-digit** period theorem whose uniformity exponent is two. It retains neither two independent depth-four readings nor the full old receiver on each copy. In the continued source class of genuinely independent variables, the [product digit point][sheets] and [full norm rules][norm] give a centered product construction for these one-digit fixed profiles, with the matched equal-weight comparisons after the right transport. This does not make the original two-digit random-profile construction a well-typed digit point.

## 4. One actual two-digit source assembly with fresh randomness

On the exact original finite specimen let \(O=(E,U_0)\), with the old sign-stable label \(E\) and \(U_0\) a uniform index of its equally sized fibres. This is merely a recoding of the original sample, with each conditional residue variable unchanged. Adjoin a fresh independent uniform index \(W\) of the same size as a fibre. If \(E=0\), set \(E_0=U_0,E_1=W\); if \(E=1\), set \(E_0=W,E_1=U_0\). Then \(E,E_0,E_1\) are jointly independent uniforms and the actual original input on the active fibre is still its literal \(U_0=E_E\). Each \(V_i\) is the original conditional value map evaluated at the independent index \(E_i\); the fibrewise sign can be extended to its own index, preserving the old sign on the active fibre. If instead demanding two independent **full fibre indices** with \(E_E=U_0\), a fresh equal-probability packet on each old state needs a size divisible by the fibre size \(m\), from \(m^2\mid m\cdot\text{size}\). The explicit swap attains it. This is a separate statement from the odd-residue-only bound above.

Use the actual centered [digit points][basic]
\[
  A=\zeta(a_0,V_0)\mathbin{\dot+}\zeta(a_1,V_1),\qquad
  B=\zeta(b_0,V_0)\mathbin{\dot+}\zeta(b_1,V_1)
\]
with the fixed deterministic profiles of the [two-cell test][clock]. Their already prescribed bands have half-log-width; no second probability factor is applied. These are well-typed source points, unlike a bare expression with a random profile parameter. Their generic Gram adds exactly by [independent addition][entropy] and the full norm formulas.

For the right transport, \(\zeta(b_i,V_i)\) is right-equivalent to its moved profile by [MoveDigits][move]. The [common-addition theorem][add] applies when adding the other right component: taken as the **first** probe, that component has \(\beta=0\), its exact generic cross, for each of the moved and unmoved inputs by the [independent variable cancellation theorem][period]. Thus the whole copied right sum may be moved in both slots for its local comparison. At the landed windows, apply [centrality][central] to \(W=V_i\) over \(Z=V_{1-i}\) in the *symmetric reduced-inner* local pairing. Peel the flat two-digit layers on the right, and then the left flat layers and the remaining one-digit terms, counting the exact \(\operatorname{profileInner}\) increments in the same variable. The other summand is centered and depends on \(Z\), so it is unaffected. The reduced total equals the generic total; the local sandwich proves the same copied values \(29\ell/32\) or \(27\ell/32\) for the held swap, with zero wrong-sheet test. A fresh independent first information probe also pairs to zero by [the same cancellation theorem][period]. These statements about assembled points do not assert that every first source point decomposes as a labelled sum.

The copied right point \(B\) does **not** descend to the original packet with its full generic Gram. Indeed it is centered and depends only on \((E_0,E_1)\). Common dependence on \(O=(E,E_E)\) and on \((E_0,E_1)\) would force a finite point here to be constant: the two classes of permutations fixing one variable join the two partitions. The incidence graph has the \((i,j)\) vertex of the independent pair joined to \((0,i)\) and \((1,j)\) of the old packet, a connected subdivided complete bipartite graph. Transpositions inside its fibres generate all permutations of the common finite factor. Dependence on both variables implies invariance under those transpositions, so the common centered point is zero. But \(B\ne0\) by its generic norm. In particular an original-packet point with the same norm and the same full generic pairing including the copied \(B\) as first probe would have zero distance from \(B\), which is impossible. This does **not** exclude a different original source point reproducing a smaller specified set of comparisons.

## 5. A literal two-ray same-source mixture also fails

Let \(r,s\) be the [central-stack example][stack] on the original uniform \(V\): \(r\) on the base identity band \(I=(20/7,3]\), \(s\) on its next conjugate band, each with weights \(x/2\) on both digits. They are right-equivalent, generically orthogonal, of squared norm \(N=41/196\); \(r\mathbin{\dot+}s\) is central in the joint four-digit stack. For \(\alpha,\gamma\ge0\), peel \(\min(\alpha,\gamma)(r\mathbin{\dot+}s)\) by [the central pairing identity][central], then apply the single-window move to the remaining ray. This gives
\[
 \beta(r,\alpha r\mathbin{\dot+}\gamma s)
 =\beta(s,\alpha r\mathbin{\dot+}\gamma s)
 =N\max(\alpha,\gamma).
\]
The two generic crosses are \(\alpha N,\gamma N\) and the squared norm is \((\alpha^2+\gamma^2)N\). The external two-fibre target \((r,s)\), tested against the homogeneous probes \((r,r),(s,s)\), instead has generic crosses \(N/2,N/2\), squared norm \(N\) and local pairs \(N,N\). In the literal two-ray cone, the generic crosses force \(\alpha=\gamma=1/2\), with both squared norm and local values only \(N/2\). Rescaling to repair the norm does not repair the probe pairings. Thus simply choosing a folded fixed-profile cone sum cannot be the original glue, even with band assignments supplied. This is not a classification of possible original points with other support.

**Provenance.** The exchange worker found the correlated same-packet source assembly, raw pullback, exact clock probes and depth budget. The native-bridge worker constructed the controlled independent source stack and verified the source-centering and dependence distinctions; both checked the hypotheses for the correlated test. The [exact replay][replay] checks the raw denominators, the finite balanced digit packing and the rational assembly values. No Lean compilation or universal nonlinear gluing claim is made.

[clock]: cp397-dyadic-clock-capacity.md
[stack]: cp397-period-transport-data-and-degree-obstruction.md#4-a-central-two-window-stack-is-not-classified-by-its-folded-single-period-probes
[info]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/Info.lean#L113-L129
[red]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L94-L106
[sheets]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Sheets.lean#L89-L107
[norm]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L394-L469
[basic]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L75-L110
[entropy]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/EntropyCone.lean#L263-L269
[box]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L222-L228
[move]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/MoveDigits.lean#L209-L227
[add]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L263-L269
[period]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L72-L91
[central]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Central.lean#L273-L291
[replay]: ../../computations/support/cp397-fibre-gluing-means-and-source-copies.js
