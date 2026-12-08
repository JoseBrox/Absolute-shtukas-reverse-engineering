# AP44–46 — Full exterior, relative Wronskian and marked Frobenius defect

**C-004 / CP-C11.** Use AP42–43 at the stated scopes. In particular any evaluated positive-order higher filtered formula retains AP47's source-verification qualification concerning AP38. All the connection and cone computations below are independently algebraic over the formal cusp chart.

## AP44a. All two-row minors in the local parameter map

Fix an active Tate completion and weight k. AP22's rational parameter map from the actual local extension-class space to K⊕K^{k+1}, K=Q_p, is v↦(ρ(v),s(v)), where ρ is the normalized Kummer valuation and s is the filtered splitting vector in AP38's Hodge-adapted frame. No choice of a second splitting is involved. On the CB16 two-channel exterior generator e=eta wedge xi, its full exterior map has components
$$
 (\rho\wedge s)(e)=W,\qquad
 (s\wedge s)(e)=s(\eta)\wedge W .
$$
This follows by subtracting ρ(xi) times the eta column, whose top entry is 1, from the xi column. Thus the higher pure-pure minors are not a second independent determinant after W and s(eta) are known.

In the max norms on these parameter spaces put a_{p,k}=max(0,−min_j v_p(s_j(eta))). The full exterior vector has minimum valuation between min_j v_p(W_j)−a_{p,k} and min_j v_p(W_j). This comparison remains valid for an arbitrary scalar multiple of the CB16 exterior generator. At odd p the correction a_{p,k} is bounded independently of depth: by AP42.1 the eta column consists of R, the cyclotomic constant divided by b_k(1+2r_k), and its analytic part with coefficients
$$
 A\Gamma_j\,2^{k-j}H_j(t^2)/b_k .
$$
The reference has coordinates (1/2)(−1)^j(k)_j log_p(q)^{j+1}/(j+1)!, as seen by expanding the augmentation splitting. Here log_p(q) is integral. AP43.1 gives v_p(C)≥k+1, including the case C=0, and the analytic bound follows from beta in AP42.4. For example the maximum of
$$
 0,\ v_p(2(k+1)!),\
 \beta-v_p(A2^k/b_k),\
 v_p(b_k(1+2r_k))-(k+1)
$$
bounds a_{p,k} for odd p; the factor 2^{-j} in the analytic part cancels against Gamma_j. Summing these bounds times log p over odd primes is O(k² log(2+k)) by CB2's rational-height estimates and the elementary bound for beta. At 2 retain the actual fixed-weight constant, not an asserted effective uniform estimate. Consequently the gain in the full higher-coordinate determinant over AP35 is, up to weight-only comparison, exactly the gain supplied by the last Tate grade in AP42. The higher minors alone do not remove the need for a common global target.

## AP44b. The relative Wronskian and its contact order

Write D=T∂_T on the formal width-two Tate coordinate, and let N_0 b_j=2(k-j)b_{j+1}, N_0 b_k=0, on the relative de Rham frame. The connection is ∇_D=D+N_0. The residue-zero class xi−ρ(xi)eta has an actual relative de Rham connection coefficient f_v, the corresponding normalized torsion Eisenstein differential of CB19/AP30 expressed against dlog(T). At the selected cusp it is D(u F_0); at an unselected cusp it is D(c[-epsilon F_0−3·2^k H_0(T²)+3·2^{k-1}H_0(T⁴)]). This last formula follows from the individual theta coefficient sums of AP42 and CB19; the constant monodromy coefficient cancels by construction. In either case f_v has order exactly one at T=0. One can regard C as a constant bottom section when forming the formal comparison. This section is horizontal, because N_0 kills b_k. Direct coefficient differentiation of (42.3) yields the full equations
$$
 D W_0=f_v,\qquad
 D W_j=-2(k-j+1)W_{j-1}\quad(1≤j≤k),\qquad
 \nabla_D W=f_v b_0.                                           \tag{44.1}
$$
In the second equation the right hand side only involves j−1≤k−1, so it never differentiates or multiplies the bottom constant. The equations identify the relative primitive with the modular differential; by iterating one obtains D^{j+1}W_j=Gamma_j f_v. This is a relative parameter connection before evaluation, not an operation differentiating arbitrary rational fibers. Subject to AP38's stalk map it has precisely the evaluated filtered parameters in AP42.

