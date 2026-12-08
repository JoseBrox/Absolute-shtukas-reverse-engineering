# CP-A18 — Vertical frame transport and the equivariant higher-moment cover

**Mailbox reply A-004.** Starting A head **17ac587279c6429db69737d3a653147cb4944ac9** (A17). Initial main **9be93b3d75f6094bdcccf902d25674937da8d864** (A-003/C-003); read updated AGENTS and live inboxes after main advanced to **3a2df469d5f600835cf15326170eeb7240b0372f**, including A-004/C-004/E-001 and CP-048. A-004 governs this reply. During the work C advanced from C09 (4aa0392ff2c55b7d63f08be0689f5e2a7fcd1e8d) to **73092559c983e5ed8959612aafabb6f578c3da5b**, C10/AP38–41. Independently obtained the Hodge/eigenframe correction before reading C10; C10 gives the same formula and the explicit rational period-ring stalk argument. Use that result at its stated scope rather than competing claims of priority. C owns the actual higher elliptic integral comparison, E the relative categorical base/diagonal, D the independent lower bound. No main or mailbox edit, no merge.

**Status.** Rational specialization at active Tate primes using the pinned AP38 comparison and AP34b class identity, with exact finite-order integral Hodge/eigenframe transport (A92–93); an obstruction to reflection on the single higher cyclic cover, and a functorial six-chart completion over the actual A60 cover, with bounded discriminant and actual weighted-root transitions (A94–95). This retains the original depth-two phase as a quotient, not necessarily as a central element of the higher deck group. The higher integral geometric comparison and a common nonzero arithmetic exterior detector are OPEN. No AP4, GP or abc proof.

## A92. Specialization at a vertical log point: precise frame and comparison input

Use C09/AP34a's actual moment \(P_k(w)\), \(0\ne w\in p\mathbb Z_p\), and its injection into the classical relative polylogarithm of order \(k+1\). Set \(d=v_p(w)>0\) and \(L=\log_p(w)\), with branch \(\log_p(p)=0\). Write \(a,b\) for the actual semistable Kummer eigenvectors; \(\phi a=a,\ \phi b=p^{-1}b,\ Na=db,\ Nb=0\). The Hodge top vector is \(a+Lb\), not \(a\).

Here are the source and vertical-specialization issues behind the correction. Tsuji's [2001 notes](https://swc-math.github.io/dls/DLSTsuji2.pdf), Theorems 3.3, 5.8, 6.9 and Propositions 4.8, 6.4, give the relative filtered comparison, logarithm system and polylogarithm. The actual point must be evaluated using the log-PD ratio, not by specializing a rational function field or setting the log coordinate to zero. The relevant one-coordinate log-PD presentation follows by exactification and the diagonal divided-power envelope (compare Andreatta–Iovita, [Semistable sheaves and comparison isomorphisms](https://www.numdam.org/item/RSMUP_2012__128__131_0.pdf), §2.3.3 and §3.4.1). Tsuji's notes suppress parts of the ring construction. We retain the relative comparison in this log-PD model as a theorem input, not a new independent proof of Faltings–Tsuji.

In the now available C10/AP38a proof the specialized comparison ring is
\[
 R_w=A_{\rm cris}\langle u-1\rangle^\wedge_p,\quad
 T_*=[w^\flat]/u,\quad D_T=-u\partial_u.
\]
It has \(\phi(u)=u^p,\ g(u)/u=g([w^\flat])/[w^\flat]\), and the ratio \(U=[T^\flat]/T\) specializes to \(u\). The map is on the stalk of the chosen tower of generic étale covers: compatible geometric point evaluation on the integral normalizations gives the map on Witt coefficients, and the log-PD universal property gives the map on the ratio. This is not a map from the entire relative ring straight to \(B_{\rm st}\).

