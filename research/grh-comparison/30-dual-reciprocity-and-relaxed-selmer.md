# CP-056 / CB51--52 — Global mixed-dual obstruction and the relaxed Selmer detector

**Scope:** D/main, F0.5c. Keep the actual homogeneous relation of CB38, the integral mixed coefficient AP70 and actual local dual AP78/AP83. Assume a primitive positive triple a+b=c>32 with all three channels active, even k>=4. No independent degree lower bound or AP4. The following obstruction does not rely on positivity of an unmarked coefficient or on a numerical period approximation.

## CB51. Every global dual lift through the marked mixed extension has zero detecting pairing

Fix the coefficient prime ell. Write V=Sym^k H_ell(1), T its actual integral lattice, V^D=Hom(V,Q_ell(1)), and U for the indexed actual classes g_a,g_b,g_c of AP19. Write eta=g_a+g_b+g_c, x_K=b xi_a-a xi_b=a g_a+b g_b-c g_c, P=span_Q(eta,x_K). This is CB38's actual marked plane. AP70's two-top mixed extension has pure subobject V and connecting classes proportional to eta and x_K. Its dual fits in
\[
 0\longrightarrow Q_\ell(1)^2\longrightarrow M^D
   \longrightarrow V^D\longrightarrow0.
\]
At every place p different from ell, we first determine the local rational cohomology exactly.

* At a potentially good finite place, pass to a finite good-reduction extension. Arithmetic Frobenius eigenvalues on the covariant Tate module have complex absolute value sqrt(q_res). Thus on V they have absolute value q_res^(k/2+1), and on V^D absolute value q_res^(-k/2). Neither representation has invariants. The local Euler characteristic for p!=ell and local Tate duality imply that both H^1 spaces vanish. Restriction to a finite extension is injective rationally by corestriction, so the assertion holds over the original local field, including potentially good 2.
* At an active Tate place p!=ell, the pure rank-two Tate representation has nonzero inertia translation (the Tate parameter has nonzero valuation), with top Q_ell and bottom Q_ell(1). Even weight removes the possible quadratic splitting twist. The inertia invariants of V are the bottom line Q_ell(k+1), which has no Frobenius invariants. The inertia invariants of V^D are the dual of the top of V, twisted by 1, so are the trivial line. Consequently H^0(V)=0, dim H^0(V^D)=1, and both rational H^1 spaces have dimension one. The actual unnormalized AP19 Kummer valuation v_{p,ell} on H^1(V) is nonzero, because v_{p,ell}(eta)=d'_p>0, and hence is an isomorphism to Q_ell. This also applies at active 2 for ell!=2. No crystalline comparison at a different residue characteristic is needed.
* At the real place positive-degree rational cohomology vanishes because the Galois group is finite.

The dimension statements use the usual local Euler characteristic and Tate duality, not a dimension assertion about the actual real Hodge regulator. In particular at every finite nonell place the higher indexed image is either zero or is spanned by the restriction of eta.

Let y be the image in H^1(Q,V^D) of a global class in H^1(Q,M^D). By the connecting morphism of the dual extension, its global cup products with eta and x_K vanish. This holds already rationally, whether or not an integral lift exists. At p!=ell active, local perfect duality and the spanning property of eta force y_p=0. At all other places except ell we have proved the same vanishing. Hence for **every** global x in H^1(Q,V), global reciprocity at the fixed coefficient prime ell gives
\[
 \langle x_\ell,y_\ell\rangle_\ell
 =-\sum_{p\ne\ell}\langle x_p,y_p\rangle_p=0.
\]
This proves more than an obstruction to arbitrarily imposing other-place zero pairings: these pairings vanish automatically for a global lift through this dual mixed extension. Already a global lift through the dual of the one-top extension defined by eta has this obstruction. At an active ell the local marked quotient is nonzero by AP65 on the audited rational period inputs. Its local dual is genuinely nonzero by AP83; **the image of global lifted dual classes nevertheless restricts to the zero functional on that indexed quotient**. In fact it pairs trivially with the whole localized primal global H^1.