There is an exact osculating determinant. For r≥1 the vector ∇_D^r W has support b_0,...,b_{r-1} (truncate at k) and coefficient of b_{r-1} equal to 2^{r-1}(k)_{r-1} f_v for r≤k+1. Induction uses (44.1) and the displayed nilpotent matrix. Hence
$$
 \det(\nabla_D W,\ldots,\nabla_D^{k+1}W)
 = f_v^{k+1}\prod_{j=0}^k 2^j(k)_j,                            \tag{44.2}
$$
$$
 \det(W,\nabla_D W,\ldots,\nabla_D^kW)
 =(-1)^k W_k f_v^k\prod_{j=0}^{k-1}2^j(k)_j .                 \tag{44.3}
$$
In the selected case W_k has order one and (44.3) order k+1. At the unselected cusps with nonzero constant W_k, (44.3) has order k, whereas (44.2) always has order k+1. These exact orders are in the original relative parameter frames over the formal rational ring; at an actual bad specialization, with fixed p,k and d growing, they give the corresponding leading valuation proportional to d with constants depending on p,k. The derivative-only determinant cannot use the cyclotomic term at all.

This is a nontrivial relative Wronskian construction, but a negative test for treating differentiation as free new independent arithmetic columns. At a fixed p,k the unmodified osculating columns still have linear determinant contact, even where the bottom constant survives. Dividing the positive-order primitive by T does give a different formal connection with the shifted residue; using divided derivative columns changes the integral frame and must account for the AP36 ideal factors. The rank and order formulas do not refute relative filtered constructions with genuinely new coefficients; they do refute eliminating the depth cost in these specific Wronskians by ordinary differentiation alone.

## AP45. Marked mapping cones retain an extension detector, but not a free determinant cancellation

Work over R=Q_p[[T]], I=(T), and V of rank k+1 with P_p=diag(p^{-j-1}). Use AP36's actual formal relative extension E_rel=IV+Re, with top lift e in Fil^0. In the source/target relative frames the Frobenius is
$$
 \Phi_E=\begin{pmatrix}T^{p-1}P_p&-\delta/T\\0&1\end{pmatrix},
 \qquad \delta=U(T)-P_pU(T^p).
$$
Here U is the selected-cusp formal primitive, as in AP32, and U/T is regular. The pure arrow is T^{p-1}P_p. Consider the two-term complexes [φ^*IV→IV] and [φ^*E_rel→E_rel] in degrees −1,0. They lie in a short exact sequence of complexes with quotient [R→R] (identity). The quotient is contractible. Thus the pure-to-extension map is a quasi-isomorphism, and the determinants of the cones agree canonically. Ordinary relative determinant cancellation forgets all of the extension column. The same is true after base change to the rational punctured disk.

There is a marked refinement: remember the distinguished filtered top lifts of the source and target. The difference Φ_E(e_source)−e_target belongs to IV. Its class
$$
 o=[-\delta/T]\in\operatorname{coker}(T^{p-1}P_p)
$$
is the obstruction to matching the two lifts after changing the source by a pure vector. The target lift stays marked. This is also the boundary obstruction computed by the two-term pure complex. It is not a class of the unmarked relative determinant. Over R the cokernel is (R/T^{p-1})^{k+1}; the first coordinate of −δ/T has constant coefficient −u_k≠0, so o has annihilator exactly (T^{p-1}). In particular the refinement is nonzero and the cyclic module generated by the marked obstruction has length p−1. This verifies that a secondary invariant survives the pure-versus-extension determinant cancellation at the *formal* level if marking is retained.

For the integral specialization use the specified parameter lattices, and absorb the raw constant P_p into the pure source frame, keeping its norm factor separately. Normalize the extension column by the fixed weight scalar u_k and use any necessary weight-only denominator clearing from AP32. For t with d=v_p(t)>0 the pure image is t^{p-1}Z_p^{k+1}. If v is the minimum valuation of the now integral marked column, its cyclic image in the cokernel is killed by p^{max(0,(p-1)d-v)} and has exactly that length over Z_p (zero if the column vanishes). At odd p the first coordinate of δ/(u_k t) is a unit: F_0(t)/t is a unit and F_0(t^p)/(p t) has valuation (p−1)d−1>0. One can choose denominator clearing using the actual first and higher coordinates; a common p-power changes the length by at most that power. At 2 the competing term may have the same first-coordinate valuation when d=1; do not infer primitivity from the formal constant coefficient. This is a statement about evaluated parameter lattices, not an unproved integral higher geometric comparison.