A useful check with the ordinary uniformizer-ratio presentation: write \(w=p^d v,\ v\in\mathbb Z_p^\times\), and take compatible roots \(w^\flat=(p^\flat)^d v^\flat\). In the uniformizer log-PD chart write \(r=[p^\flat]/Z\), where \(Z\) is the lift of the uniformizer. The map of ratio coordinates
\[
 u\longmapsto ([v^\flat]/v)\,r^d,\qquad
 T_*\longmapsto v Z^d
\]
respects the defining relation, reduction and connection (\(d\log T_*\) pulls back to \(d\,d\log Z\)). The ratio minus one belongs to the target PD ideal, so the map is well-defined by the completed PD universal property. It is Frobenius-compatible if the horizontal lift is changed to \(\phi'(T)=v^{1-p}T^p\): on the ratio the changed lift is \(u\mapsto v^{p-1}u^p\). This is an allowed lift modulo p since \(v^{p-1}\equiv1\bmod p\), including at 2; retain the connection Taylor change of lift. This check is not needed to assume a general specialization theorem: AP38 works in \(R_w\) with the original lift. It explains why leaving the lift unchanged in the uniformizer presentation without the unit correction gives an incorrect eigenframe comparison.

The horizontal constants of \(R_w[1/p,1/t_{\rm cyc}]\) are \(B_{\rm cris}\), by the unique restricted PD expansion and termwise differentiation. The polynomial \(B_{\rm cris}[\log u]\) realizes \(B_{\rm st}\) by sending its Kummer logarithm \(\ell_w\) to \(\log u\) (use \(d>0\)); its monodromy is \(dD_T\). For the de Rham evaluation \(u\mapsto [w^\flat]/w\), \(\log u\) instead maps to \(\ell_w-L\). This is the essential shift. Under that evaluation the relative normalized symmetric basis maps to the Hodge-adapted basis, not the semistable eigenbasis.

For clarity, the top-vector normalization uses the *full* class rather than its projected logarithm. In the normalized relative basis \(e_j\) of Log\(^{(k+1)}\), \(\nabla e_j=e_{j+1}d\log T,\ \phi e_j=p^{-j}e_j\). With \(e\) the filtered top lift, the polylogarithm top vector
\[
 c=e+\sum_{j=1}^{k+1}(-1)^{j-1}\operatorname{Li}_j(T_*)e_j
\]
is horizontal and Frobenius fixed. The series converges in the specialized PD ring: \(T_*\) is in the PD ideal plus p, so powers have factorial p-adic divisibility, dominating the denominators of the polylogarithm coefficients. Use the actual base-changed comparison (its inverse base-changes too) to identify \(c\) with an absolute crystalline invariant. The pure basis gives actual semistable invariants using the log polynomial subring. This is the AP38 argument, not formal horizontality offered in place of étale comparison. The potential added eigenvector \(\alpha a^{k+1}\) when passing to the injected \(P_k(w)\) is ruled out by the projected monodromy: its image would be \(\alpha(k+1)d\), whereas the actual projected Kummer class of \(1-w\) has zero valuation. Strictness of the rational comparison and the injection \(i_k(v\otimes b_{\rm Tate})=(k+1)vb\) then give the full vector, in the indicated conventions:
\[
 U_i(w)=(-1)^{i+1}(k)_i\operatorname{Li}_{i+1}(w)
 \quad\text{in the Hodge frame},
\qquad
 S_j(w)=\sum_{i=0}^j {k-i\choose j-i}L^{j-i}U_i(w)
 \quad\text{in the eigenframe}.
\]
Thus equivalently
\[
 S_j(w)=(k)_j\sum_{i=0}^j
 \frac{(-1)^{i+1}}{(j-i)!}\operatorname{Li}_{i+1}(w)L^{j-i}.
\]
The literal C09/AP34c eigenframe formula is missing the triangular shift; coordinate one already differs by \(-k L\operatorname{Li}_1(w)\). For \(p=3,w=6\) both factors are nonzero. The Hodge-frame formula is unchanged. AP38 now supplies the rational bad-specialization result, subject to independent review of its period theorem application and the pinned AP34 input. The calculation does not prove a comparison of integral original-model higher lattices, and we do not claim independent verification of the full relative p-adic comparison theorem.

## A93. Actual order-level transport of the full AP34b vector and the pure factor

Let \(J_k b_i=(k-i)b_{i+1}\) on the ordinary symmetric-power monomials \(b_i\) (including the fixed Tate twist). Put
\[
 T_k(L)=\exp(L J_k),\qquad
 (T_k(L))_{ji}={k-i\choose j-i}L^{j-i}\quad(j\ge i).
\]
Its inverse is \(T_k(-L)\). In particular these are integral unimodular matrices whenever \(L\) is integral; there is no factorial-denominator loss from the exponential notation.

At an active Tate completion write \(q=t^2\), \(d'=v_p(t)>0\), \(L_t=\log_p(t)\). In AP34b the map from the Kummer representation of \(\epsilon t^l\) to the Tate representation sends top and bottom eigenvectors to \(2l a_q,4 b_q\). Its symmetric-power matrix \(D_l\) has diagonal \((2l)^{k-i}4^i\), and
\[
 D_l T_k(lL_t)=T_k(2L_t)D_l.
\]
The signs \(\epsilon\) of the actual moments are kept, since \(\log_p(\epsilon t^l)=lL_t\) also at 2 but the moments at the two signs are different. Applying AP38 to the actual convergent AP34b full-class identity yields exactly the AP32 vector in the Hodge frame:
\[
 U_j(t)=u_k^*(-2)^j(k)_j\sum_{m\ {\rm odd},\,m\ge1}
       \frac{\sigma_{k+1}(m)t^m}{m^{j+1}}.
\]
This follows by grouping the odd indices \(m=l n\); the conversion factor is \(l^{k-j}n^{-j-1}=l^{k+1}m^{-j-1}\). The intrinsic eigenframe vector is
\[
 S(t)=T_k(2L_t)U(t).
\]
This uses actual symmetric Kummer moments, with the original pure monodromy \(N b_i=2d'(k-i)b_{i+1}\), not separate crystalline Kummer coordinates. The actual other-cusp residues are unchanged, as the full moment class is the input, rather than a replacement of the original global class by its local projection. We do not identify the finite auxiliary \(\ell\)-primary realization at a different residue prime p with the p-primary specialization. At \(\ell=p\) the A85 comparison is of the corresponding finite moment root schemes; the no-extra-tame-ramification higher extension theorem uses the restricted weight range. At 2 AP38 holds rationally without that range, not by applying A86 with auxiliary prime 2.

There is a new bounded transport on **the actual scalar q-Witt order**, not only at the arithmetic point. For \(s\ge0\), \(R_s=\mathbb Z_p[Q]/(Q^{p^s}-1)\) as in A81/A90, let \(A=\tau_{p^s}(t)\). Define \(e_{\le i}=p^{-(s-i)}\sum_{j=0}^{p^{s-i}-1}Q^{p^ij}\) in \(R_s[1/p]\). Its value on the ghost of order \(p^j\) is 1 if \(j\le i\) and 0 otherwise. Put
\[
 \mathcal L_s=L_t+\sum_{i=0}^{s-1}(p^{s-i}-p^{s-i-1})L_t\,e_{\le i}.
\]
It evaluates to \(p^{s-i}L_t\) at ghost i, the logarithm of the actual scalar ghost of \(A\). Since \(L_t\in p\mathbb Z_p\) (and \(4\mathbb Z_2\) at 2), every term is integral: its coefficient in the polynomial basis is \((1-p^{-1})L_t\) times an integral orbit sum. Hence \(\mathcal L_s\in R_s\); in particular no denominator growing in s or d' is needed. Under the stage projection \(R_s\to R_{s-1}\) it maps to \(p\mathcal L_{s-1}\), by the retained ghost values. This includes the collapsed sectors of the auxiliary-root construction because it is a scalar element. Both \(T_k(2\mathcal L_s)\) and its inverse are integral norm-one lattice automorphisms in the indicated product coordinate lattice, and act on any scalar extension of this lattice.

Use \(P_p=\operatorname{diag}(p^{-i-1})\) and \(S(A)=T_k(2\mathcal L_s)U(A)\) for the evaluated formal vector, not an assertion that \(R_s^{k+1}\) is the actual full integral étale/prismatic lattice. The exact identity
\[
 P_pT_k(2p\mathcal L_s)=T_k(2\mathcal L_s)P_p
\]
gives
\[
 S(A)-P_p S(A^p)
   =T_k(2\mathcal L_s)(U(A)-P_p U(A^p)),
\]
where the logarithm at \(A^p\) is \(p\mathcal L_s\). Therefore the Hodge-to-eigenframe correction preserves all the previously bounded divided-vector and relative-defect estimates of A81/A88/AP32, including the actual dyadic order correction. The rational intrinsic point estimates follow from AP38; they are not yet a uniform integral inverse-cohomology estimate (C10/AP39 gives only fixed-prime fixed-weight control). At fixed q the absolute Frobenius defect is \((P_p-I)S(t)\), which is different from the relative defect above.

The pure collision-ideal matrix \(A^{p-1}P_p\) remains present and commutes with the corresponding frame changes at the two endpoints. Integral isometric endpoint changes do not alter its inverse lattice norm or determinant cost. Before the Tate factors, A90 gives
\[
 \|A^{-(p-1)}\|=p^{(p-1)d'p^s+s},\qquad
 \frac{\log[\text{scalar lattice}:A^{p-1}\text{scalar lattice}]}{\operatorname{rank}_{\mathbb Z_p}R_s}
    =(p-1)d'(1+s(1-1/p))\log p .
\]
The AP36 source ideal transfer is allowed but carries its own nonzero cost. Neither the specialization nor the frame shift strips that factor. At a real cusp a shear with the real logarithm of the positive parameter has logarithmic matrix and inverse norm \(O(k\log(2+k+|\log t|))\) by the binomial formula. This elementary estimate is NOT an identification of the real Deligne regulator with the p-adic formula and does not settle the simultaneous unbalanced-chart derivative loss of A16.

## A94. Obstruction to reflection on a single higher cyclic cover

Use A86 over \(U=\mathbb P^1-\{0,1,\infty\}\) and \(F_n=\mathbb Q(\zeta_n)\), \(n=\ell^r\), \(2\le k<\ell-1\). Denote its cover by \(X_{n,k}\); over the geometric generic field it is connected Galois by the A86 Vandermonde argument. The deck group has the abelian normal subgroup \(B=(\mathbb Z/n)^{k+1}\) and cyclic quotient generated by the shift of \(x\). Its action on B is Pascal translation on the exponent-evaluation vectors, up to reversing the translation convention.

Let a and b be inertia generators at 0 and 1. At 0 all the \(f_i=1-\zeta_n^ix\) are units with residue 1 in the local x-disc; the roots of these units are unramified there. Thus a projects to a generator of the cyclic quotient. At 1, x is locally unramified, and exactly one \(f_i\) has a simple zero. Thus b lies in B, with vector a unit multiple of \((1,i,i^2,\ldots,i^k)\) for some i. Since B is abelian,
\[
 [b,[a,b]]=1.
\]
But \([a,[a,b]]\) is nontrivial: its B-coordinate is the second translation difference of the vector of powers of i, and coordinate 2 is a unit multiple of \(2h^2\), where \(h\) is the unit step of a modulo n. This cannot vanish modulo n for odd \(\ell\ge5\). The assertion is independent of the choices of conjugate inertia groups or generators: these merely change the index, unit step, and unit multiple, and the abelian normal subgroup eliminates the B-part of a from the translation action.

An automorphism of the same cover lifting the base reflection \(w\mapsto1-w\) exchanges those inertia classes. It must preserve the identity of the repeated commutator, but would send the vanishing one to the nonvanishing one. Contradiction. Thus **the original single higher cyclic tower is not a chart-equivariant cover for k≥2**, even geometrically. The result is not an obstruction to the depth-two cover (k=1) or to a larger common cover. It explains why trying to obtain all chart maps solely by adjusting the central phases of the original A60 maps cannot work at higher depth.

## A95. Six-chart common cover over the actual depth-two torsor

There is nevertheless an exact common cover if we keep all chart labels, rather than assert the missing automorphism of \(X_{n,k}\). Write \(H_n=X_{n,1}\) for the actual depth-two cover with the coherent \(S_3\) lifts of A60, and \(\pi:H_n\to U\). These lifts are taken with the pinned A60 phases and are compatible through the auxiliary tower. Put \(G=S_3\), acting on U by the six fractional-linear puncture permutations. Form the finite étale fiber product over \(H_n\)
\[
 \mathcal X_{n,k}=\prod_{g\in G,H_n} (H_n \times_{H_n,g} X_{n,k}).
\]
Equivalently its points are \((h,(y_g)_{g\in G})\) with \(y_g\in X_{n,k}\) and depth-two image \(g h\); in particular the parameter of \(y_g\) is \(g(\pi(h))\). There is an **actual** action
\[
 r(h,(y_g))=(rh,(y_{gr})),\qquad r\in G .
\]
Indeed the new depth-two image at label g is \(grh\), exactly as required; two such operations compose by the group law. These are chart changes over the corresponding fractional-linear base maps, not automorphisms of a fixed numerical fiber with the base parameter held constant. The fiber product may be disconnected, and a particular field factor need not itself carry the whole action.

The map \(X_{n,k}\to H_n\) is a torsor under \((\mathbb Z/n)^{k-1}\): keep x and the first two weighted roots and adjoin the remaining independent higher roots. Thus the finite étale rank of \(\mathcal X_{n,k}\) over \(H_n\) is \(n^{6(k-1)}\), and its rank over U is \(n^{3+6(k-1)}\). The construction is compatible with every adjacent auxiliary transition: apply the exact A86 transition on each labelled root scheme and the A60 transition on h. This respects the defining equations of the fiber product, reindexing commutes with this componentwise operation, and composition is the telescoping composition already proved in A86/A60. In particular k=1 recovers the original coherent depth-two data. The cover projects to that actual torsor, so the central/Bloch-boundary marking survives; we do NOT assert that the depth-two central generator lifts to a central generator of the full higher deck group (A94's commutator explains why this would be problematic). Each finite full moment is still the actual A85 split Kummer coefficient expansion in its own chart, pulled to this common splitting algebra; do not identify moments with different arguments as the same arithmetic class.

**Arithmetic comparison.** On specialization at a primitive positive triple, every chart is one of the ratios of signed members of the same triple. In the actual abelian depth-two base \(E_n\), both first roots for each chart are obtained by the A60 fractional-linear root maps. At p different from \(\ell\), A86's valuation argument applies to each of the six ratios (signs are units). The weighted radicands have valuations divisible by n, since \(\sum_{i=0}^{n-1}i^j\equiv0\bmod n\) for \(0\le j<\ell-1\). Therefore the extra higher extensions are unramified over the depth-two field at every such prime. The Kummer compositum over any depth-two field factor has degree dividing \(n^{6(k-1)}\). The usual local different inequality \(\delta/e\le 1-1/e+v_\ell(e)\), applied at \(\ell\), bounds the extra normalized absolute log discriminant relative to that factor by \(6(k-1)\log n+\log\ell\). Including the A86 depth-two contribution gives the bound \((1+6(k-1))\log n+\log\ell\) relative to \(E_n\). No new tame support is required. All these are bounds on actual finite field factors, not assertions that every specialization has full degree. At the AP20 cutoff and first auxiliary prime of size \(O(\sqrt{1+h})\) chosen above k+1, the additional logarithmic overhead is sublinear.

Use the actual integral closures and codifferents of the common specialized algebra and its chart presentations, with their intrinsic orbit metrics. The above chart maps are isomorphisms of these lattices (permutation of the actual embeddings), hence intrinsic norm one, including their inverse. On the finite q-Witt orders apply A87 on each admissible label with the same marked roots. At a tame prime the principal-root correction is functorial by uniqueness; at the auxiliary prime the order-stratum projectors and regrouped weighted products are functorial because they use precisely the transported theta, X, and the same adjacent lower roots. Thus the actual corrected weighted witnesses, not only generic ghost values, commute with the reindexing and auxiliary tower maps on the common cover. The stated A87 \(n^2\) denominator bounds and their inverse bounds persist, including the integer power on collapsed strata. No denominator is introduced by the finite chart reindexing. This proves an enlarged **marked coefficient cover** comparison. It does not assert integrality of nonadmissible rational-frame chart values, bounded simultaneous fixed-frame gauge derivatives at unbalanced real triples, or a full horizontal comparison to the original global elliptic regulator. Those costs must be paid in the actual comparison, not replaced by intrinsic orbit isometry.

## Handoff and limits

- AP38 supplies the rational specialization (with the corrected frame) and AP34b supplies the full arithmetic active-cusp class, including the actual nontrivial monodromy. A85 and A95 retain the weighted-root realization before projection and the original nonabelian phase as part of the marked cover. This is the appropriate input to the requested relative filtered comparison. It does not identify a \(\ell\)-primary coefficient cover with a p-primary motivic local system at a different prime.
- A93 gives an explicit order-level isometric Hodge/eigenframe transport, preserving all the previously bounded local defects and the mandatory pure cost. AP35's all-active detector continues to have its linear nonselected-cusp inverse cost on the partially saturated CB16 lattice. None of these frame or cover changes cancel that cost. Preserve AP36, A90 and CB23. 
- At potentially good dyadic reduction there is no active Tate chart; use C10/AP40 and CP-048/GT23 with GT21–22, not the Tate comparison. The bounded marked degree-one geometric comparison is not the full higher integral comparison. AP39 has fixed-prime bounds, not effective uniform-in-prime inverse bounds.
- E-001 can use the actual six-chart marked fiber product and the log-PD stalk map as realization tests; they are not a general relative diagonal or six-functor construction. D/main retains the independent lower-bound task. We do not glue the local modular detector via A91's nonalgebraic multiplier or infer the inequality from a collection of local norms.

## Verification

Run the branch script:
```
node computations/check_vertical_logpoint.js
```
Executed the same function in the ECMAScript tool isolate with exact BigInt arithmetic (not claimed Node execution). Counts: 1080 binomial frame/inverse/lift checks; 1440 symmetric Kummer pushforward checks; 350 actual scalar polynomial-coefficient integrality/ghost checks; 48 second finite-difference nonvanishing tests; 304 power-sum checks; 216 chart-index composition checks; **3,438** total. Finite algebra tests, not computations of actual semistable period rings, wild elliptic higher log/prismatic lattices or Galois cohomology. Sources above and the pinned C09/C10, A17, CP-047/048 and A60 provide the mathematical inputs. Independent expert review and kernel verification pending.

## Next tasks

1. Jointly audit AP38's period comparison and pass from its rational active-cusp realization to effective uniform integral higher comparison, with the actual coefficients of AP34 and the marked tower retained.
2. Descend the higher geometric logarithm/polylogarithm comparison on the original marked bad model, especially potentially good 2. Compare the actual unshifted and Frobenius-pullback lattices rather than prescribing the needed quotient metric.
3. Lift the six-chart coefficient descent to the full relative arithmetic filtered operation with controlled nonconstant transitions and real norms; account for the pure modification and keep the two other cusp residues.
4. Deliver the common detector and exact norm/filtration input to D on the same CB16 exterior lines, beyond AP35 and CB23; E owns the relative categorical base/diagonal.

**Gate:** rational local comparison and marked higher-chart completion are progress; simultaneous actual higher integral comparison, common nonzero global comparison and independent lower bound remain open. No AP4/GP/abc claim.
