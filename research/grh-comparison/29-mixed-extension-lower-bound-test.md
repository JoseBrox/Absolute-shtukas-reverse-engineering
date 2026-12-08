# CP-055 / CB49--50 — Exact mixed-image order and a test for abstract lower-bound principles

**Scope:** D/main, F0.5c. Use C16/AP70's genuine simultaneous two-top Galois extension at each coefficient prime and its real mixed extension. The statements below concern actual cohomology-image lattices, not an assumed integral filtered comparison over the original marked bad model. No AP4, RAG-P1 or independent lower bound on the distinguished homogeneous relation.

## CB49. Exact order in the full mixed integral image

Fix an active Tate completion and a retained even k>=4. Write
\[
 V=V_p,\quad
 \Lambda=\operatorname{im}\big(H^1(\mathbb Q_p,T_p)\to H^1(\mathbb Q_p,V_p)\big),
 \quad L=\ker(v:\Lambda\to\mathbb Q_p),
\]
where v is the actual unnormalized top Kummer valuation. Use the actual classes of AP70 and AP69. The rational plane killed by the two-top extension is
\[
 P_p=\mathbb Q_p\eta+\mathbb Q_p H ,
\]
where, in this notation, eta denotes the local restriction of the global eta, and H=X-r_p Z generates the zero-valuation marked relation. We have v(eta)=d'_p>0, v(H)=0. On AP65/AP69's rational comparison inputs X,Z are independent, and consequently eta,H,Z are independent. All lattices are rational-image lattices (torsion already removed); rational normalization of eta,H,Z is retained.

AP70.4 identifies the full mixed image with the image of Lambda in the quotient by P_p; the image of L alone is \(L^{\rm quot}=L/(L\cap\mathbb Q_p H)\). We now compute the precise change, rather than charge the whole possible index in every direction.

Choose a generator v_0 of the rank-one ideal v(Lambda), and choose m in Lambda with v(m)=v_0. Write
\[
 c=v(\eta)/v_0,\qquad \eta=c m+\eta_0,\qquad \eta_0\in L[1/p].
\]
The bar denotes projection modulo the saturated H-line. Put \(w=c^{-1}\bar\eta_0\). Then in the same rational quotient space,
\[
 L^{\rm mix}=L^{\rm quot}+\mathbb Z_p w,\qquad
 e=\log_p[L^{\rm mix}:L^{\rm quot}]
     =\max(0,-\operatorname{ord}_{L^{\rm quot}} w).       \tag{49.1}
\]
If w=0 take its order to be infinity and e=0. Indeed Lambda decomposes as Z_p m+L; after killing H, the remaining relation sends m to -w. This also proves independence of the choices: changing m with the same v_0 changes w by an integral vector; rescaling v_0 by a unit rescales its cyclic direction by a unit. Formula (49.1) recovers the cyclic valuation-ideal index of AP70.5 exactly, including possible vanishing of the index. In the good-normalization odd range v(Lambda)=Z_p, and eta is integral if its clearing denominator is a unit. If p does not divide d'_p in that range, e=0. No assertion of a split integral higher period lattice is used.

If e>0 set \(u_0=p^e w\), primitive in \(L^{\rm quot}\). For \(z=\bar Z\), let \(b=\operatorname{ord}_{L^{\rm quot}}z\) and \(b^{\rm mix}=\operatorname{ord}_{L^{\rm mix}}z\). The exact formula is
\[
 b^{\rm mix}
   =\min\left(b+e,\ 
             \operatorname{ord}_{\wedge^2 L^{\rm quot}}(z\wedge u_0)\right).
                                                               \tag{49.2}
\]
If e=0 there is simply \(b^{\rm mix}=b\). For the proof extend the primitive u_0 to an integral basis and write z=a u_0+z_\perp. If t is the minimum order of the other components (infinity for zero), then b=min(v_p(a),t), the wedge order equals t, and the enlarged lattice has order min(v_p(a)+e,t). This proves (49.2). In particular the full cyclic index need not be paid by this particular quotient direction. Negative orders are allowed throughout.

Equivalently, one can compute the mixed inverse order without selecting a valuation lift:
\[
 b^{\rm mix}
 =\operatorname{ord}_{\wedge^3\Lambda}(\eta\wedge H\wedge Z)
  -\operatorname{ord}_{\wedge^2\Lambda}(\eta\wedge H).      \tag{49.3}
\]
Choose a basis of the saturated P_p-intersection with Lambda and extend to a basis of Lambda. The first wedge order is the order of its marked plane determinant plus the order of the projected Z. This proves (49.3) and also works for rational marked generators. The AP70 extra saturation is thus an actual three-class exterior-order problem. It is not in general the sum of two independent divisibilities or the full cyclic index.

The exact finite cohomology membership solver A132 can be used after actual cocycles and common rational denominators have been supplied, for the joint membership of Z modulo the two-dimensional rational kernel. Formula (49.3) or saturated lattice elimination is the appropriate test. The existing Sage splitting driver is still an unexecuted prototype; no actual new end-to-end deep or exceptional-prime triple wedge order is computed here. The finite Python test in check_cyclotomic_mixed_budget.py checks the identity (49.2) in saturated lattice models, not Galois cohomology. For the aggregate upper bound we retain AP70.5 as in CB47; no cancellation or smaller aggregate allowance is claimed from the exact formulas alone.

