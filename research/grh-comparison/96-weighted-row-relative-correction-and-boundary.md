# AKS33 — Genuine relative corrections of the original weighted rows and completed boundary transfer

CP-078, F0.7a/F0.5c-D, on CP-077 92e672e1e732db10de6f344844d8217245a28688. Use AKS28/31, AP34/42, AP153/158–162 (C32 176c62e491d90cd38d90ac1ae793c7f9be85c188), and RA178–179 (E23 ac0b741b75e9f5f0df81be282683fe4566702fcf). We advance the actual finite moment comparison before transfer, including its secondary cross term. The mixed-characteristic coefficient-valued transfer of the entire original supported theta diagram is still missing. No arbitrary higher-weight integral Dieudonné equivalence is assumed.

## 1. Actual ratio chart of the original two-root row

Fix one of the three original Tate half-nomes t_i on its genuine small cusp and vary the original rational parameter on R_m=Z_p[z]/(z^(m+1)), as in AP160. Write t_i(z)=t_i(0) U_i(z), with U_i a unit in 1+zR_m; this is the actual integral inverse-nome variation on the AKS28 domains. In the following use t=t_i(0), U=U_i(z), and retain the original index l>0 and sign epsilon. At order M=p^n, set

$$
S=R_m[Z_0]/(Z_0^M-\varepsilon t^l),\qquad
C=S[Z_1]/(Z_1^M-\varepsilon(tU)^l),\qquad
D=S[V]/(V^M-U^l).
$$

The map C->D is Z_1->Z_0 V. All three are p-complete, p-flat lci over the indicated base, since their successive equations are monic. Both C and D are free of rank M over S. Since Z_0^M is a nonzero constant times a unit and S is p-flat, Z_0 is a nonzero divisor. In the displayed power bases the map is diagonal with entries Z_0^j (0<=j<M). Thus it is injective and its exact cokernel is

$$
\bigoplus_{j=0}^{M-1} S/(Z_0^j).
$$