For precision about reciprocity, all rational global classes here descend to G_{Q,S} for a finite set S containing ell, infinity, and the bad places. Away from S the coefficient is unramified and its local rational H^1 vanishes by the good-reduction calculation; a cocycle restricts to zero on inertia, on which the representation acts trivially. After scaling, a cocycle on the compact Galois group has values in its integral lattice. Finite-coefficient reciprocity, followed by reduction at every ell-power precision, yields the stated rational sum. The real contribution (including possible 2-torsion integrally) is zero rationally. The pairing is at one coefficient prime throughout; it is not a product formula comparing different ell.

This is an exact obstruction to the specified **global lifted-dual** strategy for the distinguished relation. It does not say that the local annihilator is zero, nor forbid a genuinely different comparison using global pure dual classes with compensating pairings. It is not a proof or disproof of the desired degree inequality.

## CB52. The relaxed global pure-dual problem and its exact obstruction

Keep ell active and use AP65 for the rank-three indexed local image at ell (eta has nonzero valuation and its two zero-valuation alternating directions are independent). Permit a global pure dual class y in H^1(Q,V^D) which annihilates P only at ell, without requiring a global lift through M^D.

Write f_i=f(eta wedge g_i), using CB38's normalization f(e_a)=a, f(e_b)=b, f(e_c)=-c. Explicitly
\[
 (f_a,f_b,f_c)=\tfrac13(-a-2b,\ 2a+b,\ b-a).
\]
These values annihilate eta and x_K, have differences including a,b, and are all nonzero: a=b would force a=b=1 for a primitive triple, excluded by c>32. A local y_ell annihilating the marked plane has pairings with the indexed classes equal to lambda f_i for some scalar lambda. At each p!=ell active use the exact one-dimensional description of CB51, writing the pairing with y_p as lambda_p v_{p,ell}. If S_i is the active prime set of channel i, reciprocity now gives the three actual constraints
\[
 \lambda f_i+\sum_{p\in S_i\setminus\{\ell\}}d'_p\lambda_p=0 .
 \tag{52.1}
\]
Thus a nonzero detector requires at least one active prime other than ell in **each** channel. In particular a channel with only the coefficient prime as its active place rules out this relaxed detector too. This occurs on the balanced square-numerator-type families of CB30/CB37; no assertion that these families satisfy a large-deficit hypothesis is made. The failure is a necessary-condition obstruction, not a lower bound.