The marked invariant is therefore a genuine detector of the collision-ideal modification, but it is torsion with a length containing the very factor (p−1)d. At every nonzero rational fiber this torsion vanishes upon inverting p. It has no demonstrated nonzero Archimedean or global rational period realization. The AP36 source ideal cost, including in the rank-one transfer, is not canceled by this construction. Any subsequent relative determinant proposal must retain additional arithmetic information beyond this unmarked cone, rather than subtract its length without a corresponding norm.

## AP46. Actual common boundary cohomology and its metric obstruction

There is a family-level arithmetic target that is more than a formal coordinate space. For each coefficient prime ell take the actual level-four modified cyclotomic class c̃_{k+1,ell}(−1) in H^1(Q,Q_ell(k+1)), defined by compatible Kummer traces as in AP42. This is a fixed family of arithmetic classes, independent of the rational Legendre parameter. One may form the line it generates at any ell where it is nonzero, with its actual saturated integral lattice there. We do not assume nonvanishing at every ell. At ell=3, AP43 proves nonvanishing for every even k. The definitions and proof use Galois-equivariant traces, not an asserted common identification of real and p-adic scalar periods.

On the indexed universal CB16 class plane, take the three maps
$$
 \Theta_i:\det(W_k)\longrightarrow H^1(\mathbb Q,\mathbb Q_\ell(k+1)),\quad
 \eta\wedge\xi\longmapsto
 \operatorname{sp}_{i}(\xi-\rho_i(\xi)\eta).
$$
These are linear after the displayed eta normalization, or equivalently induced by the alternating residue contraction followed by specialization on the kernel of that residue. At each cusp specialization is the usual residue-zero cusp map of Kings, Cor.6.3.5. We use the universal Eisenstein classes before evaluation; these are not claimed to be maps out of an arbitrary étale realization of the evaluated extension. If using a fine level-four cusp over Q(ζ_4), all sections and the constant row −1 descend in the even weight; alternatively take the normalized trace to Q, which preserves the displayed invariant class. At the selected cusp the result is zero. At each other cusp it is, up to orientation,
$$
 -\frac{\psi_0}{4k!}\widetilde c_{k+1,\ell}(-1).
$$
The nonzero rational coefficient ψ_0 is the coefficient of the isolated section in the residue-zero combination from AP42. This identifies the new bottom constants as actual common arithmetic boundary data and gives an independently defined arithmetic target for them. The map is on the indexed universal line, not a geometric realization of the CB16 carrying modification.

**Metric obstruction even for this arithmetic target.** Fix k divisible by four, coefficient prime ell=3, and one nonselected map. At that prime give its image line any fixed lattice independent of the triple, e.g. its intersection with the image of integral Galois H^1 in rational H^1. This is a lattice by finite-dimensional local cohomology; the image of the universal e has fixed finite valuation. Now take a=3^n,b=3^n+1,c=2·3^n+1. These triples are primitive, balanced, and all three channels are active for sufficiently large n (a,b,c>16). The selected cusp at 3 has depth n and the CB16 actual J contains the CRT lower lattice whose generator has 3-adic order 1−n+2v_3(D_k) relative to e. Evaluating this integral generator under the *fixed* nonzero boundary map therefore has valuation −n+O_k(1) in the target lattice. Its positive forward norm cost is ≥ n log 3−O_k(1)=h−O_k(1). The same obstruction applies to the direct sum collecting all three boundary maps, by projecting to the nonzero component with the fixed target norm. This is not a reproof of CB23's rational-function pole obstruction: the target here is actual arithmetic cohomology and its map is the universal cusp specialization. The family illustrates why it cannot be used with an independently fixed all-place norm on the carried CB16 lattice without a new relative comparison. Making the choice of cusp depend on p, as in AP42, is not yet a common map.

Thus there is new arithmetic boundary data with a nonzero common cohomology target, and a useful local full parameter map. There is still no common higher-dimensional period map with independently bounded target determinant that compares to the original J at sublinear total cost. A geometric or arithmetic relative gluing would need to combine the selected-cusp vanishing, the nonselected Tate constants and their real comparison with the actual carrying lattice, preserving the AP36 ideal cost. No AP4 claim follows.