This is the actual raw-to-ratio row index, not an asserted equality of raw tensor rings. The ratio chart is finite syntomic over the old row chart S. The map from the literal pair C to D need not be flat. Neither a qsyn descent theorem nor saturation can simply delete this index. The formulas commute with actual ramified base changes, including AP153's finite syntomic bridge, and are compatible with the specified root-power transition maps. In particular at higher row precision, under Z_0'=root with (Z_0')^p=Z_0, V'^p=V, the old and new equations and ratios commute. At fixed M the three-point ratio chart is obtained by adjoining V_01,V_12 with the appropriate relative unit equations and taking V_02=V_01V_12. The two possible composites to the endpoint pair agree by associativity. This retains the actual original root rows; it does not identify the two different Frobenius lifts by a unit when their contact orders differ.

Now put u_j=1-Z_j. Both are actual units, since Z_j are topologically nilpotent. On D the ratio u_1/u_0=(1-Z_0V)/(1-Z_0) is a unit. The original second-root equations W_j^M=u_j can be compared on the literal tensor product after the first ratio chart: W_0 is a unit, so replacing W_1 by W_0 H gives the exact isomorphism with H^M=u_1/u_0. There is no second nonunit ratio index in this step. The two unit ratios on a three-point comparison multiply exactly. These elementary equations supply a canonical finite relative root groupoid for both root stages, in contrast with a bounded ordinary infinitesimal lifting of the individual roots (excluded by AKS31).

## 2. Actual ordinary prismatic unit corrections and finite weighted cochain identity

For a unit u on a p-complete qsyn ring, the ordinary p-divisible 1-motive group G_u is the extension with bottom mu_(p^infty) and constant divisible top, obtained from the finite equations W^M=u^j over top label j in Z/M, with the usual unit-wrap group law. Its finite components are finite flat; the p-power transitions and exactness follow after fppf root covers. This is the ordinary part of AP160's explicit construction. Apply it here to U², u_0, u_1 and u_1/u_0 on D. All the indicated ordinary groups have their functorial admissible prismatic Dieudonné crystals by Anschütz–Le Bras, [arXiv:1907.10525v4](https://arxiv.org/abs/1907.10525), Theorem 4.6.10, p.65, whose actual statement and page image were checked. The Baer difference is the actual G_(u_1/u_0), by multiplication of the root equations with the same top label and inverse bottom. This uses only ordinary p-divisible groups over the specified qsyn charts and their exact morphisms; no higher symmetric-power mixed extension is thereby classified as a p-divisible group.

Use the actual log 1-motive finite torsion of AP34/RA174/AP160 with periods q_j=t_j² and common bottom, over the genuine log root chart. The original AP34 row weight is the actual section a_j=(2l,Z_j^4), in top and multiplicative-coordinate notation, since (Z_j^4)^M=q_j^(2l). On the joint two-channel top difference, the coefficient a_1-a_0 is the actual section of the ordinary relative Kummer group of q_1/q_0=U², with label 2l and root V^4. In particular the change of the coefficient section is not a chosen scalar. The difference itself comes from an ordinary p-divisible-group correction, while each full log coefficient has its appropriate log site and original phase.

Let A_j=a_j^k in the ordinary symmetric-power sheaf modulo M, with the common final Tate twist supplied by the Kummer class of u_j. On an actual common log-flat cover adjoining both W_j, take the Kummer 1-cocycles K_j given by the ratios of the chosen unit roots on overlaps. The relative Kummer cocycle K_1-K_0 is represented by the ratios of H=W_1/W_0. Cup with the actual sections A_j (degree zero) gives the finite original weighted row cocycles P_j=A_j K_j. In the common full joint coefficient the exact identity is

$$
P_1-P_0
 = A_1(K_1-K_0)+(A_1-A_0)K_0,
 \qquad
A_1-A_0=(a_1-a_0)\sum_{\nu=0}^{k-1}a_1^\nu a_0^{k-1-\nu}.
$$

Here products are the ordinary symmetric algebra products over Z/M and the coefficient-valued cup; no division by k! is introduced. This is an identity of actual finite cocycles on the chosen common splitting cover, compatible with changing the chosen roots by the induced coboundaries. It identifies exactly the two relative contributions: variation of the original unit class and variation of the original weight. Both contain a genuine ordinary unit-group factor, but the other factors still belong to the log joint coefficient. This works independently for each original endpoint and for each row in the two original marked linear combinations. The original reference row and cyclotomic constant, and the normalization multipliers of AP42, are not deleted.

The secondary cross term is explicit on three comparison charts. Put B_ij=A_j(K_j-K_i), C_ij=(A_j-A_i)K_i. With the actual compatible unit root choices one has

$$
B_{01}+B_{12}-B_{02}=(A_1-A_2)(K_1-K_0),\qquad
C_{01}+C_{12}-C_{02}=(A_2-A_1)(K_1-K_0).
$$

The two terms cancel before projecting to a scalar. This is genuine finite log-flat cochain compatibility of the relative **row differences** and a secondary bilinear correction; it is not an assertion that the missing two global supported cup nullhomotopies have been constructed. In particular a comparison that retains only the unit derivative and treats the section as fixed drops an actual term. The scalar norm trace of AKS31 cannot recover it.

The actual remaining integral supported comparison can now be stated in a more narrowly targeted way for the row construction. On the specified unit-sensitive raw charts, one needs a comparison of the finite log torsion section maps and a coefficient-valued finite syntomic/log transfer of the displayed row cup cocycles, compatible with the actual normalization, original supported ideals, both endpoint Frobenius arrows, and the genuine cup homotopies. On such diagrams, the row identities above and their multiplicative transitions must be respected before the compatible moment trace and completion. A theorem providing this transfer and comparison on the original diagram would yield the corresponding finite-row marked comparison by the projection formula and finite additivity; the existing tail estimates are then required for the indicated completed moment. Neither an unweighted norm nor functoriality of ordinary Dieudonné on units proves that coefficient-valued transfer. In particular the finite flat ramified row is not a finite étale covering in mixed characteristic, so ordinary finite-étale summation is not an available integral proof. This isolates a concrete missing construction rather than another scalar differential calculation.

## 3. Completed characteristic-zero lisse boundary, including the actual finite étale transfers

Here use E23/RA179 on its stated varying formal tube, not on the unrestricted analytic fraction field. Put A=Q_p[u,+/- powers], X=Spec A[t,+/- powers], Y=Spec A[[t]][1/t]. RA179 proves that pullback identifies finite étale covers of X and Y and gives the natural cochain equivalence for finite p-primary lisse coefficients, with finite lisse derived mapping spaces. This proof uses the actual tame-root and henselian comparison, not equivalence of the entire mixed-characteristic sites.

There is a useful completed transfer consequence. The equivalence of finite étale categories is also an equivalence on all finite étale **slice** categories, by applying it to maps of finite étale covers. For an actual finite étale row cover in the boundary, the direct image on finite lisse coefficient sheaves and the trace on a pulled-back coefficient are the usual finite product and sum on the fibers. They commute with this equivalence; the coefficient products and projection formula are natural in the same maps. Thus the finite étale transfers of the actual original boundary row cups, not only their classes or scalar norms, are transported to the algebraic torus with all the specified derived coherences. This applies to every finite precision separately and to compatible systems, by taking the equivalent inverse-system diagram categories. Any rational normalization used in forming the actual boundary classes is cleared as in RA179.

For a finite free Z_p local system defined by a compatible inverse system of finite free Z/p^n local systems, define its continuous cochains as the derived inverse limit of those finite cochains. Natural finite-level cochain equivalences give the completed cochain equivalence by limits. Internal duals and the completed tensor product are computed on the same perfect reduction diagrams, so all given p-adically compatible maps and cup homotopies transport together. No interchange of an unrestricted tensor product or exhaustive colimit with an infinite totalization is needed. The same holds for bounded perfect complexes of these local systems. The argument applies to the actual lisse boundary restrictions of the specified original moment/secondary diagrams, including their finite étale transfer maps. It does not construct an integral supported homotopy that is not already given on the boundary.

These completed cochains are perfect over Z_p for bounded finite free Z_p local systems on this torus. Indeed the cofinal root covers of RA179 give the same geometric procyclic factors and arithmetic G_K. Prime-to-p invariants are exact (the prime-to-p action on a finite free Z_p module has finite image of prime-to-p order). The continuous pro-p cyclic Koszul complex, iterated for the two factors, has finitely generated cohomology and bounded amplitude; the remaining finite-rank local G_K cohomology is finitely generated and bounded by local Tate cohomology. Hochschild–Serre gives bounded finitely generated cohomology over the DVR. This argument also applies to the bounded perfect complexes. For finite p-primary lisse corrections the signed length is zero by RA179; the original nonzero marked-line charge remains. For free coefficients the vanishing of the rational Euler characteristic is **not** a torsion determinant trivialization, nor a bound for their regulators. The integral higher supported cup and raw FW–Nygaard comparison remain open.

Thus the completed characteristic-zero lisse boundary with its actual given transfers is a genuine intermediate comparison theorem. The problem is now the passage from the actual mixed-characteristic supported diagram to this boundary, and the missing independent degree mechanism, not the finite étale boundary descent itself.