## CB50. A lower-bound principle cannot depend only on the unmarked mixed coefficient

This is a fixed-fiber test of possible approaches to the independent degree bound. It deliberately varies the relation away from the homogeneous relation of the actual triple. It is not a counterexample to the proposed inequality for that distinguished relation.

Fix once and for all a primitive triple with all three channels active, and k>=4. Keep its three actual classes U, the pure coefficient V_ell and its actual integral lattice at each coefficient prime, the conductor modification R_*, and the real metric on B=eta wedge U from CB46. The lattices
\[
 B_\ell=\eta\wedge\Lambda_\ell^U
\]
glue to a single rank-two rational lattice \(B_{\mathbb Z}\) (finite support of the discrepancy from a rational reference lattice follows from CB2). Choose a Z-basis b_1,b_2 of B_Z and rational preimages x_1,x_2 under x -> eta wedge x. Choose one integer D clearing eta,x_1,x_2 in every indexed integral cohomology-image lattice, possible by CB2. For each coefficient prime choose once integral cohomology representatives of D eta,D x_1,D x_2, and form the actual simultaneous extension \(\mathcal E_\ell\) of three trivial top directions by T_ell. This object is fixed, independent of the integer N below.

For every positive integer N, form the two-top extension \(\mathcal E_{\ell,N}\) by pulling back \(\mathcal E_\ell\) along the integral top injection
\[
 \mathbb Z_\ell^2\longrightarrow\mathbb Z_\ell^3,\quad
 (1,0)\mapsto(1,0,0),\quad (0,1)\mapsto(0,N,-1).
\]
Its top image is primitive, so its quotient as a module is free. In particular every such extension is an actual subrepresentation of the **same fixed** ambient extension at that coefficient prime. Its pure subobject is unchanged and the two marked connecting classes are D eta and D(N x_1-x_2). They are independent in rational indexed cohomology. At noncoefficient primes the rational Artin conductor is bounded by that of the fixed ambient extension by additivity in exact sequences; semistable or crystalline properties at the coefficient prime, whenever possessed by the ambient object, pass to these subobjects. Thus this test does not require changing the curve, increasing the number of bad places or increasing the pure weight. One can give the trivial top labels their fixed unit metrics; if instead one uses their induced subobject metrics in the fixed ambient object, the marked top norm must be counted and is not uniformly bounded.

Exactly the AP70 long exact sequence argument gives the rational indexed quotient and its actual integral-image lattice
\[
 Q_N=B/\mathbb Q\kappa_N,\quad
 \kappa_N=N b_1-b_2,\qquad
 Q^0_{N,\ell}=\operatorname{im}(B_\ell\to Q_N).
\]
The inverse image of integral mixed cohomology is precisely this image because H^1 of the trivial integral tops is torsion-free; a rational preimage differing by the killed plane is still in U. This is the same proof as AP70.3 and does not rely on the special homogeneous coefficients a,b,c. At infinity use the actual quotient of the same real exterior metric by the specified marked kernel. The corresponding real Hodge extension exists by the same two connecting classes as in AP70d. On the AP65 local rank inputs the quotient is nonzero at every active Tate place as well, because W_p is injective on the whole B. Its local comparison costs are **not** asserted uniform in N.

The lattice element kappa_N is primitive in B_Z. In the exact metric/lattice sequence the kernel norm is its actual subspace norm. Therefore
\[
 \log\operatorname{covol}(R_* Q_N^0)
  =\log R_*+\log\operatorname{covol}(B_{\mathbb Z})
       -\log\|\kappa_N\|_\infty
  =-\log N+O(1).                                        \tag{50.1}
\]
The first term is the same reduced-radical modification as CB41, and is fixed. The last estimate uses positivity of the original metric and \(\kappa_N/N\to b_1\ne0\). This gives arbitrarily negative quotient degree in the sign convention of the required lower bound, even for these genuine mixed coefficient extensions inside a fixed ambient extension. Their graded determinant, pure and trivial top ranks, and bounded rational ramification alone cannot imply a uniform lower bound for this quotient metric. Any useful theorem of this type must incorporate the actual marked connecting relation (or its independent relative realization) quantitatively. Merely invoking positivity of the pure coefficient, or the existence of AP70's two-top extension, would ignore precisely the possible large term of (50.1).

This is a concrete obstruction to an abstract lower-bound shortcut, not an obstruction to every relative arithmetic comparison and not a statement that the distinguished CB38 homogeneous relation can be varied freely on the actual source J_k. In the distinguished problem its rational marked plane and its norm are constrained by a+b=c and by the actual nonabelian/Frobenius geometry. Establishing an independent lower bound using that constraint is still the main task. The identity of its degree in CB41/CB43/CB46 is not an independent estimate.

## Source and verification scope

AP70's exact global and local cohomological realization, AP65/AP69's local rank and normalization, CB2/CB38/CB41/CB46's actual class-space metric and lattices, and A132's exact finite solver are the pinned inputs. The lattice statements above are elementary exact-sequence and determinant arguments. No new integral horizontal coefficient theorem, global arithmetic positivity, AP4 or RAG-P1 is inferred.