There is an exact local integral compensation test. Denote by I_p=v_{p,ell}(image H^1(Q_p,T)) the rank-one valuation lattice, and by Lambda^D_p the actual integral-image dual lattice. Local integral Tate duality identifies Lambda^D_p with I_p^{-1} in the pairing coordinates lambda_p. For every p!=ell active, the even-weight Tate lattice quotient gives I_p contained in Z_ell (one can also clear the splitting index 2 using the original AP19 restriction-corestriction formulation); D_k d'_p belongs to I_p. With
\[
 J_i=\sum_{p\in S_i\setminus\{\ell\}}d'_p I_p^{-1},
\]
where the empty sum is zero, equations (52.1) admit integral local compensators exactly when lambda f_i belongs to J_i for every i. This follows by the rank-one fractional-ideal description and independent summation over the three disjoint sets. It is a statement about tuples of actual local cohomology classes, not global liftability. If all three sets are nonempty, multiplying an integral y_ell by D_k M' clears this local obstruction: D_k lambda f_i is integral since D_k g_i is integral, and M'=lcm(d'_p) makes the required compensator at any chosen p_i in each set integral. The AP20/CB2 bound log M'=O(sqrt(1+h)) gives a small common scalar allowance log D_k+log M' (with the fixed factor 2 if using split restriction). This bound is only for local tuple compatibility. It gives no bound on a global dual class realizing that tuple or on its real comparison.

### Full rational localization criterion

Take S finite as in CB51 and let G=H^1(G_{Q,S},V). Define
\[
 R_{\rm off}:G\longrightarrow\bigoplus_{p\ {\rm active},p\ne\ell}Q_\ell,\qquad
 x\mapsto(v_{p,\ell}(x_p))_p,\qquad
 S_\ell^{\rm rel}=\ker R_{\rm off}.
\]
The name S_\ell^{rel} here denotes exactly this kernel, not an ordinary Bloch--Kato finite Selmer group. A prescribed y_ell in H^1(Q_ell,V^D) is the localization of a global pure dual class if and only if
\[
 y_\ell\ \text{annihilates}\ \operatorname{res}_\ell S_\ell^{\rm rel}.
 \tag{52.2}
\]
Necessity is reciprocity. For sufficiency, the functional x -> -<res_ell x,y_ell> factors through im R_off by the assumed annihilation. Extend it to the full finite row space. Perfect local pairings in CB51 realize its coordinate functionals as the nonell dual classes. The resulting full tuple annihilates the image of the primal global localization. Rational Poitou--Tate exactness produces a global dual class with that tuple.

Here the rational exactness is the consequence of finite-coefficient Poitou--Tate duality, not an assumed integral global surjectivity. More explicitly, choose integral representatives of the prescribed tuple after a common scaling. For the finite ramification set S, H^2(G_{Q,S},T) is a finitely generated Z_ell-module, as follows from finiteness of finite-coefficient cohomology and inverse limits (H^2/ell embeds in the finite H^2 with T/ell and compact Nakayama). Let ell^C kill its torsion. Multiplication by ell^C sends every class in H^1(G_{Q,S},T/ell^n) to one lifting from integral H^1, by the coefficient exact sequence. Thus the tuple scaled by ell^C annihilates every finite-level primal class under the finite local pairings. At infinity use zero in the modified local cohomology. Finite Poitou--Tate supplies finite global dual lifts of these reductions. The nonempty finite solution sets have compatible reduction maps; the inverse limit is nonempty by compactness, without requiring individual reduction maps to be surjective. Finite H^0 and inverse-limit continuous cohomology then give an integral global lift of the scaled tuple. Divide rationally by ell^C. This proves the claimed rational criterion; C is not evaluated or uniformly bounded here. The argument does not assert an effective uniform global integral lifting cost.

In particular for any indexed x representing a nonzero class of U/P, a relaxed nonzero global detector at ell exists precisely when
\[
 \operatorname{res}_\ell x\notin
 P_\ell+\operatorname{res}_\ell S_\ell^{\rm rel}.
 \tag{52.3}
\]
Indeed the perfect pairing identifies the common annihilator of these two subspaces with the functionals on the corresponding quotient. If (52.3) fails, no such functional can detect x; if it holds, choose a local functional and use (52.2). This explains why the three-row test alone is insufficient: nonindexed global primal classes may contribute to S_\ell^{rel}. In particular when all three channels have an off-ell active place, the original indexed U intersects S_\ell^{rel} trivially, but there is no assertion that the full S_\ell^{rel} has trivial intersection with the localized marked quotient.

The remaining independent lower-bound question is therefore not the local dual-lattice identity itself. It requires a genuinely new arithmetic comparison (or an alternative independent degree theorem) that accounts for (52.1)--(52.3), the global lifting cost, actual finite and real norms and the homogeneous marked relation. Merely summing the compensating cup products gives a reciprocity identity, not a lower degree or an adelic real norm. No AP4 attempt.

**Sources and checks:** Milne, Arithmetic Duality Theorems, second edition, https://www.jmilne.org/math/Books/ADTnot.pdf, I.2.3, I.2.8 and I.4.10 (printed pp.28,31,57), local/global duality and Euler characteristic; checked the relevant source statements against page images in this continuation. AP19--20/GT7, CB38--41, C19/AP83, C20/AP87 and CB46/49--50 are pinned inputs. The finite arithmetic checks in check_coleman_dual.py verify the marked row and compensation identities on finite integer examples; they do not compute global Selmer groups. The no-go and rational criterion follow from the mathematical arguments, not those checks. Independent expert review and kernel verification remain pending.
